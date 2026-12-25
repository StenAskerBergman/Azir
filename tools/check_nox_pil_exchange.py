from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def block(text, pattern):
    match = re.search(pattern + r"\s*=\s*\{", text)
    assert match, pattern
    start = text.index("{", match.start())
    depth = 0
    for pos in range(start, len(text)):
        depth += (text[pos] == "{") - (text[pos] == "}")
        if depth == 0:
            return text[start:pos + 1]
    raise AssertionError(pattern + " is unclosed")


def main():
    decisions = (ROOT / "common/decisions/NOX_baseline_pil_exchange.txt").read_text(encoding="utf-8-sig")
    events = (ROOT / "events/NOX_baseline_pil_exchange.txt").read_text(encoding="utf-8-sig")
    effects = (ROOT / "common/scripted_effects/NOX_trifarix_effects.txt").read_text(encoding="utf-8-sig")
    loc = (ROOT / "localisation/english/NOX_baseline_pil_exchange_l_english.yml").read_text(encoding="utf-8-sig")
    focus = (ROOT / "common/national_focus/NOX_noxus_focus.txt").read_text(encoding="utf-8-sig")
    offer = block(decisions, r"NOX_baseline_offer_piltover")
    fallback = block(decisions, r"NOX_baseline_pil_domestic_work")
    assert "PLT = { exists = yes has_capitulated = no" in offer and "has_war_with = PLT" in offer
    assert offer.count("has_capitulated = no") == 2
    for tag in ("NOX", "PLT"):
        assert f"capital_scope = {{ is_controlled_by = {tag} }}" in offer
    assert "flag = NOX_baseline_pil_pending days = 30" in offer
    assert "NOT = { has_country_flag = NOX_baseline_pil_pending }" in fallback
    assert "set_country_flag = NOX_baseline_pil_closed" in fallback
    acceptance = events.split("name = nox_baseline_pil.1.a", 1)[1].split("name = nox_baseline_pil.1.b", 1)[0]
    assert "has_country_flag = NOX_baseline_pil_pending" in acceptance
    assert acceptance.count("has_capitulated = no") == 2
    for tag in ("NOX", "PLT"):
        assert f"capital_scope = {{ is_controlled_by = {tag} }}" in acceptance
    assert "NOT = { has_country_flag = NOX_baseline_pil_closed }" in acceptance
    assert "set_country_flag = NOX_baseline_pil_exchange_success" in acceptance
    assert "clr_country_flag = NOX_baseline_pil_pending" in acceptance
    assert "has_country_flag = NOX_baseline_pil_exchange_success" in effects
    assert "NOT = { has_country_flag = NOX_baseline_pil_open }" in effects
    assert re.search(r"id\s*=\s*NOX_the_city_of_progress(?:(?!\bid\s*=).)*set_country_flag\s*=\s*NOX_baseline_pil_open", focus, re.S)
    for key in re.findall(r"(?:title|desc|name)\s*=\s*(nox_baseline_pil\.\w+(?:\.\w+)*)", events):
        assert re.search(r"^\s*" + re.escape(key) + r":\d", loc, re.M), key
    print("PASS: PLT offer, exclusive fallback, exchange receipt and legacy milestone gates (static)")


if __name__ == "__main__":
    main()
