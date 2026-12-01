"""Report exact adviser trait source joins for modeled history recruits."""
import argparse
import csv
from pathlib import Path
from build_character_history_index import DOC
from check_champion_formation_links import direct_blocks
from validate_hoi4_mod import strip_comments
from report_opening_commander_traits import definitions

OUTPUT = DOC / 'Runeterra Character Catalog - opening adviser trait gaps.md'


def collect():
    country = definitions('common/country_leader')
    unit = definitions('common/unit_leader')
    with (DOC / 'Runeterra Character Catalog - modeled recruit reconciliation.csv').open(encoding='utf-8-sig', newline='') as f:
        roster = list(csv.DictReader(f))
    gaps, roles, references = [], 0, 0
    for row in roster:
        lead = row['modeled_definitions']
        if ' | ' in lead or not lead:
            raise ValueError(f"Ambiguous character source: {row['tag']} {row['character_id']}")
        _, address = lead.split(':', 1)
        filename, _ = address.rsplit(':', 1)
        path = Path(filename)
        source = strip_comments(path.read_text(encoding='utf-8-sig', errors='replace'))
        characters = dict(direct_blocks(dict(direct_blocks(source))['characters']))
        for role, body in direct_blocks(characters[row['character_id']]):
            if role != 'advisor':
                continue
            roles += 1
            for name, trait_body in direct_blocks(body):
                if name != 'traits':
                    continue
                for trait in trait_body.split():
                    references += 1
                    if trait not in country:
                        case = sorted(name for name in country if name.casefold() == trait.casefold())
                        unit_sources = ' | '.join(unit.get(trait, [])) or 'None in modeled unit-leader files'
                        gaps.append((row['tag'], row['character_id'], trait, str(path), ', '.join(case) or 'None', unit_sources))
    return gaps, roles, references


def render():
    gaps, roles, references = collect()
    lines = ['# Opening adviser trait source gaps', '',
             'Modeled literal history-recruit statements, including registrations later retired, are joined to exact country-leader trait definitions. Case-only and unit-leader references are leads, not equivalent definitions. '
             'This is not proof of runtime loading, active playset, trait behavior, later role grants or intended bonuses.', '',
             f'{roles} adviser role blocks; {references} trait uses; {len(gaps)} uses without an exact modeled country-leader definition.', '',
             '| Country | Character ID | Adviser trait without exact definition | Character source | Case-only country trait | Exact unit trait source lead |',
             '| --- | --- | --- | --- | --- | --- |']
    for row in gaps:
        lines.append('| ' + ' | '.join(str(item).replace('|', r'\|') for item in row) + ' |')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            raise SystemExit('Opening adviser trait report is missing or stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8')
    print('Opening adviser trait sources compared; native behavior unverified.')


if __name__ == '__main__':
    main()
