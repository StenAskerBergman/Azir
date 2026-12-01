"""Check diagnostic Ixtal model spawns; this does not verify HOI4 rendering."""
from pathlib import Path
import re
from check_champion_formation_links import direct_blocks

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    'qiyana': 'IXT_qiyana_champion_entity',
    'skarner': 'IXT_skarner_champion_entity',
    'nidalee_human': 'IXT_nidalee_human_champion_entity',
    'nidalee_cougar': 'IXT_nidalee_cougar_champion_entity',
    'neeko': 'IXT_neeko_champion_entity',
    'malphite': 'IXT_malphite_champion_entity',
    'milio': 'IXT_milio_champion_entity',
    'rengar': 'IXT_rengar_champion_entity',
    'zyra': 'IXT_zyra_champion_entity',
}


def main():
    decision_file = ROOT / 'common/decisions/IXT_champion_debug.txt'
    categories = dict(direct_blocks(decision_file.read_text(encoding='utf-8-sig')))
    decisions = dict(direct_blocks(categories['azir_unit_debug_category']))
    category = (ROOT / 'common/decisions/categories/azir_unit_debug.txt').read_text(encoding='utf-8-sig')
    if not re.search(r'\boriginal_tag\s*=\s*IXT\b', category):
        raise SystemExit('Ixtal debug category missing IXT eligibility')
    entities = '\n'.join(p.read_text(encoding='utf-8-sig') for p in (ROOT / 'gfx/entities').glob('ixt_*.asset'))
    localization = (ROOT / 'localisation/english/IXT_champion_debug_l_english.yml').read_text(encoding='utf-8-sig')
    if set(decisions) != {'azir_debug_ixt_' + name for name in EXPECTED}:
        raise SystemExit('Unexpected set of Ixtal diagnostic decisions')
    for name, entity in EXPECTED.items():
        key = 'azir_debug_ixt_' + name
        body = decisions[key]
        blocks = dict(direct_blocks(body))
        for section in ('visible', 'available'):
            for field in ('is_debug = yes', 'is_ai = no'):
                if field not in blocks.get(section, ''):
                    raise SystemExit(f'{key}: {section} lacks {field}')
        if 'original_tag = IXT' not in blocks['visible'] or 'is_controlled_by = ROOT' not in blocks['available']:
            raise SystemExit(f'{key}: country or capital gate missing')
        if not re.search(r'\boverride_model\s*=\s*' + re.escape(entity) + r'\b', body):
            raise SystemExit(f'{key}: incorrect model')
        if not re.search(r'\bname\s*=\s*"' + re.escape(entity) + r'"', entities):
            raise SystemExit(f'{key}: entity not registered')
        if any(re.search(r'(?m)^\s*' + re.escape(label) + r'\s*:', localization) is None
               for label in (key, key + '_desc')):
            raise SystemExit(f'{key}: localization missing')
        if re.search(r'\b(?:recruit_character|set_nationality|promote_character)\s*=', body):
            raise SystemExit(f'{key}: diagnostic must not alter character ownership')
        if 'capital_scope' not in body or 'owner = ROOT' not in body or 'ai_will_do = { factor = 0 }' not in body:
            raise SystemExit(f'{key}: spawn scope or AI guard missing')
        if not re.search(r'\bfire_only_once\s*=\s*yes\b', body) or not re.search(r'\bcount\s*=\s*1\b', body):
            raise SystemExit(f'{key}: diagnostic must spawn once with one division')
    print('Nine debug-only Ixtal model spawns, registrations, gates and localization checked; native behavior remains unverified.')


if __name__ == '__main__':
    main()
