from pathlib import Path
from check_nox_baseline import block
startup=Path('common/on_actions/NIO_startup.txt').read_text(encoding='utf-8-sig')
a=Path('common/on_actions/NOX_trifarix_on_actions.txt').read_text(encoding='utf-8-sig')
p=block(a,r'on_puppet\s*=\s*\{')
f=block(a,r'on_join_faction\s*=\s*\{')
assert startup.index('NIO_990_subject_transaction days = 1') < startup.index('set_autonomy = {')
assert 'NIO_990_subject_pending' in startup and 'NIO_990_subject_initialized' in startup
assert 'NOT = { ROOT = { tag = NIO has_country_flag = NIO_990_subject_transaction } }' in p
assert 'tag = NIO has_country_flag = NIO_990_subject_transaction FROM = { tag = NOX }' in p
assert 'clr_country_flag = NIO_990_subject_transaction' in p
assert 'NIO_990_subject_transaction' not in f
assert 'NOX_trifarix_diplomacy_cooldown' in p and 'NOX_trifarix_gain_vision_5 = yes' in p
print('Startup subjection transaction source checks pass; callback ordering untested.')
