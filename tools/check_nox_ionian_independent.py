"""Independent commission's source contract; engine behavior remains untested."""
from check_nox_baseline import read, decision
d = read('common/decisions/NOX_ionian_independent.txt')
t = read('common/scripted_triggers/NOX_ionian_independent.txt')
e = read('common/scripted_effects/NOX_ionian_independent.txt')
a = decision(d, 'NOX_ionian_approve_independent')
s = decision(d, 'NOX_ionian_dispatch_independent')
assert 'NOX_ionian_independent_vote_valid = yes' in t
assert 'has_equipment = { convoy > 59 }' in t
assert 'flag = NOX_ionian_independent_preparing days = 35' in a
assert 'flag = NOX_ionian_independent_window days = 70' in a
assert 'create_wargoal' not in a and 'NIO_charter_war_refused' in a
assert 'flag = NOX_ionian_independent_dispatch_window days = 30' in s
assert 'NOX_ionian_expedition_wargoal' in s
assert 'remove_wargoal = { type = NOX_ionian_expedition_wargoal target = ION }' in e
for body in (d,t,e): assert body.count('{') == body.count('}')
print('Independent expedition source contract passes; native timing and resource semantics unverified.')
