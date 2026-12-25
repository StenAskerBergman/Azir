from pathlib import Path
from check_nox_baseline import focus, decision

def read(path):
    return Path(path).read_text(encoding="utf-8-sig")

tree = read('common/national_focus/NIO_politics.txt')
node = focus(tree, 'NIO_campaign_manifest')
assert node.count('NIO_campaign_manifest_authority = yes') == 2
for term in ('cancel_if_invalid = yes', 'focus = NIO_petition_for_renewed_campaign', 'amount = 150', 'army_experience = 10'):
    assert term in node
command = focus(tree, 'NIO_assemble_expeditionary_command')
assert command.count('NIO_campaign_manifest_authority = yes') == 2
assert command.count('has_country_flag = NIO_manifest_managed_approval') == 2
assert 'NIO_imperial_campaign_authorized' not in command
trigger = read('common/scripted_triggers/NIO_campaign_manifest.txt')
for term in ('NIO_charter_war_pending', 'NIO_charter_war_eligible = yes', 'NIO_manifest_managed_approval', 'has_wargoal_against = ION', 'NIO_charter_war_refused'):
    assert term in trigger
assert 'NIO_imperial_campaign_authorized' not in trigger
for actor in ('swain', 'chamber', 'secretariat'):
    assert f'NIO_manifest_{actor}_approval' in trigger
assert 'has_country_flag = NIO_manifest_darius_approval' not in trigger
for path in ('common/scripted_triggers/ION_frontier_settlement.txt', 'common/scripted_triggers/NIO_campaign_manifest.txt'):
    guard = read(path)
    assert 'NOT = { has_country_flag = NOX_emergency_chair_active }' in guard
    assert 'NOT = { has_idea = NOX_baseline_emergency_council }' in guard
decisions = read('common/decisions/ION_frontier_settlement.txt')
submit = decision(decisions, 'NIO_charter_submit_war')
assert 'NIO_charter_war_ever_refused clr_country_flag = NIO_charter_war_refused' in submit
assert submit.index('NIO_charter_war_eligible = yes') < submit.index('NIO_charter_war_ever_refused')
invite = decision(decisions, 'NIO_coast_take_up_the_territorial_invitation')
assert invite.count('NOT = { NIO_campaign_manifest_authority = yes }') == 2
assert 'NIO_imperial_campaign_authorized' not in invite
approve = decision(decisions, 'NOX_charter_approve_war')
refuse = decision(decisions, 'NOX_charter_refuse_war')
assert approve.index('create_wargoal') < approve.index('set_country_flag = NIO_manifest_managed_approval')
assert 'set_country_flag = NIO_manifest_darius_approval' not in approve
assert 'NOX = { has_wargoal_against = ION ' in approve
assert 'NOX_emergency_secretariat_active NOX_trifarix_council_governs = yes NOX_trifarix_mechanic_active = yes has_country_leader = { character = NOX_acting_secretariat ruling_only = yes }' in approve
assert 'clr_country_flag = NIO_manifest_managed_approval' in refuse
hooks = read('common/on_actions/NIO_campaign_manifest.txt')
assert 'NOT = { NIO_campaign_manifest_authority = yes }' in hooks
assert 'clr_country_flag = NIO_manifest_managed_approval' in hooks
assert 'remove_wargoal' not in hooks and 'remove_wargoal' not in trigger
print('NIO campaign manifest source checks pass; goal identity and timing require native verification.')
