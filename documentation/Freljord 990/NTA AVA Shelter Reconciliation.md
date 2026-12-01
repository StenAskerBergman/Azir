# Notai–Avarosa shelter reconciliation

28 November 2026 · Country-owner review of the [AVA shelter interface proposal](AVA%20NTA%20Shelter%20Interface%20Review.md), against the [approved Notai design](Notai%20Consolidated%20Phase%20H.md) and pinned regional baseline `03d9348d9424b77940c7a2553b56f2cab354ec91`. This is a design-level reconciliation, not an implemented or engine-verified contract.

## Verdict

**Compatible in principle; no material conflict identified.** The AVA-proposed one-way guarantee, if the final engine build supports it, is a more specific non-subject protection instrument within approved P4–P6. NTA asks, AVA may offer or refuse, and NTA can separately accept or refuse. A guarantee is neither membership of AVA's faction, a defensive alliance, a subject relationship, territorial control, nor protection from all threats. An existing guarantee is acknowledged rather than duplicated or revoked. NTA's existing regional access setup is untouched.

The proposed 30-day AVA response and 180-day period for NTA to take up an offer are reasonable implementation parameters within the approved time-limited negotiation. They are not already established script behavior or independent proof of balance. NTA may choose the domestic alternative after refusal, expiry, invalidation or ineligibility; the decision must not misrepresent one outcome as another. AVA refusal has no imposed cost. No new author decision is needed merely to choose these routine durations; a substantive change to sovereignty or the approved paths would remain subject to approval.

## NTA-side implementation contract

1. P4 owns the single request and 30-day pending-response phase; no guarantee or cost is applied at dispatch. If either country does not exist or fails checked eligibility, record unavailable and leave the P5 domestic fallback reachable.
2. A valid AVA offer becomes a distinct 180-day pending-terms phase. P5 must not grant a fallback just because the request is still awaiting AVA's response: wait for a terminal response, expiry or invalidation. Once offered, NTA can complete P5, see the exact terms and choose acceptance or refusal. AVA's offer alone never grants a guarantee.
3. Settlement must check current and original identities, sovereignty, both parties' current existence, capitulation, mutual peace, phase and deadline, plus any actual engine eligibility. AVA's scope applies `give_guarantee = NTA` only after Notai confirmation. `has_guaranteed` documentation describes the country-scope relationship, but neither syntax nor a post-effect check establishes the real behavior until tested on the exact package. Do not claim success solely because an effect was attempted.
4. Distinguish refused, response timeout, offer expiry, terms declined, unavailable, invalidated, settled and already-guaranteed. P6 and the epilogue inspect the actual current guarantee and sovereignty at presentation time, rather than reusing a historical acceptance flag as proof that protection still exists.
5. Stale/duplicate callbacks are no-ops; an obsolete open event always leaves an acknowledgement available. The timelines, state ownership, event IDs and callback scheme need a jointly reviewed shared contract before scripts are connected. Check exactly once for simultaneous offers, expiry at a boundary, same-day disappearance, war, annexation, subject creation, tag change and save/reload. Do not revoke a pre-existing guarantee on expiry.

## Source and testing limits

Installed `effects_documentation.md` describes country-scoped `give_guarantee`, and `triggers_documentation.md` describes `has_guaranteed`; branch and installed focus scripts contain examples. These are syntax leads, not proof of the guarantee's diplomatic obligations, AI behavior, cancellation, game-rule legality, effect timing or multiplayer synchronization. Native behavior must be observed in the pinned standalone package. The shared interface and NTA shelter focus remain disabled in staging; AVA's event is owned by AVA and has not been implemented here.

The AVA document's introductory statement that the Notai handoff still awaited approval is stale: the author explicitly confirmed **APPROVE ALL** in the Notai chat, recorded in the country handoff. This does not approve the larger Avarosa tree or establish the shared interface as implemented.
