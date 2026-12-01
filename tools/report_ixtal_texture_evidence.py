"""Compare Ixtal diffuse textures with embedded GLB images; not a rendering test."""
import argparse
import hashlib
import io
import json
import struct
from pathlib import Path
from PIL import Image, ImageChops, ImageStat
from audit_zero_tangent_sources import ROOT, ARCHIVE, read_meshfile

OUTPUT = ROOT / 'documentation/Runeterra Character Catalog - Ixtal diffuse evidence.json'
CASES = (
    ('Qiyana', 'ixt_qiyana', {'qiyana_material_0.dds': 0, 'qiyana_material_1.dds': 1}),
    ('Nidalee', 'ixt_nidalee_human', {'nidalee_human_material_0.dds': 0}),
    ('Base Forms and Companions/Nidalee - Cougar', 'ixt_nidalee_cougar', {'nidalee_cougar_material_0.dds': 0}),
    ('Neeko', 'ixt_neeko', {'neeko_material_1.dds': 0}),
    ('Malphite', 'ixt_malphite', {'malphite_material_0.dds': 0}),
    ('Skarner', 'ixt_skarner', {'skarner_material_1.dds': 0}),
    ('Milio', 'ixt_milio', {'milio_material_0.dds': 0, 'milio_material_1.dds': 1,
                            'milio_material_4.dds': 3, 'milio_material_7.dds': 4,
                            'milio_material_8.dds': 2}),
)


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def render():
    records = []
    for source_name, folder, expected in CASES:
        source = ARCHIVE / (source_name + '.glb')
        with source.open('rb') as stream:
            header = stream.read(20)
            if header[:4] != b'glTF' or header[16:20] != b'JSON':
                raise ValueError(f'Unexpected GLB header: {source}')
            document = json.loads(stream.read(struct.unpack_from('<I', header, 12)[0]))
            binary_header = stream.read(8)
            if len(binary_header) != 8 or binary_header[4:] != b'BIN\x00':
                raise ValueError(f'Missing GLB binary chunk: {source}')
            binary = stream.read(struct.unpack_from('<I', binary_header)[0])
        images = {}
        for index, image in enumerate(document.get('images', [])):
            if 'bufferView' not in image:
                continue
            view = document['bufferViews'][image['bufferView']]
            if view.get('buffer', 0) != 0:
                raise ValueError(f'Unsupported GLB image buffer: {source}')
            offset = view.get('byteOffset', 0)
            with Image.open(io.BytesIO(binary[offset:offset + view['byteLength']])) as decoded:
                images[index] = decoded.convert('RGBA').resize((128, 128))
        folder_path = ROOT / 'gfx/models/units' / folder
        meshes = list(folder_path.glob('*.mesh'))
        if len(meshes) != 1:
            raise ValueError(f'Expected one installed mesh: {folder}')
        mesh = read_meshfile(str(meshes[0]))
        bound = {value for material in mesh.iter('material') for value in material.attrib.get('diff', [])}
        if bound != set(expected):
            raise ValueError(f'Bound diffuse texture set changed: {folder}')
        for name in sorted(bound):
            path = folder_path / name
            with Image.open(path) as decoded:
                candidate = decoded.convert('RGBA').resize((128, 128))
            matches = []
            for index, image in images.items():
                for flipped in (False, True):
                    sample = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM) if flipped else image
                    mean = ImageStat.Stat(ImageChops.difference(candidate, sample)).mean
                    matches.append({'image': index, 'flipped': flipped, 'mean_rgba_error': round(sum(mean) / 4, 6)})
            matches.sort(key=lambda item: (item['mean_rgba_error'], item['image'], item['flipped']))
            if not matches or matches[0]['image'] != expected[name] or matches[0]['flipped']:
                raise ValueError(f'Closest image or orientation changed: {folder}/{name}')
            records.append({'model': folder, 'source_glb_sha256': digest(source),
                            'texture': name, 'texture_sha256': digest(path),
                            'expected_source_image': expected[name], 'closest': matches[:2]})
    return json.dumps({'scope': 'Ranking of resized RGBA source and bound diffuse images; no material, UV, animation or native rendering claim.',
                       'records': records}, indent=2) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            raise SystemExit('Ixtal diffuse evidence is missing or stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8')
    print('12 Ixtal bound diffuse images compared with source; native appearance unverified.')


if __name__ == '__main__':
    main()
