"""Build country opening, focus graph and individual checklist evidence reports."""
from pathlib import Path
import re,json,collections,zipfile,bisect
ROOT=Path.cwd();OUT=ROOT/'documentation/completion-audit';BASE=Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
data=json.loads((OUT/'evidence.json').read_text())
TOK=re.compile(r'#[^\n]*|"(?:\\.|[^"\\])*"|[{}]|[=<>!]+|[^\s{}=<>!#]+')
def parse(text):
 newlines=[m.start() for m in re.finditer('\n',text)]
 ts=[(m[0].strip('"'),bisect.bisect_right(newlines,m.start())+1) for m in TOK.finditer(text) if not m[0].startswith('#')]; pos=0
 def block():
  nonlocal pos
  nodes=[]
  while pos<len(ts):
   key,line=ts[pos];pos+=1
   if key=='}':return nodes
   if pos<len(ts) and ts[pos][0] in ('=','>','<','>=','<=','!='):
    pos+=1
    if pos>=len(ts):break
    val=ts[pos][0];pos+=1
    nodes.append((key,block() if val=='{' else val,line))
  return nodes
 return block()
def values(nodes,key):return [v for k,v,l in nodes if k==key]
def scalar(nodes,key,default=''):
 vs=values(nodes,key);return next((v for v in vs if isinstance(v,str)),default)
def walk(nodes):
 for n in nodes:
  yield n
  if isinstance(n[1],list):yield from walk(n[1])
def link(rel,line=1):
 root=ROOT if next((r['layer'] for r in data['files'] if r['path']==rel),'Azir')=='Azir' else Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
 return f'[{rel}](<{(root/rel).as_posix()}:{line}>)'
ast={}; texts={}
for r in data['files']:
 rel=r['path']
 if rel.startswith(('common/','events/','history/')) and rel.endswith('.txt'):
  root=ROOT if r['layer']=='Azir' else Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
  texts[rel]=(root/rel).read_text(encoding='utf-8-sig',errors='replace');ast[rel]=parse(texts[rel])
states=collections.defaultdict(list);cores=collections.defaultdict(list)
for rel,nodes in ast.items():
 if not rel.startswith('history/states/') or len(Path(rel).parts)!=3:continue
 for k,v,line in nodes:
  if k!='state' or not isinstance(v,list):continue
  sid=scalar(v,'id');hist=next(iter(values(v,'history')),[])
  for owner in values(hist,'owner'):states[owner].append((sid,rel,line))
  for core in values(hist,'add_core_of'):cores[core].append(sid)
focuses={};trees=[];definitions=collections.defaultdict(set)
for rel,nodes in ast.items():
 for k,v,line in walk(nodes):
  if k in ('focus','shared_focus','joint_focus') and isinstance(v,list):
   fid=scalar(v,'id')
   if fid:focuses[fid]={'file':rel,'line':line,'nodes':v,'shared':k in ('shared_focus','joint_focus')}
  if k=='focus_tree' and isinstance(v,list):trees.append({'id':scalar(v,'id'),'file':rel,'line':line,'nodes':v})
  if isinstance(v,list):definitions[rel.split('/')[1] if '/' in rel else 'events'].add(k)
allids=set(focuses)
term_index=collections.defaultdict(list)
for rel,text in texts.items():
 for line,content in enumerate(text.splitlines(),1):
  for term in set(re.findall(r'[A-Za-z_][A-Za-z0-9_.-]*',content.split('#')[0])):
   if len(term_index[term])<8:term_index[term].append((rel,line))
missing_events={r['target'] for r in data['missing_event_candidates']}
focusrows=[]
for fid,f in focuses.items():
 ns=f['nodes'];pre=[scalar(v,'focus') for k,v,l in walk(ns) if k=='prerequisite' and isinstance(v,list)]
 # Preserve every alternative group for graph review.
 groups=[[v for k,v,l in g if k=='focus' and isinstance(v,str)] for g in values(ns,'prerequisite') if isinstance(g,list)]
 exclusions=[v for g in values(ns,'mutually_exclusive') if isinstance(g,list) for k,v,l in g if k=='focus']
 rewards=values(ns,'completion_reward');calls=[v for k,n,l in walk(ns) if k in ('country_event','news_event') for v in ([scalar(n,'id')] if isinstance(n,list) else [n])]
 focusrows.append({'id':fid,'file':f['file'],'line':f['line'],'prerequisite_groups':groups,'missing_prerequisites':sorted({x for g in groups for x in g if x not in allids}),'exclusions':exclusions,'available':values(ns,'available'),'reward_commands':sorted({k for reward in rewards if isinstance(reward,list) for k,v,l in reward}),'events':calls,'missing_event_targets':sorted(set(calls)&missing_events),'shared':f['shared']})
