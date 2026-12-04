"""Bind OWB-only coring identities through explicit preview registrations."""

import re
from functools import lru_cache

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import SOURCE
from owb_enclave_research import LEGACY


IDENTITY_FILE = "common/scripted_effects/owb_coring_identity.txt"
TOKEN_FILE = "common/synchronized_dynamic_tokens/zz_owb_coring_tokens.txt"
PREFIX = "owb_coring_source_"
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|#[^\r\n]*|[={}<>]|[^\s={}<>#"]+')
TAG = re.compile(r"[A-Z][A-Z0-9]{2}")
GEOGRAPHY = {"state", "region", "is_in_strategic_region"}
STATE_TARGETS = {"owns_state", "has_full_control_of_state", "controls_state"}
COUNTRY_TARGETS = {"is_core_of", "is_claimed_by", "is_owned_by", "is_controlled_by",
                   "is_owned_and_controlled_by", "country_exists"}
COUNTRY_EFFECTS = {"add_core_of", "remove_core_of", "add_claim_by", "remove_claim_by",
                   "set_state_owner", "set_state_controller"}
TRIGGER_BLOCKS = {"limit", "trigger", "visible", "available", "allowed", "ai_check",
                  "ai_enabled", "ai_check_scope", "ai_will_do", "ai_research_weights",
                  "on_research_complete_limit", "triggers", "hidden_trigger", "custom_trigger_tooltip"}
LOGIC = {"AND", "NOT", "NOR", "XOR"}
COSMETICS = ("MCA_USA", "RRG_rosado", "SHA_cosmetic")
CORING_FOCUS_SOURCES = (
    "common/scripted_triggers/coring_button_scripted_triggers.txt",
    "common/scripted_effects/on_core_scripted_effects.txt",
    "common/scripted_localisation/coring_button_scripted_loc.txt",
)


@lru_cache(maxsize=1)
def source_map():
    """Resolve the source state, strategic region, and physical coastline relationships."""
    def region_data(path, block):
        body = dict(direct_blocks(strip_comments(path.read_text("utf-8-sig"))))[block]
        identity = int(re.search(r'(?m)^\s*id\s*=\s*(\d+)', body)[1])
        provinces = dict(direct_blocks(body))["provinces"]
        return identity, tuple(map(int, provinces.split()))

    land_coast = set()
    for row in (SOURCE / "map/definition.csv").read_text("utf-8-sig").splitlines():
        fields = row.split(";")
        if len(fields) >= 6 and fields[4:6] == ["land", "true"]:
            land_coast.add(int(fields[0]))
    regions = {}
    region_ids = set()
    for path in (SOURCE / "map/strategicregions").glob("*.txt"):
        region, provinces = region_data(path, "strategic_region")
        region_ids.add(region)
        for province in provinces:
            regions.setdefault(province, set()).add(region)

    states = {}
    for path in (SOURCE / "history/states").glob("*.txt"):
        state, provinces = region_data(path, "state")
        membership = set.intersection(*(regions.get(province, set()) for province in provinces))
        if state in states:
            raise ValueError(f"Duplicated source state registration {state}")
        states[state] = (membership, bool(land_coast.intersection(provinces)))
    return states, region_ids


@lru_cache(maxsize=1)
def source_tags():
    tags = set()
    for root in (SOURCE, LEGACY):
        for path in (root / "common/country_tags").glob("*.txt"):
            script = strip_comments(path.read_text("utf-8-sig"))
            tags.update(re.findall(r'(?m)^\s*([A-Z][A-Z0-9]{2})\s*=\s*"countries/', script))
    return tags


@lru_cache(maxsize=1)
def source_focuses():
    return {
        focus
        for root in (SOURCE, LEGACY)
        for path in (root / "common/national_focus").glob("*.txt")
        for focus in re.findall(r'(?m)^\s*id\s*=\s*"?(\w+)', path.read_text("utf-8-sig"))
    }


@lru_cache(maxsize=1)
def source_focus_trees():
    """Return source focus-tree IDs without importing any source tree routes."""
    result = set()
    pattern = re.compile(r'(?m)^\s*focus_tree\s*=\s*\{\s*(?:\r?\n\s*)?id\s*=\s*"?([\w.]+)')
    for root in (SOURCE, LEGACY):
        for path in (root / "common/national_focus").glob("*.txt"):
            result.update(pattern.findall(path.read_text(encoding="utf-8-sig", errors="replace")))
    return result


def country_flag(tag, original=False):
    if tag not in source_tags():
        raise ValueError(f"Unknown source country identity {tag}")
    return f"{PREFIX}{'original_' if original else ''}tag_{tag}"


def state_registration(source_state):
    """Generate an explicit source identity effect for the caller's chosen state scope."""
    states, _ = source_map()
    regions, coastal = states[int(source_state)]
    if len(regions) != 1:
        raise ValueError(f"OWB state {source_state} lacks a unique strategic region: {regions}")
    region, = regions
    coast = f"set_state_flag = {PREFIX}coastal" if coastal else ""
    return f'''if = {{
        limit = {{
            NOT = {{ has_state_flag = {PREFIX}state_registered }}
            NOT = {{ has_event_target = {PREFIX}state_target_{source_state} }}
        }}
        set_state_flag = {PREFIX}state_registered
        set_state_flag = {PREFIX}state_{source_state}
        set_state_flag = {PREFIX}region_{region}
        {coast}
        save_global_event_target_as = {PREFIX}state_target_{source_state}
    }}'''


