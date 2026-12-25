"""Check public-account cases and preserve independent coercion records."""
from check_nox_baseline import read, focus, decision, block

tree = read('common/national_focus/NOX_noxus_focus.txt')
opening = focus(tree, 'NOX_inspect_provincial_accounts')
assert 'set_country_flag = NOX_public_accounts_pending' in opening
assert 'add_political_power = 25' not in opening
assert 'NOT = { has_country_flag = NOX_public_accounts_pending }' in focus(tree, 'NOX_the_right_to_appeal')
triggers = read('common/scripted_triggers/NOX_public_accounts.txt')
assert 'NOX_rokrund_requisition_recorded' in triggers and 'NOX_rokrund_local_resolved' in triggers
assert 'NOX_basilich_levy_coercive' in triggers and 'NOX_baseline_estates_coercion' in triggers
clean = block(triggers, r'NOX_public_accounts_no_case\s*=\s*\{')
for case in ('rokrund', 'basilich', 'estates'):
    assert f'NOT = {{ NOX_public_accounts_{case}_open = yes }}' in clean
source = read('common/decisions/NOX_public_accounts.txt')
loc = read('localisation/english/NOX_public_accounts_l_english.yml')
for case in ('rokrund', 'basilich', 'estates', 'clean'):
    name = f'NOX_public_accounts_{case}'
    option = decision(source, name)
    assert f'unlock_decision_tooltip = {name}' in opening
    assert 'cost = 25' in option and 'add_political_power = 25' in option
    assert 'fire_only_once = no' in option
    assert 'NOX_public_accounts_authority = yes' in option
    assert 'clr_country_flag = NOX_public_accounts_pending' in option
    assert 'set_country_flag = NOX_public_accounts_disposed' in option
    assert f'set_country_flag = {name}_disposed' in option
    assert 'add_stability = 0.03' in option
    assert f'{name}:' in loc and f'{name}_desc:' in loc
    for protected in ('NOX_rokrund_local_coercive', 'NOX_baseline_estates_coercion', 'NOX_basilich_levy_coercive', 'NOX_rokrund_local_resolved'):
        assert f'clr_country_flag = {protected}' not in option
print('Public-account choices, case gates and protected records pass source checks; native timing is unverified.')
