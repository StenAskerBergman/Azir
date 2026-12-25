from pathlib import Path
D=Path('common/decisions/NIO_household_registration.txt').read_text(encoding='utf-8')
E=Path('common/scripted_effects/NIO_household_registration.txt').read_text(encoding='utf-8')
O=Path('common/on_actions/NIO_household_registration.txt').read_text(encoding='utf-8')
L=Path('localisation/english/NIO_household_registration_l_english.yml').read_text(encoding='utf-8-sig')
for x in ['cost = 25','days_remove = 35','has_war = no','has_capitulated = no','has_completed_focus = NIO_audit_the_settlements','NOT = { has_completed_focus = NIO_guarantee_households }','NIO_household_registration_recorded','NIO_household_registration_interrupted','has_state_flag = NIO_household_registration_site','NIO_household_registration_cancel = yes']:
 assert x in D, x
for x in ['has_country_flag = NIO_household_registration_active','add_political_power = 25','clr_country_flag = NIO_household_registration_active','clear_global_event_target = NIO_household_registration_capital']:
 assert x in E, x
assert 'on_war = ' in O and 'on_state_control_changed = ' in O
assert 'NIO_register_households_desc:' in L
print('NIO household registration source guards and interruption hooks pass; native timing untested.')
