from pathlib import Path
from check_nox_baseline import decision
s=Path('common/decisions/NIO_first_commission.txt').read_text(encoding='utf-8-sig')
for key in ('garrison','households','warehouses'):
 d=decision(s,'NIO_first_commission_'+key)
 for term in ('cost = 15','days_remove = 35','NIO_first_commission_active','NIO_first_commission_resolved','NIO_first_commission_cancel = yes','is_owned_and_controlled_by = ROOT'):
  assert term in d,(key,term)
 assert d.count('NOT = { has_country_flag = NIO_audit_choice_pending }') == 2
 assert 'NOT = { has_political_power < 25 }' in d
assert 'NIO_first_commission_garrison_reserved' in s
garrison=decision(s,'NIO_first_commission_garrison')
assert 'NOT = { has_country_flag = NIO_charter_war_pending }' in garrison
assert 'NOT = { NOX = { has_wargoal_against = ION } }' in garrison
assert 'focus_progress = { focus = NIO_assemble_expeditionary_command progress > 0 }' in garrison
from check_nox_baseline import focus
tree=Path('common/national_focus/NIO_politics.txt').read_text(encoding='utf-8-sig')
assert 'set_country_flag = NIO_audit_choice_pending' in focus(tree,'NIO_audit_the_settlements')
from check_nox_baseline import event
audit=event(Path('events/NIO_politics.txt').read_text(encoding='utf-8-sig'),'niopolitics.1')
assert audit.count('clr_country_flag = NIO_audit_choice_pending') == 3
assert 'NOT = { has_country_flag = NIO_first_commission_garrison_reserved }' in focus(tree,'NIO_assemble_expeditionary_command')
assert 'NIO_household_registration_recorded' in s and 'NIO_household_registration_active' in s
assert 'technology = support_weaponry technology = logistics_company_tech_1' in s
reg=Path('common/decisions/NIO_household_registration.txt').read_text(encoding='utf-8-sig')
assert 'NOT = { has_country_flag = NIO_first_commission_households_active }' in reg
f=Path('common/scripted_effects/NIO_first_commission.txt').read_text(encoding='utf-8-sig')
assert 'add_political_power = 15' in f and 'add_political_power = 25' in f
from check_nox_baseline import block
war=block(Path('common/scripted_triggers/ION_frontier_settlement.txt').read_text(encoding='utf-8-sig'), r'^NIO_charter_war_eligible\s*=\s*\{')
nio_scope=block(war, r'\bNIO\s*=\s*\{')
assert 'NOT = { has_country_flag = NIO_first_commission_garrison_reserved }' in nio_scope
print('NIO first commission source guards pass; native timing untested.')
