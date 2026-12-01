"""Join champion source names to registered model packages and decision references.

This is a name-based source inventory, not proof of model identity, gameplay
reachability, animation quality, country affiliation or engine loading.
"""
import argparse
import csv
import io
import re
from collections import defaultdict
from pathlib import Path
from validate_hoi4_mod import strip_comments

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
OUT = DOC / (PREFIX + 'champion model usage.csv')

# Explicit aliases where package names cannot be matched to the archive name.
PACKAGE_ALIASES = {
    'BLG_fortune': 'Miss Fortune', 'DEM_jarvan': 'Jarvan IV',
    'DEM_shyvana_dragon': 'Shyvana',
    'IXT_nidalee_human': 'Nidalee', 'IXT_nidalee_cougar': 'Nidalee',
    'SHI_elise_human': 'Elise', 'SHI_elise_spider': 'Elise',
    # Rhaast's separate Slayer-form geometry is embedded in Kayn.glb; this
    # associates the source file, not the two characters' in-world identities.
    'ION_rhaast': 'Kayn', 'ION_xayah_wing': 'Xayah',
    'ZAU_renata': 'Renata Glasc',
}
# These are identity associations only; they do not establish that a legacy
# package was produced from the corresponding archived GLB.
EXISTING_ALIASES = {
    'shurima_azir_champion': 'Azir', 'voi_reksai': "Rek'Sai",
    'voi_roster_belveth': "Bel'Veth", 'voi_roster_kogmaw': "Kog'Maw",
    'voi_roster_chogath': "Cho'Gath", 'voi_roster_kaisa': "Kai'Sa",
    'voi_roster_jax': 'Jax', 'voi_roster_zilean': 'Zilean',
}
COMPANION_PACKAGES = {'DEM_valor'}


def read(name):
    with (DOC / (PREFIX + name)).open(encoding='utf-8-sig', newline='') as source:
        return list(csv.DictReader(source))


def normalize(value):
    return re.sub(r'[^a-z0-9]', '', value.casefold())


def generate(check=False):
    sources = read('champion source snapshot.csv')
    converted = read('converted asset manifest.csv')
    existing = read('existing unit graphics.csv')
    source_names = {normalize(row['champion']): row['champion'] for row in sources}
    if len(source_names) != len(sources):
        raise SystemExit('Ambiguous normalized archive names; resolve before generating inventory')
    packages = defaultdict(list)
    for row in converted:
        packages[row['package']].append(row)
    associations = defaultdict(list)
    unresolved = []
    for package, files in sorted(packages.items()):
        if package in COMPANION_PACKAGES:
            continue
        key = normalize(PACKAGE_ALIASES.get(package, package.split('_', 1)[-1]))
        if key not in source_names:
            unresolved.append(package)
            continue
        associations[key].append(('converted', package, files))
    old_packages = defaultdict(list)
    for row in existing:
        old_packages[row['package']].append(row)
    for package, name in EXISTING_ALIASES.items():
        if package not in old_packages or normalize(name) not in source_names:
            raise SystemExit(f'Missing existing package or archive identity: {package} / {name}')
        associations[normalize(name)].append(('existing identity lead', package, old_packages[package]))
    if unresolved:
        raise SystemExit('Unmapped converted packages: ' + ', '.join(unresolved))

    decision_sources = [(path.relative_to(ROOT).as_posix(), strip_comments(path.read_text(encoding='utf-8-sig', errors='replace')))
                        for path in sorted((ROOT / 'common/decisions').glob('*.txt'))
                        if not path.stem.casefold().endswith('_debug')]
    other_sources = []
    for directory in ('common/scripted_effects', 'common/national_focus', 'common/on_actions', 'events', 'history/units'):
        for path in sorted((ROOT / directory).glob('*.txt')):
            other_sources.append((path.relative_to(ROOT).as_posix(),
                                  strip_comments(path.read_text(encoding='utf-8-sig', errors='replace'))))
    attachment_sources = []
    for path in sorted((ROOT / 'gfx/entities').glob('*.asset')):
        text = strip_comments(path.read_text(encoding='utf-8-sig', errors='replace'))
        for block in re.findall(r'\battach\s*=\s*\{([^{}]*)\}', text):
            for target in re.findall(r'\b(?!name\b)[A-Za-z_][A-Za-z0-9_]*\s*=\s*\"([^\"]+)\"', block):
                attachment_sources.append((target, path.relative_to(ROOT).as_posix()))
    rows = []
    for source in sources:
        entries = associations.get(normalize(source['champion']), [])
        entities, references, other_references, attachments = set(), set(), set(), set()
        for _, _, files in entries:
            for item in files:
                if not item['path'].startswith('gfx/entities/') or not item['path'].endswith('.asset'):
                    continue
                asset = ROOT / item['path']
                text = asset.read_text(encoding='utf-8-sig', errors='replace')
                entities.update(re.findall(r'\bentity\s*=\s*\{\s*name\s*=\s*"?([^"\s}]+)', text))
        referenced_entities = set()
        for entity in entities:
            for name, text in decision_sources:
                if re.search(r'\boverride_model\s*=\s*' + re.escape(entity) + r'\b', text):
                    references.add(entity + ' -> ' + name)
                    referenced_entities.add(entity)
            for name, text in other_sources:
                if re.search(r'\boverride_model\s*=\s*' + re.escape(entity) + r'\b', text):
                    other_references.add(entity + ' -> ' + name)
                    referenced_entities.add(entity)
            for target, name in attachment_sources:
                if entity == target:
                    attachments.add(entity + ' -> ' + name)
                    referenced_entities.add(entity)
        rows.append({
            'champion': source['champion'], 'source_glb': source['source_glb'],
            'source_animation_entries': source['source_animations'],
            'registered_package_leads': ' | '.join(kind + ': ' + package for kind, package, _ in entries),
            'registered_entities': ' | '.join(sorted(entities)),
            'non_debug_decision_references': ' | '.join(sorted(references)),
            'other_local_script_references': ' | '.join(sorted(other_references)),
            'entity_attachment_references': ' | '.join(sorted(attachments)),
            'entities_without_scanned_consumer': ' | '.join(sorted(entities - referenced_entities)),
            'assessment': ('No matched inventoried package; aliases and other layers remain open.' if not entries
                           else ('Dragon package comes from Base Forms and Companions/Shyvana - Dragon.glb, not the top-level human GLB; route, appearance, motion and runtime unverified.'
                                 if source['champion'] == 'Shyvana' else
                                 'Name association and source references only; route, appearance, motion and runtime unverified.')),
        })
    output = io.StringIO(newline='')
    writer = csv.DictWriter(output, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    report = output.getvalue()
    if check:
        if not OUT.is_file() or OUT.read_bytes().decode('utf-8-sig') != report:
            raise SystemExit('Champion model usage report is stale; run python -B tools/reconcile_champion_model_usage.py')
    else:
        with OUT.open('w', encoding='utf-8-sig', newline='') as target:
            target.write(report)
    print(f'{len(rows)} source champions; {sum(bool(r["registered_package_leads"]) for r in rows)} with package leads; '
          f'{sum(bool(r["non_debug_decision_references"]) for r in rows)} with non-debug decision references; '
          f'{sum(bool(r["other_local_script_references"]) for r in rows)} with other scanned local script references')
    print('Attachment references show source links only; parent reachability and engine rendering remain unverified.')
    print('Identity associations are leads, not proof of playable or visually verified models.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Fail if the existing report is stale')
    generate(check=parser.parse_args().check)
