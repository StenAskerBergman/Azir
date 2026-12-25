"""Check NIO's local focus IDs, prerequisites and absolute positions; not an engine parser."""
from collections import defaultdict
from pathlib import Path
import re

from check_nox_baseline import focus


source = Path("common/national_focus/NIO_politics.txt").read_text(encoding="utf-8-sig")
ids = re.findall(r"focus\s*=\s*\{\s*id\s*=\s*(NIO_\w+)", source)
assert len(ids) == len(set(ids)), "duplicate NIO focus ID"
positions = defaultdict(list)
for name in ids:
    body = focus(source, name)
    assert "relative_position_id" not in body, f"layout check needs relative-position support: {name}"
    x = re.search(r"\bx\s*=\s*(-?\d+)", body)
    y = re.search(r"\by\s*=\s*(-?\d+)", body)
    assert x and y, f"missing coordinates: {name}"
    positions[(int(x.group(1)), int(y.group(1)))].append(name)
    for prereq in re.findall(r"prerequisite\s*=\s*\{([^}]*)\}", body):
        for parent in re.findall(r"\bfocus\s*=\s*(NIO_\w+)", prereq):
            assert parent in ids, f"{name} has missing prerequisite {parent}"
collisions = {position: names for position, names in positions.items() if len(names) > 1}
assert not collisions, f"overlapping focus positions: {collisions}"
print(f"NIO focus source layout: {len(ids)} unique nodes with no exact coordinate collisions; native display unverified.")
