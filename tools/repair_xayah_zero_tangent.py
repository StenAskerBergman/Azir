"""Repair Xayah's zero tangent from its incident UV geometry, with recovery.

Only one tangent's xyz and handedness change. Static evidence does not prove
native shading, animation, or which side of a degenerate UV seam should win.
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
TARGET = ROOT / 'gfx/models/units/ion_xayah/ION_xayah.mesh'
ARCHIVE = ROOT / 'output/xayah-zero-tangent-repair-2026-11-29.zip'
EXPECTED_SHA = '4116ce78a3b8024479668fbd8cfc43799b6862cd4d3a6b6130b3a2443fd5ae42'
VERTEX = 3286

lib = types.ModuleType('io_pdx_mesh')
lib.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
sys.modules['io_pdx_mesh'] = lib
from io_pdx_mesh.pdx_data import read_meshfile, write_meshfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]


def unit(v):
    length = math.sqrt(dot(v, v))
    if not math.isfinite(length) or length < 1e-12:
        raise ValueError('Cannot normalize a zero or non-finite vector')
    return [x/length for x in v]


def sub(a, b):
    return [x-y for x, y in zip(a, b)]


def scale(v, factor):
    return [x*factor for x in v]


def main():
    if ARCHIVE.exists():
        raise SystemExit('Recovery archive already exists; do not overwrite it')
    original = TARGET.read_bytes()
    if sha(original) != EXPECTED_SHA:
        raise SystemExit('Xayah mesh changed since the geometry review')
    candidate = copy.deepcopy(read_meshfile(str(TARGET)))
    part = next(candidate.iter('mesh'))
    p, n, uv, t, triangles = (part.attrib[key] for key in ('p', 'n', 'u0', 'ta', 'tri'))
    if t[4*VERTEX:4*VERTEX+4] != [0.0, 0.0, 0.0, 1.0]:
        raise SystemExit('Unexpected original tangent or handedness')
    normal = unit(n[3*VERTEX:3*VERTEX+3])
    faces, neighbors = [], set()
    for i in range(0, len(triangles), 3):
        face = triangles[i:i+3]
        if VERTEX not in face:
            continue
        x, y, z = face
        point = lambda v: p[3*v:3*v+3]
        tex = lambda v: uv[2*v:2*v+2]
        e1, e2 = sub(point(y), point(x)), sub(point(z), point(x))
        du1, dv1 = sub(tex(y), tex(x))
        du2, dv2 = sub(tex(z), tex(x))
        determinant = du1*dv2-dv1*du2
        if abs(determinant) < 1e-10:
            raise SystemExit('Incident UV triangle is degenerate')
        area = math.sqrt(dot(cross(e1, e2), cross(e1, e2))) / 2
        raw = scale(sub(scale(e1, dv2), scale(e2, dv1)), 1/determinant)
        bitangent = scale(sub(scale(e2, du1), scale(e1, du2)), 1/determinant)
        tangent = unit(sub(raw, scale(normal, dot(raw, normal))))
        orientation = dot(cross(normal, tangent), unit(bitangent))
        faces.append((face, area, determinant, tangent, orientation))
        neighbors.update(set(face)-{VERTEX})
    substantial = [face for face in faces if face[1] > 1e-4]
    if len(faces) != 9 or len(substantial) != 8 or any(f[2] >= 0 or f[4] > -0.7 for f in substantial):
        raise SystemExit('Incident faces do not match the reviewed tangent evidence')
    if any(t[4*v+3] != -1.0 for v in neighbors):
        raise SystemExit('Adjacent vertex handedness changed')
    direction = unit([sum(face[1]*face[3][k] for face in faces) for k in range(3)])
    if any(dot(direction, unit(t[4*v:4*v+3])) < 0.77 for v in neighbors):
        raise SystemExit('Reconstructed tangent disagrees with an adjacent vertex')
    if dot(direction, [0.1157400623, -0.9357951597, -0.3330039896]) < 0.999999:
        raise SystemExit('Reconstructed tangent differs from independent review')
    fixed = [struct.unpack('<f', struct.pack('<f', x))[0] for x in direction]
    t[4*VERTEX:4*VERTEX+4] = fixed + [-1.0]
    evidence = [{'indices': f[0], 'area': f[1], 'uv_determinant': f[2],
                 'orientation': f[4], 'direction_dot': dot(direction, f[3])} for f in faces]
    with tempfile.TemporaryDirectory(dir=TARGET.parent) as directory:
        staged = Path(directory) / TARGET.name
        write_meshfile(str(staged), candidate)
        if ET.tostring(read_meshfile(str(staged))) != ET.tostring(candidate):
            raise SystemExit('Staged mesh differs from the intended tangent edit')
        updated = staged.read_bytes()
        metadata = {'original_sha256': sha(original), 'corrected_sha256': sha(updated),
                    'vertex': VERTEX, 'replacement': fixed + [-1.0], 'faces': evidence,
                    'limits': 'One near-degenerate seam face disagrees; native shading remains unverified.'}
        ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(ARCHIVE, 'x', zipfile.ZIP_DEFLATED) as archive:
            archive.writestr('before/ION_xayah.mesh', original)
            archive.writestr('after/ION_xayah.mesh', updated)
            archive.writestr('evidence.json', json.dumps(metadata, indent=2) + '\n')
        with zipfile.ZipFile(ARCHIVE) as archive:
            if archive.testzip() or sha(archive.read('before/ION_xayah.mesh')) != sha(original) or sha(archive.read('after/ION_xayah.mesh')) != sha(updated):
                raise SystemExit('Recovery archive failed verification')
        if sha(TARGET.read_bytes()) != sha(original):
            raise SystemExit('Live mesh changed during repair; candidate not installed')
        os.replace(staged, TARGET)
    if sha(TARGET.read_bytes()) != sha(updated):
        raise SystemExit('Installed mesh differs from verified candidate')
    print('Repaired Xayah vertex 3286 tangent; verified recovery archive:', ARCHIVE)
    print('Native shading and animation remain unverified.')


if __name__ == '__main__':
    main()