openings=[]
for tag in sorted(data['tags']):
 histories=[r for r in ast if len(Path(r).parts)==3 and (r.startswith('history/countries/'+tag+' ') or r=='history/countries/'+tag+'.txt')]
 rows=[]
 for rel in histories:
  ns=ast[rel]; oobs=[v for k,v,l in walk(ns) if k in ('oob','load_oob') and isinstance(v,str)]
  techs=[(k,v,l) for k,n,l in walk(ns) if k=='set_technology' and isinstance(n,list) for k,v,l in n]
  recruits=[v for k,v,l in walk(ns) if k=='recruit_character' and isinstance(v,str)]
  rows.append({'file':rel,'capital':scalar(ns,'capital'),'oobs':oobs,'missing_oobs':[v for v in oobs if 'history/units/'+v+'.txt' not in ast],'technology_grants':techs,'recruits':recruits,'explicit_focus':values(ns,'load_focus_tree')})
 tree_candidates=[]
 for t in trees:
  ns=t['nodes'];selectors=values(ns,'country')
  matches=[(k,v,l) for selector in selectors if isinstance(selector,list) for k,v,l in walk(selector) if k in ('tag','original_tag') and v==tag]
  if matches:
   direct=[scalar(v,'id') for k,v,l in ns if k in ('focus','joint_focus') and isinstance(v,list)]
   shared=[v for k,v,l in ns if k=='shared_focus' and isinstance(v,str)]
   tree_candidates.append({'id':t['id'],'file':t['file'],'line':t['line'],'direct_focuses':direct,'shared_roots':shared,'selector':selectors})
 openings.append({'tag':tag,'owned_states':states[tag],'core_states':cores[tag],'history':rows,'tree_candidates':tree_candidates,'scope':'landed' if states[tag] else 'unlanded with cores' if cores[tag] else 'registered without owned/core states'})
(OUT/'semantic-evidence.json').write_text(json.dumps({'openings':openings,'focuses':focusrows},indent=2),encoding='utf-8')
report=['# Country openings and focus routes','', 'Direct owner assignments are parsed from the state history block. Later dated changes remain separate. Country selectors are candidates because their full conditions and weights require evaluation. Explicit negative tag tests can appear among candidates. Shared roots require recursive inclusion. Reward command presence establishes source behavior only.','']
for opening in openings:
 tag=opening['tag'];report += [f'## {tag}', '',f"Scope evidence â€” {opening['scope']}. Opening owner assignments {len(opening['owned_states'])}. Core assignments {len(opening['core_states'])}.",'']
 for h in opening['history']:
  report += [f"History {link(h['file'])}. Capital `{h['capital']}`. OOBs {', '.join('`'+x+'`' for x in h['oobs']) or 'none'}. Recruits {len(h['recruits'])}. Technology assignments {len(h['technology_grants'])}.",'']
  if h['missing_oobs']:report += [f"Open source candidate â€” unresolved OOB files {h['missing_oobs']}.",'']
 if opening['owned_states'] and not opening['history']: report += ['Open source candidate â€” landed country has no matched country history filename.','']
 for t in opening['tree_candidates']:
  report += [f"Tree candidate `{t['id']}` at {link(t['file'],t['line'])} with {len(t['direct_focuses'])} direct focuses and {len(t['shared_roots'])} shared roots.",'']
  report += ['| Focus | Prerequisite groups | Reward commands | Follow-on events | Source gaps |','| --- | --- | --- | --- | --- |']
  for f in focusrows:
   if f['id'] not in t['direct_focuses']:continue
   report += [f"| `{f['id']}` | {str(f['prerequisite_groups'])} | {', '.join(f['reward_commands'])} | {', '.join(f['events'])} | {str(f['missing_prerequisites']+f['missing_event_targets'])} |"]
  report += ['']
 if opening['owned_states']:report += ['Remaining proof â€” evaluate selector weights and all availability/route gates, then verify opening army/technology, reward execution, follow-on events, AI and reload. Country-specific author decisions remain in the checklist.','']
 else:report += ['Remaining scope review â€” determine core-only, activation, dormant or excluded disposition from authored country records before assigning new gameplay.','']
