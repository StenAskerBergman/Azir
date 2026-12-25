"""Focused source checks; not an HOI4 parser or gameplay test."""
from check_nox_baseline import read, focus, event, block


def main():
    tree = read("common/national_focus/NOX_noxus_focus.txt")
    choice = event(read("events/NOX_baseline_estates.txt"), "nox_estates_baseline.1")
    anchor = focus(tree, "NOX_settle_the_darkwill_loyalists")
    assert "country_event = { id = nox_estates_baseline.1 }" in anchor
    assert "NOX_trifarix_gain_might_5 = yes" in anchor
    assert "add_stability = 0.05" not in anchor
    review = block(choice, r"option\s*=\s*\{\s*name\s*=\s*nox_estates_baseline\.1\.review\b")
    seize = block(choice, r"option\s*=\s*\{\s*name\s*=\s*nox_estates_baseline\.1\.confiscate\b")
    for option in (review, seize):
        assert "NOT = { has_country_flag = NOX_baseline_estates_resolved }" in option
        assert "set_country_flag = NOX_baseline_estates_resolved" in option
    assert "add_stability = 0.05" in review
    assert "add_political_power = 50" in seize and "set_country_flag = NOX_baseline_estates_coercion" in seize
    assert "has_country_flag = NOX_baseline_estates_resolved" in block(choice, r"option\s*=\s*\{\s*name\s*=\s*nox_estates_baseline\.1\.already\b")
    assert "GFX_report_event_generic_parliament" in choice
    loc = read("localisation/english/NOX_baseline_estates_l_english.yml")
    for suffix in ("t", "d", "review", "confiscate", "already"):
        assert f"nox_estates_baseline.1.{suffix}:" in loc
    print("PASS: Darkwill estate choice, receipts, focus hook and localization (static)")


if __name__ == "__main__":
    main()
