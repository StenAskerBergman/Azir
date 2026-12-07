"""Give the OWB economy Runeterra currencies instead of Fallout ones.

Each OWB currency is a hidden idea "slot" with its own modifiers, coin display
and text icon. The adapter keeps every slot's modifiers and art bindings, renames
the slot to a Runeterra currency, assigns it to realms by original tag, and
rewrites its name and tooltip. Tooltip modifier lines are generated from the idea
itself so the displayed numbers cannot drift from the effect.

Lore basis (Universe pages on wiki.leagueoflegends.com, checked 7 December 2026):
Piltover and Zaun list Golden Hexes, Silver Cogs and Bronze Washers; Bilgewater
lists Golden Krakens and Silver Serpents; Shurima lists Securi; the Shadow Isles
list Souls (modern); the Freljord is "possibly barter" and Targon "possibly barter
or gems". Demacia, Noxus, Ionia and Ixtal are "Unknown": their names below are
placeholders for the author to confirm. Targon and Ixtal have no OWB slot, so their
currencies are new slots cloned from the Securi slot's wiring with their own
modifiers. Bandle Buttons replaces OWB's BAWLS Guarana joke currency; it is still
granted only by caps_flavor_events.20, whose OWB event targets no Runeterra realm has.
"""
from __future__ import annotations

from dataclasses import dataclass
import re

from owb_economy_runtime import assignments

IDEAS = "common/ideas/azir_owb_economy_gov_economic.txt"
INIT_EFFECTS = "common/scripted_effects/owb_research_caps.txt"
SELECTORS = "common/scripted_localisation/azir_owb_economy_caps_scripted_localization.txt"
DEFAULT_SLOT = "genericcap"


@dataclass(frozen=True)
class Currency:
    slot: str          # OWB idea suffix after "currency"
    ident: str         # new idea ID
    name: str
    lore: str
    tags: tuple = ()   # original tags that use it; empty for the default and event-only slots
    canon: bool = True
    template: str = ""     # OWB slot to clone when this is a new slot
    modifiers: tuple = ()  # (modifier, value) pairs for a new slot
    granted_by: str = ""   # event that grants an untagged, non-default slot


