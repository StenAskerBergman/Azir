"""Static regression checks for the Navori government split. No game or file writes."""
from build_navori_tree import build, countries, root
import re


def source(path):
    return (root / path).read_text(encoding="utf-8-sig")


def check():
    trees = {tag: build(tag, *spec)[0] for tag, spec in countries.items()}
    nodes = trees["ION"]
    routes = {
        "ION_karma_provincial_charter": ("ION_ratify_provincial_compact", "karma"),
        "ION_irelia_emergency_charter": ("ION_ratify_joint_assembly", "irelia"),
        "ION_navori_unified_command": ("ION_ratify_national_mandate", "shaito"),
        "ION_zed_order_compact": (None, "shadow_council"),
    }
    seats = {seat for seat, _ in routes.values() if seat}
    independent = {"ION_nv_spirit_sanctuaries", "ION_nv_covenant_of_the_groves",
                   "ION_a_covenant_among_peers", "ION_after_the_emergency"}
    industries = {"ION_finance_the_guilds", "ION_commission_national_yards"}
    for industry in industries:
        assert set(nodes[industry]["excludes"]) == industries - {industry}
    for path, (seat, who) in routes.items():
        assert set(nodes[path]["excludes"]) == routes.keys() - {path}
        assert nodes[path]["needs"] == [["ION_navori_river_assembly"]]
        office = nodes[seat or path]
        if seat:
            assert office["needs"] == [[path]]
        assert "ION_roster_install_" + who + " = yes" in office["script"]
        assert "set_country_flag = ION_constitution_ratified" in office["script"]
        for industry in industries:
            # Prerequisite reachability with the two relevant exclusive choices fixed.
            # State ownership, diplomacy and other availability gates require native play.
            blocked = (routes.keys() - {path}) | (industries - {industry})
            reachable = set()
            for key, node in sorted(nodes.items(), key=lambda item: item[1]["y"]):
                if key not in blocked and all(reachable.intersection(group) for group in node["needs"]):
                    reachable.add(key)
            assert independent <= reachable and industry in reachable
            assert reachable & seats == ({seat} if seat else set())
    hills = nodes["ION_ratify_vastayan_covenant"]
    assert hills["needs"] == [["ION_orders_groves_first_quinlon"]]
    assert not hills["excludes"]
    for token in ("ION_orders_groves_hills_agreed", "has_character = ION_xayah", "set_country_flag = ION_hills_delegation"):
        assert token in hills["script"]
    assert not re.search("promote_character|ION_roster_install_|ION_constitution_", hills["script"])
    assert nodes["ION_a_reconstruction_budget"]["needs"] == [["ION_terms_of_union"]]
    assert nodes["ION_terms_of_union"]["needs"] == [["ION_hear_the_provinces"]]
    script = source("common/national_focus/ION_provincial_990.txt")
    council = script.split("id = ION_council_focus")[1].split("# 10")[0]
    for key in seats | {"ION_ratify_vastayan_covenant"}:
        assert "id = " + key.replace("ION_", "ION_legacy_", 1) in council
    assert "ION_roster_install_xayah = yes" in council
    roster = source("common/decisions/ION_campaign_characters.txt")
    appoint = roster.split("ION_roster_install_zed = {")[1].split("ION_roster_recall_zed = {")[0]
    for token in ("cost = 35", "has_completed_focus = ION_zed_order_compact",
                  "ION_orders_groves_shadow_service_terms = yes", "is_unit_leader = yes",
                  "promote_character = { character = ION_zed"):
        assert token in appoint
    assert "ION_roster_end_zed_executive = yes" in roster
    assert "ION_roster_end_zed_executive = yes" in source("common/on_actions/ION_campaign_characters.txt")
    effects = source("common/scripted_effects/ION_campaign_characters.txt")
    recall = effects.split("ION_roster_end_zed_executive = {")[1].split("else =")[0]
    assert "ION_roster_install_shadow_council = yes" in recall and "shaito" not in recall
    history = source("history/countries/ION - Ionia.txt")
    for character in ("karma", "irelia", "shaito", "zed", "xayah", "placidium_council"):
        assert "recruit_character = ION_" + character in history
    events = source("events/ION_constitution.txt")
    for event, days in ((12, 180), (13, 120)):
        assert f"country_event = {{ id = ionia_constitution.{event} days = {days} }}" in events
        expiry = events.split(f"id = ionia_constitution.{event}\n")[1].split("\n}")[0]
        assert "remove_ideas = ION_mandate_requisition" in expiry
        assert ("NOT = { has_country_flag = ION_mandate_extended }" in expiry) == (event == 12)
    print("PASS: four governments, eight budget routes, Hills representation, Council, Zed and warrant guards.")


if __name__ == "__main__":
    check()
