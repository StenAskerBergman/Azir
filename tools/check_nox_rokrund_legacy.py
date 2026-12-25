from pathlib import Path
from check_nox_baseline import read, block, decision, event

source = read('common/decisions/NOX_baseline_rokrund.txt')
events = read('events/NOX_baseline_rokrund.txt')
loc = read('localisation/english/NOX_baseline_rokrund_l_english.yml')
for name in ('NOX_rokrund_review_the_records', 'NOX_rokrund_archive_in_exile'):
    body = decision(source, name)
    assert 'has_country_flag = NOX_granth_legacy_receipt' in body
    assert 'NOT = { has_country_flag = NOX_rokrund_case_reviewed }' in body
    assert 'set_country_flag = NOX_rokrund_orders_checked' not in body
    assert 'set_country_flag = NOX_rokrund_orders_trusted' not in body
legacy = decision(source, 'NOX_rokrund_legacy_local_hearing')
assert 'NOX_granth_legacy_receipt' in legacy
assert 'NOT = { has_country_flag = NOX_rokrund_local_resolved }' in legacy
assert '171 = { is_owned_and_controlled_by = ROOT }' in legacy
assert 'NOX_rokrund_restitution_pending' in legacy and 'NOX_rokrund_recapture_hearing_pending' in legacy
assert 'nox_rokrund.8 days = 35' in legacy
hearing = event(events, 'nox_rokrund.8')
assert 'NOX_rokrund_local_resolved' in hearing and 'NOX_rokrund_legacy_hearing_complete' in hearing
assert 'NOT = { 171 = { is_owned_and_controlled_by = ROOT } }' in hearing
for forbidden in ('NOX_rokrund_try_workshop_bonus', 'NOX_rokrund_award_site', 'add_tech_bonus', 'add_building_construction', 'NOX_rokrund_orders_checked', 'NOX_rokrund_orders_trusted'):
    assert forbidden not in hearing
for key in ('NOX_rokrund_legacy_local_hearing', 'NOX_rokrund_legacy_local_hearing_desc', 'nox_rokrund.8.t', 'nox_rokrund.8.d', 'nox_rokrund.8.held', 'nox_rokrund.8.lost', 'nox_rokrund.8.already'):
    assert f' {key}:0 ' in loc
tree = read('common/national_focus/NOX_noxus_focus.txt')
focus3 = block(tree, r'focus\s*=\s*\{\s*id\s*=\s*NOX_rokrund_saltpetre\b')
assert 'set_country_flag = NOX_rokrund_petition_redesign_started' in focus3
legacy_site = decision(source, 'NOX_rokrund_site_record_legacy')
reopen = decision(source, 'NOX_rokrund_site_reopen_petition')
for case in (legacy_site, reopen):
    for gate in ('has_completed_focus = NOX_rokrund_saltpetre', 'NOT = { has_country_flag = NOX_rokrund_petition_redesign_started }', 'NOT = { has_country_flag = NOX_rokrund_site_receipt }', 'NOT = { has_country_flag = NOX_rokrund_inspection_pending }', 'NOT = { has_country_flag = NOX_rokrund_petition_deferred }'):
        assert gate in case
assert 'set_country_flag = NOX_rokrund_site_receipt' in legacy_site
assert 'set_country_flag = NOX_rokrund_site_legacy_recorded' in legacy_site
assert 'add_building' not in legacy_site and 'add_tech_bonus' not in legacy_site
assert 'set_country_flag = NOX_rokrund_local_resolved' not in legacy_site
assert 'set_country_flag = NOX_rokrund_petition_redesign_started' in reopen
assert 'nox_rokrund.1' in reopen and 'set_country_flag = NOX_rokrund_site_receipt' not in reopen
assert 'NOX_rokrund_site_legacy_recorded' in legacy
reissue = decision(source, 'NOX_rokrund_petition_reissue')
for requirement in ('has_country_flag = NOX_rokrund_petition_redesign_started', 'NOT = { has_country_flag = NOX_rokrund_site_receipt }', 'NOT = { has_country_flag = NOX_rokrund_inspection_pending }', 'NOT = { has_country_flag = NOX_rokrund_petition_deferred }', 'NOT = { has_country_flag = NOX_rokrund_petition_reissue_wait }', 'flag = NOX_rokrund_petition_reissue_wait days = 45', 'nox_rokrund.1'):
    assert requirement in reissue
