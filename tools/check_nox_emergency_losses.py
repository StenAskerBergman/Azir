"""Check commission hearing and payroll source guards; not native execution."""
from check_nox_baseline import read, decision, block

triggers = read('common/scripted_triggers/NOX_emergency_losses.txt')
chair = block(triggers, r'NOX_emergency_managed_chair_serving\s*=\s*\{')
for term in ('NOX_baseline_commission_was_approved', 'NOX_emergency_chair_active', 'NOX_emergency_chair_deadline', 'NOX_baseline_emergency_council', 'character = darius ruling_only = yes'):
    assert term in chair
pay = block(triggers, r'NOX_emergency_managed_payroll_authority\s*=\s*\{')
for term in ('NOX_baseline_commission_was_approved', 'NOX_emergency_civilian_restored', 'NOX_acting_secretariat', 'swainn'):
    assert term in pay
src = read('common/decisions/NOX_emergency_losses.txt')
hearing = decision(src, 'NOX_emergency_public_loss_hearing')
for term in ('cost = 15', 'days_remove = 14', 'cancel_trigger', 'cancel_effect', 'remove_effect', 'NOX_emergency_losses_heard'):
    assert term in hearing
assert hearing.count('add_political_power = 15') == 3
payroll = decision(src, 'NOX_emergency_pay_home_garrison')
for term in ('cost = 35', 'NOX_emergency_managed_payroll_authority', 'NOX_emergency_home_payroll_paid', 'add_political_power = 35'):
    assert term in payroll
loc = read('localisation/english/NOX_emergency_losses_l_english.yml')
for name in ('NOX_emergency_public_loss_hearing', 'NOX_emergency_pay_home_garrison'):
    assert f'{name}:' in loc and f'{name}_desc:' in loc
print('Emergency loss hearing and managed payroll pass source checks; native timing is unverified.')
