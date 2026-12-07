"""Build two opt-in Infantry research appearance overlays from the current Azir GUI."""

import re
from pathlib import Path

from PIL import Image, ImageColor


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
GUI = Path("interface/countrytechtreeview.gui")
TECHNOLOGIES = (
    Path("common/technologies/owb_tech_infantry.txt"),
    Path("common/technologies/rt_elite_armour.txt"),
)
GRID_STEP = 70
FIRST_SOPHISTICATED_SLOT = 36
ADDED_SLOTS = 8
ADDED_WIDTH = GRID_STEP * ADDED_SLOTS
PALETTES = {
    "A": {"Basic": "#B25813", "Intermediate": "#2E8B43", "Advanced": "#14B8A6",
          "Sophisticated": "#20A4B8", "Unique": "#8B5CF6"},
    "B": {"Entry": "#B32B27", "Basic": "#B25813", "Intermediate": "#C79A18",
          "Advanced": "#2E8B43", "Sophisticated": "#20A4B8", "Unique": "#8B5CF6"},
}
BOUNDS = {"Entry": (0, 460), "Basic": (460, 1295), "Intermediate": (1295, 2130),
          "Advanced": (2130, 2410 + ADDED_WIDTH),
          "Sophisticated": (2410 + ADDED_WIDTH, 3244 + ADDED_WIDTH),
          "Unique": (3244 + ADDED_WIDTH, 4094 + ADDED_WIDTH)}
CANVAS_WIDTH = BOUNDS["Unique"][1] + 32

INFANTRY_POSITION = re.compile(
    r"(\bfolder\s*=\s*\{\s*name\s*=\s*fallout_infantry_folder\s*"
    r"position\s*=\s*\{\s*x\s*=\s*(?:@\w+|-?\d+)\s+y\s*=\s*)(@\w+|-?\d+)(?=\s*\})"
)


def shift_late_columns(source):
    constants = dict(re.findall(r"(?m)^\s*(@\w+)\s*=\s*(-?\d+)\b", source))
    positions = list(INFANTRY_POSITION.finditer(source))
    uncommented = re.sub(r"#[^\r\n]*", "", source)
    assert positions and len(positions) == len(re.findall(r"\bname\s*=\s*fallout_infantry_folder\b", uncommented))

    def shift(match):
        value = int(constants.get(match[2], match[2]))
        if value < FIRST_SOPHISTICATED_SLOT:
            return match[0]
        return match[1] + str(value + ADDED_SLOTS)

    result = INFANTRY_POSITION.sub(shift, source)
    assert INFANTRY_POSITION.sub(r"\g<1>0", result) == INFANTRY_POSITION.sub(r"\g<1>0", source)
    return result


def header(tier):
    return f'''				instantTextBoxType = {{
					name = "azir_tier_preview_{tier.lower()}_header"
					position = {{ x = {BOUNDS[tier][0] + 30} y = 20 }}
					font = "owb_levels_32"
					borderSize = {{ x = 0 y = 0 }}
					text = "AZIR_TIER_PREVIEW_{tier.upper()}"
					maxWidth = 210
					maxHeight = 32
					format = left
					Orientation = "UPPER_LEFT"
				}}'''


def panel(tier):
    left, right = BOUNDS[tier]
    return f'''			containerWindowType = {{
				name = "azir_tier_preview_{tier.lower()}_band"
				position = {{ x = {left} y = 0 }}
				size = {{ width = {right - left} height = 1240 }}
				clipping = no
				background = {{
					name = "Background"
					quadTextureSprite = "GFX_azir_tier_preview_{tier.lower()}"
				}}
			}}'''


