from pathlib import Path
from check_nox_baseline import focus


def read(path):
    return Path(path).read_text(encoding="utf-8-sig")


tree = read("common/national_focus/NIO_politics.txt")
verdicts = focus(tree, "NIO_public_verdicts")
appeals = focus(tree, "NIO_appeals_board")
review = focus(tree, "NIO_civilian_review")
assert "prerequisite = { focus = NIO_garrison_courts }" in verdicts
assert "prerequisite = { focus = NIO_public_verdicts }" in appeals
for node in (verdicts, appeals):
    assert node.count("has_country_flag = NIO_officer_judgments_public") == 2
    assert node.count("NOT = { has_country_flag = NIO_officer_privilege }") == 2
    assert "cancel_if_invalid = yes" in node
assert "add_stability = 0.02" in verdicts and "add_political_power = 20" in appeals
assert "set_country_flag = NIO_officer_appeals_board" in appeals
assert "set_country_flag = NIO_officer_judgments_public" not in verdicts
assert "NIO_officer_appeals_board" not in read("common/scripted_triggers/NIO_civilian_registry.txt")
for term in ("cost = 10", "has_war = no", "has_country_flag = NIO_officer_privilege", "NOT = { has_country_flag = NIO_officer_review_active }", "NOT = { has_political_power < 40 }", "cancel_if_invalid = yes", "add_political_power = -40", "clr_country_flag = NIO_officer_privilege", "set_country_flag = NIO_officer_judgments_public", "NIO_civilian_review_payment_due"):
    assert term in review
decisions = read("common/decisions/NIO_civilian_judgments.txt")
assert "focus_progress = { focus = NIO_civilian_review progress > 0 }" in decisions
assert "NIO_civilian_review_pay_due" in decisions and "cost = 40 fire_only_once = no" in decisions
print("NIO public courts focus source checks pass; focus layout and timing require native verification.")
