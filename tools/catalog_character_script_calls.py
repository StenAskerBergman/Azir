"""Enumerate literal character effects outside country histories as review leads.

The result is intentionally not a scope, condition, load-order, or reachability
analysis. Comments and quoted prose are ignored as operations; literal targets
and direct character keys in effect blocks are retained. Dynamic effects and
generated characters need separate review.
"""
import argparse
import csv
import re
from pathlib import Path

from catalog_character_sources import DOC, LAYERS

TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|\#[^\n]*|[{}=]|[^\s{}=#]+')
OPERATIONS = {'recruit_character', 'retire_character', 'promote_character',
              'add_advisor_role', 'add_corps_commander_role', 'add_field_marshal_role',
              'add_country_leader_role', 'remove_advisor_role', 'remove_unit_leader_role',
              'remove_corps_commander_role', 'remove_field_marshal_role', 'set_nationality'}
DIRECTORIES = ('events', 'common/national_focus', 'common/decisions',
               'common/on_actions', 'common/scripted_effects', 'history/units')


def calls(path):
    text = path.read_text(encoding='utf-8-sig', errors='replace')
    matches = [m for m in TOKEN.finditer(text) if not m.group().startswith('#')]
    for i, match in enumerate(matches[:-2]):
        operation = match.group()
        if operation in OPERATIONS and matches[i+1].group() == '=':
            target = matches[i+2].group()
            if target not in ('{', '}', '='):
                if operation == 'set_nationality' or (operation.startswith(('add_', 'remove_')) and target.lower() in ('yes', 'no')):
                    target = '<character scope unresolved>'
                yield text.count('\n', 0, match.start()) + 1, operation, target.strip('"')
            elif target == '{':
                depth = 1
                j = i + 3
                found = False
                while j < len(matches) and depth:
                    value = matches[j].group()
                    if value == '{':
                        depth += 1
                    elif value == '}':
                        depth -= 1
                    elif (depth == 1 and value == 'character' and j + 2 < len(matches)
                          and matches[j+1].group() == '=' and matches[j+2].group() not in ('{', '}', '=')):
                        yield text.count('\n', 0, match.start()) + 1, operation, matches[j+2].group().strip('"')
                        found = True
                    j += 1
                if not found and (operation == 'set_nationality' or operation.startswith(('add_', 'remove_'))):
                    yield text.count('\n', 0, match.start()) + 1, operation, '<character scope unresolved>'


def generate(check=False):
    rows = []
    for layer, root in LAYERS:
        for directory in DIRECTORIES:
            for path in sorted((root / directory).rglob('*.txt')):
                for line, operation, target in calls(path):
                    status = 'lead only: inspect scope, conditions, effective file and reachability'
                    if operation == 'set_nationality':
                        status += '; destination and character scope require source review; scalar target is a country, not a character'
                    if operation == 'promote_character':
                        status += '; scalar forms may be an ideology or yes in character scope, not a character ID'
                    rows.append(dict(layer=layer, path=str(path), line=line,
                                     operation=operation, character_id=target,
                                     status=status))
    output = DOC / 'Runeterra Character Catalog - scripted character call leads.csv'
    fields = ['layer', 'path', 'line', 'operation', 'character_id', 'status']
    if check:
        if not output.is_file():
            raise SystemExit(f'Scripted character-call index missing: {output}')
        with output.open(encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            expected = [{key: str(row.get(key, '')) for key in fields} for row in rows]
            if reader.fieldnames != fields or list(reader) != expected:
                raise SystemExit(f'Scripted character-call index stale: {output}; regenerate and reconcile it')
    else:
        with output.open('w', encoding='utf-8-sig', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)
    print(f'{len(rows)} literal and block-form effect leads across {len(DIRECTORIES)} script directories; scope and reachability unassessed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Compare the index with current sources without writing')
    generate(check=parser.parse_args().check)
