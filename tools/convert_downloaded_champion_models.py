"""Convert recent League GLBs into faction-selectable HOI4 infantry models.

This is deliberately scoped to the 2026-12-02 Downloads batch and the six
separate Christmas Void GLBs. Blender exports every model; texconv builds DDS
maps; one model per champion supplies animations for compatible sibling skins.
Exact byte-for-byte duplicates are represented once and recorded in the CSV.
"""
import argparse
import csv
import hashlib
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAMPIONS = Path(r"E:\Downloads\League Universe\3D Models + Animations\Champions")
CHRISTMAS = Path(r"E:\Downloads\League Universe\3D Models + Animations\christmas")
BLENDER = Path(r"E:\Program Files\Blender Foundation\Blender 5.2\blender.exe")
TEXCONV = Path(r"E:\Downloads\Azir-HOI4-conversion\texconv.exe")
CONVERTER = ROOT / "tools" / "build_hoi4_skin_variant.py"
PLAN = ROOT / "documentation" / "Downloaded Champion Model Integration.csv"

# Existing character packages determine these Runeterra country tags. For
# champions without one, the value is their established region/country in this
# mod's country roster. Attachments inherit their champion's country.
TAGS = {
    "aatrox": "XER", "anivia": "FRT", "ashe": "AVA", "braum": "FRT",
    "blitzcrank": "ZAU", "diana": "TAR", "fizz": "BLG", "garen": "DEM",
    "gragas": "FRE", "graves": "BLG", "heimerdinger": "PLT", "illaoi": "BLG",
    "irelia": "ION", "jax": "VOI", "jayce": "PLT", "jinx": "ZAU",
    "karma": "ION", "katarina": "NOX", "kaisa": "VOI", "kled": "NOX",
    "leona": "TAR", "lee_sin": "ION", "lissandra": "FRO", "lucian": "DEM",
    "lux": "DEM", "malphite": "IXT", "maokai": "SHI", "miss_fortune": "BLG",
    "mordekaiser": "NOX", "olaf": "FRT", "ornn": "FRT", "pantheon": "TAR",
    "pyke": "BLG", "quinn": "DEM", "ryze": "SHU", "sejuani": "WIN",
    "singed": "ZAU", "skarner": "IXT", "swain": "NOX", "taliyah": "SHU",
    "tristana": "BND", "twisted_fate": "BLG", "tryndamere": "NBC",
    "twitch": "ZAU", "yasuo": "ION", "gangplank": "BLG", "graves": "BLG",
    "aatrox": "XER", "sylas": "MRE", "ryze": "SHU", "jhin": "ION",
    "renata_glasc": "ZAU",
}
ALIASES = {
    "valor": "quinn", "aniviaegg": "anivia", "bluefish": "jax",
    "goldfish": "jax", "grampophone": "jax", "kingdoms": "jax",
    "crate": "gangplank", "barrel": "gangplank", "fortune": "miss_fortune",
    "glasc": "renata_glasc",
}
CHAMPION_SLUGS = sorted(TAGS, key=len, reverse=True)
TAG_RE = re.compile(r"^([A-Z0-9]{2,4})_infantry_alt_(\d+)_entity$")


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def champion_for(path):
    stem = path.stem.casefold().replace("'", "").replace(" ", "_")
    found = [champ for champ in CHAMPION_SLUGS if champ.replace("'", "") in stem]
    if found:
        return found[0]
    for alias, champ in ALIASES.items():
        if alias in stem:
            return champ
    return None


def input_files():
    recent = [p for p in CHAMPIONS.rglob("*.glb")
              if "overlap" not in p.relative_to(CHAMPIONS).parts
              if p.stat().st_mtime >= 1796170000]
    holiday = list(CHRISTMAS.glob("*.glb"))
    return sorted(recent, key=lambda p: p.name.casefold()), sorted(holiday, key=lambda p: p.name.casefold())


