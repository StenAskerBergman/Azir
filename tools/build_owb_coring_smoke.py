"""Build a disposable startup-only coring fixture overlay requiring no desktop input."""
import argparse
from pathlib import Path
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import ROOT
from owb_coring_test_scenario import build_coring_test_scenario


# Appended after the four original fixtures, with ROOT still the test country.
# These are observations of the real GUI effect; no coring formula is duplicated.
ASSERTIONS = r"""
if = {
    limit = { has_country_flag = owb_coring_test_prepared }
    every_owned_state = {
        limit = { has_state_flag = owb_coring_test_target }
        if = {
            limit = { add_core_trigger = yes }
            set_variable = { owb_smoke_cost_before_tech = coring_var_coring_cost }
            set_variable = { owb_smoke_factor_before_tech = ROOT.coring_cost_country_factor }
            ROOT = { set_technology = { tribal_coring_cost_tech = 1 } }
            if = {
                limit = { coring_political_power_cost_trigger = yes }
                set_variable = { owb_smoke_cost_after_tech = coring_var_coring_cost }
                set_temp_variable = { owb_smoke_factor_delta = owb_smoke_factor_before_tech }
                subtract_from_temp_variable = { owb_smoke_factor_delta = ROOT.coring_cost_country_factor }
                if = {
                    limit = {
                        ROOT = { has_tech = tribal_coring_cost_tech }
                        check_variable = { owb_smoke_factor_delta > 0.199 }
                        check_variable = { owb_smoke_factor_delta < 0.201 }
                        check_variable = { var = owb_smoke_cost_after_tech value = owb_smoke_cost_before_tech compare = less_than }
                    }
                    log = "OWB CORING ASSERT research PASS cost_before=[?owb_smoke_cost_before_tech] cost_after=[?owb_smoke_cost_after_tech] factor_delta=[?owb_smoke_factor_delta]"
                }
                else = { log = "OWB CORING ASSERT research FAIL_OR_UNVERIFIED cost_before=[?owb_smoke_cost_before_tech] cost_after=[?owb_smoke_cost_after_tech] factor_delta=[?owb_smoke_factor_delta]" }
            }
            else = { log = "OWB CORING ASSERT research FAIL_OR_UNVERIFIED cost trigger failed" }
            if = {
                limit = { add_core_trigger = yes }
                set_variable = { owb_smoke_expected_cost = coring_var_coring_cost }
                set_variable = { owb_smoke_pp_before = ROOT.political_power }
                add_core_effect = yes
                set_temp_variable = { owb_smoke_paid = owb_smoke_pp_before }
                subtract_from_temp_variable = { owb_smoke_paid = ROOT.political_power }
                set_temp_variable = { owb_smoke_payment_error = owb_smoke_paid }
                subtract_from_temp_variable = { owb_smoke_payment_error = owb_smoke_expected_cost }
                if = {
                    limit = {
                        is_core_of = ROOT
                        check_variable = { owb_smoke_payment_error > -0.01 }
                        check_variable = { owb_smoke_payment_error < 0.01 }
                    }
                    log = "OWB CORING ASSERT payment_and_core PASS cost=[?owb_smoke_expected_cost] paid=[?owb_smoke_paid]"
                }
                else = { log = "OWB CORING ASSERT payment_and_core FAIL cost=[?owb_smoke_expected_cost] paid=[?owb_smoke_paid]" }
            }
            else = { log = "OWB CORING ASSERT payment_and_core FAIL eligibility after research" }
        }
        else = { log = "OWB CORING ASSERT research_and_payment FAIL initial eligibility" }
    }
}
else = { log = "OWB CORING ASSERT research_and_payment FAIL no prepared target" }
"""


def build():
    fixtures = {}
    build_coring_test_scenario(fixtures)
    actions = []
    for kind, body in direct_blocks(strip_comments(fixtures["events/owb_coring_test.txt"].decode("utf-8-sig"))):
        if kind != "country_event":
            continue
        fields = dict(direct_blocks(body))
        identity = re.search(r"\bid\s*=\s*(owb_coring_test\.\d+)", body)[1]
        actions.append(f'log = "OWB CORING SMOKE begin {identity}"\n' + fields["immediate"])
    if len(actions) != 4:
        raise ValueError("The coring smoke requires all four original fixture bodies")
    # A country event establishes ROOT=PLT, matching the console fixtures. A raw
    # PLT scope inside the startup on-action would only change THIS, not ROOT.
    code = ('add_namespace = owb_coring_smoke\ncountry_event = {\n'
            'id = owb_coring_smoke.1\nhidden = yes\nis_triggered_only = yes\nimmediate = {\n' +
            '\n'.join(actions) + ASSERTIONS + '\nlog = "OWB CORING SMOKE COMPLETE"\n}\noption = { name = OK }\n}\n')
    return {
        "common/on_actions/zzzz_owb_coring_smoke.txt": b'on_actions = { on_startup = { effect = { PLT = { country_event = owb_coring_smoke.1 } } } }\n',
        "events/owb_coring_smoke.txt": code.encode("utf-8"),
        "descriptor.mod": b'name="Azir - OWB Coring Smoke"\nversion="1"\ndependencies={ "Azir - OWB Research Preview" }\nsupported_version="1.20.*"\n',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--register-preview", action="store_true")
    args = parser.parse_args()
    if args.output.resolve() == ROOT.resolve():
        raise ValueError("The disposable smoke overlay must stay outside the live mod")
    outputs = build()
    for relative, data in outputs.items():
        target = args.output / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    if args.register_preview:
        text = outputs["descriptor.mod"].decode() + f'path="{args.output.resolve().as_posix()}"\n'
        mod_directory = Path.home() / "Documents/Paradox Interactive/Hearts of Iron IV/mod"
        (mod_directory / "azir_owb_coring_smoke.mod").write_text(text, encoding="utf-8")
    print("Prepared all four unmodified fixture bodies for disposable PLT startup.")


if __name__ == "__main__":
    main()
