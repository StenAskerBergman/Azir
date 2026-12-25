"""Trace the prospective Basilich appeal; no native behavior is implied."""
from check_nox_baseline import read, focus

levy = read('common/decisions/NOX_basilich_levy.txt')
appeal = read('common/decisions/NOX_basilich_appeal.txt')
effects = read('common/scripted_effects/NOX_basilich_appeal.txt')
observer = read('common/on_actions/NOX_basilich_appeal.txt')
focus_text = focus(read('common/national_focus/NOX_noxus_focus.txt'), 'NOX_basilich_shipwrights')
assert 'set_country_flag = NOX_basilich_levy_coercion_recorded' in levy
assert 'set_country_flag = { flag = NOX_basilich_appeal_delay days = 90 }' in levy
assert 'NOT = { has_country_flag = NOX_basilich_appeal_delay }' in observer
assert '202 = { is_owned_and_controlled_by = ROOT }' in observer
assert 'cost = 40' in appeal and 'cost = 50' in appeal and 'days_remove = 35' in appeal
assert 'has_country_flag = NOX_basilich_first_appeal_refused' in appeal
assert 'set_country_flag = NOX_basilich_strike' in appeal
assert 'NOX_basilich_strike_hearing_interrupted' in appeal and 'NOX_basilich_strike_hearing_interrupted' in observer
assert 'clr_country_flag = NOX_basilich_levy_coercive' in effects
assert 'clr_country_flag = NOX_basilich_levy_coercion_recorded' not in effects
assert 'NOT = { has_country_flag = NOX_basilich_strike }' in focus_text
for path in ('common/decisions/NOX_basilich_appeal.txt', 'common/on_actions/NOX_basilich_appeal.txt', 'common/scripted_effects/NOX_basilich_appeal.txt'):
    text = read(path)
    assert text.count('{') == text.count('}'), path
print('Basilich appeal source chain passes; local output penalty remains incomplete; native behavior untested.')
