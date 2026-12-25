from pathlib import Path
from check_nox_baseline import decision
s=Path('common/decisions/NOX_charter_payroll.txt').read_text(encoding='utf-8-sig')
a=decision(s,'NOX_charter_fund_service_pay'); b=decision(s,'NOX_charter_defer_service_pay')
for x in ('cost = 50','NOX_charter_payroll_paid','NOX_charter_payroll_standoff','NOX_charter_payroll_arrears'): assert x in a
for x in ('NOX_charter_payroll_deferred','flag = NOX_charter_payroll_window days = 90','NOX_charter_payroll_standoff'): assert x in b
h=Path('common/on_actions/NOX_charter_payroll.txt').read_text(encoding='utf-8')
assert 'NOT = { has_country_flag = NOX_charter_payroll_paid }' in h and 'add_ideas = NOX_charter_payroll_arrears' in h
assert 'OR = { has_country_flag = NOX_charter_payroll_paid NOT = { NOX_charter_payroll_authority = yes } }' in h
assert 'has_capitulated = no capital_scope = { is_controlled_by = ROOT }' in a
assert 'NOT = { has_country_flag = NOX_charter_payroll_paid } NOT = { has_country_flag = NOX_charter_payroll_deferred }' in b
assert b.count('NOT = { NIO = { has_country_flag = NIO_charter_war_pending } }') == 2
assert 'NIO_charter_war_pending' not in a
t=Path('common/scripted_triggers/NOX_charter_payroll.txt').read_text(encoding='utf-8')
assert 'NOX_charter_payroll_ready' in t and 'NOX_charter_payroll_window' in t
assert 'NOX_charter_chamber_governs = yes' in t
chamber=Path('common/scripted_triggers/NOX_charter_personal_terms.txt').read_text(encoding='utf-8')
assert 'has_country_flag = NOX_charter_chamber_installed' in chamber and 'character = NOX_chamber_of_stewards ruling_only = yes' in chamber
c=Path('common/scripted_triggers/NOX_charter_hearing.txt').read_text(encoding='utf-8')
assert 'NOT = { has_country_flag = NOX_charter_payroll_rules_applied } NOX_charter_payroll_ready = yes' in c
v=Path('common/scripted_effects/NOX_baseline_votes.txt').read_text(encoding='utf-8-sig')
assert 'NOX_charter_payroll_ready = yes NOX_charter_context = yes' in v and 'set_country_flag = NOX_charter_payroll_rules_applied' in v
for d in (a,b): assert 'fire_only_once = no' in d
cross=Path('common/scripted_triggers/ION_frontier_settlement.txt').read_text(encoding='utf-8-sig')
assert 'NOX_charter_payroll_authority = yes has_country_flag = NOX_charter_payroll_deferred NOT = { has_country_flag = NOX_charter_payroll_paid }' in cross
cross_decisions=Path('common/decisions/ION_frontier_settlement.txt').read_text(encoding='utf-8-sig')
for key,refund in [('NIO_charter_submit_war',30),('NOX_charter_approve_war',40)]:
 node=decision(cross_decisions,key)
 assert 'NIO_charter_war_eligible = yes' in node and 'else = { add_political_power = '+str(refund)+' }' in node
print('Charter payroll source checks pass; authority integration and native timing untested.')
