"""Check the appointment inquiry's choices and focus guards, not native execution."""
from check_nox_baseline import read, focus, decision, block

tree = read('common/national_focus/NOX_noxus_focus.txt')
opening = focus(tree, 'NOX_the_black_rose_question')
assert 'cost = 7' in opening
assert 'set_country_flag = NOX_rose_appointment_inquiry_pending' in opening
for name in ('NOX_rose_investigate_appointment', 'NOX_rose_send_notice'):
    assert f'unlock_decision_tooltip = {name}' in opening
for name in ('NOX_purge_the_black_rose', 'NOX_bargain_with_the_black_rose'):
    item = focus(tree, name)
    assert 'cost = 7' in item
    assert 'NOT = { has_country_flag = NOX_rose_appointment_inquiry_pending }' in block(item, r'available\s*=\s*\{')

source = read('common/decisions/NOX_rose_appointment_inquiry.txt')
paid = decision(source, 'NOX_rose_investigate_appointment')
notice = decision(source, 'NOX_rose_send_notice')
for item in (paid, notice):
    assert 'has_country_flag = NOX_rose_appointment_inquiry_pending' in item
    assert 'clr_country_flag = NOX_rose_appointment_inquiry_pending' in item
assert 'cost = 20' in paid and 'add_political_power = 20' in paid
assert 'set_country_flag = NOX_rose_appointment_access_evidence' in paid
assert 'custom_effect_tooltip = NOX_rose_access_evidence_tt' in paid
assert 'cost = 0' in notice and 'set_country_flag = NOX_rose_appointment_notice_unanswered' in notice
assert 'custom_effect_tooltip = NOX_rose_unanswered_notice_tt' in notice
assert 'NOX_rose_appointment_access_evidence' not in notice
loc = read('localisation/english/NOX_rose_appointment_inquiry_l_english.yml')
for name in ('NOX_rose_investigate_appointment', 'NOX_rose_send_notice'):
    assert f'{name}:' in loc and f'{name}_desc:' in loc
assert 'NOX_rose_access_evidence_tt:' in loc and 'NOX_rose_unanswered_notice_tt:' in loc
public = focus(tree, 'NOX_expose_the_cabal')
assert 'country_event = { id = nox_rose_public_record.1 }' in public
record = read('events/NOX_rose_public_record.txt')
for name in ('NOX_rose_appointment_access_evidence', 'NOX_rose_appointment_notice_unanswered', 'nox_rose_public_record.1.unknown', 'GFX_report_event_generic_parliament'):
    assert name in record
public_loc = read('localisation/english/NOX_rose_public_record_l_english.yml')
for name in ('t', 'access', 'notice', 'unknown', 'a'):
    assert f'nox_rose_public_record.1.{name}:' in public_loc
print('Rose inquiry choices and judgment gates pass source checks; native timing is unverified.')
