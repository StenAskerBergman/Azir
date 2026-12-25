"""Static source coverage for the post-handover coastal restitution route."""
from check_nox_baseline import read

transfer = read('common/scripted_effects/NIO_registry_transfer.txt')
assert 'NIO = { NIO_civilian_registry_admissible = yes } } set_country_flag = ION_nio_admitted_registry_received' in transfer
context = read('common/scripted_triggers/ION_port_restitution.txt')
for state in (68, 69, 70):
    assert f'{state} = {{ is_owned_and_controlled_by = ION }}' in context
decision = read('common/decisions/ION_port_restitution.txt')
for term in ('cost = 20', 'days_remove = 35', 'add_stability = 0.03', 'ION_coastal_restitution_completed', 'ION_coastal_restitution_interrupted', 'add_political_power = 20'):
    assert term in decision
assert 'on_state_control_changed' in read('common/on_actions/ION_port_restitution.txt')
assert 'save_global_event_target_as = ION_coastal_restitution_capital' in decision
assert decision.count('capital_scope = { has_state_flag = ION_coastal_restitution_capital_site }') == 2
assert 'has_state_flag = ION_coastal_restitution_capital_site' in read('common/on_actions/ION_port_restitution.txt')
assert 'clear_global_event_target = ION_coastal_restitution_capital' in read('common/scripted_effects/ION_port_restitution.txt')
print('Coastal restitution source checks pass; engine timing and control callbacks remain unverified.')
