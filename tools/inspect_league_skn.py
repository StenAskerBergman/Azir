"""Inspect a League SKN 2.1 mesh and optionally export its static geometry.

This diagnostic ignores skinning, animation and materials. It is not a game
asset conversion. Based on LeagueToolkit's skinned mesh reader.
"""
import argparse
import math
from pathlib import Path
import struct


def read(path):
    data = path.read_bytes()
    if len(data) < 20:
        raise ValueError('truncated header')
    magic, major, minor, count = struct.unpack_from('<IHHI', data)
    if (magic, major, minor) != (0x00112233, 2, 1):
        raise ValueError('only SKN 2.1 is supported')
    if not 1 <= count <= 128 or 12 + 80 * count + 8 > len(data):
        raise ValueError('invalid range count')
    ranges = []
    offset = 12
    for _ in range(count):
        name = data[offset:offset + 64].split(b'\0', 1)[0].decode('ascii')
        start_v, count_v, start_i, count_i = struct.unpack_from('<4I', data, offset + 64)
        ranges.append((name, start_v, count_v, start_i, count_i))
        offset += 80
    n_indices, n_vertices = struct.unpack_from('<2I', data, offset)
    offset += 8
    if not n_vertices or not n_indices or n_indices % 3 or n_vertices > 65535:
        raise ValueError('invalid vertex or index count')
    if offset + n_indices * 2 + n_vertices * 52 + 12 != len(data):
        raise ValueError('unexpected file length')
    indices = struct.unpack_from(f'<{n_indices}H', data, offset)
    offset += n_indices * 2
    vertices = []
    for i in range(n_vertices):
        pos = struct.unpack_from('<3f', data, offset + i * 52)
        uv = struct.unpack_from('<2f', data, offset + i * 52 + 44)
        if not all(math.isfinite(x) for x in (*pos, *uv)):
            raise ValueError('non-finite vertex data')
        vertices.append((pos, uv))
    for name, start_v, count_v, start_i, count_i in ranges:
        if (start_v + count_v > n_vertices or start_i + count_i > n_indices
                or count_i % 3 or any(not start_v <= j < start_v + count_v
                                      for j in indices[start_i:start_i + count_i])):
            raise ValueError(f'invalid submesh range or index: {name}')
    return ranges, indices, vertices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--obj', type=Path)
    args = parser.parse_args()
    ranges, indices, vertices = read(args.source)
    if args.obj:
        with args.obj.open('x', encoding='utf-8', newline='\n') as out:
            out.write('# Diagnostic static geometry; skinning and materials omitted.\n')
            for pos, _ in vertices:
                out.write('v %.9g %.9g %.9g\n' % pos)
            for _, uv in vertices:
                out.write('vt %.9g %.9g\n' % uv)
            for index in range(0, len(indices), 3):
                a, b, c = (n + 1 for n in indices[index:index + 3])
                out.write(f'f {a}/{a} {b}/{b} {c}/{c}\n')
    print(f'{len(vertices)} vertices, {len(indices) // 3} triangles, {len(ranges)} ranges; '
          'static geometry only, skinning and material unverified')


if __name__ == '__main__':
    main()
