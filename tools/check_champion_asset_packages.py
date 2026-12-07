"""Check and fingerprint the locally converted champion packages.

This checks source registration and file presence, not engine loading, visual
quality, animation continuity, recruitment eligibility or playset precedence.
"""
import argparse
from collections import Counter
import csv
import hashlib
import io
import re
import sys
from pathlib import Path
from validate_hoi4_mod import strip_comments

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = {
    'ION_rhaast': 'ion_rhaast_champion',
    'ION_jhin': 'ion_jhin_champion',
    'DEM_sona': 'dem_sona_champion',
    'DEM_garen': 'dem_garen_champion', 'DEM_galio': 'dem_galio_champion', 'DEM_shyvana_dragon': 'dem_shyvana_dragon_champion', 'DEM_jarvan': 'dem_jarvan_champion',
    'DEM_poppy': 'dem_poppy_champion',
    'DEM_quinn': 'dem_quinn_champion', 'DEM_valor': 'dem_valor_champion',
    'DEM_lux': 'dem_lux_champion',
    'DEM_fiora': 'dem_fiora_champion', 'DEM_vayne': 'dem_vayne_champion',
    'DEM_lucian': 'dem_lucian_champion', 'FRE_gragas': 'fre_gragas_champion',
    'DEM_xinzhao': 'dem_xinzhao_champion',
    'TAR_leona': 'tar_leona_champion',
    'TAR_aphelios': 'tar_aphelios_champion',
    'TAR_pantheon': 'tar_pantheon_champion',
    'TAR_diana': 'tar_diana_champion',
    'TAR_taric': 'tar_taric_champion', 'TAR_kayle': 'tar_kayle_champion', 'TAR_morgana': 'tar_morgana_champion',
    'AVA_ashe': 'ava_ashe_champion',
    'FRO_lissandra': 'fro_lissandra_champion', 'FRT_trundle': 'frt_trundle_champion', 'NBC_tryndamere': 'nbc_tryndamere_champion',
    'WIN_sejuani': 'win_sejuani_champion',
    'URS_volibear': 'urs_volibear_champion',
    'PLT_caitlyn': 'plt_caitlyn_champion', 'PLT_jayce': 'plt_jayce_champion', 'ZAU_ekko': 'zau_ekko_champion', 'ZAU_warwick': 'zau_warwick_champion', 'ZAU_renata': 'zau_renata_champion', 'ION_shen': 'ion_shen_champion', 'ION_kennen': 'ion_kennen_champion', 'ION_zed': 'ion_zed_champion', 'ION_riven': 'ion_riven_champion', 'ION_master_yi': 'ion_master_yi_champion', 'ION_karma': 'ion_karma_champion', 'ION_akali': 'ion_akali_champion', 'ION_kayn': 'ion_kayn_champion', 'ION_yasuo': 'ion_yasuo_champion', 'ION_wukong': 'ion_wukong_champion', 'ION_lee_sin': 'ion_lee_sin_champion', 'ION_rakan': 'ion_rakan_champion',
    'MRE_sylas': 'mre_sylas_champion',
    'BLG_fortune': 'blg_fortune_champion',
    'SHI_thresh': 'shi_thresh_champion', 'SHI_hecarim': 'shi_hecarim_champion', 'SHI_maokai': 'shi_maokai_champion', 'SHI_yorick': 'shi_yorick_champion', 'SHI_kalista': 'shi_kalista_champion',
    'SHI_elise_human': 'shi_elise_human_champion', 'SHI_elise_spider': 'shi_elise_spider_champion',
    'SHI_karthus': 'shi_karthus_champion', 'SHI_gwen': 'shi_gwen_champion',
    'NOX_darius': 'nox_darius_champion', 'NAZ_ksante': 'naz_ksante',
    'NAS_akshan': 'nas_akshan_champion',
    'NOX_kled': 'nox_kled_champion',
    'NOX_draven': 'nox_draven_champion', 'NOX_vladimir': 'nox_vladimir_champion', 'NOX_swain': 'nox_swain_champion',
    'SHU_nasus': 'shu_nasus_champion', 'SHU_sivir': 'shu_sivir_champion',
    'SHU_taliyah': 'shu_taliyah_champion', 'SHU_nami': 'shu_nami_champion',
    'VOI_kassadin': 'voi_kassadin_champion', 'VOI_malzahar': 'voi_malzahar_champion', 'VOI_khazix': 'voi_khazix_champion', 'VOI_velkoz': 'voi_velkoz_champion',
    'XER_renekton': 'xer_renekton_champion', 'XER_xerath': 'xer_xerath_champion', 'IXT_skarner': 'ixt_skarner',
    'IXT_qiyana': 'ixt_qiyana',
    'IXT_nidalee_cougar': 'ixt_nidalee_cougar_champion',
    'IXT_nidalee_human': 'ixt_nidalee_human_champion',
    'IXT_neeko': 'ixt_neeko_champion',
    'IXT_malphite': 'ixt_malphite_champion',
    'IXT_milio': 'ixt_milio_champion',
    'IXT_rengar': 'ixt_rengar_champion',
    'IXT_zyra': 'ixt_zyra_champion',
    'FRT_anivia': 'frt_anivia_champion',
    'FRT_braum': 'frt_braum_champion',
    'FRT_ornn': 'frt_ornn_champion',
    'FRT_olaf': 'frt_olaf_champion',
    'FRT_udyr': 'frt_udyr_champion',
    'NOX_leblanc': 'nox_leblanc_champion',
    'TAR_soraka': 'tar_soraka_champion',
    'TAR_bard': 'tar_bard_champion',
    'TAR_zoe': 'tar_zoe_champion',
    'TAR_aurelion_sol': 'tar_aurelion_sol_champion',
    'ION_xayah': 'ion_xayah_champion', 'ION_xayah_wing': 'ion_xayah_wing_champion',
    'ION_irelia': 'ion_irelia_champion',
    'BLG_gangplank': 'blg_gangplank_champion',
    'BLG_illaoi': 'blg_illaoi_champion',
    'ZAU_singed': 'zau_singed_champion',
    'PLT_ezreal': 'plt_ezreal_champion',
}
CLIPS = ('idle', 'move', 'attack', 'death')
STATE_CLIPS = {
    'idle': 'idle', 'training': 'idle', 'move': 'move', 'retreat': 'move',
    'attack': 'attack', 'support_attack': 'attack', 'defend': 'attack', 'death': 'death',
}