def existing_indices():
    found = {}
    for path in (ROOT / "gfx" / "entities").glob("*.asset"):
        try:
            text = path.read_text(encoding="utf-8-sig", errors="ignore")
        except OSError:
            continue
        for name in re.findall(r'name\s*=\s*"([A-Za-z0-9_]+)"', text):
            match = TAG_RE.fullmatch(name)
            if match:
                tag, idx = match.groups()
                found[tag] = max(found.get(tag, -1), int(idx))
    return found


def bundle_complete(record):
    stem = record["entity"].removesuffix("_entity")
    model_dir = ROOT / "gfx" / "models" / "units" / stem
    asset = ROOT / "gfx" / "entities" / f"{stem}.asset"
    gfx = ROOT / "gfx" / "entities" / f"{stem}.gfx"
    mesh = model_dir / f"{stem}.mesh"
    if not all(p.is_file() for p in (asset, gfx, mesh)):
        return False
    if record["entity"] not in asset.read_text(encoding="utf-8-sig", errors="ignore"):
        return False
    if not list(model_dir.glob("*.dds")) or list(model_dir.glob("*.png")):
        return False
    gfx_text = gfx.read_text(encoding="utf-8-sig", errors="ignore")
    if f'file = "gfx/models/units/{stem}/{stem}.mesh"' not in gfx_text:
        return False
    local_animation_asset = model_dir / f"{stem}_animations.asset"
    if local_animation_asset.is_file():
        animation_text = local_animation_asset.read_text(encoding="utf-8-sig", errors="ignore")
        for filename in re.findall(r'file\s*=\s*"([^"]+\.anim)"', animation_text):
            if not (model_dir / filename).is_file():
                return False
    return True


def make_plan():
    recent, holiday = input_files()
    records, hashes = [], {}
    indices = existing_indices()
    next_slot = {tag: index + 1 for tag, index in indices.items()}
    prior = {}
    prior_by_hash = {}
    if PLAN.is_file():
        with PLAN.open(encoding="utf-8-sig", newline="") as f:
            for old in csv.DictReader(f):
                if old.get("entity") and old.get("status") not in {"duplicate", "unmatched"}:
                    prior[old["source"]] = old
                    prior_by_hash[old["sha256"]] = old
    for path, is_christmas in [(p, False) for p in recent] + [(p, True) for p in holiday]:
        digest = sha256(path)
        if is_christmas:
            name = path.stem.casefold()
            champ = next((unit for unit in ("baron", "rift_herald", "voidgrub", "voidmite")
                          if unit in name), None)
        else:
            champ = champion_for(path)
        if not champ:
            records.append({"source": str(path), "sha256": digest, "champion": "", "tag": "VOI" if is_christmas else "", "entity": "", "status": "unmatched", "note": "No confident champion-to-faction match"})
            continue
        tag = "VOI" if is_christmas else TAGS[champ]
        if digest in hashes:
            records.append({"source": str(path), "sha256": digest, "champion": champ, "tag": tag, "entity": hashes[digest], "status": "duplicate", "note": "Byte-identical source; one visual entry is sufficient"})
            continue
        old = prior.get(str(path)) or prior_by_hash.get(digest)
        if old and old.get("sha256") == digest and old.get("tag") == tag:
            entity = old["entity"]
        else:
            slot = next_slot.get(tag, 0)
            next_slot[tag] = slot + 1
            entity = f"{tag}_infantry_alt_{slot}_entity"
        hashes[digest] = entity
        status = "converted" if old and old.get("sha256") == digest and old.get("status") == "converted" else "planned"
        record = {"source": str(path), "sha256": digest, "champion": champ, "tag": tag, "entity": entity, "status": status, "note": "Christmas Void model; infantry model-selector alternative" if is_christmas else "Division-designer infantry model alternative"}
        if status == "converted" and not bundle_complete(record):
            record["status"] = "planned"
        records.append(record)
    return records


