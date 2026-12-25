from pathlib import Path
from check_nox_baseline import decision
s=Path('common/decisions/NOX_charter_domestic_accounts.txt').read_text(encoding='utf-8-sig')
b=decision(s,'NOX_charter_record_domestic_exemptions')
assert 'fire_only_once = yes' in b and 'has_capitulated = no' in b and 'capital_scope = { is_controlled_by = ROOT }' in b
assert 'cost = 20' in b and 'NOX_charter_account_examined = yes' in b and 'set_country_flag = NOX_charter_domestic_exemptions_recognized' in b
assert 'DEL =' not in s and 'transfer_state' not in s
existing=decision(Path('common/decisions/NOX_baseline_assessments.txt').read_text(encoding='utf-8-sig'),'NOX_baseline_assessments_hearing')
for term in ('fire_only_once = no','cost = 25','set_country_flag = NOX_charter_domestic_account_examined','NOT = { NOX_charter_account_examined = yes }','add_political_power = 25','has_capitulated = no','capital_scope = { is_controlled_by = ROOT }'): assert term in existing
tr=Path('common/scripted_triggers/NOX_charter_hearing.txt').read_text(encoding='utf-8-sig')
for receipt in ('NOX_charter_domestic_account_examined','NOX_del_account_examined','NOX_del_domestic_account_examined'): assert 'has_country_flag = '+receipt in tr
print('Charter domestic account source checks pass; legacy reavailability needs native testing.')
