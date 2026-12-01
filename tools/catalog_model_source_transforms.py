"""Inventory source GLB mesh and joint transform determinants.

Negative determinants are reflection leads, not proof of an incorrect
conversion or HOI4 appearance. Animated transforms, inverse bind matrices,
exporter choices and runtime coordinate conventions require separate checks.
"""
import argparse
import csv
import io
import json
from pathlib import Path
import struct

ROOT = Path('E:/Downloads/League Universe/3D Models + Animations')
OUTPUT = Path(__file__).resolve().parents[1] / 'documentation/Runeterra Character Catalog - source transform leads.csv'


def determinant(node):
    if 'matrix' in node:
        m = node['matrix']
        if len(m) != 16:
            raise ValueError('Invalid node matrix')
        a, b, c, d, e, f, g, h, i = (m[0], m[4], m[8], m[1], m[5], m[9], m[2], m[6], m[10])
        return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
    x, y, z = node.get('scale', [1, 1, 1])
    return x*y*z


def load(path):
    with path.open('rb') as f:
        header = f.read(20)
        if len(header) != 20:
            raise ValueError('Truncated GLB')
        magic, version, total, length, kind = struct.unpack('<4sIIII', header)
        if magic != b'glTF' or version != 2 or total != path.stat().st_size or kind != 0x4e4f534a:
            raise ValueError('Invalid GLB header')
        return json.loads(f.read(length))


def render():
    if not (ROOT / 'Champions').is_dir():
        raise SystemExit('Champion model archive unavailable')
    paths = sorted([*ROOT.glob('*.glb'), *(ROOT / 'Champions').glob('*.glb')],
                   key=lambda p: str(p).casefold())
    out = io.StringIO(newline='')
    fields = ['source', 'mesh_node', 'mesh_global_determinant', 'mesh_handedness',
              'skin', 'joints', 'negative_joint_transforms', 'zero_joint_transforms', 'review']
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator='\n')
    writer.writeheader()
    rows = reflected = 0
    for path in paths:
        doc = load(path)
        nodes = doc.get('nodes', [])
        parents = {}
        for index, node in enumerate(nodes):
            for child in node.get('children', []):
                if child in parents:
                    raise ValueError(f'{path}: node has multiple parents: {child}')
                parents[child] = index
        cache = {}

        def world(index, visiting=frozenset()):
            if index in cache:
                return cache[index]
            if index in visiting or not 0 <= index < len(nodes):
                raise ValueError(f'{path}: invalid node hierarchy at {index}')
            parent = parents.get(index)
            value = determinant(nodes[index]) * (world(parent, visiting | {index}) if parent is not None else 1)
            cache[index] = value
            return value

        for index, node in enumerate(nodes):
            if 'mesh' not in node:
                continue
            value = world(index)
            hand = 'negative' if value < 0 else 'positive' if value > 0 else 'zero'
            skin_index = node.get('skin')
            joints = doc['skins'][skin_index]['joints'] if skin_index is not None else []
            determinants = [world(joint) for joint in joints]
            reflected += hand == 'negative'
            rows += 1
            writer.writerow({'source': str(path), 'mesh_node': node.get('name', f'node:{index}'),
                             'mesh_global_determinant': format(value, '.12g'), 'mesh_handedness': hand,
                             'skin': '' if skin_index is None else skin_index, 'joints': len(joints),
                             'negative_joint_transforms': sum(v < 0 for v in determinants),
                             'zero_joint_transforms': sum(v == 0 for v in determinants),
                             'review': 'source transform lead only; conversion and native handedness unverified'})
    return out.getvalue(), len(paths), rows, reflected


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content, files, rows, reflected = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8-sig') != content:
            raise SystemExit('Source transform report is stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8', newline='')
    print(f'{files} GLBs, {rows} mesh nodes, {reflected} negative global determinants; source leads only.')
