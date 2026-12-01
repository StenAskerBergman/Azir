"""Record evidence-based catalog checkpoints without editing reviewed entries.

Usage: python -B tools/character_catalog_checkpoint.py --note "what changed"
       python -B tools/character_catalog_checkpoint.py --verify-last
The JSONL log is append-only. Counts describe rows and labels, not completed people.
"""
import argparse
from collections import Counter
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from character_catalog_log import read_last_checkpoint

import check_character_country_coverage
import catalog_character_sources
import catalog_character_script_calls
import join_character_catalog
import report_local_recruit_definitions
import report_near_parallel_frames
import report_ixtal_texture_evidence
import report_opening_commander_traits
import report_opening_adviser_traits
import report_conflicting_adviser_traits
import catalog_root_model_sources
import catalog_model_source_transforms
import verify_ixt_reflection_probes
import verify_syndra_attachment_reflection
import verify_syndra_comparison_archive
import verify_qiyana_split_comparison_archive
import package_ixt_combined_comparison
import verify_ixt_continuity_current
import compare_qiyana_source_variants
import check_champion_formation_links
import check_champion_binary_assets
import check_icathia_restoration_characters
import check_champion_ruler_gates
import check_shuriman_champion_training
import check_animated_champion_portraits
import package_character_portraits
import check_demacia_focus_overlay
import check_mre_focus_overlay
import check_targon_adviser_slots
import check_character_trait_repairs
import check_freljord_portrait_candidates
import check_minor_country_leader_dds
import check_freljord_leader_restores
import check_kaisa_recruitment
import check_ixtal_model_debug
import check_ionia_model_debug
import check_champion_asset_packages
import test_champion_animation_graph
import package_freljord_model_debug
import package_champion_graphics
import test_ixt_reflection_stale
import test_history_recruit_case_matching
import render_character_catalog_progress
import render_champion_country_models
import report_unmatched_character_recruits
import report_scripted_recruit_matches
import report_unassigned_source_models
import report_unbound_character_models
import report_cross_country_model_status
import report_unmatched_prefixed_characters
import report_scoped_character_transfers
import test_character_transfer_report
import test_companion_source_matching
import test_champion_geometry_repairs
import test_character_catalog_log
import compare_character_catalog_progress
import test_character_catalog_progress
import audit_zero_tangent_sources
import reconcile_champion_model_usage
import audit_champion_quaternion_continuity

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation'
PREFIX = 'Runeterra Character Catalog - '
INPUTS = {
    'coverage': PREFIX + 'country coverage.csv',
    'unmatched_prefixed': PREFIX + 'unmatched prefixed character leads.csv',
    'scoped_transfers': PREFIX + 'scoped transfer leads.csv',
    'root_model_sources': PREFIX + 'root model sources.csv',
    'source_transform_leads': PREFIX + 'source transform leads.csv',
    'legacy_reconciliation': PREFIX + 'legacy reconciliation.csv',
    'reviewed_paths': PREFIX + 'reviewed character paths.csv',
    'definitions': PREFIX + 'all definition leads.csv',
    'history_entries': PREFIX + 'history entry leads.csv',
    'history_lead_reviews': PREFIX + 'history lead reviews.csv',
    'quaternion_continuity': PREFIX + 'quaternion continuity.csv',
    'scripted_calls': PREFIX + 'scripted character call leads.csv',
    'recruit_joins': PREFIX + 'recruited character joins.csv',
    'modeled_recruits': PREFIX + 'modeled recruit reconciliation.csv',
    'model_sources': PREFIX + 'champion source snapshot.csv',
    'companion_sources': PREFIX + 'companion and form sources.csv',
    'model_appearance_leads': PREFIX + 'model appearance leads.csv',
    'material_alpha_leads': PREFIX + 'material alpha leads.csv',
    'converted_assets': PREFIX + 'converted asset manifest.csv',
    'existing_unit_graphics': PREFIX + 'existing unit graphics.csv',
    'twin_cities_ledger': PREFIX + 'Twin Cities source ledger.csv',
    'regional_champion_leads': PREFIX + 'regional champion leads.csv',
    'champion_model_usage': PREFIX + 'champion model usage.csv',
    'freljord_small_portraits': PREFIX + 'Freljord small portrait candidates.csv',
}
LOG = DOC / (PREFIX + 'checkpoints.jsonl')
EXTERNAL_ROOTS = {
    'runeterra_scripts': Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701'),
    'quarior_scripts': Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305'),
    'integrated_runeterra_scripts': Path('E:/Local Repo/Runeterra/Runeterra'),
    'generic_scripts': Path('E:/SteamLibrary/steamapps/workshop/content/394360/3047627784'),
    # Installed evidence only; this does not assert that the add-on is enabled.
    'freljord_addon_scripts': Path('E:/SteamLibrary/steamapps/workshop/content/394360/3475789614'),
    'metropolis_scripts': Path('E:/SteamLibrary/steamapps/workshop/content/394360/3843431778'),
    'radio_scripts': Path('C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/RuneterraRadio'),
    'champion_archive': Path('E:/Downloads/League Universe/3D Models + Animations/Champions'),
}
GAME_ROOT = Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
GAME_EVIDENCE = ('documentation/triggers_documentation.md',
                 'documentation/effects_documentation.md',
                 'common/idea_tags/00_idea.txt',
                 'common/decisions/_documentation.md', 'gfx/FX/pdxmesh.shader',
                 'gfx/entities/units_infantry.asset',
                 'common/decisions/GER.txt', 'events/WTT_Germany.txt',
                 'common/national_focus/afghanistan.txt',
                 'history/countries/AFG - Afghanistan.txt',
                 'common/on_actions/04_mtg_on_actions.txt',
                 'common/on_actions/09_aat_on_actions.txt', 'common/achievements.txt',
                 'interface/_leader_portraits.gfx', 'gfx/leaders/leader_unknown.dds',
                 'common/units/infantry.txt', 'common/units/artillery.txt')
LEAGUE_KASSADIN_ARCHIVE = Path('E:/Riot Games/League of Legends/Game/DATA/FINAL/Champions/Kassadin.wad.client')
LEAGUE_SYNDRA_ARCHIVE = Path('E:/Riot Games/League of Legends/Game/DATA/FINAL/Champions/Syndra.wad.client')
FRELJORD_ADDON = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3475789614')
LOCAL_CATALOG_DIRS = ('common/characters', 'history/countries', 'history/units', 'history/states', 'common/decisions',
                      'common/national_focus', 'events', 'common/on_actions',
                      'common/scripted_effects', 'common/scripted_triggers',
                      'common/units', 'common/technologies', 'common/unit_leader',
                      'common/country_leader', 'localisation/english')


