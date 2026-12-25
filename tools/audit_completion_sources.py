"""Rebuild the completion audit's lexical evidence from the selected source layers."""
from pathlib import Path
import re, json, hashlib, collections
ROOT=Path.cwd()
WORKSHOP=Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
BASE=Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
OUT=ROOT/'documentation/completion-audit'
OUT.mkdir(exist_ok=True)
def read(p):
    return p.read_text(encoding='utf-8-sig',errors='replace')
def clean(s):
    return re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*',lambda m: m[0] if m[0].startswith('"') else ' '*len(m[0]),s)
def link(p,line=1):
    return f'[{p.name}](<{p.as_posix()}:{line}>)'
replaces=re.findall(r'replace_path\s*=\s*"([^"]+)"',read(ROOT/'descriptor.mod'))
effective={}
for layer,root in [('Workshop',WORKSHOP),('Azir',ROOT)]:
    for folder in ['common','events','history','interface','localisation','map']:
        for p in (root/folder).rglob('*'):
            if not p.is_file() or p.suffix.lower() not in {'.txt','.gui','.gfx','.yml','.lua','.csv'}: continue
            rel=p.relative_to(root).as_posix()
            if layer=='Workshop' and any(rel==x or rel.startswith(x+'/') for x in replaces): continue
            effective[rel]=(layer,p)
records=[]; tags={}; owners=collections.defaultdict(list); definitions=collections.defaultdict(list); references=[]; loc=set(); sprites=set(); assets=[]
token=re.compile(r'"(?:\\.|[^"\\])*"|[{}=]|[^\s{}=<>!]+')
for rel,(layer,p) in sorted(effective.items()):
    raw=read(p); s=clean(raw)
    ids=[]
    for m in re.finditer(r'\bid\s*=\s*([\w.\-]+)',s):
        value=m[1]; line=s.count('\n',0,m.start())+1
        ids.append(value); definitions[value].append((rel,line))
    if rel.startswith('common/country_tags/'):
        for m in re.finditer(r'(?m)^\s*([A-Z0-9]{3})\s*=\s*"([^"]+)"',s): tags[m[1]]={'definition':rel,'line':s.count('\n',0,m.start())+1,'country':m[2]}
    if rel.startswith('history/states/'):
        for m in re.finditer(r'\bowner\s*=\s*([A-Z0-9]{3})',s): owners[m[1]].append(rel)
    if rel.startswith('localisation/'):
        loc.update(re.findall(r'(?m)^\s*([\w.\-]+):\d*\s',raw))
    if rel.startswith('interface/'):
        sprites.update(re.findall(r'\bname\s*=\s*"(GFX_[^"]+)"',s))
    for m in re.finditer(r'"((?:gfx|sound|music)/[^"\n]+)"',s):
        assets.append({'file':rel,'line':s.count('\n',0,m.start())+1,'asset':m[1]})
    refs=[]
    for m in re.finditer(r'\b(country_event|news_event|state_event|unit_leader_event)\s*=\s*\{\s*id\s*=\s*([\w.\-]+)|\b(complete_national_focus|has_completed_focus|shared_focus|recruit_character|add_ideas|remove_ideas|oob|load_oob)\s*=\s*"?([\w.\-]+)',s):
        command=m[1] or m[3]; value=m[2] or m[4]; line=s.count('\n',0,m.start())+1
        row={'file':rel,'line':line,'command':command,'target':value}
        references.append(row); refs.append(row)
    stack=[]; errors=[]
    for m in token.finditer(s):
        if m[0]=='{': stack.append(m.start())
        elif m[0]=='}':
            if stack: stack.pop()
            else: errors.append(s.count('\n',0,m.start())+1)
    errors.extend(s.count('\n',0,x)+1 for x in stack)
    records.append({'path':rel,'layer':layer,'lines':len(raw.splitlines()),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'ids':ids,'references':refs,'brace_candidates':errors,'tags':sorted(set(re.findall(r'\b[A-Z][A-Z0-9]{2}\b',s)))})
missing_assets=[a for a in assets if not any((r/a['asset']).is_file() for r in [ROOT,WORKSHOP,BASE])]
event_ids=set()
for r in records:
    if r['path'].startswith('events/'): event_ids.update(r['ids'])
for base_event in (BASE/'events').glob('*.txt'):
    event_ids.update(re.findall(r'\bid\s*=\s*([\w.\-]+)',clean(read(base_event))))
missing_events=[r for r in references if r['command'].endswith('_event') and r['target'] not in event_ids]
by_tag={t:[] for t in tags}
for r in records:
    for t in r['tags']:
        if t in by_tag: by_tag[t].append(r)
