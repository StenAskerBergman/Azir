"""Read-only HOI4 coastal raster audit. Requires Pillow, NumPy and SciPy.

Pass each effective map provider with --layer in ascending load order after --game.
Use --box left top right bottom in top-left BMP coordinates (exclusive right/bottom).
Outputs include whole-map discrepancy masks, ROI coordinate runs and native layer views.
"""
import argparse
import csv
import hashlib
import json
import re
import struct
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt


def resolve(roots, relative):
    for root in reversed(roots):
        candidate = root / relative
        if candidate.is_file():
            return candidate
        descriptor = root / 'descriptor.mod'
        if descriptor.exists():
            for hidden in re.findall(r'^\s*replace_path\s*=\s*"([^"]+)"', descriptor.read_text(encoding='utf-8-sig'), re.M):
                if relative == hidden or relative.startswith(hidden.rstrip('/') + '/'):
                    raise FileNotFoundError(f'{relative} hidden by {descriptor}')
    raise FileNotFoundError(relative)


def metadata(path):
    data = path.read_bytes()
    info = dict(path=str(path), sha256=hashlib.sha256(data).hexdigest(), bytes=len(data))
    if path.suffix == '.csv':
        rows = list(csv.reader(data.decode('utf-8-sig', errors='replace').splitlines(), delimiter=';'))
        info.update(rows=len(rows), field_counts=sorted({len(row) for row in rows}))
        return info
    with Image.open(path) as im:
        info.update(size=im.size, mode=im.mode, extrema=im.getextrema())
        if im.palette:
            info['palette_sha256'] = hashlib.sha256(bytes(im.getpalette())).hexdigest()
    if data.startswith(b'DDS '):
        fourcc = data[84:88].rstrip(b'\0').decode('ascii')
        info.update(format=fourcc or 'uncompressed RGB', levels=max(1, struct.unpack_from('<I', data, 28)[0]))
    else:
        info.update(bpp=struct.unpack_from('<H', data, 28)[0], compression=struct.unpack_from('<I', data, 30)[0], levels=1)
    return info


def read_land(roots):
    definitions = resolve(roots, 'map/definition.csv')
    lut = np.zeros(1 << 24, dtype=np.uint8)
    with definitions.open(encoding='utf-8-sig') as source:
        for row in csv.reader(source, delimiter=';'):
            if not row:
                continue
            r, g, b = map(int, row[1:4])
            key = (r << 16) | (g << 8) | b
            if lut[key]:
                raise ValueError(f'Duplicate province colour in {row}')
            lut[key] = {'land': 1, 'sea': 2, 'lake': 3}[row[4].lower()]
    with Image.open(resolve(roots, 'map/provinces.bmp')) as im:
        rgb = np.asarray(im.convert('RGB')).astype(np.uint32)
    kinds = lut[(rgb[..., 0] << 16) | (rgb[..., 1] << 8) | rgb[..., 2]]
    if np.any(kinds == 0):
        raise ValueError('Undefined province colours in the bitmap')
    return kinds == 1


