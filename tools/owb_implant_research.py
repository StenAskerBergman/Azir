"""Install source implant assignment decisions and research event paths."""
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import definitions
from import_owb_support import localization
from import_owb_tech_levels import SOURCE, named_block
from owb_doctrine_dependencies import wrapped
from owb_coring_identity import PREFIX, add_coring_tokens, rewrite_game_identities


def rewrite_source_identity_consumers(outputs):
    """Prevent imported OWB country and focus predicates binding to Azir IDs."""
    candidates = {
        relative for relative in outputs
        if relative.startswith("common/technologies/owb_") and relative.endswith(".txt")
    }
    candidates.add("common/scripted_triggers/owb_naval_research.txt")
    candidates.add("common/decisions/categories/owb_implant_assignments.txt")
    candidates.intersection_update(outputs)
    identity_tokens = set()
    rewritten = []
    predicates = r"\b(?:tag|original_tag)\s*=\s*[A-Z][A-Z0-9]{2}\b|\b(?:has_completed_focus|has_focus_tree)\s*="
    for relative in sorted(candidates):
        text = outputs[relative].decode("utf-8-sig")
        if not re.search(predicates, text):
            continue
        mapped = rewrite_game_identities(text, context="effect")
        if re.search(predicates, mapped):
            raise ValueError(f"Untranslated OWB identity predicate in {relative}")
        identity_tokens.update(re.findall(
            rf"\bhas_country_flag\s*=\s*({re.escape(PREFIX)}[\w]+)", mapped))
        outputs[relative] = mapped.encode("utf-8")
        rewritten.append(relative)
    # Identity tokens are merged again by the later coring registry build.
    add_coring_tokens(outputs, identity_tokens)
    return rewritten, identity_tokens


def build_implant_assignments(nodes, outputs):
    category = "implant_decisions"
    original = strip_comments((SOURCE / "common/decisions/technology_decision.txt").read_text("utf-8-sig"))
    block = dict(direct_blocks(original))[category]
    source_categories = SOURCE / "common/decisions/categories/technology_decision_category.txt"
    category_body = dict(direct_blocks(strip_comments(source_categories.read_text("utf-8-sig"))))[category]
    targets = {key for key in nodes if key.startswith("implant_") and key.endswith("_supply_tech")}
    decisions = dict(direct_blocks(block))
    assignments = []
    for key, body in decisions.items():
        target, level = re.search(r'\bset_technology\s*=\s*\{\s*(\w+)\s*=\s*([01])\s*\}', body).groups()
        if (key.startswith("roll_out_implants_") and level == "1"
                or key.startswith("recall_implants_") and level == "0"):
            assignments.append((target, level))
    if len(targets) != 6 or sorted(assignments) != sorted((target, level) for target in targets for level in "01"):
        raise ValueError(f"Review original implant assignment decisions: {assignments}")
    if missing := set(re.findall(r'\bhas_tech\s*=\s*(\w+)', block + category_body)) - nodes.keys():
        raise ValueError(f"Unknown implant decision prerequisite: {sorted(missing)}")
    outputs["common/decisions/owb_implant_assignments.txt"] = f"{category} = {{{block}}}\n".encode()
    outputs["common/decisions/categories/owb_implant_assignments.txt"] = f"{category} = {{{category_body}}}\n".encode()

    costs = set(re.findall(r'\bcustom_cost_text\s*=\s*(\w+)', block))
    labels = set(decisions) | {category} | costs
    labels.update(key + suffix for key in costs for suffix in ("_blocked", "_tooltip"))
    loc = SOURCE / "localisation/english"
    strings, found = localization([
        loc / "decisions_generic_l_english.yml",
        loc / "EUR/decisions_EUR_l_english.yml",
        loc / "Technology_and_Equipment/decisions_technology_l_english.yml",
    ], {key: key for key in labels}, ())
    if missing := labels - found:
        raise ValueError(f"Unknown implant assignment label: {sorted(missing)}")
    outputs["localisation/english/owb_implant_assignments_l_english.yml"] = strings


