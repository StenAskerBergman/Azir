"""Build the generic parchment skin and Shurima branding for the OWB-style folio."""

from pathlib import Path
from random import Random

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "gfx/interface/rt_choice_folio"
CREST = ROOT / "gfx/interface/decisions/Regional Icons/Icon Major/shurima_crest_icon.png"


def parchment():
    width, height = 625, 627
    random = Random(990)
    image = Image.new("RGBA", (width, height))
    cloud = Image.new("L", (16, 16))
    cloud.putdata([random.randrange(13) for _ in range(16 * 16)])
    lighting = cloud.resize(image.size, Image.Resampling.BICUBIC).load()
    pixels = []
    for y in range(height):
        for x in range(width):
            edge = min(x, width - x - 1, y, height - y - 1)
            shade = max(0, 25 - edge) // 2
            grain = random.randrange(-2, 3) + lighting[x, y]
            pixels.append((225 + grain - shade, 199 + grain - shade, 151 + grain - shade, 255))
    image.putdata(pixels)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, width - 1, height - 1), outline=(86, 62, 32), width=2)
    draw.rectangle((3, 3, width - 4, height - 4), outline=(185, 143, 82), width=1)
    return image


def option_button():
    width, height = 248, 43
    image = Image.new("RGBA", (width, height), (154, 134, 101))
    draw = ImageDraw.Draw(image)
    draw.rectangle((1, 1, width - 2, height - 2), outline=(118, 100, 74), width=2)
    draw.rectangle((6, 6, width - 7, height - 7), fill=(115, 96, 69), outline=(86, 70, 50))
    draw.line((7, 7, width - 8, 7), fill=(148, 127, 95))
    return image


def crest_mask(crest, size, color, opacity):
    alpha = crest.getchannel("A")
    alpha.thumbnail(size, Image.Resampling.LANCZOS)
    mark = Image.new("RGBA", alpha.size, color)
    mark.putalpha(alpha.point(lambda value: value * opacity // 255))
    return mark


def main():
    crest = Image.open(CREST).convert("RGBA")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    textures = {
        "panel": parchment(),
        "button": option_button(),
        "shurima_stamp": crest_mask(crest, (100, 95), (123, 75, 38), 210),
        "shurima_watermark": crest_mask(crest, (172, 160), (157, 104, 49), 70),
    }
    for name, image in textures.items():
        image.save(OUTPUT / f"{name}.dds")


if __name__ == "__main__":
    main()