CURRENCIES = (
    Currency("genericcap", "currency_mixed_coinage", "Mixed Coinage",
             "Away from the great mints, trade runs on whatever metal crosses the border: clipped hexes, "
             "stray krakens, old Shuriman gold and plain hacksilver weighed on a merchant's scale. Any coin "
             "is good coin if the scale agrees.", canon=False),
    Currency("ncrdollar", "currency_golden_hexes", "Golden Hexes",
             "Piltover strikes Golden Hexes, Silver Cogs and Bronze Washers, and the tolls of the Hexgate keep "
             "them moving. Wherever ships pass between the oceans, a Piltovan coin is taken at its face value.",
             ("PLT",)),
    Currency("texdollar", "currency_cogs_and_washers", "Cogs and Washers",
             "Zaun spends the same Silver Cogs and Bronze Washers as the city above, but rarely sees a Golden "
             "Hex. Chem-barons pay their crews in lesser coin and wring every scrap of value from what the "
             "Undercity produces.", ("ZAU",)),
    Currency("chargecard", "currency_krakens_and_serpents", "Krakens and Serpents",
             "Bilgewater's Golden Krakens and Silver Serpents honour the creatures of the deep. On the Slaughter "
             "Docks almost anything can be bought, and sooner or later the coin of every harbour washes up there.",
             ("BLG",)),
    Currency("peso", "currency_securi", "Securi",
             "Securi bearing the Sun Disc circulated across Shurima long before the Fall, and hoards of them "
             "still surface from the sands. Oasis towns, desert kingdoms and raiders alike reckon wealth in "
             "Securi, and every coin recalls the empire that minted it.",
             ("SHU", "NAZ", "SHK", "XER", "NAS", "GWS", "GES", "GSD", "JGL", "RAI", "WRL")),
    Currency("cesdenarius", "currency_noxian_marks", "Noxian Marks",
             "Noxus pays its warhosts in coin struck under the Empire's authority and spends little on "
             "anything else. Conquered provinces adopt the Mark quickly, tribute flows to the capital, and "
             "lean ledgers keep the war machine fed.",
             ("NOX", "NIO", "BLZ", "DEL", "TRS", "UZR", "WAR"), canon=False),
    Currency("cad", "currency_demacian_crowns", "Demacian Crowns",
             "Demacia mints its silver crowns under royal warrant and trusts little that comes from beyond its "
             "petricite walls. The coin is honest and stable, but foreign merchants find the kingdom's markets "
             "hard to enter.", ("DEM", "MRE"), canon=False),
    Currency("usd", "currency_ionian_provincial_coin", "Ionian Provincial Coin",
             "Ionia has never had a single treasury. Each province, monastery and village keeps its own measure "
             "of worth, and much exchange is settled in goods and obligations rather than metal.",
             ("ION", "BHL", "SXN", "HJO", "ZHY"), canon=False),
    Currency("driedcacaobean", "currency_freljord_barter", "Freljordian Barter",
             "Few Freljord tribes keep coin. Furs, iron, salt and livestock change hands between holds, and a "
             "chieftain's wealth is counted in what the tribe can carry. Barter keeps every useful thing in "
             "use, though quarrels over its worth are common.", ("AVA", "WIN", "URS", "FRO")),
    Currency("computerchip", "currency_bound_souls", "Bound Souls",
             "Since the Ruination the Shadow Isles have had no use for gold. What the Black Mist values is the "
             "souls it gathers, and the dead bargain with the living only on their own terms.", ("SHI",)),
    Currency("targon", "currency_mountain_gemstones", "Mountain Gemstones",
             "Targon's clans have little use for minted coin. Cut stones carried down from the high slopes "
             "settle debts in Rakkor halls and Solari temples alike, and lowland traders know a Targonian gem "
             "is worth the climb.", ("TAR",), template="peso",
             modifiers=(("caps_flat_income_modifier", "8"), ("stability_factor", "0.05"),
                        ("trade_opinion_factor", "-0.05"))),
    Currency("ixtal", "currency_ixtali_jade", "Ixtali Jade",
             "Ixtal keeps its wealth behind its jungle walls. The ruling houses measure worth in carved jade "
             "and elemental craft, trade sparingly with outsiders, and ask a high price for what little leaves "
             "the forest.", ("IXT",), canon=False, template="peso",
             modifiers=(("caps_flat_income_modifier", "8"), ("local_resources_factor", "0.04"),
                        ("trade_opinion_factor", "-0.08"))),
    Currency("bawlsguarana", "currency_bandle_buttons", "Bandle Buttons",
             "Yordles insist that a good button is worth more than any coin: it holds a coat together, it "
             "never rusts and it fits in a pocket. Nobody outside Bandle City understands the exchange rate, "
             "but the treasury somehow balances.", canon=False, granted_by="caps_flavor_events.20"),
)

# Modifier label, whether a negative value is good, and display style.
LABELS = {
    "caps_flat_income_modifier": ("Passive Income", False, "flat"),
    "stability_factor": ("Stability", False, "percent"),
    "war_support_factor": ("War Support", False, "percent"),
    "caps_income_modifier": ("Treasury Income", False, "percent"),
    "caps_expense_modifier": ("Treasury Expenses", True, "percent"),
    "caps_country_trade_modifier": ("Trade Tariffs", False, "percent"),
    "min_export": ("Minimum Export", True, "percent"),
    "trade_opinion_factor": ("Trade Opinion Factor", False, "percent"),
    "overlord_trade_cost_factor": ("Overlord Trade Cost", True, "percent"),
    "consumer_goods_expected_value": ("Consumer Goods", True, "percent"),
    "local_resources_factor": ("Resource Gain Efficiency", False, "percent"),
    "max_fuel_factor": ("Maximum Fuel", False, "percent"),
}