def country_registration(tag, original=None):
    """Compile ordinary HOI4 effects; scripted-effect argument blocks are unsupported."""
    original = tag if original is None else original
    current_flag = country_flag(tag)
    original_flag = country_flag(original, True)
    return f'''if = {{
        limit = {{
            NOT = {{ has_country_flag = {PREFIX}country_registered }}
            NOT = {{ has_event_target = {PREFIX}country_{tag} }}
        }}
        set_country_flag = {PREFIX}country_registered
        set_country_flag = {current_flag}
        set_country_flag = {original_flag}
        save_global_event_target_as = {PREFIX}country_{tag}
    }}'''


def guarded(target, expression, context):
    if context == "trigger":
        return f"AND = {{ has_event_target = {target} {expression} }}"
    return f"if = {{ limit = {{ has_event_target = {target} }} {expression} }}"


def rewrite_game_identities(text, *, context="trigger", source_geography=False):
    """Rewrite only typed identity references, keeping scope depth and every source predicate."""
    if context not in {"trigger", "effect"}:
        raise ValueError(f"Unknown coring rewrite context {context}")
    tokens = [match for match in TOKEN.finditer(text) if not match[0].startswith("#")]
    stack = []
    edits = []
    scope_at = context

    def scalar(key, value):
        bare = value.strip('"')
        if key in {"tag", "original_tag"} and TAG.fullmatch(bare):
            return f"has_country_flag = {country_flag(bare, key == 'original_tag')}"
        if key == "has_cosmetic_tag":
            if bare not in COSMETICS:
                raise ValueError(f"Unknown source coring cosmetic {bare}")
            return f"has_country_flag = {PREFIX}cosmetic_{bare}"
        if key == "has_completed_focus":
            if bare not in source_focuses():
                raise ValueError(f"Unknown source coring focus {bare}")
            return f"has_country_flag = {PREFIX}focus_{bare}"
        if key == "has_focus_tree":
            if bare not in source_focus_trees():
                raise ValueError(f"Unknown source focus tree {bare}")
            return f"has_country_flag = {PREFIX}focus_tree_{bare}"
        if key in GEOGRAPHY and bare.isdigit():
            states, region_ids = source_map()
            kind = "state" if key == "state" else "region"
            if int(bare) not in (states if kind == "state" else region_ids):
                raise ValueError(f"Unknown OWB {kind} {bare}")
            return f"has_state_flag = {PREFIX}{kind}_{bare}"
        if source_geography and key == "is_coastal" and bare in {"yes", "no"}:
            flag = f"has_state_flag = {PREFIX}coastal"
            return (f"AND = {{ has_state_flag = {PREFIX}state_registered {flag} }}" if bare == "yes" else
                    f"AND = {{ has_state_flag = {PREFIX}state_registered NOT = {{ {flag} }} }}")
        if (key in COUNTRY_TARGETS or key in COUNTRY_EFFECTS) and TAG.fullmatch(bare):
            country_flag(bare)
            target = f"{PREFIX}country_{bare}"
            return guarded(target, f"{key} = event_target:{target}", scope_at)
        if key in STATE_TARGETS and bare.isdigit():
            if int(bare) not in source_map()[0]:
                raise ValueError(f"Unknown OWB state target {bare}")
            target = f"{PREFIX}state_target_{bare}"
            return guarded(target, f"{key} = event_target:{target}", scope_at)
        if re.fullmatch(r"[A-Z][A-Z0-9]{2}\.\w+", bare):
            raise ValueError(f"Review dotted coring identity {bare}")
        if TAG.fullmatch(bare):
            raise ValueError(f"Review coring identity used as {key} = {bare}")
        return None

    for index, token in enumerate(tokens):
        if token[0] == "{":
            key = tokens[index - 2][0] if index > 1 and tokens[index - 1][0] == "=" else ""
            parent = stack[-1][0] if stack else ""
            target = None
            if TAG.fullmatch(key) and key not in LOGIC:
                # OWNER, ROOT, THIS, PREV and the Boolean operators remain actual scopes.
                country_flag(key)
                target = f"{PREFIX}country_{key}"
            elif key.isdigit() and parent not in {"random_list", "random_list_with_scope"}:
                if int(key) not in source_map()[0]:
                    raise ValueError(f"Unknown OWB state scope {key}")
                target = f"{PREFIX}state_target_{key}"
            if target:
                translated = guarded(target, f"event_target:{target} = {{", scope_at)
                edits.append((tokens[index - 2].start(), token.end(), translated[:-2]))
            stack.append((key, scope_at, target is not None))
            if key in TRIGGER_BLOCKS or key.endswith(("_visible", "_enabled")):
                scope_at = "trigger"
        elif token[0] == "}":
            if not stack:
                raise ValueError("Unbalanced source coring block")
            _, scope_at, close_scope = stack.pop()
            if close_scope:
                edits.append((token.end(), token.end(), " }"))
        elif index > 1 and tokens[index - 1][0] == "=":
            key = tokens[index - 2][0]
            translated = scalar(key, token[0])
            if translated is not None:
                edits.append((tokens[index - 2].start(), token.end(), translated))

    if stack:
        raise ValueError("Unclosed source coring block")
    for start, end, replacement in reversed(edits):
        text = text[:start] + replacement + text[end:]
    return text


