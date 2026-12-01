"""Check local champion decision links; does not prove engine behavior or reachability."""
from collections import Counter
from pathlib import Path
import re
from validate_hoi4_mod import matching_brace, strip_comments

ROOT = Path(__file__).resolve().parents[1]
DECISIONS = ROOT / 'common/decisions'
SHARED_FILES = ('azir_voi_roster_musters.txt', 'azir_voi_reksai.txt',
                'azir_voi_rift_herald.txt', 'SHU_dec.txt')
VOID_CHAMPIONS = {
    'VOI_muster_belveth': ('VOI_Belveth', 'azir_voi_belveth_battalion'),
    'VOI_muster_reksai': ('VOI_Reksai', 'azir_voi_xersai_assault'),
    'VOI_muster_kogmaw': ('VOI_Kogmaw', 'azir_voi_kogmaw_battalion'),
    'VOI_muster_chogath': ('VOI_Chogath', 'azir_voi_chogath_battalion'),
    'VOI_muster_kaisa': ('VOI_Kaisa', 'azir_voi_kaisa_battalion'),
    'VOI_muster_jax': ('VOI_Jax', 'azir_voi_jax_battalion'),
    'VOI_muster_zilean': ('VOI_Zilean', 'azir_voi_zilean_battalion'),
}


def contents(folder, pattern):
    return '\n'.join(p.read_text(encoding='utf-8-sig', errors='replace')
                     for p in sorted(folder.glob(pattern)))


def direct_blocks(source):
    """Yield direct named blocks, skipping their children and quoted braces."""
    pattern = re.compile(r'(?m)^[ \t]*([\w]+)\s*=\s*\{')
    cursor = 0
    while match := pattern.search(source, cursor):
        opening = source.find('{', match.start())
        closing = matching_brace(source, opening)
        if closing is None:
            raise ValueError(f'unclosed block {match.group(1)}')
        yield match.group(1), source[opening + 1:closing]
        cursor = closing + 1


def check(decision_files, categories, entities, localization, shared=False):
    problems, decision_ids, model_count = [], [], 0
    template_owners = {}
    for path in decision_files:
        source = strip_comments(path.read_text(encoding='utf-8-sig'))
        decisions, models = [], []
        try:
            for category, body in direct_blocks(source):
                contained = []
                for decision, decision_body in direct_blocks(body):
                    found = re.findall(r'\boverride_model\s*=\s*([\w]+)', decision_body)
                    if found or not shared:
                        contained.append(decision)
                        decisions.append(decision)
                        models.extend(found)
                    if found and re.search(r'\bdivision_cap\s*=\s*1\b', decision_body):
                        templates = re.findall(r'\bname\s*=\s*"([^"]+)"', decision_body)
                        caps = re.findall(
                            r'\bset_division_template_cap\s*=\s*\{\s*'
                            r'division_template\s*=\s*"([^"]+)"\s*'
                            r'division_cap\s*=\s*1\s*\}', decision_body)
                        if not templates or not set(templates).intersection(caps):
                            problems.append(f'{path.name}: {decision} lacks an explicit cap for its template')
                    if found and not shared:
                        # This is only a structural guard: a later review must
                        # still establish the correct identity, polarity, scope
                        # and reachability of the eligibility condition.
                        eligibility = '\n'.join(
                            block for key, block in direct_blocks(decision_body)
                            if key in ('visible', 'available')
                        )
                        if not re.search(r'\b(?:has_character|has_country_leader)\s*=', eligibility):
                            problems.append(f'{path.name}: {decision} has no named-character or ruler eligibility signal')
                        # Check the template actually contains the model, and that
                        # another champion decision cannot reuse its template name.
                        templates = []
                        for match in re.finditer(r'\bdivision_template\s*=\s*\{', decision_body):
                            opening = decision_body.find('{', match.start())
                            closing = matching_brace(decision_body, opening)
                            if closing is None:
                                raise ValueError(f'unclosed template in {decision}')
                            block = decision_body[opening + 1:closing]
                            if not re.search(r'\boverride_model\s*=', block):
                                continue
                            name = re.search(r'\bname\s*=\s*"([^"]+)"', block)
                            if not name:
                                problems.append(f'{path.name}: {decision} model template has no quoted name')
                                continue
                            templates.append(name.group(1))
                            previous = template_owners.setdefault(name.group(1), decision)
                            if previous != decision:
                                problems.append(f'{path.name}: template {name.group(1)} is also used by {previous}')
                            if not re.search(r'\bdivision_cap\s*=\s*1\b', block):
                                problems.append(f'{path.name}: {decision} model template lacks division_cap = 1')
                            for field in ('is_locked', 'force_allow_recruiting'):
                                if not re.search(r'\b' + field + r'\s*=\s*yes\b', block):
                                    problems.append(f'{path.name}: {decision} model template missing {field} = yes')
                            cap = (r'\bset_division_template_cap\s*=\s*\{\s*'
                                   r'division_template\s*=\s*"' + re.escape(name.group(1)) +
                                   r'"\s*division_cap\s*=\s*1\s*\}')
                            if not re.search(cap, decision_body):
                                problems.append(f'{path.name}: {decision} explicit cap targets a different template')
                        if len(templates) != 1:
                            problems.append(f'{path.name}: {decision} expected one named model template')
                        # Dedicated formations promise a single locked, trainable template.
                        # Shared legacy muster mechanics have separate policies.
                        if not re.search(r'\bfire_only_once\s*=\s*yes\b', decision_body):
                            problems.append(f'{path.name}: {decision} missing fire_only_once = yes')
                if contained and not re.search(r'(?m)^\s*' + re.escape(category) + r'\s*=\s*\{', categories):
                    problems.append(f'{path.name}: decision category missing: {category}')
        except ValueError as error:
            problems.append(f'{path.name}: {error}')
        if not models or not decisions:
            problems.append(f'{path.name}: no model or decision found; review parser coverage')
        model_count += len(models)
        decision_ids.extend(decisions)
        for name in models:
            if not re.search(r'\bname\s*=\s*"?' + re.escape(name) + r'"?(?:\s|$)', entities):
                problems.append(f'{path.name}: model entity missing: {name}')
        for name in decisions:
            for suffix in ('', '_desc', '_tt'):
                key = name + suffix
                if not re.search(r'(?m)^\s*' + re.escape(key) + r'\s*:', localization):
                    problems.append(f'{path.name}: English localization missing: {key}')
    for name, count in Counter(decision_ids).items():
        if count > 1:
            problems.append(f'duplicate champion decision ID: {name}')
    return problems, len(decision_ids), model_count


