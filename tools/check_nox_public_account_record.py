"""Check the readable hearing record and its lack of gameplay side effects."""
from check_nox_baseline import read, decision, event

item = decision(read('common/decisions/NOX_public_account_record.txt'), 'NOX_review_public_account_record')
assert item.count('has_country_flag = NOX_public_accounts_disposed') == 3
assert 'cost = 0' in item and 'fire_only_once = no' in item and 'factor = 0' in item
assert 'country_event = { id = nox_public_account_record.1 }' in item
record = event(read('events/NOX_public_account_record.txt'), 'nox_public_account_record.1')
for case in ('rokrund', 'basilich', 'estates', 'clean'):
    assert f'NOX_public_accounts_{case}_disposed' in record
    assert f'nox_public_account_record.1.{case}' in record
for effect in ('add_stability', 'add_political_power', 'clr_country_flag', 'transfer_state', 'remove_ideas'):
    assert effect not in record and effect not in item
assert 'nox_public_account_record.1.unknown' in record and 'GFX_report_event_generic_parliament' in record
loc = read('localisation/english/NOX_public_account_record_l_english.yml')
for suffix in ('t', 'rokrund', 'basilich', 'estates', 'clean', 'unknown', 'close'):
    assert f'nox_public_account_record.1.{suffix}:' in loc
print('Public account record source checks pass; event display remains unverified.')
