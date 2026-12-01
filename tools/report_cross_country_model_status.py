"""Find possible stale model descriptions across exact-name country records.

Exact names are leads, not proof that two records represent the same person.
This does not infer a recipient, recruitment route, or model compatibility.
"""
import argparse
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
LEDGER = DOC / 'Runeterra Character Catalog - reviewed character paths.csv'
REPORT = DOC / 'Runeterra Character Catalog - cross-country model status.md'


def find_leads(rows):
    groups = defaultdict(list)
    for row in rows:
        groups[row['identity'].strip().casefold()].append(row)
    leads = []
    for identity, group in groups.items():
        if len({r['country_tag'] for r in group}) < 2:
            continue
        registered = [r for r in group if 'registered' in r['model_status'].casefold()]
        uncertain = [r for r in group if any(term in r['model_status'].casefold()
                     for term in ('conversion unassessed', 'conversion and recipient',
                                  'conversion pending', 'not converted'))]
        if registered and uncertain:
            leads.append((identity, registered, uncertain))
    return sorted(leads)


def render():
    with LEDGER.open(encoding='utf-8-sig', newline='') as source:
        leads = find_leads(csv.DictReader(source))
    lines = ['# Cross-country model status leads', '',
             'Exact-name matches with a registered model in one record and an '
             'unassessed conversion in another. This is a review lead, not proof '
             'of identity, country assignment, recruitment, or native rendering. '
             'Wording variations and aliases can be missed.', '',
             'Refresh with `python -B tools/report_cross_country_model_status.py`; '
             'use `--check` to verify freshness.', '']
    for identity, registered, uncertain in leads:
        lines.append(f"- {identity}: registered in {', '.join(r['country_tag'] for r in registered)}; "
                     f"conversion marked uncertain in {', '.join(r['country_tag'] for r in uncertain)}.")
    if not leads:
        lines.append('No leads detected by these exact-name and wording rules.')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = render()
    if args.check:
        if not REPORT.is_file() or REPORT.read_text(encoding='utf-8') != result:
            raise SystemExit('Cross-country model status report is stale')
        print('Cross-country model status report is current.')
    else:
        REPORT.write_text(result, encoding='utf-8', newline='\n')
        print(f'Wrote {REPORT}')


if __name__ == '__main__':
    main()