def write_runs(writer, name, mask, left, top):
    for y, row in enumerate(mask):
        transitions = np.flatnonzero(np.diff(row.astype(np.int8), prepend=0, append=0))
        for start, stop in transitions.reshape(-1, 2):
            writer.writerow((name, y + top, start + left, stop + left - 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game', required=True, type=Path)
    parser.add_argument('--layer', action='append', type=Path, default=[])
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--box', nargs=4, type=int, default=(3531, 1016, 3695, 1236))
    parser.add_argument('--sea-level', type=float, default=95, help='BMP elevation at the water plane')
    parser.add_argument('--water-indices', nargs='+', type=int, default=(14, 15))
    args = parser.parse_args()
    roots = [args.game, *args.layer]
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    names = ['map/' + s for s in ('definition.csv', 'provinces.bmp', 'heightmap.bmp', 'terrain.bmp', 'world_normal.bmp')]
    textures = sorted({f.name for root in roots for f in (root/'map/terrain').glob('*.dds')
                       if 'colormap' in f.name.lower() or 'waterspec' in f.name.lower()})
    names.extend('map/terrain/' + s for s in textures)
    report = {'files': {s: {'active': metadata(resolve(roots, s)), 'vanilla': metadata(args.game / s) if (args.game / s).exists() else None} for s in names}}
    land = read_land(roots)
    height, width = land.shape
    left, top, right, bottom = args.box
    if not (0 <= left < right <= width and 0 <= top < bottom <= height):
        parser.error('box is outside the province raster')
    region = np.s_[top:bottom, left:right]
    ref = land[region]
    Image.fromarray(land).save(out/'land-mask.png')
    base = np.where(ref[..., None], [132, 125, 102], [38, 58, 76]).astype('uint8')
    panels = [('Province mask', base)]
    counts = {}
    report.update(box=args.box, water_indices=args.water_indices, sea_level=args.sea_level)
    with (out/'coordinates.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['kind', 'y_top_origin', 'x_first', 'x_last_inclusive'])
        for filename, title in [('heightmap.bmp', 'Elevation'), ('terrain.bmp', 'Terrain indices')]:
            im = Image.open(resolve(roots, 'map/' + filename))
            a = np.asarray(im.resize((width, height), Image.Resampling.NEAREST))
            if filename == 'heightmap.bmp':
                mismatch = (land & (a < args.sea_level)) | (~land & (a > args.sea_level))
                report['water_plane_equal_pixels'] = int((a == args.sea_level).sum())
                report['roi_height_range'] = {key: [int(vals.min()), int(vals.max())] if vals.size else []
                    for key, vals in [('land', a[region][ref]), ('water', a[region][~ref])]}
            else:
                mismatch = land == np.isin(a, args.water_indices)
                values, freq = np.unique(a[region][~ref], return_counts=True)
                report['roi_submerged_terrain_indices'] = dict(zip(map(str, values), map(int, freq)))
            patch = mismatch[region]
            counts[title] = {'world': int(mismatch.sum()), 'roi': int(patch.sum())}
            Image.fromarray(mismatch).save(out/(filename + '-differences.png'))
            write_runs(writer, title, patch, left, top)
            overlay = base.copy()
            overlay[patch] = [244, 137, 52]
            panels.append((title + ' differences', overlay))
        # Measure sampling sensitivity on the global lattice, to avoid crop phase errors.
        y, x = np.mgrid[top:bottom, left:right]
        for step in (2, 4, 8, 16):
            coarse = land[np.minimum(((y + step//2)//step)*step, height-1),
                          ((x + step//2)//step*step) % width]
            coastal = coarse & ~ref
            counts[f'{step}px point sampling'] = {'false_land_in_roi': int(coastal.sum()),
                                                  'lost_land_in_roi': int((ref & ~coarse).sum())}
            if step == 8:
                overlay = base.copy()
                overlay[coastal] = [100, 207, 220]
                panels.append(('8 px sampling model', overlay))
                write_runs(writer, '8px model offshore', coastal, left, top)
    # Compare graphical layers at native texel footprints. A normal map expresses slope,
    # and a tint or specular map can be uniform across both surfaces.
    mask_image = Image.fromarray(land.astype('uint8') * 255)
    for name in ['map/world_normal.bmp', *names[5:]]:
        im = Image.open(resolve(roots, name)).convert('RGB')
        scaled = (left*im.width//width, top*im.height//height,
                  (right*im.width+width-1)//width, (bottom*im.height+height-1)//height)
        crop = np.array(im.crop(scaled))
        coverage = np.asarray(mask_image.resize(im.size, Image.Resampling.BOX).crop(scaled))
        stats = {}
        for label, selection in [('land', coverage == 255), ('water', coverage == 0)]:
            if selection.any():
                stats[label + '_rgb_median'] = np.median(crop[selection], axis=0).tolist()
        report['files'][name]['roi'] = stats
        if name.endswith('world_normal.bmp'):
            flat = np.median(crop[coverage == 0], axis=0) if (coverage == 0).any() else None
            if flat is not None:
                relief = np.max(np.abs(crop.astype(float) - flat), axis=2) > 10
                coast = (coverage > 0) & (coverage < 255)
                if coast.any() and relief.any():
                    stats['relief_median_distance_to_mixed_texel'] = float(np.median(distance_transform_edt(~coast)[relief]))
        panels.append((Path(name).stem.replace('colormap_', ''), crop))
    report['counts'] = counts
    report['shader_files_in_layers'] = [str(f) for root in args.layer for f in (root/'gfx/FX').rglob('*') if f.is_file()]
    # Label each panel and keep the ROI aspect ratio.
    w, h = right-left, bottom-top
    scale = min(3, 640/max(w,h))
    pw, ph = max(1, round(w*scale)), max(1, round(h*scale))
    sheet = Image.new('RGB', (pw*3, (ph+25)*((len(panels)+2)//3)), '#202832')
    draw = ImageDraw.Draw(sheet)
    for index, (title, pixels) in enumerate(panels):
        x, y = index%3*pw, index//3*(ph+25)
        draw.text((x+4, y+5), title, fill='white')
        sheet.paste(Image.fromarray(pixels).resize((pw, ph), Image.Resampling.NEAREST), (x, y+25))
    sheet.save(out/'coastline-layers.png')
    (out/'audit.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(counts, indent=2))


if __name__ == '__main__':
    main()
