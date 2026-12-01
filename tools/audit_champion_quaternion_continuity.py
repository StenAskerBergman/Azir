"""Audit consecutive sampled quaternion signs in installed converted clips.

Negative dot products identify sign discontinuities, not proven HOI4 defects:
quaternion q and -q encode the same pose and engines may correct their signs.
This performs no mutation and does not check actual motion or engine behavior.
"""
import argparse
import csv
import hashlib
import io
import sys
import types
from pathlib import Path

from check_champion_asset_packages import PACKAGES, ROOT
from check_champion_binary_assets import animation_errors

OUTPUT = ROOT / 'documentation/Runeterra Character Catalog - quaternion continuity.csv'
PARSER = Path(r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh')


def render():
    package = types.ModuleType('io_pdx_mesh')
    package.__path__ = [str(PARSER)]
    sys.modules['io_pdx_mesh'] = package
    from io_pdx_mesh.pdx_data import read_meshfile

    result = []
    for prefix in sorted(PACKAGES):
        folder = ROOT / 'gfx/models/units' / prefix.lower()
        for clip in sorted(folder.glob(prefix + '_*.anim')):
            animation = read_meshfile(str(clip))
            errors = animation_errors(animation)
            if errors:
                raise ValueError(f'{clip}: invalid animation: {errors}')
            info, samples = animation.find('info'), animation.find('samples')
            bones = [bone.tag for bone in info if 'q' in bone.attrib['sa'][0]]
            data = samples.attrib.get('q', [])
            frames, stride = info.attrib['sa'][0], 4 * len(bones)
            flips, worst, affected = 0, 1.0, set()
            for frame in range(1, frames):
                for index, bone in enumerate(bones):
                    before = (frame - 1) * stride + index * 4
                    after = frame * stride + index * 4
                    dot = sum(data[before + i] * data[after + i] for i in range(4))
                    if dot < -1e-6:
                        flips += 1
                        worst = min(worst, dot)
                        affected.add(bone)
            result.append({'package': prefix, 'clip': clip.name,
                           'sha256': hashlib.sha256(clip.read_bytes()).hexdigest(),
                           'frames': frames, 'animated_rotation_bones': len(bones),
                           'negative_adjacent_dots': flips,
                           'minimum_negative_dot': f'{worst:.7f}' if flips else '',
                           'affected_bones': '; '.join(sorted(affected))})
    if not result:
        raise ValueError('No installed converted clips found')
    output = io.StringIO(newline='')
    writer = csv.DictWriter(output, fieldnames=list(result[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(result)
    return output.getvalue(), result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    output, result = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8-sig') != output:
            raise SystemExit('Quaternion audit missing or stale; regenerate it.')
    else:
        OUTPUT.write_text(output, encoding='utf-8-sig', newline='')
    affected = [r for r in result if r['negative_adjacent_dots']]
    print(f'{len(result)} clips checked; {len(affected)} clips in '
          f'{len({r["package"] for r in affected})} packages have negative adjacent quaternion dots. '
          'HOI4 interpolation and visual impact are unverified.')


if __name__ == '__main__':
    main()
