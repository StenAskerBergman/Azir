from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from check_nox_baseline import read, block, event, decision

files = [
 'common/on_actions/NOX_granth_plot.txt', 'common/scripted_effects/NOX_granth_plot.txt',
 'common/decisions/NOX_granth_plot.txt', 'common/ideas/NOX_granth_plot.txt', 'events/NOX_granth_plot.txt'
]
for path in files:
 s = read(path)
 assert s.count('{') == s.count('}'), path
fx=read(files[1]); dec=read(files[2]); events=read(files[4]); hooks=read(files[0]); loc=read('localisation/english/NOX_granth_plot_l_english.yml')
monthly=block(fx, r'NOX_granth_monthly\s*=\s*\{')
assert 'on_startup' in hooks and 'on_monthly_NOX' in hooks and 'on_daily_NOX' in hooks
assert 'NOX_granth_migration_reviewed' in hooks and 'NOX_granth_migrate = yes' in monthly
assert 'date > 990.12.31' in monthly and 'NOX_rokrund_site_receipt' in monthly
assert 'NOX_granth_council_authority = yes' in monthly
migration=block(fx, r'NOX_granth_migrate\s*=\s*\{')
for marker in ('NOX_rokrund_redesign_started', 'NOX_rokrund_orders_checked', 'NOX_rokrund_orders_trusted', 'NOX_rokrund_orders_check_pending', 'NOX_granth_migration_pending', 'nox_granth.8'):
 assert marker in migration, marker
assert 'add_stability' not in migration and 'add_tech_bonus' not in migration
assert 'NOX_granth_unavailable' in monthly and 'NOX_baseline_estates_service_reviewed' in monthly
assert 'has_country_flag = NOX_baseline_estates_service_reviewed NOT = { has_country_flag = NOX_granth_serving }' in monthly
assert 'set_country_flag = NOX_granth_preposting_review' in monthly
assert 'set_country_flag = NOX_granth_posting_timing_initialized' in monthly
assert 'NOX_granth_posting_timing_legacy' in migration
reversals=block(fx,r'NOX_granth_begin_reversals\s*=\s*\{')
assert 'NOX_baseline_estates_service_reviewed' not in reversals
# A review before posting averts; a review after posting cannot do so for free.
def estate_averts(reviewed, serving):
 return reviewed and not serving
assert estate_averts(True, False)
assert not estate_averts(True, True)
assert not estate_averts(False, False)
assert 'cost = 20' in decision(dec,'NOX_granth_suspend')
assert 'NOX_granth_waiting_recovery' in monthly and 'NOX_granth_reversals_occurred' in monthly
for eid in range(1,9): event(events, f'nox_granth.{eid}')
for eid in (1,3):
 e=event(events, f'nox_granth.{eid}'); assert 'GFX_report_event_generic_parliament' in e
for eid in (2,4):
 e=event(events, f'nox_granth.{eid}'); assert 'NOX_granth_daily = yes' in e
 assert 'close_disputed' not in e and 'begin_reversals' not in e
assert 'id = nox_granth.2 days' not in events and 'id = nox_granth.4 days' not in events
daily=block(fx,r'NOX_granth_daily\s*=\s*\{')
assert 'NOX_granth_council_authority = yes' in daily
assert 'NOT = { NOX_granth_council_authority = yes }' in daily
for flag in ('NOX_granth_notice_open', 'NOX_granth_confrontation_open'):
 assert f'has_country_flag = {{ flag = {flag} days > 20 }}' in daily
 assert f'clr_country_flag = {flag}' in daily
assert 'NOX_granth_waiting_recovery' in daily
# Province loss interrupts before either elapsed-time branch, independently of
# council authority. It does not erase the durable reversal or award a result.
pause=block(daily,r'if\s*=\s*\{')
assert 'NOT = { 171 = { is_owned_and_controlled_by = ROOT } }' in pause
assert 'NOT = { NOX_granth_council_authority = yes }' in pause
assert 'NOX_granth_waiting_recovery' in pause
for forbidden in ('clr_country_flag = NOX_granth_reversals_occurred', 'set_country_flag = NOX_granth_plot_closed', 'add_stability', 'NOX_rokrund_try_workshop_bonus'):
 assert forbidden not in pause, forbidden
assert '171 = { is_owned_and_controlled_by = ROOT }' in monthly

# Small discrete-day model of loss before expiry, recovery, an old callback,
# and a full renewed window. This checks intended ordering, not HOI4 execution.
def simulate_interrupted_window(reversals):
 state = {'open': True, 'waiting': False, 'reversals': reversals,
          'age': 10, 'outcomes': 0, 'reward_receipts': 0}
 def daily(held):
  if state['open'] and not held:
   state['open'] = False
   state['waiting'] = True
  elif state['open'] and state['age'] > 20:
   state['open'] = False
   state['outcomes'] += 1
   if state['reversals']:
    state['reward_receipts'] += 1
 # Lost on day 10. Recovery before the old day-21 deadline reopens on review.
 daily(False)
 assert state['waiting'] and not state['open'] and state['reversals'] == reversals
 state.update(open=True, waiting=False, age=0)
 state['age'] = 10
 daily(True)  # the previous window's stale day-21 callback
 assert state['open'] and state['outcomes'] == 0 and state['reward_receipts'] == 0
 state['age'] = 21
 daily(True)
 assert state['outcomes'] == 1 and state['reward_receipts'] == int(reversals)
 daily(True)
 assert state['outcomes'] == 1 and state['reward_receipts'] == int(reversals)
