"""Static regression checks for the Navori government split. No game or file writes."""
from build_navori_tree import blocks, build, countries, root
import re


def source(path):
    return (root / path).read_text(encoding="utf-8-sig")


def check_membership(trees, routes):
    """Test both starts before reasoning about their rendered positions."""
    script = "\n".join(source("common/national_focus/" + name) for name in ("ION_navori_990.txt", "ION_shared_990.txt", "ION_council_990.txt"))
    selectors, definitions = {}, {}
    for _, tree in blocks(script, {"focus_tree"}):
        key = re.search(r"\bid\s*=\s*(\w+)", tree)[1]
        (_, country), = blocks(tree[tree.index("{")+1:-1], {"country"})
        definitions[key] = tree
        selectors[key] = " ".join(country.split())
    flag = "has_country_flag = ION_navori_province"
    assert set(selectors) == {"ION_navori_focus", "ION_council_focus"}
    assert f"tag = ION {flag}" in selectors["ION_navori_focus"]
    assert f"tag = ION NOT = {{ {flag} }}" in selectors["ION_council_focus"]
    assert "set_country_flag = ION_navori_province" in source("history/countries/ION - Ionia.txt")
    startup = source("common/on_actions/ION_coastal_watch.txt")
    for tree_id in selectors:
        assert f"load_focus_tree = {{ tree = {tree_id} keep_completed = yes }}" in startup

    navori = trees["ION"]
    council, _ = build("ION", "Legacy Council", 59, legacy=True)
    shared = navori.keys() & council.keys()
    assert len(shared) == 26 and not routes.keys() & council.keys()
    regional = set.intersection(*(set(tree) for tree in trees.values()))
    assert len(regional) == 32 and not regional & council.keys()
    for tag, tree in trees.items():
        if tag != "ION":
            assert tree.keys() & navori.keys() == regional, tag
    assembly = "ION_navori_river_assembly"
    hearing = "ION_nv_public_hearing"
    legacy = "ION_convene_provincial_council"
    witnesses = "ION_witnesses_of_placidium"
    bahrl = "ION_hear_the_provinces"
    assert hearing not in council and legacy not in navori
    assert navori[hearing]["needs"] == [] and council[legacy]["needs"] == [[assembly]]
    assert "bypass = { NOT = { " + flag + " } }" in council[assembly]["script"]
    assert f"shared_focus = {hearing}" in definitions["ION_navori_focus"]
    assert f"shared_focus = {hearing}" not in definitions["ION_council_focus"]
    gate = f"available = {{ has_completed_focus = {assembly} ION_campaign_council_seated = yes }}"
    assert gate in " ".join(navori[hearing]["script"].split())
    for tree, entry in [(navori, hearing), (council, legacy)]:
        assert tree[witnesses]["needs"] == [[entry]]
        assert tree[bahrl]["needs"] == [[witnesses]]
        assert "set_country_flag = ION_coastal_watch_council_convened" in tree[entry]["script"]
        assert "icon = GFX_focus_ION_convene_provincial_council" in tree[entry]["script"]
        assert tree[entry]["days"] == 14
    assert navori[hearing]["name"] == council[legacy]["name"] == "Hear the People of Ionia"
    assert navori[hearing]["desc"] == council[legacy]["desc"]

    # The legacy hearing remains linked to the bypassed Assembly and its four charters.
    charters = {k.replace("ION_", "ION_legacy_", 1) for k in routes}
    for key in charters:
        assert council[key]["needs"] == [[legacy]]
    entries = {k: v["needs"] for k, v in council.items() if k not in shared
               and any(shared.intersection(group) for group in v["needs"])}
    assert entries == {
        legacy: [[assembly]],
        "ION_legacy_orders_groves_hear_the_groves": [[bahrl]],
        "ION_legacy_terms_of_union": [[bahrl]],
    }, entries
    check_legacy_visibility(council, shared, entries)
    for key in charters:
        assert set(council[key]["excludes"]) == charters - {key}
    assert "ION_roster_install_xayah = yes" in council["ION_legacy_ratify_vastayan_covenant"]["script"]


def check_legacy_visibility(council, shared, entries):
    """Model the fresh ION screenshot where Council descendants followed shared parents."""
    # Follow prerequisites across the tree boundary before checking visibility.
    exposed = set(entries)
    while True:
        children = {key for key, node in council.items()
                    if key not in shared and any(exposed.intersection(group) for group in node["needs"])}
        if children <= exposed:
            break
        exposed.update(children)
    assert exposed == council.keys() - shared, ("Unexpected Council descendants", exposed ^ (council.keys() - shared))

    # Check every descendant independently, including branches with OR prerequisites.
    # The unflagged Council must retain them, and shared hearings must stay visible.
    guard = "allow_branch = { NOT = { has_country_flag = ION_navori_province } }"
    unsafe = []
    for key, node in council.items():
        script = node["script"]
        conditions = [" ".join(body.split()) for _, body in
                      blocks(script[script.index("{")+1:-1], {"allow_branch"})]
        if conditions != ([guard] if key in exposed else []):
            unsafe.append(key)
    assert not unsafe, ("Incorrect Council visibility", len(unsafe), sorted(unsafe)[:6])
    print(f"PASS: {len(entries)} Council entries, {len(exposed)} guarded focuses, {len(shared)} shared focuses.")


def check_connectors(nodes):
    """Check Navori's preview geometry. Native line routing still needs visual QA."""
    conflicts = []
    for key, node in nodes.items():
        # Each exclusion connects to the next alternative on the same row.
        right = [nodes[k]["x"] for k in node["excludes"] if nodes[k]["x"] > node["x"]]
        if right:
            for other, mid in nodes.items():
                if mid["y"] == node["y"] and node["x"] < mid["x"] < min(right):
                    conflicts.append(("exclusion", key, other))
        # The preview drops vertically from the parent to the gap above its child.
        for group in node["needs"]:
            for parent in group:
                start = nodes[parent]
                for other, mid in nodes.items():
                    if start["y"] < mid["y"] < node["y"] and abs(start["x"] - mid["x"]) < 89:
                        conflicts.append(("prerequisite", parent, key, other))
    assert not conflicts, conflicts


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
                requirements = node["needs"]
                if key == "ION_nv_public_hearing":
                    requirements = [["ION_navori_river_assembly"]]  # Availability gate, no connector.
                if key not in blocked and all(reachable.intersection(group) for group in requirements):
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
    check_membership(trees, routes)
    check_connectors(nodes)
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
