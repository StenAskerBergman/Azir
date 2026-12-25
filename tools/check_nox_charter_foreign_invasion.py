from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

s = read('common/decisions/NOX_charter_foreign_invasion.txt')
ask = decision(s, 'NOX_charter_ask_foreign_basilich_expedition')
accept = decision(s, 'NOX_charter_foreign_basilich_expedition_accept')
withdraw = decision(s, 'NOX_charter_foreign_basilich_expedition_withdraw')
assert 'flag = NOX_charter_invasion_202_foreign_pending days = 21' in ask
assert 'save_global_event_target_as = NOX_charter_invasion_202_recipient' in ask
assert 'id = nox_charter_foreign_invasion.1 days = 1' in ask
assert 'id = nox_charter_foreign_invasion.1' in read('events/NOX_charter_foreign_invasion.txt')
assert accept.count('NOX_charter_foreign_202_target_valid = yes') == 2
assert accept.count('202 = { is_owned_and_controlled_by = ROOT }') == 2
assert 'flag = NOX_charter_invasion_202_foreign_consent days = 180' in accept
assert 'clr_country_flag = NOX_charter_invasion_202_foreign_consent' in withdraw
trigger = read('common/scripted_triggers/NOX_charter_invasion_consent.txt')
assert 'NOX_charter_foreign_202_consent_valid = yes' in trigger
assert 'is_owned_and_controlled_by = event_target:NOX_charter_invasion_202_recipient' in trigger
daily = read('common/on_actions/NOX_charter_invasion_consent.txt')
assert 'NOT = { NOX_charter_foreign_202_target_valid = yes }' in daily
assert 'clear_global_event_target = NOX_charter_invasion_202_recipient' in daily
print('Foreign Basilich expedition consent checks pass; target persistence and multiplayer require native verification.')
