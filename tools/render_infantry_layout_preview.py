"""Render a static Infantry folder layout proof from the authored art and GUI geometry."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "documentation/research-design-reference"
INFANTRY = DOC / "infantry-training"
ART = INFANTRY / "backgrounds"
CANVAS = (4650, 1240)
PANELS = [
    (460, 835, "Basic", "basic"),
    (1295, 835, "Intermediate", "intermediate"),
    (2130, 835, "Advanced", "advanced"),
    (2965, 835, "Sophisticated", "sophisticated"),
    (3800, 850, "Unique", "unique"),
]
LIVE = [
    (8, "Warrior Training", "unit_training_tech_1"),
    (12, "Defensive Training", "unit_training_tech_2"),
    (16, "Formation Training", "unit_training_tech_3"),
    (20, "Basic Drills", "unit_training_tech_4"),
    (24, "Regroup Drill", "unit_training_tech_5"),
    (28, "Officer Training", "unit_training_tech_6"),
    (43, "Shield Formation Drills", "unit_training_tech_7"),
    (47, "Signal Training", "unit_training_tech_8"),
]
DRAFT = [
    (32, "Objective Tactics", "rt_infantry_objective_tactics"),
    (36, "Security Protocol", "rt_infantry_security_protocol"),
]


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        [Path("C:/Windows/Fonts/segoeuib.ttf"), Path("C:/Windows/Fonts/arialbd.ttf")]
        if bold
        else [Path("C:/Windows/Fonts/segoeui.ttf"), Path("C:/Windows/Fonts/arial.ttf")]
    )
    for candidate in candidates:
        if candidate.exists():
            return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def fit(path: Path, size: tuple[int, int]) -> Image.Image:
    return ImageOps.fit(Image.open(path).convert("RGB"), size, method=Image.Resampling.LANCZOS)


def main() -> None:
    image = Image.new("RGB", CANVAS, (20, 25, 30))
    draw = ImageDraw.Draw(image, "RGBA")
    for x, width, title, slug in PANELS:
        if slug == "unique":
            panel = fit(DOC / "elite-armour/sources/unique-background.png", (width, 1240))
        else:
            panel = Image.open(ART / f"infantry-{slug}-panel.png").convert("RGB")
        image.paste(panel, (0 if slug == "basic" else x, 0))
        accent = Image.open(ART / f"tier-accent-{slug}.png").convert("RGBA")
        image.paste(accent, (x, 0), accent)
        red, green, blue, _ = accent.getpixel((width // 2, 100))
        draw.text((x + 30, 18), title, font=font(32, True), fill=(red, green, blue, 255),
                  stroke_width=1, stroke_fill=(20, 25, 30, 255))

    draw.text((48, 120), "SHARED INFANTRY", font=font(29, True), fill=(230, 229, 220, 245))
    category_labels = [
        "Infantry Training",
        "Town Guard",
        "Crossbows",
        "Longbows",
        "Melee Weapons",
        "Special Forces Armour",
        "Special Forces Equipment",
        "Armored Infantry",
    ]
    for index, label in enumerate(category_labels):
        y = 250 + index * 130
        if y < 1200:
            draw.text((48, y), label, font=font(22), fill=(210, 216, 218, 210))

    # Show the existing straight training path and its jump over the reserved
    # Advanced tier; the two Advanced cards are drafts and stay disconnected.
    centers = [x * 70 + 35 for x, _, _ in LIVE]
    path_segments = list(zip(centers[:6], centers[1:6])) + [(centers[5], centers[6]), (centers[6], centers[7])]
    for left, right in path_segments:
        draw.line((left, 190, right, 190), fill=(226, 218, 186, 210), width=4)
        draw.polygon([(right - 9, 183), (right + 1, 190), (right - 9, 197)], fill=(226, 218, 186, 210))

    def card(x: int, label: str, icon: Image.Image, draft: bool = False) -> None:
        top = 155
        left = x * 70 + 5
        color = (216, 176, 95, 220) if not draft else (139, 155, 175, 205)
        if draft:
            for offset in range(0, 70, 10):
                draw.line((left + offset, top, min(left + offset + 5, left + 69), top), fill=color, width=3)
                draw.line((left + offset, top + 69, min(left + offset + 5, left + 69), top + 69), fill=color, width=3)
            draw.line((left, top, left, top + 69), fill=color, width=3)
            draw.line((left + 69, top, left + 69, top + 69), fill=color, width=3)
        else:
            draw.rounded_rectangle((left, top, left + 69, top + 69), radius=5, fill=(8, 12, 16, 215), outline=color, width=3)
        image.paste(icon.resize((60, 60), Image.Resampling.LANCZOS), (left + 5, top + 5), icon.resize((60, 60), Image.Resampling.LANCZOS) if icon.mode == "RGBA" else None)
        draw.text((left - 46, top + 77), label, font=font(18, not draft), fill=(245, 240, 222, 245) if not draft else (218, 224, 233, 235), stroke_width=2, stroke_fill=(20, 25, 30, 230))
        if draft:
            draw.text((left + 4, top - 26), "DRAFT ONLY", font=font(14, True), fill=(210, 222, 236, 240))

    for x, label, ident in LIVE:
        icon = Image.open(INFANTRY / "icons" / ident / "preview.png").convert("RGBA")
        card(x, label, icon)

    # The Advanced draft cards occupy the reserved panel below the live path.
    for x, label, ident in DRAFT:
        icon = Image.open(INFANTRY / "icons" / ident / "preview.png").convert("RGBA")
        left = x * 70 + 5
        top = 570
        card_left, card_top = left, top
        border = (139, 155, 175, 210)
        for offset in range(0, 70, 10):
            draw.line((card_left + offset, card_top, min(card_left + offset + 5, card_left + 69), card_top), fill=border, width=3)
            draw.line((card_left + offset, card_top + 69, min(card_left + offset + 5, card_left + 69), card_top + 69), fill=border, width=3)
        draw.line((card_left, card_top, card_left, card_top + 69), fill=border, width=3)
        draw.line((card_left + 69, card_top, card_left + 69, card_top + 69), fill=border, width=3)
        image.paste(icon.resize((60, 60), Image.Resampling.LANCZOS), (card_left + 5, card_top + 5), icon.resize((60, 60), Image.Resampling.LANCZOS))
        draw.text((card_left - 46, card_top + 77), label, font=font(18, True), fill=(224, 229, 236, 245), stroke_width=2, stroke_fill=(20, 25, 30, 230))
        draw.text((card_left + 4, card_top - 26), "DRAFT ONLY", font=font(14, True), fill=(210, 222, 236, 240))

    draw.text((2130 + 34, 840), "Reserved for approved Advanced research", font=font(23), fill=(230, 233, 238, 230), stroke_width=2, stroke_fill=(12, 17, 22, 210))
    out = INFANTRY / "infantry-layout-preview.png"
    image.save(out)
    print(out)


if __name__ == "__main__":
    main()