def local_catalog_inventory():
    """Capture local script membership and content used by catalog source scans."""
    result = {}
    for directory in LOCAL_CATALOG_DIRS:
        folder = ROOT / directory
        if not folder.is_dir():
            raise SystemExit(f'Local catalog source folder unavailable: {folder}')
        suffix = '.yml' if directory == 'localisation/english' else '.txt'
        for path in folder.rglob('*'):
            if path.suffix.lower() != suffix:
                continue
            if path.is_file():
                if not path.resolve().is_relative_to(ROOT.resolve()):
                    raise SystemExit(f'Local source escapes checkout: {path}')
                with path.open('rb') as source:
                    result[path.relative_to(ROOT).as_posix()] = hashlib.file_digest(source, 'sha256').hexdigest()
    # Entity membership affects the attachment consumer scan, including files
    # not registered in the current asset manifest.
    entity_dir = ROOT / 'gfx/entities'
    if not entity_dir.is_dir():
        raise SystemExit(f'Local entity source folder unavailable: {entity_dir}')
    for path in entity_dir.glob('*.asset'):
        if path.is_file():
            if not path.resolve().is_relative_to(ROOT.resolve()):
                raise SystemExit(f'Local source escapes checkout: {path}')
            with path.open('rb') as source:
                result[path.relative_to(ROOT).as_posix()] = hashlib.file_digest(source, 'sha256').hexdigest()
    return dict(sorted(result.items()))


