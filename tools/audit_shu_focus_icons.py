"""Audit Shurima focus icons: broken sprite refs, missing textures, placeholder icons.
Usage: python -B tools/audit_shu_focus_icons.py [mod_dir]   (paths below follow Planner.md)
"""
import os, re, sys, json, glob
MOD = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = "E:/SteamLibrary/steamapps/common/Hearts of Iron IV"
RT = "E:/SteamLibrary/steamapps/workshop/content/394360/3032467701"
QU = "E:/SteamLibrary/steamapps/workshop/content/394360/3297129305"
LAYERS = [("Azir", MOD), ("Quarior", QU), ("Runeterra", RT), ("vanilla", GAME)]
extra_vanilla = glob.glob(GAME + "/integrated_dlc/*") + glob.glob(GAME + "/dlc/*")

def strip(t): return re.sub(r"#[^\n]*", "", t)
sprites = {}  # name_lower -> (layer, file, texture)
def load(layer, root):
    for f in glob.glob(root + "/interface/**/*.gfx", recursive=True):
        t = strip(open(f, encoding="utf-8", errors="replace").read())
        for m in re.finditer(r'name\s*=\s*"?([\w\-\.]+)"?\s+texturefile\s*=\s*"([^"]+)"', t, re.I):
            sprites.setdefault(m.group(1).lower(), (layer, os.path.relpath(f, root).replace("\\", "/"), m.group(2), m.group(1)))
for l, r in LAYERS: load(l, r)
for r in extra_vanilla: load("vanilla-dlc", r)

def tex_exists(p):
    p = p.replace("\\", "/")
    roots = [MOD, QU, RT, GAME] + extra_vanilla
    for r in roots:
        for cand in (p, os.path.splitext(p)[0] + ".dds", os.path.splitext(p)[0] + ".tga", os.path.splitext(p)[0] + ".png"):
            if os.path.exists(os.path.join(r, cand)): return True
    return False

# parse focuses
txt = open(os.path.join(MOD, "common/national_focus/shurima_focus.txt"), encoding="utf-8").read()
lines = strip(txt).split("\n")
focuses = []  # (id, line, [icons])
cur = None; depth = 0; focus_depth = None; in_icon = None
for n, ln in enumerate(lines, 1):
    s = ln.strip()
    if re.match(r"(shared_)?focus\s*=\s*\{", s) and focus_depth is None:
        focus_depth = depth; cur = {"id": None, "line": n, "icons": []}
    if cur is not None:
        m = re.match(r"id\s*=\s*(\w+)", s)
        if m and cur["id"] is None: cur["id"] = m.group(1)
        m = re.match(r"icon\s*=\s*([\w\.]+)", s)
        if m: cur["icons"].append(m.group(1))
        if re.match(r"icon\s*=\s*\{", s): in_icon = depth
        elif in_icon is not None:
            cur["icons"] += [x for x in re.findall(r"\b(GFX_\w+)", s)]
    depth += ln.count("{") - ln.count("}")
    if in_icon is not None and depth <= in_icon: in_icon = None
    if focus_depth is not None and depth <= focus_depth:
        focuses.append(cur); cur = None; focus_depth = None

loc = {}
for f in glob.glob(MOD + "/localisation/english/*.yml") + glob.glob(RT + "/localisation/english/*.yml"):
    for m in re.finditer(r'^\s*([\w\.]+):\d*\s*"(.*)"', open(f, encoding="utf-8-sig", errors="replace").read(), re.M):
        loc.setdefault(m.group(1), m.group(2))

use = {}
for f in focuses:
    for i in f["icons"]: use.setdefault(i, []).append(f["id"])
out = {"unresolved": [], "no_texture": [], "unknown": [], "shared_placeholder": [], "total": len(focuses)}
for f in focuses:
    for ic in f["icons"]:
        d = sprites.get(ic.lower())
        row = {"id": f["id"], "line": f["line"], "icon": ic, "name": loc.get(f["id"], "")}
        if not d: out["unresolved"].append(row); continue
        row["layer"], row["file"], row["tex"] = d[0], d[1], d[2]
        if d[3] != ic: row["case_mismatch"] = d[3]
        if d[0] in ("Azir", "Quarior", "Runeterra") and not tex_exists(d[2]): out["no_texture"].append(row)
        if ic.lower() == "gfx_goal_unknown": out["unknown"].append(row)
        elif ic in ("GFX_SHU_question_of_slavery", "GFX_SHU_imperial_courts") and f["id"] not in ("SHU_question_of_slavery", "SHU_imperial_courts"):
            out["shared_placeholder"].append(row)
for k in ("unresolved", "no_texture", "unknown", "shared_placeholder"):
    print("==", k, len(out[k]))
    for r in out[k]: print("  ", r["line"], r["id"], "|", r["icon"], "|", r.get("layer",""), r.get("tex",""), "|", r["name"], "| CASE:"+r["case_mismatch"] if "case_mismatch" in r else "")
print("== focuses parsed", len(focuses), "| with no icon:", [f["id"] for f in focuses if not f["icons"]])