summary={'effective_files':len(records),'registered_tags':len(tags),'script_id_occurrences':sum(len(r['ids']) for r in records),'references':len(references),'event_call_candidates':len(missing_events),'loose_asset_candidates':len(missing_assets),'brace_candidate_files':sum(bool(r['brace_candidates']) for r in records),'replacement_paths':replaces,'layers':dict(collections.Counter(r['layer'] for r in records))}
(OUT/'evidence.json').write_text(json.dumps({'summary':summary,'tags':tags,'owners':dict(owners),'files':records,'references':references,'missing_event_candidates':missing_events,'missing_loose_asset_candidates':missing_assets},indent=2),encoding='utf-8')
intro=['# Effective source audit','', 'Generated from local Azir and installed Workshop Runeterra. Local replacement paths suppress lower-layer files before same-path overrides. Separate Quarior and Freljord packages are excluded under the 15 December decision.','', 'Coverage includes every text file in common, events, history, interface, localisation and map with supported text extensions. SHA-256 values preserve the inspected snapshot in evidence.json. This lexical register requires semantic route review and native evidence before closure. Engine database merging, conditional scope execution, DLC archives, localization language precedence and runtime asset selection remain unverified.','', '[Country register](countries.md) · [Script register](scripts.md) · [Reference candidates](candidates.md) · [Machine-readable evidence](evidence.json)','', '| Measure | Count |','| --- | --- |']
intro += [f'| {k} | {v} |' for k,v in summary.items() if isinstance(v,int)]
intro += ['', '## Remaining work by evidence type','', '- Review every missing-event candidate through the effective caller and event definition. Preserve intentional dormant content.','- Resolve every loose-asset candidate through archive contents and actual consumers before proposing a replacement.','- Review conditional date blocks in state histories before treating ownership occurrence counts as the opening map.','- For each registered country, verify history, tree selection, technology, OOB, character eligibility, political routes, localization, assets, save/reload and multiplayer behavior. Core-only and dormant tags need an explicit scope disposition before new gameplay is assigned.','- For every script file, review gates, effect scope, persistent-state cleanup, AI and downstream rewards. The register gives exact files and references for that review.','- Preserve author-closed countries and accepted art. Existing country and research workers retain ownership recorded in Thread Goals - 2026-12-14.md.','', '## Scope and evidence','', 'The playable milestone requires a reproducible integrated package, verified intended openings, reachable research and representative route outcomes, stable saves and multiplayer acceptance. The full vision additionally requires author-approved coverage for every country and shared system. File presence cannot establish those outcomes. Historical PT receipts retain their original package scope.']
(OUT/'README.md').write_text('\n'.join(intro)+'\n',encoding='utf-8')
country=['# Every registered country','', 'Each section lists source occurrences. State owner occurrences include dated blocks. References to a tag can describe another country interacting with it. Tree selectors and runtime eligibility require review. Existing author closures in the parent checklist take precedence.','']
for tag,meta in sorted(tags.items()):
    files=by_tag[tag]; histories=[r for r in records if r['path'].startswith('history/countries/'+tag+' ') or r['path'].startswith('history/countries/'+tag+'.')]
    country += [f'## {tag}','',f"Registration {link(effective[meta['definition']][1],meta['line'])}. Country definition `{meta['country']}`. State owner occurrences {len(owners[tag])}. Referencing files {len(files)}.",'']
    if histories:
        country += ['History '+', '.join(link(effective[r['path']][1]) for r in histories)+'.','']
    else: country += ['Open source candidate — no matching effective country history filename. Check intended activation and history naming before assigning a repair.','']
    country += ['Remaining evidence — confirm playable/core-only/formable/dormant scope, dated opening ownership, selected focus tree, recruited roster, starting research and OOB, route outcomes, AI, save/reload and multiplayer. Apply country-specific decisions and closed items from the parent checklist.','']
    country += ['| Referencing script | IDs | Calls |','| --- | --- | --- |']
    country += [f"| {link(effective[r['path']][1])} | {len(r['ids'])} | {len(r['references'])} |" for r in files if not r['path'].startswith('localisation/')]
    country += ['']
(OUT/'countries.md').write_text('\n'.join(country),encoding='utf-8')
script=['# Effective script and text register','', 'Each effective file appears once. ID counts are lexical id assignments and can include non-definition IDs. References in evidence.json retain command, target and source line. A zero count carries no completion judgment.','', '| File | Layer | Lines | ID assignments | Traced call literals | Structural candidates |','| --- | --- | --- | --- | --- | --- |']
script += [f"| {link(effective[r['path']][1])} | {r['layer']} | {r['lines']} | {len(r['ids'])} | {len(r['references'])} | {','.join(map(str,r['brace_candidates']))} |" for r in records]
(OUT/'scripts.md').write_text('\n'.join(script)+'\n',encoding='utf-8')
candidates=['# Candidates requiring source review','', 'Missing event targets are checked against the selected mod event sources. Base-game loose event sources are included in target resolution. DLC event definitions and dynamic calls require further review. Asset checks cover loose files in Azir, Workshop Runeterra and the base installation. Archives, dynamic paths and case behavior require further checks. These candidates remain open until their effective consumer is traced.','', '## Event call targets absent from mod event sources','', '| Caller | Command | Target |','| --- | --- | --- |']
candidates += [f"| {link(effective[r['file']][1],r['line'])} | {r['command']} | `{r['target']}` |" for r in missing_events]
candidates += ['', '## Missing loose assets','', '| Consumer | Asset |','| --- | --- |']
candidates += [f"| {link(effective[r['file']][1],r['line'])} | `{r['asset']}` |" for r in missing_assets]
candidates += ['', '## Structural candidates', '', '| File | Unmatched brace lines |', '| --- | --- |']
candidates += [f"| {link(effective[r['path']][1])} | {r['brace_candidates']} |" for r in records if r['brace_candidates']]
(OUT/'candidates.md').write_text('\n'.join(candidates)+'\n',encoding='utf-8')
print(json.dumps(summary,indent=2))
