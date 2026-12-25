from pathlib import Path
from check_nox_baseline import decision, event


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


effect = read("common/scripted_effects/NOX_charter_chamber.txt")
notice = event(read("events/NOX_charter_signatories.txt"), "nox_charter_signatories.1")
roll = decision(read("common/decisions/NOX_charter_signatories.txt"), "NOX_charter_read_signatories")
loc = read("localisation/english/NOX_charter_signatories_l_english.yml")
for province in ("del", "war"):
    attendee = f"NOX_charter_attendee_{province}"
    signatory = f"NOX_charter_signatory_{province}"
    assert f"set_country_flag = {attendee}" in effect
    assert f"set_country_flag = {signatory}" in effect
    assert f"has_country_flag = NOX_charter_{province}_waiver_signed" in effect
    assert f"trigger = {{ has_country_flag = {signatory} }}" in notice
    assert f"trigger = {{ has_country_flag = {attendee} NOT = {{ has_country_flag = {signatory} }} }}" in notice
    assert f"trigger = {{ NOT = {{ has_country_flag = {attendee} }} }}" in notice
    for ending in ("signed", "attended", "empty"):
        assert f"nox_charter_signatories.{province}_{ending}:" in loc
assert "has_country_flag = NOX_charter_chamber_installed" in roll
assert "id = nox_charter_signatories.1" in roll
assert "id = nox_charter_signatories.1 days = 1" in effect
assert effect.index("has_country_leader = { character = NOX_chamber_of_stewards ruling_only = yes }") < effect.index("set_country_flag = NOX_charter_attendee_del")
print("Charter roll source checks pass; event display and timing require native verification.")
