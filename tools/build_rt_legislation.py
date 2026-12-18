"""Build the human-only debug Decisions index and its category from existing law groups."""
import argparse
import re
from collections import defaultdict

from validate_rt_policies import ROOT, blocks, nested_block, script

# One open book and one subject at a time. Keep indices stable in existing saves.
BOOKS = [
    ("Rights and Justice", "freedom jurisdiction courts sentence public_order", "freedom village scales prison wing"),
    ("Treaties and Custom", "treaty foreign_contact social_order substances public_speech", "pact caravan crown market muster"),
    ("Military Service", "foreign_service service_term reserves war_stance kit", "banner levy militia banners training"),
    ("Provisioning and Work", "labour army_wages workshop army_supply education", "harvest ingots works caravan arcana"),
    ("Arcane Affairs", "mage_status arcane_teaching wild_magic artifact forbidden", "channel arcana grove petition rift"),
    ("Religious Practice", "rites spiritual sacred burial shrine", "offering lamp eclipse hood village"),
]


def compact(body, key):
    return " ".join((nested_block(body, key) or "").split())


def sources():
    groups = defaultdict(dict)
    for pattern in ("rt_policy_*.txt", "rt_national_laws_*.txt", "rt_settlements.txt"):
        for path in sorted((ROOT / "common/ideas").glob(pattern)):
            for slot, group in blocks(nested_block(script(path), "ideas")):
                for key, body in blocks(group):
                    assert key not in groups[slot]
                    groups[slot][key] = body
    tags = nested_block(script("common/idea_tags/00_idea.txt"), "rt_legislation")
    slots = re.findall(r"\bslot\s*=\s*(\w+)", tags)
    assert slots == [k + "_laws" for _, subjects, _ in BOOKS for k in subjects.split()]
    return groups