(OUT/'openings-and-routes.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
print('Parsed',len(ast),'scripts;',len([o for o in openings if o['owned_states']]),'landed countries;',len(focusrows),'focus definitions')
# Preserve each source action verbatim and attach actual referenced source evidence.
check=ROOT/'documentation/Country and Faction Completion Checklist.md';s=check.read_text(encoding='utf-8');section='General';actions=[]
for line,text in enumerate(s.splitlines(),1):
 if text.startswith('#'): section=text.lstrip('# ').strip()
 m=re.match(r'- \[([ x])\] (.*)',text)
 if not m:continue
 body=m[2];tagmatch=re.search(r'\(([A-Z0-9]{3})\)',section);tag=tagmatch[1] if tagmatch else None
 explicit=re.findall(r'`([^`]+)`',body); paths=[]; facts=[]
 for term in explicit:
  rel=term.replace('\\','/')
  if rel in ast:paths.append((rel,1))
  if term in focuses:paths.append((focuses[term]['file'],focuses[term]['line']));facts.append(f'Focus `{term}` exists in effective source')
  if term in missing_events:facts.append(f'Event `{term}` absent from effective and base loose definitions')
 if tag:
  opening=next((o for o in openings if o['tag']==tag),None)
  if opening:
   facts.append(f"{tag} has {len(opening['owned_states'])} opening owner assignments and {len(opening['tree_candidates'])} tree selector candidates")
   paths += [(h['file'],1) for h in opening['history']]
 if not paths:
  for term in explicit:
   matches=[(r['path'],1) for r in data['files'] if r['path'].endswith('/'+term)]
   paths+=matches[:3]
 if re.search(r'author decision|choose|decide|approve',body,re.I): disposition='Author decision or approval remains required under the recorded action'
 elif re.search(r'play |in.game|native|multiplayer|save/reload|user.run|runtime|test ',body,re.I) and m[1]==' ':disposition='Native or gameplay evidence remains outstanding'
 elif m[1]=='x':disposition='Historical receipt retained; current-source parity requires the evidence listed here'
 else:disposition='Source or scope review remains outstanding'
 for term in explicit:
  if term in term_index:
   paths+=term_index[term][:2]
   facts.append(f'`{term}` has {len(term_index[term])} indexed source occurrences (index capped at eight)')
 if not facts:facts=['The action requires its stated historical, approval or native evidence; this source pass does not close it']
 actions.append({'number':len(actions)+1,'section':section,'line':line,'checked':m[1]=='x','action':body,'finding':'; '.join(facts),'sources':list(dict.fromkeys(paths)),'disposition':disposition})
(OUT/'actions.json').write_text(json.dumps(actions,indent=2),encoding='utf-8')
lines=['# Individual checklist action reconciliation','', 'Every action is preserved with its original status and an explicit current evidence disposition. Historical receipts retain their dates. Extracted source facts confirm presence and associations. Actions without decisive proof remain explicitly unverified. Full semantic closure requires the remaining proof in the original action and country route register.','']
last=None
for a in actions:
 if a['section']!=last:lines += ['## '+a['section'],''];last=a['section']
 lines += [f"### Action {a['number']}",'',f"Original status {'checked' if a['checked'] else 'open'}. Parent checklist line {a['line']}.",'',a['action'],'',a['finding']+'.','',a['disposition']+'.','']
 if a['sources']: lines += ['Source evidence '+', '.join(link(p,l) for p,l in a['sources'])+'.','']
(OUT/'actions.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print('Action matrix',len(actions),'rows')
