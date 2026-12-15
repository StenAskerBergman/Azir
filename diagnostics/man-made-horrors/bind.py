from pathlib import Path
import re
out=Path('gfx/models/rt_machinery')
keys=['rustiest','rustier','rusty','blitzcrank','zac']
gfx=['objectTypes = {'];anims=[]
from unique_models import keys as special_keys
for k in ['steel_blitzcrank', 'riot_blitzcrank', 'timeless_victorious_blitzcrank', 'red_blitzcrank', 'blue_blitzcrank', 'command_victorious'] + keys + special_keys + ['chassis','zac_pink','zac_orange','zac_honey']:
 gfx.append(f'  pdxmesh = {{\n    name = "rt_{k}_mesh"\n    file = "{out.as_posix()}/{k}.mesh"')
 for state in ['idle','move','attack']:
  anims.append(f'animation = {{ name = "rt_{k}_{state}" file = "{k}_{state}.anim" }}')
  gfx.append(f'    animation = {{ id = "{state}" type = "rt_{k}_{state}" }}')
 gfx.append('  }')
(out/'rt_support.gfx').write_text('\n'.join(gfx+['}'])+'\n')
(out/'rt_support_animations.asset').write_text('\n'.join(anims)+'\n')
p=Path('gfx/models/owbentity/owb_robot_units.asset')
s=p.read_bytes().decode()
for i,k in enumerate(['blitzcrank','chassis',*keys[:4],'zac_pink','zac_orange','zac_honey','zac']):
 name='support_robot'+('_'+str(i-1) if i else '')+'_entity'
 body='entity = {\n\tname = "'+name+'"\n\tpdxmesh = "rt_'+k+'_mesh"\n\tscale = 0.42\n\tdefault_state = "idle"\n'
 for state,clip in [('idle','idle'),('move','move'),('retreat','move'),('attack','attack'),('defend','attack'),('support','attack')]:
  body+='\tstate = { name = "'+state+'" animation = "'+clip+'" animation_blend_time = 0.2 }\n'
 body+='}'
 if '\r\n' in s:body=body.replace('\n','\r\n')
 s,n=re.subn(r'(?ms)^entity = \{\s+name = "'+name+r'".*?^\}',lambda m:body,s)
 assert n==1,name
assert s.count('{')==s.count('}')
p.write_bytes(s.encode())



