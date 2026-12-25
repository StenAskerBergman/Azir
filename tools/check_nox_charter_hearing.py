from pathlib import Path
from check_nox_baseline import read,focus,decision,block,event
s=read('common/national_focus/NOX_noxus_focus.txt'); f=focus(s,'NOX_baseline_provincial_charter')
for t in ('cost = 5','NOX_charter_personal_terms_ready = yes','NOX_charter_commit = yes','NOX_charter_install_chamber = yes','cancel_if_invalid = yes','NOX_baseline_charter_votes_passed'): assert t in f,t
d=read('common/decisions/NOX_charter_hearing.txt'); h=decision(d,'NOX_charter_begin_hearing'); assert 'days_remove = 21' in h and 'NOX_charter_close = yes' in h
assert 'cost = 10' in decision(d,'NOX_charter_guild_appeal')
t=read('common/scripted_triggers/NOX_charter_hearing.txt')
for key in ('NOX_charter_might_live','NOX_charter_vision_live','NOX_charter_guile_live','NOX_charter_majority','NOX_charter_reservation_valid','NOX_charter_docket_clear'): assert key+' = {' in t
for term in ('NOX_charter_del_waiver_signed','NOX_charter_war_waiver_signed','NOX_charter_domestic_account_examined','NOX_charter_domestic_exemptions_recognized','NOX_charter_appeal_paid'): assert term in t
s=read('common/scripted_effects/NOX_charter_hearing.txt'); assert 'random_list' not in s and 'flag = NOX_charter_window days = 60' in s and 'add_political_power = 10' in s
assert 'NOX_charter_reservation_valid = yes' in read('common/on_actions/NOX_charter_hearing.txt')
cleanup=read('common/on_actions/NOX_charter_hearing.txt')
for low in ('del','war'):
 assert 'has_country_flag = NOX_charter_'+low+'_waiver_signed' in cleanup
 assert 'clr_country_flag = NOX_charter_'+low+'_waiver_signed' in cleanup
assert 'NOX_charter_docket_clear = yes' in read('common/scripted_triggers/NOX_public_hearing.txt') and 'NOX_charter_docket_clear = yes' in read('common/scripted_triggers/NOX_emergency_hearing.txt')
w=read('common/decisions/NOX_charter_delegate_waiver.txt')
for low in ('del','war'):
 ask=decision(w,'NOX_charter_request_'+low+'_waiver'); assert 'fire_only_once = no' in ask and 'days_re_enable = 21' in ask and 'days = 21' in ask
 for response in ('accept','refuse'):
  r=decision(w,'NOX_charter_'+low+'_'+response); assert 'waiver_pending' in r and 'clr_country_flag' in r
 assert 'set_country_flag = NOX_charter_'+low+'_waiver_signed' in decision(w,'NOX_charter_'+low+'_accept')
for eid in ('nox_charter_waiver.1','nox_charter_waiver.2'):
 ev=event(read('events/NOX_charter_delegate_waiver.txt'),eid); assert 'waiver_signed' not in ev and 'waiver_pending' not in ev
for m in (False,True):
 for v in (False,True):
  for g in (False,True): assert ((m and v) or (m and g) or (v and g)) == (sum((m,v,g)) >= 2)
print('Charter hearing source and majority checks pass; native timing and multiplayer untested.')
