"""Index GLB material and mesh names as appearance-review leads.

Naming is not a definitive skin identification. Preserve source filenames and
inspect the model visually before approving a particular appearance.
"""
import csv
import json
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
ARCHIVE = Path('E:/Downloads/League Universe/3D Models + Animations/Champions')
VARIANT = re.compile(r'(?i)(?:skin[_ -]?(?:0*[1-9]\d*)|frostblade|project|star.?guardian|arcade)')


def inspect(path):
    with path.open('rb') as f:
        header = f.read(20)
        if len(header) != 20:
            raise ValueError('short header')
        magic, version, total, length, chunk = struct.unpack('<4sIIII', header)
        if magic != b'glTF' or version != 2 or chunk != 0x4e4f534a:
            raise ValueError('not a GLB v2 JSON chunk')
        document = json.loads(f.read(length).decode('utf-8'))
    names = [x.get('name', '') for x in document.get('materials', [])]
    meshes = [x.get('name', '') for x in document.get('meshes', [])]
    signals = [name for name in names + meshes if VARIANT.search(name)]
    return names, meshes, signals


def main():
    rows = []
    for path in sorted(ARCHIVE.glob('*.glb')):
        try:
            materials, meshes, signals = inspect(path)
            error = ''
        except (OSError, ValueError, json.JSONDecodeError, struct.error) as exc:
            materials, meshes, signals, error = [], [], [], str(exc)
        rows.append({'champion_filename': path.stem, 'source_glb': str(path),
                     'materials': ' | '.join(materials), 'meshes': ' | '.join(meshes),
                     'variant_name_signals': ' | '.join(signals), 'read_error': error,
                     'status': 'unreviewed: names are leads, not proof of default or alternate appearance'})
    output = DOC / 'Runeterra Character Catalog - model appearance leads.csv'
    with output.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f'{len(rows)} GLBs; {sum(bool(r["variant_name_signals"]) for r in rows)} with variant-name signals; '
          f'{sum(bool(r["read_error"]) for r in rows)} read errors')


if __name__ == '__main__':
    main()
