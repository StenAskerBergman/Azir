"""Inventory GLB files at the model archive root, outside Champions/.

Names and embedded animation counts are source leads, not identity, skin,
country, conversion, or in-game availability. Subdirectories are out of scope.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import struct

ROOT = Path('E:/Downloads/League Universe/3D Models + Animations')
OUTPUT = Path(__file__).resolve().parents[1] / 'documentation/Runeterra Character Catalog - root model sources.csv'


def render():
    if not ROOT.is_dir():
        raise SystemExit(f'Model archive unavailable: {ROOT}')
    output = io.StringIO(newline='')
    fields = ['source', 'size_bytes', 'sha256', 'meshes', 'skins', 'materials',
              'animations', 'material_names', 'review']
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator='\n')
    writer.writeheader()
    paths = sorted((p for p in ROOT.iterdir() if p.is_file() and p.suffix.lower() == '.glb'),
                   key=lambda p: p.name.casefold())
    for path in paths:
        raw = path.read_bytes()
        if len(raw) < 20:
            raise ValueError(f'Truncated GLB: {path}')
        magic, version, total, length, chunk_type = struct.unpack_from('<4sIIII', raw)
        if magic != b'glTF' or version != 2 or total != len(raw) or chunk_type != 0x4e4f534a or 20 + length > len(raw):
            raise ValueError(f'Invalid GLB header or JSON chunk: {path}')
        data = json.loads(raw[20:20 + length])
        writer.writerow({'source': str(path), 'size_bytes': len(raw),
                         'sha256': hashlib.sha256(raw).hexdigest(),
                         'meshes': len(data.get('meshes', [])), 'skins': len(data.get('skins', [])),
                         'materials': len(data.get('materials', [])),
                         'animations': len(data.get('animations', [])),
                         'material_names': ' | '.join(m.get('name', '') for m in data.get('materials', [])),
                         'review': 'source lead only; identity, selected appearance, mapping and native behavior unverified'})
    return output.getvalue(), len(paths)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content, count = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8-sig') != content:
            raise SystemExit('Root model inventory is stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8', newline='')
    print(f'{count} archive-root GLBs inventoried; this excludes subdirectories and does not prove identity or usability.')