def check_void_roster():
    """Trace the seven named Void character decisions to their enabled subunits."""
    found, problems = {}, []
    for filename in SHARED_FILES[:2]:
        source = strip_comments((DECISIONS / filename).read_text(encoding='utf-8-sig'))
        for _, category in direct_blocks(source):
            for name, body in direct_blocks(category):
                if name in VOID_CHAMPIONS:
                    if name in found:
                        problems.append(f'duplicate Void roster decision: {name}')
                    found[name] = body
    techs = strip_comments(contents(ROOT / 'common/technologies', '*.txt'))
    units = strip_comments(contents(ROOT / 'common/units', '*.txt'))
    for name, (character, battalion) in VOID_CHAMPIONS.items():
        body = found.get(name)
        if body is None:
            problems.append(f'missing Void roster decision: {name}')
            continue
        for field, value in (('fire_only_once', 'yes'), ('is_locked', 'yes'),
                             ('force_allow_recruiting', 'yes'), ('division_cap', '1'),
                             ('has_character', character)):
            if not re.search(r'\b' + field + r'\s*=\s*' + re.escape(value) + r'\b', body):
                problems.append(f'{name}: missing {field} = {value}')
        if len(re.findall(r'\b' + re.escape(battalion) + r'\s*=\s*\{', body)) != 3:
            problems.append(f'{name}: expected three {battalion} regiments')
        if not re.search(r'\b' + re.escape(battalion) + r'\s*=\s*\{', units):
            problems.append(f'{name}: battalion definition missing: {battalion}')
        grants = re.findall(r'\bset_technology\s*=\s*\{\s*(\w+)\s*=\s*1\b', body)
        if len(grants) != 1:
            problems.append(f'{name}: expected one granted technology')
            continue
        match = re.search(r'\b' + re.escape(grants[0]) + r'\s*=\s*\{', techs)
        end = matching_brace(techs, techs.find('{', match.start())) if match else None
        if end is None or not re.search(r'\benable_subunits\s*=\s*\{[^}]*\b' + re.escape(battalion) + r'\b', techs[match.start():end]):
            problems.append(f'{name}: granted technology does not enable {battalion}')
    return problems


def check_dynamic_route_categories(categories):
    """Keep post-start tag/flag eligibility out of cached category allowed blocks."""
    problems = []
    blocks = dict(direct_blocks(strip_comments(categories)))
    requirements = {
        'DEM_lux_champion_units_category': (
            r'\btag\s*=\s*DEM\b', r'\btag\s*=\s*TRB\b'),
        'TAR_champion_units_category': (
            r'\boriginal_tag\s*=\s*TAR\b',
            *(r'\bhas_country_flag\s*=\s*TAR_eclipse_' + side + '_' + stage + r'\b'
              for side in ('lunari', 'solari') for stage in ('side', 'victory'))),
    }
    for name, patterns in requirements.items():
        if name not in blocks:
            problems.append(f'missing dynamic route category: {name}')
            continue
        fields = dict(direct_blocks(blocks[name]))
        if not re.search(r'\balways\s*=\s*yes\b', fields.get('allowed', '')):
            problems.append(f'{name}: allowed can exclude a later tag or civil-war side')
        for pattern in patterns:
            if not re.search(pattern, fields.get('visible', '')):
                problems.append(f'{name}: missing dynamic visibility condition {pattern}')
    return problems


