"""Repair two zero Valor normals after checking coincident/source normals.

Creates a before/after recovery archive. The normal-only edit is structurally
verified; shader rendering, attachment and animation still require HOI4.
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
TARGET = ROOT / 'gfx/models/units/dem_valor/DEM_valor.mesh'
SOURCE = Path('E:/Downloads/League Universe/3D Models + Animations/Champions/Base Forms and Companions/Quinn - Valor.glb')
ARCHIVE = ROOT / 'output/valor-zero-normal-repair-2026-11-29.zip'
PAIRS = ((1706, 1530), (2949, 2646))

lib = types.ModuleType('io_pdx_mesh')
lib.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
sys.modules['io_pdx_mesh'] = lib
from io_pdx_mesh.pdx_data import read_meshfile, write_meshfile


def sha(data):
    return hashlib.sha256(data).hexdigest()


def source_vectors(data):
    magic, version, length, json_len, chunk = struct.unpack_from('<4sIII4s', data)
    if (magic, version, length, chunk) != (b'glTF', 2, len(data), b'JSON'):
        raise ValueError('Unexpected source GLB header')
    document = json.loads(data[20:20 + json_len])
    bin_start = 20 + json_len
    bin_len, bin_type = struct.unpack_from('<I4s', data, bin_start)
    if bin_type != b'BIN\0':
        raise ValueError('Source has no expected binary chunk')
    binary = data[bin_start + 8:bin_start + 8 + bin_len]
    primitive = document['meshes'][0]['primitives'][0]['attributes']

    def vectors(key):
        accessor = document['accessors'][primitive[key]]
        if accessor['componentType'] != 5126 or accessor['type'] != 'VEC3':
            raise ValueError(f'Unexpected {key} accessor')
        view = document['bufferViews'][accessor['bufferView']]
        if view.get('buffer', 0) != 0:
            raise ValueError('Unexpected external buffer')
        offset = view.get('byteOffset', 0) + accessor.get('byteOffset', 0)
        stride = view.get('byteStride', 12)
        return [struct.unpack_from('<fff', binary, offset + i * stride)
                for i in range(accessor['count'])]
    return vectors('POSITION'), vectors('NORMAL')


def main():
    if ARCHIVE.exists():
        raise SystemExit('Recovery archive already exists; do not overwrite it')
    original = TARGET.read_bytes()
    source = SOURCE.read_bytes()
    source_positions, source_normals = source_vectors(source)
    root = read_meshfile(str(TARGET))
    candidate = copy.deepcopy(root)
    meshes = list(candidate.iter('mesh'))
    if len(meshes) != 1:
        raise SystemExit('Unexpected Valor material-mesh count')
    mesh = meshes[0]
    positions, normals = mesh.attrib['p'], mesh.attrib['n']
    evidence = []
    for bad, donor in PAIRS:
        p = positions[bad * 3:bad * 3 + 3]
        donor_p = positions[donor * 3:donor * 3 + 3]
        old = normals[bad * 3:bad * 3 + 3]
        replacement = normals[donor * 3:donor * 3 + 3]
        if p != donor_p or sum(x * x for x in old) >= 1e-12:
            raise SystemExit(f'Unexpected position or existing normal at vertex {bad}')
        if abs(math.sqrt(sum(x * x for x in replacement)) - 1) > 0.002:
            raise SystemExit(f'Donor normal is not unit length at vertex {donor}')
        nearest = min(range(len(source_positions)), key=lambda i: sum(
            (p[k] - (source_positions[i][k] if k != 2 else -source_positions[i][k])) ** 2
            for k in range(3)))
        q = source_positions[nearest]
        distance = math.sqrt(sum((p[k] - (q[k] if k != 2 else -q[k])) ** 2 for k in range(3)))
        sn = source_normals[nearest]
        reflected_normal = (sn[0], sn[1], -sn[2])
        dot = sum(replacement[k] * reflected_normal[k] for k in range(3))
        if distance > 0.2 or dot < 0.999:
            raise SystemExit(f'Coincident normal does not match nearby reflected source for vertex {bad}')
        normals[bad * 3:bad * 3 + 3] = replacement
        evidence.append({'vertex': bad, 'donor': donor, 'source_vertex': nearest,
                         'source_distance': distance, 'source_normal_dot': dot})
    with tempfile.TemporaryDirectory(dir=TARGET.parent) as directory:
        staged = Path(directory) / TARGET.name
        write_meshfile(str(staged), candidate)
        if ET.tostring(read_meshfile(str(staged))) != ET.tostring(candidate):
            raise SystemExit('Staged PDX readback differs from intended normal-only edit')
        updated = staged.read_bytes()
        metadata = {'original_sha256': sha(original), 'corrected_sha256': sha(updated),
                    'source_glb_sha256': sha(source), 'vertices': evidence,
                    'limits': 'Normal-only binary readback; source alignment is approximate and native rendering is unverified.'}
        ARCHIVE.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(ARCHIVE, 'x', zipfile.ZIP_DEFLATED) as archive:
            archive.writestr('before/DEM_valor.mesh', original)
            archive.writestr('after/DEM_valor.mesh', updated)
            archive.writestr('evidence.json', json.dumps(metadata, indent=2) + '\n')
        with zipfile.ZipFile(ARCHIVE) as archive:
            if archive.testzip() or sha(archive.read('before/DEM_valor.mesh')) != sha(original) or sha(archive.read('after/DEM_valor.mesh')) != sha(updated):
                raise SystemExit('Recovery archive verification failed')
        if sha(TARGET.read_bytes()) != sha(original):
            raise SystemExit('Live mesh changed during repair; candidate was not installed')
        os.replace(staged, TARGET)
    if sha(TARGET.read_bytes()) != sha(updated):
        raise SystemExit('Installed mesh differs from verified candidate')
    print('Repaired two zero Valor normals; before/after archive:', ARCHIVE)
    print('Native rendering, attachment and animation remain unverified.')


if __name__ == '__main__':
    main()
