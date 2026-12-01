"""Render a country-by-country view of the character evidence ledgers.

The report copies source claims; it does not assess their correctness or mark
any country complete. Run with --check to detect stale generated output.
"""
import argparse
import csv
import hashlib
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
COVERAGE = DOC / (PREFIX + 'country coverage.csv')
PATHS = DOC / (PREFIX + 'reviewed character paths.csv')
REPORT = DOC / (PREFIX + 'country progress.md')


def read_rows(path):
    with path.open(encoding='utf-8-sig', newline='') as source:
        reader = csv.DictReader(source, strict=True)
        if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
            raise ValueError(f'{path.name}: missing or duplicate column names')
        rows = []
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f'{path.name}: incorrect column count near line {reader.line_num}')
            rows.append(row)
        return rows


def escape(value):
    return (value or '').replace('\\', '\\\\').replace('|', '\\|').replace('\r', ' ').replace('\n', ' ')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def render():
    countries = read_rows(COVERAGE)
    grouped = defaultdict(list)
    for row in read_rows(PATHS):
        grouped[row['country_tag']].append(row)
    tags = [row['tag'] for row in countries]
    if len(tags) != len(set(tags)):
        raise ValueError('duplicate country tag in coverage ledger')
    missing = sorted(set(grouped) - set(tags))
    if missing:
        raise ValueError('reviewed paths lack country coverage: ' + ', '.join(missing))
    lines = [
        '# Runeterra character progress by country', '',
        'Generated from the two catalog ledgers. A row is an evidence record or lead, '
        'not proof of an approved roster, playable unit, or completed review. '
        'Character records may represent the same person in different countries.', '',
        f'Country coverage SHA-256: `{digest(COVERAGE)}`  ',
        f'Reviewed paths SHA-256: `{digest(PATHS)}`', '',
        'Refresh with `python -B tools/render_character_catalog_progress.py`; '
        'check freshness with the same command plus `--check`. '
        'Run `python -B tools/character_catalog_checkpoint.py --verify-last` '
        'to check the broader source snapshot. Neither check verifies gameplay.', '',
    ]
    for country in countries:
        tag = country['tag']
        records = grouped[tag]
        lines += [f'## {escape(country["country"])} ({escape(tag)})', '',
                  f'- Roster: {escape(country["character roster review"])}',
                  f'- Recruitment: {escape(country["recruitment routes review"])}',
                  f'- 3D units: {escape(country["3D unit review"])}',
                  f'- Native verification: {escape(country["native verification"])}',
                  f'- Notes: {escape(country["notes"])}', '']
        if not records:
            lines += ['No reviewed person-country record in this ledger; this does not establish an empty roster.', '']
            continue
        lines += ['| Person / record | Existing role and entry | Unit path | Model | Open evidence |',
                  '| --- | --- | --- | --- | --- |']
        for row in records:
            identity = f'{row["identity"]} (`{row["character_id"]}`; {row["kind"]})'
            role = f'{row["defined_roles_and_gates"]} Source: {row["entry_source"]}'
            columns = (identity, role, row['champion_unit_path'], row['model_status'], row['open_evidence'])
            lines.append('| ' + ' | '.join(escape(column) for column in columns) + ' |')
        lines.append('')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = render()
    if args.check:
        if not REPORT.is_file() or REPORT.read_text(encoding='utf-8') != result:
            raise SystemExit('Country progress report missing or stale; regenerate it.')
        print('Country progress report matches both input ledgers; source and gameplay truth are not verified.')
    else:
        REPORT.write_text(result, encoding='utf-8', newline='\n')
        print(f'Wrote {REPORT}; this is an evidence view, not a completion audit.')


if __name__ == '__main__':
    main()
