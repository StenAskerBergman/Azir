"""Install the caps decisions unlocked by research in the optional OWB comparison playset."""
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_creature_equipment import definitions
from import_owb_support import localization, rename_atoms
from import_owb_tech_levels import SOURCE
from owb_doctrine_dependencies import wrapped


def source(path):
    return strip_comments((SOURCE / path).read_text("utf-8-sig"))


def blocks_text(records):
    return "".join(f"{key} = {{{body}}}\n" for key, body in records)


def named_records(path):
    records = {}
    for kind, body in direct_blocks(source(path)):
        match = re.search(r'(?m)^\s*name\s*=\s*"?(\w+)"?', body)
        if match:
            records[match[1]] = (kind, body)
    return records


def transaction_sounds(script, outputs):
    effects = named_records("sound/fallout_soundeffects.asset")
    sounds = named_records("sound/fallout_sound.asset")
    used = sorted(set(re.findall(r'scoped_sound_effect\s*=\s*"(\w+)"', script)))
    waves = sorted({wave for name in used for wave in re.findall(r'\bsound\s*=\s*(\w+)', effects[name][1])})
    outputs["sound/owb_caps_soundeffects.asset"] = blocks_text(effects[name] for name in used).encode()
    outputs["sound/owb_caps_sound.asset"] = blocks_text(sounds[wave] for wave in waves).encode()
    for wave in waves:
        path = "sound/" + re.search(r'\bfile\s*=\s*"([^"]+)"', sounds[wave][1])[1]
        outputs[path] = (SOURCE / path).read_bytes()


