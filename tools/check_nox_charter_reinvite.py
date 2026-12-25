from pathlib import Path
from check_nox_baseline import decision

def read(path):
    return Path(path).read_text(encoding="utf-8-sig")

trigger = read("common/scripted_triggers/NOX_charter_reinvite.txt")
for term in ("has_completed_focus = NOX_baseline_provincial_charter", "has_country_flag = NOX_charter_handover_unfinished", "NOX_charter_docket_clear = yes", "NOX_public_docket_clear = yes", "NOT = { has_country_flag = NOX_baseline_delegates_pending }", "NOT = { has_country_flag = NOX_charter_cooldown }"):
    assert term in trigger
for province in ("del", "war"):
    assert f"has_country_flag = NOX_baseline_{province}_delegate" in trigger
    assert f"clr_country_flag = NOX_baseline_{province}_delegate" in read("common/decisions/NOX_charter_reinvite.txt")
    assert f"clr_country_flag = NOX_charter_{province}_waiver_signed" in read("common/decisions/NOX_charter_reinvite.txt")
body = decision(read("common/decisions/NOX_charter_reinvite.txt"), "NOX_charter_reinvite_delegations")
for term in ("cost = 25", "days_re_enable = 90", "NOX_charter_reinvite_context = yes", "set_country_flag = NOX_baseline_delegates_pending", "id = nox_baseline.30 days = 1", "id = nox_baseline.31 days = 1", "id = nox_baseline.32 days = 30", "add_political_power = 25"):
    assert term in body
assert "set_country_flag = NOX_charter_del_waiver_signed" not in body
assert "set_country_flag = NOX_charter_war_waiver_signed" not in body
assert Path("localisation/english/NOX_charter_reinvite_l_english.yml").read_bytes().startswith(b"\xef\xbb\xbf")
print("Charter re-invitation source checks pass; event timing needs native verification.")