def external_inventory():
    """Hash source layers, including membership, so additions also invalidate a checkpoint."""
    result = {}
    for label, root in EXTERNAL_ROOTS.items():
        if not root.is_dir():
            raise SystemExit(f'External source root unavailable: {label}: {root}')
        if label in ('runeterra_scripts', 'quarior_scripts', 'generic_scripts'):
            descriptor = root / 'descriptor.mod'
            if not descriptor.is_file():
                raise SystemExit(f'Modeled layer descriptor unavailable: {descriptor}')
            with descriptor.open('rb') as source:
                result[f'{label}/descriptor.mod'] = hashlib.file_digest(source, 'sha256').hexdigest()
        folders = (root,) if label == 'champion_archive' else tuple(root / name for name in ('common', 'events', 'history'))
        suffix = '.glb' if label == 'champion_archive' else '.txt'
        for folder in folders:
            if not folder.is_dir():
                if label in ('metropolis_scripts', 'radio_scripts'):
                    continue
                raise SystemExit(f'External source folder unavailable: {folder}')
            for path in folder.rglob('*'):
                if not path.is_file() or path.suffix.lower() != suffix:
                    continue
                if not path.resolve().is_relative_to(root.resolve()):
                    raise SystemExit(f'External source escapes its root: {path}')
                with path.open('rb') as source:
                    digest = hashlib.file_digest(source, 'sha256').hexdigest()
                result[f'{label}/{path.relative_to(root).as_posix()}'] = digest
    # Integrated unit definitions can introduce champion entity collisions even
    # when none of the character scripts change. Track both files and membership.
    root = EXTERNAL_ROOTS['integrated_runeterra_scripts']
    graphics = root / 'gfx'
    if not graphics.is_dir():
        raise SystemExit(f'Integrated graphics source folder unavailable: {graphics}')
    for path in graphics.rglob('*'):
        if not path.is_file() or path.suffix.lower() not in ('.asset', '.gfx'):
            continue
        if not path.resolve().is_relative_to(root.resolve()):
            raise SystemExit(f'Integrated graphics source escapes its root: {path}')
        with path.open('rb') as source:
            result[f'integrated_runeterra_graphics/{path.relative_to(root).as_posix()}'] = hashlib.file_digest(source, 'sha256').hexdigest()
    # This concurrently edited localization provides the named Ashe/Sejuani
    # story reference. Its absence must also be visible in inventory diffs.
    ava_story_loc = root / 'localisation/english/AVA_story_events_l_english.yml'
    if ava_story_loc.is_file():
        if not ava_story_loc.resolve().is_relative_to(root.resolve()):
            raise SystemExit(f'Integrated localization source escapes its root: {ava_story_loc}')
        with ava_story_loc.open('rb') as source:
            result['integrated_runeterra_localisation/localisation/english/AVA_story_events_l_english.yml'] = hashlib.file_digest(source, 'sha256').hexdigest()
    for label, path in {
        'sona_idea_localization': EXTERNAL_ROOTS['quarior_scripts'] / 'localisation/english/replace/ideas_l_english.yml',
        'sona_focus_localization': EXTERNAL_ROOTS['quarior_scripts'] / 'localisation/english/focustree_dem_l_english.yml',
        'sona_idea_sprite': EXTERNAL_ROOTS['runeterra_scripts'] / 'interface/ideas.gfx',
        'sona_idea_texture': EXTERNAL_ROOTS['runeterra_scripts'] / 'gfx/interface/ideas/sona.dds',
    }.items():
        if not path.is_file():
            raise SystemExit(f'External Sona evidence unavailable: {path}')
        with path.open('rb') as source:
            result['specific_evidence/' + label] = hashlib.file_digest(source, 'sha256').hexdigest()
    conversion_work = Path('C:/Users/stena/.codex/visualizations/2026/11/28/01a21f83-df4a-7953-b271-6b80be1e4968')
    if not conversion_work.is_dir():
        raise SystemExit(f'Conversion evidence directory unavailable: {conversion_work}')
    conversion_sources = set(conversion_work.glob('export*.py'))
    for receipt in conversion_work.rglob('receipt.json'):
        conversion_sources.add(receipt)
        conversion_sources.update(receipt.parent.glob('*.anim'))
    for path in conversion_sources:
        if not path.is_file() or not path.resolve().is_relative_to(conversion_work.resolve()):
            raise SystemExit(f'Invalid conversion evidence path: {path}')
        result['conversion_evidence/' + path.relative_to(conversion_work).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    soldier_candidate = Path('E:/Downloads/League Universe/3D Models + Animations/azir.glb')
    result['legacy_candidate/sand_soldier_glb'] = hashlib.sha256(soldier_candidate.read_bytes()).hexdigest() if soldier_candidate.is_file() else 'MISSING'
    provenance = DOC / (PREFIX + 'legacy clip provenance.csv')
    if not provenance.is_file():
        raise SystemExit(f'Missing legacy provenance report: {provenance}')
    with provenance.open(encoding='utf-8', newline='') as handle:
        for row in csv.DictReader(handle):
            for column in ('source_glb', 'receipt', 'export_script'):
                path = Path(row[column])
                if column == 'receipt' and not path.is_absolute():
                    continue
                key = 'legacy_clip_source/' + path.as_posix()
                result[key] = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else 'MISSING'
    return dict(sorted(result.items()))


def game_evidence_inventory():
    """Fingerprint installed game evidence consulted by this catalog."""
    result = {}
    for name in GAME_EVIDENCE:
        path = GAME_ROOT / name
        if not path.is_file():
            raise SystemExit(f'Installed game evidence unavailable: {path}')
        with path.open('rb') as source:
            result[name] = hashlib.file_digest(source, 'sha256').hexdigest()
    for directory in ('common/unit_leader', 'common/country_leader'):
        folder = GAME_ROOT / directory
        if not folder.is_dir():
            raise SystemExit(f'Installed game trait folder unavailable: {folder}')
        for path in folder.rglob('*.txt'):
            if not path.is_file() or not path.resolve().is_relative_to(GAME_ROOT.resolve()):
                raise SystemExit(f'Invalid installed trait source: {path}')
            with path.open('rb') as source:
                result[path.relative_to(GAME_ROOT).as_posix()] = hashlib.file_digest(source, 'sha256').hexdigest()
    if not LEAGUE_KASSADIN_ARCHIVE.is_file():
        raise SystemExit(f'Installed Kassadin archive unavailable: {LEAGUE_KASSADIN_ARCHIVE}')
    with LEAGUE_KASSADIN_ARCHIVE.open('rb') as source:
        result['league/Kassadin.wad.client'] = hashlib.file_digest(source, 'sha256').hexdigest()
    if not LEAGUE_SYNDRA_ARCHIVE.is_file():
        raise SystemExit(f'Installed Syndra archive unavailable: {LEAGUE_SYNDRA_ARCHIVE}')
    with LEAGUE_SYNDRA_ARCHIVE.open('rb') as source:
        result['league/Syndra.wad.client'] = hashlib.file_digest(source, 'sha256').hexdigest()
    for name in ('interface/runeterra-freljord-characters.gfx',
                 'gfx/characters/FRT/portrait_FRT_trundle_large.dds',
                 'gfx/characters/FRT/portrait_FRT_trundle_small.dds'):
        path = FRELJORD_ADDON / name
        if path.is_file():
            with path.open('rb') as source:
                result['freljord_addon/' + name] = hashlib.file_digest(source, 'sha256').hexdigest()
        else:
            if not name.endswith('portrait_FRT_trundle_small.dds'):
                raise SystemExit(f'Freljord add-on evidence unavailable: {path}')
            result['freljord_addon/' + name] = 'missing'
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--note', help='Short description of evidence or work recorded')
    action.add_argument('--verify-last', action='store_true', help='Check the last snapshot against current files and registered assets')
    args = parser.parse_args()
    test_character_catalog_log.main()
    test_character_catalog_progress.main()
    tables = sorted(DOC.glob(PREFIX + '*.csv'))
    for table in tables:
        render_character_catalog_progress.read_rows(table)
    print(f'{len(tables)} catalog CSV files checked for malformed rows; values and coverage still require review.')
    catalog_character_sources.generate(check=True)
    catalog_character_script_calls.generate(check=True)
    join_character_catalog.generate(check=True)
    report_local_recruit_definitions.main(['--check'])
    reconcile_champion_model_usage.generate(check=True)
    check_character_country_coverage.main()
    check_champion_formation_links.main()
    check_champion_ruler_gates.main()
    check_shuriman_champion_training.main()
    check_animated_champion_portraits.main()
    package_character_portraits.main([str(ROOT / 'output/character-portraits-recovery-2026-11-29.zip'), '--verify-existing'])
    check_demacia_focus_overlay.main()
    check_mre_focus_overlay.main()
    check_targon_adviser_slots.main()
    check_character_trait_repairs.main()
    check_freljord_portrait_candidates.main()
    check_minor_country_leader_dds.main()
    check_freljord_leader_restores.main()
    check_kaisa_recruitment.main()
    check_ixtal_model_debug.main()
    check_icathia_restoration_characters.main()
    check_ionia_model_debug.main()
    check_champion_asset_packages.main(['--check'])
    test_champion_animation_graph.main()
    package_freljord_model_debug.main([str(ROOT / 'output/freljord-braum-olaf-debug-2026-11-29.zip'), '--verify-existing'])
    package_champion_graphics.main([str(ROOT / 'output/champion-and-existing-graphics-2026-11-29-freljord-tangents.zip'), '--include-existing', '--verify-existing'])
    if check_champion_binary_assets.main([]):
        raise SystemExit('Champion binary asset validation failed')
    report_near_parallel_frames.main(['--check'])
    if (not report_opening_commander_traits.OUTPUT.is_file() or
            report_opening_commander_traits.OUTPUT.read_text(encoding='utf-8') != report_opening_commander_traits.render()):
        raise SystemExit('Opening commander trait source report is missing or stale')
    if (not report_opening_adviser_traits.OUTPUT.is_file() or
            report_opening_adviser_traits.OUTPUT.read_text(encoding='utf-8') != report_opening_adviser_traits.render()):
        raise SystemExit('Opening adviser trait source report is missing or stale')
    if (not report_conflicting_adviser_traits.OUTPUT.is_file() or
            report_conflicting_adviser_traits.OUTPUT.read_text(encoding='utf-8') != report_conflicting_adviser_traits.render()):
        raise SystemExit('Conflicting adviser trait source report is missing or stale')
    if (not report_ixtal_texture_evidence.OUTPUT.is_file() or
            report_ixtal_texture_evidence.OUTPUT.read_text(encoding='utf-8') != report_ixtal_texture_evidence.render()):
        raise SystemExit('Ixtal diffuse texture evidence is missing or stale')
    test_champion_geometry_repairs.main()
    if (not audit_zero_tangent_sources.OUTPUT.is_file() or
            audit_zero_tangent_sources.OUTPUT.read_text(encoding='utf-8') != audit_zero_tangent_sources.render()):
        raise SystemExit('Zero-tangent source audit is missing or stale')
    verify_syndra_attachment_reflection.main()
    verify_syndra_comparison_archive.main()
    verify_qiyana_split_comparison_archive.main()
    package_ixt_combined_comparison.main([str(ROOT / 'output/ixt-combined-comparison-after-cougar-tangent-2026-11-29.zip'), '--verify-existing'])
    test_ixt_reflection_stale.main()
    test_history_recruit_case_matching.main()
    verify_ixt_continuity_current.main()
    report = render_character_catalog_progress.REPORT
    if not report.is_file() or report.read_text(encoding='utf-8') != render_character_catalog_progress.render():
        raise SystemExit('Country progress report is stale; run python -B tools/render_character_catalog_progress.py')
    model_status = report_cross_country_model_status.REPORT
    if not model_status.is_file() or model_status.read_text(encoding='utf-8') != report_cross_country_model_status.render():
        raise SystemExit('Cross-country model status report is stale; run python -B tools/report_cross_country_model_status.py')
    unmatched = report_unmatched_character_recruits.REPORT
    if not unmatched.is_file() or unmatched.read_text(encoding='utf-8') != report_unmatched_character_recruits.render():
        raise SystemExit('Unmatched recruit report is stale; run python -B tools/report_unmatched_character_recruits.py')
    scripted = report_scripted_recruit_matches.REPORT
    if not scripted.is_file() or scripted.read_text(encoding='utf-8') != report_scripted_recruit_matches.render():
        raise SystemExit('Scripted recruitment review is stale; run python -B tools/report_scripted_recruit_matches.py')
    country_models = render_champion_country_models.OUT
    if not country_models.is_file() or country_models.read_text(encoding='utf-8') != render_champion_country_models.render():
        raise SystemExit('Country-prefix model view is stale; run python -B tools/render_champion_country_models.py')
    unassigned = report_unassigned_source_models.REPORT
    if not unassigned.is_file() or unassigned.read_text(encoding='utf-8') != report_unassigned_source_models.render():
        raise SystemExit('Unassigned source-model report is stale; run python -B tools/report_unassigned_source_models.py')
    prefixed, _ = report_unmatched_prefixed_characters.render()
    if (not report_unmatched_prefixed_characters.OUT.is_file() or
            report_unmatched_prefixed_characters.OUT.read_bytes().decode('utf-8-sig') != prefixed):
        raise SystemExit('Prefixed character lead report is stale; run python -B tools/report_unmatched_prefixed_characters.py')
    test_character_transfer_report.main()
    test_companion_source_matching.main()
    scoped, _, _ = report_scoped_character_transfers.render()
    if (not report_scoped_character_transfers.OUTPUT.is_file() or
            report_scoped_character_transfers.OUTPUT.read_text(encoding='utf-8-sig') != scoped):
        raise SystemExit('Scoped transfer report is stale; run python -B tools/report_scoped_character_transfers.py')
    root_models, _ = catalog_root_model_sources.render()
    if (not catalog_root_model_sources.OUTPUT.is_file() or
            catalog_root_model_sources.OUTPUT.read_text(encoding='utf-8-sig') != root_models):
        raise SystemExit('Root model source inventory is stale; run python -B tools/catalog_root_model_sources.py')
    transforms, _, _, _ = catalog_model_source_transforms.render()
    if (not catalog_model_source_transforms.OUTPUT.is_file() or
            catalog_model_source_transforms.OUTPUT.read_text(encoding='utf-8-sig') != transforms):
        raise SystemExit('Source transform report is stale; run python -B tools/catalog_model_source_transforms.py')
    if (not compare_qiyana_source_variants.OUTPUT.is_file() or
            compare_qiyana_source_variants.OUTPUT.read_text(encoding='utf-8') != compare_qiyana_source_variants.render()):
        raise SystemExit('Qiyana source comparison is stale; run python -B tools/compare_qiyana_source_variants.py')
    if (not verify_ixt_reflection_probes.OUTPUT.is_file() or
            verify_ixt_reflection_probes.OUTPUT.read_text(encoding='utf-8') != verify_ixt_reflection_probes.render()):
        raise SystemExit('Ixtal reflection verification is stale; run python -B tools/verify_ixt_reflection_probes.py')
    unbound = report_unbound_character_models.REPORT
    if not unbound.is_file() or unbound.read_text(encoding='utf-8') != report_unbound_character_models.render():
        raise SystemExit('Unbound character-model report is stale; run python -B tools/report_unbound_character_models.py')
    quaternion_report, _ = audit_champion_quaternion_continuity.render()
    if (not audit_champion_quaternion_continuity.OUTPUT.is_file() or
            audit_champion_quaternion_continuity.OUTPUT.read_text(encoding='utf-8-sig') != quaternion_report):
        raise SystemExit('Quaternion audit is stale; run python -B tools/audit_champion_quaternion_continuity.py')
    if args.verify_last:
        verify_last()
        return
    if not args.note.strip():
        parser.error('--note must not be empty')
    tables, files = {}, {}
    for key, filename in INPUTS.items():
        path = DOC / filename
        data = path.read_bytes()  # Fail before writing if any input is missing.
        with path.open(encoding='utf-8-sig', newline='') as f:
            tables[key] = list(csv.DictReader(f))
        files[key] = {'file': filename, 'sha256': hashlib.sha256(data).hexdigest(),
                      'rows': len(tables[key])}
    # Do not create a new checkpoint around stale manifest hashes: that would
    # let a newly recorded source snapshot imply assets were checked when the
    # subsequent verification is already certain to fail.
    for key in ('converted_assets', 'existing_unit_graphics'):
        for row in tables[key]:
            asset = (ROOT / row['path']).resolve()
            if not asset.is_relative_to(ROOT.resolve()) or not asset.is_file():
                raise SystemExit(f'Missing or invalid manifest asset: {row["path"]}')
            with asset.open('rb') as source:
                digest = hashlib.file_digest(source, 'sha256').hexdigest()
            if digest != row['sha256']:
                raise SystemExit(f'Asset differs from manifest; refresh it before recording: {row["path"]}')
    coverage = tables['coverage']
    source_paths = {path.strip() for row in tables['converted_assets']
                    for field in ('consumers', 'debug_consumers')
                    for path in row[field].split('|') if path.strip()}
    source_paths.update(row['destination'] for row in tables['freljord_small_portraits'])
    portrait_errors, portrait_sources, _ = check_animated_champion_portraits.check()
    if portrait_errors:
        raise SystemExit('Animated portrait check failed before snapshot')
    source_paths.update(portrait_sources)
    source_paths.add('gfx/leaders/IXT/portrait_ixt_skarner_large.dds')
    source_paths.add('documentation/Champion Login Portrait Wiring.md')
    source_paths.add('tools/check_animated_champion_portraits.py')
    source_paths.add('tools/package_character_portraits.py')
    source_paths.add('output/character-portraits-recovery-2026-11-29.zip')
    source_paths.add('tools/check_ixtal_model_debug.py')
    source_paths.add('tools/check_ionia_model_debug.py')
    source_paths.add('tools/stage_milio_alpha_probe.py')
    source_paths.add('output/milio-alpha-blend-diagnostic-2026-11-29.zip')
    source_paths.add('output/zed-source-weight-audit-2026-11-29.zip')
    source_paths.add('tools/diagnose_zed_pose_fidelity.py')
    source_paths.add('output/zed-bone-pose-comparison-2026-11-29.zip')
    source_paths.add('output/zed-linear-pose-comparison-2026-11-29.zip')
    source_paths.add('output/zed-60fps-pose-probe-2026-11-29.zip')
    source_paths.add('output/zed-root-relative-diagnostic-2026-11-29.zip')
    source_paths.add('output/qiyana-root-source-probe-2026-11-29.zip')
    source_paths.add('output/qiyana-root-split-overlay-probe-2026-11-29.zip')
    source_paths.add('output/ixt-source-idle-alignment-2026-11-29.zip')
    source_paths.add('output/ixt-pdx-reflection-probes-2026-11-29.zip')
    source_paths.add('output/ixt-three-pdx-reflection-probes-2026-11-29.zip')
    source_paths.add('output/nidalee-cougar-pdx-reflection-probe-2026-11-29.zip')
    source_paths.add('output/nidalee-cougar-reflection-after-tangent-2026-11-29.zip')
    source_paths.add('output/nidalee-cougar-tangent-repair-2026-11-29.zip')
    source_paths.add('tools/repair_nidalee_cougar_tangents.py')
    source_paths.add('output/xayah-zero-tangent-repair-2026-11-29.zip')
    source_paths.add('tools/repair_xayah_zero_tangent.py')
    source_paths.add('output/freljord-zero-tangent-repair-2026-11-29.zip')
    source_paths.add('tools/repair_freljord_zero_tangents.py')
    source_paths.add('output/freljord-braum-olaf-debug-2026-11-29.zip')
    source_paths.add('tools/package_freljord_model_debug.py')
    source_paths.add('documentation/Braum Olaf Model Diagnostics - Playtest Request.md')
    source_paths.add('documentation/Targon Alune Registration - Playtest Request.md')
    source_paths.add('output/champion-and-existing-graphics-2026-11-29-freljord-tangents.zip')
    source_paths.add('tools/stage_pdx_reflection_probe.py')
    source_paths.add('tools/verify_ixt_reflection_probes.py')
    source_paths.add('documentation/Runeterra Character Catalog - Ixtal reflection probe verification.json')
    source_paths.add('tools/stage_ixt_reflection_comparison.py')
    source_paths.add('tools/check_ixt_reflection_overlay.py')
    source_paths.add('documentation/Ixtal Reflected Model Comparison - Playtest Request.md')
    source_paths.add('output/ixt-reflection-comparison-overlay-validated-2026-11-29.zip')
    source_paths.add('output/ixt-reflection-comparison-after-cougar-tangent-2026-11-29.zip')
    source_paths.add('tools/check_champion_gif_usage.py')
    source_paths.update('gfx/leaders/login/portrait_' + name + '.dds' for name in ('kled', 'darius', 'draven'))
    source_paths.add('interface/_leader_portraits.gfx')
    source_paths.add('interface/champion_login_portraits.gfx')
    source_paths.add('output/nox-animated-portrait-source-subset-2026-11-29.zip')
    source_paths.add('tools/package_character_catalog_snapshot.py')
    source_paths.add('output/character-catalog-local-source-snapshot-2026-11-29.zip')
    source_paths.add('output/character-catalog-local-source-snapshot-2026-11-29-corrected.zip')
    source_paths.add('output/character-catalog-local-source-snapshot-2026-11-29-ixt-debug.zip')
    source_paths.add('documentation/Runeterra Character Catalog.md')
    source_paths.add('documentation/Runeterra Character Catalog - Ixtal review.md')
    source_paths.add('documentation/Runeterra Character Catalog - Nazumah review.md')
    source_paths.add('documentation/Runeterra Character Catalog - Shurima review.md')
    source_paths.add('documentation/Runeterra Character Catalog - Xerath review.md')
    source_paths.add('documentation/Master Lore Collection/Runeterra Campaign Timeline.md')
    source_paths.add('gfx/characters/FRT/portrait_FRT_trundle_small.dds')
    source_paths.add('documentation/Runeterra Character Catalog - Void unit paths.md')
    source_paths.add('documentation/Targon Champion Eclipse Verification.md')
    source_paths.add('documentation/Demacia Champion Formation Verification.md')
    source_paths.add('documentation/Kai Sa Recruitment Verification.md')
    source_paths.add('documentation/Noxus Swain Identity Verification.md')
    source_paths.add('output/gragas-staged-conversion-2026-11-28.zip')
    source_paths.add('output/vayne-staged-conversion-2026-11-28.zip')
    source_paths.add('output/maokai-conversion-evidence-2026-11-28.zip')
    source_paths.add('output/yorick-conversion-evidence-2026-11-28.zip')
    source_paths.add('output/kalista-conversion-evidence-2026-11-28.zip')
    source_paths.add('output/elise-forms-conversion-evidence-2026-11-28.zip')
    source_paths.add('output/karthus-conversion-evidence-2026-11-28.zip')
    source_paths.add('output/gwen-conversion-evidence-2026-11-28.zip')
    source_paths.add('output/milio-attack4-replacement-evidence-2026-11-28.zip')
    source_paths.add('output/milio-attack-interpolation-comparison-2026-11-28.zip')
    source_paths.add('output/milio-attack4-60fps-evidence-2026-11-28.zip')
    source_paths.add('output/skarner-attack-60fps-evidence-2026-11-28.zip')
    source_paths.add('output/neeko-attack-60fps-evidence-2026-11-28.zip')
    source_paths.add('output/malphite-attack-60fps-evidence-2026-11-28.zip')
    source_paths.add('output/nidalee-human-attack-60fps-evidence-2026-11-28.zip')
    source_paths.add('output/nidalee-human-attack-linear-readback-2026-11-28.zip')
    source_paths.add('output/ixt-quaternion-continuity-candidates-2026-11-28.zip')
    source_paths.add('output/all-champions-quaternion-continuity-candidates-2026-11-28.zip')
    source_paths.add('output/lucian-staged-conversion-2026-11-28.zip')
    source_paths.add('output/senna-staged-conversion-2026-11-28.zip')
    source_paths.add('output/champion-handedness-investigation-2026-11-28.zip')
    source_paths.add('output/senna-baked-scale-diagnostic-2026-11-28.zip')
    source_paths.add('output/senna-reflection-diagnostic-2026-11-28.zip')
    source_paths.add('output/senna-reflection-multiframe-2026-11-28.zip')
    source_paths.add('output/senna-four-clip-bone-audit-2026-11-28.zip')
    source_paths.add('output/senna-nonuniform-scale-investigation-2026-11-28.zip')
    source_paths.add('output/milio-attack-scale-comparison-2026-11-28.zip')
    source_paths.add('output/champion-conversion-receipts-2026-11-28.zip')
    source_paths.add('output/champion-conversion-receipts-expanded-2026-11-28.zip')
    source_paths.add('output/garen-darius-attack-scale-audit-2026-11-28.zip')
    source_paths.add('output/sona-conversion-probes-2026-11-29.zip')
    source_paths.add('output/sona-balanced-conversion-2026-11-29.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-29-sona.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-29-classified.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-29-script-scan.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-29-ion-debug.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-29-ixt-extra-debug.zip')
    source_paths.add('output/valor-zero-normal-repair-2026-11-29.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-29-valor-normals.zip')
    source_paths.add('output/karthus-zero-tangent-repair-2026-11-29.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-29-karthus-tangents.zip')
    source_paths.add('tools/repair_valor_zero_normals.py')
    source_paths.add('tools/repair_karthus_zero_tangents.py')
    source_paths.add('tools/test_champion_geometry_repairs.py')
    source_paths.add('tools/audit_zero_tangent_sources.py')
    source_paths.add('documentation/Runeterra Character Catalog - zero tangent source audit.json')
    source_paths.add('output/syndra-rig-conversion-probes-2026-11-29.zip')
    source_paths.add('output/syndra-source-orb-probe-2026-11-29.zip')
    source_paths.add('output/syndra-sphere-geometry-probe-2026-11-29.zip')
    source_paths.add('output/syndra-reflection-samples-2026-11-29.zip')
    source_paths.add('output/syndra-orb-layer-probe-2026-11-29.zip')
    source_paths.add('output/syndra-orb-attachment-probe-2026-11-29.zip')
    source_paths.add('output/syndra-orb-attachment-reflected-2026-11-29.zip')
    source_paths.add('output/syndra-death-orb-probe-2026-11-29.zip')
    source_paths.add('tools/verify_syndra_attachment_reflection.py')
    source_paths.add('output/syndra-comparison-overlay-2026-11-29.zip')
    source_paths.add('tools/stage_syndra_comparison.py')
    source_paths.add('tools/check_syndra_comparison.py')
    source_paths.add('tools/verify_syndra_comparison_archive.py')
    source_paths.add('documentation/Syndra Model Comparison - Playtest Request.md')
    source_paths.add('output/qiyana-split-comparison-overlay-2026-11-29.zip')
    source_paths.add('tools/stage_qiyana_split_comparison.py')
    source_paths.add('tools/check_qiyana_split_comparison.py')
    source_paths.add('tools/verify_qiyana_split_comparison_archive.py')
    source_paths.add('documentation/Qiyana Split Ring - Playtest Request.md')
    source_paths.add('output/ixt-combined-model-comparison-2026-11-29.zip')
    source_paths.add('output/ixt-combined-comparison-after-cougar-tangent-2026-11-29.zip')
    source_paths.add('tools/test_ixt_reflection_stale.py')
    source_paths.add('tools/test_history_recruit_case_matching.py')
    source_paths.add('tools/character_catalog_log.py')
    source_paths.add('tools/test_character_catalog_log.py')
    source_paths.add('tools/compare_character_catalog_progress.py')
    source_paths.add('tools/test_character_catalog_progress.py')
    source_paths.add('localisation/english/DEM_wisteria_feedback_l_english.yml')
    source_paths.add('documentation/Demacia Wisteria Adviser - Playtest Request.md')
    source_paths.add('tools/check_mre_focus_overlay.py')
    source_paths.add('tools/check_targon_adviser_slots.py')
    source_paths.add('tools/check_character_trait_repairs.py')
    source_paths.add('documentation/Character Trait Identifier Repairs - Playtest Request.md')
    source_paths.add('tools/report_ixtal_texture_evidence.py')
    source_paths.add('documentation/Runeterra Character Catalog - Ixtal diffuse evidence.json')
    source_paths.add('tools/report_opening_commander_traits.py')
    source_paths.add('documentation/Runeterra Character Catalog - opening commander trait gaps.md')
    source_paths.add('tools/report_opening_adviser_traits.py')
    source_paths.add('documentation/Runeterra Character Catalog - opening adviser trait gaps.md')
    source_paths.add('tools/report_conflicting_adviser_traits.py')
    source_paths.add('documentation/Runeterra Character Catalog - conflicting adviser traits.md')
    source_paths.add('descriptor.mod')
    source_paths.add('tools/check_minor_country_leader_dds.py')
    source_paths.add('output/minor-country-leader-dds-repair-2026-11-29.zip')
    source_paths.update(check_minor_country_leader_dds.PATHS)
    source_paths.add('output/additional-leader-dds-repair-2026-11-29.zip')
    source_paths.update(check_minor_country_leader_dds.ADDITIONAL_PATHS)
    source_paths.add('output/ashe-leader-dds-repair-2026-11-29.zip')
    source_paths.update(check_minor_country_leader_dds.ASHE_PATHS)
    source_paths.add('tools/join_character_catalog.py')
    source_paths.add('tools/report_local_recruit_definitions.py')
    source_paths.add('documentation/Runeterra Character Catalog - local recruit definitions.md')
    source_paths.add('tools/report_near_parallel_frames.py')
    source_paths.add('documentation/Runeterra Character Catalog - near-parallel shading frames.json')
    source_paths.add('tools/package_ixt_combined_comparison.py')
    source_paths.add('documentation/Ixtal Combined Model Comparison - Playtest Request.md')
    source_paths.add('documentation/Zilean Restoration - Playtest Request.md')
    source_paths.add('output/ixt-quaternion-continuity-current-2026-11-29.zip')
    source_paths.add('tools/verify_ixt_continuity_current.py')
    source_paths.add('tools/inspect_league_skn.py')
    source_paths.add('output/jhin-rig-reduction-probes-2026-11-28.zip')
    source_paths.add('output/jhin-head-cape-conversion-2026-11-28.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-jhin.zip')
    source_paths.add('output/qiyana-move-60fps-evidence-2026-11-28.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-qiyana-move-60fps.zip')
    source_paths.add('output/qiyana-nonuniform-attack-diagnostic-2026-11-28.zip')
    source_paths.add('output/qiyana-ring-skeleton-partition-2026-11-28.zip')
    source_paths.add('output/qiyana-split-ring-probe-2026-11-28.zip')
    source_paths.add('output/qiyana-split-ring-continuous-probe-2026-11-28.zip')
    source_paths.add('output/qiyana-split-ring-composite-render-2026-11-28.zip')
    source_paths.add('tools/check_qiyana_ring_partition.py')
    source_paths.add('output/garen-darius-nonuniform-attack-candidates-2026-11-28.zip')
    source_paths.add('output/milio-nonuniform-four-clip-candidate-2026-11-28.zip')
    source_paths.add('output/garen-scalar-scale-approximation-2026-11-28.zip')
    source_paths.add('output/garen-two-bone-scale-diagnostic-2026-11-28.zip')
    source_paths.add('output/garen-two-bone-full-clip-evaluation-2026-11-28.zip')
    source_paths.add('output/garen-before-two-bone-repair-2026-11-28.zip')
    source_paths.add('output/garen-two-bone-visual-comparison-2026-11-28.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-garen-repair.zip')
    source_paths.add('output/darius-before-four-bone-repair-2026-11-28.zip')
    source_paths.add('output/darius-four-bone-repair-evidence-2026-11-28.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-darius-repair.zip')
    source_paths.add('output/garen-rejected-interpolation-repair-2026-11-28.zip')
    source_paths.add('output/darius-rejected-interpolation-repair-2026-11-28.zip')
    source_paths.add('output/champion-interpolation-regression-2026-11-28.zip')
    source_paths.add('output/champion-quaternion-interpolation-investigation-2026-11-28.zip')
    source_paths.add('output/garen-fixed-rotation-interpolation-candidate-2026-11-28.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-interpolation-rollback.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-vayne-registration.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-gragas-lucian-registration.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-maokai-registration.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-yorick-registration.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-kalista-registration.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-elise-forms-registration.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-karthus-registration.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-gwen-registration.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-milio-attack4.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-milio-60fps.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-skarner-60fps.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-neeko-60fps.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-malphite-60fps.zip')
    source_paths.add('output/champion-and-existing-graphics-2026-11-28-nidalee-human-60fps.zip')
    source_paths.add('output/sand-soldier-source-candidate-2026-11-28.zip')
    source_paths.update({'interface/azir_kaisa_husk.gfx', 'interface/new_void_characters.gfx',
                         'interface/azir_landmark_events.gfx',
                         'gfx/leaders/ZAU/portrait_zau_kaisa_husk_large.dds',
                         'gfx/characters/ZAU/portrait_zau_kaisa_husk_small.dds',
                         'gfx/leaders/VOI/portrait_voi_kaisa_login_anim.dds',
                         'gfx/event_pictures/news_event_azir_kaisa_returns.dds'})
    source_paths.add('documentation/Ionia Champion Formation Verification.md')
    source_paths.add('documentation/Lore/Targon/People and places.md')
    source_paths.add('documentation/Shadow Isles Regional Planning.md')
    source_paths.add('documentation/BLI Regional Prompt Packet.md')
    source_paths.add('documentation/SHI Regional Prompt Packet.md')
    source_paths.update({'documentation/Ixtal Regional Planning.md',
                         'documentation/IXT Regional Prompt Packet.md',
                         'documentation/KUM Regional Prompt Packet.md',
                         'localisation/english/PIL_tikras_l_english.yml',
                         'documentation/Freljord 990/Notai Consolidated Phase H.md',
                         'documentation/Freljord 990/Winter Claw - Phase H Approval Handoff.md',
                         'documentation/Freljord 990/Winter Claw focus research.md',
                         'documentation/Freljord 990/Winter Claw proposed focus tree.md',
                         'documentation/Freljord 990/URS.md',
                         'documentation/Freljord 990/URS Focus Tree Design Proposal.md',
                         'documentation/Freljord 990/URS Focus Tree Research.md',
                         'documentation/Freljord 990/FRO.md',
                         'documentation/Freljord 990/Frostguard focus tree research.md',
                         'documentation/Freljord 990/Frostguard Focus Tree Approval Handoff.md',
                         'documentation/Freljord 990/Troll Kingdom - Phase H Approval Handoff.md',
                         'documentation/Freljord 990/Troll Kingdom - Phase I Progress.md',
                         'documentation/ION Orders and Groves.md',
                         'documentation/TargonPolicyParticipantProposal.md',
                         'tools/report_unmatched_character_recruits.py',
                         'tools/report_scripted_recruit_matches.py',
                         'tools/report_unassigned_source_models.py',
                         'tools/report_unbound_character_models.py',
                         'tools/audit_champion_quaternion_continuity.py',
                         'tools/stage_champion_quaternion_continuity.py',
                         'tools/render_champion_country_models.py',
                         'documentation/Runeterra Character Catalog - models by country prefix.md',
                         'tools/report_source_nonuniform_scales.py',
                         'tools/report_converted_clip_scale_leads.py',
                         'tools/report_legacy_clip_provenance.py',
                         'documentation/Runeterra Character Catalog - legacy clip provenance.csv',
                         'documentation/Runeterra Character Catalog - converted clip scale leads.csv',
                         'documentation/Runeterra Character Catalog - source nonuniform animation scales.csv',
                         'documentation/Runeterra Character Catalog - unassigned source models.md',
                         'documentation/Runeterra Character Catalog - scripted recruitment review.md',
                         'tools/check_champion_asset_packages.py',
                         'tools/test_champion_animation_graph.py',
                         'tools/check_champion_binary_assets.py',
                         'tools/check_demacia_focus_overlay.py',
                         'tools/check_freljord_portrait_candidates.py',
                         'tools/check_freljord_leader_restores.py',
                         'gfx/characters/FRT/portrait_FRT_trundle_large.dds',
                         'gfx/characters/NBC/portrait_NBC_tryndamere_large.dds',
                         'tools/check_kaisa_recruitment.py'})
    source_paths.add('tools/check_texture_roundtrip.py')
    source_paths.add('tools/render_character_catalog_progress.py')
    source_paths.add('tools/report_cross_country_model_status.py')
    source_paths.add('documentation/Runeterra Character Catalog - cross-country model status.md')
    source_paths.add('tools/inspect_league_scb.py')
    source_paths.add('documentation/Runeterra Character Catalog - country progress.md')
    source_paths.add('tools/check_champion_ruler_gates.py')
    source_paths.add('tools/reconcile_starting_recruits.py')
    source_paths.add('tools/package_champion_graphics.py')
    source_paths.add('tools/catalog_existing_unit_graphics.py')
    source_paths.update({
        'tools/catalog_character_sources.py', 'tools/catalog_character_script_calls.py',
        'history/countries/ION - Ionia.txt', 'common/characters/ION_campaign_characters.txt',
        'common/characters/ION_temple_appointments.txt', 'common/characters/ION_visiting_champions.txt',
        'common/decisions/ION_campaign_characters.txt', 'common/decisions/ION_temple_appointments.txt',
        'common/decisions/ION_visiting_champions.txt', 'common/scripted_effects/ION_campaign_characters.txt',
        'common/decisions/ION_orders_groves.txt', 'common/scripted_effects/ION_orders_groves.txt',
        'common/scripted_triggers/ION_orders_groves.txt', 'common/scripted_triggers/ION_temple_appointments.txt',
        'common/on_actions/ION_temple_appointments.txt', 'common/on_actions/ION_campaign_characters.txt',
        'events/ION_visiting_champions.txt', 'common/scripted_triggers/ION_visiting_champions.txt',
        'history/countries/NIO - Noxian Ionia.txt', 'common/characters/NIO_characters.txt',
        'common/on_actions/NIO_startup.txt', 'tools/build_character_history_index.py',
        'common/national_focus/NIO_politics.txt', 'common/ideas/NIO_politics.txt',
        'events/NIO_politics.txt', 'common/dynamic_modifiers/NIO_faelor_governor.txt',
        'history/units/NIO.txt', 'history/states/68-Bahrli Outpost.txt',
        'history/states/69-Fae_lor.txt', 'history/states/70-Southern Boundary.txt',
        'documentation/Ionia Development Ledger.md', 'documentation/Noxian Ionia 990 Setup.md',
        'documentation/Noxian Ionia Politics.md',
        'history/countries/BHL - Bahrl.txt', 'history/countries/SXN - Shon-Xan.txt',
        'common/characters/ION_provincial_councils.txt', 'tools/check_character_country_coverage.py',
        'common/national_focus/BHL_province_focus.txt', 'common/decisions/BHL_province.txt',
        'common/scripted_triggers/BHL_province.txt', 'events/BHL_province.txt',
        'history/units/BHL_provincial_990.txt', 'history/states/65-Epool.txt',
        'history/states/66-Bahrl.txt', 'history/states/67-Wuju.txt',
        'common/ideologies/000_runeterra-azir-00_ideologies.txt',
        'common/national_focus/SXN_provincial_990.txt', 'history/units/SXN_provincial_990.txt',
        'history/states/78-Southern Shon-Xan.txt', 'history/states/79-Shon-Xan.txt',
        'tools/character_catalog_checkpoint.py',
        'tools/audit_champion_unmapped_weights.py',
        'tools/check_champion_formation_links.py',
        'tools/check_icathia_restoration_characters.py',
        'tools/report_unmatched_prefixed_characters.py',
        'tools/report_scoped_character_transfers.py',
        'tools/test_character_transfer_report.py',
        'tools/test_companion_source_matching.py',
        'tools/catalog_root_model_sources.py',
        'tools/catalog_model_source_transforms.py',
        'tools/compare_qiyana_source_variants.py',
        'documentation/Runeterra Character Catalog - Qiyana root source comparison.json',
        'tools/check_shuriman_champion_training.py',
        'tools/reconcile_champion_model_usage.py',
        'tools/validate_hoi4_mod.py',
        'common/decisions/azir_voi_roster_musters.txt', 'common/decisions/azir_voi_reksai.txt',
        'common/decisions/azir_voi_rift_herald.txt', 'common/decisions/SHU_dec.txt',
        'common/decisions/categories/SHU_decision_categories.txt',
        'common/decisions/categories/VOI_decision_categories.txt',
        'localisation/english/azir_shu_azir_guard_l_english.yml',
        'localisation/english/azir_voi_reksai_l_english.yml',
        'localisation/english/azir_voi_rift_herald_l_english.yml',
        'localisation/english/azir_voi_roster_l_english.yml',
        'common/scripted_effects/TAR_eclipse.txt', 'common/scripted_triggers/TAR_eclipse.txt',
        'common/decisions/TAR_dec.txt', 'events/Targon_events.txt', 'common/on_actions/tar_on_actions.txt',
    })
    source_files = {}
    for name in sorted(source_paths):
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT.resolve()) or not path.is_file():
            raise SystemExit(f'Invalid or missing tracked source: {name}')
        source_files[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    status_columns = ('character roster review', 'recruitment routes review',
                      '3D unit review', 'native verification')
    record = {
        'schema': 1,
        'recorded_utc': datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'note': args.note.strip(),
        'files': files,
        'source_files': source_files,
        'local_catalog_sources': local_catalog_inventory(),
        'external_sources': external_inventory(),
        'game_evidence': game_evidence_inventory(),
        'country_status_counts': {column: dict(sorted(Counter(row[column] for row in coverage).items()))
                                  for column in status_columns},
        'reviewed_country_count': len({row['country_tag'] for row in tables['reviewed_paths']}),
        'progress_rows': compare_character_catalog_progress.snapshot(coverage, tables['reviewed_paths']),
        'limits': 'Counts are evidence leads and manually reviewed rows; they do not prove complete rosters or runtime behavior.',
    }
    with LOG.open('a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + '\n')
    print(f"Recorded {record['recorded_utc']}: {len(coverage)} country rows, "
          f"{len(tables['reviewed_paths'])} reviewed path rows across {record['reviewed_country_count']} tags.")
    print(f'Append-only log: {LOG}')


def verify_last():
    if not LOG.exists():
        raise SystemExit('No checkpoint exists to verify.')
    record = read_last_checkpoint(LOG)
    problems = []
    for key, entry in record['files'].items():
        path = DOC / entry['file']
        if not path.is_file():
            problems.append(f'missing snapshot file: {key}: {path}')
        elif hashlib.sha256(path.read_bytes()).hexdigest() != entry['sha256']:
            problems.append(f'changed since checkpoint: {key}: {path}')
    for name, expected in record.get('source_files', {}).items():
        path = (ROOT / name).resolve()
        if not path.is_relative_to(ROOT.resolve()) or not path.is_file():
            problems.append(f'missing or invalid tracked source: {name}')
        elif hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            problems.append(f'changed source since checkpoint: {name}')
    if 'local_catalog_sources' in record:
        previous = record['local_catalog_sources']
        current = local_catalog_inventory()
        for name in sorted(previous.keys() | current.keys()):
            if name not in previous:
                problems.append(f'new local catalog source since checkpoint: {name}')
            elif name not in current:
                problems.append(f'missing local catalog source since checkpoint: {name}')
            elif previous[name] != current[name]:
                problems.append(f'changed local catalog source since checkpoint: {name}')
        print(f'Checked {len(current)} local catalog script inputs.')
    else:
        problems.append('checkpoint predates local catalog source membership tracking; review sources and record a new checkpoint')
    if 'external_sources' in record:
        previous = record['external_sources']
        current = external_inventory()
        for name in sorted(previous.keys() | current.keys()):
            if name not in previous:
                problems.append(f'new external source since checkpoint: {name}')
            elif name not in current:
                problems.append(f'missing external source since checkpoint: {name}')
            elif previous[name] != current[name]:
                problems.append(f'changed external source since checkpoint: {name}')
        print(f'Checked {len(current)} external dependency scripts and archive models.')
    else:
        problems.append('checkpoint predates external-source tracking; record a new checkpoint after reviewing source changes')
    if 'game_evidence' not in record:
        problems.append('checkpoint predates installed-game evidence tracking; record a new checkpoint after review')
    elif record['game_evidence'] != game_evidence_inventory():
        problems.append('installed game documentation or shader changed since checkpoint; review before relying on prior findings')
    else:
        print(f'Checked {len(record["game_evidence"])} installed-game evidence files.')
    total_assets = 0
    for key in ('converted_assets', 'existing_unit_graphics'):
        if key not in record['files']:
            continue
        manifest = DOC / record['files'][key]['file']
        if not manifest.is_file():
            continue
        with manifest.open(encoding='utf-8-sig', newline='') as f:
            assets = list(csv.DictReader(f))
        total_assets += len(assets)
        for row in assets:
            path = (ROOT / row['path']).resolve()
            if not path.is_relative_to(ROOT.resolve()):
                problems.append(f'asset path outside checkout: {row["path"]}')
            elif not path.is_file():
                problems.append(f'missing asset: {row["path"]}')
            elif hashlib.sha256(path.read_bytes()).hexdigest() != row['sha256']:
                problems.append(f'asset changed since manifest: {row["path"]}')
    print(f'Checked {len(record["files"])} snapshot tables, {len(record.get("source_files", {}))} tracked sources and {total_assets} registered asset files.')
    for problem in problems:
        print(problem)
    if problems:
        raise SystemExit(f'Verification failed: {len(problems)} differences. Review them and refresh evidence before recording a new checkpoint.')
    print(f'Checkpoint {record["recorded_utc"]} matches current tables and registered asset hashes; runtime behavior is not verified.')


if __name__ == '__main__':
    main()
