"""Snapshot checkpointed local text sources, not a complete mod or playset."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys
import zipfile
from character_catalog_log import read_last_checkpoint

ROOT = Path(__file__).resolve().parents[1]
CHECKPOINT = ROOT / 'documentation/Runeterra Character Catalog - checkpoints.jsonl'
EXTENSIONS = {'.txt', '.yml', '.yaml', '.py', '.md', '.csv', '.json'}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python -B tools/package_character_catalog_snapshot.py NEW_OUTPUT.zip')
    output = Path(sys.argv[1])
    if output.exists():
        raise SystemExit('Output exists; choose a new path')
    checkpoint = read_last_checkpoint(CHECKPOINT)
    expected = {}
    for key in ('local_catalog_sources', 'source_files'):
        for raw, sha in checkpoint[key].items():
            rel = PurePosixPath(raw)
            if (rel.is_absolute() or '..' in rel.parts or not rel.parts
                    or rel.parts[0] in ('gfx', 'output') or rel.suffix.lower() not in EXTENSIONS):
                continue
            if raw in expected and expected[raw] != sha:
                raise SystemExit(f'Checkpoint has conflicting hashes: {raw}')
            expected[raw] = sha
    for item in checkpoint['files'].values():
        expected['documentation/' + item['file']] = item['sha256']
    entries = {}
    for name, sha in sorted(expected.items()):
        path = (ROOT / Path(*PurePosixPath(name).parts)).resolve()
        if not path.is_relative_to(ROOT.resolve()) or not path.is_file():
            raise SystemExit(f'Missing or invalid checkpoint source: {name}')
        data = path.read_bytes()
        if digest(data) != sha:
            raise SystemExit(f'Source changed since checkpoint: {name}; create a fresh checkpoint first')
        entries[name] = data
    metadata = {'checkpoint': checkpoint, 'bundled_sha256': {name: digest(data) for name, data in entries.items()},
                'limits': 'Local checkpointed text subset only. Graphics, external dependencies, full mod and runtime evidence are not included.'}
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, 'x', zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for name, data in entries.items():
            archive.writestr(name, data)
        archive.writestr('SNAPSHOT_MANIFEST.json', json.dumps(metadata, ensure_ascii=False, indent=2) + '\n')
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() or len(archive.namelist()) != len(set(archive.namelist())):
            raise SystemExit('Snapshot ZIP failed CRC or duplicate-name check')
        for name, data in entries.items():
            if digest(archive.read(name)) != digest(data):
                raise SystemExit(f'Snapshot member mismatch: {name}')
    for name, sha in expected.items():
        if digest((ROOT / Path(*PurePosixPath(name).parts)).read_bytes()) != sha:
            raise SystemExit(f'Source changed while packaging: {name}; snapshot is not current')
    print(f'Verified {len(entries)} checkpointed local text files: {output.resolve()}')
    print(f'Snapshot SHA-256: {digest(output.read_bytes())}')
    print('Partial snapshot only; graphics, dependencies, complete mod and native behavior are not verified.')


if __name__ == '__main__':
    main()
