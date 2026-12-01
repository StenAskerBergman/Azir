"""Check current Ixtal sign-continuity candidates against live clip sources.

Quaternion sign changes preserve sampled rotations, but do not prove that
HOI4 interpolates them correctly or that these candidates should be installed.
"""
import csv
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
import zipfile

from check_champion_asset_packages import PACKAGES
from check_champion_binary_assets import animation_errors
from stage_champion_quaternion_continuity import without_samples_q
from verify_ixt_reflection_probes import read_meshfile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'output/ixt-quaternion-continuity-current-2026-11-29.zip'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    with TemporaryDirectory(prefix='azir_ixt_continuity_') as tmp, zipfile.ZipFile(ARCHIVE) as z:
        if z.testzip() is not None or len(z.namelist()) != len(set(z.namelist())):
            raise ValueError('Invalid continuity archive')
        hashes = json.loads(z.read('checksums.json'))
        if set(z.namelist()) != set(hashes) | {'checksums.json'}:
            raise ValueError('Continuity archive membership differs')
        for name, expected in hashes.items():
            rel = PurePosixPath(name)
            if rel.is_absolute() or '..' in rel.parts or digest(z.read(name)) != expected:
                raise ValueError(f'Unsafe or altered archive member: {name}')
        records = list(csv.DictReader(io.StringIO(z.read('manifest.csv').decode('utf-8-sig'))))
        packages = {p for p in PACKAGES if p.startswith('IXT_')}
        expected = {(p, f'{p}_{state}.anim') for p in packages for state in ('idle', 'move', 'attack', 'death')}
        if {(r['package'], r['clip']) for r in records} != expected or len(records) != len(expected):
            raise ValueError('Continuity manifest package or clip set differs')
        for row in records:
            package, clip = row['package'], row['clip']
            source = ROOT / 'gfx/models/units' / package.lower() / clip
            data = z.read(f'{package.lower()}/{clip}')
            if digest(source.read_bytes()) != row['original_sha256'] or digest(data) != row['candidate_sha256']:
                raise ValueError(f'Stale source or candidate: {package} {clip}')
            staged = Path(tmp) / clip
            staged.write_bytes(data)
            old, new = read_meshfile(str(source)), read_meshfile(str(staged))
            errors = animation_errors(new)
            if errors or without_samples_q(old) != without_samples_q(new):
                raise ValueError(f'Invalid or non-quaternion change: {clip} {errors}')
            a, b = old.find('samples').attrib.get('q', []), new.find('samples').attrib.get('q', [])
            if len(a) != len(b):
                raise ValueError(f'Quaternion count changed: {clip}')
            for i in range(0, len(a), 4):
                if min(max(abs(a[i+j]-b[i+j]) for j in range(4)),
                       max(abs(a[i+j]+b[i+j]) for j in range(4))) > 1e-6:
                    raise ValueError(f'Quaternion orientation changed: {clip}')
            info = new.find('info')
            frames = info.attrib['sa'][0]
            count = sum('q' in bone.attrib['sa'][0] for bone in info)
            stride = count * 4
            for frame in range(1, frames):
                for index in range(count):
                    previous = (frame - 1) * stride + 4 * index
                    current = frame * stride + 4 * index
                    if sum(b[previous+j] * b[current+j] for j in range(4)) < -1e-6:
                        raise ValueError(f'Adjacent quaternion sign discontinuity remains: {clip}')
    print(f'{len(records)} current Ixtal sign-continuity candidates verified; native interpolation unverified.')


if __name__ == '__main__':
    main()
