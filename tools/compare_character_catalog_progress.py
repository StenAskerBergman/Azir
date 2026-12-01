"""Compare current catalog rows with the latest checkpoint, not runtime behavior."""
import argparse
import csv
import json
from pathlib import Path
from character_catalog_log import read_last_checkpoint, read_recent_checkpoints

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
COUNTRY_FIELDS = ('character roster review', 'recruitment routes review', '3D unit review', 'native verification')
PERSON_FIELDS = ('identity', 'defined_roles_and_gates', 'champion_unit_path', 'model_status', 'open_evidence')


def snapshot(coverage, people):
    countries, characters = {}, {}
    for row in coverage:
        key = row['tag']
        if key in countries:
            raise ValueError(f'duplicate country tag: {key}')
        countries[key] = {field: row[field] for field in COUNTRY_FIELDS}
    for row in people:
        key = json.dumps([row['country_tag'], row['character_id'], row['kind']], ensure_ascii=False)
        if key in characters:
            raise ValueError(f'duplicate character record: {key}')
        characters[key] = {field: row[field] for field in PERSON_FIELDS}
    return {'countries': countries, 'characters': characters}


def changes(before, after):
    result = []
    for section in ('countries', 'characters'):
        old, new = before[section], after[section]
        for key in sorted(old.keys() | new.keys()):
            if key not in old:
                result.append((section, key, 'added'))
            elif key not in new:
                result.append((section, key, 'removed'))
            else:
                fields = [field for field in new[key] if old[key].get(field) != new[key][field]]
                if fields:
                    result.append((section, key, ', '.join(fields)))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--previous', action='store_true', help='Compare the two latest checkpoints instead of current rows')
    args = parser.parse_args()
    log = DOC / (PREFIX + 'checkpoints.jsonl')
    if args.previous:
        records = read_recent_checkpoints(log, 2)
        if len(records) < 2 or any('progress_rows' not in record for record in records):
            raise SystemExit('Two row-level checkpoints are needed; earlier checkpoints cannot be reconstructed.')
        latest, previous = records
        delta = changes(previous['progress_rows'], latest['progress_rows'])
        print(f"Compared checkpoints {previous['recorded_utc']} and {latest['recorded_utc']}: {len(delta)} changed records.")
        for section, key, detail in delta:
            print(f'{section}: {key}: {detail}')
        print('Changes are edits to catalog claims, not proof of completed work or in-game behavior.')
        return
    record = read_last_checkpoint(log)
    if 'progress_rows' not in record:
        raise SystemExit('Latest checkpoint predates row-level snapshots; record a new checkpoint first.')
    tables = []
    for name in ('country coverage.csv', 'reviewed character paths.csv'):
        with (DOC / (PREFIX + name)).open(encoding='utf-8-sig', newline='') as stream:
            tables.append(list(csv.DictReader(stream)))
    delta = changes(record['progress_rows'], snapshot(*tables))
    print(f"Compared to checkpoint {record['recorded_utc']}: {len(delta)} changed records.")
    for section, key, detail in delta:
        print(f'{section}: {key}: {detail}')
    print('Changes are edits to catalog claims, not proof of completed work or in-game behavior.')


if __name__ == '__main__':
    main()
