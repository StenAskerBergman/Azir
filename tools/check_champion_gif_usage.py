#!/usr/bin/env python3
"""Cross-check champion login GIFs against animated character portrait bindings.

The checker follows this chain:

    source GIF -> frameAnimatedSpriteType texture -> character large/small portrait

The generated ``*_login_anim.dds`` naming convention is one source lead, not
proof of GIF provenance or an exhaustive search of animated portraits.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


DEFAULT_GIF_DIR = Path(
    r"E:\Downloads\League Universe\Champion Login Portraits\portrait_previews"
)
DEFAULT_MOD_ROOT = Path(__file__).resolve().parents[1]

ASSIGNMENT_RE = re.compile(r"^\s*([\w.-]+)\s*=\s*\{", re.ASCII)
ANIMATION_RE = re.compile(
    r"^\s*(?:frameAnimatedSpriteType|FrameAnimatedSpriteType)\s*=\s*\{"
)
NAME_RE = re.compile(r"(?m)^\s*name\s*=\s*[\"']?([^\s\"']+)")
TEXTURE_RE = re.compile(r"(?m)^\s*texturefile\s*=\s*[\"']([^\"']+)[\"']")
PORTRAIT_RE = re.compile(
    r"(?m)^\s*(large|small)\s*=\s*[\"']?(GFX_[\w.-]+|gfx/[^\s\"']+)[\"']?"
)


def uncomment(line: str) -> str:
    """Remove a HOI4 # comment, while leaving hashes inside quoted strings."""
    quote = None
    escaped = False
    for index, char in enumerate(line):
        if escaped:
            escaped = False
        elif char == "\\" and quote:
            escaped = True
        elif quote and char == quote:
            quote = None
        elif not quote and char in ("'", '"'):
            quote = char
        elif not quote and char == "#":
            return line[:index]
    return line


def brace_delta(line: str) -> int:
    """Count braces outside comments and quoted strings."""
    clean = uncomment(line)
    quote = None
    escaped = False
    delta = 0
    for char in clean:
        if escaped:
            escaped = False
        elif char == "\\" and quote:
            escaped = True
        elif quote and char == quote:
            quote = None
        elif not quote and char in ("'", '"'):
            quote = char
        elif not quote and char == "{":
            delta += 1
        elif not quote and char == "}":
            delta -= 1
    return delta


def balanced_block(lines: list[str], start: int) -> tuple[str, int]:
    """Return a brace-delimited block beginning at ``start`` and next line index."""
    block: list[str] = []
    depth = 0
    index = start
    while index < len(lines):
        block.append(lines[index])
        depth += brace_delta(lines[index])
        index += 1
        if depth == 0:
            return "".join(block), index
    raise ValueError(f"Unclosed brace block beginning at line {start + 1}")


def character_blocks(path: Path) -> dict[str, str]:
    """Read character blocks directly inside the file's outer characters block."""
    lines = path.read_text(encoding="utf-8-sig").splitlines(keepends=True)
    found: dict[str, str] = {}
    depth = 0
    index = 0
    inside_characters = False

    while index < len(lines):
        clean = uncomment(lines[index])
        if not inside_characters:
            if re.match(r"^\s*characters\s*=\s*\{", clean):
                inside_characters = True
                depth += brace_delta(lines[index])
            index += 1
            continue

        if depth == 1:
            match = ASSIGNMENT_RE.match(clean)
            if match and match.group(1).lower() != "characters":
                block, next_index = balanced_block(lines, index)
                found[match.group(1)] = block
                depth += sum(brace_delta(line) for line in lines[index:next_index])
                index = next_index
                continue

        depth += brace_delta(lines[index])
        if depth == 0:
            inside_characters = False
        index += 1

    return found


def animated_sprites(mod_root: Path) -> dict[str, str]:
    """Map animated GFX sprite names to their DDS texture paths."""
    sprites: dict[str, str] = {}
    for path in sorted((mod_root / "interface").rglob("*.gfx")):
        lines = path.read_text(encoding="utf-8-sig").splitlines(keepends=True)
        index = 0
        while index < len(lines):
            if ANIMATION_RE.match(uncomment(lines[index])):
                block, index = balanced_block(lines, index)
                name = NAME_RE.search(block)
                texture = TEXTURE_RE.search(block)
                if name and texture:
                    sprites[name.group(1)] = texture.group(1).replace("\\", "/")
            else:
                index += 1
    return sprites


