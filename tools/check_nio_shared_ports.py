from pathlib import Path
from check_nox_baseline import focus
s=Path('common/national_focus/NIO_politics.txt').read_text(encoding='utf-8-sig')
for key, parent in [('NIO_shop_contracts','NIO_municipal_workshops'),('NIO_common_tools','NIO_shop_contracts'),('NIO_medical_stores','NIO_build_interior_stores'),('NIO_family_correspondence','NIO_audit_the_settlements')]:
 f=focus(s,key)
 assert 'prerequisite = { focus = '+parent+' }' in f
 assert 'cost = 5' in f
 assert s.count('id = '+key+'\n') == 1
assert 'amount = 150' in focus(s,'NIO_shop_contracts')
assert 'category = industry' in focus(s,'NIO_common_tools')
assert 'amount = 100' in focus(s,'NIO_medical_stores')
clerks=focus(s,'NIO_claims_clerks')
assert 'prerequisite = { focus = NIO_family_correspondence }' in clerks
assert 'add_political_power = 20' in clerks
lookouts=focus(s,'NIO_harbor_lookouts')
assert '69 = { is_owned_and_controlled_by = NIO }' in lookouts and 'cancel_if_invalid = yes' in lookouts
assert 'amount = 10' in lookouts and 'navy_experience = 10' in lookouts
for key, parent, guard, effect in [
 ('NIO_repair_quays','NIO_port_accounts','NIO_quays_site_valid','NIO_quays_site_complete'),
 ('NIO_alternate_berths','NIO_repair_quays','NIO_berths_site_valid','NIO_berths_site_complete'),
]:
 f=focus(s,key)
 assert s.count('id = '+key+' ') == 1
 assert 'prerequisite = { focus = '+parent+' }' in f
 assert guard+' = yes' in f and effect+' = yes' in f and 'cancel_if_invalid = yes' in f
print('NIO initial shared-port focus source checks pass; layout untested.')
