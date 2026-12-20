"""Rebuild the five standalone Ionian focus maps from the live script and English names."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
focus_dir = root / "common/national_focus"
countries = {"ION": ("Navori", 162), "BHL": ("Bahrl", 82), "SXN": ("Shon-Xan", 91),
             "HJO": ("Houhjo", 84), "ZHY": ("Zhyun", 91)}
names = {}
for tag in countries:
    for path in (root / "localisation/english").glob(tag+"*.yml"):
        names.update(re.findall(r'(?m)^\s*(\w+):\d*\s+"(.*)"', path.read_text(encoding="utf-8-sig")))


def focus_text(key):
    value = names[key]
    alias = re.fullmatch(r"\$(\w+)\$", value)
    return names[alias[1]] if alias else value


def blocks(source, kinds):
    """Yield named blocks directly inside this scope, ignoring strings and comments."""
    depth = 0
    tokens = r'#[^\n]*|"(?:\\.|[^"\\])*"|(\w+)\s*=\s*\{|[{}]'
    for token in re.finditer(tokens, source):
        if token[0][0] in '#"':
            continue
        if token[0] == "}":
            depth -= 1
            assert depth >= 0, "Unmatched }"
            if depth == 0 and kind in kinds:
                yield kind, source[start:token.end()]
        else:
            if depth == 0:
                kind, start = token[1], token.start()
            depth += 1
    assert depth == 0, "Unclosed focus block"


def tree_members(source, tree_id):
    """Resolve declared ownership for the preview, not engine visibility.

    check_navori_governments separately checks the legacy branches that HOI4
    displayed under shared parents even though they belong to the other tree.
    """
    shared, local, trees, seen = {}, {}, {}, set()

    def register(block, dest):
        key = re.search(r"\bid\s*=\s*(\w+)", block)[1]
        assert key not in seen, ("Duplicate definition", key)
        seen.add(key)
        if dest is not None:
            dest[key] = block

    for kind, block in blocks(source, {"focus_tree", "shared_focus", "joint_focus"}):
        if kind != "focus_tree":
            register(block, shared)
            continue
        key = re.search(r"\bid\s*=\s*(\w+)", block)[1]
        assert key not in trees, key
        trees[key] = block
        for _, child in blocks(block[block.index("{")+1:-1], {"focus"}):
            register(child, local if key == tree_id else None)

    tree = trees[tree_id]
    imports = set(re.findall(r"(?m)^\s*shared_focus\s*=\s*(\w+)", tree))
    assert imports <= shared.keys(), (tree_id, imports - shared.keys())
    # Expand shared descendants for the selected tree's intended layout.
    children = {}
    for key, block in shared.items():
        for group in re.findall(r"prerequisite\s*=\s*\{([^}]+)", block):
            for parent in re.findall(r"focus\s*=\s*(\w+)", group):
                children.setdefault(parent, set()).add(key)
    pending = list(imports)
    while pending:
        for key in children.get(pending.pop(), ()):
            if key not in imports:
                imports.add(key)
                pending.append(key)
    # Resolve the two mutually exclusive hearing guards for the selected start.
    for key in imports & {"ION_nv_public_hearing", "ION_convene_provincial_council"}:
        flag = "has_country_flag = ION_navori_province"
        guard, = [body for _, body in blocks(shared[key].split("{", 1)[1][:-1], {"allow_branch"})]
        enabled = {f"allow_branch = {{ {flag} }}": "ION_navori_focus",
                   f"allow_branch = {{ NOT = {{ {flag} }} }}": "ION_council_focus"}
        if enabled[" ".join(guard.split())] != tree_id:
            imports.remove(key)
    return tree, {**local, **{k: v for k, v in shared.items() if k in imports}}


def build(tag, title, expected, *, legacy=False):
    shared = "\n".join((focus_dir / name).read_text(encoding="utf-8-sig") for name in ("ION_navori_990.txt", "ION_shared_990.txt", "ION_council_990.txt"))
    own = shared if tag == "ION" else next(focus_dir.glob(tag+"*provinc*.txt")).read_text(encoding="utf-8-sig")
    tree_id = re.search(r"focus_tree\s*=\s*\{\s*id\s*=\s*(\w+)", own)[1]
    if tag == "ION":
        tree_id = "ION_council_focus" if legacy else "ION_navori_focus"
    else:
        assert not legacy
    source = shared if tag == "ION" else own + "\n" + shared
    tree, members = tree_members(source, tree_id)
    opening = re.search(r"initial_show_position\s*=\s*\{\s*focus = (\w+)", tree)[1]
    assert opening in members, (tree_id, opening)
    nodes = {}
    for key, block in members.items():
        fields = dict(re.findall(r"(?m)^\s*(x|y|cost|relative_position_id) = (-?\w+)", block))
        groups = re.findall(r"prerequisite\s*=\s*\{([^}]+)", block)
        exclusions = re.findall(r"mutually_exclusive\s*=\s*\{([^}]+)", block)
        assert key not in nodes
        dx = dy = 0
        for _, offset in blocks(block[block.index("{")+1:-1], {"offset"}):
            match = re.fullmatch(
                r"offset = \{ x = (-?\d+) y = (-?\d+) trigger = \{ "
                r"(tag = \w+|has_country_flag = ION_navori_province) \} \}",
                " ".join(offset.split()),
            )
            assert match, (key, offset)
            if match[3] == f"tag = {tag}" or (match[3].startswith("has_country_flag") and tree_id == "ION_navori_focus"):
                dx += int(match[1])
                dy += int(match[2])
        nodes[key] = dict(name=focus_text(key), desc=focus_text(key+"_desc"), days=int(fields["cost"])*7,
                          parent=fields.get("relative_position_id"), x=int(fields["x"])+dx, y=int(fields["y"])+dy,
                          needs=[re.findall(r"focus = (\w+)", g) for g in groups],
                          excludes=re.findall(r"focus = (\w+)", " ".join(exclusions)), script=block.strip())

    if "ION_witnesses_of_placidium" in nodes:
        witness = nodes["ION_witnesses_of_placidium"]
        assert witness["needs"] == [["ION_convene_provincial_council", "ION_nv_public_hearing"]]
        witness["needs"] = [[k for k in witness["needs"][0] if k in nodes]]
        assert len(witness["needs"][0]) == 1

    def position(key):
        node = nodes[key]
        x, y = position(node["parent"]) if node["parent"] else (0, 0)
        return x + node["x"], y + node["y"]

    assert len(nodes) == expected, (tag, len(nodes), expected)
    regional = {"ION_provinces_joint_root", "ION_reg_first_letters"}
    assert (regional & nodes.keys()) == (set() if legacy else regional), tree_id
    legacy_ids = {k for k in nodes if k.startswith("ION_legacy_")}
    assert len(legacy_ids) == (32 if legacy else 0), (tree_id, legacy_ids)
    coords = {k: position(k) for k in nodes}
    left = min(x for x, y in coords.values())
    for key, (x, y) in coords.items():
        for other, (ox, oy) in coords.items():
            assert other == key or y != oy or abs(x-ox) >= 2, (tag, key, other)
        for other in nodes[key]["excludes"]:
            assert key in nodes[other]["excludes"], (key, other)
        nodes[key].update(x=(x-left+1)*100, y=y*128+30)
        for group in nodes[key]["needs"]:
            assert all(coords[p][1] < y for p in group), (tag,key,group)

    # Local country content must never become a descendant of a shared root.
    links = set() if legacy else regional.copy()
    for _ in range(len(nodes)):
        links.update(k for k, v in nodes.items() if any(links.intersection(group) for group in v["needs"]))
    assert len(links) == (0 if legacy else 32) and all(k.startswith(("ION_reg_", "ION_pj_", "ION_provinces_")) for k in links), links
    assert "ION_navori_public_budget" not in links
    assert all(len(v["name"]) > 0 and v["desc"] for v in nodes.values())
    print(title, len(nodes), "focuses", len(links), "regional")
    return nodes, opening


page = r"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Navori · 990</title><style>
*{box-sizing:border-box}body{margin:0;background:#0d1920;color:#e3e7df;font:15px system-ui;display:flex;flex-direction:column;height:100dvh}
header,footer{display:flex;align-items:center;gap:12px;padding:14px 20px;flex-wrap:wrap;background:#13262e}
h1,h2{font:normal 24px Georgia;margin:0;color:#ffdfa9}header span{margin-right:auto}button,input{color:inherit;background:#203943;border:1px solid #49606a;padding:9px 13px;border-radius:5px;font:inherit}button{cursor:pointer}button:hover,button:focus{border-color:#e3bc77}
main{flex:1;overflow:auto;background:radial-gradient(ellipse at top,#193940,transparent 70%)}#frame{position:relative}#map{transform-origin:top left;position:absolute}svg,.node{position:absolute}.node{width:178px;height:80px;text-align:center;padding:6px;line-height:1.15;font-size:15px;border-top:3px solid #69bcae;background:#17323a}
.node small{display:block;color:#a6c2bf;font-size:12px;margin-top:4px}.choice{border-top-color:#e29082}.active{background:#54452b;border-color:#efc37a}.prior{border-color:#85ecce}.fade{opacity:.35}footer{align-items:flex-start;max-height:30vh;overflow:auto}#info{flex:1;min-width:270px;line-height:1.55}small,header span{color:#97bdb9}details{max-width:100%}pre{white-space:pre-wrap;font-size:13px}#legend{font-size:13px;line-height:1.7;color:#9ac8c0}
</style><header><h1>Navori · 990</h1><span id="count"></span><input id="find" placeholder="Find a focus or ID" aria-label="Search focuses"><button id="opening">Opening</button><button id="region">Congress</button><button id="fit">Whole tree</button><button id="minus">−</button><button id="plus">+</button></header>
<main><div id="frame"><div id="map"><svg id="edges"></svg></div></div></main>
<footer><section id="info"><h2></h2><div id="desc"></div><small id="conditions"></small><details><summary>Focus script and rewards</summary><pre></pre></details></section><div id="legend">Solid · required<br>Dashed · any one in group<br><span style="color:#e29082">Coral · mutually exclusive</span><br>Days at normal focus income</div></footer>
<script>
const data=DATA_HERE, $=s=>document.querySelector(s), main=$('main'),map=$('#map'),frame=$('#frame'),svg=$('svg'),btn={},keys=Object.keys(data);
const W=Math.max(...keys.map(k=>data[k].x))+240,H=Math.max(...keys.map(k=>data[k].y))+120;
let zoom=1,selected='ION_navori_river_assembly';
$('#count').textContent=keys.length+' focuses · source preview';
svg.setAttribute('width',W);svg.setAttribute('height',H);map.style.width=W+'px';map.style.height=H+'px';
function line(d,color,dash=''){let p=document.createElementNS(svg.namespaceURI,'path');for(let [k,v] of Object.entries({d,stroke:color,fill:'none','stroke-width':2,'stroke-dasharray':dash}))p.setAttribute(k,v);svg.append(p)}
for(let k of keys){
 let n=data[k],b=btn[k]=document.createElement('button');b.className='node'+(n.excludes.length?' choice':'');b.style.left=n.x+'px';b.style.top=n.y+'px';b.textContent=n.name;b.title=n.desc;
 let day=document.createElement('small');day.textContent=n.days+' days';b.append(day);b.onclick=()=>select(k);map.append(b);
 for(let g of n.needs)for(let id of g){let p=data[id];line('M'+(p.x+89)+' '+(p.y+80)+' V'+(n.y-24)+' H'+(n.x+89)+' V'+n.y,'#7cb8b5',g.length>1?'6 6':'none')}
 let other=n.excludes.map(id=>data[id]).filter(e=>e.x>n.x).sort((a,b)=>a.x-b.x)[0];if(other)line('M'+(n.x+178)+' '+(n.y+40)+' H'+other.x,'#e29082')
}
function select(k){
 selected=k;let n=data[k],name=id=>data[id].name;
 for(let id of keys){btn[id].classList.toggle('active',id===k);btn[id].classList.toggle('prior',n.needs.flat().includes(id))}
 $('h2').textContent=n.name+' · '+n.days+' days';$('#desc').textContent=n.desc;$('pre').textContent=n.script;
 $('#conditions').textContent=['ION_reg_federation','ION_reg_union_vote'].includes(k)?'Requires Joint Field Exercises, either Congress choice, league authorization, a seated government and an available joint charter. Choosing Our Own Seal requires reopening the league instruction before these focuses can be taken.':k==='ION_nv_public_hearing'?'Requires completion of Placidium Assembly and control and ownership of the Placidium. No government choice required.':k==='ION_reg_first_letters'?'Requires the local opening council and control of the provincial seat.':(n.needs.length?'Requires '+n.needs.map(g=>g.map(name).join(' or ')).join(' AND '):'Entry point · see script for conditions')+(n.excludes.length?' · Excludes '+n.excludes.map(name).join(', '):'')
}
function view(z,k){zoom=Math.max(.08,Math.min(1.6,z));map.style.transform='scale('+zoom+')';frame.style.width=W*zoom+'px';frame.style.height=H*zoom+'px';main.scrollTo(k?(data[k].x+89)*zoom-main.clientWidth/2:0,k?(data[k].y+40)*zoom-main.clientHeight/2:0)}
$('#region').onclick=()=>{select('ION_reg_first_letters');view(Math.min(1,main.clientWidth/1950),selected)};
$('#fit').onclick=()=>view(Math.min((main.clientWidth-20)/W,(main.clientHeight-20)/H));
$('#opening').onclick=()=>{select('ION_navori_river_assembly');view(Math.min(1,main.clientWidth/1950),selected)};
$('#minus').onclick=()=>view(zoom/1.3,selected);$('#plus').onclick=()=>view(zoom*1.3,selected);
$('#find').oninput=e=>{let q=e.target.value.toLowerCase(),hits=keys.filter(k=>(k+' '+data[k].name).toLowerCase().includes(q));keys.forEach(k=>btn[k].classList.toggle('fade',!hits.includes(k)));if(q&&hits.length){select(hits[0]);view(.9,selected)}};
$('#opening').click()
</script></html>"""
if __name__ == "__main__":
    for tag, (title, count) in countries.items():
        nodes, opening = build(tag, title, count)
        output = page.replace("Navori · 990", title+" · 990").replace("ION_navori_river_assembly", opening)
        (root / f"documentation/{title} Focus Tree.html").write_text(
            output.replace("DATA_HERE", json.dumps(nodes).replace("</", "<\\/")), encoding="utf-8")