def animation_graph_errors(prefix, entity_text, mesh_text, animation_text):
    """Check the actual state-to-mesh-to-animation links, not just name presence."""
    errors = []
    mesh = re.search(r'\bpdxmesh\s*=\s*"([^"]+)"', entity_text)
    mesh_names = set(re.findall(r'\bname\s*=\s*"([^"]+)"', mesh_text))
    if not mesh or mesh.group(1) not in mesh_names:
        errors.append(f'{prefix}: entity mesh is not registered in its gfx file')
    expected_mesh_file = f'gfx/models/units/{prefix.lower()}/{prefix}.mesh'
    mesh_files = re.findall(r'\bfile\s*=\s*"([^\"]+\.mesh)"', mesh_text)
    if mesh_files != [expected_mesh_file]:
        errors.append(f'{prefix}: gfx mesh file does not match the checked package mesh')
    def unique_pairs(pattern, source, label):
        pairs = re.findall(pattern, source)
        for name, count in Counter(key for key, _ in pairs).items():
            if count > 1:
                errors.append(f'{prefix}: duplicate {label} {name}')
        return dict(pairs)

    states = unique_pairs(r'state\s*=\s*\{\s*name\s*=\s*"([^"]+)"\s+animation\s*=\s*"([^"]+)"', entity_text, 'state')
    mesh_animations = unique_pairs(r'animation\s*=\s*\{\s*id\s*=\s*"([^"]+)"\s+type\s*=\s*"([^"]+)"', mesh_text, 'mesh animation ID')
    files = unique_pairs(r'animation\s*=\s*\{\s*name\s*=\s*"([^"]+)"\s+file\s*=\s*"([^"]+)"', animation_text, 'animation name')
    for state, clip in STATE_CLIPS.items():
        animation = f'{prefix}_{clip}_animation'
        if states.get(state) != clip:
            errors.append(f'{prefix}: state {state} does not select {clip}')
        elif mesh_animations.get(clip) != animation:
            errors.append(f'{prefix}: mesh animation {clip} does not select {animation}')
        elif files.get(animation) != f'{prefix}_{clip}.anim':
            errors.append(f'{prefix}: animation {animation} selects the wrong file')
    return errors


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Verify the current manifest without rewriting it')
    args = parser.parse_args(argv)
    folders = ('common/decisions', 'common/scripted_effects', 'common/national_focus',
               'common/on_actions', 'common/units', 'events', 'history/units')
    sources = sorted({p for folder in folders for p in (ROOT / folder).rglob('*.txt')})
    source_text = [(p, strip_comments(p.read_text(encoding='utf-8-sig', errors='replace'))) for p in sources]
    rows, failures = [], []
    for prefix, entity_file in PACKAGES.items():
        folder = ROOT / 'gfx/models/units' / prefix.lower()
        entity_path = ROOT / 'gfx/entities' / (entity_file + '.asset')
        mesh_def = ROOT / 'gfx/entities' / (entity_file + '.gfx')
        animations = folder / (prefix.lower() + '_animations.asset')
        required = [entity_path, mesh_def, animations, folder / (prefix + '.mesh')]
        if prefix == 'DEM_quinn':
            required.append(ROOT / 'gfx/entities/dem_valor_attached.asset')
        required += [folder / (prefix + '_' + clip + '.anim') for clip in CLIPS]
        textures = sorted(folder.glob('*.dds')) if folder.is_dir() else []
        if not textures:
            failures.append(prefix + ': no DDS textures found')
        required += textures
        entity_name = prefix + '_champion_entity'
        pattern = r'\boverride_model\s*=\s*"?' + re.escape(entity_name) + r'"?(?=\s|}|$)'
        consumers = [p.relative_to(ROOT).as_posix() for p, text in source_text
                     if not p.stem.casefold().endswith('_debug') and re.search(pattern, text)]
        debug_consumers = [p.relative_to(ROOT).as_posix() for p, text in source_text
                           if p.stem.casefold().endswith('_debug') and re.search(pattern, text)]
        for path in required:
            exists = path.is_file()
            if not exists:
                failures.append(f'{prefix}: missing {path.relative_to(ROOT)}')
            rows.append({'package': prefix, 'path': path.relative_to(ROOT).as_posix(),
                         'sha256': hashlib.sha256(path.read_bytes()).hexdigest() if exists else '',
                         'bytes': path.stat().st_size if exists else '',
                         'consumers': ' | '.join(consumers),
                         'debug_consumers': ' | '.join(debug_consumers),
                         'verification': 'file and source references only; native behavior unverified'})
        if entity_path.is_file() and entity_name not in entity_path.read_text(encoding='utf-8-sig'):
            failures.append(prefix + ': entity name missing from registration')
        if prefix == 'DEM_quinn' and entity_path.is_file():
            text = entity_path.read_text(encoding='utf-8-sig')
            if 'valor_anchor = "DEM_valor_attached_entity"' not in text:
                failures.append('DEM_quinn: Valor attachment missing')
            for state in ('idle', 'move', 'attack'):
                if 'valor = "' + state + '"' not in text:
                    failures.append(f'DEM_quinn: Valor {state} state propagation missing')
        if prefix == 'ION_xayah' and entity_path.is_file():
            text = entity_path.read_text(encoding='utf-8-sig')
            if 'cape_anchor = "ION_xayah_wing_champion_entity"' not in text:
                failures.append('ION_xayah: wing attachment missing')
            for state in CLIPS:
                if 'cape = "' + state + '"' not in text:
                    failures.append(f'ION_xayah: wing {state} state propagation missing')
        if mesh_def.is_file():
            text = mesh_def.read_text(encoding='utf-8-sig')
            for clip in CLIPS:
                if prefix + '_' + clip + '_animation' not in text:
                    failures.append(f'{prefix}: {clip} animation not bound in mesh definition')
        if animations.is_file():
            text = animations.read_text(encoding='utf-8-sig')
            for clip in CLIPS:
                if prefix + '_' + clip + '.anim' not in text:
                    failures.append(f'{prefix}: {clip} animation file not registered')
        if entity_path.is_file() and mesh_def.is_file() and animations.is_file():
            failures.extend(animation_graph_errors(
                prefix, entity_path.read_text(encoding='utf-8-sig'),
                mesh_def.read_text(encoding='utf-8-sig'), animations.read_text(encoding='utf-8-sig')))
    integration = ROOT / 'documentation/Downloaded Champion Model Integration.csv'
    extra_packages = 0
    if integration.is_file():
        with integration.open(encoding='utf-8-sig', newline='') as f:
            skin_rows = list(csv.DictReader(f))
        seen_entities = set()
        for source in skin_rows:
            if source.get('status') != 'converted':
                continue
            entity_name = source['entity']
            if entity_name in seen_entities:
                failures.append(f'{entity_name}: duplicate converted model entity in integration manifest')
                continue
            seen_entities.add(entity_name)
            package = entity_name.removesuffix('_entity')
            entity_path = ROOT / 'gfx/entities' / f'{package}.asset'
            mesh_def = ROOT / 'gfx/entities' / f'{package}.gfx'
            entity_text = entity_path.read_text(encoding='utf-8-sig') if entity_path.is_file() else ''
            mesh_text = mesh_def.read_text(encoding='utf-8-sig') if mesh_def.is_file() else ''
            mesh_files = re.findall(r'\bfile\s*=\s*"([^"]+\.mesh)"', mesh_text)
            if len(mesh_files) != 1:
                failures.append(f'{package}: expected one registered mesh file')
                model_dir = ROOT / 'gfx/models/units' / package
                mesh_path = model_dir / f'{package}.mesh'
            else:
                mesh_path = ROOT / Path(mesh_files[0].replace('/', '\\'))
                model_dir = mesh_path.parent
            if entity_name not in entity_text:
                failures.append(f'{package}: entity name missing from registration')
            required = [entity_path, mesh_def, mesh_path]
            local_animations = sorted(model_dir.glob('*.anim')) if model_dir.is_dir() else []
            local_animation_assets = sorted(model_dir.glob('*_animations.asset')) if model_dir.is_dir() else []
            required += local_animations + local_animation_assets
            textures = sorted(model_dir.glob('*.dds')) if model_dir.is_dir() else []
            if not textures:
                failures.append(f'{package}: no DDS textures found')
            required += textures
            for path in required:
                exists = path.is_file()
                if not exists:
                    failures.append(f'{package}: missing {path.relative_to(ROOT)}')
                relative = path.relative_to(ROOT).as_posix()
                rows.append({'package': package, 'path': relative,
                             'sha256': hashlib.sha256(path.read_bytes()).hexdigest() if exists else '',
                             'bytes': path.stat().st_size if exists else '',
                             'consumers': '', 'debug_consumers': '',
                             'verification': 'selector entity and package files checked statically; native selection unverified'})
            extra_packages += 1
    output = ROOT / 'documentation/Runeterra Character Catalog - converted asset manifest.csv'
    for failure in failures:
        print('FAIL:', failure)
    print(f'{len(PACKAGES) + extra_packages} packages; {len(rows)} files; {len(failures)} source-reference failures')
    if failures:
        sys.exit(1)
    buffer = io.StringIO(newline='')
    writer = csv.DictWriter(buffer, fieldnames=['package', 'path', 'sha256', 'bytes', 'consumers', 'debug_consumers', 'verification'])
    writer.writeheader()
    writer.writerows(rows)
    expected = buffer.getvalue().encode('utf-8-sig')
    if args.check:
        if not output.is_file() or output.read_bytes() != expected:
            raise SystemExit('Converted asset manifest is missing or stale; regenerate it without --check')
        print('Converted asset manifest matches current source and hashes; native behavior remains unverified.')
    else:
        output.write_bytes(expected)
        print(f'Refreshed {output}')


if __name__ == '__main__':
    main()