def _text(outputs, relative):
    raw = outputs[relative]
    return raw.decode("utf-8-sig", errors="surrogateescape"), raw.startswith(b"\xef\xbb\xbf")


def _store(outputs, relative, text, bom):
    outputs[relative] = text.encode("utf-8-sig" if bom else "utf-8", errors="surrogateescape")


def _currency_ideas(script):
    ideas = next(item.value for item in assignments(script) if item.key == "ideas")
    hidden = next(item.value for item in assignments(ideas[1:-1]) if item.key == "hidden_ideas")
    return {item.key: item.value for item in assignments(hidden[1:-1]) if item.key.startswith("currency")}


def _modifier_lines(idea_body):
    block = next((item.value for item in assignments(idea_body[1:-1]) if item.key == "modifier"), "{}")
    lines = []
    for item in assignments(block[1:-1]):
        if item.key not in LABELS:
            raise ValueError(f"No tooltip label for currency modifier {item.key}")
        label, lower_is_better, style = LABELS[item.key]
        value = float(item.value)
        good = (value < 0) if lower_is_better else (value > 0)
        shown = f"{value:+g}" if style == "flat" else f"{value * 100:+g}%"
        lines.append(f"   {label}: §{'G' if good else 'R'}{shown}§!")
    return lines


def _block_end(text, start):
    depth = 0
    for index in range(text.index("{", start), len(text)):
        depth += {"{": 1, "}": -1}.get(text[index], 0)
        if depth == 0:
            return index + 1
    raise ValueError("Unbalanced braces")


def _clone_slot(outputs, currency):
    """Copy a template slot's idea, selector branches, text and sprites to a new slot."""
    old, new = currency.template, currency.slot
    old_id = re.compile(rf"\bcurrency{old}(?![a-z0-9])")

    script, bom = _text(outputs, IDEAS)
    start = re.search(rf"(?m)^(\t+)currency{old} = \{{", script)
    if not start:
        raise ValueError(f"Template slot currency{old} is missing")
    end = _block_end(script, start.start())
    block = script[start.start():end]
    modifier = "".join(f"\n{start[1]}\t\t{key} = {value}" for key, value in currency.modifiers)
    clone = old_id.sub(f"currency{new}", block).replace(f"gov_idea_{old}", f"gov_idea_{new}")
    clone = re.sub(r"modifier = \{.*?\}", lambda _: f"modifier = {{{modifier}\n{start[1]}\t}}", clone, count=1, flags=re.S)
    _store(outputs, IDEAS, script[:end] + "\n" + clone + script[end:], bom)

    selectors, bom = _text(outputs, SELECTORS)
    clones, position = 0, 0
    while (match := re.compile(r"\n\ttext = \{").search(selectors, position)):
        end = _block_end(selectors, match.start())
        block = selectors[match.start():end]
        if old_id.search(re.sub(r"#.*", "", block)):
            copy = old_id.sub(f"currency{new}", block).replace(f'"capdisplay{old}', f'"capdisplay{new}')
            selectors = selectors[:end] + copy + selectors[end:]
            end += len(copy)
            clones += 1
        position = end
    if clones != 5:
        raise ValueError(f"Expected five selector branches for currency{old}, found {clones}")
    _store(outputs, SELECTORS, selectors, bom)

    sprites = {}
    for relative in [key for key in outputs if key.endswith(".gfx")]:
        text, bom = _text(outputs, relative)
        changed = False
        for match in list(re.finditer(r"(?m)^(\s*)spriteType = \{", text)):
            end = _block_end(text, match.start())
            block = text[match.start():end]
            name = re.search(r'name = "([^"]+)"', block)[1]
            texture = re.search(r'(?i)texturefile = "([^"]+)"', block)[1]
            stem = texture.rsplit("/", 1)[1]
            if name in (f"GFX_owb_economy_currency_{old}_text_icon", f"GFX_owb_economy_bottle_cap_display_{old}",
                        f"GFX_idea_owb_economy_gov_idea_{old}"):
                new_texture = texture[:-len(stem)] + stem.replace(old, new)
                outputs[new_texture] = outputs[texture]
                sprites[name] = name.replace(old, new)
                close = text.rstrip().rfind("}")  # keep the clone inside the file's spriteTypes container
                text = (text[:close].rstrip() + "\n\t" + block.lstrip().replace(name, sprites[name]).replace(texture, new_texture)
                        + "\n" + text[close:])
                changed = True
        if changed:
            _store(outputs, relative, text, bom)
    if len(sprites) != 3:
        raise ValueError(f"Expected three sprites for currency{old}, found {sorted(sprites)}")

    for relative in [key for key in outputs if key.startswith("localisation/") and key.endswith(".yml")]:
        text, bom = _text(outputs, relative)
        added = []
        for key in (f"capdisplay{old}", f"capdisplay{old}txt", f"currency{old}", f"currency{old}_info"):
            if line := re.search(rf"(?m)^\s*{key}:\d*\s*\".*$", text):
                copy = line[0].replace(key, key.replace(old, new), 1)
                for before, after in sprites.items():
                    copy = copy.replace(before.replace("GFX_", "", 1) if "text_icon" in before else before,
                                        after.replace("GFX_", "", 1) if "text_icon" in after else after)
                added.append(copy)
        if added:
            _store(outputs, relative, text.rstrip("\n") + "\n" + "\n".join(added) + "\n", bom)


