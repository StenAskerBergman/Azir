"""Source contracts and a small state model; not native HOI4 execution."""
from pathlib import Path
from check_nox_baseline import read, block, focus, decision


def main():
    tree = read("common/national_focus/NOX_noxus_focus.txt")
    f = focus(tree, "NOX_raise_the_noxtoraa")
    assert "every_owned_state" not in f
    assert "set_country_flag = NOX_noxtoraa_hearing_open" in f
    assert "NOX_trifarix_gain_vision_5 = yes" in f
    assert "NOT = { any_owned_state = { NOX_noxtoraa_state_eligible = yes } }" in f
    assert "has_completed_focus = NOX_the_noxtoraa_over_shurima" in f
    assert "NOT = { has_country_flag = NOX_noxtoraa_frontier_revised }" in f
    assert "add_political_power = 20" in f
    triggers = read("common/scripted_triggers/NOX_noxtoraa.txt")
    for term in ("is_owned_by = ROOT", "is_fully_controlled_by = ROOT", "NOT = { is_core_of = ROOT }", "NOT = { has_state_flag = NOX_noxtoraa_compliance_paid }"):
        assert term in triggers, term
    decisions = read("common/decisions/NOX_noxtoraa_hearing.txt")
    d = decision(decisions, "NOX_noxtoraa_negotiate_local_terms")
    for term in ("cost = 25", "days_remove = 30", "state_target = yes", "target_array = owned_states", "NOT = { has_country_flag = NOX_noxtoraa_hearing_pending }", "has_state_flag = NOX_noxtoraa_hearing_target", "NOT = { has_state_flag = NOX_noxtoraa_hearing_interrupted }", "has_capitulated = no", "FROM = { NOX_noxtoraa_state_eligible = yes"):
        assert term in d, term
    remove = block(d, r"\bremove_effect\s*=\s*\{")
    accepted = block(remove, r"\b70\s*=\s*\{")
    refused = block(remove, r"\b30\s*=\s*\{")
    for term in ("set_state_flag = NOX_noxtoraa_local_agreement", "set_state_flag = NOX_noxtoraa_compliance_paid", "add_compliance = 10", "set_country_flag = NOX_noxtoraa_focus_resolved"):
        assert term in accepted, term
        assert term not in refused, term
    assert "add_political_power = 25" in block(d, r"\bcancel_effect\s*=\s*\{")
    assert "add_political_power = 25" in remove
    fallback = decision(decisions, "NOX_noxtoraa_domestic_hearing")
    assert "NOT = { has_country_flag = NOX_noxtoraa_hearing_pending }" in fallback
    assert "NOT = { has_country_flag = NOX_noxtoraa_focus_resolved }" in fallback
    assert "set_country_flag = NOX_noxtoraa_focus_resolved" in fallback
    on_action = read("common/on_actions/NOX_noxtoraa.txt")
    assert "on_state_control_changed" in on_action
    assert "FROM.FROM = { has_state_flag = NOX_noxtoraa_hearing_target }" in on_action
    assert "FROM.FROM = { set_state_flag = NOX_noxtoraa_hearing_interrupted }" in on_action
    # Model the script's guarded terminal outcomes, including an interruption
    # followed by recapture; calls after final resolution must never pay again.
    def finish(pending, resolved, eligible, interrupted, accept):
        if not pending:
            return resolved, 0, 0
        if resolved or not eligible or interrupted:
            return resolved, 0, 25
        return (True, 10, 0) if accept else (False, 0, 0)
    assert finish(True, False, True, False, True) == (True, 10, 0)
    assert finish(True, False, True, False, False) == (False, 0, 0)
    assert finish(True, False, False, False, True) == (False, 0, 25)
    assert finish(True, False, True, True, True) == (False, 0, 25)
    assert finish(True, True, True, False, True) == (True, 0, 25)
    assert finish(False, True, True, False, True) == (True, 0, 0)
    print("Noxtoraa focused source and outcome-model checks passed; native behavior untested.")


if __name__ == "__main__":
    main()
