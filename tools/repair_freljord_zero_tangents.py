"""Replace four zero tangents with UV-U fallbacks and preserve the originals.

Each affected vertex has one incident face whose projected UV axes nearly
collapse together. These finite frames prioritize UV-U and preserve the stored
handedness; they are not proof of authored or native appearance.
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
ARCHIVE = ROOT / 'output/freljord-zero-tangent-repair-2026-11-29.zip'
CASES = (
    ('FRT_braum', '67ed0734b462b3a4f17237c590c64f8dc4998c926f9371c9d0cce57cbe450c73', (4441, 4515, 4523)),
    ('FRT_olaf', '32b50c2e69bacc4a52df129523cf49e74ba4c9d2e4aaf00bf081d48452e9b0e1', (1270,)),
)


def length(vector):
    return math.sqrt(dot(vector, vector))


def project(vector, normal):
    normal = unit(normal)
    return unit(sub(vector, scale(normal, dot(vector, normal))))


def prepare(stem, expected, vertices, temporary):
    target = ROOT / 'gfx/models/units' / stem.lower() / (stem + '.mesh')
    original = target.read_bytes()
    if sha(original) != expected:
        raise ValueError(f'{stem}: mesh changed since the source review')
    candidate = copy.deepcopy(read_meshfile(str(target)))
    part = next(candidate.iter('mesh'))
    p, n, uv, tangents, triangles = (part.attrib[k] for k in ('p', 'n', 'u0', 'ta', 'tri'))
    zeros = [i//4 for i in range(0, len(tangents), 4)
             if sum(tangents[i+k]**2 for k in range(3)) < 1e-12]
    if zeros != list(vertices):
        raise ValueError(f'{stem}: unexpected zero-tangent vertices {zeros}')
    evidence = []
    for vertex in vertices:
        faces = [triangles[i:i+3] for i in range(0, len(triangles), 3)
                 if vertex in triangles[i:i+3]]
        if len(faces) != 1:
            raise ValueError(f'{stem} {vertex}: expected exactly one incident triangle')
        face = faces[0]
        point = lambda v: p[3*v:3*v+3]
        tex = lambda v: uv[2*v:2*v+2]
        x, y, z = face
        e1, e2 = sub(point(y), point(x)), sub(point(z), point(x))
        du1, dv1 = sub(tex(y), tex(x))
        du2, dv2 = sub(tex(z), tex(x))
        determinant = du1*dv2-dv1*du2
        if abs(determinant) < 1e-10 or length(cross(e1, e2)) < 1e-8:
            raise ValueError(f'{stem} {vertex}: degenerate source triangle')
        raw = scale(sub(scale(e1, dv2), scale(e2, dv1)), 1/determinant)
        bitangent = scale(sub(scale(e2, du1), scale(e1, du2)), 1/determinant)
        normal = unit(n[3*vertex:3*vertex+3])
        projected = sub(raw, scale(normal, dot(raw, normal)))
        if length(projected)/length(raw) < 0.65:
            raise ValueError(f'{stem} {vertex}: UV-U projection is unstable')
        direction = unit(projected)
        projected_b = project(bitangent, normal)
        w = tangents[4*vertex+3]
        if w not in (-1.0, 1.0) or (1.0 if determinant > 0 else -1.0) != w:
            raise ValueError(f'{stem} {vertex}: unexpected stored handedness or UV orientation')
        neighbor_dots = []
        for other in face:
            if other == vertex:
                continue
            if tangents[4*other+3] != w:
                raise ValueError(f'{stem} {vertex}: neighboring handedness differs')
            other_uv = project(raw, n[3*other:3*other+3])
            neighbor_dots.append(dot(other_uv, unit(tangents[4*other:4*other+3])))
        if min(neighbor_dots) < 0.65:
            raise ValueError(f'{stem} {vertex}: UV-U direction disagrees with a neighbor')
        fixed = [struct.unpack('<f', struct.pack('<f', value))[0] for value in direction]
        tangents[4*vertex:4*vertex+3] = fixed
        evidence.append({'vertex': vertex, 'face': face, 'uv_determinant': determinant,
                         'uv_axis_dot_after_projection': dot(direction, projected_b),
                         'neighbor_uv_direction_dots': neighbor_dots,
                         'replacement': fixed+[w]})
    staged = temporary / (stem+'.mesh')
    write_meshfile(str(staged), candidate)
    if ET.tostring(read_meshfile(str(staged))) != ET.tostring(candidate):
        raise ValueError(f'{stem}: staged mesh differs from intended tangent-only edit')
    return target, original, staged, staged.read_bytes(), evidence


def main():
    if ARCHIVE.exists():
        raise SystemExit('Recovery archive already exists; do not overwrite it')
    ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=ARCHIVE.parent) as directory:
        temporary = Path(directory)
        prepared = [prepare(stem, expected, vertices, temporary) for stem, expected, vertices in CASES]
        receipt = {'models': {}, 'limits': 'Finite UV-U fallbacks; both projected UV axes nearly coincide and native shading remains unverified.'}
        with zipfile.ZipFile(ARCHIVE, 'x', zipfile.ZIP_DEFLATED) as archive:
            for target, original, staged, updated, evidence in prepared:
                archive.writestr('before/'+target.name, original)
                archive.writestr('after/'+target.name, updated)
                receipt['models'][target.name] = {'original_sha256': sha(original), 'corrected_sha256': sha(updated), 'vertices': evidence}
            archive.writestr('evidence.json', json.dumps(receipt, indent=2)+'\n')
        with zipfile.ZipFile(ARCHIVE) as archive:
            if archive.testzip():
                raise ValueError('Recovery archive CRC failed')
            for target, original, staged, updated, _ in prepared:
                if sha(archive.read('before/'+target.name)) != sha(original) or sha(archive.read('after/'+target.name)) != sha(updated):
                    raise ValueError(f'{target.name}: recovery archive hash mismatch')
        if any(sha(target.read_bytes()) != sha(original) for target, original, _, _, _ in prepared):
            raise ValueError('A live mesh changed during preparation; nothing installed')
        for target, _, staged, updated, _ in prepared:
            os.replace(staged, target)
            if sha(target.read_bytes()) != sha(updated):
                raise ValueError(f'{target.name}: installed mesh verification failed')
    print('Repaired Braum and Olaf zero tangents; recovery archive:', ARCHIVE)
    print('UV-U fallback only; native shading and animation remain unverified.')


if __name__ == '__main__':
    main()
