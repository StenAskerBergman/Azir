"""Export a League 3.2 static SCB mesh to a diagnostic OBJ.

Based on LeagueToolkit's static mesh reader; this does not resolve effect
materials, textures, skeletons or animation. Output must not already exist.
"""
import argparse
import math
import struct
from pathlib import Path


def export(source, destination):
    data = source.read_bytes()
    if len(data) < 192 or data[:8] != b'r3d2Mesh':
        raise ValueError('not an SCB mesh')
    version = struct.unpack_from('<HH', data, 8)
    if version != (3, 2):
        raise ValueError(f'unsupported SCB version {version}')
    vertices, faces, flags = struct.unpack_from('<iiI', data, 140)
    colors, = struct.unpack_from('<I', data, 176)
    if not (0 < vertices < 1_000_000 and 0 < faces < 2_000_000 and colors in (0, 1)):
        raise ValueError('invalid counts or vertex-color flag')
    start = 180
    face_start = start + vertices * 12 + (vertices * 4 if colors else 0) + 12
    face_end = face_start + faces * 100
    if face_end > len(data):
        raise ValueError('truncated vertex or face data')
    lines = ['# Diagnostic mesh; materials and effect behavior not resolved']
    for i in range(vertices):
        pos = struct.unpack_from('<3f', data, start + i * 12)
        if not all(math.isfinite(x) for x in pos):
            raise ValueError(f'non-finite vertex {i}')
        lines.append('v ' + ' '.join(str(x) for x in pos))
    records = []
    for i in range(faces):
        offset = face_start + i * 100
        indices = struct.unpack_from('<3I', data, offset)
        if any(index >= vertices for index in indices):
            raise ValueError(f'out-of-range face index {i}')
        uvs = struct.unpack_from('<6f', data, offset + 76)
        if not all(math.isfinite(x) for x in uvs):
            raise ValueError(f'non-finite UV {i}')
        for j in range(3):
            lines.append(f'vt {uvs[j]} {uvs[j + 3]}')
        records.append(indices)
    for i, indices in enumerate(records):
        lines.append('f ' + ' '.join(f'{index + 1}/{3 * i + j + 1}' for j, index in enumerate(indices)))
    with destination.open('x', encoding='utf-8', newline='\n') as output:
        output.write('\n'.join(lines) + '\n')
    print(f'{source.name}: SCB {version[0]}.{version[1]}, {vertices} vertices, {faces} faces, flags {flags}; wrote {destination}')
    print('Diagnostic geometry only; orientation, materials and attachment are unverified.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    export(args.source, args.destination)


if __name__ == '__main__':
    main()