def check_ionian_commissions():
    """Verify the formation gate and the existing source of each field role."""
    cases = (
        ('akali', 'ION_organize_akali_detachment', 'ION_campaign_characters.txt', 'ION_roster_invite_akali'),
        ('kayn', 'ION_organize_kayn_scouts', 'ION_campaign_characters.txt', 'ION_roster_invite_kayn'),
        ('master_yi', 'ION_organize_wuju_volunteers', 'ION_campaign_characters.txt', 'ION_roster_invite_master_yi'),
        ('wukong', 'ION_organize_wukong_volunteers', 'ION_temple_appointments.txt', 'ION_temple_invite_wukong'),
        ('yasuo', 'ION_organize_yasuo_volunteers', 'ION_campaign_characters.txt', 'ION_roster_invite_yasuo'),
    )
    problems = []
    for person, formation, source_file, appointment in cases:
        character = 'ION_' + person
        decision_path = DECISIONS / f'ION_{person}_champion_units.txt'
        formation_categories = list(direct_blocks(strip_comments(decision_path.read_text(encoding='utf-8-sig'))))
        formation_decisions = dict(direct_blocks(formation_categories[0][1]))
        body = formation_decisions.get(formation, '')
        visible = dict(direct_blocks(body)).get('visible', '')
        if not re.search(r'\bhas_character\s*=\s*' + character + r'\b', visible) or not re.search(
                r'\b' + character + r'\s*=\s*\{\s*is_unit_leader\s*=\s*yes\s*\}', visible):
            problems.append(f'{formation}: missing presence or commissioned-unit-leader gate')
        if person == 'kayn' and not re.search(r'\bhas_global_flag\s*=\s*ION_faelor_crises_blade_kayn\b', visible):
            problems.append(f'{formation}: missing scythe-retained outcome gate')
        source = strip_comments((DECISIONS / source_file).read_text(encoding='utf-8-sig'))
        appointments = {}
        for _, category in direct_blocks(source):
            appointments.update(direct_blocks(category))
        appointment_body = appointments.get(appointment, '')
        if not re.search(r'\badd_corps_commander_role\s*=\s*\{\s*character\s*=\s*' + character + r'\b', appointment_body):
            problems.append(f'{appointment}: no matching commander role grant')
    riven_path = DECISIONS / 'ION_riven_champion_units.txt'
    category = list(direct_blocks(strip_comments(riven_path.read_text(encoding='utf-8-sig'))))[0][1]
    decision = dict(direct_blocks(category)).get('ION_organize_riven_escorts', '')
    visible = dict(direct_blocks(decision)).get('visible', '')
    if not re.search(r'\bhas_character\s*=\s*ION_riven\b', visible) or not re.search(
            r'\bION_riven\s*=\s*\{\s*is_unit_leader\s*=\s*yes\s*\}', visible):
        problems.append('ION_organize_riven_escorts: missing presence or field-commission gate')
    events = strip_comments((ROOT / 'events/ION_visiting_champions.txt').read_text(encoding='utf-8-sig'))
    riven_events = [body for key, body in direct_blocks(events)
                    if key == 'country_event' and re.search(r'\bid\s*=\s*ionia_visiting_champions\.2\b', body)]
    options = [body for key, body in direct_blocks(riven_events[0]) if key == 'option'] if len(riven_events) == 1 else []
    role_options = [option for option in options if re.search(
        r'\badd_corps_commander_role\s*=\s*\{\s*character\s*=\s*ION_riven\b', option)]
    if len(role_options) != 1 or not re.search(r'\bname\s*=\s*ionia_visiting_champions\.2\.a\b', role_options[0]):
        problems.append('Riven service event: field role no longer exclusive to the expected choice')
    xayah = (DECISIONS / 'ION_xayah_champion_units.txt').read_text(encoding='utf-8-sig')
    categories = list(direct_blocks(strip_comments(xayah)))
    decision = dict(direct_blocks(categories[0][1])).get('ION_organize_xayah_grove_fighters', '')
    visible = dict(direct_blocks(decision)).get('visible', '')
    if not re.search(r'\bhas_character\s*=\s*ION_xayah\b', visible) or not re.search(
            r'\bION_xayah\s*=\s*\{\s*is_unit_leader\s*=\s*yes\s*\}', visible):
        problems.append('ION_organize_xayah_grove_fighters: missing presence or commission gate')
    source = strip_comments((DECISIONS / 'ION_campaign_characters.txt').read_text(encoding='utf-8-sig'))
    appointments = {}
    for _, category in direct_blocks(source):
        appointments.update(direct_blocks(category))
    effect = strip_comments((ROOT / 'common/scripted_effects/ION_campaign_characters.txt').read_text(encoding='utf-8-sig'))
    commission = dict(direct_blocks(effect)).get('ION_roster_commission_xayah', '')
    if not re.search(r'\bION_roster_commission_xayah\s*=\s*yes\b', appointments.get('ION_roster_invite_xayah', '')) or not re.search(
            r'\badd_corps_commander_role\s*=\s*\{\s*character\s*=\s*ION_xayah\b', commission):
        problems.append('Xayah commission: decision or commander grant is missing')
    kennen = strip_comments((DECISIONS / 'ION_kennen_champion_units.txt').read_text(encoding='utf-8-sig'))
    category = list(direct_blocks(kennen))[0][1]
    decision = dict(direct_blocks(category)).get('ION_organize_kennen_guard', '')
    visible = dict(direct_blocks(decision)).get('visible', '')
    if not re.search(r'\bhas_character\s*=\s*ION_kennen\b', visible) or not re.search(
            r'\bION_kennen\s*=\s*\{\s*is_unit_leader\s*=\s*yes\s*\}', visible):
        problems.append('ION_organize_kennen_guard: missing presence or command gate')
    source = strip_comments((DECISIONS / 'ION_temple_appointments.txt').read_text(encoding='utf-8-sig'))
    appointments = {}
    for _, category in direct_blocks(source):
        appointments.update(direct_blocks(category))
    if not re.search(r'\badd_field_marshal_role\s*=\s*\{\s*character\s*=\s*ION_kennen\b',
                     appointments.get('ION_temple_appoint_kennen', '')):
        problems.append('Kennen appointment: field-marshal grant is missing')
    return problems