def gif_key_from_texture(texture: str) -> str | None:
    """Translate a generated portrait_*_login_anim.dds path to its GIF stem."""
    stem = Path(texture).stem.lower()
    if not stem.startswith("portrait_") or not stem.endswith("_login_anim"):
        return None
    key = stem[len("portrait_") : -len("_login_anim")]
    for prefix in ("shu_", "tar_", "voi_", "ixt_"):
        if key.startswith(prefix):
            key = key[len(prefix) :]
            break
    return key


def find_usage(mod_root: Path, gif_dir: Path) -> tuple[list[Path], dict[str, set[str]]]:
    gifs = sorted(gif_dir.glob("*.gif"), key=lambda path: path.name.casefold())
    gif_stems = {path.stem.casefold(): path.stem for path in gifs}
    sprites = animated_sprites(mod_root)
    usage: dict[str, set[str]] = {stem: set() for stem in gif_stems.values()}

    for path in sorted((mod_root / "common" / "characters").rglob("*.txt")):
        for character, block in character_blocks(path).items():
            for size, portrait in PORTRAIT_RE.findall(block):
                texture = sprites.get(portrait)
                if texture is None:
                    continue
                key = gif_key_from_texture(texture)
                if key is None:
                    continue
                actual_stem = gif_stems.get(key.casefold())
                if actual_stem is not None:
                    usage[actual_stem].add(f"{character} ({size})")

    return gifs, usage


def find_other_named_animations(mod_root: Path, gifs: list[Path]) -> dict[str, set[str]]:
    """Find same-name referenced strips outside the generated naming convention.

    A matching stem does not prove the DDS was generated from that GIF.
    """
    gif_stems = {path.stem.casefold(): path.stem for path in gifs}
    sprites = animated_sprites(mod_root)
    leads: dict[str, set[str]] = {}
    for path in sorted((mod_root / 'common' / 'characters').rglob('*.txt')):
        for character, block in character_blocks(path).items():
            for size, portrait in PORTRAIT_RE.findall(block):
                texture = sprites.get(portrait)
                if not texture or gif_key_from_texture(texture) is not None:
                    continue
                stem = Path(texture).stem.casefold()
                if not stem.startswith('portrait_'):
                    continue
                gif = gif_stems.get(stem[len('portrait_'):])
                if gif:
                    leads.setdefault(gif, set()).add(f'{character} ({size}): {portrait} -> {texture}')
    return leads


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gif-dir", type=Path, default=DEFAULT_GIF_DIR)
    parser.add_argument("--mod-root", type=Path, default=DEFAULT_MOD_ROOT)
    args = parser.parse_args()

    if not args.gif_dir.is_dir():
        parser.error(f"GIF directory does not exist: {args.gif_dir}")
    if not (args.mod_root / "common" / "characters").is_dir():
        parser.error(f"mod root has no common/characters directory: {args.mod_root}")

    gifs, usage = find_usage(args.mod_root, args.gif_dir)
    print("1. GIFs")
    for gif in gifs:
        print(f"   - {gif.stem}")

    print("\n2. Character bindings with matching generated DDS names")
    for gif in gifs:
        users = sorted(usage[gif.stem], key=str.casefold)
        if users:
            print(f"   - {gif.stem}: {', '.join(users)}")

    unused = [gif.stem for gif in gifs if not usage[gif.stem]]
    print("\n3. GIFs without a matching generated-name character binding")
    if unused:
        for stem in unused:
            print(f"   - {stem}")
    else:
        print("   - None")

    used_count = len(gifs) - len(unused)
    print(f"\nSummary: {used_count}/{len(gifs)} GIF names match a generated-name character binding; source provenance is unverified.")
    print('\n4. Other same-name animated DDS bindings (GIF provenance unverified)')
    other = find_other_named_animations(args.mod_root, gifs)
    for gif, users in sorted(other.items(), key=lambda item: item[0].casefold()):
        print(f"   - {gif}: {'; '.join(sorted(users))}")
    if not other:
        print('   - None found')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
