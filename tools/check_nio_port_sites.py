from pathlib import Path
D=Path('common/decisions/NIO_port_sites.txt').read_text(); T=Path('common/scripted_triggers/NIO_port_sites.txt').read_text(); E=Path('common/scripted_effects/NIO_port_sites.txt').read_text(); O=Path('common/on_actions/NIO_port_sites.txt').read_text()
for kind,states,building in [('quays',(68,69,70),'infrastructure'),('berths',(68,70),'dockyard')]:
 assert f'NIO_{kind}_site_valid' in T and f'NIO_{kind}_site_complete' in E
 assert f'NOT = {{ has_country_flag = NIO_{kind}_site_cooldown }}' in D
 assert f'flag = NIO_{kind}_site_cooldown days = 7' in O
 for n in states:
  assert f'NIO_choose_{kind}_{n}' in D
  for source in (T,E,O): assert f'NIO_{kind}_site_{n}' in source
  assert f'building = {building}' in T
assert 'add_extra_state_shared_building_slots = 1' in E
for s in (D,T,E,O): assert s.count('{')==s.count('}')
print('NIO port-site selection source checks pass; native timing untested.')