def check_ionian_ruler_formations():
    problems = []
    histories = strip_comments((ROOT / 'history/countries/ION - Ionia.txt').read_text(encoding='utf-8-sig'))
    effects = dict(direct_blocks(strip_comments((ROOT / 'common/scripted_effects/ION_campaign_characters.txt').read_text(encoding='utf-8-sig'))))
    for person, decision_id in (('irelia', 'ION_organize_irelia_guard'), ('karma', 'ION_organize_karma_guard')):
        character = 'ION_' + person
        source = strip_comments((DECISIONS / f'ION_{person}_champion_units.txt').read_text(encoding='utf-8-sig'))
        category = list(direct_blocks(source))[0][1]
        body = dict(direct_blocks(category)).get(decision_id, '')
        visible = dict(direct_blocks(body)).get('visible', '')
        if not re.search(r'\bhas_character\s*=\s*' + character + r'\b', visible) or not re.search(
                r'\bhas_country_leader\s*=\s*\{\s*character\s*=\s*' + character + r'\s+ruling_only\s*=\s*yes\s*\}', visible):
            problems.append(f'{decision_id}: missing current-ruler and presence gates')
        if not re.search(r'\brecruit_character\s*=\s*' + character + r'\b', histories):
            problems.append(f'{character}: missing inspected starting registration')
        if not re.search(r'\bpromote_character\s*=\s*\{\s*character\s*=\s*' + character + r'\b',
                         effects.get('ION_roster_install_' + person, '')):
            problems.append(f'{character}: missing inspected leadership promotion')
    return problems


def check_galio_focus():
    """Trace Galio's model to the existing focus template and created division."""
    path = ROOT / 'common/national_focus/DEM.txt'
    source = strip_comments(path.read_text(encoding='utf-8-sig'))
    focuses = []
    for kind, tree in direct_blocks(source):
        if kind == 'focus_tree':
            focuses.extend(body for key, body in direct_blocks(tree)
                           if key == 'focus' and re.search(r'\bid\s*=\s*DEM_call_on_the_colossus\b', body))
    if len(focuses) != 1:
        return ['Galio: expected one DEM_call_on_the_colossus focus']
    body = focuses[0]
    template = re.search(r'\bdivision_template\s*=\s*\{', body)
    end = matching_brace(body, body.find('{', template.start())) if template else None
    block = body[template.start():end + 1] if end is not None else ''
    errors = []
    for pattern, message in (
        (r'\bname\s*=\s*"Stone Protector"', 'Stone Protector template missing'),
        (r'\boverride_model\s*=\s*DEM_galio_champion_entity\b', 'model binding missing from template'),
        (r'\bdivision_cap\s*=\s*1\b', 'single-division template cap missing'),
    ):
        if not re.search(pattern, block):
            errors.append('Galio: ' + message)
    if not re.search(r'\bdivision\s*=\s*"name\s*=\s*\\"Galio\\"\s+division_template\s*=\s*\\"Stone Protector\\"', body):
        errors.append('Galio: focus no longer creates the named division from that template')
    if not re.search(r'\bprerequisite\s*=\s*\{\s*focus\s*=\s*DEM_reconcile_with_lux\b', body):
        errors.append('Galio: existing Lux reconciliation prerequisite changed')
    if not re.search(r'\bset_division_template_cap\s*=\s*\{\s*division_template\s*=\s*"Stone Protector"\s*division_cap\s*=\s*1\s*\}', body):
        errors.append('Galio: explicit Stone Protector cap missing')
    reward = dict(direct_blocks(body)).get('completion_reward', '')
    if not re.search(r'\bcustom_effect_tooltip\s*=\s*DEM_galio_call_preview_tt\b', reward):
        errors.append('Galio: focus missing conditional-arrival preview tooltip')
    hidden = dict(direct_blocks(reward)).get('hidden_effect', '')
    dem = dict(direct_blocks(hidden)).get('DEM', '')
    state = dict(direct_blocks(dem)).get('random_owned_state', '')
    state_blocks = dict(direct_blocks(state))
    owner = state_blocks.get('PREV', '')
    if not re.search(r'\bset_country_flag\s*=\s*DEM_galio_call_pending\b', dem):
        errors.append('Galio: initial pending flag missing')
    for effect, flag in (('set_country_flag', 'DEM_galio_active'),
                         ('clr_country_flag', 'DEM_galio_call_pending')):
        if not re.search(r'\b' + effect + r'\s*=\s*' + flag + r'\b', owner):
            errors.append('Galio: selected state missing ' + effect + ' ' + flag)
    return errors


