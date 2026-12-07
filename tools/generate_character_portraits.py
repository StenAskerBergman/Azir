import csv
import re
import shutil
import subprocess
from collections import defaultdict
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps

MOD_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = MOD_ROOT / "raw_portraits"
ASSETS_DIR = MOD_ROOT / "portrait_assets"
CSV_METADATA = MOD_ROOT / "characters.csv"
LEADERS_DIR = MOD_ROOT / "gfx" / "leaders"
IDEAS_DIR = MOD_ROOT / "gfx" / "interface" / "ideas"
GFX_PORTRAITS_OUTPUT = MOD_ROOT / "interface" / "_random_portraits.gfx"
GFX_IDEAS_OUTPUT = MOD_ROOT / "interface" / "runeterra_ideas.gfx"
PORTRAITS_OUTPUT = MOD_ROOT / "portraits" / "00_portraits.txt"
CHARACTERS_DIR = MOD_ROOT / "common" / "characters"
HISTORY_COUNTRIES_DIR = MOD_ROOT / "history" / "countries"
LOC_OUTPUT = MOD_ROOT / "localisation" / "english" / "runeterra_characters_l_english.yml"

LARGE_SIZE = (156, 210)
SMALL_INNER_SIZE = (38, 50)
SMALL_CANVAS_SIZE = (65, 67)
SMALL_TILT_DEG = 5.0
RAW_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
IDEOLOGIES = ["communism", "democratic", "fascism", "neutrality"]
DEFAULT_LEADER_IDEOLOGY = "despotism"
FALLBACK_FOLDER = "Runeterra"

BLOCK_START = "# >>> AUTO-GENERATED CHARACTERS START >>>"
BLOCK_END = "# <<< AUTO-GENERATED CHARACTERS END <<<"


def load_character_overrides(csv_path: Path) -> dict[str, dict[str, str]]:
    if not csv_path.exists():
        return {}
    overrides = {}
    with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            return overrides
        for line_number, row in enumerate(reader, start=2):
            normalized = {
                (key or "").strip().lower(): (value or "").strip()
                for key, value in row.items()
                if key
            }
            keys = []
            if normalized.get("id"):
                keys.append(normalized["id"].lower())
            if normalized.get("filename"):
                keys.append(Path(normalized["filename"]).stem.lower())
            for key in dict.fromkeys(keys):
                if key in overrides:
                    raise ValueError(f"Duplicate characters.csv key '{key}' on line {line_number}.")
                overrides[key] = normalized
    return overrides


def load_or_create_studio_bg(size: tuple[int, int]) -> Image.Image:
    custom_bg = ASSETS_DIR / "studio_bg.png"
    if custom_bg.exists():
        with Image.open(custom_bg) as bg:
            return ImageOps.fit(bg.convert("RGBA"), size, method=Image.Resampling.LANCZOS)

    w, h = size
    bg = Image.new("RGBA", size)
    px = bg.load()
    cx, cy = w * 0.5, h * 0.42
    max_dist = (cx**2 + cy**2) ** 0.5
    for y in range(h):
        for x in range(w):
            dist = min(((x - cx) ** 2 + (y - cy) ** 2) ** 0.5 / max_dist, 1.0)
            r = int(78 * (1 - dist) + 34 * dist)
            g = int(92 * (1 - dist) + 43 * dist)
            b = int(108 * (1 - dist) + 54 * dist)
            px[x, y] = (r, g, b, 255)
    return bg


def build_small_advisor_icon(fitted_large: Image.Image) -> Image.Image:
    inner = fitted_large.resize(SMALL_INNER_SIZE, Image.Resampling.LANCZOS)

    card = Image.new("RGBA", (44, 56), (26, 28, 32, 255))
    draw = ImageDraw.Draw(card)
    draw.rectangle([0, 0, 43, 55], outline=(158, 146, 118, 255), width=2)
    card.paste(inner, (3, 3))

    canvas = Image.new("RGBA", SMALL_CANVAS_SIZE, (0, 0, 0, 0))
    rotated = card.rotate(SMALL_TILT_DEG, resample=Image.Resampling.BICUBIC, expand=True)
    ox = (SMALL_CANVAS_SIZE[0] - rotated.width) // 2
    oy = (SMALL_CANVAS_SIZE[1] - rotated.height) // 2
    canvas.alpha_composite(rotated, (ox, oy))

    frame_overlay = ASSETS_DIR / "advisor_frame.png"
    if frame_overlay.exists():
        with Image.open(frame_overlay) as ov:
            ov_rgba = ov.convert("RGBA").resize(SMALL_CANVAS_SIZE, Image.Resampling.LANCZOS)
            canvas.alpha_composite(ov_rgba)

    return canvas