def build():
    groups = sources()
    category = [
        "rt_legislation = {",
        "\ticon = generic_prepare_civil_war",
        "\tpriority = 85",
        "\tvisible = {",
        "\t\tis_debug = yes",
        "\t\tis_ai = no",
        "\t}",
        "}",
    ]
    decisions = ["rt_legislation = {"]
    loc = ["l_english:", ' rt_legislation:0 "Laws and Ordinances"',
           ' rt_legislation_desc:0 "Choose a subject to review the current law and available reforms. Browsing is free. National settlements change through their own legislation."',
           ' rt_statute_unset:0 "No settlement recorded"']
    texts = []
    badge_names = set()

    def entry(key, title, description, icon, visible, effect, gate="", cost=0):
        badge_names.add(icon)
        loc.extend([f' {key}:0 "{title}"', f' {key}_desc:0 "{description}"'])
        decisions.extend([f"\t{key} = {{", f"\t\ticon = rt_badge_{icon}",
                          f"\t\tvisible = {{ {visible} }}"])
        if gate:
            decisions.append(f"\t\tavailable = {{ {gate} }}")
        decisions.extend([f"\t\tcost = {cost}", f"\t\tcomplete_effect = {{ {effect} }}",
                          "\t\tai_will_do = { factor = 0 }", "\t}"])

    # No time-based effects, alerts or AI selection for menu navigation.
    def nav(op, key):
        return f"hidden_effect = {{ {op}_country_flag = rt_read_{key} }}"

    for num, (title, names, icons) in enumerate(BOOKS, 1):
        book = f"book_{num}"
        view = f"has_country_flag = rt_read_{book}"
        main = "NOT = { has_country_flag = rt_read_open }"
        in_book = view + " NOT = { has_country_flag = rt_read_topic }"
        entry("rt_open_" + book, title, ", ".join("$"+k+"_laws$" for k in names.split()) + ".",
              icons.split()[0], main, nav("set", "open") + " " + nav("set", book))
        entry("rt_close_" + book, "Return to all subjects", title, "council", in_book,
              nav("clr", book) + " " + nav("clr", "open"))
        for name, icon in zip(names.split(), icons.split(), strict=True):
            slot = name + "_laws"
            laws = groups[slot]
            assert laws and sum("default = yes" in body for body in laws.values()) == 1
            query = "RTCurrent_" + name
            texts.append(f"defined_text = {{\n\tname = {query}")
            locks = []
            for key, body in laws.items():
                texts.append(f"\ttext = {{ trigger = {{ has_idea = {key} }} localization_key = {key} }}")
                retain = compact(body, "allowed_to_remove")
                if retain:
                    locks.append(f"OR = {{ NOT = {{ has_idea = {key} }} AND = {{ {retain} }} }}")
            texts.extend(["\ttext = { localization_key = rt_statute_unset }", "}\n"])
            current = f"Current law — [ROOT.{query}]"
            entry("rt_read_" + slot, "$"+slot+"$", current, icon, in_book,
                  nav("set", "topic") + " " + nav("set", slot))
            here = f"has_country_flag = rt_read_{slot}"
            entry("rt_leave_" + slot, "Return to " + title, current, "council", here,
                  nav("clr", slot) + " " + nav("clr", "topic"))
            for key, body in laws.items():
                # Binding constitutional decisions have no purchasable alternative.
                if compact(body, "allowed_to_remove") == "always = no":
                    entry("rt_record_" + key, "$"+key+"$", "$"+key+"_desc$", icon,
                          here + " has_idea = " + key, "hidden_effect = { }",
                          "custom_trigger_tooltip = { tooltip = rt_settlement_tt always = no }")
                    continue
                visible = " ".join(filter(None, (here, compact(body, "allowed"), compact(body, "visible"))))
                gate = " ".join(filter(None, (f"NOT = {{ has_idea = {key} }}", compact(body, "available"), *locks)))
                cost = int(re.search(r"\bcost\s*=\s*(\d+)", body)[1])
                pic = re.search(r"picture = rt_badge_(\w+)", body)
                entry("rt_enact_" + key, "$"+key+"$", current + r"\n$" + key + "_desc$",
                      pic[1] if pic else icon, visible, "add_ideas = " + key, gate, cost)
    decisions.append("}")
    art = defaultdict(set)
    for pattern in ("rt_*.txt", "_economic.txt", "_manpower.txt"):
        for path in sorted((ROOT / "common/ideas").glob(pattern)):
            art["idea"].update(re.findall(r"picture = rt_badge_(\w+)", script(path)))
    art["decision"].update(badge_names)
    for fname in ("rt_grove_covenant", "rt_contingent_agreements", "SHU_slavery_laws", "SHU_lawless_slavery"):
        art["decision"].update(re.findall(r"icon = rt_badge_(\w+)", script(f"common/decisions/{fname}.txt")))
    sprites = ["spriteTypes = {"]
    for kind, names in art.items():
        for name in sorted(names):
            stem = ("small_" if kind == "decision" else "") + name
            sprites.extend(["\tspriteType = {", f'\t\tname = "GFX_{kind}_rt_badge_{name}"',
                            f'\t\ttexturefile = "gfx/interface/ideas/rt_laws/{stem}.dds"', "\t}"])
    sprites.append("}")
    return {"common/decisions/categories/rt_legislation.txt": category,
            "common/decisions/rt_legislation.txt": decisions,
            "common/scripted_localisation/rt_legislation.txt": texts,
            "localisation/english/rt_legislation_l_english.yml": loc,
            "interface/rt_law_badges.gfx": sprites}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for path, lines in build().items():
        target = ROOT / path
        encoding = "utf-8-sig" if path.endswith(".yml") else "utf-8"
        data = "\n".join(lines) + "\n"
        if args.check:
            if target.read_text(encoding=encoding) != data:
                raise SystemExit(f"Out of date: {path}")
        else:
            target.write_text(data, encoding=encoding, newline="\n")
        print(path, len(lines))