def check_galio_retry():
    source = strip_comments((DECISIONS / 'DEM_galio_recovery.txt').read_text(encoding='utf-8-sig'))
    category = dict(direct_blocks(source)).get('DEM_galio_recovery_category', '')
    decision = dict(direct_blocks(category)).get('DEM_complete_galio_call', '')
    fields = dict(direct_blocks(decision))
    errors = []
    for pattern in (r'\btag\s*=\s*DEM\b', r'\bhas_country_flag\s*=\s*DEM_galio_call_pending\b',
                    r'\bNOT\s*=\s*\{\s*has_country_flag\s*=\s*DEM_galio_active\s*\}',
                    r'\bhas_template\s*=\s*"Stone Protector"'):
        if not re.search(pattern, fields.get('visible', '')):
            errors.append('Galio retry: missing visibility condition ' + pattern)
    if not re.search(r'\bany_owned_state\s*=\s*\{\s*is_controlled_by\s*=\s*PREV\s*\}', fields.get('available', '')):
        errors.append('Galio retry: missing controlled-state availability')
    hidden = dict(direct_blocks(fields.get('complete_effect', ''))).get('hidden_effect', '')
    state = dict(direct_blocks(hidden)).get('random_owned_state', '')
    parts = dict(direct_blocks(state))
    if not re.search(r'\bis_controlled_by\s*=\s*PREV\b', parts.get('limit', '')):
        errors.append('Galio retry: selected state is not controlled')
    if not re.search(r'\\"Galio\\"\s+division_template\s*=\s*\\"Stone Protector\\"', parts.get('create_unit', '')):
        errors.append('Galio retry: expected division creation missing')
    for effect, flag in (('set_country_flag', 'DEM_galio_active'), ('clr_country_flag', 'DEM_galio_call_pending')):
        if not re.search(r'\b' + effect + r'\s*=\s*' + flag + r'\b', parts.get('PREV', '')):
            errors.append('Galio retry: missing ' + effect + ' ' + flag)
    if 'add_equipment_to_stockpile' in decision:
        errors.append('Galio retry: unexpected equipment grant')
    localization = contents(ROOT / 'localisation/english', '*.yml')
    for key in ('DEM_galio_recovery_category', 'DEM_complete_galio_call', 'DEM_complete_galio_call_desc',
                'DEM_complete_galio_call_tt', 'DEM_galio_call_pending_tt', 'DEM_galio_call_preview_tt'):
        if not re.search(r'(?m)^\s*' + key + r'\s*:', localization):
            errors.append('Galio retry: missing English localization ' + key)
    decision_name = re.search(r'(?m)^\s*DEM_complete_galio_call\s*:\s*\d*\s*"([^"]+)"', localization)
    pending = re.search(r'(?m)^\s*DEM_galio_call_pending_tt\s*:\s*\d*\s*"([^"]+)"', localization)
    if decision_name and pending and '§Y' + decision_name.group(1) + '§!' not in pending.group(1):
        errors.append('Galio retry: pending tooltip does not name the retry decision')
    preview = re.search(r'(?m)^\s*DEM_galio_call_preview_tt\s*:\s*\d*\s*"([^"]+)"', localization)
    if decision_name and preview and '§Y' + decision_name.group(1) + '§!' not in preview.group(1):
        errors.append('Galio retry: focus preview does not name the retry decision')
    return errors


