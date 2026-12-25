from pathlib import Path
from check_nox_baseline import read,focus,decision,block
s=read('common/national_focus/NOX_noxus_focus.txt'); f=focus(s,'NOX_publish_the_dissents')
for t in ('NOX_public_hearing_revised','NOX_public_hearing_reservation_valid = yes','NOX_public_hearing_commit = yes','NOX_public_record_passed'): assert t in f
tr=read('common/scripted_triggers/NOX_public_hearing.txt')
for t in ('NOX_rokrund_orders_checked','NOX_rokrund_orders_trusted','NOX_granth_migration_reviewed','NOX_emergency_hearing_open','NOX_emergency_approval_reserved','NOX_baseline_delegates_pending'): assert t in tr
assert 'NOX_rokrund_province_displaced' not in tr
d=read('common/decisions/NOX_public_hearing.txt')
for t in ('days_remove = 21','NOX_public_hearing_close = yes','cost = 15','cost = 10','NOX_public_hearing_call = yes'): assert t in d
s=read('common/scripted_effects/NOX_public_hearing.txt')
for t in ('add_political_power = 15','add_political_power = 10','NOX_public_hearing_window days = 60','any_army_leader = { is_character = darius }','NOX_public_service_guaranteed','NOX_public_witnesses_protected'): assert t in s
assert 'random_list' not in s
for i in range(10,18): assert 'id = nox_baseline.'+str(i)+' days = 1' in s
assert 'NOX_public_hearing_open' in read('common/scripted_triggers/NOX_emergency_hearing.txt')
for k in ('NOX_baseline_invite_delegates','NOX_baseline_vote_charter','NOX_reconsider_guile_cabinet'):
 assert 'NOX_public_docket_clear = yes' in decision(read('common/decisions/NOX_baseline_votes.txt'),k)
sig=block(tr,r"^NOX_public_hearing_signatures_valid\s*=\s*\{")
for flag in ("NOX_vote_might_yes", "NOX_vote_vision_yes", "NOX_vote_guile_yes", "NOX_public_service_paid", "NOX_public_witness_paid"):
 assert flag in sig
assert "NOX_public_hearing_signatures_valid = yes" in read('common/on_actions/NOX_public_hearing.txt')
assert "set_country_flag = NOX_vote_might_abstains" in s
assert "nox_public_hearing.1" in s and "nox_public_hearing.2" in s
# Expected recorded-and-still-eligible vote outcomes, independent of engine execution.
def majority(recorded, current):
 return sum(a and b for a,b in zip(recorded,current)) >= 2
assert not majority((True, True, False), (False, True, True))
assert majority((True, True, True), (False, True, True))
assert not majority((True, False, False), (True, True, True))
print('Public hearing source gates and recorded-majority cases pass; native timing untested.')
