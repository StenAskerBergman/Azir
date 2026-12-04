"""Build a disposable startup-only coring fixture overlay requiring no desktop input."""
import argparse
from pathlib import Path
import re

from check_champion_formation_links import direct_blocks, strip_comments
from import_owb_tech_levels import ROOT
from owb_coring_test_scenario import build_coring_test_scenario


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
            '\n'.join(actions) + '\nlog = "OWB CORING SMOKE COMPLETE"\n}\noption = { name = OK }\n}\n')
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
        (ROOT.parent / "azir_owb_coring_smoke.mod").write_text(text, encoding="utf-8")
    print("Prepared all four unmodified fixture bodies for disposable PLT startup.")


if __name__ == "__main__":
    main()
