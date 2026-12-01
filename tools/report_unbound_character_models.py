"""Join unbound model leads to reviewed records by name or explicit alias lead.

This is a navigation aid, not proof of recruitment, entitlement to a field
unit, effective load order, model quality, or absence of alias matches.
"""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
REPORT = DOC / (PREFIX + 'unbound models by reviewed person.md')
ALIASES = {'jayce': {'jayce talis'}, 'warwick': {'vander / warwick'}}


def rows(name):
    with (DOC / (PREFIX + name + '.csv')).open(encoding='utf-8-sig', newline='') as source:
        return list(csv.DictReader(source))


def cell(value):
    return value.replace('|', r'\|').replace('\r', ' ').replace('\n', ' ')


def render():
    people = rows('reviewed character paths')
    models = rows('champion model usage')
    entries = []
    for model in models:
        entities = model['entities_without_scanned_consumer']
        if not entities:
            continue
        for person in people:
            champion = model['champion'].casefold()
            identity = person['identity'].casefold()
            match = 'exact name' if identity == champion else 'explicit alias lead' if identity in ALIASES.get(champion, set()) else ''
            if match:
                entries.append((person['country_tag'], person['identity'], person['kind'], match, entities,
                                person['champion_unit_path'], person['open_evidence']))
    lines = [
        '# Unbound model leads for reviewed people', '',
        'Display-name and explicitly labeled alias-lead joins between reviewed character records and entities without a scanned consumer. '
        'An alias lead is not proof of identity; in particular, the Vander/Warwick link remains a continuity proposal. '
        'The record kind distinguishes candidates and conditional leads from reviewed persons. '
        'A record may be a historical, conditional or transferred character; neither this join nor the '
        'entity scan establishes a playable unit, intended recruitment, effective load order, or motion '
        'quality. Different-name aliases, attachment and external consumers may be missed. '
        'Read the reviewed path and current code before changing a character or formation.', '',
        'Refresh with `python -B tools/report_unbound_character_models.py`; use `--check` to verify freshness.', '',
        '| Country | Person | Record kind | Match | Entity without scanned consumer | Reviewed unit path | Open evidence |',
        '| --- | --- | --- | --- | --- | --- | --- |',
    ]
    for entry in sorted(entries, key=lambda r: (r[0], r[1].casefold())):
        lines.append('| ' + ' | '.join(cell(v) for v in entry) + ' |')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = render()
    if args.check:
        if not REPORT.is_file() or REPORT.read_text(encoding='utf-8') != result:
            raise SystemExit('Unbound model report missing or stale; regenerate it.')
        print('Unbound model report matches its ledgers; gameplay is not verified.')
    else:
        REPORT.write_text(result, encoding='utf-8', newline='\n')
        print(f'Wrote {REPORT}; name and explicit alias leads only.')


if __name__ == '__main__':
    main()
