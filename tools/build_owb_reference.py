"""Reproduce the OWB research copy and its local runtime assets from the frozen source."""
import argparse
import importlib
from pathlib import Path

from import_owb_tech_levels import ROOT, SOURCE


IMPORTERS = (
    ("import_owb_tech_levels", "source_outputs"),
    ("import_owb_creature_equipment", "source_outputs"),
    ("import_owb_creature_units", "source_outputs"),
    ("import_owb_support", "source_outputs"),
    ("import_owb_support_research_units", "build"),
    ("import_owb_naval_modules", "build"),
    ("import_owb_ship_hulls", "build"),
    ("import_owb_robots", "build"),
)


def imported_outputs():
    result = {}
    for name, method in IMPORTERS:
        module = importlib.import_module(name)
        generated = getattr(module, method)(SOURCE, ROOT) if name == "import_owb_tech_levels" else getattr(module, method)()
        result.update(generated[0] if isinstance(generated, tuple) else generated)
    return result


def write_or_check(root, outputs, check):
    for relative, expected in outputs.items():
        path = root / relative
        if not path.resolve().is_relative_to(root.resolve()):
            raise ValueError(f"Invalid output path {relative}")
        if check:
            if not path.is_file() or path.read_bytes() != expected:
                raise ValueError(f"OWB reference differs at {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="separate research preview directory")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.output.resolve() in {ROOT.resolve(), SOURCE.resolve()}:
        raise ValueError("The research preview must be a separate overlay")
    imports = imported_outputs()
    write_or_check(ROOT, imports, args.check)
    from build_owb_creature_research import build
    preview = build()
    write_or_check(args.output, preview, args.check)
    print(f"Verified {len(imports)} local import files and {len(preview)} research preview files.")


if __name__ == "__main__":
    main()
