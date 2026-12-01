"""Reconcile modeled starting legacy leaders with reviewed catalog identities.

This is a source lead generator, not a runtime loader or a complete roster.
Rebuild raw legacy leads and the history index first after source changes.
"""
import csv
from collections import defaultdict
from pathlib import Path
from build_character_history_index import DOC, LAYERS, included, read

OUT = DOC / 'Runeterra Character Catalog - legacy reconciliation.csv'
FIELDS = ['tag', 'name_or_key', 'history_layer', 'history_path', 'lines',
          'ideologies', 'picture_paths', 'picture_files_found', 'competing_history_files', 'catalog_matches', 'status']


def main():
    reviewed = read('Runeterra Character Catalog - reviewed character paths.csv')
    groups = defaultdict(list)
    for row in read('Runeterra Character Catalog - legacy leader leads.csv'):
        if included(row):
            groups[(row['tag'], row['name_or_key'], row['layer'], row['path'])].append(row)
    output = []
    for (tag, name, layer, path), rows in sorted(groups.items()):
        pictures = sorted({x['picture'] for x in rows if x['picture']})
        found = []
        for picture in pictures:
            for label, root in reversed(LAYERS):
                target = root / picture.replace('\\', '/')
                if target.is_file():
                    found.append(f'{picture} [{label}: {target}]')
                    break
        matches = [r for r in reviewed if r['country_tag'] == tag and (
                   (name and (r['identity'].casefold() == name.casefold() or
                              r['character_id'].casefold() == ('legacy:' + name).casefold())) or
                   (not name and r['character_id'] == 'legacy:[unnamed]') or
                   (tag == 'URS' and name == 'The Volibear' and r['identity'] == 'Volibear'))]
        candidates = []
        for candidate_layer, root in LAYERS:
            for candidate in sorted((root / 'history/countries').glob(tag + ' - *.txt')):
                if included({'layer': candidate_layer, 'path': str(candidate)}):
                    candidates.append(f'{candidate_layer}: {candidate}')
        competing = candidates if len(candidates) > 1 else []
        status = 'catalog record matched; identity and route may need review' if matches else 'unmatched lead; identity and conditions need review'
        output.append(dict(tag=tag, name_or_key=name or '[unnamed]', history_layer=layer,
                           history_path=path, lines='; '.join(x['line'] for x in rows),
                           ideologies='; '.join(sorted({x['ideology'] for x in rows if x['ideology']})),
                           picture_paths='; '.join(pictures), picture_files_found='; '.join(found),
                           competing_history_files='; '.join(competing),
                           catalog_matches='; '.join(r['identity'] + ' [' + r['character_id'] + ']' for r in matches),
                           status=status))
    with OUT.open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(output)
    print(f'{len(output)} leader-and-history leads; {sum(bool(x["catalog_matches"]) for x in output)} catalog record matches; '
          f'{sum(not x["catalog_matches"] for x in output)} unmatched. All still need route and identity review; portraits resolved only in modeled layers.')


if __name__ == '__main__':
    main()
