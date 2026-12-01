# Demacia Wisteria adviser feedback — prepared playtest request

Status: prepared, not sent. Exact playset, native state, and tester authorization remain unverified.

Test the local Azir/Quarior Demacia focus `DEM_elevate_wisteria` in two controlled cases with the focus otherwise eligible:

1. Wisteria is already held by Demacia, or is held by an eligible country from which the scripted transfer succeeds. Complete the focus and record whether the available military high-command adviser and Wisteria's adviser entry are presented correctly.
2. No country holds `DEM_wisteria`. Complete the same focus and record whether the unavailable-adviser explanation appears instead of the availability claim, and whether Wisteria is absent from the adviser list. Record the existing focus flag and influence result separately.

Observe the focus preview as well as the completion result; script preview evaluation may differ from completed execution. Do not infer that the focus recruits or activates Wisteria. Capture exact playset, save and steps, focus output, role list and relevant logs. This is a source-feedback repair; transfer, replacement, recruitment and multiplayer behavior remain unverified.

Also test Mage Rebellion `MRE_an_old_friend` with the same holder-present and no-holder cases. The focus's existing 50 political power reward should still occur in both cases; only the absent-holder feedback changed. The local Mage Rebellion tree is a same-path copy of Quarior with that one feedback replacement, so confirm the intended playset loads the local overlay. The `solidifiedWisteria` flag is set before transfer in both focus paths; its consequences and intended exclusivity remain a separate open design question.
