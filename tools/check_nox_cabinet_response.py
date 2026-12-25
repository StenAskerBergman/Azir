from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

s = read('common/decisions/NOX_cabinet_preparation.txt')
for name in ('NOX_cabinet_swain_accept_terms', 'NOX_cabinet_swain_reject_terms', 'NOX_cabinet_confirm_contested_majority'):
    d = decision(s, name)
    for requirement in ('NOX_cabinet_swain_hearing_recorded', 'NOX_cabinet_might_signature_valid = yes', 'NOX_cabinet_guile_signature_valid = yes', 'NOX_cabinet_collector_post_valid = yes'):
        assert d.count(requirement) >= 2
    assert 'promote_character' not in d and 'retire_character' not in d and 'remove_unit_leader_role' not in d
assert 'NOX_cabinet_swain_accepted_terms' in decision(s, 'NOX_cabinet_swain_accept_terms')
assert 'NOX_cabinet_swain_challenge_recorded' in decision(s, 'NOX_cabinet_swain_reject_terms')
assert 'NOX_cabinet_contested_majority_confirmed' in decision(s, 'NOX_cabinet_confirm_contested_majority')
close = read('common/scripted_effects/NOX_cabinet_preparation.txt')
for flag in ('NOX_cabinet_swain_response_recorded', 'NOX_cabinet_swain_accepted_terms', 'NOX_cabinet_contested_majority_confirmed'):
    assert 'clr_country_flag = ' + flag in close
print('Cabinet hearing response source checks pass; docket remains disabled and no government is transferred.')
