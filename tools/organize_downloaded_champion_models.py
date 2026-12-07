"""Move the recent Downloads GLBs into one folder per champion, preserving overlap."""
import csv
import hashlib
import shutil
from datetime import datetime
from pathlib import Path

from convert_downloaded_champion_models import CHAMPIONS, PLAN, champion_for


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def display_name(slug):
    names = {"kaisa": "Kai'Sa", "lee_sin": "Lee Sin", "miss_fortune": "Miss Fortune",
             "twisted_fate": "Twisted Fate", "renata_glasc": "Renata Glasc"}
    return names.get(slug, slug.replace("_", " ").title())


def main():
    archive = CHAMPIONS.resolve()
    files = [p for p in archive.rglob("*.glb")
             if "overlap" not in p.relative_to(archive).parts
             and datetime.fromtimestamp(p.stat().st_mtime).date().isoformat() == "2026-12-02"]
    moved = []
    for source in sorted(files, key=lambda p: p.name.casefold()):
        champ = champion_for(source)
        if not champ:
            raise SystemExit(f"No champion folder for {source.name}")
        destination_dir = (archive / display_name(champ)).resolve()
        if archive not in destination_dir.parents:
            raise SystemExit(f"Refusing destination outside archive: {destination_dir}")
        destination_dir.mkdir(parents=True, exist_ok=True)
        destination = destination_dir / source.name
        if source.resolve() == destination.resolve():
            continue
        if destination.exists():
            if sha256(source) != sha256(destination):
                raise SystemExit(f"Destination name collision: {destination}")
            raise SystemExit(f"Duplicate already in champion folder: {destination}")
        source.rename(destination)
        moved.append((source, destination))

    if PLAN.is_file():
        with PLAN.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
            fieldnames = list(rows[0]) if rows else []
        for row in rows:
            source = Path(row["source"])
            match = next((dest for old, dest in moved if old == source), None)
            if match:
                row["source"] = str(match)
        with PLAN.open("w", encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    print(f"MOVED {len(moved)} recent GLBs into {len({d.parent for _, d in moved})} champion folders")
    for src, dst in moved:
        print(f"{src.name} -> {dst.parent.name}")


if __name__ == "__main__":
    main()