def check_shyvana_routes():
    """Both existing Dragon template constructors must select the same model."""
    focus_source = strip_comments((ROOT / 'common/national_focus/DEM.txt').read_text(encoding='utf-8-sig'))
    event_source = strip_comments((ROOT / 'events/Demacia.txt').read_text(encoding='utf-8-sig'))
    focuses = [body for kind, tree in direct_blocks(focus_source) if kind == 'focus_tree'
               for key, body in direct_blocks(tree) if key == 'focus'
               and re.search(r'\bid\s*=\s*DEM_demandthedragonshelp\b', body)]
    aid_focuses = [body for kind, tree in direct_blocks(focus_source) if kind == 'focus_tree'
                   for key, body in direct_blocks(tree) if key == 'focus'
                   and re.search(r'\bid\s*=\s*DEM_a_hidden_interest\b', body)]
    events = [body for key, body in direct_blocks(event_source) if key == 'country_event'
              and re.search(r'\bid\s*=\s*demacia\.38\b', body)]
    options = [body for key, body in direct_blocks(events[0]) if key == 'option'
               and re.search(r'\bname\s*=\s*demacia\.38\.b\b', body)] if len(events) == 1 else []
    errors = []
    if len(aid_focuses) != 1 or not re.search(
            r'\bcustom_effect_tooltip\s*=\s*DEM_shyvana_aid_option_tt\b', aid_focuses[0]) or not re.search(
            r'\bset_country_flag\s*=\s*dragonsHelp\b', aid_focuses[0]):
        errors.append('Shyvana: hidden-interest focus lost its aid preview or flag')
    if len(options) == 1 and not re.search(r'\bhas_country_flag\s*=\s*dragonsHelp\b', options[0]):
        errors.append('Shyvana: event aid option lost its dragonsHelp gate')
    if not re.search(r'(?m)^\s*DEM_shyvana_aid_option_tt\s*:',
                     contents(ROOT / 'localisation/english', '*.yml')):
        errors.append('Shyvana: aid option preview localization missing')
    for name, bodies in (('focus', focuses), ('event option', options)):
        if len(bodies) != 1:
            errors.append(f'Shyvana: expected one {name}')
            continue
        body = bodies[0]
        template = re.search(r'\bdivision_template\s*=\s*\{', body)
        end = matching_brace(body, body.find('{', template.start())) if template else None
        block = body[template.start():end + 1] if end is not None else ''
        if not re.search(r'\bname\s*=\s*"Dragon"', block) or not re.search(
                r'\boverride_model\s*=\s*DEM_shyvana_dragon_champion_entity\b', block):
            errors.append(f'Shyvana: {name} Dragon template or model binding missing')
        if not re.search(r'\bdivision_cap\s*=\s*1\b', block) or not re.search(
                r'\bset_division_template_cap\s*=\s*\{\s*division_template\s*=\s*"Dragon"\s*division_cap\s*=\s*1\s*\}', body):
            errors.append(f'Shyvana: {name} Dragon template cap missing')
        if not re.search(r'\bdivision\s*=\s*"name\s*=\s*\\"Shyvana\\"\s+division_template\s*=\s*\\"Dragon\\"', body):
            errors.append(f'Shyvana: {name} no longer creates Shyvana from Dragon template')
    if len(options) == 1:
        option_blocks = dict(direct_blocks(options[0]))
        hidden = dict(direct_blocks(option_blocks.get('hidden_effect', '')))
        dem_blocks = list(direct_blocks(hidden.get('DEM', '')))
        spawn_guards = [body for key, body in dem_blocks if key == 'if'
                        and 'random_owned_state' in dict(direct_blocks(body))]
        if len(spawn_guards) != 1:
            errors.append('Shyvana: event division spawn lacks a unique guard')
        else:
            fields = dict(direct_blocks(spawn_guards[0]))
            limit = fields.get('limit', '')
            if not re.search(r'\bNOT\s*=\s*\{\s*has_country_flag\s*=\s*shyvanaActive\s*\}', limit):
                errors.append('Shyvana: event spawn is not gated by the existing active flag')
            if 'create_unit' not in dict(direct_blocks(fields['random_owned_state'])):
                errors.append('Shyvana: guarded state block does not create the division')
            state = dict(direct_blocks(fields['random_owned_state']))
            if not re.search(r'\bis_fully_controlled_by\s*=\s*PREV\b', state.get('limit', '')):
                errors.append('Shyvana: event selected state is not fully controlled')
            if not re.search(r'\bset_country_flag\s*=\s*shyvanaActive\b', state.get('PREV', '')):
                errors.append('Shyvana: event state does not mark the owning country active')
            if not re.search(r'\bset_country_flag\s*=\s*DEM_shyvana_call_pending\b', spawn_guards[0]) or not re.search(
                    r'\bclr_country_flag\s*=\s*DEM_shyvana_call_pending\b', state.get('PREV', '')):
                errors.append('Shyvana: event does not maintain the pending-call flag')
        if len(re.findall(r'\bset_country_flag\s*=\s*shyvanaActive\b', options[0])) != 1:
            errors.append('Shyvana: event has an unexpected number of active-flag effects')
    if len(focuses) == 1:
        reward = dict(direct_blocks(focuses[0])).get('completion_reward', '')
        hidden = dict(direct_blocks(reward)).get('hidden_effect', '')
        dem = dict(direct_blocks(hidden)).get('DEM', '')
        guards = [body for key, body in direct_blocks(dem) if key == 'if'
                  and 'random_owned_state' in dict(direct_blocks(body))]
        if len(guards) != 1:
            errors.append('Shyvana: focus division spawn lacks a unique guard')
        guard = guards[0] if len(guards) == 1 else ''
        guard_blocks = dict(direct_blocks(guard))
        if not re.search(r'\bNOT\s*=\s*\{\s*has_country_flag\s*=\s*shyvanaActive\s*\}', guard_blocks.get('limit', '')):
            errors.append('Shyvana: focus spawn is not gated by the existing active flag')
        state = guard_blocks.get('random_owned_state', '')
        state_blocks = dict(direct_blocks(state))
        if not re.search(r'\bis_fully_controlled_by\s*=\s*PREV\b', state_blocks.get('limit', '')):
            errors.append('Shyvana: focus selected state is not fully controlled')
        if 'create_unit' not in state_blocks or not re.search(
                r'\bset_country_flag\s*=\s*shyvanaActive\b', state_blocks.get('PREV', '')):
            errors.append('Shyvana: focus state must create the division and mark the owning country active')
        if not re.search(r'\bset_country_flag\s*=\s*DEM_shyvana_call_pending\b', guard) or not re.search(
                r'\bclr_country_flag\s*=\s*DEM_shyvana_call_pending\b', state_blocks.get('PREV', '')):
            errors.append('Shyvana: focus does not maintain the pending-call flag')
        if len(re.findall(r'\bset_country_flag\s*=\s*shyvanaActive\b', reward)) != 1:
            errors.append('Shyvana: focus has an unexpected number of active-flag effects')
        if not re.search(r'\bcustom_effect_tooltip\s*=\s*DEM_shyvana_call_preview_tt\b', reward):
            errors.append('Shyvana: focus missing conditional-arrival preview tooltip')
    return errors


