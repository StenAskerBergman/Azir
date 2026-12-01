"""Verify archived reflection probes against the current installed PDX inputs.

This checks every binary attribute after undoing the reflection and verifies
mesh and animation structure. It is not evidence of native HOI4 appearance.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import types
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'documentation/Runeterra Character Catalog - Ixtal reflection probe verification.json'
lib = types.ModuleType('io_pdx_mesh')
lib.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
sys.modules['io_pdx_mesh'] = lib
from io_pdx_mesh.pdx_data import read_meshfile
from check_champion_binary_assets import animation_errors, geometry_errors, skeleton_order_errors

CASES = (
    ('Skarner', 'ixt_skarner', 'IXT_skarner', 'ixt-pdx-reflection-probes-2026-11-29.zip', 'candidates/skarner_pdx_reflection_probe'),
    ('Malphite', 'ixt_malphite', 'IXT_malphite', 'ixt-pdx-reflection-probes-2026-11-29.zip', 'candidates/malphite_pdx_reflection_probe'),
    ('Neeko', 'ixt_neeko', 'IXT_neeko', 'ixt-three-pdx-reflection-probes-2026-11-29.zip', 'candidates/neeko_pdx_reflection_probe'),
    ('Milio', 'ixt_milio', 'IXT_milio', 'ixt-three-pdx-reflection-probes-2026-11-29.zip', 'candidates/milio_pdx_reflection_probe'),
    ('Nidalee human', 'ixt_nidalee_human', 'IXT_nidalee_human', 'ixt-three-pdx-reflection-probes-2026-11-29.zip', 'candidates/nidalee_human_pdx_reflection_probe'),
    ('Nidalee cougar', 'ixt_nidalee_cougar', 'IXT_nidalee_cougar', 'nidalee-cougar-reflection-after-tangent-2026-11-29.zip', 'candidate'),
)
STATES = ('idle', 'move', 'attack', 'death')


def vector(values, stride, axes):
    if len(values) % stride:
        raise ValueError('Malformed vector array')
    for i in range(0, len(values), stride):
        for axis in axes:
            values[i + axis] = -values[i + axis]


def unreflect_mesh(mesh):
    result = copy.deepcopy(mesh)
    for locators in result.iter('locator'):
        if len(locators) or locators.attrib:
            raise ValueError('Nonempty locators are outside this verifier')
    for part in result.iter('mesh'):
        for key in ('p', 'n'):
            if key in part.attrib:
                vector(part.attrib[key], 3, (0,))
        if 'ta' in part.attrib:
            vector(part.attrib['ta'], 4, (0, 3))
        if 'tri' in part.attrib:
            tri = part.attrib['tri']
            if len(tri) % 3:
                raise ValueError('Malformed triangle array')
            for i in range(0, len(tri), 3):
                tri[i + 1], tri[i + 2] = tri[i + 2], tri[i + 1]
        if 'boundingsphere' in part.attrib:
            part.attrib['boundingsphere'][0] *= -1
    for box in result.iter('aabb'):
        low, high = box.attrib['min'], box.attrib['max']
        low[0], high[0] = -high[0], -low[0]
    for skeleton in result.iter('skeleton'):
        for bone in skeleton:
            transform = bone.attrib['tx']
            if len(transform) != 12:
                raise ValueError('Malformed inverse bind matrix')
            for column in range(3):
                for row in range(3):
                    if (column == 0) != (row == 0):
                        transform[column * 3 + row] *= -1
            transform[9] *= -1
    return result


def unreflect_animation(animation):
    result = copy.deepcopy(animation)
    for bone in result.find('info'):
        vector(bone.attrib['t'], 3, (0,))
        vector(bone.attrib['q'], 4, (1, 2))
    samples = result.find('samples')
    if 't' in samples.attrib:
        vector(samples.attrib['t'], 3, (0,))
    if 'q' in samples.attrib:
        vector(samples.attrib['q'], 4, (1, 2))
    return result


def same_tree(a, b):
    return (a.tag == b.tag and a.attrib == b.attrib and a.text == b.text and
            len(a) == len(b) and all(same_tree(x, y) for x, y in zip(a, b)))


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def render():
    results = []
    with tempfile.TemporaryDirectory(prefix='ixt-reflection-verify-') as temporary:
        temp = Path(temporary)
        for name, folder, stem, archive, prefix in CASES:
            archive_path = ROOT / 'output' / archive
            source_dir = ROOT / 'gfx/models/units' / folder
            with zipfile.ZipFile(archive_path) as z:
                if z.testzip() is not None:
                    raise ValueError(f'Corrupt archive: {archive}')
                receipt = json.loads(z.read(prefix + '/receipt.json'))
                names = [stem + '.mesh'] + [f'{stem}_{state}.anim' for state in STATES]
                source_hashes = {}
                for filename in names:
                    source = source_dir / filename
                    source_hashes[filename] = digest(source)
                    if receipt['source_hashes'][filename] != source_hashes[filename]:
                        raise ValueError(f'Installed input changed: {source}')
                    candidate = temp / filename
                    candidate.write_bytes(z.read(prefix + '/' + filename))
                    original = read_meshfile(str(source))
                    staged = read_meshfile(str(candidate))
                    if filename.endswith('.mesh'):
                        skeleton = list(staged.iter('skeleton'))
                        errors = geometry_errors(staged)
                        if len(skeleton) != 1:
                            errors.append('expected one skeleton')
                        else:
                            errors += skeleton_order_errors(skeleton[0])
                        restored = unreflect_mesh(staged)
                    else:
                        errors = animation_errors(staged)
                        restored = unreflect_animation(staged)
                    if errors or not same_tree(original, restored):
                        raise ValueError(f'{name} {filename}: structural errors or reflection mismatch: {errors}')
                results.append({'name': name, 'archive': archive, 'archive_sha256': digest(archive_path),
                                'installed_input_sha256': source_hashes,
                                'result': 'all mesh and animation attributes restored exactly by inverse reflection; structures checked'})
    return json.dumps({'scope': 'Binary structure and reversible transform only; no source fidelity, runtime or visual claim.',
                       'models': results}, indent=2) + '\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            raise SystemExit('Ixtal reflection verification is stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8')
    print(f'{len(CASES)} Ixtal model probes verified against installed inputs; HOI4 behavior unverified.')
