"""List country-prefixed definition IDs absent from the country-person ledger.

A matching prefix does not prove a country assignment or a playable character.
Known ICE and KUM collisions remain visible as historical source leads.
"""
import argparse
import collections
import csv
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
OUT = DOC / (PREFIX + 'unmatched prefixed character leads.csv')


def read(name):
    with (DOC / (PREFIX + name)).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def render():
    tags = {r['tag'].casefold(): r['tag'] for r in read('country coverage.csv')}
    covered = {(r['country_tag'].casefold(), r['character_id'].casefold())
               for r in read('reviewed character paths.csv')}
    leads = collections.defaultdict(list)
    for row in read('all definition leads.csv'):
        parts = row['character_id'].split('_', 1)
        if len(parts) != 2 or parts[0].casefold() not in tags:
            continue
        tag = tags[parts[0].casefold()]
        key = (tag.casefold(), row['character_id'].casefold())
        if key not in covered:
            leads[(tag, row['character_id'])].append(row)
    output = io.StringIO(newline='')
    fields = ('country_tag', 'character_id', 'name_or_key', 'roles', 'layers', 'sources', 'review_status')
    writer = csv.DictWriter(output, fieldnames=fields)
    writer.writeheader()
    for (tag, character), entries in sorted(leads.items()):
        paths = sorted({r['path'] + ':' + r['line'] for r in entries})
        if tag == 'ICE' and all(r['path'].replace('\\', '/').lower().endswith('/common/characters/ice.txt') for r in entries):
            review = 'Historical Iceland source; ICE also names the Freljord add-on Ice Veins tag. Not an established Runeterra roster member; callbacks and effective layers remain open.'
        elif tag == 'KUM' and character == 'KUM_yulbars_khan':
            review = 'Historical Kumul Khanate source; KUM also names Kumangra. Not an established Runeterra roster member; callbacks and effective layers remain open.'
        elif (tag, character) in {('FRO', 'FRO_lissandra'), ('URS', 'URS_volibear'), ('WIN', 'WIN_sejuani')}:
            review = ('Modern integrated definition of the person tracked under a legacy/add-on ID; '
                      'not a separate person. Verify effective layer and recruitment.')
        else:
            review = 'Unreviewed prefix lead; verify identity, country, effective source, recruitment and aliases.'
        writer.writerow({'country_tag': tag, 'character_id': character,
                         'name_or_key': entries[0]['name_or_key'],
                         'roles': ' | '.join(sorted({r['roles'] for r in entries if r['roles']})),
                         'layers': ' | '.join(sorted({r['layer'] for r in entries})),
                         'sources': ' | '.join(paths), 'review_status': review})
    return output.getvalue(), len(leads)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content, count = render()
    if args.check:
        if not OUT.is_file() or OUT.read_bytes().decode('utf-8-sig') != content:
            raise SystemExit('Prefixed character lead report is stale; run python -B tools/report_unmatched_prefixed_characters.py')
    else:
        with OUT.open('w', encoding='utf-8-sig', newline='') as output:
            output.write(content)
    print(f'{count} unmatched country-prefixed IDs; prefix is a lead, not proof of assignment or roster completeness.')


if __name__ == '__main__':
    main()
