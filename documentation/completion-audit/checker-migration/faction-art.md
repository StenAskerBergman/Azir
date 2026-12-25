# Faction-art checker migration — 18 December 2026

The original checker stopped at ION_navori_fighting_pits.dds because it read only two sprite registration files and treated every additional small icon as another Delta tile. The current source also uses 180 concrete portrait effects in place of five parameterized helpers. The validator now follows those authored production paths. No gameplay or artwork changed in this migration.

## Retained and strengthened contracts

- Exact original manifest of 39 named Delta sets, ten numbered small icons per set. Every original tile must remain present, bound and have the original 60×68 uncompressed RGBA DDS size and transparent/opaque alpha range. Original large portraits retain 156×210 and political tiles 66×68 checks. All 546 DDS files in the folder are still checked, with no skipped files.
- All effective base/Workshop/Azir interface registrations are read, resolving same-path overrides before definition collection. Local registration precedence follows layer order. Conflicting same-layer faction bindings fail. The original rt_faction_art.gfx and ideologies_customicons.gfx authority pair separately retains its strict duplicate-key rejection, including duplicate identical registrations.
- Fifteen additional authored small icons (the Ionian fighting-pit spirit and fourteen Targon high-command icons) require real effective bindings, 60×68 DDS schema, alpha checks and actual picture/character consumers. They do not alter the original 39×10 set count.
- The sole superseded original tile is pol_arcanum.dds. It retains all original binary checks. Its logical GFX_ideology_arcanum binding in interface/ideologies_customicons.gfx now points to gfx/interface/ideologies/mages_arcanum.dds. Only this exact documented pair is accepted, and the replacement must pass DDS magic, 66×68 size, byte length and alpha checks. Removing the current binding fails validation. No blanket unbound-pol exemption exists.
- All 59 original country routes must still have exactly five helper calls. Concrete effect identifiers must match the original civil/army routing. Every one of 180 definitions must be uniquely defined and called. Original Freljord civilian and army distinctions remain encoded in the routing contract.
- The five original authored helper bodies are normalized to syntax-preserving hashes from HEAD before macro expansion. Concrete bodies are reverse-normalized by the approved civil/army bindings and must equal these hashes. This retains all tokens, gender, adviser slots, traits, eligibility, costs, AI weights, portrait selections and effect order. Quoted string whitespace remains significant. Missing/duplicate concrete effects and changed payloads fail.
- Each country's five effects still supplies exactly twenty small sprite references, with seven distinct early civilian entries. All 259 referenced regional sprite keys resolve. The original 188-or-more large/small officer-pair assertions, idea picture binding coverage (73 current references), and all seven local ideology groups and subtype checks remain active.

Current passing result: 546 DDS, 39 Delta sets, 59 country routes, 188 officer pairs, 15 extra authored icons, 180 concrete effects, 259 regional sprites, 73 idea pictures and seven ideology groups.

## Sensitivity and limits

[faction-art-probes.py](faction-art-probes.py) performs mutations only through patched reads in memory. [Results](faction-art-probes.json) record rejection of missing extra binding, bad DDS magic, dimensions, alpha, missing original tile, missing route, changed trait/token/gender/eligibility/sprite, duplicate effect, duplicate original sprite, missing superseding ideology binding and broken officer pairing. No live asset or gameplay file is mutated by the probes.

This validates source and resource contracts. Native visual fit and actual engine choice of generated portraits still require the existing playtest request. The migration does not certify every unrelated sprite collision elsewhere in the entire game or introduce changes to those assets.

## File integrity

Original validator snapshot SHA256: `99df96695aa1b809d25c01bc8c4a73a3370bd879dfc5a0dd876a30ac9c0866ff`.

Migrated validator SHA256: `0719d8d67d3dfec7c444169e9615b9deead509be7fe7e24c5c5cfbde1b9ca5ae`.
