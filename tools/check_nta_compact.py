"""Source checks only. Run from any directory with python -B."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def script(path):
    source = (ROOT / path).read_text(encoding="utf-8-sig")
    assert source.count("{") == source.count("}"), path
    return " ".join(source.split())


focus = script("common/national_focus/NTA_focus.txt")
events = script("events/NTA_compact.txt")
triggers = script("common/scripted_triggers/NTA_compact.txt")
ending = script("events/NTA_road.txt")
cleanup = script("common/scripted_effects/NTA_diplomacy_effects.txt")
loc = (ROOT / "localisation/english/NTA_road_l_english.yml").read_text(encoding="utf-8-sig")

invite, compact = focus.split("id = NTA_invite ", 1)[1].split("id = NTA_compact ", 1)
assert "limit = { NTA_compact_eligible = yes } set_country_flag = NTA_compact_pending" in invite
assert "id = nta_compact.2 days = 30" in invite
assert "RSW = { country_event = { id = nta_compact.1 } }" in invite
assert "available = { NOT = { has_country_flag = NTA_compact_pending } }" in compact
assert "clr_country_flag = NTA_compact_pending" in cleanup
assert triggers.count("exists = yes is_subject = no has_capitulated = no") == 2
assert "is_neighbor_of = NTA NOT = { has_war_with = NTA }" in triggers
for tag in ("NTA", "RSW"):
    assert f"has_military_access_to = {tag}" in triggers
assert not re.search(r"\b(?:\w*faction\w*|puppet|annex_country|declare_war_on)\s*=", events + invite)
refuse, rest = events.split("name = nta_compact.1.a")
accept, deadline = rest.split("id = nta_compact.2")
for branch in (refuse, accept, deadline):
    assert branch.index("has_country_flag = NTA_compact_pending") < branch.index("clr_country_flag = NTA_compact_pending")
    assert "limit = { NTA_compact_eligible = yes }" in branch
    assert "set_country_flag = NTA_compact_invalidated" in branch
    assert "country_event = { id = nta_compact.3 }" in branch
assert events.count("give_military_access =") == 2
assert accept.index("clr_country_flag = NTA_compact_pending") < accept.index("limit = { NTA_compact_eligible = yes }") < accept.index("give_military_access = RSW") < accept.index("give_military_access = NTA")
assert "set_country_flag = NTA_compact_refused" in refuse
assert "set_country_flag = NTA_compact_expired" in deadline
for outcome in ("current", "lost", "unavailable", "refused", "expired", "invalidated"):
    key = f"nta_road.3.compact_{outcome}"
    assert key in ending and key in events and loc.count(f" {key}:") == 1
for key in re.findall(r"(?:title|name|desc) = (nta_compact[.\w]+)", events):
    assert loc.count(f" {key}:") == 1
print("PASS Notai compact source checks: offer, reply guards, access, deadline, cleanup and six outcomes")
