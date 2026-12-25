"""Verify documented champion portrait bindings and DDS frame-strip headers.

This is a source and header check, not proof of in-game display or playback.
"""
import re
import struct
from pathlib import Path
from check_champion_gif_usage import (ANIMATION_RE, NAME_RE, TEXTURE_RE, PORTRAIT_RE,
                                      balanced_block, character_blocks, uncomment)
ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / 'documentation/Champion Login Portrait Wiring.md'


def check():
    errors, sources, sprites, characters = [], set(), {}, {}
    for path in sorted((ROOT / 'interface').rglob('*.gfx')):
        lines = path.read_text(encoding='utf-8-sig').splitlines(keepends=True)
        index = 0
        while index < len(lines):
            if ANIMATION_RE.match(uncomment(lines[index])) or (
                path.name == "new_targon_characters.gfx" and lines[index].strip() == "spriteType = {"
            ):
                block, index = balanced_block(lines, index)
                name, texture = NAME_RE.search(block), TEXTURE_RE.search(block)
                if name and texture:
                    sprites.setdefault(name.group(1), []).append((path, texture.group(1).replace('\\', '/'), block))
            else:
                index += 1
    for path in sorted((ROOT / 'common/characters').rglob('*.txt')):
        for name, block in character_blocks(path).items():
            characters.setdefault(name, []).append((path, block))
    pairs = re.findall(r'\|\s*`([^`]+)`\s*\|[^\n]*?`(GFX_[^`]+)`\s*/\s*`(GFX_[^`]+)`', DOC.read_text(encoding='utf-8'))
    if len(pairs) != 17:
        errors.append(f'Expected 17 documented character pairs; found {len(pairs)}')
    for character, large, small in pairs:
        records = characters.get(character, [])
        if not records:
            errors.append(f'{character}: local character definition missing')
            continue
        refs = {(size, name) for _, block in records for size, name in PORTRAIT_RE.findall(block)}
        for size, name in (('large', large), ('small', small)):
            if (size, name) not in refs:
                errors.append(f'{character}: {size} portrait {name} not referenced')
            definitions = sprites.get(name, [])
            if len(definitions) != 1:
                errors.append(f'{name}: expected one local portrait sprite, found {len(definitions)}')
                continue
            path, texture, block = definitions[0]
            compact = character.startswith("TAR_") and size == "small"
            if compact:
                if ANIMATION_RE.match(block):
                    errors.append(f'{name}: expected static advisor portrait')
            elif not re.search(r'\bnoOfFrames\s*=\s*60\b', block, re.I) or not re.search(
                    r'\banimation_rate_fps\s*=\s*15\b', block, re.I):
                errors.append(f'{name}: expected 60 frames at 15 fps')
            target = (ROOT / texture).resolve()
            if not target.is_relative_to(ROOT.resolve()) or not target.is_file():
                errors.append(f'{name}: missing or invalid texture {texture}')
                continue
            with target.open('rb') as stream:
                header = stream.read(128)
            height, width = (68, 60) if compact else (210, 9360)
            if len(header) != 128 or header[:4] != b'DDS ' or struct.unpack_from('<II', header, 12) != (height, width):
                errors.append(f'{name}: expected {width}x{height} DDS')
            sources.add(path.relative_to(ROOT).as_posix())
            sources.add(target.relative_to(ROOT).as_posix())
    return errors, sources, len(pairs)


def main():
    errors, sources, count = check()
    for error in errors:
        print('FAIL:', error)
    if errors:
        raise SystemExit(1)
    print(f'{count} documented animated portrait pairs linked; {len(sources)} local interface/texture sources checked. Playback unverified.')


if __name__ == '__main__':
    main()
