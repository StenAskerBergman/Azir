"""Focused source regression checks for the Noxus baseline. Not a game parser."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def block(text, pattern):
    match = re.search(pattern, text, re.M)
    assert match, f"missing block: {pattern}"
    start = text.index("{", match.start())
    masked = re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*', lambda m: " " * len(m.group()), text)
    depth = 0
    for i in range(start, len(text)):
        depth += (masked[i] == "{") - (masked[i] == "}")
        if depth == 0:
            return text[start:i + 1]
    raise AssertionError(f"unclosed block: {pattern}")


def focus(text, name):
    return block(text, rf"focus\s*=\s*\{{\s*id\s*=\s*{name}\b")


def decision(text, name):
    return block(text, rf"^\s*{name}\s*=\s*\{{")


def event(text, name):
    # Scheduled country_event effects can use the same id as a later definition.
    # Locate a declaration at brace depth zero, ignoring braces in comments and
    # quoted localization strings when calculating that depth.
    masked = re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*', lambda m: " " * len(m.group()), text)
    pattern = rf"(?m)^[ \t]*country_event\s*=\s*\{{\s*id\s*=\s*{re.escape(name)}\b"
    matches = []
    for match in re.finditer(pattern, masked):
        prefix = masked[:match.start()]
        if prefix.count("{") == prefix.count("}"):
            matches.append(match)
    assert len(matches) == 1, f"expected one top-level event {name}, found {len(matches)}"
    start = matches[0].start()
    return block(text[start:], rf"country_event\s*=\s*\{{\s*id\s*=\s*{re.escape(name)}\b")


def main():
    # A nested scheduled call must not be mistaken for the later definition.
    sample = 'country_event = { id = demo.1 option = {\n  country_event = { id = demo.2 days = 1 }\n} }\n# { comment\ncountry_event = { id = demo.2 desc = "literal }" option = { name = answer } }'
    assert 'name = answer' in event(sample, 'demo.2')
    tree = read("common/national_focus/NOX_noxus_focus.txt")
    officer = decision(read("common/decisions/NOX_focus_decisions.txt"), "NOX_find_general")
    assert "any_army_leader = { skill < 9 }" in officer
    assert "random_army_leader = { limit = { skill < 9 } add_skill_level = 1 }" in officer
    legion = focus(tree, "NOX_the_first_legion")
    assert "army_experience = 15" in legion
    assert "any_army_leader = { is_character = kled skill < 9 }" in legion
    assert "kled = { add_skill_level = 1 }" in legion
    assert "else = { army_experience = 5 }" in legion
    kled_property = focus(tree, "NOX_property_of_kled")
    assert "any_army_leader = { is_character = kled skill < 9 }" in kled_property
    assert "kled = { add_skill_level = 1 }" in kled_property
    assert "else = { army_experience = 5 }" in kled_property
    assert "NOX_trifarix_gain_might_5 = yes" in kled_property
    assert "cost = 7" in kled_property
    for focus_id in ("NOX_raise_the_noxtoraa", "NOX_lessons_of_the_freljord", "NOX_the_noxtoraa_over_shurima"):
        assert "cost = 7" in focus(tree, focus_id)
    for focus_id in ("NOX_focus_on_might", "NOX_focus_on_vision", "NOX_focus_on_guile"):
        assert "cost = 5" in focus(tree, focus_id)
    warmasons = focus(tree, "NOX_the_warmason_corps")
    assert "add_ideas = NOX_warmason_corps" in warmasons
    assert "type = owb_support_equipment_1 amount = 100 producer = NOX" in warmasons
    chieftains = focus(tree, "NOX_chieftains_of_the_warbands")
    assert "add_ideas = NOX_warband_chieftains" in chieftains
    assert "army_experience = 15" in chieftains
    favors = decision(read("common/decisions/NOX_focus_decisions.txt"), "NOX_political_favors")
    favors_available = block(favors, r"\bavailable\s*=\s*\{")
    assert "NOX_trifarix_mechanic_active = yes" in favors_available
    assert "NOT = { NOX_trifarix_mechanic_active = yes }" not in favors_available
    assert "NOX_trifarix_council_governs = yes" in favors_available
    assert "NOT = { has_idea = NOX_baseline_sealed_cabinet }" in favors_available
    assert "NOT = { has_idea = NOX_baseline_charter_of_obligations }" in favors_available
    assert "check_variable = { NOX_trifarix_guile > 14 }" in favors_available
    assert "NOX_trifarix_lose_guile_5 = yes" in favors
    siege = focus(tree, "NOX_siege_engines_of_noxus")
    assert "category = support_demolitions_tech_category" in siege
    assert "type = demolitions_equipment_1 amount = 200" in siege
    assert "set_technology" not in siege
    contracts = read("common/decisions/NOX_baseline_contracts.txt")
    diplomacy = read("common/decisions/NOX_baseline_diplomacy.txt")
    actions = read("common/on_actions/NOX_baseline_contracts.txt")
    cevents = read("events/NOX_baseline_contracts.txt")
    devents = read("events/NOX_baseline_diplomacy.txt")
    for path in ["common/decisions/NOX_baseline_contracts.txt", "common/decisions/NOX_baseline_diplomacy.txt", "events/NOX_baseline_contracts.txt", "events/NOX_baseline_diplomacy.txt", "common/on_actions/NOX_baseline_contracts.txt"]:
        text = read(path)
        assert text.count("{") == text.count("}"), path

    for fid, flag in [("NOX_warmason_surveys", "NOX_baseline_survey_open"), ("NOX_zaunite_chemtech_contracts", "NOX_baseline_exchange_open"), ("NOX_the_noxian_federation", "NOX_baseline_federation_open")]:
        assert f"set_country_flag = {flag}" in focus(tree, fid), fid
    tithe = focus(tree, "NOX_tithes_of_the_provinces")
    assert "set_country_flag = NOX_baseline_assessments_open" in tithe
    assert "NOX_provincial_register_settled = yes" in tithe
    assert "add_political_power = 25" not in tithe and "add_building_construction" in tithe
    assessment = decision(read("common/decisions/NOX_baseline_assessments.txt"), "NOX_baseline_assessments_hearing")
    assert "has_country_flag = NOX_baseline_assessments_open" in assessment
    assert "fire_only_once = no" in assessment and "add_stability = 0.02" in assessment
    assert "NOT = { NOX_charter_account_examined = yes }" in assessment
    assessment_loc = read("localisation/english/NOX_baseline_assessments_l_english.yml")
    for key in ["NOX_baseline_assessments_hearing", "NOX_baseline_assessments_hearing_desc"]:
        assert len(re.findall(r"^\s*" + key + r":\d", assessment_loc, re.M)) == 1
    for fid, tag in [("NOX_return_to_ionia", "ion"), ("NOX_the_demacian_reckoning", "dem"), ("NOX_return_to_the_freljord", "win"), ("NOX_the_serpent_isles", "blg"), ("NOX_the_shuriman_frontier", "shu")]:
        f = focus(tree, fid)
        assert f"set_country_flag = NOX_baseline_frontier_{tag}_open" in f, fid
        assert "create_wargoal" not in f, fid

    argent = focus(tree, "NOX_ambush_in_the_argent_mountains")
    assert "country_event = { id = nox_baseline_argent.1 }" in argent
    assert not re.search(r"\bDEM\s*=\s*\{", argent)
    argent_event = event(read("events/NOX_baseline_argent.txt"), "nox_baseline_argent.1")
    assert "army_experience = 10" in argent_event and "add_political_power = 15" in argent_event
    assert argent_event.count("NOX_trifarix_gain_guile_5 = yes") == 2
    assert not re.search(r"\bDEM\s*=\s*\{", argent_event)
    argent_loc = read("localisation/english/NOX_baseline_argent_l_english.yml")
    for key in ("1.t", "1.d", "1.patrols", "1.records"):
        assert re.search(r"^\s*nox_baseline_argent\." + re.escape(key) + r":", argent_loc, re.M)

    for kind, tag, event_no in [("faction", "del", 1), ("faction", "war", 2), ("faction", "nio", 3), ("talks", "ion", 4), ("talks", "dem", 5), ("talks", "shu", 6), ("talks", "win", 7), ("talks", "blg", 8)]:
        flag = f"NOX_baseline_{kind}_{tag}"
        offer = decision(diplomacy, flag + "_offer")
        reply = event(devents, f"nox_baseline_diplomacy.{event_no}")
        assert f"flag = {flag}_pending days = 30" in offer
        assert f"has_country_flag = {flag}_pending" in reply
        if kind == "faction":
            assert "fire_only_once = no" in offer and "cost = 10" in offer
            assert f"flag = NOX_federation_{tag}_cooldown days = 180" in offer
            assert f"NOX_federation_{tag}_eligible = yes" in offer
            assert f"NOT = {{ has_country_flag = NOX_federation_{tag}_managed_pending }}" in reply
            assert f"NOT = {{ has_war_with = {tag.upper()} }}" in reply
            assert "is_faction_leader = yes" in reply and "is_in_faction = no" in reply
            assert "add_to_faction = PREV" in reply
        else:
            assert "fire_only_once = yes" in offer
            assert f"NOT = {{ has_war_with = {tag.upper()} }}" in reply
    # Do not silently substitute blanket annexation for a state-specific warrant.
    assert "annex_everything" not in diplomacy
    assert "NOX_baseline_claim_" not in diplomacy
    timeout = read("common/on_actions/NOX_baseline_conference_status.txt")
    assert "on_daily_NOX" in timeout
    for tag, number, xp in [("dem", 5, "army_experience"), ("shu", 6, "army_experience"), ("win", 7, "army_experience"), ("blg", 8, "navy_experience")]:
        offer = decision(diplomacy, f"NOX_baseline_talks_{tag}_offer")
        reply = event(devents, f"nox_baseline_diplomacy.{number}")
        withdrawal = decision(diplomacy, f"NOX_baseline_withdraw_{tag}")
        assert "cost = 20" in offer and "fire_only_once = yes" in offer
        assert reply.count(f"flag = NOX_baseline_restraint_{tag} days = 180") == 2
        assert f"set_country_flag = NOX_baseline_talks_{tag}_failed" in reply
        assert f"set_country_flag = NOX_baseline_talks_{tag}_resolved" in reply
        assert f"has_country_flag = NOX_baseline_talks_{tag}_sent" in timeout
        assert f"NOT = {{ has_country_flag = NOX_baseline_talks_{tag}_pending }}" in timeout
        assert f"NOT = {{ has_country_flag = NOX_baseline_talks_{tag}_resolved }}" in timeout
        assert f"set_country_flag = NOX_baseline_talks_{tag}_failed" in timeout
        assert f"has_country_flag = NOX_baseline_talks_{tag}_failed" in withdrawal
        assert "fire_only_once = yes" in withdrawal and f"{xp} = 5" in withdrawal

    for kind, target, num in [("survey", "WAR", 1), ("exchange", "ZAU", 2)]:
        offer_name = "NOX_baseline_offer_warmason" if kind == "survey" else "NOX_baseline_offer_zaun"
        offer = decision(contracts, offer_name)
        reply = event(cevents, f"nox_baseline_contracts.{num}")
        assert f"flag = NOX_baseline_{kind}_pending days = 30" in offer
        assert f"NOX_baseline_{kind}_offered" in offer
        assert f"has_country_flag = NOX_baseline_{kind}_pending" in reply
        assert f"NOT = {{ has_war_with = {target} }}" in reply
        for participant in ("NOX", target):
            controlled = f"capital_scope = {{ is_controlled_by = {participant} }}"
            offer_gates = read("common/scripted_triggers/NOX_warmason_contract_lifecycle.txt") if kind == "survey" else offer
            assert controlled in offer_gates and controlled in reply, (kind, participant)
        if kind == "survey":
            assert "NOX_warmason_offer_start_valid = yes" in offer and "add_political_power = 20" in offer
        else:
            assert offer.count("has_capitulated = no") == 2, kind
        assert reply.count("has_capitulated = no") == 2, kind
        fallback = "NOX_baseline_domestic_survey" if kind == "survey" else "NOX_baseline_domestic_workshop"
        assert f"NOT = {{ has_country_flag = NOX_baseline_{kind}_pending }}" in decision(contracts, fallback)
    assert "on_daily_NOX" in actions and "on_daily_WAR" in actions
    assert "NOT = { has_war_with = ION }" in actions and "remove_ideas = NOX_avenge_the_placidium_idea" in actions
    assert actions.count("NOX_warmason_contract_review = yes") == 2
    contract_valid = read("common/scripted_triggers/NOX_warmason_contract_lifecycle.txt")
    for participant in ("NOX", "WAR"):
        assert f"{participant} = {{ exists = yes has_capitulated = no" in contract_valid
        assert f"capital_scope = {{ is_controlled_by = {participant} }}" in contract_valid

    rokrund = read("events/NOX_baseline_rokrund.txt")
    rokrund_effects = read("common/scripted_effects/NOX_baseline_rokrund.txt")
    rokrund_decisions = read("common/decisions/NOX_baseline_rokrund.txt")
    award = block(rokrund_effects, r"^NOX_rokrund_award_site\s*=\s*\{")
    assert "NOT = { has_country_flag = NOX_rokrund_site_receipt }" in award
    assert "is_owned_and_controlled_by = ROOT" in award and "include_constructions = yes" in award
    bonus = block(rokrund_effects, r"^NOX_rokrund_try_workshop_bonus\s*=\s*\{")
    for requirement in ["NOX_rokrund_case_reviewed", "NOX_rokrund_local_resolved", "NOX_rokrund_workshop_bonus_paid", "is_owned_and_controlled_by = ROOT"]:
        assert requirement in bonus
    assert "has_country_flag = NOX_granth_plot_closed" in bonus
    assert "category = support_demolitions_tech_category" in bonus
    assert "date > 990.12.31" in decision(rokrund_decisions, "NOX_rokrund_review_the_records")
    restitution = event(rokrund, "nox_rokrund.6")
    assert "NOX_rokrund_restitution_pending" in restitution and "clr_country_flag = NOX_rokrund_restitution_pending" in restitution
    assert "add_political_power = 20" in restitution and "NOT = { 171 = { is_owned_and_controlled_by = ROOT } }" in restitution
    recovery = decision(rokrund_decisions, "NOX_rokrund_recovered_province_hearing")
    assert "NOX_rokrund_province_displaced" in recovery and "is_owned_and_controlled_by = ROOT" in recovery
    assert "NOT = { has_country_flag = NOX_rokrund_restitution_pending }" in recovery
    assert "nox_rokrund.7 days = 35" in recovery
    for key in ["NOX_rokrund_supervised_restitution", "NOX_rokrund_military_settlement"]:
        assert "NOT = { has_country_flag = NOX_rokrund_recapture_hearing_pending }" in decision(rokrund_decisions, key)
    assert "NOT = { command_power < 20 }" in decision(rokrund_decisions, "NOX_rokrund_military_settlement")
    assert "NOT = { has_political_power < 30 }" in event(rokrund, "nox_rokrund.1")
    assert "NOT = { has_political_power < 25 }" in event(rokrund, "nox_rokrund.3")
    for number, flag in [(6, "NOX_rokrund_restitution_pending"), (7, "NOX_rokrund_recapture_hearing_pending")]:
        case = event(rokrund, f"nox_rokrund.{number}")
        assert "immediate =" not in case
        for outcome in ["held", "lost", "already"]:
            option = block(case, rf"option\s*=\s*\{{\s*name\s*=\s*nox_rokrund\.{number}\.{outcome}\b")
            assert f"clr_country_flag = {flag}" in option
            assert "NOX_rokrund_local_resolved" in option
        assert "NOX_rokrund_try_workshop_bonus = yes" in case
    rokrund_keys = set(re.findall(r"^\s*([^\s#:]+):\d", read("localisation/english/NOX_baseline_rokrund_l_english.yml"), re.M))
    rokrund_refs = set(re.findall(r"(?:title|desc|name)\s*=\s*(nox_rokrund\.\w+(?:\.\w+)*)", rokrund))
    assert not rokrund_refs - rokrund_keys, rokrund_refs - rokrund_keys

    settlement = read("common/decisions/ION_frontier_settlement.txt")
    approval = decision(settlement, "NOX_charter_approve_war")
    assert "NOX_ionian_joint_ready = yes" in approval and "create_wargoal" not in approval
    assert "NOT = { has_wargoal_against = ION }" in read("common/scripted_triggers/NOX_ionian_preparation.txt")
    assert "NOX_ionian_expedition_wargoal" in read("common/decisions/NOX_ionian_commission.txt")
    assert "NIO_imperial_campaign_authorized" in approval and "amount = 600" in approval

    votes = read("common/scripted_effects/NOX_baseline_votes.txt")
    public_vote = block(votes, r"^NOX_vote_public_record\s*=\s*\{")
    assert "NOX_public_hearing_context = yes" in public_vote
    assert "set_country_flag = NOX_public_hearing_open" in public_vote
    assert "random_list" not in public_vote
    result = block(read("common/scripted_effects/NOX_public_hearing.txt"), r"^NOX_public_hearing_call\s*=\s*\{")
    for pair in [("might", "vision"), ("might", "guile"), ("vision", "guile")]:
        assert re.search(r"AND\s*=\s*\{\s*has_country_flag\s*=\s*NOX_vote_" + pair[0] + r"_yes\s+has_country_flag\s*=\s*NOX_vote_" + pair[1] + r"_yes\s*\}", result)
    emergency = focus(tree, "NOX_baseline_hands_commission")
    assert "NOX_emergency_reservation_valid = yes" in emergency
    assert "has_completed_focus = NOX_the_hand_of_noxus" in emergency
    assert "NOX_emergency_complete_commission = yes" in emergency
    emergency_vote = block(votes, r"^NOX_vote_emergency_commission\s*=\s*\{")
    assert "set_country_flag = NOX_emergency_hearing_open" in emergency_vote
    assert "random_list" not in emergency_vote
    crisis = block(read("common/scripted_triggers/NOX_baseline_emergency.txt"), r"^NOX_baseline_emergency_crisis\s*=\s*\{")
    assert "OR = { has_defensive_war = yes has_stability < 0.4 has_country_flag = NOX_granth_reversals }" in crisis
    retry_emergency = decision(read("common/decisions/NOX_baseline_votes.txt"), "NOX_reconsider_emergency_commission")
    assert "NOX_emergency_context_valid = yes" in retry_emergency
    emergency_effects = read("common/scripted_effects/NOX_emergency_hearing.txt")
    resolved_vote = block(emergency_effects, r"^NOX_emergency_record_vote\s*=\s*\{")
    completed_commission = block(emergency_effects, r"^NOX_emergency_complete_commission\s*=\s*\{")
    assert "NOX_emergency_context_valid = yes" in resolved_vote
    assert "add_timed_idea = { idea = NOX_baseline_emergency_council days = 180 }" in completed_commission
    assert "random_list" not in resolved_vote
    for fid in ("NOX_baseline_legion_accounts", "NOX_baseline_war_contract_review", "NOX_baseline_soldiers_leave", "NOX_baseline_return_authority"):
        branch = focus(tree, fid)
        available = block(branch, r"\bavailable\s*=\s*\{")
        assert "NOX_emergency_commission_serving = yes" in available
        assert "has_defensive_war" not in available, fid
        assert "cancel_if_invalid = yes" in branch
    serving = block(read("common/scripted_triggers/NOX_emergency_hearing.txt"), r"^NOX_emergency_commission_serving\s*=\s*\{")
    for gate in ("has_idea = NOX_baseline_emergency_council", "has_character = darius", "NOX_trifarix_mechanic_active = yes"):
        assert gate in serving
    assert "NOX_emergency_restore_civilian = yes" in focus(tree, "NOX_baseline_return_authority")
    vote_decisions = read("common/decisions/NOX_baseline_votes.txt")
    retry = decision(vote_decisions, "NOX_reconsider_public_record")
    assert "NOX_public_hearing_context = yes" in retry and "NOX_vote_public_record = yes" in retry

    # Distinct fixed tree coordinates: overlapping focuses are not selectable reliably.
    positions = {}
    for fid in re.findall(r"focus\s*=\s*\{\s*id\s*=\s*(NOX_\w+)", tree):
        item = focus(tree, fid)
        assert "relative_position_id" not in item, f"coordinate test needs relative-position support: {fid}"
        x, y = re.search(r"\bx\s*=\s*(-?\d+)", item), re.search(r"\by\s*=\s*(-?\d+)", item)
        assert x and y, fid
        pos = (int(x.group(1)), int(y.group(1)))
        assert pos not in positions, (fid, positions.get(pos), pos)
        positions[pos] = fid

    # Government options must not coexist, and the cleanup is country-scoped.
    emergency_context = block(read("common/scripted_triggers/NOX_emergency_hearing.txt"), r"^NOX_emergency_context_valid\s*=\s*\{")
    assert "NOT = { has_completed_focus = NOX_publish_the_dissents }" in emergency_context
    assert "NOT = { has_completed_focus = NOX_baseline_provincial_charter }" in emergency_context
    charter = focus(tree, "NOX_baseline_provincial_charter")
    assert "NOT = { has_idea = NOX_baseline_emergency_council }" in charter
    assert "NOX_baseline_charter_votes_passed" in charter
    cleanup = block(votes, r"^NOX_baseline_cleanup_government\s*=\s*\{")
    for item in ["NOX_reviewed_mandate", "NOX_baseline_charter_of_obligations", "NOX_baseline_emergency_council"]:
        assert f"remove_ideas = {item}" in cleanup
    assert "has_defensive_war" not in cleanup
    assert "NOT = { has_character = darius }" in cleanup
    assert "clr_country_flag = NOX_baseline_charter_votes_passed" in cleanup
    assert "remove_ideas = NOX_baseline_sealed_cabinet" in cleanup
    assert "clr_country_flag = NOX_baseline_cabinet_vote_passed" in cleanup
    government_actions = read("common/on_actions/NOX_baseline_government_cleanup.txt")
    assert "on_daily_NOX" in government_actions and "NOX_baseline_cleanup_government = yes" in government_actions
    hearings = read("events/NOX_baseline_hearings.txt")
    for eid, tag in [(30, "del"), (31, "war")]:
        reply = event(hearings, f"nox_baseline.{eid}")
        assert "NOX_baseline_delegates_pending" in reply
        assert f"NOX_baseline_{tag}_replied" in reply
        assert "is_subject_of = NOX" in reply and "NOT = { has_war_with = NOX }" in reply

    cabinet_vote = block(votes, r"^NOX_vote_guile_cabinet\s*=\s*\{")
    for requirement in ["has_character = darius", "character = swainn", "NOX_trifarix_mechanic_active = yes"]:
        assert requirement in cabinet_vote
    for a, b in [("might", "vision"), ("might", "guile"), ("vision", "guile")]:
        assert re.search(r"AND\s*=\s*\{\s*has_country_flag\s*=\s*NOX_cabinet_" + a + r"_yes\s+has_country_flag\s*=\s*NOX_cabinet_" + b + r"_yes\s*\}", cabinet_vote)
    assert "set_country_flag = NOX_baseline_cabinet_vote_passed" in cabinet_vote
    entry = focus(tree, "NOX_baseline_cabinet_countersignatures")
    assert "NOX_vote_guile_cabinet = yes" in entry
    mandate = focus(tree, "NOX_baseline_cabinet_mandate")
    for gate in ["NOX_baseline_cabinet_vote_passed", "NOX_baseline_emergency_council", "NOX_publish_the_dissents", "NOX_baseline_provincial_charter"]:
        assert gate in mandate
    assert "add_ideas = NOX_baseline_sealed_cabinet" in mandate
    retry_cabinet = decision(vote_decisions, "NOX_reconsider_guile_cabinet")
    assert "NOX_vote_guile_cabinet = yes" in retry_cabinet and "days_re_enable = 90" in retry_cabinet
    assert "nox_baseline.61" in focus(tree, "NOX_baseline_cabinet_review")
    cabinet_loc = read("localisation/english/NOX_baseline_hearings_l_english.yml")
    cabinet_keys = set(re.findall(r"^\s*([^\s#:]+):\d", cabinet_loc, re.M))
    for number in [60, 61, *range(70, 78)]:
        item = event(hearings, f"nox_baseline.{number}")
        refs = set(re.findall(r"(?:title|desc|name)\s*=\s*(nox_baseline\.\w+(?:\.\w+)*)", item))
        assert not refs - cabinet_keys, (number, refs - cabinet_keys)
    for kind, person, number, support_numbers in [("rose", "leblanc", 90, range(100, 104)), ("crimson", "vladimir", 91, range(104, 108))]:
        prefix = f"NOX_baseline_{kind}"
        approach = focus(tree, prefix + "_approach")
        assert f"{prefix}_seek_support = yes" in approach
        for suffix in ["first_accounts", "verify_backers", "terms"]:
            item = focus(tree, prefix + "_" + suffix)
            assert f"has_character = {person}" in item and f"{prefix}_backers_ready" in item
        terms = focus(tree, prefix + "_terms")
        for other in ["rose", "crimson"]:
            assert f"NOT = {{ has_idea = NOX_baseline_{other}_arrangement }}" in terms
        support = block(votes, rf"^{prefix}_seek_support\s*=\s*\{{")
        assert f"has_country_flag = {prefix}_office_yes has_country_flag = {prefix}_house_yes" in support
        assert f"set_country_flag = {prefix}_backers_ready" in support
        retry = decision(vote_decisions, prefix + "_retry_backers")
        assert f"{prefix}_seek_support = yes" in retry and "days_re_enable = 90" in retry
        reoffer = decision(vote_decisions, prefix + "_reoffer_terms")
        assert f"has_character = {person}" in reoffer and f"{prefix}_backers_ready" in reoffer
        assert "days_re_enable = 180" in reoffer
        for other in ["rose", "crimson"]:
            assert f"NOT = {{ has_idea = NOX_baseline_{other}_arrangement }}" in reoffer
        assert f"remove_ideas = {prefix}_arrangement" in cleanup
        reply = event(hearings, f"nox_baseline.{number}")
        assert f"has_character = {person}" in reply and f"{prefix}_backers_ready" in reply
        assert f"idea = {prefix}_arrangement days = 180" in reply
        for other in ["rose", "crimson"]:
            assert f"NOT = {{ has_idea = NOX_baseline_{other}_arrangement }}" in reply
        for event_no in [number, *support_numbers]:
            item = event(hearings, f"nox_baseline.{event_no}")
            refs = set(re.findall(r"(?:title|desc|name)\s*=\s*(nox_baseline\.\w+(?:\.\w+)*)", item))
            assert not refs - cabinet_keys, (event_no, refs - cabinet_keys)

    duty = focus(tree, "NOX_baseline_duty_after_crisis")
    assert "NOX_baseline_commission_was_approved" in duty
    assert "NOT = { has_idea = NOX_baseline_emergency_council }" in duty
    assert "set_country_flag = NOX_baseline_commission_was_approved" in completed_commission
    for kind, person, focus_suffix, event_no in [("rose", "leblanc", "public_accounts", 110), ("crimson", "vladimir", "settle_accounts", 111)]:
        fid = f"NOX_baseline_{kind}_{focus_suffix}"
        item = focus(tree, fid)
        assert f"has_idea = NOX_baseline_{kind}_arrangement" in item
        assert f"has_character = {person}" in item and "cancel_if_invalid = yes" in item
        assert f"nox_baseline.{event_no}" in item
        reply = event(hearings, f"nox_baseline.{event_no}")
        assert f"NOT = {{ has_idea = NOX_baseline_{kind}_arrangement }}" in reply
        assert f"NOT = {{ has_character = {person} }}" in reply
        refs = set(re.findall(r"(?:title|desc|name)\s*=\s*(nox_baseline\.\w+(?:\.\w+)*)", reply))
        assert not refs - cabinet_keys, (event_no, refs - cabinet_keys)
        for key in [fid, fid + "_desc"]:
            assert key in cabinet_keys
    assert "NOT = { has_political_power < 25 }" in event(hearings, "nox_baseline.111")

    # One bounded peaceful settlement, distinct from the territorial ending.
    council_file = read("common/decisions/NOX_baseline_council_settlement.txt")
    council = decision(council_file, "NOX_baseline_council_settlement")
    council_visible = block(council, r"\bvisible\s*=\s*\{")
    council_available = block(council, r"\bavailable\s*=\s*\{")
    council_reward = block(council, r"\bcomplete_effect\s*=\s*\{")
    assert council_file.count("NOX_baseline_council_settlement = {") == 1
    assert "has_completed_focus = NOX_a_council_that_endures" in council_visible
    assert "NOT = { has_country_flag = NOX_council_settlement_receipt }" in council_visible
    assert "NOT = { has_completed_focus = NOX_remembered_forever }" in council_visible
    for office in ("might", "vision", "guile"):
        assert f"has_country_flag = NOX_audience_heard_{office}" in council_available
        assert f"check_variable = {{ NOX_trifarix_{office} > 24 }}" in council_available
    for requirement in (
        "has_completed_focus = NOX_focus_on_unity",
        "has_country_leader = { character = swainn ruling_only = yes }",
        "NOX_trifarix_mechanic_active = yes", "has_idea = noxianStrength",
        "NOT = { has_idea = NOX_stand_with_noxus }", "has_war = no",
        "NOT = { has_idea = NOX_baseline_emergency_council }",
        "NOT = { has_idea = NOX_baseline_sealed_cabinet }",
        "NOT = { has_completed_focus = NOX_baseline_provincial_charter }",
        "has_country_flag = NOX_rokrund_case_reviewed",
        "has_country_flag = NOX_rokrund_local_resolved",
        "NOT = { has_country_flag = NOX_rokrund_local_coercive }",
        "171 = { is_owned_and_controlled_by = ROOT }",
    ):
        assert requirement in council_available, requirement
    assert "fire_only_once = yes" in council
    assert council_reward.count("set_country_flag = NOX_council_settlement_receipt") == 1
    assert "remove_idea = noxianStrength add_idea = NOX_council_settlement_idea" in council_reward
    legacy = focus(tree, "NOX_remembered_forever")
    assert "NOT = { has_country_flag = NOX_council_settlement_receipt }" in block(legacy, r"\bavailable\s*=\s*\{")
    assert "cancel_if_invalid = yes" in legacy
    assert "remove_ideas = NOX_council_settlement_idea" in cleanup
    settlement_ideas = read("common/ideas/NOX_baseline_council_settlement.txt")
    assert len(re.findall(r"^\s*NOX_council_settlement_idea\s*=\s*\{", settlement_ideas, re.M)) == 1
    settlement_loc = read("localisation/english/NOX_baseline_council_settlement_l_english.yml")
    for key in ("NOX_baseline_council_settlement", "NOX_baseline_council_settlement_desc", "NOX_council_settlement_idea", "NOX_council_settlement_idea_desc"):
        assert len(re.findall(r"^\s*" + key + r":\d", settlement_loc, re.M)) == 1

    affairs = read("common/decisions/NOX_baseline_public_affairs.txt")
    for kind, choices in [("arena", ["safeguards", "draven", "promoters"]), ("veterans", ["open_rolls", "officer_review", "medical_stores"])]:
        flag = f"NOX_baseline_{kind}_policy_set"
        for choice in choices:
            item = decision(affairs, f"NOX_baseline_{kind}_{choice}")
            assert f"NOT = {{ has_country_flag = {flag} }}" in item
            assert f"set_country_flag = {flag}" in item
            assert "fire_only_once = yes" in item
            if kind == "veterans":
                assert "202 = { is_owned_and_controlled_by = ROOT }" in item

    for prefix, events_path, loc_path in [("nox_baseline_contracts", "events/NOX_baseline_contracts.txt", "localisation/english/NOX_baseline_contracts_l_english.yml"), ("nox_baseline_diplomacy", "events/NOX_baseline_diplomacy.txt", "localisation/english/NOX_baseline_diplomacy_l_english.yml")]:
        text, loc = read(events_path), read(loc_path)
        keys = re.findall(r"^\s*([^\s#:]+):\d", loc, re.M)
        assert len(keys) == len(set(keys)), loc_path
        refs = set(re.findall(rf"(?:title|desc|name)\s*=\s*({prefix}\.\w+(?:\.\w+)*)", text))
        assert not refs - set(keys), (loc_path, refs - set(keys))
    print("PASS: NOX hooks, eight offers, conference outcomes, two contracts, lifecycle guards and event localization (static source checks)")


if __name__ == "__main__":
    main()