def run_conversion(record, base_record=None):
    src = Path(record["source"])
    stem = record["entity"].removesuffix("_entity")
    model_dir = ROOT / "gfx" / "models" / "units" / stem
    asset = ROOT / "gfx" / "entities" / f"{stem}.asset"
    if base_record:
        base_stem = base_record["entity"].removesuffix("_entity")
        base_asset = ROOT / "gfx" / "entities" / f"{base_stem}.asset"
        base_mesh = ROOT / "gfx" / "models" / "units" / base_stem / f"{base_stem}.mesh"
        base_args = [str(base_asset), str(base_mesh)]
    else:
        base_args = ["-", "-"]
    command = [str(BLENDER), "--background", "--python-exit-code", "1", "--python", str(CONVERTER), "--",
               str(src), str(model_dir), record["entity"], *base_args]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, errors="replace")
    if result.returncode:
        record["status"] = "conversion_failed"
        record["note"] = (result.stdout + "\n" + result.stderr)[-1800:].replace("\r", " ").replace("\n", " | ")
        return record
    pngs = sorted(model_dir.glob("*.png"))
    for png in pngs:
        dds = subprocess.run([str(TEXCONV), "-nologo", "-y", "-f", "BC3_UNORM", "-o", str(model_dir), str(png)],
                             cwd=ROOT, capture_output=True, text=True, errors="replace")
        if dds.returncode or not png.with_suffix(".dds").is_file():
            record["status"] = "texture_failed"
            record["note"] = (dds.stdout + "\n" + dds.stderr)[-1000:].replace("\r", " ").replace("\n", " | ")
            return record
        png.unlink()
    if not pngs:
        record["status"] = "no_textures"
        record["note"] = "Converter emitted no base-color texture"
        return record
    record["status"] = "converted"
    record["note"] = f"{len(pngs)} DDS texture(s); selector entity registered"
    return record


def write_plan(records):
    PLAN.parent.mkdir(parents=True, exist_ok=True)
    with PLAN.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["source", "sha256", "champion", "tag", "entity", "status", "note"])
        w.writeheader()
        w.writerows(records)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--plan-only", action="store_true")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    records = make_plan()
    write_plan(records)
    planned = [r for r in records if r["status"] == "planned"]
    if args.plan_only:
        print(f"PLANNED {len(planned)} unique models; see {PLAN}")
        for r in records:
            if r["status"] in {"unmatched", "duplicate"}:
                print(f"{r['status'].upper()} {Path(r['source']).name}: {r['note']}")
        return
    # Each champion's first model derives its own skeleton/actions. Later skins
    # share that champion's animations when their skeleton names are compatible.
    all_groups, pending_groups = {}, {}
    for rec in records:
        if rec["status"] in {"planned", "converted"}:
            all_groups.setdefault(rec["champion"], []).append(rec)
    for rec in planned:
        pending_groups.setdefault(rec["champion"], []).append(rec)
    bases, siblings = [], []
    for champ, group in pending_groups.items():
        candidates = all_groups[champ]
        base = next((rec for rec in candidates if rec["status"] == "converted"), candidates[0])
        if base["status"] == "planned":
            bases.append((champ, base))
        siblings.extend((rec, base) for rec in group if rec is not base)
    bases_by_champion = {}
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {pool.submit(run_conversion, rec): (champ, rec) for champ, rec in bases}
        for future in as_completed(futures):
            result = future.result()
            champ, rec = futures[future]
            if result["status"] == "converted":
                bases_by_champion[champ] = rec
            print(f"{result['status'].upper()} {Path(result['source']).name} {result['note']}", flush=True)
    jobs = []
    for rec, planned_base in siblings:
        usable_base = bases_by_champion.get(rec["champion"])
        if usable_base is None and planned_base["status"] == "converted":
            usable_base = planned_base
        jobs.append((rec, usable_base))
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {pool.submit(run_conversion, rec, base): rec for rec, base in jobs}
        for future in as_completed(futures):
            result = future.result()
            print(f"{result['status'].upper()} {Path(result['source']).name} {result['note']}", flush=True)
    by_source = {r["source"]: r for r in records}
    # Refresh the report after asynchronous conversions.
    write_plan(list(by_source.values()))
    counts = {}
    for rec in records:
        counts[rec["status"]] = counts.get(rec["status"], 0) + 1
    print("FINAL", counts)


if __name__ == "__main__":
    main()
