from pathlib import Path
from itertools import product
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

triggers = read('common/scripted_triggers/NOX_charter_contributors.txt')
for key in ('NOX_charter_service_171', 'NOX_charter_service_202', 'NOX_charter_del_ore_honored', 'NOX_rokrund_local_coercive'):
    assert key in triggers
for a, b, c in product((False, True), repeat=3):
    assert ((a and b) or (a and c) or (b and c)) == (sum((a, b, c)) >= 2)
ending = decision(read('common/decisions/NOX_charter_contributors.txt'), 'NOX_contributors_ending')
for term in ('NOX_charter_chamber_governs = yes', 'has_completed_focus = NOX_focus_on_unity', 'has_country_flag = NOX_charter_payroll_paid', 'NOX_charter_two_districts_honored = yes', 'has_idea = noxianStrength'):
    assert ending.count(term) == 2
assert 'swap_ideas = { remove_idea = noxianStrength add_idea = NOX_government_of_contributors }' in ending
daily = read('common/on_actions/NOX_delverhold_terms.txt')
assert daily.index('clr_country_flag = NOX_charter_del_ore_observing clr_country_flag = NOX_charter_del_ore_maturity') < daily.index('set_country_flag = NOX_charter_del_ore_honored')
assert 'NOT = { has_country_flag = NOX_del_ore_pact } has_country_flag = NOX_charter_del_ore_maturity' in daily
assert 'NOT = { has_country_flag = NOX_del_ore_pact } NOT = { has_country_flag = NOX_charter_del_ore_maturity } NOX_del_terms_participants_valid = yes' in daily
terms = read('common/decisions/NOX_delverhold_terms.txt')
assert 'flag = NOX_charter_del_ore_maturity days = 365' in terms and 'flag = NOX_del_ore_pact days = 365' in terms
assert 'set_country_flag = NOX_charter_del_ore_maturity_started' in terms
assert 'NOT = { has_country_flag = NOX_charter_del_ore_maturity_started }' in daily
assert 'has_country_flag = NOX_charter_del_ore_observing has_country_flag = NOX_charter_del_ore_maturity_started' in daily
print('Contributor ending source checks pass; pact timing and native behavior untested.')