assert 'fire_only_once = no' in reissue and 'add_building' not in reissue and 'add_tech_bonus' not in reissue
assert ' NOX_rokrund_petition_reissue:0 ' in loc and ' NOX_rokrund_petition_reissue_desc:0 ' in loc
petition = event(events, 'nox_rokrund.1')
for name in ('inspect', 'requisition', 'defer', 'displaced'):
    option = block(petition, r'option\s*=\s*\{\s*name\s*=\s*nox_rokrund\.1\.' + name)
    assert 'NOT = { has_country_flag = NOX_rokrund_site_receipt }' in option
    assert 'NOT = { has_country_flag = NOX_rokrund_inspection_pending }' in option
    assert 'NOT = { has_country_flag = NOX_rokrund_petition_deferred }' in option
defer = block(petition, r'option\s*=\s*\{\s*name\s*=\s*nox_rokrund\.1\.defer')
assert 'set_country_flag = NOX_rokrund_petition_redesign_started' in defer
assert 'flag = NOX_rokrund_petition_deferred days = 35' in petition
migration = read('common/on_actions/NOX_rokrund_petition_migration.txt')
assert 'on_daily_NOX' in migration and 'has_country_flag = NOX_rokrund_petition_deferred' in migration
assert 'NOT = { has_country_flag = NOX_rokrund_petition_redesign_started }' in migration
assert 'set_country_flag = NOX_rokrund_petition_redesign_started' in migration
assert 'NOX_rokrund_site_receipt' not in migration and 'add_building' not in migration and 'add_tech_bonus' not in migration
assert 'nox_rokrund.1 days = 36' in petition
assert 'nox_rokrund.1.already' in petition
orders_reissue = decision(source, 'NOX_rokrund_reissue_orders_inquiry')
for requirement in ('has_completed_focus = NOX_break_the_black_powder_plot', 'has_country_flag = NOX_rokrund_redesign_started', 'has_country_flag = NOX_granth_migration_reviewed', 'NOT = { has_country_flag = NOX_granth_migration_pending }', 'NOT = { has_country_flag = NOX_granth_legacy_receipt }', 'NOT = { has_country_flag = NOX_rokrund_orders_checked }', 'NOT = { has_country_flag = NOX_rokrund_orders_trusted }', 'NOT = { has_country_flag = NOX_rokrund_orders_check_pending }', 'NOT = { has_country_flag = NOX_rokrund_orders_reissue_wait }', 'flag = NOX_rokrund_orders_reissue_wait days = 45', 'nox_rokrund.3'):
    assert requirement in orders_reissue
assert 'fire_only_once = no' in orders_reissue and 'army_experience' not in orders_reissue and 'add_political_power' not in orders_reissue
orders = event(events, 'nox_rokrund.3')
for name in ('check', 'trust'):
    option = block(orders, r'option\s*=\s*\{\s*name\s*=\s*nox_rokrund\.3\.' + name)
    for flag in ('NOX_rokrund_orders_checked', 'NOX_rokrund_orders_trusted', 'NOX_rokrund_orders_check_pending', 'NOX_granth_legacy_receipt', 'NOX_granth_migration_pending'):
        assert f'NOT = {{ has_country_flag = {flag} }}' in option
assert 'nox_rokrund.3.already' in orders
assert ' NOX_rokrund_reissue_orders_inquiry:0 ' in loc and ' NOX_rokrund_reissue_orders_inquiry_desc:0 ' in loc
inspection = event(events, 'nox_rokrund.2')
for name in ('held', 'lost'):
    option = block(inspection, r'option\s*=\s*\{\s*name\s*=\s*nox_rokrund\.2\.' + name)
    assert 'flag = NOX_rokrund_inspection_pending days > 34' in option
    assert 'NOT = { has_country_flag = NOX_rokrund_site_receipt }' in option
    assert 'clr_country_flag = NOX_rokrund_inspection_pending' in option
assert 'nox_rokrund.2.already' in inspection
for name in ('NOX_rokrund_review_the_records', 'NOX_rokrund_archive_in_exile', 'NOX_rokrund_legacy_local_hearing'):
    assert 'has_country_flag = NOX_granth_migration_reviewed' in decision(source, name)
for key in ('NOX_rokrund_site_record_legacy', 'NOX_rokrund_site_record_legacy_desc', 'NOX_rokrund_site_reopen_petition', 'NOX_rokrund_site_reopen_petition_desc', 'nox_rokrund.1.already', 'nox_rokrund.2.already'):
    assert f' {key}:0 ' in loc
for text in (source, events):
    assert text.count('{') == text.count('}')
print('PASS: Rokrund legacy record and local hearing source checks')
