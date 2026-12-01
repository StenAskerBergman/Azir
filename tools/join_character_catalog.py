"""Join raw source leads without asserting load order, identity or availability."""
import argparse
import csv
import io
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
ARCHIVE = Path('E:/Downloads/League Universe/3D Models + Animations/Champions')


def read(name):
    with (DOC/name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def norm(s):
    return re.sub('[^a-z0-9]', '', s.lower())


def definition_matches(ident, by_id):
    """Separate exact identifiers from spelling variants that differ by case."""
    candidates = by_id.get(ident.casefold(), [])
    return ([row for row in candidates if row['character_id'] == ident],
            [row for row in candidates if row['character_id'] != ident])


def generate(check=False):
    entries = read('Runeterra Character Catalog - history entry leads.csv')
    definitions = read('Runeterra Character Catalog - all definition leads.csv')
    if not ARCHIVE.is_dir():
        raise SystemExit(f'Champion model archive is unavailable: {ARCHIVE}')
    models = sorted(ARCHIVE.glob('*.glb'), key=lambda path: (path.name.casefold(), path.name))
    by_id = {}
    for row in definitions:
        by_id.setdefault(row['character_id'].casefold(), []).append(row)
    rows = []
    for entry in entries:
        if entry['operation'] != 'recruit_character':
            continue
        ident = entry['target']
        matches, case_only = definition_matches(ident, by_id)
        # A match is a lead, not an assertion that the model is used or intended.
        needles = {norm(ident), norm(re.sub(r'^[A-Za-z0-9]{3}_', '', ident))}
        for match in matches + case_only:
            name = match['name_or_key']
            if ' ' not in name and not name.startswith('GFX_'):
                needles.add(norm(name))
        found = [p for p in models if norm(p.stem) in needles]
        rows.append({
            'country_tag': entry['tag'], 'history_layer': entry['layer'],
            'history_path': entry['path'], 'history_line': entry['line'],
            'character_id': ident, 'matching_definition_count': len(matches),
            'definitions': ' | '.join(f"{m['layer']}:{m['path']}:{m['line']} [{m['name_or_key']}; {m['roles']}]" for m in matches),
            'case_only_definition_count': len(case_only),
            'case_only_definitions': ' | '.join(f"{m['layer']}:{m['path']}:{m['line']} [{m['character_id']}; {m['name_or_key']}; {m['roles']}]" for m in case_only),
            'normalized_model_name_leads': ' | '.join(str(p) for p in found),
            'status': 'unassessed: check effective history, identity, role, routes, aliases and model use',
        })
    if not rows:
        raise SystemExit('No recorded history recruits to join')
    fields = list(rows[0])
    buffer = io.StringIO(newline='')
    writer = csv.DictWriter(buffer, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    content = buffer.getvalue().encode('utf-8-sig')
    output = DOC/'Runeterra Character Catalog - recruited character joins.csv'
    if check:
        if not output.is_file() or output.read_bytes() != content:
            raise SystemExit('Recruited character joins are missing or stale; regenerate them')
    else:
        output.write_bytes(content)
    print(f'{len(rows)} recruit statements; {sum(bool(r["matching_definition_count"]) for r in rows)} with exact-case definition leads; '
          f'{sum(bool(r["case_only_definition_count"]) for r in rows)} with case-only definition leads; '
          f'{sum(bool(r["normalized_model_name_leads"]) for r in rows)} with normalized model-name leads')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Check that the saved join matches current sources')
    generate(check=parser.parse_args().check)


if __name__ == '__main__':
    main()
