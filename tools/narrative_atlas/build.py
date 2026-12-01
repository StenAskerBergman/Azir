"""Build an offline narrative atlas from the mods in the local HOI4 playset."""
import argparse
import bisect
import base64
import io
import json
import re
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
USER = HERE.parents[3]
FOLDERS = {"events": "Event", "common/decisions": "Decision",
           "common/national_focus": "Focus", "common/on_actions": "Hook",
           "common/scripted_effects": "Effect"}
TOKEN = re.compile(r'#[^\n]*|"(?:\\.|[^"\\])*"|[{}]|[<>=!?]+|[^\s{}#<>=!?"]+')
EVENT = {"country_event", "news_event", "state_event", "unit_leader_event", "operative_leader_event"}


@dataclass
class Field:
    key: str
    val: str
    children: list
    start: int
    end: int


def parse(s):
    tokens = [m for m in TOKEN.finditer(s) if not m[0].startswith("#")]
    def group(i):
        fields = []
        while i < len(tokens) and tokens[i][0] != "}":
            start = tokens[i].start()
            key = tokens[i][0]
            i += 1
            if i < len(tokens) and tokens[i][0] in ("=", "<", ">", "<=", ">=", "!=", "?="):
                i += 1
                if i == len(tokens):
                    break
                val = tokens[i][0]
                i += 1
                children = []
                if val == "{":
                    children, i = group(i)
                fields.append(Field(key, val.strip('"'), children, start, tokens[i-1].end()))
            elif key == "{":
                _, i = group(i)
            else:
                fields.append(Field("", key, [], start, tokens[i-1].end()))
        return fields, min(i + 1, len(tokens))
    return group(0)[0]


def value(f, key, default=""):
    return next((x.val for x in f.children if x.key == key and x.val != "{"), default)


def walk(fields):
    for f in fields:
        yield f
        yield from walk(f.children)


def inventory(user):
    files = {}
    layers = []
    roots = []
    for descriptor in json.loads((user / "dlc_load.json").read_text())["enabled_mods"]:
        desc = (user / descriptor).read_text(encoding="utf-8-sig")
        root = Path(re.search(r'(?m)^path\s*=\s*"([^"]+)"', desc)[1])
        if not root.is_dir():
            raise ValueError(f"Missing mod folder {root}")
        layers.append(root.name)
        roots.append(root)
        for replace in re.findall(r'(?m)^replace_path\s*=\s*"([^"]+)"', desc):
            prefix = replace.lower().rstrip("/") + "/"
            files = {k:v for k,v in files.items() if not k.startswith(prefix)}
        for folder in FOLDERS:
            for p in sorted((root / folder).glob("*.txt")):
                files[p.relative_to(root).as_posix().lower()] = p
        for p in sorted((root / "localisation").rglob("*l_english.yml")):
            files[p.relative_to(root).as_posix().lower()] = p
    return files, layers, roots


def definitions(kind, roots):
    for f in roots:
        if f.val != "{":
            continue
        if kind == "Event" and f.key in EVENT:
            yield value(f,"id"), f
        elif kind == "Focus":
            for x in ([f] if f.key == "shared_focus" else f.children):
                if x.key in ("focus","shared_focus","joint_focus") and x.val == "{":
                    yield value(x,"id"), x
        elif kind in ("Hook","Decision"):
            for x in f.children:
                if x.val == "{":
                    yield x.key, x
        elif kind == "Effect":
            yield f.key, f


GAME = Path("E:/SteamLibrary/steamapps/common/Hearts of Iron IV")


