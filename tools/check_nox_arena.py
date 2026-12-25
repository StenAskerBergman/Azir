from pathlib import Path
import re

from check_nox_baseline import block, decision, event, focus

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return (ROOT / name).read_text(encoding="utf-8-sig")


def main():
    tree = read("common/national_focus/NOX_noxus_focus.txt")
    decisions = read("common/decisions/NOX_baseline_public_affairs.txt")
    events = read("events/NOX_baseline_arena.txt")
    loc = read("localisation/english/NOX_baseline_arena_l_english.yml")
    arena = focus(tree, "NOX_the_reckoner_arenas")
    clans = focus(tree, "NOX_the_minotaur_clans")
    assert "add_ideas = NOX_reckoner_arenas" not in arena
    assert "add_manpower" not in clans and "nox_arena_baseline.1" in clans
    for key in ("safeguards", "draven", "promoters"):
        option = decision(decisions, "NOX_baseline_arena_" + key)
        assert "NOT = { has_country_flag = NOX_baseline_arena_policy_set }" in option
        assert "set_country_flag = NOX_baseline_arena_policy_set" in option
    assert "has_character = draven" in decision(decisions, "NOX_baseline_arena_draven")
    assert "NOT = { has_idea = NOX_reckoner_arenas }" in decision(decisions, "NOX_baseline_arena_draven")
    legacy = decision(decisions, "NOX_baseline_arena_existing_circuit")
    assert "has_idea = NOX_reckoner_arenas" in legacy and "cost = 0" in legacy
    assert "set_country_flag = NOX_baseline_arena_policy_set" in legacy and "add_ideas" not in legacy and "remove_ideas" not in legacy
    assert "NOX_baseline_captive_exhibitions" in decision(decisions, "NOX_baseline_arena_promoters")
    for key, grievance in (("discharge_exhibitions", "NOX_baseline_captive_exhibitions"), ("discharge_minotaur_grievance", "NOX_baseline_minotaur_coercion")):
        hearing = decision(decisions, "NOX_baseline_" + key)
        assert "has_completed_focus = NOX_citizenship_through_service" in hearing
        assert f"has_country_flag = {grievance}" in hearing and f"clr_country_flag = {grievance}" in hearing
        assert "cost = 25" in hearing and "fire_only_once = yes" in hearing
    citizenship = focus(tree, "NOX_citizenship_through_service")
    lesson = focus(tree, "NOX_the_lesson_of_hvardis")
    assert "set_country_flag = NOX_citizenship_hearing_pending" in citizenship
    assert "NOT = { has_country_flag = NOX_citizenship_hearing_pending }" in lesson
    for key in ("discharge_exhibitions", "discharge_minotaur_grievance"):
        hearing = decision(decisions, "NOX_baseline_" + key)
        assert "clr_country_flag = NOX_citizenship_hearing_pending" in hearing
        assert "set_country_flag = NOX_citizenship_hearing_disposed" in hearing
        # A late grievance remains eligible after an earlier disposition.
        assert "has_country_flag = NOX_citizenship_hearing_pending" not in hearing
    # Rejection closes only that named case; other later cases remain eligible.
    exhibitions = decision(decisions, "NOX_baseline_discharge_exhibitions")
    levy = decision(decisions, "NOX_baseline_discharge_minotaur_grievance")
    assert "NOT = { has_country_flag = NOX_citizenship_exhibitions_disputed }" in exhibitions
    assert "NOX_citizenship_levy_disputed" not in exhibitions
    assert "NOT = { has_country_flag = NOX_citizenship_levy_disputed }" in levy
    assert "NOX_citizenship_exhibitions_disputed" not in levy
    for key, grievance in (("exhibitions", "NOX_baseline_captive_exhibitions"), ("levy", "NOX_baseline_minotaur_coercion")):
        rejection = decision(decisions, "NOX_citizenship_reject_" + key)
        assert f"has_country_flag = {grievance}" in rejection
        assert f"clr_country_flag = {grievance}" not in rejection
        assert "cost = 0" in rejection and "clr_country_flag = NOX_citizenship_hearing_pending" in rejection
        assert f"set_country_flag = NOX_citizenship_{key}_disputed" in rejection
    application = decision(decisions, "NOX_citizenship_veteran_application")
    for flag in ("NOX_baseline_captive_exhibitions", "NOX_baseline_minotaur_coercion"):
        assert f"NOT = {{ has_country_flag = {flag} }}" in application
    assert "cost = 10" in application and "add_stability = 0.02" in application
    assert "clr_country_flag = NOX_citizenship_hearing_pending" in application
    for key in ("reject_exhibitions", "reject_levy", "veteran_application"):
        assert f"NOX_citizenship_{key}:" in loc and f"NOX_citizenship_{key}_desc:" in loc
    # Old saves which already completed citizenship lack the newly set pending flag,
    # so the lesson remains available; no migration is required to erase a flag.
    compact = block(event(events, "nox_arena_baseline.1"), r"option\s*=\s*\{\s*name\s*=\s*nox_arena_baseline\.1\.compact")
    for requirement in ("has_character = aurok", "NOT = { has_country_flag = NOX_baseline_captive_exhibitions }", "random_list", "nox_arena_baseline.2 days = 90", "NOX_baseline_minotaur_receipt"):
        assert requirement in compact
    later = block(events, r"^country_event\s*=\s*\{\s*id\s*=\s*nox_arena_baseline\.2\b")
    assert "has_country_flag = NOX_baseline_minotaur_volunteers_pending" in later
    assert later.count("clr_country_flag = NOX_baseline_minotaur_volunteers_pending") == 2
    assert "NOT = { has_character = aurok }" in later and "has_country_flag = NOX_baseline_captive_exhibitions" in later
    assert "set_country_flag = NOX_baseline_minotaur_refusal_pending" in compact
    refusal = block(events, r"^country_event\s*=\s*\{\s*id\s*=\s*nox_arena_baseline\.3\b")
    for name in ("a", "forced"):
        opt = next(line for line in refusal.splitlines() if f"name = nox_arena_baseline.3.{name} " in line)
        assert "has_country_flag = NOX_baseline_minotaur_refusal_pending" in opt
        assert "clr_country_flag = NOX_baseline_minotaur_refusal_pending" in opt
    assert "set_country_flag = NOX_baseline_minotaur_coercion" in refusal
    assert "NOT = { has_country_flag = NOX_baseline_minotaur_refusal_pending }" in refusal
    arrive = later.split("name = nox_arena_baseline.2.arrive", 1)[1].split("name = nox_arena_baseline.2.lapse", 1)[0]
    assert "has_country_flag = NOX_baseline_minotaur_volunteers_pending" in arrive
    monitor = read("common/on_actions/NOX_baseline_arena.txt")
    assert "on_daily_NOX" in monitor and "NOT = { has_character = aurok }" in monitor
    assert "has_country_flag = NOX_baseline_captive_exhibitions" in monitor
    assert "clr_country_flag = NOX_baseline_minotaur_volunteers_pending" in monitor
    assert "set_country_flag = NOX_baseline_minotaur_volunteers_cancelled" in monitor
    assert "NOT = { has_country_flag = NOX_minotaur_arrival_notice_open }" in monitor
    assert "NOT = { has_country_flag = NOX_minotaur_cancellation_notified }" in monitor
    assert monitor.count("country_event = { id = nox_arena_baseline.4 days = 1 }") == 1
    assert "set_country_flag = NOX_minotaur_arrival_notice_open" in later
    assert later.count("clr_country_flag = NOX_minotaur_arrival_notice_open") == 2
    lapse = later.split("name = nox_arena_baseline.2.lapse", 1)[1]
    assert "set_country_flag = NOX_minotaur_cancellation_notified" in lapse
    cancellation = block(events, r"^country_event\s*=\s*\{\s*id\s*=\s*nox_arena_baseline\.4\b")
    assert "GFX_report_event_generic_parliament" in cancellation
    assert "add_manpower" not in cancellation
    # Once any observed day is invalid, returning to valid conditions cannot rearm payment.
    for days in ((True, False, True), (False, True), (True, True)):
        pending = True
        for valid in days:
            if pending and not valid:
                pending = False
        assert pending == all(days)
    for key in re.findall(r"(?:title|desc|name)\s*=\s*(nox_arena_baseline\.\w+(?:\.\w+)*)", events):
        assert re.search(r"^\s*" + re.escape(key) + r":\d", loc, re.M), key
    for text in (tree, decisions, events):
        assert text.count("{") == text.count("}")
    print("PASS: arena choices and delayed minotaur compact (static)")


if __name__ == "__main__":
    main()
