"""Check named legacy ruler gates against the inspected starting histories.

This is a source check, not proof of playset precedence, the active ruler or
decision reachability in game. WIN uses the installed Quarior layer.
"""
import re
from pathlib import Path

from check_champion_formation_links import ROOT, direct_blocks
from validate_hoi4_mod import strip_comments

QUARIOR = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305')
ADDON = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3475789614')
CASES = (
    ('BLG', 'BLG_champion_units.txt', 'BLG_organize_fortune_crew',
     ROOT / 'history/countries/BLG - Bilgewater.txt', 'Captain Fortune', 'bountyhunter'),
    ('FRO', 'FRO_champion_units.txt', 'FRO_organize_lissandra_guard',
     ROOT / 'history/countries/FRO - Frostguard.txt', 'Lissandra', 'icewitch'),
    ('NAS', 'NAS_champion_units.txt', 'NAS_organize_akshan_guard',
     ROOT / 'history/countries/NAS - Nashramae.txt', 'Akshan', None),
    ('SHI', 'SHI_champion_units.txt', 'SHI_organize_thresh_guard',
     ROOT / 'history/countries/SHI - Shadow Isles.txt', 'Thresh', 'chainwarden'),
    ('WIN', 'WIN_champion_units.txt', 'WIN_organize_sejuani_warband',
     QUARIOR / "history/countries/WIN - Winter's Claw.txt", 'Sejuani', 'furynorth'),
)


def check_case(decision_text, history_text, decision_id, name, trait):
    errors = []
    decisions = {}
    for _, category in direct_blocks(strip_comments(decision_text)):
        decisions.update(direct_blocks(category))
    body = decisions.get(decision_id, '')
    name_pattern = r'\bname\s*=\s*"' + re.escape(name) + r'"'
    leader_gates = [block for key, block in direct_blocks(body) if key == 'visible']
    visible = '\n'.join(leader_gates)
    if not re.search(r'has_country_leader\s*=\s*\{\s*' + name_pattern +
                     r'\s+ruling_only\s*=\s*yes\s*\}', visible):
        errors.append(f'{decision_id}: expected ruling leader gate for {name}')
    if trait and not re.search(r'\bhas_country_leader_with_trait\s*=\s*' + re.escape(trait) + r'\b', visible):
        errors.append(f'{decision_id}: expected leader trait gate {trait}')
    leaders = [block for key, block in direct_blocks(strip_comments(history_text))
               if key == 'create_country_leader' and re.search(name_pattern, block)]
    if not leaders:
        errors.append(f'{decision_id}: no matching legacy leader in inspected history')
    elif trait and not any(re.search(r'\b' + re.escape(trait) + r'\b', block) for block in leaders):
        errors.append(f'{decision_id}: matching legacy leader lacks trait {trait}')
    return errors


