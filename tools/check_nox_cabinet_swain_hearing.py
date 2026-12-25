from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

hearing = decision(read('common/decisions/NOX_cabinet_preparation.txt'), 'NOX_cabinet_hear_swain_terms')
for term in ('cost = 35', 'days_remove = 21', 'NOX_cabinet_preparation_approved', 'NOX_cabinet_might_signature_valid = yes', 'NOX_cabinet_guile_signature_valid = yes', 'NOX_cabinet_swain_hearing_recorded', 'add_political_power = 35'):
    assert term in hearing
for forbidden in ('retire_character', 'remove_unit_leader_role', 'promote_character'):
    assert forbidden not in hearing
assert 'clr_country_flag = NOX_cabinet_swain_hearing_recorded' in read('common/scripted_effects/NOX_cabinet_preparation.txt')
choices = read('common/decisions/NOX_cabinet_preparation.txt')
for name, flag, other in [('NOX_cabinet_offer_swain_retirement', 'NOX_cabinet_swain_terms_offered', 'NOX_cabinet_swain_challenge_recorded'), ('NOX_cabinet_record_swain_challenge', 'NOX_cabinet_swain_challenge_recorded', 'NOX_cabinet_swain_terms_offered')]:
    choice = decision(choices, name)
    assert f'NOT = {{ has_country_flag = {other} }}' in choice
    assert f'set_country_flag = {flag}' in choice
    assert f'has_country_flag = {flag}' in hearing
    assert f'clr_country_flag = {flag}' in read('common/scripted_effects/NOX_cabinet_preparation.txt')
    assert 'NOX_cabinet_might_signature_valid = yes' in choice
print('Cabinet Swain hearing source checks pass; still disabled and not a government transfer.')
