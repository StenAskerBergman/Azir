"""Replace four undefined Nidalee cougar tangent frames with UV-V fallbacks.

These are finite frames, not recovered authored tangents: the source UVs have
rank one. Preserve before/after meshes and inspect native appearance later.
"""
import copy
import json
import math
import os
from pathlib import Path
import struct
import tempfile
import xml.etree.ElementTree as ET
import zipfile

from repair_xayah_zero_tangent import cross, dot, read_meshfile, scale, sha, sub, unit, write_meshfile

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'gfx/models/units/ixt_nidalee_cougar/IXT_nidalee_cougar.mesh'
ARCHIVE = ROOT / 'output/nidalee-cougar-tangent-repair-2026-11-29.zip'
EXPECTED = 'df1b7c4fd62a7de26af36553978422b084a099c490cacb56c12cbe05ebde5e08'
VERTICES = (3, 4, 5, 290)


def length(v):
    return math.sqrt(dot(v, v))


def main():
    if ARCHIVE.exists():
        raise SystemExit('Recovery archive already exists; do not overwrite it')
    original = TARGET.read_bytes()
    if sha(original) != EXPECTED:
        raise SystemExit('Nidalee cougar mesh changed since the geometry review')
    candidate = copy.deepcopy(read_meshfile(str(TARGET)))
    part = next(candidate.iter('mesh'))
    p, n, uv, t, triangles = (part.attrib[key] for key in ('p', 'n', 'u0', 'ta', 'tri'))
    evidence = []
    for vertex in VERTICES:
        faces = [triangles[i:i+3] for i in range(0, len(triangles), 3)
                 if vertex in triangles[i:i+3]]
        if len(faces) != 1:
            raise SystemExit(f'Vertex {vertex} does not have exactly one incident triangle')
        face = faces[0]
        points = [p[3*v:3*v+3] for v in face]
        tex = [uv[2*v:2*v+2] for v in face]
        if len({value[0] for value in tex}) != 1:
            raise SystemExit(f'Vertex {vertex} no longer lies on a constant-U face')
        mean_p = [sum(point[k] for point in points)/3 for k in range(3)]
        mean_v = sum(value[1] for value in tex)/3
        dv = [value[1]-mean_v for value in tex]
        denom = sum(value*value for value in dv)
        if denom < 1e-12:
            raise SystemExit(f'Vertex {vertex} has no usable V variation')
        centered = [sub(point, mean_p) for point in points]
        bitangent = [sum(dv[j]*centered[j][k] for j in range(3))/denom for k in range(3)]
        residual = math.sqrt(sum(length(sub(centered[j], scale(bitangent, dv[j])))**2 for j in range(3)))
        scale_size = math.sqrt(sum(length(value)**2 for value in centered))
        normal = unit(n[3*vertex:3*vertex+3])
        projected = sub(bitangent, scale(normal, dot(bitangent, normal)))
        if residual/scale_size > 2e-5 or length(projected)/length(bitangent) < 0.99:
            raise SystemExit(f'Vertex {vertex} has an unstable UV-V fit')
        previous = t[4*vertex:4*vertex+4]
        if previous[3] != -1.0 or length(cross(normal, unit(previous[:3]))) >= 0.001:
            raise SystemExit(f'Vertex {vertex} does not match the reviewed near-parallel frame')
        direction = scale(unit(cross(unit(projected), normal)), previous[3])
        expected = ([0, -0.9971525512, 0.0754108062] if vertex != 290 else
                    [0.0000114118725, 0.9971525511, -0.0754108062])
        if dot(direction, expected) < 0.999999:
            raise SystemExit(f'Vertex {vertex} differs from the independent fit')
        fixed = [struct.unpack('<f', struct.pack('<f', x))[0] for x in direction]
        t[4*vertex:4*vertex+3] = fixed
        evidence.append({'vertex': vertex, 'face': face, 'relative_fit_residual': residual/scale_size,
                         'original': previous, 'replacement': fixed + [previous[3]]})
    with tempfile.TemporaryDirectory(dir=TARGET.parent) as directory:
        staged = Path(directory)/TARGET.name
        write_meshfile(str(staged), candidate)
        if ET.tostring(read_meshfile(str(staged))) != ET.tostring(candidate):
            raise SystemExit('Staged mesh differs from intended tangent-only edit')
        updated = staged.read_bytes()
        receipt = {'original_sha256': sha(original), 'corrected_sha256': sha(updated), 'vertices': evidence,
                   'limits': 'Rank-one UV fallback, not an authored tangent; native shading is unverified.'}
        ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(ARCHIVE, 'x', zipfile.ZIP_DEFLATED) as archive:
            archive.writestr('before/IXT_nidalee_cougar.mesh', original)
            archive.writestr('after/IXT_nidalee_cougar.mesh', updated)
            archive.writestr('evidence.json', json.dumps(receipt, indent=2)+'\n')
        with zipfile.ZipFile(ARCHIVE) as archive:
            if archive.testzip() or sha(archive.read('before/IXT_nidalee_cougar.mesh')) != sha(original) or sha(archive.read('after/IXT_nidalee_cougar.mesh')) != sha(updated):
                raise SystemExit('Recovery archive failed verification')
        if sha(TARGET.read_bytes()) != sha(original):
            raise SystemExit('Live mesh changed during repair; candidate not installed')
        os.replace(staged, TARGET)
    if sha(TARGET.read_bytes()) != sha(updated):
        raise SystemExit('Installed mesh differs from verified candidate')
    print('Repaired four Nidalee cougar tangent frames; recovery archive:', ARCHIVE)
    print('Rank-one UV fallback; native shading and animation remain unverified.')


if __name__ == '__main__':
    main()
