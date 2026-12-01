"""Report source-level commander trait joins for modeled history recruits.

This models same-path file replacement, not native engine behavior or scripted
later role grants. Missing definitions are leads, not permission to invent stats.
"""
import argparse
from collections import defaultdict
import csv
from pathlib import Path
import re
from build_character_history_index import DOC, LAYERS
from check_champion_formation_links import direct_blocks
from validate_hoi4_mod import strip_comments

GAME = Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
OUTPUT = DOC / 'Runeterra Character Catalog - opening commander trait gaps.md'
ROLES = {'corps_commander', 'field_marshal', 'navy_leader'}


def selected_files(directory):
    selected = {}
    for layer, root in [('Base game', GAME), *LAYERS]:
        if layer != 'Base game':
            descriptor = (root / 'descriptor.mod').read_text(encoding='utf-8-sig', errors='replace')
            if re.search(r'(?m)^\s*replace_path\s*=\s*"' + re.escape(directory) + r'/?"', descriptor):
                raise ValueError(f'{layer} replaces {directory}; review layer model')
        for path in sorted((root / directory).rglob('*.txt')):
            relative = path.relative_to(root).as_posix().casefold()
            selected[relative] = (layer, path)
    return list(selected.values())


def definitions(directory):
    found = defaultdict(list)
    for layer, path in selected_files(directory):
        source = strip_comments(path.read_text(encoding='utf-8-sig', errors='replace'))
        for name, body in direct_blocks(source):
            if name == 'leader_traits':
                for trait, _ in direct_blocks(body):
                    found[trait].append(f'{layer}: {path}')
    return found


def render():
    unit = definitions('common/unit_leader')
    country = definitions('common/country_leader')
    with (DOC / 'Runeterra Character Catalog - modeled recruit reconciliation.csv').open(encoding='utf-8-sig', newline='') as f:
        roster = list(csv.DictReader(f))
    missing = []
    roles, references = 0, 0
    for row in roster:
        lead = row['modeled_definitions']
        if ' | ' in lead or not lead:
            raise ValueError(f"Ambiguous character source: {row['tag']} {row['character_id']}")
        _, address = lead.split(':', 1)
        filename, _ = address.rsplit(':', 1)
        path = Path(filename)
        source = strip_comments(path.read_text(encoding='utf-8-sig', errors='replace'))
        roots = dict(direct_blocks(source))
        characters = dict(direct_blocks(roots['characters']))
        body = characters[row['character_id']]
        for role, role_body in direct_blocks(body):
            if role not in ROLES:
                continue
            roles += 1
            for name, trait_body in direct_blocks(role_body):
                if name != 'traits':
                    continue
                for trait in trait_body.split():
                    references += 1
                    if trait not in unit:
                        other = ' | '.join(country.get(trait, [])) or 'None in modeled country-leader files'
                        missing.append((row['tag'], row['character_id'], role, trait, str(path), other))
    lines = ['# Opening commander trait source gaps', '',
             'Modeled literal history-recruit statements, including registrations later retired, are joined to exact character definitions and to modeled Base → Runeterra → Quarior → Azir → Generic trait files. '
             'This is an exact-name source join, not proof of engine loading, absence of built-in traits, active playset, later role grants, or desired mechanics. '
             'Country-leader traits are reported separately from unit-leader definitions. Do not infer replacement traits or bonuses.', '',
             f'{roles} source military roles; {references} trait uses; {len(missing)} uses without an exact modeled unit-leader definition.', '',
             '| Country | Character ID | Role | Unit trait without exact definition | Character source | Country-trait source lead |',
             '| --- | --- | --- | --- | --- | --- |']
    for row in missing:
        lines.append('| ' + ' | '.join(str(item).replace('|', r'\|') for item in row) + ' |')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            raise SystemExit('Opening commander trait report is missing or stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8')
    print('Opening commander trait sources compared; role behavior remains unverified.')


if __name__ == '__main__':
    main()
