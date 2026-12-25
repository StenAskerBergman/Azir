from pathlib import Path
ideas=Path('common/ideas/NIO_port_ledger.txt').read_text()
effects=Path('common/scripted_effects/NIO_port_ledger.txt').read_text()
hook=Path('common/on_actions/NIO_port_ledger.txt').read_text()
trig=Path('common/scripted_triggers/NIO_port_ledger.txt').read_text()
frag=Path('common/national_focus/NIO_politics.txt').read_text(encoding='utf-8-sig')
for tier in ('1','2','3'):
 assert 'NIO_port_ledger_'+tier in ideas and 'remove_ideas = NIO_port_ledger_'+tier in hook
for state in ('68','69','70'): assert state+' = { is_owned_and_controlled_by = NIO }' in trig
for token in ('has_country_flag = NIO_port_ledger_third_queued','clr_country_flag = NIO_port_ledger_third_queued','add_ideas = NIO_port_ledger_3','remove_ideas = NIO_port_ledger_2'):
 assert token in effects
for focus in ('NIO_port_accounts','NIO_storm_reserve','NIO_civilian_cargo','NIO_rotation_lists'): assert 'id = '+focus in frag
assert 'focus = NIO_repair_quays' in frag
from check_nox_baseline import focus
for key in ('NIO_port_accounts', 'NIO_storm_reserve'):
 f=focus(frag,key)
 assert 'available = { NIO_port_ledger_has_port = yes }' in f
 assert 'cancel_if_invalid = yes' in f
print('NIO ledger source checks pass; integrated source only, native timing untested.')