def export_dds(rgba_img: Image.Image, out_dds: Path, texconv: str | None, magick: str | None):
    out_dds.parent.mkdir(parents=True, exist_ok=True)
    tmp_png = out_dds.with_suffix(".tmp.png")
    rgba_img.save(tmp_png, format="PNG")

    try:
        if texconv:
            subprocess.run(
                [texconv, "-f", "B8G8R8A8_UNORM", "-m", "1", "-y", "-o", str(out_dds.parent), str(tmp_png)],
                check=True,
                stdout=subprocess.DEVNULL,
            )
            (out_dds.parent / f"{tmp_png.stem}.dds").replace(out_dds)
        elif magick:
            subprocess.run(
                [magick, str(tmp_png), "-define", "dds:compression=none", "-define", "dds:mipmaps=0", str(out_dds)],
                check=True,
            )
        else:
            raise RuntimeError("Install Microsoft texconv.exe or ImageMagick ('magick') on PATH for .dds export.")
    finally:
        tmp_png.unlink(missing_ok=True)


def process_raw_images() -> int:
    if not RAW_DIR.exists():
        return 0

    texconv = shutil.which("texconv")
    magick = shutil.which("magick")
    studio_bg = load_or_create_studio_bg(LARGE_SIZE)
    converted = 0

    for src_path in sorted(RAW_DIR.rglob("*")):
        if src_path.suffix.lower() not in RAW_EXTENSIONS:
            continue

        rel_dir = src_path.parent.relative_to(RAW_DIR)
        large_dds = LEADERS_DIR / rel_dir / f"{src_path.stem}.dds"
        small_dds = IDEAS_DIR / rel_dir / f"idea_{src_path.stem}.dds"

        if (
            large_dds.exists()
            and small_dds.exists()
            and large_dds.stat().st_mtime >= src_path.stat().st_mtime
            and small_dds.stat().st_mtime >= src_path.stat().st_mtime
        ):
            continue

        with Image.open(src_path) as img:
            fg = ImageOps.fit(
                img.convert("RGBA"),
                LARGE_SIZE,
                method=Image.Resampling.LANCZOS,
                centering=(0.5, 0.25),
            )
            composited = Image.alpha_composite(studio_bg, fg)
            small_icon = build_small_advisor_icon(composited)

        export_dds(composited, large_dds, texconv, magick)
        export_dds(small_icon, small_dds, texconv, magick)
        converted += 1

    return converted


def classify_portrait(stem: str) -> tuple[str, str, bool]:
    name = stem.lower()
    gender = "female" if "female" in name else "male"
    is_generic = "generic" in name
    if "operative" in name or "spy" in name:
        role = "operative"
    elif "navy" in name or "admiral" in name:
        role = "navy"
    elif "pol" in name or "leader" in name:
        role = "political"
    elif "advisor" in name or "minister" in name:
        role = "advisor"
    elif "operative" in name or "spy" in name:
        role = "operative"
    else:
        role = "army"
    return role, gender, is_generic


def to_display_name(stem: str, tag: str) -> str:
    cleaned = re.sub(rf"^portrait_{re.escape(tag)}_", "", stem, flags=re.IGNORECASE)
    cleaned = re.sub(r"^(portrait_|land_|navy_|pol_|advisor_|female_)+", "", cleaned, flags=re.IGNORECASE)
    return cleaned.replace("_", " ").strip().title() or stem