def check_shyvana_retry():
    """Check that a pending call can retry once an eligible state exists."""
    source = strip_comments((DECISIONS / 'DEM_shyvana_recovery.txt').read_text(encoding='utf-8-sig'))
    categories = dict(direct_blocks(source))
    body = dict(direct_blocks(categories.get('DEM_shyvana_recovery_category', ''))).get('DEM_complete_shyvana_call', '')
    fields = dict(direct_blocks(body))
    visible, available = fields.get('visible', ''), fields.get('available', '')
    errors = []
    for pattern in (r'\btag\s*=\s*DEM\b', r'\bhas_country_flag\s*=\s*DEM_shyvana_call_pending\b',
                    r'\bNOT\s*=\s*\{\s*has_country_flag\s*=\s*shyvanaActive\s*\}',
                    r'\bhas_template\s*=\s*"Dragon"'):
        if not re.search(pattern, visible):
            errors.append('Shyvana retry: missing visibility condition ' + pattern)
    if not re.search(r'\bany_owned_state\s*=\s*\{\s*is_fully_controlled_by\s*=\s*PREV\s*\}', available):
        errors.append('Shyvana retry: missing controlled-state availability')
    hidden = dict(direct_blocks(fields.get('complete_effect', ''))).get('hidden_effect', '')
    state = dict(direct_blocks(hidden)).get('random_owned_state', '')
    state_fields = dict(direct_blocks(state))
    owner = state_fields.get('PREV', '')
    if not re.search(r'\bis_fully_controlled_by\s*=\s*PREV\b', state_fields.get('limit', '')):
        errors.append('Shyvana retry: selected state is not fully controlled')
    if not re.search(r'\\"Shyvana\\"\s+division_template\s*=\s*\\"Dragon\\"', state_fields.get('create_unit', '')):
        errors.append('Shyvana retry: expected division creation missing')
    for field, value in (('set_country_flag', 'shyvanaActive'), ('clr_country_flag', 'DEM_shyvana_call_pending')):
        if not re.search(r'\b' + field + r'\s*=\s*' + value + r'\b', owner):
            errors.append('Shyvana retry: missing ' + field + ' ' + value)
    if 'add_equipment_to_stockpile' in body:
        errors.append('Shyvana retry: unexpected equipment grant')
    localization = contents(ROOT / 'localisation/english', '*.yml')
    for key in ('DEM_shyvana_recovery_category', 'DEM_complete_shyvana_call',
                'DEM_complete_shyvana_call_desc', 'DEM_complete_shyvana_call_tt', 'DEM_shyvana_call_pending_tt',
                'DEM_shyvana_call_preview_tt'):
        if not re.search(r'(?m)^\s*' + key + r'\s*:', localization):
            errors.append('Shyvana retry: missing English localization ' + key)
    decision_name = re.search(r'(?m)^\s*DEM_complete_shyvana_call\s*:\s*\d*\s*"([^"]+)"', localization)
    pending = re.search(r'(?m)^\s*DEM_shyvana_call_pending_tt\s*:\s*\d*\s*"([^"]+)"', localization)
    if decision_name and pending and '§Y' + decision_name.group(1) + '§!' not in pending.group(1):
        errors.append('Shyvana retry: pending tooltip does not name the retry decision')
    preview = re.search(r'(?m)^\s*DEM_shyvana_call_preview_tt\s*:\s*\d*\s*"([^"]+)"', localization)
    if decision_name and preview and '§Y' + decision_name.group(1) + '§!' not in preview.group(1):
        errors.append('Shyvana retry: focus preview does not name the retry decision')
    return errors


def check_legacy_champion_oobs():
    """Trace the older load_oob paths to the same model-bound templates."""
    errors = []
    for filename, template, champion, model in (
        ('DEM_Galio.txt', 'Stone Protector', 'Galio', 'DEM_galio_champion_entity'),
        ('DEM_Shyvana.txt', 'Dragon', 'Shyvana', 'DEM_shyvana_dragon_champion_entity'),
    ):
        path = ROOT / 'history/units' / filename
        blocks = dict(direct_blocks(strip_comments(path.read_text(encoding='utf-8-sig'))))
        definition = blocks.get('division_template', '')
        if not re.search(r'\bname\s*=\s*"' + re.escape(template) + r'"', definition) or not re.search(
                r'\boverride_model\s*=\s*' + re.escape(model) + r'\b', definition):
            errors.append(f'{filename}: expected template and model binding missing')
        if not re.search(r'\bdivision_cap\s*=\s*1\b', definition):
            errors.append(f'{filename}: single-division cap missing')
        divisions = [body for name, body in direct_blocks(blocks.get('units', '')) if name == 'division']
        if not any(re.search(r'\bname\s*=\s*"' + re.escape(champion) + r'"', body) and re.search(
                r'\bdivision_template\s*=\s*"' + re.escape(template) + r'"', body) for body in divisions):
            errors.append(f'{filename}: named division does not use its model-bound template')
    return errors