for had_reversals in (False, True):
 simulate_interrupted_window(had_reversals)
authority=read('common/scripted_triggers/NOX_granth_plot.txt')
for term in ('has_capitulated = no', 'has_country_leader = { character = swainn ruling_only = yes }', 'NOX_trifarix_mechanic_active = yes', 'NOX_trifarix_council_governs = yes', 'NOX_baseline_emergency_council', 'NOX_baseline_sealed_cabinet', 'NOX_baseline_provincial_charter'):
 assert term in authority, term
for name in ('NOX_granth_suspend', 'NOX_granth_trust_command', 'NOX_granth_send_swain', 'NOX_granth_recall_officers'):
 d=decision(dec,name); available=block(d,r'available\s*=\s*\{'); assert 'NOX_granth_council_authority = yes' in available and 'NOX_granth_migration_reviewed' in available, name
for name in ('NOX_granth_close_averted','NOX_granth_begin_reversals','NOX_granth_close_disputed'):
 assert 'NOX_granth_council_authority = yes' in block(fx,rf'{name}\s*=\s*\{{'), name
migrate_event=event(events,'nox_granth.8')
assert 'NOX_granth_migration_pending' in migrate_event and 'NOX_granth_migration_reviewed' in migrate_event
assert 'NOX_rokrund_workshop_bonus_paid' in migrate_event and 'NOX_granth_legacy_receipt' in migrate_event
assert 'add_tech_bonus' not in migrate_event and 'add_stability' not in migrate_event
# Both the surviving pre-update popup and a reissued popup consult the same
# exclusive receipts. The losing popup has a harmless acknowledgment.
assert 'country_event = { id = nox_rokrund.3 }' in migrate_event
orders=event(read('events/NOX_baseline_rokrund.txt'),'nox_rokrund.3')
for option in ('nox_rokrund.3.check','nox_rokrund.3.trust'):
 o=block(orders,rf'option\s*=\s*\{{\s*name\s*=\s*{option.replace(".", r"\.")}')
 for flag in ('NOX_rokrund_orders_check_pending','NOX_rokrund_orders_checked','NOX_rokrund_orders_trusted','NOX_granth_legacy_receipt','NOX_granth_migration_pending'):
  assert f'NOT = {{ has_country_flag = {flag} }}' in o, (option,flag)
stale=block(orders,r'option\s*=\s*\{\s*name\s*=\s*nox_rokrund\.3\.already')
assert 'trigger = { OR =' in stale and 'add_' not in stale and 'set_country_flag' not in stale
assert 'nox_rokrund.3.already:0' in read('localisation/english/NOX_baseline_rokrund_l_english.yml')
avert=block(fx,r'NOX_granth_close_averted\s*=\s*\{')
assert 'NOT = { has_country_flag = NOX_granth_plot_closed }' in avert and 'add_stability = 0.03' in avert
reversals=block(fx,r'NOX_granth_begin_reversals\s*=\s*\{')
assert 'days = 60' in reversals and 'NOX_granth_reversals_occurred' in reversals and 'NOX_granth_waiting_recovery' in reversals
suspend=decision(dec,'NOX_granth_suspend'); assert 'NOX_rokrund_orders_checked' in suspend and 'cost = 20' in suspend
confront=decision(dec,'NOX_granth_send_swain')
for term in ('has_country_leader = { character = swainn ruling_only = yes }','has_character = swainn','NOT = { has_country_flag = NOX_granth_unavailable }','171 = { is_owned_and_controlled_by = ROOT }','add_command_power = -20','NOX_granth_dead','NOX_granth_plot_closed','remove_ideas = NOX_granth_disorganized_warhosts'):
 assert term in confront, term
assert dec.count('set_country_flag = NOX_granth_dead') == 1
assert 'NOX_granth_dead' not in fx and 'NOX_granth_dead' not in events
assert 'NOX_granth_close_disputed' in decision(dec,'NOX_granth_recall_officers')
assert 'army_org_factor = -0.05' in read(files[3])
for key in ('nox_granth.1.t','nox_granth.3.t','nox_granth.5.t','nox_granth.6.t','nox_granth.7.t','nox_granth.8.t','NOX_granth_suspend','NOX_granth_trust_command','NOX_granth_send_swain','NOX_granth_recall_officers'):
 assert f' {key}:0 ' in loc, key
print('Granth source checks passed (timing, old saves, branches, one-time outcomes, localization).')
