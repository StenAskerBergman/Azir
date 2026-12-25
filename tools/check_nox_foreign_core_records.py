"""Check the narrow foreign-core record contract; this is not a game parser."""
import re

from check_nox_baseline import block, decision, read


def validate(script):
    d = decision(script, "NOX_record_foreign_core_grievance")
    assert "state_target = yes" in d
    assert "target_array = ROOT.core_states" in d
    assert "original_tag = NOX" in d
    target = block(d, r"\btarget_trigger\s*=\s*\{")
    assert "FROM = { is_core_of = ROOT }" in target
    effect = block(d, r"\bcomplete_effect\s*=\s*\{")
    assert "has_capitulated = no" in effect
    assert "capital_scope = { is_controlled_by = ROOT }" in effect
    assert "FROM = { is_core_of = ROOT }" in effect
    for tag in ("dem", "win", "shu"):
        clause = block(target, rf"AND\s*=\s*\{{\s*has_country_flag\s*=\s*NOX_baseline_talks_{tag}_failed\b")
        assert f"{tag.upper()} = {{ exists = yes }}" in clause
        assert f"is_owned_and_controlled_by = {tag.upper()}" in clause
        assert f"NOT = {{ has_state_flag = NOX_foreign_core_record_{tag} }}" in clause
        assert f"set_state_flag = NOX_foreign_core_record_{tag}" in d
    for effect in ("add_claim_by", "add_core_of", "create_wargoal", "declare_war_on", "remove_wargoal"):
        assert not re.search(rf"\b{effect}\s*=", d), effect


def main():
    script = read("common/decisions/NOX_foreign_core_records.txt")
    validate(script)
    for original, changed in (
        ("is_core_of = ROOT", "always = yes"),
        ("is_owned_and_controlled_by = DEM", "is_owned_by = DEM"),
        ("NOX_baseline_talks_win_failed", "NOX_unrelated_flag"),
        ("cost = 0", "create_wargoal = { type = annex_everything target = DEM }"),
    ):
        mutated = script.replace(original, changed)
        try:
            validate(mutated)
        except AssertionError:
            pass
        else:
            raise AssertionError(f"contract accepted corruption: {original}")
    loc = read("localisation/english/NOX_foreign_core_records_l_english.yml")
    for key in ("NOX_record_foreign_core_grievance", "NOX_record_foreign_core_grievance_desc"):
        assert len(re.findall(rf"^\s*{key}:\d", loc, re.M)) == 1
    print("Noxus foreign-core record source checks passed (native behavior unverified).")


if __name__ == "__main__":
    main()
