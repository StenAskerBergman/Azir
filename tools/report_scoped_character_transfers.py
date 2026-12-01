"""Resolve named scopes and explicit character arguments for transfer leads.

This is a review aid, not an interpreter: a named enclosing scope may be
conditional, shadowed, unreachable, or supplied by an inactive layer. Loops
and dynamic scopes remain unresolved. The destination is not a character ID.
"""
import argparse
import collections
import csv
import io
from pathlib import Path

from catalog_character_sources import DOC
from catalog_character_script_calls import TOKEN

PREFIX = 'Runeterra Character Catalog - '
OUTPUT = DOC / (PREFIX + 'scoped transfer leads.csv')
BARRIERS = {'every_character', 'random_character', 'every_other_country',
            'every_country', 'random_country', 'every_owned_state',
            'every_state', 'random_owned_state'}


def read(name):
    with (DOC / (PREFIX + name)).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, strict=True))


def scopes(path, known):
    text = path.read_text(encoding='utf-8-sig', errors='replace')
    tokens = [m for m in TOKEN.finditer(text) if not m.group().startswith('#')]
    stack = []
    result = collections.defaultdict(list)
    for i, match in enumerate(tokens):
        value = match.group()
        if value == '{':
            key = tokens[i-2].group().strip('"') if i >= 2 and tokens[i-1].group() == '=' else ''
            stack.append(key)
        elif value == '}':
            if not stack:
                raise ValueError(f'unbalanced braces in {path}')
            stack.pop()
        elif value == 'set_nationality' and i + 2 < len(tokens) and tokens[i+1].group() == '=':
            line = text.count('\n', 0, match.start()) + 1
            scope = ''
            evidence = 'unresolved'
            for key in reversed(stack):
                if key.lower() in BARRIERS or key.lower().startswith(('every_', 'random_', 'ordered_')):
                    break
                if key.casefold() in known:
                    scope = known[key.casefold()]
                    evidence = 'enclosing scope' if key == scope else 'case-only enclosing scope'
                    break
            dest = tokens[i+2].group().strip('"')
            if dest == '{':
                # Some effects supply both arguments in the call itself rather
                # than enclosing it in a character scope. Read only direct
                # assignments; nested expressions remain unresolved.
                depth = 1
                args = {}
                j = i + 3
                while j < len(tokens) and depth:
                    token = tokens[j].group()
                    if token == '{':
                        depth += 1
                    elif token == '}':
                        depth -= 1
                    elif depth == 1 and j + 2 < len(tokens) and tokens[j+1].group() == '=':
                        argument = tokens[j+2].group().strip('"')
                        if argument not in ('{', '}'):
                            args[token.casefold()] = argument
                    j += 1
                explicit = args.get('character', '')
                if explicit:
                    scope = known.get(explicit.casefold(), '')
                    evidence = ('explicit argument' if explicit == scope else 'case-only explicit argument') if scope else 'unresolved explicit argument'
                dest = args.get('target_country', '<block>')
            result[line].append((scope, dest, evidence))
    if stack:
        raise ValueError(f'unbalanced braces in {path}')
    return result


def index_identifiers(definitions):
    variants = collections.defaultdict(set)
    for row in definitions:
        if row['character_id']:
            variants[row['character_id'].casefold()].add(row['character_id'])
    # Multiple exact IDs that differ only by case are ambiguous source leads.
    # Do not select one based on input ordering.
    return {key: next(iter(names)) for key, names in variants.items() if len(names) == 1}


def render():
    definitions = read('all definition leads.csv')
    reviewed = read('reviewed character paths.csv')
    known = index_identifiers(definitions)
    matched = collections.defaultdict(list)
    for row in reviewed:
        matched[row['character_id'].casefold()].append(f"{row['country_tag']}: {row['identity']}")
    leads = [row for row in read('scripted character call leads.csv')
             if row['operation'] == 'set_nationality']
    by_path = collections.defaultdict(list)
    for row in leads:
        by_path[row['path']].append(row)
    output = io.StringIO(newline='')
    fields = ['layer', 'path', 'line', 'character_id_lead', 'identity_evidence', 'destination_token',
              'catalog_matches', 'review']
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator='\n')
    writer.writeheader()
    resolved = 0
    for path, rows in sorted(by_path.items()):
        found = scopes(Path(path), known)
        used = collections.Counter()
        for row in rows:
            line = int(row['line'])
            index = used[line]
            used[line] += 1
            if index >= len(found[line]):
                raise ValueError(f'indexed call missing: {path}:{line}')
            character, destination, evidence = found[line][index]
            resolved += bool(character)
            writer.writerow({'layer': row['layer'], 'path': path, 'line': line,
                             'character_id_lead': character, 'identity_evidence': evidence, 'destination_token': destination,
                             'catalog_matches': ' | '.join(matched[character.casefold()]),
                             'review': ('case-only identifier lead; verify exact spelling, engine behavior, scope and layer' if evidence.startswith('case-only')
                                        else 'source lead only; verify scope, destination, layer and reachability') if character
                             else 'unresolved: loop, dynamic scope or unindexed character'})
    return output.getvalue(), len(leads), resolved


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content, total, resolved = render()
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding='utf-8-sig') != content:
            raise SystemExit('Scoped character transfer report is stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8', newline='')
    print(f'{resolved} of {total} transfer calls identify a named character; all remain review leads.')
