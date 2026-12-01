"""Reconcile indexed local recruit calls with a stated source-layer model.

This is not an engine load-order, scope, reachability, or roster-completeness
check. Integrated Runeterra and the Freljord add-on are separate configurations.
"""
import argparse
from collections import defaultdict
from pathlib import Path
import re

from build_character_history_index import DOC, LAYERS, included, read

REPORT = DOC / 'Runeterra Character Catalog - local recruit definitions.md'


def classify(identifier, exact, folded):
    matches = exact.get(identifier, [])
    if matches:
        return 'exact-case definition lead', matches
    variants = folded.get(identifier.casefold(), [])
    return ('case-only definition lead', variants) if variants else ('no modeled definition lead', [])


def escape(value):
    return str(value).replace('|', r'\|').replace('\r', ' ').replace('\n', ' ')


def render():
    # The included() model handles same-path overlays, but does not model a
    # whole-directory character replacement. Do not silently guess if one is
    # introduced into any of its declared source layers.
    for layer, root in LAYERS:
        descriptor = root / 'descriptor.mod'
        if not descriptor.is_file():
            raise ValueError(f'{layer}: descriptor is unavailable')
        text = descriptor.read_text(encoding='utf-8-sig', errors='replace')
        if re.search(r'(?m)^\s*replace_path\s*=\s*"common/characters/?"', text):
            raise ValueError(f'{layer}: character-directory replacement requires a new overlay model')
    exact, folded = defaultdict(list), defaultdict(list)
    for row in read('Runeterra Character Catalog - all definition leads.csv'):
        if not included(row):
            continue
        exact[row['character_id']].append(row)
        folded[row['character_id'].casefold()].append(row)
    calls = []
    for filename, target_field in (
        ('Runeterra Character Catalog - history entry leads.csv', 'target'),
        ('Runeterra Character Catalog - scripted character call leads.csv', 'character_id'),
    ):
        for row in read(filename):
            if row['layer'] == 'Azir' and row['operation'] == 'recruit_character':
                calls.append((row['path'], int(row['line']), row[target_field]))
    lines = ['# Indexed local recruitment calls and modeled definitions', '',
             'This compares indexed literal Azir calls in country histories and the six scanned script directories '
             'with case-preserved definition IDs in a Runeterra → Quarior → Azir → Generic same-path overlay model. '
             'Integrated Runeterra and the Freljord add-on are separate configurations and are not mixed into this model. '
             'A definition lead does not prove the active playset, engine loading, country scope, condition, reachability, '
             'character identity, or a complete roster. Dynamic calls and unscanned directories may be absent.', '',
             'Refresh with `python -B tools/report_local_recruit_definitions.py`; use `--check` for freshness.', '',
             '| Local call | Character ID | Classification | Modeled definition source leads |',
             '| --- | --- | --- | --- |']
    counts = defaultdict(int)
    for path, line, identifier in sorted(calls, key=lambda row: (row[0].casefold(), row[1], row[2])):
        status, matches = classify(identifier, exact, folded)
        counts[status] += 1
        sources = ' | '.join(f"{row['layer']}: {row['path']}:{row['line']} [{row['character_id']}]" for row in matches) or 'None in modeled source layers'
        lines.append(f'| {escape(path)}:{line} | `{escape(identifier)}` | {status} | {escape(sources)} |')
    lines += ['', f"{len(calls)} indexed local calls: {counts['exact-case definition lead']} with exact-case definition leads; "
              f"{counts['case-only definition lead']} case-only; {counts['no modeled definition lead']} without a modeled definition lead. "
              'Counts are source leads, not proof of recruitment or playable units.', '']
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args(argv)
    output = render()
    if args.check:
        if not REPORT.is_file() or REPORT.read_text(encoding='utf-8') != output:
            raise SystemExit('Local recruit-definition report is missing or stale')
    else:
        REPORT.write_text(output, encoding='utf-8', newline='\n')
    print('Indexed local recruit-definition report is current; engine recruitment remains unverified.')


if __name__ == '__main__':
    main()