def build_implant_events(nodes, outputs, sprites):
    build_implant_assignments(nodes, outputs)
    events = (SOURCE / "events/implants_events.txt").read_text("utf-8-sig")
    events = rewrite_game_identities(events, context="effect")
    outputs["events/owb_implant_events.txt"] = events.encode("utf-8")
    rewrite_source_identity_consumers(outputs)
    metal = (SOURCE / "events/nf_met.txt").read_text("utf-8-sig")
    special, = (body for kind, body in direct_blocks(strip_comments(metal))
                if kind == "country_event" and re.search(r'(?m)^\s*id\s*=\s*nf_met\.5\s*$', body))
    outputs["events/owb_implant_metal_mouths.txt"] = (
        "add_namespace = nf_met\ncountry_event = {" + special + "}\n").encode()
    art = (SOURCE / "interface/z_fallout_eventpictures.gfx").read_text("utf-8-sig")
    sprites["GFX_event_event_auto_doc"] = named_block(art, "spriteType", "GFX_event_event_auto_doc")
    active_events = strip_comments(events)
    active_special = strip_comments(special)
    active_nodes = strip_comments("\n".join(nodes.values()))
    traits = set(re.findall(r"\bhas_country_leader_with_trait\s*=\s*(\w+)", active_events + active_nodes))
    originals = definitions((SOURCE / "common/country_leader/00_traits.txt").read_text("utf-8-sig"), "leader_traits")
    outputs["common/country_leader/owb_implant_traits.txt"] = wrapped("leader_traits", {k: originals[k] for k in traits})
    ideas = set(re.findall(r"\bidea\s*=\s*(\w+)", active_events))
    original_ideas = definitions((SOURCE / "common/ideas/zzz_tech_ideas.txt").read_text("utf-8-sig"), "ideas")
    country = dict(direct_blocks(original_ideas["country"]))
    outputs["common/ideas/owb_implant_events.txt"] = (
        "ideas = {\n" + wrapped("country", {k: country[k] for k in ideas}).decode() + "}\n").encode()
    effects = dict(direct_blocks(strip_comments((SOURCE / "common/scripted_effects/wargoal_effects.txt").read_text("utf-8-sig"))))
    selected = {k: effects[k] for k in ("claim_core_states_of_prev", "grant_wargoals_on_core_states_of_prev")}
    outputs["common/scripted_effects/owb_implant_incident.txt"] = "\n".join(f"{k} = {{{b}}}\n" for k,b in selected.items()).encode()
    triggers = SOURCE / "common/scripted_triggers/00_scripted_triggers.txt"
    impassable = dict(direct_blocks(strip_comments(triggers.read_text("utf-8-sig"))))["is_impassable"]
    outputs["common/scripted_triggers/owb_impassable.txt"] = f"is_impassable = {{{impassable}}}\n".encode()
    labels = traits | ideas | {"MET_unlocking_warforms_tt", "tvt_the_people_of_tomorrow_warform_tooltip"}
    labels.update(re.findall(r"\b(?:title|desc|name)\s*=\s*((?:nf_met|implant_events)\.[\w.]+)", active_events + active_special))
    for body in selected.values():
        labels.update(re.findall(r"\bcustom_effect_tooltip\s*=\s*(\w+)", body))
    loc = SOURCE / "localisation/english"
    files = ("events_implants", "events_MET", "characters_MET", "SOH/SOH", "TVT/focus_TVT",
             "Technology_and_Equipment/decisions_technology", "tooltips_wargoal_effects")
    data, found = localization([loc / (file + "_l_english.yml") for file in files], {k: k for k in labels}, [])
    if missing := labels - found:
        raise ValueError(f"Unknown implant event labels {missing}")
    outputs["localisation/english/owb_implant_events_l_english.yml"] = data
