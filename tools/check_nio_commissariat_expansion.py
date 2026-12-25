from pathlib import Path
from check_nox_baseline import focus
s=Path("common/national_focus/NIO_politics.txt").read_text(encoding="utf-8-sig")
a=focus(s,"NIO_imperial_auditors")
assert "is_subject_of = NOX" in a and "has_idea = NIO_imperial_commissariat" in a and "swap_ideas" in a
b=focus(s,"NIO_station_pay")
assert "NIO_hold_the_existing_posts" in b and "NIO_imperial_auditors" in b and "add_manpower = 400" in b
assert "id = NIO_campaign_manifest" not in s
h=Path("common/on_actions/NIO_commissariat_expansion.txt").read_text(encoding="utf-8")
assert "NOT = { is_subject_of = NOX }" in h and "remove_ideas = NIO_commissariat_reformed" in h
print("NIO integrated commissariat source checks pass; campaign and native behavior remain open.")
