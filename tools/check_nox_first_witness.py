from pathlib import Path
from check_nox_baseline import focus, decision, event
f=Path('common/national_focus/NOX_noxus_focus.txt').read_text(encoding='utf-8-sig')
assert 'NOX_first_witness_window days = 14' in focus(f,'NOX_convene_the_trifarix')
d=Path('common/decisions/NOX_first_witness.txt').read_text(encoding='utf-8-sig')
for k in ('soldier','steward','clerk'):
 node=decision(d,'NOX_witness_'+k); assert 'NOX_first_witness_window' in node and 'NOX_first_witness_chosen' in node and 'NOX_witness_'+k+'_discount' in node
steward=decision(d,'NOX_witness_steward')
for flag in ('NOX_del_account_examined','NOX_del_inspection_active'):
 assert steward.count('NOT = { has_country_flag = '+flag+' }') == 2
clerk=decision(d,'NOX_witness_clerk')
for flag in ('NOX_rokrund_orders_checked','NOX_rokrund_orders_trusted','NOX_rokrund_orders_check_pending','NOX_granth_legacy_receipt'):
 assert clerk.count('NOT = { has_country_flag = '+flag+' }') == 2
s=Path('common/decisions/NOX_focus_decisions.txt').read_text(encoding='utf-8-sig')
assert 'cost = 30' in decision(s,'NOX_find_general_veteran') and 'NOX_officer_review_shared_wait' in decision(s,'NOX_find_general')
e=event(Path('events/NOX_baseline_rokrund.txt').read_text(encoding='utf-8-sig'),'nox_rokrund.3')
assert 'NOX_orders_check_discounted' in e and 'add_political_power = -10' in e
h=Path('common/on_actions/NOX_orders_check_interruption.txt').read_text(encoding='utf-8-sig')
assert 'add_political_power = 10' in h and 'set_country_flag = NOX_witness_clerk_discount' in h and 'add_political_power = 25' in h
print('First witness source checks pass; native timing and refund behavior untested.')
