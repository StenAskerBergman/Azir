from pathlib import Path
from check_nox_baseline import focus
s=Path('common/national_focus/NIO_politics.txt').read_text(encoding='utf-8-sig')
expected={'NIO_officer_roster':'NIO_separate_the_payroll','NIO_reserve_drills':'NIO_officer_roster','NIO_supply_discipline':'NIO_reserve_drills','NIO_shore_exercises':'NIO_officer_roster','NIO_imperial_auditors':'NIO_prove_the_commissariat','NIO_station_pay':'NIO_imperial_auditors','NIO_household_census':'NIO_guarantee_households','NIO_requisition_receipts':'NIO_household_census','NIO_schools_and_homes':'NIO_household_census','NIO_open_forum':'NIO_schools_and_homes'}
for key,parent in expected.items():
 f=focus(s,key)
 assert s.count('id = '+key+' ')==1 and 'completion_reward' in f
 assert 'prerequisite = { focus = '+parent+' }' in f
assert 'NIO_campaign_manifest' not in s
cleanup=Path('common/on_actions/NIO_commissariat_expansion.txt').read_text(encoding='utf-8-sig')
for idea in ('NIO_imperial_commissariat','NIO_commissariat_reformed'):
 assert 'has_idea = '+idea in cleanup and 'remove_ideas = '+idea in cleanup
assert 'has_country_flag = NIO_commissariat_managed has_idea = NIO_imperial_commissariat' in cleanup
assert 'set_country_flag = NIO_commissariat_managed' in focus(s,'NIO_retain_imperial_charter')
for key, cost in [('NIO_limit_the_countersignature',25),('NIO_settle_disputed_claims',20)]:
 f=focus(s,key)
 assert 'NOT = { has_political_power < '+str(cost)+' }' in f and 'cancel_if_invalid = yes' in f
print('NIO integrated ministry focus source checks pass; unimplemented consent and native behavior remain open.')
