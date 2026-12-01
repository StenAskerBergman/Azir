"""Validate source GLB metadata for unresolved or locally unconsumed leads.

This is a source inventory, not conversion, identity, faction, or runtime proof.
"""
import argparse
import csv
import json
from pathlib import Path
import struct

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
REPORT = DOC / (PREFIX + 'unassigned source models.md')
ARCHIVE = Path('E:/Downloads/League Universe/3D Models + Animations/Champions')
# The joint Nunu & Willump file uses both names while the regional lead is Nunu.
COMPANION_SOURCE_ALIASES = {'nunu': 'nunu & willump'}
# Rhaast is listed as a separate regional identity, but its source GLB and
# usage row are catalogued under Kayn. Select only the Rhaast-form package.
PACKAGE_ALIASES = {'rhaast': ('kayn', 'ION_rhaast')}


def package_lead(name, usage):
    key = name.casefold()
    if key in PACKAGE_ALIASES:
        source, package = PACKAGE_ALIASES[key]
        row = usage.get(source, {})
        matches = [item.strip() for item in row.get('registered_package_leads', '').split('|')
                   if item.strip().casefold() == ('converted: ' + package).casefold()]
        return ('explicit Kayn source/form match: ' + ' | '.join(matches)) if matches else ''
    return (usage.get(key) or {}).get('registered_package_leads', '')


def rows(name):
    with (DOC / (PREFIX + name)).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def glb(path):
    if not path.resolve().is_relative_to(ARCHIVE.resolve()) or not path.is_file():
        raise ValueError(f'missing or out-of-archive source: {path}')
    with path.open('rb') as f:
        header = f.read(20)
        if len(header) != 20:
            raise ValueError(f'truncated GLB header: {path}')
        magic, version, length, json_length, chunk_type = struct.unpack('<4sII I4s', header)
        if magic != b'glTF' or version != 2 or length != path.stat().st_size or chunk_type != b'JSON':
            raise ValueError(f'invalid GLB header: {path}')
        data = f.read(json_length)
        if len(data) != json_length:
            raise ValueError(f'truncated GLB JSON: {path}')
    content = json.loads(data)
    return len(content.get('meshes', [])), len(content.get('skins', [])), len(content.get('animations', []))


def companion_sources(name):
    """Match the source filename's full owner prefix, not a loose substring."""
    owner = COMPANION_SOURCE_ALIASES.get(name.casefold(), name.casefold())
    folder = ARCHIVE / 'Base Forms and Companions'
    if not folder.is_dir():
        raise ValueError(f'companion source directory missing: {folder}')
    return sorted(path for path in folder.glob('*.glb')
                  if ' - ' in path.stem and path.stem.rsplit(' - ', 1)[0].casefold() == owner)


def regional_source(row):
    """Use the indexed path, or discover a newly added exact-name top-level GLB."""
    if row['source_glb']:
        return Path(row['source_glb']), False
    name = row['identity']
    if not name or Path(name).name != name or '/' in name or '\\' in name:
        raise ValueError(f'unsafe regional source name: {name!r}')
    candidate = ARCHIVE / (name + '.glb')
    return (candidate, True) if candidate.is_file() else (None, False)


def needs_review(row, usage):
    refs = [ref.strip() for ref in row['country_records'].split('|') if ref.strip()]
    countries = {ref.partition(':')[0].casefold() for ref in refs if ':' in ref}
    source_name = PACKAGE_ALIASES.get(row['identity'].casefold(), (row['identity'].casefold(), ''))[0]
    model = usage.get(source_name, {})
    no_scanned_consumer = not any(model.get(field, '').strip() for field in (
        'non_debug_decision_references', 'other_local_script_references',
        'entity_attachment_references'))
    return (not refs or len(countries) > 1
            or any(':candidate:' in ref or ':lore:' in ref for ref in refs)
            or no_scanned_consumer)


def render():
    usage = {r['champion'].casefold(): r for r in rows('champion model usage.csv')}
    records = [r for r in rows('regional champion leads.csv') if needs_review(r, usage)]
    lines = ['# Unresolved and locally unconsumed regional source models', '',
             'This checks GLB metadata and the converted-package inventory for regional leads with no country link, a candidate or lore-only link, records in multiple countries, or no scanned non-debug model consumer. Multi-country records include political and historical references as well as possible recruits; their presence is a review lead, not proof that every country needs a unit. A character record in one country does not establish a model consumer or a role in another. Country and candidate links do not prove recruitment or the absence of aliases. The local consumer scan can miss dynamic, external or differently named references. Bandle City was removed from the 990 country and off-map encounter plan; those rows remain source references, and a host-country appearance requires separate evidence. No row establishes recruitment, playable model, complete animation, or native rendering. A missing exact filename is not proof that a differently named source does not exist.', '',
             'Refresh with `python -B tools/report_unassigned_source_models.py`; use `--check` to compare the report to current inputs.', '',
             '| Region | Name | 990 scope | Exact champion source | Converted package lead | Companion/form source |', '| --- | --- | --- | --- | --- | --- |']
    for r in records:
        name = r['identity']; path, newly_discovered = regional_source(r)
        if path:
            meshes, skins, animations = glb(path)
            if not newly_discovered and str(animations) != r['source_animation_entries']:
                raise ValueError(f'{name}: animation count differs from regional ledger')
            if not meshes or not skins or not animations:
                raise ValueError(f'{name}: source has no mesh, skin or animation entries')
            model = f'{path.name}: {meshes} mesh(es), {skins} skin(s), {animations} animation entries'
            if newly_discovered:
                model += ' (new exact-name source; reconcile regional ledger)'
        else:
            model = 'No exact top-level champion GLB in snapshot'
        package = (package_lead(name, usage) or 'None matched in package inventory').replace('|', '<br>')
        companions = []
        for extra in companion_sources(name):
            mesh, skin, anim = glb(extra)
            companions.append(f'{extra.name}: {mesh} mesh(es), {skin} skin(s), {anim} animation entries')
        companion = '<br>'.join(companions)
        scope = ('Bandle country/off-map encounter closed' if r['region'] == 'Bandle City'
                 else 'Country records: ' + r['country_records'].replace('|', ',')
                 if r['country_records'].strip() else 'Regional lead; country unassigned')
        lines.append(f"| {r['region']} | {name} | {scope} | {model} | {package} | {companion or 'None identified in this pass'} |")
    lines += ['', 'The source animation counts include all named clips and do not imply that idle, movement, attack and death have been converted or work in HOI4.', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = render()
    if args.check:
        if not REPORT.is_file() or REPORT.read_text(encoding='utf-8') != result:
            raise SystemExit('Unassigned source-model report missing or stale; regenerate it.')
        print('Unassigned source-model report matches current source metadata; runtime remains unverified.')
    else:
        REPORT.write_text(result, encoding='utf-8', newline='\n')
        print(f'Wrote {REPORT}; source metadata only.')


if __name__ == '__main__':
    main()
