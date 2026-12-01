"""Package verified local portrait inputs; this is not a complete mod or playset."""
import argparse
import hashlib
import json
import struct
from pathlib import Path
import zipfile

from check_animated_champion_portraits import check

ROOT = Path(__file__).resolve().parents[1]
STATIC = 'gfx/leaders/IXT/portrait_ixt_skarner_large.dds'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--verify-existing', action='store_true')
    args = parser.parse_args(argv)
    if args.verify_existing != args.output.is_file():
        parser.error('verification requires an existing file; packaging requires a new path')
    errors, sources, pairs = check()
    if errors:
        raise SystemExit('Portrait validation failed: ' + '; '.join(errors))
    sources.add(STATIC)
    entries = {}
    for name in sorted(sources):
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT.resolve()) or not path.is_file():
            raise SystemExit(f'Missing or unsafe source: {name}')
        entries[name] = path.read_bytes()
    static = entries[STATIC]
    if len(static) < 128 or static[:4] != b'DDS ' or struct.unpack_from('<II', static, 12) != (210, 156):
        raise SystemExit('Skarner portrait does not have the expected 156x210 DDS header')
    metadata = {
        'sha256': {name: digest(data) for name, data in entries.items()},
        'documented_animated_pairs': pairs,
        'limits': 'Portrait textures and sprite-definition files only; character definitions, other graphics, dependencies and in-game playback are not included or verified.',
    }
    manifest = (json.dumps(metadata, sort_keys=True, indent=2) + '\n').encode('utf-8')
    if not args.verify_existing:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(args.output, 'x', zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
            for name, data in entries.items():
                archive.writestr(name, data)
            archive.writestr('PORTRAIT_MANIFEST.json', manifest)
    with zipfile.ZipFile(args.output) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or set(names) != set(entries) | {'PORTRAIT_MANIFEST.json'}:
            raise SystemExit('Portrait archive membership differs from current sources')
        if archive.testzip():
            raise SystemExit('Portrait archive CRC check failed')
        for name, data in entries.items():
            if digest(archive.read(name)) != digest(data):
                raise SystemExit(f'Portrait archive content differs: {name}')
        if archive.read('PORTRAIT_MANIFEST.json') != manifest:
            raise SystemExit('Portrait archive manifest differs')
    for name, data in entries.items():
        if digest((ROOT / name).read_bytes()) != digest(data):
            raise SystemExit(f'Portrait source changed during verification: {name}')
    print(f'Verified {len(entries)} portrait files and {pairs} animated pairs: {args.output.resolve()}')
    print('Partial recovery archive only; in-game playback and full mod dependencies remain unverified.')


if __name__ == '__main__':
    main()
