"""Verify the isolated Qiyana comparison archive and its static links."""
import hashlib
import json
import copy
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory
import zipfile
from verify_ixt_reflection_probes import read_meshfile, same_tree

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'output/qiyana-split-comparison-overlay-2026-11-29.zip'
SOURCE = ROOT / 'output/qiyana-root-split-overlay-probe-2026-11-29.zip'


def main():
    with TemporaryDirectory(prefix='azir_qiyana_overlay_') as tmp:
        with zipfile.ZipFile(ARCHIVE) as z:
            if z.testzip() is not None:
                raise ValueError('Overlay archive CRC failure')
            entries = z.namelist()
            if len(entries) != len(set(entries)):
                raise ValueError('Duplicate overlay archive member')
            manifest = json.loads(z.read('checksums.json'))
            if set(entries) != set(manifest) | {'checksums.json'}:
                raise ValueError('Overlay archive member list differs from checksums')
            for name, digest in manifest.items():
                path = PurePosixPath(name)
                if path.is_absolute() or '..' in path.parts or path.parts[0] != 'overlay':
                    raise ValueError(f'Unsafe archive path: {name}')
                data = z.read(name)
                if hashlib.sha256(data).hexdigest() != digest:
                    raise ValueError(f'Overlay member hash differs: {name}')
                target = Path(tmp).joinpath(*path.parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
        subprocess.run([sys.executable, '-B', str(ROOT / 'tools/check_qiyana_split_comparison.py'),
                        str(Path(tmp) / 'overlay')], check=True)
        with zipfile.ZipFile(SOURCE) as source:
            if source.testzip() is not None:
                raise ValueError('Original Qiyana probe archive CRC failure')
            for state in ('idle', 'move', 'attack', 'death'):
                expected = source.read(f'staging/qiyana_root_ring_split_continuous/qiyana_ring_{state}.anim')
                actual = (Path(tmp) / f'overlay/gfx/models/units/ixt_qiyana_ring_compare/IXT_qiyana_ring_{state}.anim').read_bytes()
                if actual != expected:
                    raise ValueError(f'Ring clip differs from continuity-corrected source: {state}')
                expected_body = source.read(f'staging/qiyana_root_split_overlay/gfx/models/units/ixt_qiyana/IXT_qiyana_{state}.anim')
                actual_body = (Path(tmp) / f'overlay/gfx/models/units/ixt_qiyana_split_compare/IXT_qiyana_{state}.anim').read_bytes()
                if actual_body != expected_body:
                    raise ValueError(f'Body clip differs from source overlay: {state}')
            for folder, source_folder, stem in (
                ('ixt_qiyana_split_compare', 'ixt_qiyana', 'IXT_qiyana'),
                ('ixt_qiyana_ring_compare', 'ixt_qiyana_ring_probe', 'IXT_qiyana_ring'),
            ):
                source_mesh = Path(tmp) / f'source_{stem}.mesh'
                source_mesh.write_bytes(source.read(f'staging/qiyana_root_split_overlay/gfx/models/units/{source_folder}/{stem}.mesh'))
                original = read_meshfile(str(source_mesh))
                prepared = read_meshfile(str(Path(tmp) / f'overlay/gfx/models/units/{folder}/{stem}.mesh'))
                stripped = copy.deepcopy(prepared)
                for material in stripped.iter('material'):
                    material.attrib.pop('n', None)
                    material.attrib.pop('spec', None)
                if not same_tree(original, stripped):
                    raise ValueError(f'Unexpected non-material mesh change: {folder}')
    print('Qiyana comparison archive and continuity-corrected source clips verified; native behavior unverified.')


if __name__ == '__main__':
    main()
