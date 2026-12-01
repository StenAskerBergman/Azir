"""Find differing same-name country trait bodies referenced by modeled opening advisers."""
import argparse
from collections import defaultdict
import csv
import hashlib
from pathlib import Path
from build_character_history_index import DOC
from check_champion_formation_links import direct_blocks
from report_opening_commander_traits import selected_files
from validate_hoi4_mod import strip_comments

OUTPUT = DOC / 'Runeterra Character Catalog - conflicting adviser traits.md'


def render():
    definitions = defaultdict(list)
    for layer, path in selected_files('common/country_leader'):
        text = strip_comments(path.read_text(encoding='utf-8-sig', errors='replace'))
        for name, body in direct_blocks(text):
            if name != 'leader_traits':
                continue
            for trait, trait_body in direct_blocks(body):
                normalized = ' '.join(trait_body.split())
                definitions[trait].append((layer, path, normalized))
    with (DOC / 'Runeterra Character Catalog - modeled recruit reconciliation.csv').open(encoding='utf-8-sig', newline='') as f:
        roster = list(csv.DictReader(f))
    uses = defaultdict(set)
    for row in roster:
        lead = row['modeled_definitions']
        if not lead or ' | ' in lead:
            raise ValueError(f"Ambiguous character source: {row['tag']} {row['character_id']}")
        _, address = lead.split(':', 1)
        filename, _ = address.rsplit(':', 1)
        text = strip_comments(Path(filename).read_text(encoding='utf-8-sig', errors='replace'))
        characters = dict(direct_blocks(dict(direct_blocks(text))['characters']))
        for role, body in direct_blocks(characters[row['character_id']]):
            if role == 'advisor':
                for key, traits in direct_blocks(body):
                    if key == 'traits':
                        for trait in traits.split():
                            uses[trait].add(f"{row['tag']}:{row['character_id']}")
    lines = ['# Conflicting modeled adviser trait definitions', '',
             'Exact IDs referenced by modeled history-recruit adviser blocks with more than one whitespace-normalized source body. '
             'Different bodies are source conflicts, not proof of engine selection or of different effective gameplay. '
             'Later roles, dynamic recruitment, active playset and native behavior are outside this report.', '',
             '| Trait | Referencing characters | Source definition and normalized body SHA-256 |',
             '| --- | --- | --- |']
    count = 0
    for trait in sorted(uses):
        entries = definitions.get(trait, [])
        if len({body for _, _, body in entries}) < 2:
            continue
        count += 1
        sources = ' ; '.join(f'{layer}: {path} [{hashlib.sha256(body.encode()).hexdigest()}]' for layer, path, body in entries)
        lines.append(f"| `{trait}` | {', '.join(sorted(uses[trait]))} | {sources.replace('|', r'\|')} |")
    lines += ['', f'{count} exact trait IDs have differing normalized source bodies in this bounded scan.', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            raise SystemExit('Conflicting adviser trait report is missing or stale')
    else:
        OUTPUT.write_text(content, encoding='utf-8')
    print('Modeled adviser trait definition conflicts compared; engine resolution unverified.')


if __name__ == '__main__':
    main()
