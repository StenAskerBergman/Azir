# Native Ionian United Defense and Winterspike repairs — 18 December 2026

The 18 December 23:11 startup log reports unexpanded HOME, NUMBER, SOURCE and ROAD argument names in the United Defense and Winterspike scripts. The first United Defense caller error is common/decisions/ION_united_front.txt:24, followed by calls at lines 33–37. Definitions fail in scripted_triggers/ION_united_front.txt:25–28, :89 and :97, scripted_effects/ION_united_front.txt:29, events/ION_united_front.txt:13, on_actions/ION_united_front.txt:22. Winterspike reports ROAD in scripted_triggers/WIN_winterspike.txt:40 and following. Original line numbers refer to the preserved before_text in the receipt.

## Repair

Converted 14 parameterized helpers into 93 ordinary concrete scripted helpers and changed their callers to yes invocations. Every concrete body is the original authored body with its fixed call arguments substituted. The finite inputs are the five Ionian seats (ION/BHL/SXN/HJO/ZHY), ROOT/PREV invader checks, eight flag/idea synchronization pairs and road states 178/179/180. This uses the existing scripted trigger/effect machinery without runtime parameter expansion. No country event options, rewards, costs, timers, relation gates, identities, or sovereign-seat design changed. No character files or artwork changed. No design decision was necessary.

Files changed are common/scripted_triggers/ION_united_front.txt, common/scripted_effects/ION_united_front.txt, common/scripted_triggers/WIN_winterspike.txt, common/decisions/ION_united_front.txt, events/ION_united_front.txt and common/on_actions/ION_united_front.txt.

## Static proof

[Receipt](native-ionia-winterspike-receipt.json) preserves full original source texts, before/after hashes, each original helper name, arguments, raw substituted body and resulting concrete body. Recursive textual expansion of all 93 helpers produces exactly the same non-whitespace tokens as recursive substitution of their original authored bodies. All top-level blocks close and no dollar parameter tokens remain in the six files. Concrete names are unique.

The original tools/check_win_winterspike.py passes its opening, military-access direction, changed control, diplomacy, reply guards and reward wiring tests. The original tools/check_ionia_united_defense.py fails at line 30 because it asserts the removed literal `has_country_flag = nvf_target@$HOME$`. It is unchanged and that result must not be reported as a passing suite. Its later source-shape assertions also refer to the old macro syntax; the new expansion proof covers preservation of those authored bodies. Touched-file git diff --check passes.

## Native proof still needed

In a fresh integrated game, check that the HOME/SOURCE/NUMBER/ROAD parser groups disappear. For United Defense, complete Irelia's United Defense route, have a foreign country offensively attack one of the five sovereign seats, open that defender's help decision, and inspect decline, signed aid and war-entry options. Verify a non-invader and an Ionian civil conflict cannot qualify, and that invitation locks/expiry, peace cleanup and relief modifiers remain intact after save/reload. For Winterspike, inspect the starting route, Delverhold/Noxian road control, Notai crossing, military access and diplomacy guards; inspect again after relevant ownership changes. The implementation chat did not launch or control the game. Existing static simulation cannot establish native dispatch, scope or save/reload behavior.
