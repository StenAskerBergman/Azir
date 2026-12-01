"""Build or check one Ixtal debug overlay from the two validated comparisons.

It contains the six reflection candidates and Qiyana's split-ring candidate.
The live baseline decisions remain in Azir. Native behavior is unverified.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCES = (
    ('reflection', ROOT / 'output/ixt-reflection-comparison-after-cougar-tangent-2026-11-29.zip', 'overlay_file_hashes.json'),
    ('qiyana', ROOT / 'output/qiyana-split-comparison-overlay-2026-11-29.zip', 'checksums.json'),
)
DESCRIPTOR = b'name="Ixtal Model Comparisons Diagnostic"\ndependencies={ "Runeterra - Azir" }\n'


def collect():
    result = {}
    provenance = {}
    for label, path, manifest_name in SOURCES:
        provenance[label] = {'archive': path.name, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}
        with zipfile.ZipFile(path) as z:
            if z.testzip() is not None or len(z.namelist()) != len(set(z.namelist())):
                raise ValueError(f'Invalid source archive: {path.name}')
            manifest = json.loads(z.read(manifest_name))
            actual_overlay = {n for n in z.namelist() if n.startswith('overlay/')}
            if actual_overlay != {n for n in manifest if n.startswith('overlay/')}:
                raise ValueError(f'Source overlay membership differs: {path.name}')
            for name, digest in manifest.items():
                rel = PurePosixPath(name)
                if rel.is_absolute() or '..' in rel.parts or rel.parts[0] not in ('overlay', 'scripts'):
                    raise ValueError(f'Unsafe source path: {name}')
                data = z.read(name)
                if hashlib.sha256(data).hexdigest() != digest:
                    raise ValueError(f'Source hash differs: {name}')
                if rel.parts[0] == 'scripts':
                    continue
                if name == 'overlay/descriptor.mod':
                    continue
                if name == 'overlay/comparison_manifest.json':
                    name = f'overlay/diagnostic_provenance/{label}.json'
                if name in result:
                    raise ValueError(f'Overlapping overlay content: {name}')
                result[name] = data
    result['overlay/descriptor.mod'] = DESCRIPTOR
    result['overlay/diagnostic_provenance/sources.json'] = (json.dumps(provenance, indent=2) + '\n').encode()
    return result


def validate(contents):
    with TemporaryDirectory(prefix='azir_ixt_combined_') as tmp:
        for name, data in contents.items():
            path = PurePosixPath(name)
            if path.is_absolute() or '..' in path.parts or path.parts[0] != 'overlay':
                raise ValueError(f'Unsafe output path: {name}')
            target = Path(tmp).joinpath(*path.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        overlay = Path(tmp) / 'overlay'
        for checker in ('check_ixt_reflection_overlay.py', 'check_qiyana_split_comparison.py'):
            subprocess.run([sys.executable, '-B', str(ROOT / 'tools' / checker), str(overlay)], check=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--verify-existing', action='store_true')
    args = parser.parse_args(argv)
    if args.verify_existing != args.output.is_file():
        parser.error('Verification requires an existing file; creation requires a new path')
    contents = collect()
    validate(contents)
    manifest = {name: hashlib.sha256(data).hexdigest() for name, data in sorted(contents.items())}
    if not args.verify_existing:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(args.output, 'x', zipfile.ZIP_DEFLATED) as z:
            for name, data in sorted(contents.items()):
                z.writestr(name, data)
            z.writestr('checksums.json', json.dumps(manifest, indent=2) + '\n')
    with zipfile.ZipFile(args.output) as z:
        if z.testzip() is not None or len(z.namelist()) != len(set(z.namelist())):
            raise ValueError('Invalid combined archive')
        if set(z.namelist()) != set(contents) | {'checksums.json'} or json.loads(z.read('checksums.json')) != manifest:
            raise ValueError('Combined archive membership or manifest differs')
        for name, data in contents.items():
            if z.read(name) != data:
                raise ValueError(f'Combined archive member differs: {name}')
    print(f'{"Verified" if args.verify_existing else "Packaged and verified"} seven Ixtal diagnostic comparisons: {args.output}; native behavior unverified.')


if __name__ == '__main__':
    main()
