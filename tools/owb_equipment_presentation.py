"""Reproduce OWB's model pictures and country-specific English catalogue in the preview."""
from __future__ import annotations

import re

from import_owb_tech_levels import SOURCE


TAGGED = re.compile(r"([A-Z0-9]{3})_(.+)")
LABEL = re.compile(r'^\s*([\w.-]+)(:\d*\s*".*)$')
REFERENCE = re.compile(r"\$([\w.-]+)(\|[^$]*)?\$")


def model_pictures(node_art, technologies, equipment):
    models = technologies | equipment
    result = {}
    for name, body in node_art.items():
        key = name.removeprefix("GFX_").removesuffix("_medium")
        country = TAGGED.fullmatch(key)
        if country and country[2] in models:
            target = f"GFX_{country[1]}_{models[country[2]]['target']}_medium"
        elif key in equipment:
            target = f"GFX_{equipment[key]['target']}_medium"
        else:
            continue
        if name == "GFX_HWB_heavy_infantry_tech_1_medium":
            # The same collar artwork is correctly addressed in three other OWB entries.
            body = body.replace("cosmetic/heavy_infantry_tech_icon_1_collar.dds",
                                "cosmetic/heavy_infantry/heavy_infantry_tech_icon_1_collar.dds")
        if target in result:
            raise ValueError(f"Two OWB pictures map to {target}")
        result[target] = body.replace(f'"{name}"', f'"{target}"')
    return result


def country_equipment_labels(technologies, equipment):
    models = {key + suffix: item["target"] + suffix
              for key, item in (technologies | equipment).items()
              for suffix in ("", "_short", "_desc")}
    source = {}
    roots = {}
    for directory in ("english", "replace"):
        for path in sorted((SOURCE / "localisation" / directory).rglob("*_l_english.yml")):
            for line in path.read_text("utf-8-sig").splitlines():
                match = LABEL.match(line)
                if match:
                    key, value = match.groups()
                    source[key] = value
                    country = TAGGED.fullmatch(key)
                    if country and country[2] in models:
                        roots[key] = f"{country[1]}_{models[country[2]]}"

    # Private aliases keep a source description intact even if Azir also defines its terms.
    output = {}
    visiting = set()

    def copy(key, target):
        if target in visiting:
            raise ValueError(f"Circular OWB equipment localization at {key}")
        if target in output:
            return
        visiting.add(target)

        def reference(match):
            dependency = match[1]
            if dependency not in source:
                return match[0]
            alias = "owb_equipment_text_" + dependency
            copy(dependency, alias)
            return f"${alias}{match[2] or ''}$"

        output[target] = REFERENCE.sub(reference, source[key])
        visiting.remove(target)

    for key, target in roots.items():
        copy(key, target)
    if not roots:
        raise ValueError("No matching OWB country equipment labels")
    return ("l_english:\n" + "".join(f" {key}{output[key]}\n" for key in sorted(output))).encode("utf-8-sig")