def _assignment(default):
    branches = []
    for index, currency in enumerate(c for c in CURRENCIES if c.tags):
        keyword = "if" if index == 0 else "else_if"
        tags = " ".join(f"original_tag = {tag}" for tag in currency.tags)
        branches.append(
            f"\t{keyword} = {{\n\t\tlimit = {{ OR = {{ {tags} }} }}\n"
            f"\t\tswap_ideas = {{\n\t\t\tremove_idea = {default}\n\t\t\tadd_idea = {currency.ident}\n\t\t}}\n\t}}")
    return (f"\t# Runeterra currencies by realm (tools/owb_economy_currencies.py).\n"
            f"\tadd_ideas = {default}\n" + "\n".join(branches))


def adapt_currencies(outputs, existing_tags):
    """Rename and assign the currency slots in the generated overlay; return a report."""
    by_slot = {currency.slot: currency for currency in CURRENCIES}
    if len({c.ident for c in CURRENCIES}) != len(CURRENCIES) or len(by_slot) != len(CURRENCIES):
        raise ValueError("Currency slots and IDs must be unique")
    assigned = [tag for currency in CURRENCIES for tag in currency.tags]
    if len(assigned) != len(set(assigned)):
        raise ValueError("A realm is assigned more than one currency")
    if missing := sorted(set(assigned) - set(existing_tags)):
        raise ValueError(f"Currency realms do not exist in the load order: {missing}")
    if by_slot[DEFAULT_SLOT].tags:
        raise ValueError("The default currency is assigned to every other realm and lists no tags")

    for currency in CURRENCIES:
        if bool(currency.template) != bool(currency.modifiers):
            raise ValueError(f"{currency.ident} needs both a template and modifiers, or neither")
        if not currency.tags and currency.slot != DEFAULT_SLOT and not currency.granted_by:
            raise ValueError(f"{currency.ident} is never granted")
        if currency.template:
            _clone_slot(outputs, currency)

    script, bom = _text(outputs, IDEAS)
    ideas = _currency_ideas(script)
    if missing := sorted(f"currency{slot}" for slot in by_slot if f"currency{slot}" not in ideas):
        raise ValueError(f"OWB currency slots are missing: {missing}")
    modifiers = {currency.slot: _modifier_lines(ideas[f"currency{currency.slot}"]) for currency in CURRENCIES}

    # Replace the source-identity assignment with realm assignment before renaming IDs.
    effects, effects_bom = _text(outputs, INIT_EFFECTS)
    pattern = re.compile(r"\tadd_ideas = currencygenericcap\n.*?add_idea = currencytexdollar\s*\}\s*\}", re.S)
    if len(pattern.findall(effects)) != 1:
        raise ValueError("Expected exactly one OWB currency assignment in caps_country_initialize")
    _store(outputs, INIT_EFFECTS, pattern.sub(lambda _: _assignment(f"currency{DEFAULT_SLOT}"), effects), effects_bom)

    # GetCapType used short Fallout labels for three currencies; point them at the currency names.
    selectors, selectors_bom = _text(outputs, SELECTORS)
    for short, slot in (("ncrdollar", "ncrdollar"), ("cesdenarius", "cesdenarius"), ("genericcap", "genericcap")):
        selectors, count = re.subn(rf'localization_key = "{short}"', f'localization_key = "currency{slot}"', selectors)
        if not count:
            raise ValueError(f"GetCapType no longer uses the {short} label")
    _store(outputs, SELECTORS, selectors, selectors_bom)

    old_ids = re.compile(r"\bcurrency(" + "|".join(sorted(by_slot, key=len, reverse=True)) + r")(?![a-z0-9])")
    renamed = 0
    for relative in list(outputs):
        if not relative.endswith((".txt", ".yml", ".gui", ".gfx")):
            continue
        text, has_bom = _text(outputs, relative)
        text, count = old_ids.subn(lambda match: by_slot[match[1]].ident, text)
        if count:
            renamed += count
            _store(outputs, relative, text, has_bom)

    rewritten = 0
    for relative in [key for key in outputs if key.startswith("localisation/") and key.endswith(".yml")]:
        text, has_bom = _text(outputs, relative)
        for currency in CURRENCIES:
            info = "\\n".join(["Modifiers:", *modifiers[currency.slot]]) + "\\n\\n" + currency.lore
            for key, value in ((currency.ident, currency.name), (f"{currency.ident}_info", info)):
                text, count = re.subn(rf'(?m)^(\s*){re.escape(key)}:\d*\s*".*$',
                                      lambda match: f'{match[1]}{key}:0 "{value}"', text)
                rewritten += count
        _store(outputs, relative, text, has_bom)

    report = {currency.ident: {"name": currency.name,
                               "owb_slot": f"cloned from currency{currency.template}" if currency.template
                               else f"currency{currency.slot}",
                               "realms": list(currency.tags) or [currency.granted_by or "default"],
                               "lore_attested": currency.canon}
              for currency in CURRENCIES}
    return {"currencies": report, "renamed_references": renamed, "rewritten_localisation": rewritten}