def parse_traits(raw_traits: str, fallback: list[str]) -> list[str]:
    if not raw_traits:
        return fallback
    traits = [t.strip() for t in re.split(r"[;|,]", raw_traits) if t.strip()]
    invalid = [trait for trait in traits if not re.fullmatch(r"[A-Za-z0-9_]+", trait)]
    if invalid:
        raise ValueError(f"Invalid HOI4 trait token(s): {', '.join(invalid)}")
    return traits or fallback


def parse_int(val: str, default: int) -> int:
    if not val:
        return default
    try:
        return int(val)
    except ValueError as exc:
        raise ValueError(f"Expected a whole number, got '{val}'.") from exc


def parse_stat(meta: dict[str, str], field: str, default: int, *aliases: str) -> int:
    value = meta.get(field, "")
    if not value:
        value = next((meta.get(alias, "") for alias in aliases if meta.get(alias, "")), "")
    return parse_int(value, default)


def parse_roles(meta: dict[str, str], detected_role: str, character_id: str) -> list[str]:
    raw_roles = meta.get("roles") or meta.get("role") or detected_role
    roles = [role.strip().lower() for role in re.split(r"[;|,]", raw_roles) if role.strip()]
    allowed = {"army", "navy", "political", "advisor"}
    invalid = sorted(set(roles) - allowed)
    if invalid:
        raise ValueError(
            f"Unsupported role(s) for {character_id}: {', '.join(invalid)}. "
            f"Use roles from: {', '.join(sorted(allowed))}."
        )
    if not roles:
        raise ValueError(f"No usable role was found for {character_id}.")
    return list(dict.fromkeys(roles))


def parse_token(value: str, default: str, field: str, character_id: str) -> str:
    token = value or default
    if not re.fullmatch(r"[A-Za-z0-9_]+", token):
        raise ValueError(f"Invalid {field} token for {character_id}: '{token}'.")
    return token


def infer_default_ledger(roles: list[str], advisor_slot: str) -> str:
    slot = advisor_slot.lower()
    if "navy" in roles or "navy" in slot:
        return "navy"
    if "air" in slot:
        return "air"
    if "army" in roles or slot in {"army_chief", "high_command", "theorist"}:
        return "army"
    return ""


def role_traits(meta: dict[str, str], role: str) -> list[str]:
    return parse_traits(meta.get(f"{role}_traits", ""), parse_traits(meta.get("traits", ""), []))


