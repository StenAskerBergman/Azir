from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding='utf-8-sig')

s = read('common/decisions/NIO_civilian_judgments.txt')
publish = decision(s, 'NIO_publish_civilian_judgments')
privilege = decision(s, 'NIO_keep_officers_privilege')
assert 'cost = 20' in publish and 'add_political_power = 20' in publish
assert 'fire_only_once = no' in publish and 'fire_only_once = no' in privilege
assert 'NOT = { has_country_flag = NIO_officer_privilege }' in publish
assert 'NOT = { has_country_flag = NIO_officer_judgments_public }' in privilege
assert 'army_experience = 10' in privilege
review = decision(s, 'NIO_review_officers_privilege')
for term in ('cost = 40', 'days_remove = 70', 'cancel_trigger', 'NIO_officer_review_interrupted', 'NIO_officer_review_cancel = yes', 'clr_country_flag = NIO_officer_privilege', 'set_country_flag = NIO_officer_judgments_public'):
    assert term in review
clear = read('common/scripted_effects/NIO_officer_review.txt')
assert 'add_political_power = 40 NIO_officer_review_clear = yes' in clear
assert 'clr_state_flag = NIO_officer_review_site' in clear
hooks = read('common/on_actions/NIO_officer_review.txt')
assert 'on_war = ' in hooks and 'on_state_control_changed = ' in hooks
assert 'FROM.FROM = { has_state_flag = NIO_officer_review_site }' in hooks
assert 'NOT = { has_country_flag = NIO_officer_review_site_recorded }' in hooks
t = read('common/scripted_triggers/NIO_civilian_registry.txt')
for term in ('NIO_household_registration_recorded', 'NIO_guarantee_households', 'NIO_officer_judgments_public', 'NIO_public_claims_audit', 'NIO_settlement_council'):
    assert term in t
assert 'ION =' not in t and 'NOX =' not in t
print('NIO registry and court-choice source checks pass; no foreign consent or talks are created.')
