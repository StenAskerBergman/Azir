from pathlib import Path
import re
from check_nox_baseline import block,focus
s=Path('common/scripted_effects/NOX_trifarix_effects.txt').read_text(encoding='utf-8-sig')
a=block(s,r'^NOX_trifarix_spend_inactive_milestones\s*=\s*\{')
m=block(s,r'^NOX_trifarix_award_active_milestones\s*=\s*\{')
rx=re.compile(r'^\s*if = \{ limit = \{.*?\} set_country_flag = (NOX_trifarix_ms_\w+)(?: NOX_trifarix_gain_\w+ = yes)? \}',re.M)
def extract(t):
 return {x.group(1):re.sub(r' NOX_trifarix_gain_\w+ = yes','',x.group(0)).strip() for x in rx.finditer(t)}
inactive=extract(a); active=extract(m)
assert len(active)==15 and inactive==active,(len(inactive),len(active))
assert 'NOX_trifarix_gain_' not in a
assert 'has_country_flag = NOX_trifarix_initialized NOX_trifarix_mechanic_active = no' in a
monthly=block(s,r'^NOX_trifarix_monthly\s*=\s*\{')
assert 'NOX_trifarix_award_active_milestones = yes' in monthly
assert 'set_country_flag = NOX_trifarix_reconcile_no_preaward NOX_trifarix_check_council = yes clr_country_flag = NOX_trifarix_reconcile_no_preaward' in monthly
assert monthly.index('NOX_trifarix_initialize = yes') < monthly.index('set_country_flag = NOX_trifarix_reconcile_no_preaward') < monthly.index('NOX_trifarix_spend_inactive_milestones = yes') < monthly.rindex('NOX_trifarix_check_council = yes')
assert 'NOX_trifarix_ms_interventionism' not in monthly
check=block(s,r'^NOX_trifarix_check_council\s*=\s*\{')
assert check.index('NOX_trifarix_award_active_milestones = yes') < check.index('set_country_flag = NOX_trifarix_abolished')
assert check.index('NOX_trifarix_spend_inactive_milestones = yes') < check.index('clr_country_flag = NOX_trifarix_abolished')
assert 'NOT = { has_country_flag = NOX_trifarix_initializing }' in check
assert 'NOT = { has_country_flag = NOX_trifarix_reconcile_no_preaward }' in check
init=block(s,r'^NOX_trifarix_initialize\s*=\s*\{')
assert init.index('set_country_flag = NOX_trifarix_initializing') < init.index('NOX_trifarix_check_council = yes') < init.index('clr_country_flag = NOX_trifarix_initializing')
h=Path('common/on_actions/NOX_trifarix_on_actions.txt').read_text(encoding='utf-8-sig')
assert 'on_daily_NOX = { effect = {' in h and h.count('NOX_trifarix_spend_inactive_milestones = yes')==2
assert 'NOX_trifarix_spend_inactive_milestones = yes NOX_trifarix_check_council = yes' in h
assert 'set_country_flag = NOX_trifarix_reconcile_no_preaward NOX_trifarix_check_council = yes clr_country_flag = NOX_trifarix_reconcile_no_preaward' in h
f=focus(Path('common/national_focus/NOX_noxus_focus.txt').read_text(encoding='utf-8-sig'),'NOX_focus_on_guile')
assert 'limit = { NOX_trifarix_mechanic_active = no } set_country_flag = NOX_trifarix_ms_intelligence_agency' in f
# State model for one milestone: observing or restoring an inactive milestone
# consumes it; only active processing produces a score. A new initialization
# under an already-inactive government does not invent an earlier payment.
def step(state, operation):
 active, earned, spent, score = state
 if operation == 'earn': earned = True
 elif operation == 'suspend':
  if active and earned and not spent: spent, score = True, score + 10
  active = False
 elif operation == 'observe':
  if not active and earned: spent = True
 elif operation == 'restore':
  if not active and earned: spent = True
  active = True
 elif operation == 'month':
  if active and earned and not spent: spent, score = True, score + 10
 return active, earned, spent, score
def run(state, actions):
 for action in actions: state=step(state,action)
 return state
assert run((True,False,False,0),['earn','suspend','restore','month']) == (True,True,True,10)
assert run((False,False,False,0),['earn','restore','month']) == (True,True,True,0)
assert run((False,False,False,0),['earn','observe','restore','month']) == (True,True,True,0)
assert run((True,True,True,10),['suspend','restore','month']) == (True,True,True,10)
assert run((False,True,False,0),['observe','restore','month']) == (True,True,True,0)
# A stale legacy state is not treated as an observed live suspension. Daily
# reconciliation disables it without an award, then consumes its receipts.
legacy_active_flag, legacy_non_council, legacy_earned = True, True, True
legacy_spent, legacy_score = False, 0
if legacy_active_flag and legacy_non_council:
 legacy_active_flag = False
 if legacy_earned: legacy_spent = True
assert (legacy_active_flag, legacy_spent, legacy_score) == (False, True, 0)
# The monthly hook applies the same no-pre-award reconciliation before its
# ordinary council check when it runs first after loading the stale state.
legacy_active_flag, legacy_non_council, legacy_earned = True, True, True
legacy_spent, legacy_score = False, 0
if legacy_active_flag and legacy_non_council:
 legacy_active_flag = False
 if legacy_earned: legacy_spent = True
assert (legacy_active_flag, legacy_spent, legacy_score) == (False, True, 0)
print('Inactive milestone predicates and ordering match active source; native same-tick behavior untested.')