def collect_portraits(overrides: dict[str, dict[str, str]]):
    large_sprites = []
    small_sprites = []
    pools = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    characters_by_tag = defaultdict(list)

    raw_paths = sorted(
        path for path in RAW_DIR.rglob("*") if path.is_file() and path.suffix.lower() in RAW_EXTENSIONS
    ) if RAW_DIR.exists() else []

    # Scope generation to explicit source images. Scanning every existing DDS in
    # gfx/leaders would recreate authored characters as generated entries.
    for raw_path in raw_paths:
        rel_dir = raw_path.parent.relative_to(RAW_DIR)
        dds_path = LEADERS_DIR / rel_dir / f"{raw_path.stem}.dds"
        idea_dds_path = IDEAS_DIR / rel_dir / f"idea_{raw_path.stem}.dds"
        if not dds_path.exists() or not idea_dds_path.exists():
            raise FileNotFoundError(f"Generated portrait pair is missing for {raw_path.relative_to(MOD_ROOT)}.")
        rel_path = dds_path.relative_to(MOD_ROOT).as_posix()
        large_sprite = f"GFX_{dds_path.stem}"
        small_sprite = f"GFX_idea_{dds_path.stem}"
        large_sprites.append((large_sprite, rel_path))

        rel_to_leaders = dds_path.relative_to(LEADERS_DIR)
        group = rel_to_leaders.parts[0] if len(rel_to_leaders.parts) > 1 else FALLBACK_FOLDER
        role, gender, is_generic = classify_portrait(dds_path.stem)

        if is_generic:
            pool_role = "political" if role == "advisor" else role
            pools[group][pool_role][gender].append(large_sprite)
        elif group != FALLBACK_FOLDER and len(group) == 3 and group.isupper():
            stem = re.sub(r"^portrait_", "", dds_path.stem, flags=re.IGNORECASE)
            stem = re.sub(rf"^{re.escape(group)}_", "", stem, flags=re.IGNORECASE)
            slug = re.sub(r"[^a-zA-Z0-9_]+", "_", stem).strip("_").lower()
            char_id = f"{group}_{slug}"
            meta = overrides.get(char_id.lower()) or overrides.get(dds_path.stem.lower()) or {}
            roles = parse_roles(meta, role, char_id)
            gender = (meta.get("gender") or gender).lower()
            if gender not in {"male", "female"}:
                raise ValueError(f"Gender for {char_id} must be 'male' or 'female', got '{gender}'.")
            sub_ideology = meta.get("sub_ideology") or meta.get("ideology") or DEFAULT_LEADER_IDEOLOGY
            if "political" in roles:
                sub_ideology = parse_token(sub_ideology, DEFAULT_LEADER_IDEOLOGY, "sub_ideology", char_id)
            default_advisor_slot = (
                "high_command" if "army" in roles or "navy" in roles else "political_advisor"
            )
            advisor_slot = parse_token(
                meta.get("advisor_slot", ""), default_advisor_slot, "advisor_slot", char_id
            )
            ledger = parse_token(
                meta.get("ledger", ""), infer_default_ledger(roles, advisor_slot), "ledger", char_id
            ) if meta.get("ledger") or infer_default_ledger(roles, advisor_slot) else ""
            if "advisor" in roles and advisor_slot == "high_command" and not meta.get("idea_token"):
                raise ValueError(
                    f"High-command advisor {char_id} needs an idea_token matching an existing idea."
                )
            idea_token = parse_token(
                meta.get("idea_token", ""), f"{char_id}_advisor", "idea_token", char_id
            )

            characters_by_tag[group].append({
                "id": char_id,
                "name": meta.get("name") or to_display_name(dds_path.stem, group),
                "roles": roles,
                "gender": gender,
                "large": large_sprite,
                "small": small_sprite,
                "sub_ideology": sub_ideology,
                "advisor_slot": advisor_slot,
                "ledger": ledger,
                "idea_token": idea_token,
                "traits": parse_traits(meta.get("traits", ""), []),
                "army_traits": role_traits(meta, "army"),
                "navy_traits": role_traits(meta, "navy"),
                "political_traits": role_traits(meta, "political"),
                "advisor_traits": role_traits(meta, "advisor"),
                "skill": parse_stat(meta, "skill", 2),
                "attack": parse_stat(meta, "attack_skill", 2, "attack"),
                "defense": parse_stat(meta, "defense_skill", 2, "defense"),
                "planning": parse_stat(meta, "planning_skill", 2, "planning"),
                "logistics": parse_stat(meta, "logistics_skill", 2, "logistics"),
                "maneuvering": parse_stat(meta, "maneuvering_skill", 2, "maneuvering"),
                "coordination": parse_stat(meta, "coordination_skill", 2, "coordination"),
            })

        small_path = idea_dds_path.relative_to(MOD_ROOT).as_posix()
        small_sprites.append((f"GFX_{idea_dds_path.stem}", small_path))

    return large_sprites, small_sprites, pools, characters_by_tag


def build_gfx(sprites: list[tuple[str, str]]) -> str:
    names = [name for name, _ in sprites]
    duplicates = sorted({name for name in names if names.count(name) > 1})
    if duplicates:
        raise ValueError(f"Duplicate sprite names: {', '.join(duplicates)}")
    lines = ["# Generated by tools/generate_character_portraits.py", "spriteTypes = {"]
    for name, tex_path in sprites:
        lines.extend([
            "\tspriteType = {",
            f'\t\tname = "{name}"',
            f'\t\ttexturefile = "{tex_path}"',
            "\t}",
        ])
    lines.append("}\n")
    return "\n".join(lines)


def format_gender_lists(role_dict: dict[str, list[str]], indent: str) -> list[str]:
    males = role_dict.get("male", [])
    females = role_dict.get("female", []) or males
    out = []
    for gender, items in (("male", males), ("female", females)):
        if items:
            joined = " ".join(f'"{s}"' for s in items)
            out.append(f"{indent}{gender} = {{ {joined} }}")
    return out


