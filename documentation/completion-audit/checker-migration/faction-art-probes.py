"""Read-only mutation sensitivity probes for the migrated faction-art checker."""
from pathlib import Path
from unittest.mock import patch
import sys,json,re,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'tools'))
import validate_rt_faction_art as v
original_text=Path.read_text;original_bytes=Path.read_bytes;original_is_file=Path.is_file
hist='history/general/generic_advisors.txt'; effects='common/scripted_effects/rt_faction_portraits.txt'
probes=[
 ('missing extra binding','interface/azir_navori_fighting_pits.gfx','text',lambda s:s.replace('GFX_idea_ION_navori_fighting_pits','GFX_unbound_test')),
 ('bad DDS magic','gfx/interface/ideas/rt_factions/FRO_1.dds','bytes',lambda b:b'BAD!'+b[4:]),
 ('wrong dimensions','gfx/interface/ideas/rt_factions/FRO_1.dds','bytes',lambda b:b[:16]+(61).to_bytes(4,'little')+b[20:]),
 ('wrong alpha','gfx/interface/ideas/rt_factions/FRO_1.dds','bytes',lambda b:b[:128]+bytes([255])*len(b[128:])),
 ('missing original tile','gfx/interface/ideas/rt_factions/FRO_1.dds','exists',lambda b:False),
 ('missing route',hist,'text',lambda s:s.replace('original_tag = FRO','original_tag = INVALID',1)),
 ('wrong trait',effects,'text',lambda s:s.replace('traits = { communist_revolutionary }','traits = { democratic_reformer }',1)),
 ('wrong token',effects,'text',lambda s:s.replace('token_base = generic_communist_revolutionary','token_base = incorrect_token',1)),
 ('wrong gender',effects,'text',lambda s:s.replace('gender = female','gender = male',1)),
 ('missing eligibility gate',effects,'text',lambda s:s.replace('has_dlc = "Man the Guns"','always = yes',1)),
 ('wrong regional sprite',effects,'text',lambda s:s.replace('GFX_idea_rt_face_FRC_6','GFX_idea_rt_face_AVA_6',1)),
 ('duplicate effect',effects,'text',lambda s:s+'\nrt_portrait_roll_1_frc = { always = yes }\n'),
 ('duplicate original sprite','interface/rt_faction_art.gfx','text',lambda s:s.replace('spriteTypes = {','spriteTypes = {\n spriteType = { name = "GFX_idea_rt_face_FRO_1" texturefile = "gfx/interface/ideas/rt_factions/FRO_1.dds" }',1)),
 ('missing superseding ideology binding','interface/ideologies_customicons.gfx','text',lambda s:s.replace('name = "GFX_ideology_arcanum"','name = "GFX_removed_arcanum"',1)),
 ('wrong officer pairing','common/characters/azir_generic_high_command.txt','text',lambda s:s.replace('small = GFX_idea_rt_face_','small = GFX_idea_rt_wrong_',1)),
]
results=[]
for title,target,kind,transform in probes:
 def read_text(p,*args,**kwargs):
  val=original_text(p,*args,**kwargs);return transform(val) if kind=='text' and p.as_posix().endswith(target) else val
 def read_bytes(p,*args,**kwargs):
  val=original_bytes(p,*args,**kwargs);return transform(val) if kind=='bytes' and p.as_posix().endswith(target) else val
 def is_file(p):return False if kind=='exists' and p.as_posix().endswith(target) else original_is_file(p)
 try:
  with patch.object(Path,'read_text',read_text),patch.object(Path,'read_bytes',read_bytes),patch.object(Path,'is_file',is_file),contextlib.redirect_stdout(io.StringIO()):v.check()
 except (AssertionError,FileNotFoundError) as e:results.append({'probe':title,'status':'PASS rejected corruption','diagnostic':str(e)})
 else:results.append({'probe':title,'status':'FAIL accepted corruption'})
 print(title,results[-1]['status'],flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=2)+'\n')
assert all(r['status'].startswith('PASS') for r in results)