def add_coring_tokens(outputs, tokens):
    """Merge a caller's additional synchronized tokens without depending on build order."""
    existing = strip_comments(outputs.get(TOKEN_FILE, b"").decode("utf-8-sig")).split()
    combined = set(existing) | set(tokens)
    if invalid := {value for value in combined if not re.fullmatch(r"[a-zA-Z0-9_]+", value)}:
        raise ValueError(f"Invalid coring synchronized tokens: {sorted(invalid)}")
    outputs[TOKEN_FILE] = (
        "# OWB coring identities and their synchronized dependencies.\n"
        + "\n".join(sorted(combined)) + "\n"
    ).encode()


def build_coring_identity(outputs):
    states, regions = source_map()
    focus_ids = {
        focus
        for path in CORING_FOCUS_SOURCES
        for focus in re.findall(r'\bhas_completed_focus\s*=\s*"?(\w+)',
                                strip_comments((SOURCE / path).read_text("utf-8-sig")))
    }
    # Source tooltip branches may be emitted either before or after this helper.
    # Include any additional focus references already present in emitted coring files.
    focus_ids.update(
        focus
        for relative, data in outputs.items()
        if "coring" in relative and relative.endswith(".txt") and relative != TOKEN_FILE
        for focus in re.findall(rf"\b{PREFIX}focus_(\w+)\b", strip_comments(data.decode("utf-8-sig")))
    )
    if missing := focus_ids - source_focuses():
        raise ValueError(f"Unresolved coring source focuses: {sorted(missing)}")
    focus_tree_ids = {
        tree
        for relative, data in outputs.items()
        if relative.endswith(".txt")
        for tree in re.findall(rf"\bhas_country_flag\s*=\s*{PREFIX}focus_tree_(\w+)",
                               strip_comments(data.decode("utf-8-sig")))
    }
    if missing := focus_tree_ids - source_focus_trees():
        raise ValueError(f"Unresolved source focus trees: {sorted(missing)}")
    tokens = {
        f"{PREFIX}country_registered", f"{PREFIX}state_registered", f"{PREFIX}coastal",
        *(f"{PREFIX}{kind}_{tag}" for tag in source_tags() for kind in ("tag", "original_tag", "country")),
        *(f"{PREFIX}{kind}_{state}" for state in states for kind in ("state", "state_target")),
        *(f"{PREFIX}region_{region}" for region in regions),
        *(f"{PREFIX}cosmetic_{cosmetic}" for cosmetic in COSMETICS),
        *(f"{PREFIX}focus_{focus}" for focus in focus_ids),
        *(f"{PREFIX}focus_tree_{tree}" for tree in source_focus_trees()),
    }
    add_coring_tokens(outputs, tokens)

    # Export literal, no-argument helpers. All registration arguments are compiled
    # in Python rather than passed through unsupported HOI4 effect argument blocks.
    reset_cosmetic = "\n".join(f"        clr_country_flag = {PREFIX}cosmetic_{key}" for key in COSMETICS)
    effects = ["# Literal source identity effects. Invoke named helpers with = yes.\n",
               "owb_coring_register_source_country_ARM = {\n" + country_registration("ARM") + "\n}\n",
               "owb_coring_register_source_state_429 = {\n" + state_registration(429) + "\n}\n"]
    for focus in sorted(focus_ids):
        effects.append(f'''owb_coring_record_source_focus_{focus} = {{
    if = {{ limit = {{ has_country_flag = {PREFIX}country_registered }}
        set_country_flag = {PREFIX}focus_{focus}
    }}
}}''')
    clear_trees = "\n".join(f"    clr_country_flag = {PREFIX}focus_tree_{tree}" for tree in sorted(source_focus_trees()))
    effects.append("owb_coring_clear_source_focus_tree = {\n" + clear_trees + "\n}")
    for tree in sorted(source_focus_trees()):
        effects.append(f'''owb_coring_record_source_focus_tree_{tree} = {{
    if = {{ limit = {{ has_country_flag = {PREFIX}country_registered }}
        owb_coring_clear_source_focus_tree = yes
        set_country_flag = {PREFIX}focus_tree_{tree}
    }}
}}''')
    for cosmetic in COSMETICS:
        effects.append(f'''owb_coring_record_source_cosmetic_{cosmetic} = {{
    if = {{ limit = {{ has_country_flag = {PREFIX}country_registered }}
{reset_cosmetic}
        set_country_flag = {PREFIX}cosmetic_{cosmetic}
    }}
}}''')
    outputs[IDENTITY_FILE] = ("\n\n".join(effects) + "\n").encode("utf-8")