def format_pool_block(block_name: str, group_pools: dict) -> list[str]:
    lines = [f"{block_name} = {{"]
    for role in ("army", "navy", "operative"):
        role_lines = format_gender_lists(group_pools.get(role, {}), "\t\t")
        if role_lines:
            lines.append(f"\t{role} = {{")
            lines.extend(role_lines)
            lines.append("\t}")

    pol_lines = format_gender_lists(group_pools.get("political", {}), "\t\t\t")
    if pol_lines:
        lines.append("\tpolitical = {")
        for ideology in IDEOLOGIES:
            lines.append(f"\t\t{ideology} = {{")
            lines.extend(pol_lines)
            lines.append("\t\t}")
        lines.append("\t}")

    lines.append("}\n")
    return lines


def build_portraits_txt(pools: dict) -> str:
    lines = ["# Generated by tools/generate_character_portraits.py"]
    if FALLBACK_FOLDER in pools:
        lines.extend(format_pool_block("default", pools[FALLBACK_FOLDER]))

    for group, group_pools in sorted(pools.items()):
        if group != FALLBACK_FOLDER:
            lines.extend(format_pool_block(group, group_pools))

    return "\n".join(lines)


def format_traits_line(traits: list[str], indent: str) -> list[str]:
    if not traits:
        return []
    return [f"{indent}traits = {{ {' '.join(traits)} }}"]


def build_character_file(tag: str, chars: list[dict]) -> str:
    lines = ["# Generated by tools/generate_character_portraits.py", "characters = {"]
    for c in chars:
        lines.append(f"\t{c['id']} = {{")
        lines.append(f"\t\tname = {c['id']}")
        if c["gender"] == "female":
            lines.append("\t\tgender = female")
        lines.extend([
            "\t\tportraits = {",
            "\t\t\tcivilian = {",
            f"\t\t\t\tlarge = \"{c['large']}\"",
            f"\t\t\t\tsmall = \"{c['small']}\"",
            "\t\t\t}",
            "\t\t\tarmy = {",
            f"\t\t\t\tlarge = \"{c['large']}\"",
            f"\t\t\t\tsmall = \"{c['small']}\"",
            "\t\t\t}",
            "\t\t}",
        ])

        roles = c["roles"]
        if "political" in roles:
            lines.extend([
                "\t\tcountry_leader = {",
                f"\t\t\tideology = {c['sub_ideology']}",
                "\t\t\texpire = \"1050.1.1.1\"",
                *format_traits_line(c["political_traits"], "\t\t\t"),
                "\t\t}",
            ])
        if "navy" in roles:
            lines.extend([
                "\t\tnavy_leader = {",
                *format_traits_line(c["navy_traits"], "\t\t\t"),
                f"\t\t\tskill = {c['skill']}",
                f"\t\t\tattack_skill = {c['attack']}",
                f"\t\t\tdefense_skill = {c['defense']}",
                f"\t\t\tmaneuvering_skill = {c['maneuvering']}",
                f"\t\t\tcoordination_skill = {c['coordination']}",
                "\t\t}",
            ])
        if "advisor" in roles:
            advisor_traits = c["advisor_traits"]
            if not advisor_traits and c["advisor_slot"] == "political_advisor":
                advisor_traits = ["silent_workhorse"]
            lines.extend([
                "\t\tadvisor = {",
                f"\t\t\tslot = {c['advisor_slot']}",
                f"\t\t\tidea_token = {c['idea_token']}",
                *([f"\t\t\tledger = {c['ledger']}"] if c["ledger"] else []),
                *format_traits_line(advisor_traits, "\t\t\t"),
                "\t\t}",
            ])
        if "army" in roles:
            lines.extend([
                "\t\tcorps_commander = {",
                *format_traits_line(c["army_traits"], "\t\t\t"),
                f"\t\t\tskill = {c['skill']}",
                f"\t\t\tattack_skill = {c['attack']}",
                f"\t\t\tdefense_skill = {c['defense']}",
                f"\t\t\tplanning_skill = {c['planning']}",
                f"\t\t\tlogistics_skill = {c['logistics']}",
                "\t\t}",
            ])

        lines.append("\t}")
    lines.append("}\n")
    return "\n".join(lines)


