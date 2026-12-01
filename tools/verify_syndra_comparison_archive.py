"""Verify the isolated Syndra overlay archive and its static links."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'output/syndra-comparison-overlay-2026-11-29.zip'


def main():
    with TemporaryDirectory(prefix='azir_syndra_overlay_') as tmp:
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
        subprocess.run([sys.executable, '-B', str(ROOT / 'tools/check_syndra_comparison.py'),
                        str(Path(tmp) / 'overlay')], check=True)
    print('Syndra overlay archive CRC and member hashes verified; native behavior unverified.')


if __name__ == '__main__':
    main()
