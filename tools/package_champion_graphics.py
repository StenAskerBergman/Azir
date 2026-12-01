"""Package the exact converted-asset manifest without relying on Git tracking.

The resulting ZIP contains graphics only, not decisions, localisation, game
dependencies, or proof that the assets load. Run the package checker first.
"""
import argparse
import csv
import hashlib
from pathlib import Path, PurePosixPath
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / 'documentation/Runeterra Character Catalog - converted asset manifest.csv'
EXISTING_MANIFEST = ROOT / 'documentation/Runeterra Character Catalog - existing unit graphics.csv'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='New ZIP path; existing files are never overwritten')
    parser.add_argument('--include-existing', action='store_true', help='Also include the selected existing-unit graphics inventory')
    parser.add_argument('--verify-existing', action='store_true', help='Verify an existing ZIP against current manifests and asset hashes without changing it')
    args = parser.parse_args(argv)
    if args.verify_existing and not args.output.is_file():
        parser.error('archive to verify does not exist')
    if not args.verify_existing and args.output.exists():
        parser.error('output already exists; choose a new path')
    manifests = [MANIFEST] + ([EXISTING_MANIFEST] if args.include_existing else [])
    rows = []
    for manifest in manifests:
        with manifest.open(encoding='utf-8-sig', newline='') as f:
            rows.extend(csv.DictReader(f))
    if not rows:
        parser.error('asset manifest is empty')
    entries = []
    names = set()
    for row in rows:
        rel = PurePosixPath(row['path'])
        if rel.is_absolute() or '..' in rel.parts or not rel.parts or rel.parts[0] != 'gfx':
            parser.error(f'unsafe or non-graphics asset path: {row["path"]}')
        name = rel.as_posix()
        if name in names:
            parser.error(f'duplicate asset path: {name}')
        names.add(name)
        source = (ROOT / Path(*rel.parts)).resolve()
        if not source.is_relative_to(ROOT.resolve()) or not source.is_file():
            parser.error(f'missing or invalid asset: {name}')
        data = source.read_bytes()
        if hashlib.sha256(data).hexdigest() != row['sha256']:
            parser.error(f'asset differs from manifest: {name}')
        entries.append((name, data, row['sha256']))
    if not args.verify_existing:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(args.output, 'x', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for name, data, _ in entries:
                archive.writestr(name, data)
            for manifest in manifests:
                archive.writestr(manifest.name, manifest.read_bytes())
    with zipfile.ZipFile(args.output) as archive:
        expected = names | {manifest.name for manifest in manifests}
        members = archive.namelist()
        if len(members) != len(set(members)) or set(members) != expected:
            raise SystemExit('ZIP members differ from current manifests or contain duplicates')
        if archive.testzip():
            raise SystemExit('ZIP CRC verification failed')
        for name, _, digest in entries:
            if hashlib.sha256(archive.read(name)).hexdigest() != digest:
                raise SystemExit(f'ZIP content mismatch: {name}')
        for manifest in manifests:
            if archive.read(manifest.name) != manifest.read_bytes():
                raise SystemExit(f'ZIP manifest differs from current manifest: {manifest.name}')
    action = 'Verified' if args.verify_existing else 'Packaged and rechecked'
    print(f'{action} {len(entries)} graphics files: {args.output.resolve()}')
    print('Graphics only; scripts, dependencies and native behavior are not verified by this package.')


if __name__ == '__main__':
    main()