def main():
    errors = []
    for tag, filename, decision_id, history, name, trait in CASES:
        decision = ROOT / 'common/decisions' / filename
        if not decision.is_file() or not history.is_file():
            errors.append(f'{tag}: decision or modeled history is missing')
            continue
        errors.extend(check_case(decision.read_text(encoding='utf-8-sig'),
                                 history.read_text(encoding='utf-8-sig'), decision_id, name, trait))
    for tag, decision_id, name, trait, history_name in (
        ('FRO', 'FRO_organize_lissandra_guard', 'Lissandra', 'icewitch', 'FRO - Frostguard.txt'),
        ('WIN', 'WIN_organize_sejuani_warband', 'Sejuani', 'furynorth', "WIN - Winter's Claw.txt"),
    ):
        character_id = f'{tag}_{name.lower()}'
        definition = ADDON / 'common/characters' / f'{tag}.txt'
        history = ADDON / 'history/countries' / history_name
        if not definition.is_file() or not history.is_file():
            errors.append(f'{tag}: addon character definition or history missing')
            continue
        root_blocks = dict(direct_blocks(strip_comments(definition.read_text(encoding='utf-8-sig'))))
        characters = dict(direct_blocks(root_blocks.get('characters', '')))
        character = characters.get(character_id, '')
        if not re.search(r'\bname\s*=\s*' + re.escape(character_id) + r'\b', character):
            errors.append(f'{tag}: addon character name key missing')
        if not any(re.search(r'\b' + re.escape(trait) + r'\b', b)
                   for k, b in direct_blocks(character) if k == 'country_leader'):
            errors.append(f'{tag}: addon leader trait missing')
        if not re.search(r'\brecruit_character\s*=\s*' + re.escape(character_id) + r'\b',
                         strip_comments(history.read_text(encoding='utf-8-sig'))):
            errors.append(f'{tag}: addon history does not recruit character')
        decisions = {}
        path = ROOT / 'common/decisions' / f'{tag}_champion_units.txt'
        for _, category in direct_blocks(strip_comments(path.read_text(encoding='utf-8-sig'))):
            decisions.update(direct_blocks(category))
        visible = dict(direct_blocks(decisions.get(decision_id, ''))).get('visible', '')
        alternatives = [b for k, b in direct_blocks(visible) if k == 'OR']
        for expected in (name, character_id):
            pattern = r'has_country_leader\s*=\s*\{\s*name\s*=\s*"' + re.escape(expected) + r'"\s+ruling_only\s*=\s*yes\s*\}'
            if not any(re.search(pattern, b) for b in alternatives):
                errors.append(f'{decision_id}: missing OR ruling-leader alternative {expected}')
        pattern = (r'has_country_leader\s*=\s*\{\s*character\s*=\s*' +
                   re.escape(character_id) + r'\s+ruling_only\s*=\s*yes\s*\}')
        if not any(re.search(pattern, b) for b in alternatives):
            errors.append(f'{decision_id}: missing ID-based ruling-leader alternative {character_id}')
    # Swain uses one modern identity for the former legacy ruler and the
    # recovered army-chief and field-marshal records.
    history = strip_comments((ROOT / 'history/countries/NOX - Noxus.txt').read_text(encoding='utf-8-sig'))
    char_file = strip_comments((ROOT / 'common/characters/NOX_restored_swain.txt').read_text(encoding='utf-8-sig'))
    characters = dict(direct_blocks(dict(direct_blocks(char_file)).get('characters', '')))
    swain = characters.get('swainn', '')
    roles = list(direct_blocks(swain))
    leaders = [b for k, b in roles if k == 'country_leader']
    for ideology in ('noxianTrifarix', 'conservatism', 'centrism', 'fascism_ideology'):
        if not any(re.search(r'\bideology\s*=\s*' + re.escape(ideology) + r'\b', b) and re.search(r'\bnoxgeneral\b', b) for b in leaders):
            errors.append(f'NOX: Swain lacks original ruler variant {ideology}')
        if not re.search(r'promote_character\s*=\s*\{\s*character\s*=\s*swainn\s+ideology\s*=\s*' + re.escape(ideology) + r'\s*\}', history):
            errors.append(f'NOX: Swain promotion missing for {ideology}')
    if len(re.findall(r'\brecruit_character\s*=\s*swainn\b', history)) != 1 or re.search(r'\brecruit_character\s*=\s*swainch\b', history):
        errors.append('NOX: expected one canonical Swain recruitment')
    if re.search(r'create_country_leader\s*=\s*\{\s*name\s*=\s*"Swain"', history):
        errors.append('NOX: duplicate legacy Swain leader remains')
    marshal = next((b for k, b in roles if k == 'field_marshal'), '')
    for key, value in (('skill', '6'), ('attack_skill', '4'), ('defense_skill', '2'), ('planning_skill', '6'), ('logistics_skill', '5')):
        if not re.search(r'\b' + key + r'\s*=\s*' + value + r'\b', marshal):
            errors.append(f'NOX: Swain marshal {key} differs from original')
    if not all(re.search(r'\b' + trait + r'\b', marshal) for trait in ('organisational_leader', 'expert_delegator')):
        errors.append('NOX: Swain marshal traits differ from original')
    advisor = next((b for k, b in roles if k == 'advisor'), '')
    for pattern in (r'\bslot\s*=\s*army_chief\b', r'\bidea_token\s*=\s*SwainCh2\b', r'\bcost\s*=\s*150\b', r'\bmasterTactician\b'):
        if not re.search(pattern, advisor):
            errors.append('NOX: Swain adviser role differs from original')
    decision = strip_comments((ROOT / 'common/decisions/NOX_swain_champion_units.txt').read_text(encoding='utf-8-sig'))
    if not re.search(r'has_country_leader\s*=\s*\{\s*character\s*=\s*swainn\s+ruling_only\s*=\s*yes\s*\}', decision):
        errors.append('NOX: Swain formation is not gated on the ruling character')
    if not re.search(r'\bhas_country_leader_with_trait\s*=\s*noxgeneral\b', decision):
        errors.append('NOX: Swain formation trait gate missing')
    for error in errors:
        print(error)
    print(f'{len(CASES)} legacy ruler gates plus unified Swain checked; {len(errors)} source mismatches')
    print('Static source check only; active ruler, load order and runtime are unverified.')
    if errors:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