def build_localisation_yml(characters_by_tag: dict[str, list[dict]]) -> str:
    lines = ["# Generated by tools/generate_character_portraits.py", "l_english:"]
    for tag, chars in sorted(characters_by_tag.items()):
        for c in chars:
            name = c["name"].replace("\\", "\\\\").replace('"', '\\"').replace("\n", " ")
            lines.append(f' {c["id"]}:0 "{name}"')
    return "\n".join(lines) + "\n"


def sync_history_recruits(characters_by_tag: dict[str, list[dict]]) -> int:
    HISTORY_COUNTRIES_DIR.mkdir(parents=True, exist_ok=True)
    synced_files = 0
    block_pattern = re.compile(
        rf"\n?{re.escape(BLOCK_START)}.*?{re.escape(BLOCK_END)}\n?",
        flags=re.DOTALL,
    )

    for tag, chars in sorted(characters_by_tag.items()):
        matches = sorted(
            path for path in HISTORY_COUNTRIES_DIR.glob("*.txt")
            if path.stem.upper() == tag or path.stem.upper().startswith(f"{tag} - ")
        )
        if len(matches) > 1:
            raise ValueError(f"Multiple history country files match {tag}: {', '.join(p.name for p in matches)}")
        target_file = matches[0] if matches else (HISTORY_COUNTRIES_DIR / f"{tag} - {tag}.txt")
        existing = target_file.read_text(encoding="utf-8-sig") if target_file.exists() else ""

        cleaned = block_pattern.sub("\n", existing).rstrip()
        manual_recruits = set(re.findall(r"recruit_character\s*=\s*([a-zA-Z0-9_]+)", cleaned))
        to_recruit = [c["id"] for c in chars if c["id"] not in manual_recruits]

        if to_recruit:
            block_lines = [BLOCK_START] + [f"recruit_character = {cid}" for cid in to_recruit] + [BLOCK_END]
            updated = (cleaned + "\n\n" + "\n".join(block_lines) + "\n").lstrip("\n")
        else:
            updated = (cleaned + "\n") if cleaned else ""

        target_file.write_text(updated, encoding="utf-8")
        synced_files += 1

    return synced_files


def write_generated(path: Path, content: str, encoding: str = "utf-8") -> None:
    marker = "# Generated by tools/generate_character_portraits.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        with path.open("r", encoding="utf-8-sig") as current:
            if current.readline().strip() != marker:
                raise FileExistsError(f"Refusing to overwrite unmarked, hand-authored file: {path}")
    path.write_text(content, encoding=encoding)


def main():
    overrides = load_character_overrides(CSV_METADATA)
    raw_count = sum(
        1 for path in RAW_DIR.rglob("*") if path.is_file() and path.suffix.lower() in RAW_EXTENSIONS
    ) if RAW_DIR.exists() else 0
    if raw_count == 0:
        raise FileNotFoundError(f"No source portraits found in {RAW_DIR}.")

    converted = process_raw_images()
    large_sprites, small_sprites, pools, characters_by_tag = collect_portraits(overrides)

    write_generated(GFX_PORTRAITS_OUTPUT, build_gfx(large_sprites))
    write_generated(GFX_IDEAS_OUTPUT, build_gfx(small_sprites))
    write_generated(PORTRAITS_OUTPUT, build_portraits_txt(pools))

    for tag, chars in sorted(characters_by_tag.items()):
        char_file = CHARACTERS_DIR / f"{tag}_generated_characters.txt"
        write_generated(char_file, build_character_file(tag, chars))

    write_generated(LOC_OUTPUT, build_localisation_yml(characters_by_tag), encoding="utf-8-sig")
    synced = sync_history_recruits(characters_by_tag)

    total_chars = sum(len(v) for v in characters_by_tag.values())
    print(f"Converted {converted} portraits | {total_chars} characters ({len(overrides)} CSV rules) | synced {synced} history files.")


if __name__ == "__main__":
    main()

