from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

triggers = read('common/scripted_triggers/NOX_cabinet_preparation.txt')
assert 'has_country_flag = NOX_cabinet_preparation_enabled' in triggers
assert 'any_army_leader = { is_character = darius }' in triggers
assert 'NOX_cabinet_private_accounts_submitted' in triggers
decisions = read('common/decisions/NOX_cabinet_preparation.txt')
for key in ('NOX_cabinet_appoint_collector_rokrund', 'NOX_cabinet_appoint_collector_substitute', 'NOX_cabinet_appoint_registrar'):
    assert 'cost = 25' in decision(decisions, key)
for key, site in (('NOX_cabinet_reseat_collector_rokrund', '171'), ('NOX_cabinet_reseat_collector_substitute', '190')):
    reseat = decision(decisions, key)
    assert 'cost = 0' in reseat and 'NOT = { NOX_cabinet_collector_post_valid = yes }' in reseat
    assert f'{site} = {{ is_owned_and_controlled_by = ROOT }}' in reseat
assert 'NOX_cabinet_collector_171 171 = { is_owned_and_controlled_by = ROOT }' in triggers
assert 'NOX_cabinet_collector_190 190 = { is_owned_and_controlled_by = ROOT }' in triggers
reserve = decision(decisions, 'NOX_cabinet_reserve_payroll')
accounts = decision(decisions, 'NOX_cabinet_submit_private_accounts')
assert 'cost = 15' in accounts and 'else = { add_political_power = 15 }' in accounts
assert 'clr_country_flag = NOX_cabinet_private_accounts_submitted' not in read('common/scripted_effects/NOX_cabinet_preparation.txt')
assert 'cost = 60' in reserve and 'set_country_flag = NOX_cabinet_payroll_reserved' in reserve
for required in ('has_country_flag = NOX_cabinet_collector_paid', 'has_country_flag = NOX_cabinet_registrar_paid', 'NOT = { has_country_flag = NOX_cabinet_preparation_cooldown }'):
    assert required in reserve.split('complete_effect', 1)[1]
hearing = decision(decisions, 'NOX_cabinet_begin_signed_hearing')
assert 'days_remove = 21' in hearing and 'NOX_cabinet_close_preparation = yes' in hearing
vote = decision(decisions, 'NOX_cabinet_call_signed_vote')
assert 'NOX_cabinet_might_signature_valid = yes' in vote and 'NOX_cabinet_guile_signature_valid = yes' in vote
assert 'flag = NOX_cabinet_signature_window days = 60' in vote
assert 'set_country_flag = NOX_cabinet_might_signed' in vote and 'set_country_flag = NOX_cabinet_guile_signed' in vote
assert 'set_country_flag = NOX_cabinet_vision_signed' not in vote
assert 'limit = { has_country_flag = NOX_cabinet_preparation_ready NOX_cabinet_preparation_context = yes' in vote
assert 'NOX_baseline_cabinet_vote_passed' not in vote and 'random_list' not in decisions
close = read('common/scripted_effects/NOX_cabinet_preparation.txt')
daily = read('common/on_actions/NOX_cabinet_preparation.txt')
assert 'NOT = { has_country_flag = NOX_cabinet_signature_window }' in daily
assert 'NOT = { has_country_flag = NOX_cabinet_collector_interrupted }' in triggers
assert 'on_state_control_changed' in daily and 'set_country_flag = NOX_cabinet_collector_interrupted' in daily
assert 'clr_country_flag = NOX_cabinet_collector_interrupted' in close
assert 'clr_country_flag = NOX_cabinet_signature_window' in close
assert 'has_country_flag = NOX_cabinet_payroll_reserved' in close and 'add_political_power = 60' in close
closing = read('common/scripted_effects/NOX_cabinet_preparation.txt')
assert 'has_country_flag = NOX_cabinet_swain_hearing_active } clr_country_flag = NOX_cabinet_swain_hearing_active add_political_power = 35' in closing
print('Cabinet preparatory docket source checks pass; disabled pending integration and native verification.')
