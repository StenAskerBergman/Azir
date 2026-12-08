"""Collect live state data (Quarior states with Azir overrides) with climate from strategic-region weather.

Usage: python -B tools/runeterra_resource_states.py <Runeterra dir> <Quarior dir> <Azir dir> <out.json>
"""
import re,sys,json,collections,statistics as st
from pathlib import Path
R,Q,H=map(Path,sys.argv[1:4]); out=sys.argv[4]
terr={}
for line in (Q/"map/definition.csv").read_text("utf-8",errors="replace").splitlines():
    p=line.split(";")
    if len(p)>=7 and p[0].isdigit(): terr[int(p[0])]=p[6]
def g(k,b):
    m=re.search(k+r"\s*=\s*([\d.\-]+)",b); return float(m[1]) if m else 0.0
regions={}; prov2reg={}
for p in (Q/"map/strategicregions").glob("*.txt"):
    t=re.sub(r"#[^\n]*","",p.read_text("utf-8-sig",errors="replace"))
    idm=re.search(r"\bid\s*=\s*(\d+)",t); pm=re.search(r"provinces\s*=\s*\{([^}]*)\}",t)
    if not idm or not pm: continue
    temps=[];rain=[];snow=[];sand=[]
    for b in re.findall(r"period\s*=\s*\{(.*?)\n\s*\}",t,re.S):
        tm=re.search(r"temperature\s*=\s*\{\s*([\d.\-]+)\s+([\d.\-]+)",b)
        if tm: temps.append((float(tm[1])+float(tm[2]))/2)
        rain.append(g("rain_light",b)+g("rain_heavy",b)); snow.append(g(r"\bsnow",b)+g("blizzard",b)); sand.append(g("sandstorm",b))
    if not temps: continue
    rid=int(idm[1])
    regions[rid]=dict(name=p.stem,temp=round(st.mean(temps),1),tmin=round(min(temps),1),rain=round(st.mean(rain),2),snow=round(st.mean(snow),2),sand=round(st.mean(sand),2))
    for x in pm[1].split():
        if x.isdigit(): prov2reg[int(x)]=rid
def climate(r):
    if r["temp"]<=0 or r["snow"]>=0.3: return "Polar / tundra"
    if r["temp"]<8 or r["snow"]>=0.12: return "Boreal / cold"
    if r["sand"]>=0.05 or (r["rain"]<0.15 and r["temp"]>=18): return "Hot arid"
    if r["temp"]>=22 and r["rain"]>=0.3: return "Tropical humid"
    if r["temp"]>=18: return "Warm temperate"
    return "Cool temperate"
files={}
for root in (Q,H):  # Quarior replace_path history/states; Azir overrides by filename
    for p in (root/"history/states").glob("*.txt"): files[p.name]=p
names={}
for root in (R,Q,H):
    for p in (root/"localisation").rglob("*l_english.yml"):
        for m in re.finditer(r'(?m)^\s*(STATE_\d+):\d*\s*"([^"]*)"', p.read_text("utf-8-sig",errors="replace")): names[m[1]]=m[2]
byid={}
for name,p in sorted(files.items()):
    t=re.sub(r"#[^\n]*","",p.read_text("utf-8-sig",errors="replace"))
    sid=re.search(r"\bid\s*=\s*(\d+)",t); pm=re.search(r"provinces\s*=\s*\{([^}]*)\}",t)
    if not sid or not pm: continue
    pv=[int(x) for x in pm[1].split() if x.isdigit()]
    nm=re.search(r'\bname\s*=\s*"([^"]+)"',t); own=re.search(r"\bowner\s*=\s*(\w+)",t); res=re.search(r"resources\s*=\s*\{([^}]*)\}",t)
    c=collections.Counter(terr.get(x,"?") for x in pv); rc=collections.Counter(prov2reg[x] for x in pv if x in prov2reg)
    r=regions.get(rc.most_common(1)[0][0]) if rc else None
    s=dict(id=int(sid[1]),file=name,name=names.get(nm[1],nm[1]) if nm else name,owner=own[1] if own else "",dominant=c.most_common(1)[0][0] if c else "?",
           resources={k:float(v) for k,v in re.findall(r"(\w+)\s*=\s*([\d.]+)",res[1])} if res else {},
           region=r["name"] if r else "", climate=climate(r) if r else "?")
    for k in ("temp","tmin","rain","snow","sand"): s[k]=r[k] if r else None
    if s["id"] in byid: print("duplicate id",s["id"],byid[s["id"]]["file"],"|",name)
    byid[s["id"]]=s
json.dump(list(byid.values()),open(out,"w"),indent=0)
S=list(byid.values())
print(len(S),"states;",len(regions),"regions")
print(collections.Counter(s["climate"] for s in S).most_common())
tot=collections.Counter()
for s in S: tot.update(s["resources"])
print("live resource totals:",{k:round(v) for k,v in tot.most_common()})
