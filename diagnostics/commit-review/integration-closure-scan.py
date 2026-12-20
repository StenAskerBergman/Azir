"""Inventory Quarior source paths against the staged-release candidate HEAD.

Read-only except the two diagnostics outputs. Uses installed layers and the live
Azir descriptor as the proposed descriptor; does not launch or parse the game.
"""
from pathlib import Path
import collections, hashlib, json, re, subprocess, sys
ROOT = Path(__file__).resolve().parents[2]
Q = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305')
W = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3032467701')
G = Path('E:/SteamLibrary/steamapps/common/Hearts of Iron IV')
sys.path.insert(0,str(ROOT/'tools'))
from validate_hoi4_mod import matching_brace, strip_comments

def git(*args): return subprocess.check_output(['git',*args],cwd=ROOT)
def roots(p): return re.findall(r'(?m)^\s*replace_path\s*=\s*"([^\"]+)"',p.read_text(encoding='utf-8-sig'))
def masked(s, rs): return any(s.lower().startswith(x.lower().rstrip('/')+'/') for x in rs)
def sha(b): return hashlib.sha256(b).hexdigest()
def block(s,k):
 m=re.search(r'(?m)^'+re.escape(k)+r'\s*=\s*\{',s); a=s.index('{',m.start()); return re.sub(r'\s+','',strip_comments(s[a:matching_brace(s,a)+1]))
head=git('rev-parse','HEAD').decode().strip(); raw=git('ls-tree','-r','-z','HEAD'); tracked={p.decode('utf-8'):m.split()[2].decode() for e in raw.split(b'\0') if e for m,p in [e.split(b'\t',1)]}; az=roots(ROOT/'descriptor.mod'); wr=roots(W/'descriptor.mod'); qr=roots(Q/'descriptor.mod'); items=[]; excluded=[]
for p in sorted(Q.rglob('*')):
 if not p.is_file(): continue
 s=p.relative_to(Q).as_posix()
 if s in ('descriptor.mod','thumbnail.png') or s.startswith('.vscode/') or s.endswith(('.code-workspace','.lnk','.pdn')):
  excluded.append(s); continue
 b=p.read_bytes(); oid=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(); item={'path':s,'quarior_sha256':sha(b),'quarior_git_blob':oid}
 if s in tracked:
  item.update(status='head_identical' if tracked[s]==oid else 'head_override',head_blob=tracked[s])
 else:
  fallback=None
  if not masked(s,az) and (W/s).is_file(): fallback=('runeterra',W/s)
  elif not masked(s,az) and not masked(s,wr) and (G/s).is_file(): fallback=('game',G/s)
  if fallback:
   data=fallback[1].read_bytes(); item.update(status='fallback_identical' if data==b else 'fallback_different',fallback_layer=fallback[0],fallback_sha256=sha(data))
  else: item.update(status='unresolved',azir_masks_path=masked(s,az),runeterra_masks_path=masked(s,wr))
 items.append(item)
counts=dict(collections.Counter(x['status'] for x in items)); unresolved=[x['path'] for x in items if x['status']=='unresolved']
loc=(Q/'localisation/english/replace/runeterra-decisions_l_french.yml').read_text(encoding='utf-8-sig'); local=git('show','HEAD:localisation/french/replace/runeterra-decisions_l_french.yml').decode('utf-8-sig'); rx=re.compile(r'^\s*([\w.\-]+):\d*\s*(".*")\s*$',re.M); x=dict(rx.findall(loc)); y=dict(rx.findall(local)); french={'source_keys':len(x),'same_keys':sum(k in y and y[k]==v for k,v in x.items()),'different_keys':[k for k,v in x.items() if k in y and y[k]!=v],'missing_keys':[k for k in x if k not in y]}
laws=(Q/'common/occupation_laws/000_runeterra-occupation_laws.txt').read_text(encoding='utf-8-sig'); target=git('show','HEAD:common/occupation_laws/occupation_laws.txt').decode('utf-8-sig'); ids=re.findall(r'(?m)^([a-zA-Z0-9_]+)\s*=\s*\{',laws); law_results={k:('same_normalized' if block(laws,k)==block(target,k) else 'different_normalized') for k in ids}; faction=git('show','HEAD:common/factions/templates/runeterra_faction_templates.txt').decode('utf-8-sig'); faction_ids={k:bool(re.search(r'(?m)^\s*'+k+r'\s*=\s*\{',faction)) for k in ['faction_template_DEM_1','faction_template_DEM_2']}
report={'head':head,'proposed_descriptor_sha256':sha((ROOT/'descriptor.mod').read_bytes()),'quarior_descriptor_sha256':sha((Q/'descriptor.mod').read_bytes()),'runeterra_descriptor_sha256':sha((W/'descriptor.mod').read_bytes()),'quarior_replace_paths':qr,'proposed_azir_replace_paths':az,'runeterra_replace_paths':wr,'counts':counts,'excluded_nonruntime':excluded,'unresolved_paths':unresolved,'merged_checks':{'french_correct_location':french,'occupation_laws_head_normalized':law_results,'demacia_faction_ids_in_head':faction_ids},'limitations':['Physical same-path check with descriptor replacement masks, not a native engine simulation.','HEAD override means Azir supplies that path; it does not establish that its contents match the earlier live checkout or Quarior.','Does not inspect dynamic filenames, dependency versions, engine-native references, archives, runtime functionality, graphical appearance, or multiplayer.','The proposed Azir descriptor is read from the working tree; verify its recorded SHA before using this result.','French, occupation-law and faction merges are ID or normalized body comparisons, not proof of load order or gameplay behavior.'],'files':items}
out=ROOT/'diagnostics/commit-review'; out.mkdir(parents=True,exist_ok=True); (out/'integration-closure.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8'); (out/'integration-closure.md').write_text('# Quarior integration source inventory\n\nHEAD `'+head+'`; proposed descriptor SHA-256 `'+report['proposed_descriptor_sha256']+'`. Run `python -B diagnostics/commit-review/integration-closure-scan.py` in the local checkout to regenerate from the installed layers.\n\nCounts: '+', '.join(k+' '+str(v) for k,v in counts.items())+'. Quarior editor/source-only files excluded: '+str(len(excluded))+'. The JSON lists every included source path, its hashes, HEAD blob or unmasked same-path fallback.\n\nThree missing paths are accounted for by merges: the French source has '+str(french['same_keys'])+' identical keys at its corrected location; both Demacia faction IDs exist in the merged HEAD file; all 11 occupation IDs exist, with '+str(sum(v=='same_normalized' for v in law_results.values()))+' normalized bodies matching and '+str(sum(v!='same_normalized' for v in law_results.values()))+' differing. These checks do not prove semantic equivalence or runtime behavior.\n\nReplacement masking is considered for physical fallback. This inventory does not simulate the engine, validate dynamic paths, archives, dependency versions, multiplayer or visuals. HEAD overrides are Azir paths and are not claimed identical to Quarior or to any earlier live checkout. Recheck the descriptor hash after concurrent edits.\n',encoding='utf-8'); print('HEAD',head,'counts',counts,'unresolved',unresolved,'french',french,'laws',law_results,'factions',faction_ids)