def build_research_decisions(catalog, outputs, sprites):
    folder = "caps_base_category"
    original = definitions(source("common/decisions/_caps_base_decisions.txt"), folder)
    chosen = {key: body for key, body in original.items() if re.search(r'\bhas_tech\s*=', body)}
    if len(chosen) != 10:
        raise ValueError(f"Review the {len(chosen)} OWB caps decisions with research conditions")
    decisions = {}
    for key, body in chosen.items():
        decisions[key] = re.sub(r'(\bhas_tech\s*=\s*)(\w+)',
                                lambda m: m[1] + catalog["technologies"][m[2]]["target"], body)
    category = dict(direct_blocks(source("common/decisions/categories/caps_base_decisions.txt")))[folder]
    outputs["common/decisions/categories/owb_research_caps.txt"] = blocks_text([(folder, category)]).encode()
    outputs["common/decisions/owb_research_caps.txt"] = wrapped(folder, decisions)

    effects = source("common/scripted_effects/caps_scripted_effects.txt")
    records = dict(direct_blocks(effects))
    payment = blocks_text((key, records[key]) for key in (
        "add_caps", "check_bankrupt", "update_caps_income", "update_caps_expense", "update_caps",
        "clean_caps_income_arrays", "clean_caps_expense_arrays",
        "apply_indexed_income_modifiers_effect", "apply_indexed_expense_modifiers_effect"))
    nodes = source("common/scripted_effects/nodes_scripted_effects.txt")
    payment += blocks_text([("update_node_value", dict(direct_blocks(nodes))["update_node_value"])])
    constants = dict(re.findall(r'(?m)^(@\w+)\s*=\s*([-\d.]+)', effects + "\n" + nodes))
    referenced = set(re.findall(r'(?<!\w)@\w+', payment))
    header = "".join(f"{key} = {constants[key]}\n" for key in sorted(referenced))
    outputs["common/scripted_effects/owb_research_caps.txt"] = (header + payment).encode()
    triggers = {}
    for path, names in (
            ("caps_scripted_triggers", ("get_caps_income", "apply_indexed_income_modifiers", "apply_indexed_expense_modifiers")),
            ("00_industrial_complex_triggers", ("is_valid_state_for_civilian_factory_core", "is_valid_state_for_3_civilian_factories")),
            ("00_arms_factory_triggers", ("is_valid_state_for_3_arms_factories",))):
        definitions_in_file = dict(direct_blocks(source(f"common/scripted_triggers/{path}.txt")))
        triggers.update({key: definitions_in_file[key] for key in names})
    outputs["common/scripted_triggers/owb_research_caps.txt"] = blocks_text(triggers.items()).encode()

    dynamic_key = "caps_bankruptcy_modifier"
    dynamic = dict(direct_blocks(source("common/dynamic_modifiers/caps_dynamic_modifier.txt")))[dynamic_key]
    outputs["common/dynamic_modifiers/owb_research_caps.txt"] = blocks_text([(dynamic_key, dynamic)]).encode()
    events = []
    for kind, body in direct_blocks(source("events/caps_bankrupt_events.txt")):
        ident = re.search(r'(?m)^\s*id\s*=\s*(bankrupt_events\.\d+)\s*$', body)[1]
        if ident != "bankrupt_events.100":  # An independent AI disbandment event.
            events.append((kind, rename_atoms(body, {"infantry_equipment": catalog["equipments"]["infantry_equipment"]["target"]})))
    incidents = blocks_text(events)
    outputs["events/owb_research_bankruptcy.txt"] = ("add_namespace = bankrupt_events\n" + incidents).encode()
    transaction_sounds(payment + incidents, outputs)

    strings = named_records("common/scripted_localisation/_caps_scripted_localization.txt")
    text = blocks_text(strings[k] for k in ("GetCapTxt", "GetCapType", "GetAddCapTT", "GetBankruptEventTT"))
    text += blocks_text([named_records("common/scripted_localisation/_organization_scripted_localization.txt")["GetGunRunnerName"]])
    outputs["common/scripted_localisation/owb_research_caps.txt"] = text.encode()
    currencies = set(re.findall(r'\bhas_idea\s*=\s*(\w+)', text)) | {"currencygenericcap"}
    ideas = {}
    for path, names in (("gov_economic", currencies), ("caps_ideas", {"caps_operative_slot_bonus", "caps_economic_instabillity"})):
        for group, body in definitions(source(f"common/ideas/{path}.txt"), "ideas").items():
            ideas.setdefault(group, {}).update((k, v) for k, v in direct_blocks(body) if k in names)
    all_ideas = {k: v for entries in ideas.values() for k, v in entries.items()}
    if set(all_ideas) != currencies | {"caps_operative_slot_bonus", "caps_economic_instabillity"}:
        raise ValueError("Missing OWB currency or decision reward idea")
    outputs["common/ideas/owb_research_caps.txt"] = ("ideas = {\n" + "".join(
        wrapped(group, entries).decode() for group, entries in ideas.items() if entries) + "}\n").encode()
    script = "\n".join([*decisions.values(), *all_ideas.values(), *triggers.values(), incidents, payment])
    tokens = set(re.findall(r'\b(\w+)\s*=', script)) | set(re.findall(r'modifier@(\w+)', script))
    modifiers = {key: body for key, body in direct_blocks(source("common/modifier_definitions/_caps_modifiers_definitions.txt"))
                 if key in tokens}
    outputs["common/modifier_definitions/owb_research_caps.txt"] = blocks_text(modifiers.items()).encode()
    loc_keys = set(decisions) | set(all_ideas) | set(modifiers) | {folder, dynamic_key}
    loc_keys.update(re.findall(r'\b(?:tooltip|custom_effect_tooltip|custom_cost_text|localization_key)\s*=\s*"?(\w+)', script + text))
    loc_keys.update(re.findall(r'\bname\s*=\s*(caps_\w+_tt)', script))
    loc_keys.update(re.findall(r'\b(?:name|title|desc)\s*=\s*(bankrupt_events\.[\w.]+)', incidents))
    loc_dir = SOURCE / "localisation/english"
    data, found = localization([loc_dir / "caps_l_english.yml", loc_dir / "tooltips_generic_l_english.yml",
                                loc_dir / "organization_l_english.yml"],
                               {k: k for k in loc_keys}, ())
    # Non-player-facing ideas and original ledgers can lack standalone titles.
    if missing := (set(decisions) | {folder, "caps_decisions_cost_text", "add_caps_tt"}) - found:
        raise ValueError(f"Missing research decision text: {missing}")
    outputs["localisation/english/owb_research_caps_l_english.yml"] = data
    requested = set(re.findall(r'\bicon\s*=\s*(GFX_\w+)', category + dynamic + script))
    requested.update("GFX_idea_" + key for key in re.findall(r'\bpicture\s*=\s*(\w+)', script))
    requested.update("GFX_" + key for key in re.findall(r'£((?:currency|caps)_\w+)', data.decode("utf-8-sig")))
    for path in ("interface/z_fallout_ideas.gfx", "interface/caps_and_slaves_interface_icons.gfx", "interface/z_fallout_texticons.gfx"):
        for wrapper, group in direct_blocks(source(path)):
            if wrapper.lower() != "spritetypes":
                continue
            for kind, body in direct_blocks(group):
                name = re.search(r'\bname\s*=\s*"(\w+)"', body)
                if name and name[1] in requested:
                    sprites[name[1]] = blocks_text([(kind, body)]).strip()
    for key in sorted(requested - sprites.keys()):
        texture = "gfx/interface/ideas/" + key.removeprefix("GFX_idea_") + ".dds"
        if (SOURCE / texture).is_file():
            sprites[key] = f'spriteType = {{ name = "{key}" texturefile = "{texture}" }}'
        elif key != "GFX_idea_gov_idea_caps":
            raise ValueError(f"Missing caps decision art: {key}")
