"""Fingerprint unresolved zero tangents and compare nearby source GLB normals.

This is geometric evidence, not a source-vertex identity guarantee or an
in-game rendering test. PDX-to-source matching assumes the observed Z flip.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import struct
import sys
import types

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = Path('E:/Downloads/League Universe/3D Models + Animations/Champions')
OUTPUT = ROOT / 'documentation/Runeterra Character Catalog - zero tangent source audit.json'
CASES = (('FRT_braum', 'Braum.glb'), ('FRT_olaf', 'Olaf.glb'), ('ION_xayah', 'Xayah.glb'))

lib = types.ModuleType('io_pdx_mesh')
lib.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
sys.modules['io_pdx_mesh'] = lib
from io_pdx_mesh.pdx_data import read_meshfile


def digest(data):
    return hashlib.sha256(data).hexdigest()


def norm(vector):
    return math.sqrt(sum(value * value for value in vector))


def source_data(data):
    magic, version, length, json_len, chunk = struct.unpack_from('<4sIII4s', data)
    if (magic, version, length, chunk) != (b'glTF', 2, len(data), b'JSON'):
        raise ValueError('Unexpected source GLB header')
    document = json.loads(data[20:20 + json_len])
    start = 20 + json_len
    bin_len, bin_type = struct.unpack_from('<I4s', data, start)
    if bin_type != b'BIN\0':
        raise ValueError('Missing GLB binary chunk')
    binary = data[start + 8:start + 8 + bin_len]

    def vectors(index):
        accessor = document['accessors'][index]
        if accessor['componentType'] != 5126 or accessor['type'] != 'VEC3':
            raise ValueError('Expected float VEC3 source data')
        view = document['bufferViews'][accessor['bufferView']]
        if view.get('buffer', 0) != 0:
            raise ValueError('Unexpected external GLB buffer')
        offset = view.get('byteOffset', 0) + accessor.get('byteOffset', 0)
        stride = view.get('byteStride', 12)
        return [struct.unpack_from('<fff', binary, offset + i*stride)
                for i in range(accessor['count'])]

    result = []
    for mesh in document['meshes']:
        for primitive in mesh['primitives']:
            attributes = primitive['attributes']
            positions, normals = vectors(attributes['POSITION']), vectors(attributes['NORMAL'])
            if len(positions) != len(normals):
                raise ValueError('Source positions and normals differ in length')
            result.extend(zip(positions, normals))
    return result


def render():
    results = []
    for stem, source_name in CASES:
        mesh_path = ROOT / 'gfx/models/units' / stem.lower() / (stem + '.mesh')
        source_path = ARCHIVE / source_name
        mesh_bytes, source_bytes = mesh_path.read_bytes(), source_path.read_bytes()
        source = source_data(source_bytes)
        entries = []
        for part_index, part in enumerate(read_meshfile(str(mesh_path)).iter('mesh'), 1):
            positions, normals, uvs = part.attrib['p'], part.attrib['n'], part.attrib['u0']
            tangents, triangles = part.attrib.get('ta', []), part.attrib['tri']
            if tangents and len(tangents) != 4 * (len(positions) // 3):
                raise ValueError(f'{stem}: malformed tangent array')
            for offset in range(0, len(tangents), 4):
                if sum(tangents[offset + axis] ** 2 for axis in range(3)) >= 1e-12:
                    continue
                vertex = offset // 4
                position = positions[3*vertex:3*vertex + 3]
                normal = normals[3*vertex:3*vertex + 3]
                nearest = min(range(len(source)), key=lambda i: sum(
                    (position[k] - (source[i][0][k] if k != 2 else -source[i][0][k])) ** 2
                    for k in range(3)))
                source_position, source_normal = source[nearest]
                reflected_position = [source_position[0], source_position[1], -source_position[2]]
                reflected_normal = [source_normal[0], source_normal[1], -source_normal[2]]
                distance = norm([position[k] - reflected_position[k] for k in range(3)])
                normal_dot = sum(normal[k]*reflected_normal[k] for k in range(3)) / (norm(normal)*norm(reflected_normal))
                face_dots = []
                for i in range(0, len(triangles), 3):
                    face = triangles[i:i + 3]
                    if vertex not in face:
                        continue
                    points = [positions[3*v:3*v + 3] for v in face]
                    a = [points[1][k]-points[0][k] for k in range(3)]
                    b = [points[2][k]-points[0][k] for k in range(3)]
                    cross = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]
                    area = norm(cross)
                    face_dots.append(None if area < 1e-12 else
                                     sum(cross[k]*normal[k] for k in range(3)) / (area*norm(normal)))
                # Coincident positions can be UV seams, so a tangent at the
                # same position is a candidate for review, not a safe copy.
                coincident = []
                for other in range(len(positions) // 3):
                    if other == vertex or positions[3*other:3*other + 3] != position:
                        continue
                    other_tangent = tangents[4*other:4*other + 3]
                    if norm(other_tangent) < 1e-6:
                        continue
                    other_normal = normals[3*other:3*other + 3]
                    coincident.append({
                        'vertex': other,
                        'uv_distance': norm([uvs[2*vertex + k] - uvs[2*other + k] for k in range(2)]),
                        'normal_dot': sum(normal[k]*other_normal[k] for k in range(3)) / (norm(normal)*norm(other_normal)),
                        'stored_handedness': tangents[4*other + 3],
                        'tangent_direction': [value / norm(other_tangent) for value in other_tangent],
                    })
                entries.append({'material_mesh': part_index, 'vertex': vertex,
                                'stored_handedness': tangents[offset + 3],
                                'nearest_reflected_source_index': nearest,
                                'nearest_source_distance': distance,
                                'source_normal_dot': normal_dot,
                                'incident_face_normal_dots': face_dots,
                                'coincident_nonzero_tangent_vertices': coincident})
        results.append({'package': stem, 'mesh_sha256': digest(mesh_bytes),
                        'source_glb_sha256': digest(source_bytes), 'zero_tangents': entries})
    return json.dumps({'limits': 'Nearest reflected source position is a lead, not proven vertex identity; shader, handedness, playback and in-game appearance are unverified.',
                       'results': results}, indent=2) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            raise SystemExit('Zero-tangent source audit is missing or stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8', newline='')
    print('Zero-tangent source audit checked for Braum, Olaf and Xayah; native behavior unverified.')


if __name__ == '__main__':
    main()