def thumbnails(roots, wanted):
    from PIL import Image
    bindings = {}
    gfx = {}
    for root in roots:
        gfx.update({p.name.lower(): p for p in sorted((root/"interface").glob("*.gfx"))})
    for path in gfx.values():
        script = path.read_text(encoding="utf-8-sig", errors="replace")
        for block in re.finditer(r"(?i)\bspriteType\s*=\s*\{([^{}]*)", script):
            name = re.search(r'(?i)\bname\s*=\s*"([^"]+)"',block[1])
            texture = re.search(r'(?i)\btexturefile\s*=\s*"([^"]+)"',block[1])
            if name and name[1] in wanted and texture:
                bindings[name[1]] = texture[1]
    result = {}
    for name, texture in bindings.items():
        path = next((root/texture for root in reversed(roots) if (root/texture).is_file()),None)
        if path:
            try:
                with Image.open(path) as image:
                    image.thumbnail((68,60), Image.Resampling.LANCZOS)
                    stream = io.BytesIO()
                    image.save(stream,format="PNG")
                result[name] = "data:image/png;base64," + base64.b64encode(stream.getvalue()).decode()
            except (OSError,NotImplementedError):
                continue
    return result


def build(user, game=GAME):
    files, layers, mod_roots = inventory(user)
    loc = {}
    base_loc = game/"localisation/english/focus_l_english.yml"
    if base_loc.is_file():
        files = {"base/focus_l_english.yml":base_loc, **files}
    for k,p in files.items():
        if k.endswith(".yml"):
            for key,val in re.findall(r'^\s*([^\s:#]+):\d*\s*"((?:\\.|[^"\\])*)"',p.read_text(encoding="utf-8-sig", errors="replace"),re.M):
                loc[key] = val.replace(r'\"','"').replace(r'\n','\n')
    def label(key):
        return re.sub(r"Â§.","",loc.get(key,key))
    nodes = []
    index = defaultdict(list)
    work = []
    trees = []
    shared_children = defaultdict(list)
    shared_ids = defaultdict(list)
    for path,p in files.items():
        folder = path.rsplit("/",1)[0]
        if folder not in FOLDERS:
            continue
        kind = FOLDERS[folder]
        s = p.read_text(encoding="utf-8-sig", errors="replace")
        lines = [m.start() for m in re.finditer("\n",s)]
        roots = parse(s)
        if kind == "Focus":
            for tree in roots:
                if tree.key == "focus_tree":
                    trees.append(dict(name=value(tree,"id",p.stem), file=str(p),
                                      shared=[x.val for x in tree.children if x.key == "shared_focus" and x.val != "{"],
                                      ids=[value(x,"id") for x in tree.children if x.key in ("focus","joint_focus")]))
        for key,f in definitions(kind,roots):
            if not key:
                continue
            i = len(nodes)
            index[kind,key].append(i)
            work.append((f,s))
            nodes.append(dict(id=key,kind=kind,title=label(value(f,"title",key)),desc=label(value(f,"desc",key+"_desc")) if value(f,"desc",key+"_desc") in loc else "",file=str(p),line=bisect.bisect_left(lines,f.start)+1,groups=[],raw=s[f.start:f.end]))
            if kind == "Focus":
                req = [[a.val for a in x.children if a.key == "focus"] for x in f.children if x.key == "prerequisite"]
                nodes[-1].update(requires=req, icon=value(f,"icon"), shared=f.key=="shared_focus",
                                 excludes=[a.val for x in f.children if x.key=="mutually_exclusive" for a in x.children if a.key=="focus"],
                                 anchor=value(f,"relative_position_id"), layoutX=value(f,"x","0"))
                if f.key == "shared_focus":
                    shared_ids[key].append(i)
                    for group in req:
                        for parent in group:
                            shared_children[parent].append(key)
            timers = []
            for x in f.children:
                if kind == "Focus" and x.key == "cost":
                    timers.append(f"Focus cost: {x.val} points")
                elif x.key in ("days_remove","days_mission_timeout","days_re_enable","mean_time_to_happen"):
                    timers.append(s[x.start:x.end].strip())
            nodes[-1]["timers"] = timers
    readers = defaultdict(set)
    prereqs = defaultdict(set)
    for i,(f,s) in enumerate(work):
        for gate in f.children:
            if gate.key in ("available","visible","trigger","activation","allow_branch"):
                for x in walk(gate.children):
                    if x.key in ("has_country_flag","has_global_flag"):
                        readers[x.key,x.val].add(i)
            if gate.key == "prerequisite":
                for x in gate.children:
                    if x.key == "focus":
                        prereqs[x.val].add(i)
    for i,(f,s) in enumerate(work):
        n = nodes[i]
        sections = [x for x in f.children if x.key in ("option","immediate","after","completion_reward","select_effect","complete_effect","timeout_effect","cancel_effect","remove_effect","bypass_effect")]
        if n["kind"] in ("Effect","Hook"):
            sections = [f]
        for section in sections:
            g = dict(name=label(value(section,"name",section.key)),raw=s[section.start:section.end],edges=[])
            n["groups"].append(g)
            def edge(j,why,ctx="",delay=""):
                e = [j,why,ctx,delay]
                if e not in g["edges"]:
                    g["edges"].append(e)
            def scan(xs,ctx):
                for x in xs:
                    k,v = x.key,x.val
                    target = value(x,"id",v)
                    if k in EVENT:
                        delay = " ".join(f"{t.key}={t.val}" for t in x.children if t.key in ("days","hours","random_days","random_hours"))
                        matches = index["Event",target]
                        for j in matches:
                            edge(j,"Event call",ctx,delay)
                        if not matches:
                            edge(-1,"Unresolved event",ctx+" "+target,delay)
                    elif k in ("events","random_events"):
                        for entry in x.children:
                            for j in index["Event",entry.val]:
                                edge(j,k,ctx+" "+entry.key)
                    elif ( "Effect", k) in index:
                        for j in index["Effect",k]:
                            edge(j,"Scripted effect",ctx)
                    elif k in ("activate_mission","activate_decision","complete_national_focus"):
                        for j in index["Focus" if k=="complete_national_focus" else "Decision",value(x,"decision",v)]:
                            edge(j,k,ctx)
                    elif k in ("set_country_flag","set_global_flag"):
                        for j in sorted(readers[k.replace("set_","has_"),value(x,"flag",v)]):
                            edge(j,"Condition references flag",v)
                    elif x.children and k not in ("limit","trigger","ai_chance","modifier"):
                        scan(x.children,(ctx+" â€º "+k).strip(" â€º"))
            scan(section.children,"")
        if n["kind"] == "Focus" and prereqs[n["id"]]:
            n["groups"].append(dict(name="Later focuses",raw="Each destination lists this focus in a prerequisite group. Inspect its other requirements and exclusions.",edges=[[j,"Prerequisite","", ""] for j in sorted(prereqs[n["id"]])]))
    for tree in trees:
        members = {i for key in tree.pop("ids") for i in index["Focus",key] if nodes[i]["file"] == tree["file"]}
        pending = tree.pop("shared")
        seen = set()
        while pending:
            key = pending.pop()
            if key not in seen:
                seen.add(key)
                members.update(shared_ids[key])
                pending.extend(shared_children[key])
        tree["members"] = sorted(members)
    icons = thumbnails([game,*mod_roots],{n["icon"] for n in nodes if n["kind"]=="Focus"})
    return dict(nodes=nodes,layers=layers,trees=trees,icons=icons)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--user-dir",type=Path,default=USER)
    ap.add_argument("--output",type=Path,required=True)
    ap.add_argument("--game-dir",type=Path,default=GAME)
    args = ap.parse_args()
    data = build(args.user_dir,args.game_dir)
    html = (HERE/"viewer.html").read_text(encoding="utf-8")
    html = html.replace("</html>", (HERE/"campaign.html").read_text(encoding="utf-8-sig") + "</html>")
    html = html.replace("/*FOCUS_VIEW*/",(HERE/"focus-view.js").read_text(encoding="utf-8-sig"))
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(html.replace("/*ATLAS_DATA*/null",json.dumps(data,ensure_ascii=False).replace("<",r"\u003c")),encoding="utf-8")
    print(f"{len(data['nodes'])} definitions written to {args.output}")
