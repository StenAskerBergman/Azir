"""Stage sign-continuous animation candidates without modifying live clips.

Only quaternion signs change. Keyframe orientations, other channels and clip
metadata are checked after binary readback. In-game interpolation and complete
motion remain unverified; this tool deliberately does not install candidates.
"""
import argparse
import copy
import csv
import hashlib
import sys
import types
import xml.etree.ElementTree as ET
from pathlib import Path

from check_champion_asset_packages import PACKAGES, ROOT
from check_champion_binary_assets import animation_errors


def without_samples_q(root):
    root = copy.deepcopy(root)
    root.find('samples').attrib.pop('q', None)
    return ET.tostring(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix', required=True, help='Package prefix group, e.g. IXT_')
    parser.add_argument('--output', type=Path, required=True, help='New directory for staged candidates')
    args = parser.parse_args()
    candidates = sorted(p for p in PACKAGES if p.startswith(args.prefix))
    if not candidates:
        parser.error('No matching registered packages')
    args.output.mkdir(parents=True, exist_ok=False)
    package = types.ModuleType('io_pdx_mesh')
    package.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
    sys.modules['io_pdx_mesh'] = package
    from io_pdx_mesh.pdx_data import read_meshfile, write_animfile

    records = []
    for prefix in candidates:
        source_dir = ROOT / 'gfx/models/units' / prefix.lower()
        clips = sorted(source_dir.glob(prefix + '_*.anim'))
        if len(clips) != 4:
            raise ValueError(f'{prefix}: expected exactly four clips, got {len(clips)}')
        destination = args.output / prefix.lower()
        destination.mkdir()
        for clip in clips:
            source = read_meshfile(str(clip))
            if errors := animation_errors(source):
                raise ValueError(f'{clip}: {errors}')
            revised = copy.deepcopy(source)
            info, samples = revised.find('info'), revised.find('samples')
            bones = [bone.tag for bone in info if 'q' in bone.attrib['sa'][0]]
            values = samples.attrib.get('q', [])
            frames, stride, flipped = info.attrib['sa'][0], len(bones) * 4, 0
            for frame in range(1, frames):
                for index in range(len(bones)):
                    previous = (frame - 1) * stride + 4 * index
                    current = frame * stride + 4 * index
                    if sum(values[previous+i] * values[current+i] for i in range(4)) < 0:
                        for i in range(4):
                            values[current+i] = -values[current+i]
                        flipped += 1
            target = destination / clip.name
            write_animfile(str(target), revised)
            actual = read_meshfile(str(target))
            if animation_errors(actual) or without_samples_q(actual) != without_samples_q(source):
                raise ValueError(f'{clip}: non-rotation data changed or output invalid')
            old, new = source.find('samples').attrib.get('q', []), actual.find('samples').attrib.get('q', [])
            if len(old) != len(new) or any(abs(abs(a)-abs(b)) > 1e-6 for a, b in zip(old, new)):
                raise ValueError(f'{clip}: a keyframe quaternion component changed magnitude')
            for i in range(0, len(old), 4):
                if min(max(abs(old[i+j]-new[i+j]) for j in range(4)),
                       max(abs(old[i+j]+new[i+j]) for j in range(4))) > 1e-6:
                    raise ValueError(f'{clip}: a keyframe orientation changed')
            for frame in range(1, frames):
                for index in range(len(bones)):
                    previous = (frame-1)*stride + 4*index
                    current = frame*stride + 4*index
                    if sum(new[previous+i]*new[current+i] for i in range(4)) < -1e-6:
                        raise ValueError(f'{clip}: discontinuity remains')
            records.append({'package': prefix, 'clip': clip.name, 'sign_flipped_keyframes': flipped,
                            'original_sha256': hashlib.sha256(clip.read_bytes()).hexdigest(),
                            'candidate_sha256': hashlib.sha256(target.read_bytes()).hexdigest()})
    with (args.output / 'manifest.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(records[0]))
        writer.writeheader()
        writer.writerows(records)
    print(f'Staged {len(records)} clips in {len(candidates)} packages; '
          f'{sum(r["sign_flipped_keyframes"] for r in records)} quaternion keys sign-flipped. '
          'No live clips modified; HOI4 behavior unverified.')


if __name__ == '__main__':
    main()