def check_void_hunter_and_prophet():
    """Check existing model gates against registration and the focus grant."""
    errors = []
    history = strip_comments((ROOT / 'history/countries/VOI - Void.txt').read_text(encoding='utf-8-sig'))
    definitions = dict(direct_blocks(dict(direct_blocks(strip_comments(
        (ROOT / 'common/characters/VOI_characters.txt').read_text(encoding='utf-8-sig')))).get('characters', '')))
    for file, decision, person, model, focus in (
        ('VOI_khazix_champion_units.txt', 'VOI_organize_khazix_hunt', 'VOI_Khazix', 'VOI_khazix_champion_entity', 'VOI_apex_hunter'),
        ('VOI_malzahar_champion_units.txt', 'VOI_organize_malzahar_followers', 'VOI_Malzahar', 'VOI_malzahar_champion_entity', None),
    ):
        source = strip_comments((DECISIONS / file).read_text(encoding='utf-8-sig'))
        category = dict(direct_blocks(source)).get('VOI_void_influence_category', '')
        body = dict(direct_blocks(category)).get(decision, '')
        visible = dict(direct_blocks(body)).get('visible', '')
        for pattern in (r'\bhas_character\s*=\s*' + person + r'\b',
                        r'\bhas_country_flag\s*=\s*embraced_the_void\b'):
            if not re.search(pattern, visible):
                errors.append(f'{decision}: missing character or embrace gate')
        if focus and not re.search(r'\bhas_completed_focus\s*=\s*' + focus + r'\b', visible):
            errors.append(f'{decision}: missing focus gate {focus}')
        if not re.search(r'\boverride_model\s*=\s*' + model + r'\b', body):
            errors.append(f'{decision}: expected model binding missing')
        if person not in definitions or not re.search(r'\brecruit_character\s*=\s*' + person + r'\b', history):
            errors.append(f'{decision}: starting character definition or registration missing')
    focus_source = strip_comments((ROOT / 'common/national_focus/void_focus.txt').read_text(encoding='utf-8-sig'))
    tree = dict(direct_blocks(focus_source)).get('focus_tree', '')
    focuses = [body for key, body in direct_blocks(tree) if key == 'focus']
    apex = next((body for body in focuses if re.search(r'\bid\s*=\s*VOI_apex_hunter\b', body)), '')
    rewards = dict(direct_blocks(apex)).get('completion_reward', '')
    if not re.search(r'\bset_country_flag\s*=\s*can_request_khazix\b', rewards):
        errors.append("VOI_apex_hunter: Kha'Zix adviser flag not granted")
    return errors


def main():
    files = sorted(DECISIONS.glob('*champion_units.txt'))
    if not files:
        raise SystemExit('No champion decision files found.')
    categories = contents(DECISIONS / 'categories', '*.txt')
    entities = contents(ROOT / 'gfx/entities', '*.asset')
    localization = contents(ROOT / 'localisation/english', '*.yml')
    problems, decisions, models = check(files, categories, entities, localization)
    shared_problems, shared_decisions, shared_models = check(
        [DECISIONS / name for name in SHARED_FILES], categories, entities, localization, shared=True)
    problems.extend(shared_problems)
    problems.extend(check_void_roster())
    problems.extend(check_void_hunter_and_prophet())
    problems.extend(check_dynamic_route_categories(categories))
    problems.extend(check_ionian_commissions())
    problems.extend(check_ionian_ruler_formations())
    problems.extend(check_galio_focus())
    problems.extend(check_galio_retry())
    problems.extend(check_shyvana_routes())
    problems.extend(check_shyvana_retry())
    problems.extend(check_legacy_champion_oobs())
    for problem in problems:
        print(problem)
    print(f'{len(files)} files; {decisions} decision IDs; {models} model references; {len(problems)} link failures')
    print(f'{len(SHARED_FILES)} shared files; {shared_decisions} model-bound decisions; {shared_models} model references')
    print(f'{len(VOID_CHAMPIONS)} named Void formations checked for character, cap and enabled battalion links')
    print('Kha\'Zix and Malzahar registration, route and model gates checked')
    print('Demacia/Terbisia and Eclipse categories checked for post-start eligibility')
    print('Eight Ionian formation gates checked against their existing field appointments')
    print('Two Ionian ruler formation gates checked against registration and promotion sources')
    print('Galio model checked against the existing Demacia focus and division')
    print('Galio pending-call retry checked for its state and activation gates')
    print('Shyvana dragon model checked against both existing Demacia division routes')
    print('Shyvana pending-call retry checked for its state and activation gates')
    print('Galio and Shyvana legacy order-of-battle model links checked')
    if problems:
        raise SystemExit(1)
    print('Static link check only: conditions, gameplay, animation and runtime are not verified.')


if __name__ == '__main__':
    main()
