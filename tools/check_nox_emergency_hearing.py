"""Emergency source checks, not native execution."""
from check_nox_baseline import read, block, decision, event, focus


def main():
    tree = read("common/national_focus/NOX_noxus_focus.txt")
    entry = focus(tree, "NOX_baseline_hands_commission")
    assert "NOX_emergency_reservation_valid = yes" in entry
    assert "has_completed_focus = NOX_the_hand_of_noxus" in entry
    assert "NOX_emergency_complete_commission = yes" in entry
    assert "cancel_if_invalid = yes" in entry
    tr = read("common/scripted_triggers/NOX_emergency_hearing.txt")
    serving = block(tr, r"^NOX_emergency_darius_serving\s*=\s*\{")
    assert "has_character = darius" in serving and "any_army_leader = { is_character = darius }" in serving
    context = block(tr, r"^NOX_emergency_context_valid\s*=\s*\{")
    for term in ("has_capitulated = no", "capital_scope = { is_controlled_by = ROOT }", "NOX_emergency_darius_serving = yes", "character = swainn", "NOX_baseline_emergency_crisis = yes", "NOX_baseline_sealed_cabinet", "NOX_baseline_provincial_charter", "NOX_publish_the_dissents", "NOX_baseline_commission_was_approved", "NOX_hear_the_dissent", "NOX_the_hand_of_noxus", "NOX_baseline_hands_commission"):
        assert term in context, term
    assert "NOT = { has_country_leader = { character = darius ruling_only = no } }" in context
    valid = block(tr, r"^NOX_emergency_reservation_valid\s*=\s*\{")
    for term in ("NOX_emergency_approval_reserved", "NOX_emergency_approval_window", "NOX_emergency_context_valid = yes"):
        assert term in valid
    ds = read("common/decisions/NOX_emergency_hearing.txt")
    hearing = decision(ds, "NOX_emergency_begin_hearing")
    assert "days_remove = 21" in hearing
    assert "NOT = { NOX_emergency_context_valid = yes }" in hearing
    assert "NOX_emergency_close_hearing = yes" in hearing and "NOX_emergency_hearing_ready" in hearing
    review = decision(ds, "NOX_emergency_independent_review")
    assert "cost = 15" in review and "NOT = { has_country_flag = NOX_emergency_review_paid }" in review
    assert "NOX_emergency_record_vote = yes" in decision(ds, "NOX_emergency_call_vote")
    assert "NOX_emergency_close_hearing = yes" in decision(ds, "NOX_emergency_withdraw_approval")
    retry = decision(read("common/decisions/NOX_baseline_votes.txt"), "NOX_reconsider_emergency_commission")
    assert "NOX_hear_the_dissent" in retry and "NOX_emergency_context_valid = yes" in retry
    eff = read("common/scripted_effects/NOX_emergency_hearing.txt")
    closing = block(eff, r"^NOX_emergency_close_hearing\s*=\s*\{")
    assert "has_country_flag = NOX_emergency_review_paid" in closing
    assert "add_political_power = 15" in closing and "clr_country_flag = NOX_emergency_review_paid" in closing
    for flag in ("NOX_emergency_approval_reserved", "NOX_emergency_approval_window"):
        assert "clr_country_flag = " + flag in closing
    assert "NOX_emergency_hearing_cooldown days = 14" in closing
    vote = block(eff, r"^NOX_emergency_record_vote\s*=\s*\{")
    assert "random_list" not in vote and "add_timed_idea" not in vote
    for term in ("NOX_emergency_darius_serving = yes", "NOX_baseline_emergency_crisis = yes", "character = swainn", "has_country_flag = NOX_emergency_review_paid", "has_country_flag = NOX_emergency_might_yes", "has_country_flag = NOX_emergency_vision_yes", "has_country_flag = NOX_emergency_guile_yes", "NOX_emergency_context_valid = yes", "NOX_emergency_approval_window days = 60", "has_completed_focus = NOX_baseline_hands_commission", "NOX_emergency_complete_commission = yes"):
        assert term in vote, term
    completed = block(eff, r"^NOX_emergency_complete_commission\s*=\s*\{")
    for term in ("NOX_emergency_reservation_valid = yes", "set_country_flag = NOX_baseline_commission_was_approved", "NOX_emergency_independent_review_active", "idea = NOX_baseline_emergency_council days = 180", "NOX_emergency_close_hearing = yes"):
        assert term in completed, term
    for term in ("NOX_emergency_chair_active", "NOX_emergency_chair_deadline days = 180", "add_country_leader_role", "character = darius", "deactivate_advisor = swainn", "NOX_emergency_swain_chief_receipt"):
        assert term in completed, term
    caretaker = read("common/scripted_effects/NOX_emergency_caretaker.txt")
    restore = block(caretaker, r"^NOX_emergency_restore_civilian\s*=\s*\{")
    for term in ("has_country_flag = NOX_emergency_chair_active", "character = darius ruling_only = yes", "NOX_trifarix_council_governs = yes", "NOX_emergency_swain_available = yes", "character = swainn ideology = noxianTrifarix", "NOX_acting_secretariat", "NOX_emergency_swain_chief_receipt", "NOT = { any_character = { is_army_chief = yes } }", "remove_country_leader_role"):
        assert term in restore, term
    # Role removal occurs only inside the recorded-current-chair transition, never on a legacy call or outside replacement.
    transition = block(restore, r"\bif\s*=\s*\{")
    assert "has_country_flag = NOX_emergency_chair_active has_country_leader = { character = darius ruling_only = yes }" in transition
    assert "remove_country_leader_role = { character = darius ideology = noxianTrifarix }" in transition
    assert restore.count("remove_country_leader_role =") == 1
    assert "retire_character" not in caretaker and "kill_country_leader" not in caretaker
    assert "available = { NOT = { has_country_flag = NOX_emergency_chair_active }" in read("common/characters/NOX_restored_swain.txt")
    for key in ("NOX_baseline_legion_accounts", "NOX_baseline_war_contract_review", "NOX_baseline_soldiers_leave", "NOX_baseline_return_authority"):
        section = focus(tree, key)
        assert "NOX_emergency_commission_serving = yes" in section
        assert "has_country_flag = NOX_emergency_civilian_restored" in section
        if key == "NOX_baseline_return_authority":
            assert "NOX_protectorate_governs = yes" in section
    assert "NOX_emergency_restore_civilian = yes" in focus(tree, "NOX_baseline_return_authority")
    cleanup = block(read("common/scripted_effects/NOX_baseline_votes.txt"), r"^NOX_baseline_cleanup_government\s*=\s*\{")
    for guarded in ("has_country_flag = NOX_emergency_chair_active has_country_leader = { character = darius ruling_only = yes } NOX_trifarix_council_governs = yes", "has_country_flag = NOX_emergency_secretariat_active has_country_leader = { character = NOX_acting_secretariat ruling_only = yes } NOX_trifarix_council_governs = yes"):
        assert guarded in cleanup, guarded
    assert "set_country_flag = NOX_emergency_secretariat_active" in restore
    duty = focus(tree, "NOX_baseline_duty_after_crisis")
    assert "has_country_flag = NOX_emergency_secretariat_active has_country_leader = { character = NOX_acting_secretariat ruling_only = yes }" in duty
    reinstatement = decision(ds, "NOX_emergency_reinstate_swain_chief")
    for term in ("NOX_emergency_swain_chief_receipt", "NOX_emergency_civilian_restored", "character = swainn ruling_only = yes", "NOT = { any_character = { is_army_chief = yes } }", "activate_advisor = swainn"):
        assert term in reinstatement, term
    estates = event(read("events/NOX_baseline_estates.txt"), "nox_estates_baseline.1")
    assert "NOX_emergency_independent_review_active" in estates and "NOX_baseline_emergency_council" in estates
    assert "NOT = { has_country_flag = NOX_baseline_estates_resolved }" in estates
    on_action = read("common/on_actions/NOX_emergency_hearing.txt")
    for term in ("NOX_emergency_legacy_observed", "NOX_emergency_civilian_restored", "NOT = { has_country_flag = NOX_emergency_chair_active }", "NOX_emergency_hearing_ready", "NOX_emergency_approval_reserved", "NOX_emergency_approval_window", "NOX_emergency_context_valid = yes", "NOX_emergency_close_hearing = yes"):
        assert term in on_action
    print("Emergency source checks passed; native behavior untested.")


if __name__ == "__main__":
    main()
