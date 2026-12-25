from pathlib import Path
from check_nox_baseline import decision
s=Path('common/decisions/NOX_orders_exile.txt').read_text(encoding='utf-8-sig')
d=decision(s,'NOX_orders_defer_in_exile')
for x in ('NOX_rokrund_redesign_started','NOX_granth_migration_reviewed','NOX_granth_migration_pending','NOX_granth_legacy_receipt','NOX_rokrund_orders_check_pending','NOX_orders_exile_deferred','has_capitulated = no','capital_scope = { is_controlled_by = ROOT }','NOT = { 171 = { is_owned_and_controlled_by = ROOT } }'):
 assert x in d,x
assert 'add_stability' not in d and 'add_political_power' not in d and 'country_event' not in d
trigger=Path('common/scripted_triggers/NOX_public_hearing.txt').read_text(encoding='utf-8-sig')
assert 'NOX_public_orders_disposed = { OR = { has_country_flag = NOX_orders_exile_deferred' in trigger
from check_nox_baseline import event
ev=event(Path('events/NOX_baseline_rokrund.txt').read_text(encoding='utf-8-sig'),'nox_rokrund.3')
assert ev.count('has_country_flag = NOX_rokrund_redesign_started has_country_flag = NOX_granth_migration_reviewed') == 3
assert 'NOX_orders_check_cooldown' in ev and 'NOX_orders_check_managed' in ev
assert 'name = nox_rokrund.3.defer' in ev and 'set_country_flag = NOX_orders_exile_deferred' in ev
assert 'AND = { has_country_flag = NOX_orders_exile_deferred NOT = { 171 = { is_owned_and_controlled_by = ROOT } } }' in ev
reissue=decision(Path('common/decisions/NOX_baseline_rokrund.txt').read_text(encoding='utf-8-sig'),'NOX_rokrund_reissue_orders_inquiry')
assert 'OR = { NOT = { has_country_flag = NOX_orders_exile_deferred } 171 = { is_owned_and_controlled_by = ROOT } }' in reissue
print('Orders exile deferral source guards pass; native timing untested.')

hook=Path('common/on_actions/NOX_orders_check_interruption.txt').read_text(encoding='utf-8-sig')
for term in ('has_country_flag = NOX_orders_check_managed','has_country_flag = NOX_rokrund_orders_check_pending','add_political_power = 25','NOX_orders_check_cooldown days = 40'):
 assert term in hook
