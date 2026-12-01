"""Add known neutral PDX normal/specular maps to converted champion meshes.

Requires io_pdx_mesh and a *new* backup directory. Rechecks every candidate
and non-material mesh data before changing any live file. This does not prove
the visual result in HOI4; it preserves the source diffuse map and animations.
"""
import argparse
import copy
import hashlib
import shutil
import sys
import types
import xml.etree.ElementTree as ET
from pathlib import Path

from check_champion_asset_packages import PACKAGES, ROOT


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def without_auxiliary_maps(root):
    root = copy.deepcopy(root)
    for material in root.iter('material'):
        material.attrib.pop('n', None)
        material.attrib.pop('spec', None)
    return ET.tostring(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backup-dir', type=Path, required=True,
                        help='New directory for original and prepared meshes')
    parser.add_argument('--apply', action='store_true', help='Install after all preparations pass')
    args = parser.parse_args()
    normal = Path(r'E:\Downloads\Azir-HOI4-conversion\azir-runtime\SHU_azir_normal.dds')
    spec = Path(r'E:\Downloads\Azir-HOI4-conversion\azir-runtime\SHU_azir_spec.dds')
    if not normal.is_file() or not spec.is_file():
        parser.error('known Azir neutral textures are missing')
    package = types.ModuleType('io_pdx_mesh')
    package.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
    sys.modules['io_pdx_mesh'] = package
    from io_pdx_mesh.pdx_data import read_meshfile, write_meshfile

    args.backup_dir.mkdir(parents=True, exist_ok=False)
    records = []
    for prefix in PACKAGES:
        folder = ROOT / 'gfx/models/units' / prefix.lower()
        mesh = folder / (prefix + '.mesh')
        original_hash = digest(mesh)
        source = read_meshfile(str(mesh))
        materials = list(source.iter('material'))
        if not materials or any(m.attrib.get('shader') != ['PdxMeshStandard'] or
                                m.attrib.get('n') or m.attrib.get('spec') for m in materials):
            raise ValueError(f'{prefix}: unexpected material; no live files changed')
        for name in ('champion_neutral_normal.dds', 'champion_neutral_spec.dds'):
            if (folder / name).exists():
                raise FileExistsError(f'{folder / name}: already exists; no live files changed')
        original = args.backup_dir / (prefix + '.original.mesh')
        prepared = args.backup_dir / (prefix + '.prepared.mesh')
        shutil.copy2(mesh, original)
        changed = copy.deepcopy(source)
        for material in changed.iter('material'):
            material.set('n', ['champion_neutral_normal.dds'])
            material.set('spec', ['champion_neutral_spec.dds'])
        write_meshfile(str(prepared), changed)
        readback = read_meshfile(str(prepared))
        if without_auxiliary_maps(readback) != without_auxiliary_maps(source):
            raise ValueError(f'{prefix}: non-material data changed; no live files changed')
        records.append((prefix, folder, mesh, original_hash, prepared))

    if not args.apply:
        print(f'Prepared {len(records)} meshes; no live files changed: {args.backup_dir}')
        return
    if any(digest(mesh) != original_hash for _, _, mesh, original_hash, _ in records):
        raise RuntimeError('A source mesh changed during preparation; no live files changed')
    for prefix, folder, mesh, _, prepared in records:
        shutil.copy2(normal, folder / 'champion_neutral_normal.dds')
        shutil.copy2(spec, folder / 'champion_neutral_spec.dds')
        shutil.copy2(prepared, mesh)
        if digest(mesh) != digest(prepared):
            raise IOError(f'{prefix}: installed mesh differs from prepared backup')
    print(f'Installed neutral material inputs in {len(records)} converted packages; backups: {args.backup_dir}')


if __name__ == '__main__':
    main()
