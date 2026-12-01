"""Compare explicit mod-specific country registrations with the catalog coverage.

This is a lead check, not a statement that any country is playable or loaded.
The vanilla-derived local 00_countries.txt is intentionally outside this check;
other registrations, dynamic tags and DLC layers still need independent review.
"""
import csv
from collections import Counter
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
LAYERS = [('Runeterra', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')),
          ('Quarior', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305')),
          ('Azir', ROOT),
          ('Generic', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3047627784')),
          # Source coverage only: this add-on was not enabled in the inspected saved playset.
          ('Freljord add-on', Path('E:/SteamLibrary/steamapps/workshop/content/394360/3475789614'))]
PATTERN = re.compile(r'^\s*([A-Za-z0-9]{3})\s*=\s*"([^"\r\n]+)"')
OWNER = re.compile(r'\bowner\s*=\s*([A-Za-z0-9]{3})\b')


def registrations(layers):
    for layer, root in layers:
        directory = root / 'common/country_tags'
        if not directory.is_dir():
            raise FileNotFoundError(f'Missing country tag directory: {directory}')
        for path in sorted(directory.glob('*.txt')):
            if layer == 'Azir' and path.name.casefold() == '00_countries.txt':
                continue
            for number, line in enumerate(path.read_text(encoding='utf-8-sig', errors='replace').splitlines(), 1):
                match = PATTERN.match(line)
                if match:
                    yield dict(tag=match.group(1).upper(), layer=layer, path=str(path),
                               line=number, country_file=match.group(2))


def state_owner_leads(layers):
    """Read literal owners in state histories; not an effective-layer audit."""
    for layer, root in layers:
        directory = root / 'history/states'
        if not directory.is_dir():
            continue
        for path in sorted(directory.rglob('*.txt')):
            for number, line in enumerate(path.read_text(encoding='utf-8-sig', errors='replace').splitlines(), 1):
                # State history syntax does not put owner tags in quoted strings.
                for match in OWNER.finditer(line.split('#', 1)[0]):
                    yield dict(tag=match.group(1).upper(), layer=layer,
                               path=str(path), line=number)


def regional_crosslinks(regional, paths):
    """Find dangling references and exact-name leads for manual reconciliation.

    Exact names do not prove identity: unlinked matches are review prompts,
    never automatically added to a regional record.
    """
    by_key = {(row['country_tag'].strip(), row['character_id'].strip()): row for row in paths}
    dangling, unlinked = [], []
    for row in regional:
        refs = set()
        for raw in row['country_records'].split('|'):
            ref = raw.strip()
            if not ref:
                continue
            tag, separator, character_id = ref.partition(':')
            key = (tag, character_id)
            if not separator or key not in by_key:
                dangling.append((row['region'], row['identity'], ref))
            else:
                refs.add(key)
        identity = row['identity'].strip().casefold()
        for key, person in by_key.items():
            if key not in refs and person['identity'].strip().casefold() == identity:
                unlinked.append((row['region'], row['identity'], key[0] + ':' + key[1]))
    return dangling, unlinked


def unlinked_definitions(definitions, paths):
    """Exact-ID leads only; country and active layer need separate review."""
    known = {row['character_id'].strip() for row in paths}
    return [row for row in definitions
            if row['layer'] in ('Runeterra', 'Quarior') and row['character_id'] not in known]


def main():
    coverage_path = DOC / 'Runeterra Character Catalog - country coverage.csv'
    with coverage_path.open(encoding='utf-8-sig', newline='') as source:
        rows = list(csv.DictReader(source))
    tags = [row['tag'].upper() for row in rows]
    if len(tags) != len(set(tags)):
        raise SystemExit('Duplicate country coverage tags')
    missing = [row for row in registrations(LAYERS) if row['tag'] not in tags]
    for row in missing:
        print(f"MISSING {row['tag']}: {row['layer']} {row['path']}:{row['line']} -> {row['country_file']}")
    print(f'{len(tags)} coverage entries; {len(missing)} uncovered mod-specific registrations. '
          'Source leads only; dynamic and vanilla-derived tags are not covered.')
    owners = list(state_owner_leads(LAYERS))
    missing_owners = [row for row in owners if row['tag'] not in tags]
    for row in missing_owners:
        print(f"MISSING STATE OWNER {row['tag']}: {row['layer']} {row['path']}:{row['line']}")
    print(f'{len(owners)} literal state-owner clauses checked; {len(missing_owners)} uncovered. '
          'Conditional effects, effective load order and dynamic countries are not verified.')
    paths_path = DOC / 'Runeterra Character Catalog - reviewed character paths.csv'
    with paths_path.open(encoding='utf-8-sig', newline='') as source:
        paths = list(csv.DictReader(source))
    regional_path = DOC / 'Runeterra Character Catalog - regional champion leads.csv'
    with regional_path.open(encoding='utf-8-sig', newline='') as source:
        regional = list(csv.DictReader(source))
    dangling, unlinked = regional_crosslinks(regional, paths)
    for region, identity, ref in dangling:
        print(f'BROKEN REGIONAL LINK {region} {identity}: {ref}')
    for region, identity, ref in unlinked:
        print(f'REVIEW REGIONAL NAME MATCH {region} {identity}: {ref} (identity not automatically established)')
    no_country_records = [row for row in regional if not row['country_records'].strip()]
    closed_bandle = [row for row in no_country_records if row['region'] == 'Bandle City'
                     and row['campaign_scope'].startswith('Bandle country and off-map encounter closed')]
    print(f'{len(regional)} regional records; {len(dangling)} broken links; '
          f'{len(unlinked)} unlinked exact-name leads; {len(no_country_records)} without any country link '
          f'({len(closed_bandle)} in the closed Bandle country scope). Names and other associations need review.')
    # Exact ID accounting across the two raw Runeterra character-definition
    # scans. A match somewhere is not proof of faction scope or reachability.
    definition_path = DOC / 'Runeterra Character Catalog - all definition leads.csv'
    with definition_path.open(encoding='utf-8-sig', newline='') as source:
        all_definitions = list(csv.DictReader(source))
    definitions = [row for row in all_definitions if row['layer'] in ('Runeterra', 'Quarior')]
    unmatched_definitions = unlinked_definitions(definitions, paths)
    for row in unmatched_definitions:
        print(f"UNLINKED DEFINITION {row['layer']} {row['character_id']}: {row['path']}:{row['line']}")
    print(f'{len(definitions)} Runeterra/Quarior definition leads; {len(unmatched_definitions)} without an exact catalog ID. '
          'Matching IDs do not prove country assignment, effective layer or recruitment.')
    # Local files with this convention contain project-specific characters.
    # This deliberately does not classify the thousands of copied vanilla IDs
    # as Runeterra people; it also cannot cover custom files with other names.
    custom = [row for row in all_definitions if row['layer'] == 'Azir'
              and row['path'].casefold().endswith('_characters.txt')]
    known = {row['character_id'].strip() for row in paths}
    unlinked_custom = [row for row in custom if row['character_id'] not in known]
    for row in unlinked_custom:
        print(f"UNLINKED LOCAL CUSTOM DEFINITION {row['character_id']}: {row['path']}:{row['line']}")
    print(f'{len(custom)} local _characters.txt definition leads; {len(unlinked_custom)} without an exact catalog ID. '
          'Other file names, assignment, effective layer and recruitment remain open.')
    reviewed_counts = Counter(row['country_tag'].strip().upper() for row in paths)
    stale = sorted(row['tag'].upper() for row in rows
                   if row['character roster review'].strip().casefold() == 'unassessed'
                   and reviewed_counts[row['tag'].upper()])
    unknown = sorted(tag for tag in reviewed_counts if tag and tag not in tags)
    if stale:
        print('REVIEW coverage marked unassessed despite character-path records: '
              + ', '.join(f'{tag} ({reviewed_counts[tag]})' for tag in stale))
        print('Review the evidence before changing status; candidate records alone do not establish a roster.')
    if unknown:
        print('REVIEW character-path tags without coverage rows: ' + ', '.join(unknown))
    if missing or missing_owners or dangling or unmatched_definitions or unlinked_custom:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
