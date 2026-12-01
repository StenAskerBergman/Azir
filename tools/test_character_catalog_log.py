"""Exercise checkpoint tail reading with large, Unicode and incomplete records."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from character_catalog_log import read_last_checkpoint, read_recent_checkpoints


def main():
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'checkpoints.jsonl'
        first = {'note': 'older', 'payload': 'a' * 150000}
        last = {'note': 'Fae’lor', 'payload': 'b' * 70000}
        path.write_text(json.dumps(first) + '\n' + json.dumps(last, ensure_ascii=False) + '\n', encoding='utf-8')
        if read_last_checkpoint(path) != last:
            raise SystemExit('Large Unicode checkpoint tail did not match')
        if read_recent_checkpoints(path, 2) != [last, first]:
            raise SystemExit('Recent checkpoint history did not match')
        path.write_text(json.dumps(last), encoding='utf-8')
        try:
            read_last_checkpoint(path)
        except ValueError:
            pass
        else:
            raise SystemExit('Incomplete checkpoint tail was accepted')
    print('Large Unicode and incomplete checkpoint tail fixtures passed.')


if __name__ == '__main__':
    main()
