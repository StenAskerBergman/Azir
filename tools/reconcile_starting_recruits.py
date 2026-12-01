"""Reconcile modeled history recruits with catalog rows and definition leads.

Models the layer rules in build_character_history_index, not engine loading.
Literal statements may be conditional; competing tag files remain visible.
Run catalog_character_sources.py first when source layers have changed.
"""
import csv
from collections import defaultdict
from pathlib import Path

from build_character_history_index import DOC, included, read

OUT = DOC / 'Runeterra Character Catalog - modeled recruit reconciliation.csv'
FIELDS = ('tag', 'character_id', 'history_layer', 'history_path', 'history_line',
          'catalog_matches', 'modeled_definitions', 'same_file_retire', 'status')


def main():
    histories = read('Runeterra Character Catalog - history entry leads.csv')
    definitions = [row for row in read('Runeterra Character Catalog - all definition leads.csv') if included(row)]
    reviewed = read('Runeterra Character Catalog - reviewed character paths.csv')
    by_id = defaultdict(list)
    by_country_id = defaultdict(list)
    for row in definitions:
        by_id[row['character_id']].append(row)
    for row in reviewed:
        by_country_id[(row['country_tag'], row['character_id'])].append(row)
    retire = {(row['tag'], row['path'], row['target']) for row in histories
              if row['operation'] == 'retire_character' and included(row)}
    rows = []
    for row in histories:
        if row['operation'] != 'recruit_character' or not included(row):
            continue
        matches = by_country_id[(row['tag'], row['target'])]
        definitions_for_id = by_id[row['target']]
        status = []
        if not matches:
            status.append('no exact catalog match')
        if not definitions_for_id:
            status.append('no exact modeled definition')
        if len(definitions_for_id) > 1:
            status.append('multiple modeled definition leads')
        rows.append(dict(tag=row['tag'], character_id=row['target'], history_layer=row['layer'],
                         history_path=row['path'], history_line=row['line'],
                         catalog_matches='; '.join(x['identity'] for x in matches),
                         modeled_definitions=' | '.join(f"{x['layer']}:{x['path']}:{x['line']}" for x in definitions_for_id),
                         same_file_retire='yes' if (row['tag'], row['path'], row['target']) in retire else 'no',
                         status='; '.join(status) or 'matched source leads; runtime and conditions unverified'))
    with OUT.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f'{len(rows)} modeled recruitment statements; '
          f'{sum(not row["catalog_matches"] for row in rows)} without exact catalog match; '
          f'{sum(not row["modeled_definitions"] for row in rows)} without exact modeled definition. '
          'These are source leads, not runtime verification.')


if __name__ == '__main__':
    main()