def add_bands(gui, palette):
    start = gui.index('name = "fallout_infantry_folder"')
    end = gui.index('name = "unit_training_tech_1_tree"', start)
    segment = gui[start:end]
    titles = re.compile(r'(?ms)^\t{4}instantTextBoxType = \{\n\t{5}name = "(?:tribal|civilized|advanced|unique)_column_header"\n.*?^\t{4}\}')
    bands = re.compile(r'(?ms)^\t{3}containerWindowType = \{\n\t{4}name = "(?:tribal|civilized|advanced|unique)_tiled_research_bg"\n.*?^\t{3}\}')
    for pattern, make in ((titles, header), (bands, panel)):
        frames = list(pattern.finditer(segment))
        assert len(frames) == 4
        between = segment[frames[0].start():frames[-1].end()]
        assert not pattern.sub("", between).strip()
        segment = segment[:frames[0].start()] + "\n\n".join(map(make, palette)) + segment[frames[-1].end():]
    segment, count = re.subn(r"width = 3804 height = 1240", f"width = {CANVAS_WIDTH} height = 1240", segment)
    assert count == 1
    result = gui[:start] + segment + gui[end:]
    assert result.count('name = "azir_tier_preview_advanced_band"') == 1
    assert result.count('name = "azir_tier_preview_sophisticated_band"') == 1
    assert re.findall(r'(?m)^\s*name\s*=\s*"[^"]+_tree"', gui) == re.findall(r'(?m)^\s*name\s*=\s*"[^"]+_tree"', result)
    return result


def build(variant, palette, gui):
    target = HERE / f"infantry-tier-palette-{variant.lower()}"
    bindings = []
    for tier, color in palette.items():
        relative = f"gfx/interface/azir_tier_preview/{tier.lower()}.dds"
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        rgb = ImageColor.getrgb(color)
        # A new 96-pixel nine-slice tile. Color only, with the original-style translucent field.
        tile = Image.new("RGBA", (96, 96))
        alpha = (255, 115, 55, 33, 25)
        tile.putdata([(*rgb, alpha[min(x, y, 95 - x, 95 - y, 4)]) for y in range(96) for x in range(96)])
        tile.save(path)
        with Image.open(path) as check:
            assert check.size == (96, 96) and check.getpixel((0, 0)) == (*rgb, 255)
        bindings.append(f'''\tcorneredTileSpriteType = {{
\t\tname = "GFX_azir_tier_preview_{tier.lower()}"
\t\ttextureFile = "{relative}"
\t\tsize = {{ x = 96 y = 96 }}
\t\tborderSize = {{ x = 32 y = 32 }}
\t\ttilingCenter = yes
\t\teffectFile = "gfx/FX/buttonstate_nodowneffect.lua"
\t\tallwaystransparent = yes
\t}}
''')
    (target / GUI).parent.mkdir(exist_ok=True)
    (target / GUI).write_text(add_bands(gui, palette), encoding="utf-8")
    for relative in TECHNOLOGIES:
        source = (ROOT / relative).read_bytes().decode("utf-8")
        destination = target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(shift_late_columns(source).encode("utf-8"))
    (target / "interface/azir_tier_preview.gfx").write_text("spriteTypes = {\n" + "".join(bindings) + "}\n", encoding="utf-8")
    localisation = target / "localisation/english/azir_tier_preview_l_english.yml"
    localisation.parent.mkdir(parents=True, exist_ok=True)
    localisation.write_text("l_english:\n" + "".join(f' AZIR_TIER_PREVIEW_{tier.upper()}:0 "{tier}"\n' for tier in palette), encoding="utf-8-sig")
    descriptor = f'name="Azir - Infantry Tier Palette {variant}"\nversion="1"\nsupported_version="1.20.*"\ndependencies={{ "Runeterra - Azir" }}\n'
    (target / "descriptor.mod").write_text(descriptor, encoding="utf-8")
    external = ROOT.parent / f"azir_infantry_tier_palette_{variant.lower()}.mod"
    contents = descriptor + f'path="{target.as_posix()}"\n'
    if external.exists() and external.read_text(encoding="utf-8-sig") != contents:
        raise ValueError(f"A different descriptor already exists at {external}")
    external.write_text(contents, encoding="utf-8")
    print(f"Palette {variant}: {len(palette)} bands, {target}")


if __name__ == "__main__":
    source = (ROOT / GUI).read_text(encoding="utf-8-sig")
    for name, colors in PALETTES.items():
        build(name, colors, source)
