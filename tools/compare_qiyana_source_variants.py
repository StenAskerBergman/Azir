"""Compare selected named GLB scale channels in two Qiyana source files.

This checks accessor bytes, not full animation equivalence or appearance.
"""
import argparse
import hashlib
import json
from pathlib import Path
import struct

ARCHIVE = Path('E:/Downloads/League Universe/3D Models + Animations')
OUTPUT = Path(__file__).resolve().parents[1] / 'documentation/Runeterra Character Catalog - Qiyana root source comparison.json'
ACTIONS = ('Qiyana_Base_Idle.anm', 'Run_Base', 'Death', 'Qiyana_Base_Attack3.anm')


def load(path):
    raw = path.read_bytes()
    magic, version, total, length, kind = struct.unpack_from('<4sIIII', raw)
    if magic != b'glTF' or version != 2 or total != len(raw) or kind != 0x4e4f534a:
        raise ValueError(f'Invalid GLB: {path}')
    doc = json.loads(raw[20:20 + length])
    offset = 20 + length
    binary_length, binary_kind = struct.unpack_from('<II', raw, offset)
    if binary_kind != 0x004e4942 or offset + 8 + binary_length != len(raw):
        raise ValueError(f'Invalid GLB binary chunk: {path}')
    return raw, doc, raw[offset + 8:]


def accessor(doc, binary, index):
    a = doc['accessors'][index]
    if 'sparse' in a or 'bufferView' not in a:
        raise ValueError('Sparse or missing buffer views need explicit handling')
    view = doc['bufferViews'][a['bufferView']]
    if view.get('buffer', 0) != 0:
        raise ValueError('External buffers are not supported')
    width = {'SCALAR': 1, 'VEC3': 3}[a['type']] * {5126: 4}[a['componentType']]
    stride = view.get('byteStride', width)
    start = view.get('byteOffset', 0) + a.get('byteOffset', 0)
    end = start + (a['count'] - 1) * stride + width if a['count'] else start
    if end > view.get('byteOffset', 0) + view['byteLength'] or end > len(binary):
        raise ValueError('Accessor exceeds its view')
    data = b''.join(binary[start + i * stride:start + i * stride + width] for i in range(a['count']))
    return (a['type'], a['componentType'], a['count'], hashlib.sha256(data).hexdigest())


def scales(doc, binary, name):
    matches = [a for a in doc.get('animations', []) if a.get('name') == name]
    if len(matches) != 1:
        raise ValueError(f'Expected one action named {name}')
    action = matches[0]
    result = {}
    for channel in action['channels']:
        target = channel['target']
        if target['path'] != 'scale':
            continue
        node = doc['nodes'][target['node']].get('name', '')
        if not node or node in result:
            raise ValueError(f'Missing or duplicate scale node in {name}: {node}')
        sampler = action['samplers'][channel['sampler']]
        result[node] = (accessor(doc, binary, sampler['input']), accessor(doc, binary, sampler['output']),
                        sampler.get('interpolation', 'LINEAR'))
    return result


def render():
    paths = [ARCHIVE / 'qiyana.glb', ARCHIVE / 'Champions/Qiyana.glb']
    first, second = [load(path) for path in paths]
    details = {}
    for name in ACTIONS:
        a, b = scales(first[1], first[2], name), scales(second[1], second[2], name)
        common = a.keys() & b.keys()
        details[name] = {'root_scale_channels': len(a), 'champion_scale_channels': len(b),
                         'same_node_names': a.keys() == b.keys(),
                         'matching_input_output_and_interpolation': sum(a[k] == b[k] for k in common)}
    result = {'sources': [{'path': str(p), 'sha256': hashlib.sha256(item[0]).hexdigest(),
                            'material_names': [m.get('name', '') for m in item[1].get('materials', [])]}
                           for p, item in zip(paths, (first, second))],
              'selected_actions': details,
              'scope': 'Scale channels only; no claim about rotation, translation, geometry, appearance or runtime.'}
    return json.dumps(result, indent=2) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            raise SystemExit('Qiyana source comparison is stale')
        print('Qiyana source comparison matches current files')
    else:
        OUTPUT.write_text(content, encoding='utf-8')
        print('Wrote Qiyana source comparison')


if __name__ == '__main__':
    main()
