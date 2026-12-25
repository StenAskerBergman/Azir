# Ionian Standing Army native scope repair — 18 December 2026

The live log at 23:19:33 records create_unit failures at common/national_focus/ION_provincial_990.txt:587–588 after the preserved initial native baseline. Both create_unit effects ran directly from country focus-reward scope.

## Location and repair

The intended province 5247 is in state 85, Heart of the Navori (history/states/85-Heart of the Navori.txt:24, :37). Ionia's history sets capital 85 (history/countries/ION - Ionia.txt:1). ION_nv_standing_army now enters state 85 when ION controls the state and province 5247. It creates the exact First Regiment and Second Regiment with the original Navori Line template, ION owner, 0.25 starting experience and 0.8 starting equipment, keeping province 5247 priority.

A mutually exclusive fallback enters capital_scope and creates the same pair with the exact same unit strings and owner. It omits only the fixed prioritize_location, allowing the engine to select a valid location in the current capital state rather than retry an enemy province. No random state is selected. Template creation, spirit, tooltip, all other reward bytes and other focuses are preserved.

The existing availability rule ION_campaign_council_seated requires a non-capitulated, non-civil-war ION and state 85 owned and controlled by ION (common/scripted_triggers/ION_campaign.txt:1–10). cancel_if_invalid remains yes. Ordinary focus selection/completion therefore does not permit a capitulated or lost-Navori case; the fallback defends against province-control/location changes without changing focus eligibility. No design decision was necessary.

## Verification

[Receipt](native-ionian-standing-army-receipt.json) preserves exact before/after blocks, original focus and hashes. Inverse replacement restores the exact original file SHA-256. All original division strings, owner and ratios are identical in both branches. Exactly two units are created per exclusive branch. Only the original branch retains priority 5247, gated by controls_province. Existing validators remain unchanged.

Native proof remains pending. In an eligible Irelia-route ION campaign, complete Standing Army and verify two Navori Line regiments at Heart of the Navori, correct equipment/experience and the original spirit. Repeat only if testing the separate province-loss compatibility branch; verify current-capital spawning and absence of create_unit Invalid Scope/pBestLocation failures. The implementation agent performed no launch or UI operation.
