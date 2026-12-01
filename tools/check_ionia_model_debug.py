"""Check Ionia diagnostic model spawns; this does not verify engine behavior."""
from pathlib import Path
import re
from check_champion_formation_links import direct_blocks

ROOT = Path(__file__).resolve().parents[1]
NAMES = ('zed', 'shen', 'lee_sin', 'rakan', 'jhin', 'rhaast')


def main():
    source = (ROOT / 'common/decisions/ION_champion_debug.txt').read_text(encoding='utf-8-sig')
    blocks = dict(direct_blocks(dict(direct_blocks(source))['azir_unit_debug_category']))
    category = (ROOT / 'common/decisions/categories/azir_unit_debug.txt').read_text(encoding='utf-8-sig')
    if not re.search(r'\boriginal_tag\s*=\s*ION\b', category):
        raise SystemExit('Ionia debug category eligibility missing')
    entities = '\n'.join(p.read_text(encoding='utf-8-sig') for p in (ROOT / 'gfx/entities').glob('ion_*.asset'))
    loc = (ROOT / 'localisation/english/ION_champion_debug_l_english.yml').read_text(encoding='utf-8-sig')
    if set(blocks) != {'azir_debug_ion_' + name for name in NAMES}:
        raise SystemExit('Unexpected Ionia model-test decisions')
    for name in NAMES:
        key = 'azir_debug_ion_' + name
        body = blocks[key]
        parts = dict(direct_blocks(body))
        for part in ('visible', 'available'):
            for guard in ('is_debug = yes', 'is_ai = no'):
                if guard not in parts.get(part, ''):
                    raise SystemExit(f'{key}: {part} missing {guard}')
        if 'original_tag = ION' not in parts['visible'] or 'is_controlled_by = ROOT' not in parts['available']:
            raise SystemExit(f'{key}: country or capital guard missing')
        entity = 'ION_' + name + '_champion_entity'
        if not re.search(r'\boverride_model\s*=\s*' + re.escape(entity) + r'\b', body):
            raise SystemExit(f'{key}: incorrect model')
        if not re.search(r'\bname\s*=\s*"' + re.escape(entity) + r'"', entities):
            raise SystemExit(f'{key}: entity missing')
        for label in (key, key + '_desc'):
            if not re.search(r'(?m)^\s*' + re.escape(label) + r'\s*:', loc):
                raise SystemExit(f'{key}: localization missing')
        if re.search(r'\b(?:recruit_character|set_nationality|promote_character)\s*=', body):
            raise SystemExit(f'{key}: diagnostic changes character ownership')
        if 'capital_scope' not in body or 'owner = ROOT' not in body or 'ai_will_do = { factor = 0 }' not in body:
            raise SystemExit(f'{key}: spawn scope or AI guard missing')
    print('Six debug-only Ionia model spawns, registrations, gates and localization checked; native behavior remains unverified.')


if __name__ == '__main__':
    main()
