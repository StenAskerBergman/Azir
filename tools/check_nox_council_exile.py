"""Static source and modeled interruption checks; not a native timing test."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def block(text, pattern):
    match = re.search(pattern + r"\s*=\s*\{", text)
    assert match, pattern
    start = text.index("{", match.start())
    depth = 0
    for pos in range(start, len(text)):
        depth += (text[pos] == "{") - (text[pos] == "}")
        if depth == 0:
            return text[start:pos + 1]
    raise AssertionError(pattern)


def tick(started, waiting, complete, valid):
    if not valid:
        return False, False, False
    if started and not waiting:
        return False, False, True
    return started, waiting, complete


def hearing_step(reviewed, hearing, council, displaced, request=False):
    # A recorded case survives changes of government; hearing authority does not.
    if not (council and displaced):
        hearing = False
    elif request and reviewed:
        hearing = True
    return reviewed, hearing


def main():
    decisions = read("common/decisions/NOX_baseline_council_settlement.txt")
    trigger = read("common/scripted_triggers/NOX_baseline_council_exile.txt")
    effect = read("common/scripted_effects/NOX_baseline_council_exile.txt")
    hooks = read("common/on_actions/NOX_baseline_council_exile.txt")
    loc = read("localisation/english/NOX_baseline_council_settlement_l_english.yml")
    rokrund = read("common/decisions/NOX_baseline_rokrund.txt")
    for text in (decisions, trigger, effect, hooks):
        assert text.count("{") == text.count("}")
    start = block(decisions, r"NOX_council_begin_rokrund_exile")
    rehearing = block(decisions, r"NOX_council_hear_rokrund_exile")
    archive = block(rokrund, r"NOX_rokrund_archive_in_exile")
    ending = block(decisions, r"NOX_baseline_council_settlement")
    for requirement in ("NOX_council_rokrund_exile_valid = yes", "NOX_council_exile_started", "NOX_council_exile_complete", "flag = NOX_council_exile_wait days = 180"):
        assert requirement in start
    for requirement in ("NOT = { 171 = { is_owned_and_controlled_by = ROOT } }", "has_capitulated = no", "has_country_leader = { character = swainn ruling_only = yes }", "NOX_trifarix_mechanic_active = yes", "NOX_baseline_emergency_council", "NOX_baseline_sealed_cabinet", "NOX_baseline_provincial_charter"):
        assert requirement in trigger
    assert "has_country_flag = NOX_council_exile_hearing" in trigger
    assert "set_country_flag = NOX_council_exile_hearing" not in archive
    assert "set_country_flag = NOX_rokrund_case_reviewed" in archive
    assert "has_country_flag = NOX_rokrund_case_reviewed" in rehearing
    assert "NOT = { 171 = { is_owned_and_controlled_by = ROOT } }" in rehearing
    assert "set_country_flag = NOX_council_exile_hearing" in rehearing
    assert "NOT = { NOX_council_rokrund_exile_conditions = yes }" in effect
    assert "clr_country_flag = NOX_council_exile_hearing" in effect
    assert effect.index("clr_country_flag = NOX_council_exile_hearing") < effect.index("NOT = { NOX_council_rokrund_exile_valid = yes }")
    for flag in ("started", "wait", "complete"):
        assert f"clr_country_flag = NOX_council_exile_{flag}" in effect
    assert "has_country_flag = NOX_council_exile_started" in effect
    assert "NOT = { has_country_flag = NOX_council_exile_wait }" in effect
    assert "set_country_flag = NOX_council_exile_complete" in effect
    assert "on_daily_NOX" in hooks and "NOX_council_check_rokrund_exile = yes" in hooks
    capitulation = block(hooks, r"on_capitulation")
    assert "original_tag = NOX" in capitulation
    for flag in ("hearing", "started", "wait", "complete"):
        assert f"clr_country_flag = NOX_council_exile_{flag}" in capitulation
    assert "AND = { has_country_flag = NOX_council_exile_complete NOX_council_rokrund_exile_valid = yes }" in ending
    assert "NOX_rokrund_case_reviewed" in ending and "NOX_rokrund_local_resolved" in ending
    assert "NOX_rokrund_local_coercive" in ending and "NOX_council_settlement_receipt" in ending
    for key in ("NOX_council_begin_rokrund_exile", "NOX_council_begin_rokrund_exile_desc", "NOX_council_hear_rokrund_exile", "NOX_council_hear_rokrund_exile_desc"):
        assert re.search(r"^\s*" + key + r":\d", loc, re.M)
    # Model timer still running, expiry, interruption, recovery after completion,
    # and a new exile period after any interruption; actual HOI timing is untested.
    assert tick(True, True, False, True) == (True, True, False)
    assert tick(True, False, False, True) == (False, False, True)
    assert tick(True, True, False, False) == (False, False, False)
    assert tick(False, False, True, False) == (False, False, False)
    assert tick(True, True, False, True) != tick(True, False, False, True)
    # A reviewed case from an old save is not itself a hearing. A foreign
    # regime or regained province clears the receipt; restoration requires the
    # explicit hearing again before a new timer may start.
    assert hearing_step(True, False, True, True) == (True, False)  # old save
    assert hearing_step(True, False, True, True, request=True) == (True, True)
    assert hearing_step(True, True, False, True) == (True, False)  # foreign regime
    assert hearing_step(True, False, True, True) == (True, False)  # restored, no automatic receipt
    assert hearing_step(True, True, True, False) == (True, False)  # recapture
    assert hearing_step(True, False, True, True, request=True) == (True, True)  # second loss
    print("PASS: council exile source gates and modeled interruption cases (static)")


if __name__ == "__main__":
    main()
