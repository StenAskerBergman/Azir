# Yeti Caves integration proposal

15 December 2026. Approved premise: Trundle brings Yeti Caves (260) into FRT during gameplay after consolidating the northern trolls. The requirements and Frostguard responses below are proposed for separate approval.

## Northern gates

Complete Gather the Clans. Any political policy can then qualify by settling its northern outcome:

| Outcome | Additional requirement |
| --- | --- |
| Canonical deception | Rebuild trust through Win Back the Chiefs. Yettu's death alone does not secure the backing of the surviving chiefs. |
| Defeat and compel | Bind Yettu, resolve his demand at the political endpoint, and have no unresolved Yettu rivalry. A later reconciliation restores eligibility. |
| Negotiated pact | Pay the northern share or Mend the Pact after expiry. Require the pact to be unstrained. The separate Chiefs' Bargain cannot substitute for Yettu's share. |
| Withdrawal | Resolve the Rivalry Challenge by negotiation or force. An open rivalry keeps the caves path locked. |

## Frostguard offer

Unlock **Claim the Northern Caves**. Require independent, uncapitulated FRT to own and control state 261. Send the offer only while Frostguard owns and controls 260, both countries are at peace with each other, and Frostguard can act independently. The offer lasts 30 days.

- **Accept the handover.** Transfer ownership and control of 260 to FRT after rechecking eligibility. Preserve the FRO and YET cores and the current faction relationship.
- **Counter with a guarded handover.** Give FRT 30 days to commit 50 political power to escort and resettle the Frostguard watch. Deduct the cost only on valid settlement. FRT can decline. The narrative concession grants no blanket military access.
- **Refuse.** Frostguard keeps the caves. Allow one repeat offer after 180 days or let FRT spend 50 political power to press a state claim. The claim grants no state, war goal or permission to attack an ally. Any eventual conquest uses ordinary diplomacy and peace rules.

Recommend that Frostguard AI prefer a guarded handover for a qualifying faction ally when its capital is secure, and refusal when those conditions fail. A human Frostguard player can choose any valid response. Frostguard owns the response. FRT owns the pending request and settlement. Expiry, invalidation and duplicate callbacks must have no payment or transfer. A third-party owner, including a released YET, is outside this diplomatic chain.

## Settlement

If FRT already acquires 260 through ordinary play, skip the offer and require the same northern gate. Once FRT owns and controls the state, **Settle the Caves** commits 50 infantry equipment to a 30-day watch and supply rotation. Success records integration in the epilogue. Ordinary occupation rules apply and the existing cores remain. An FRT core requires a separate approved treatment of the cave inhabitants. Losing ownership, control or northern backing during preparation cancels it, refunds 50 basic infantry equipment once and allows a later retry.

Verify each northern outcome and recovery path, acceptance, counteroffer, refusal, expiry, third-party ownership, state loss before settlement, and save/reload during the offer and preparation. Check that the epilogue distinguishes historical settlement from current ownership. Coordinate the transfer and recipient-side contract before implementation. This proposal leaves #104 unchanged and Frostguard equipment support disabled.

## Approval and staging

The author approved the proposal. The regional coordinator confirmed the FRT/FRO ownership split, both 30-day windows, preservation of cores and faction, and successful-settlement-only costs. Before enabling diplomacy, check Frostguard uses of state 260 and its naval base, then pair the FRT request with the Frostguard-owned response. The responder must bind each reply to its originating request even across a retry or reload. Its refusal callback sets the refusal flag and a 180-day retry wait. Its guarded counteroffer replaces the initial offer flag with a fresh 30-day counter flag. The FRT request is hidden behind an integration flag that the staging overlay never sets.

Independent FRT files are in the separate yeti-caves-overlay next to #104. This supplement uses the FRT tree's existing flags. The ordinary-acquisition settlement, cancellation and refund are staged. A late Yettu oath can call the existing demand event if it missed the policy endpoint. Recipient response, combined diplomacy, legacy integration and native checks remain outstanding.

## Combined staging receipt

The Frostguard owner supplied the recipient events and English text. The paired supplement is in the Troll Kingdom visualization directory under yeti-caves-combined/Runeterra. Apply its files over a copy of #104 for a fresh diagnostic campaign. The only intentional replacement is the FRT event file, which adds legacy lines for caves still held and caves subsequently lost. The staged on-startup action enables the caves request in the paired build. The first request and single retry each have their own 30-day offer and counteroffer flags. An expired first request may use the remaining retry. Refusal imposes its 180-day wait.

Static checks passed for the five event IDs, six phase-matched callbacks, two guarded payment paths, one state transfer effect, localization references and braces. The original #104 manifest still matches. Native verification remains open for player and AI responses, expiry and reload, Frostguard's use of the state and naval base after transfer, final owner and controller, existing cores and faction, and the legacy text in both ownership states. Frostguard equipment support remains disabled.