def check_currencies(outputs):
    """Raise if a Fallout currency slot leaked through or a Runeterra currency lacks text."""
    text = "\n".join(raw.decode("utf-8-sig", errors="replace") for key, raw in outputs.items()
                     if key.endswith((".txt", ".yml", ".gui", ".gfx")))
    leaked = sorted(set(re.findall(r"\bcurrency(?:" + "|".join(c.slot for c in CURRENCIES) + r")(?![a-z0-9])", text)))
    if leaked:
        raise ValueError(f"OWB currency IDs remain after adaptation: {leaked}")
    ideas = _currency_ideas(outputs[IDEAS].decode("utf-8-sig"))
    localisation = "\n".join(raw.decode("utf-8-sig") for key, raw in outputs.items() if key.endswith(".yml"))
    for currency in CURRENCIES:
        if currency.ident not in ideas:
            raise ValueError(f"Currency idea {currency.ident} is not defined")
        for key in (currency.ident, f"{currency.ident}_info"):
            if not re.search(rf'(?m)^\s*{key}:0 "', localisation):
                raise ValueError(f"Currency text {key} is missing")
    effects = outputs[INIT_EFFECTS].decode("utf-8-sig")
    for currency in CURRENCIES:
        for tag in currency.tags:
            if f"original_tag = {tag}" not in effects:
                raise ValueError(f"{tag} is not assigned {currency.ident}")
    return len(CURRENCIES)
