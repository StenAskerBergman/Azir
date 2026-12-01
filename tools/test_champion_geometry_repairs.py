"""Regression-test detection of the repaired Valor and Karthus vectors."""
import copy
import sys
import types
import xml.etree.ElementTree as ET
from pathlib import Path

from check_champion_binary_assets import geometry_errors, tangent_errors, reviewed_frame_errors, near_parallel_frame_warnings, xayah_anchor_errors

ROOT = Path(__file__).resolve().parents[1]


def main():
    synthetic = ET.Element('root')
    part = ET.SubElement(synthetic, 'mesh')
    part.attrib['n'] = [1.0, 0.0, 0.0, 1.0, 0.0, 0.0]
    part.attrib['ta'] = [1.0, 0.001, 0.0, 1.0, 0.0, 1.0, 0.0, 1.0]
    warnings = near_parallel_frame_warnings(synthetic)
    if len(warnings) != 1 or 'vertex 0' not in warnings[0]:
        raise SystemExit('Near-parallel tangent-frame warning fixture failed')
    package = types.ModuleType('io_pdx_mesh')
    package.__path__ = [r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh']
    sys.modules['io_pdx_mesh'] = package
    from io_pdx_mesh.pdx_data import read_meshfile

    xayah = read_meshfile(str(ROOT / 'gfx/models/units/ion_xayah/ION_xayah.mesh'))
    xayah_idle = read_meshfile(str(ROOT / 'gfx/models/units/ion_xayah/ION_xayah_idle.anim'))
    if xayah_anchor_errors(xayah, xayah_idle):
        raise SystemExit('Xayah cape anchor baseline failed')
    broken_anchor = copy.deepcopy(xayah_idle)
    broken_anchor.find('info/cape_anchor').attrib['t'][0] = 1.0
    if not xayah_anchor_errors(xayah, broken_anchor):
        raise SystemExit('Moved Xayah cape anchor fixture was not rejected')

    valor = read_meshfile(str(ROOT / 'gfx/models/units/dem_valor/DEM_valor.mesh'))
    if geometry_errors(valor):
        raise SystemExit('Valor geometry is not valid before the negative fixture')
    broken = copy.deepcopy(valor)
    normal = next(broken.iter('mesh')).attrib['n']
    normal[1706 * 3:1706 * 3 + 3] = [0.0, 0.0, 0.0]
    if not any('zero-length normal' in error for error in geometry_errors(broken)):
        raise SystemExit('Zero-normal fixture was not rejected')

    karthus = read_meshfile(str(ROOT / 'gfx/models/units/shi_karthus/SHI_karthus.mesh'))
    if tangent_errors(karthus):
        raise SystemExit('Karthus tangents are not valid before the negative fixture')
    broken = copy.deepcopy(karthus)
    tangent = next(broken.iter('mesh')).attrib['ta']
    tangent[1 * 4:1 * 4 + 3] = [0.0, 0.0, 0.0]
    if not tangent_errors(broken):
        raise SystemExit('Zero-tangent fixture was not rejected')

    xayah = read_meshfile(str(ROOT / 'gfx/models/units/ion_xayah/ION_xayah.mesh'))
    if tangent_errors(xayah):
        raise SystemExit('Xayah tangents are not valid before the negative fixture')
    broken = copy.deepcopy(xayah)
    tangent = next(broken.iter('mesh')).attrib['ta']
    tangent[3286 * 4:3286 * 4 + 3] = [0.0, 0.0, 0.0]
    if not any('vertex 3286' in error for error in tangent_errors(broken)):
        raise SystemExit('Xayah zero-tangent fixture was not rejected')

    cougar = read_meshfile(str(ROOT / 'gfx/models/units/ixt_nidalee_cougar/IXT_nidalee_cougar.mesh'))
    if reviewed_frame_errors(cougar, (3, 4, 5, 290), -1.0):
        raise SystemExit('Nidalee cougar fallback frames are invalid before the fixture')
    broken = copy.deepcopy(cougar)
    part = next(broken.iter('mesh'))
    part.attrib['ta'][12:15] = part.attrib['n'][9:12]
    if not reviewed_frame_errors(broken, (3, 4, 5, 290), -1.0):
        raise SystemExit('Nidalee parallel-frame fixture was not rejected')
    broken = copy.deepcopy(cougar)
    next(broken.iter('mesh')).attrib['ta'][4*290+3] = 1.0
    if not any('handedness' in error for error in reviewed_frame_errors(broken, (3, 4, 5, 290), -1.0)):
        raise SystemExit('Nidalee handedness fixture was not rejected')

    for stem, vertices, target in (('FRT_braum', (4441, 4515, 4523), 4441),
                                   ('FRT_olaf', (1270,), 1270)):
        mesh = read_meshfile(str(ROOT / 'gfx/models/units' / stem.lower() / (stem+'.mesh')))
        if tangent_errors(mesh) or reviewed_frame_errors(mesh, vertices):
            raise SystemExit(f'{stem} tangent frames invalid before the fixture')
        broken = copy.deepcopy(mesh)
        part = next(broken.iter('mesh'))
        part.attrib['ta'][4*target:4*target+3] = [0.0, 0.0, 0.0]
        if not any(f'vertex {target}' in error for error in tangent_errors(broken)):
            raise SystemExit(f'{stem} zero-tangent fixture was not rejected')
    print('Valor, Karthus, Xayah, Nidalee, Braum and Olaf vector regression fixtures passed.')


if __name__ == '__main__':
    main()
