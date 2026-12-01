"""Create a diagnostic-only Milio shader overlay; never modify live assets."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import types
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'gfx/models/units/ixt_milio/IXT_milio.mesh'
RELATIVE = 'gfx/models/units/ixt_milio/IXT_milio.mesh'
INDICES = {2, 3, 4, 6, 8}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def without_shader(root):
    root = copy.deepcopy(root)
    for material in root.iter('material'):
        material.attrib.pop('shader', None)
    return ET.tostring(root)


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python -B tools/stage_milio_alpha_probe.py NEW_OUTPUT.zip')
    output = Path(sys.argv[1])
    if output.exists():
        raise SystemExit('Output exists; choose a new path')
    module = types.ModuleType('io_pdx_mesh')
    module.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
    sys.modules['io_pdx_mesh'] = module
    from io_pdx_mesh.pdx_data import read_meshfile, write_meshfile

    before = SOURCE.read_bytes()
    original = read_meshfile(str(SOURCE))
    materials = list(original.iter('material'))
    expected_diffuse = ['milio_material_0.dds', 'milio_material_1.dds', 'milio_material_8.dds',
                        'milio_material_8.dds', 'milio_material_4.dds', 'milio_material_7.dds',
                        'milio_material_8.dds', 'milio_material_7.dds', 'milio_material_8.dds']
    if [m.attrib.get('diff', [None])[0] for m in materials] != expected_diffuse:
        raise SystemExit('Milio material layout changed; re-evaluate source mapping')
    if any(m.attrib.get('shader') != ['PdxMeshStandard'] for m in materials):
        raise SystemExit('Milio shader baseline changed; re-evaluate probe')
    candidate = copy.deepcopy(original)
    for i, material in enumerate(candidate.iter('material')):
        if i in INDICES:
            material.set('shader', ['PdxMeshAlphaBlend'])
    with tempfile.TemporaryDirectory(prefix='milio-alpha-probe-') as temp:
        staged = Path(temp) / 'candidate.mesh'
        write_meshfile(str(staged), candidate)
        checked = read_meshfile(str(staged))
        if without_shader(checked) != without_shader(original):
            raise SystemExit('Candidate changed data outside shader names')
        shaders = [m.attrib.get('shader') for m in checked.iter('material')]
        if shaders != [['PdxMeshAlphaBlend'] if i in INDICES else ['PdxMeshStandard'] for i in range(9)]:
            raise SystemExit('Unexpected candidate shader mapping')
        data = staged.read_bytes()
    if SOURCE.read_bytes() != before:
        raise SystemExit('Live source changed while staging; discard candidate')
    manifest = {'baseline_sha256': digest(before), 'candidate_sha256': digest(data),
                'changed_material_indices': sorted(INDICES), 'shader': 'PdxMeshAlphaBlend',
                'limits': 'Diagnostic candidate only. Shader behavior, sorting and native playback are unverified; not a standalone mod.'}
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'x', zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(RELATIVE, data)
        archive.writestr('probe-manifest.json', json.dumps(manifest, indent=2) + '\n')
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() or digest(archive.read(RELATIVE)) != digest(data):
            raise SystemExit('Candidate archive verification failed')
    if SOURCE.read_bytes() != before:
        raise SystemExit('Live source changed while archiving; discard candidate')
    print(f'Prepared diagnostic-only overlay: {output.resolve()}')
    print(f'Archive SHA-256: {digest(output.read_bytes())}; live mesh unchanged.')


if __name__ == '__main__':
    main()
