"""Reconstruct two Karthus tangents from unambiguous UV geometry.

Only tangent xyz changes. The backup contains before/after meshes and the
checks used; actual shader rendering and animation remain unverified.
"""
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import struct
import sys
import tempfile
import types
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'gfx/models/units/shi_karthus/SHI_karthus.mesh'
ARCHIVE = ROOT / 'output/karthus-zero-tangent-repair-2026-11-29.zip'
VERTICES = (1, 5)

lib = types.ModuleType('io_pdx_mesh')
lib.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
sys.modules['io_pdx_mesh'] = lib
from io_pdx_mesh.pdx_data import read_meshfile, write_meshfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def unit(vector):
    length = math.sqrt(sum(x * x for x in vector))
    if not math.isfinite(length) or length < 1e-12:
        raise ValueError('Cannot normalize a zero or non-finite vector')
    return [x / length for x in vector]


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


def project(vector, normal):
    normal = unit(normal)
    projection = dot(vector, normal)
    return unit([vector[i] - projection * normal[i] for i in range(3)])


def main():
    if ARCHIVE.exists():
        raise SystemExit('Recovery archive already exists; do not overwrite it')
    original = TARGET.read_bytes()
    candidate = copy.deepcopy(read_meshfile(str(TARGET)))
    meshes = list(candidate.iter('mesh'))
    if len(meshes) != 3:
        raise SystemExit('Unexpected material-mesh count')
    mesh = meshes[0]
    positions, normals, uvs, tangents, triangles = (mesh.attrib[k] for k in ('p', 'n', 'u0', 'ta', 'tri'))
    actual = [i // 4 for i in range(0, len(tangents), 4)
              if sum(tangents[i + k] ** 2 for k in range(3)) < 1e-12]
    if actual != list(VERTICES):
        raise SystemExit(f'Unexpected zero-tangent vertices: {actual}')
    evidence = []
    for index in VERTICES:
        faces = [triangles[i:i + 3] for i in range(0, len(triangles), 3)
                 if index in triangles[i:i + 3]]
        if len(faces) != 1:
            raise SystemExit(f'Vertex {index} does not have exactly one incident triangle')
        face = faces[0]
        points = [positions[3*v:3*v + 3] for v in face]
        tex = [uvs[2*v:2*v + 2] for v in face]
        e1 = [points[1][k] - points[0][k] for k in range(3)]
        e2 = [points[2][k] - points[0][k] for k in range(3)]
        du1, dv1 = tex[1][0] - tex[0][0], tex[1][1] - tex[0][1]
        du2, dv2 = tex[2][0] - tex[0][0], tex[2][1] - tex[0][1]
        determinant = du1 * dv2 - dv1 * du2
        if abs(determinant) < 1e-10:
            raise SystemExit(f'Degenerate UV triangle for vertex {index}')
        raw = [(e1[k]*dv2 - e2[k]*dv1) / determinant for k in range(3)]
        bitangent = [(e2[k]*du1 - e1[k]*du2) / determinant for k in range(3)]
        neighbor_dots = []
        for vertex in face:
            normal = unit(normals[3*vertex:3*vertex + 3])
            derived = project(raw, normal)
            expected_sign = 1 if dot(cross(normal, derived), bitangent) >= 0 else -1
            if tangents[4*vertex + 3] != expected_sign:
                raise SystemExit(f'Handedness conflict at vertex {vertex}')
            if vertex != index:
                agreement = dot(derived, unit(tangents[4*vertex:4*vertex + 3]))
                if agreement < 0.99999:
                    raise SystemExit(f'Neighbor tangent disagreement at vertex {vertex}')
                neighbor_dots.append(agreement)
        fixed = [struct.unpack('<f', struct.pack('<f', value))[0]
                 for value in project(raw, normals[3*index:3*index + 3])]
        tangents[4*index:4*index + 3] = fixed
        evidence.append({'vertex': index, 'triangle': face, 'uv_determinant': determinant,
                         'neighbor_dots': neighbor_dots, 'handedness': tangents[4*index + 3]})
    with tempfile.TemporaryDirectory(dir=TARGET.parent) as directory:
        staged = Path(directory) / TARGET.name
        write_meshfile(str(staged), candidate)
        if ET.tostring(read_meshfile(str(staged))) != ET.tostring(candidate):
            raise SystemExit('Staged mesh differs from intended tangent-only edit')
        updated = staged.read_bytes()
        metadata = {'original_sha256': sha(original), 'corrected_sha256': sha(updated),
                    'vertices': evidence, 'limits': 'Geometry-derived tangent-only repair; native rendering remains unverified.'}
        ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(ARCHIVE, 'x', zipfile.ZIP_DEFLATED) as archive:
            archive.writestr('before/SHI_karthus.mesh', original)
            archive.writestr('after/SHI_karthus.mesh', updated)
            archive.writestr('evidence.json', json.dumps(metadata, indent=2) + '\n')
        with zipfile.ZipFile(ARCHIVE) as archive:
            if archive.testzip() or sha(archive.read('before/SHI_karthus.mesh')) != sha(original) or sha(archive.read('after/SHI_karthus.mesh')) != sha(updated):
                raise SystemExit('Recovery archive failed verification')
        if sha(TARGET.read_bytes()) != sha(original):
            raise SystemExit('Live mesh changed during repair; candidate was not installed')
        os.replace(staged, TARGET)
    if sha(TARGET.read_bytes()) != sha(updated):
        raise SystemExit('Installed mesh differs from verified candidate')
    print('Repaired two Karthus tangents; before/after archive:', ARCHIVE)
    print('Native rendering and animation remain unverified.')


if __name__ == '__main__':
    main()
