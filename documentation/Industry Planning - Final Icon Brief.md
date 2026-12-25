# Organisation of Labour · Final icon brief

Approved design, 14 December 2026. This is a production reference. The artwork below is a preview. Individual textures and bindings installed 15 December 2026. See [native-size preview](../diagnostics/industry-990/industry-planning/paths-native.png). In-game checks remain pending.

![Approved headings and numbered icon concepts](../diagnostics/industry-990/industry-planning/numbered.png)

## Shared start

**Organisation of Labour** replaces Industry Planning in 990 at Basic access. Show an open accounting ledger with parchment pages and a diagonal gold quill. Leave it unnumbered. Keep research cost 1.25, +5% building slots, +5% starting production efficiency, +5% production efficiency retention and +2% dockyard output.

Choosing either first rank closes the other path. Keep seven sequential ranks on each path at 2.5 research cost each. Both use Basic for I–II, Intermediate for III–V and Sophisticated for VI–VII. The fork is independent of Tool Procurement. See the [script ID mapping](<Industry Research - Runeterra 990.md#organisation>).

## Art direction

Use the [full-size concept sheet](../diagnostics/industry-990/industry-planning/concepts.png) in reading order, starting with the ledger, then the seven local icons and the seven dedicated icons. Retain the warm wood, terracotta, teal accents and strong metal highlights. The local path grows through cooperation between independent workshops. The centralised path concentrates people and machinery under one roof.

Prepare isolated transparent icons for the existing medium sprites. Check each at its current 60 or 64 pixel size. Keep the dark preview background and captions out of the texture. Use gold serif Roman numerals with a dark outline in the upper right, restarting at I on each path. Reserve space around the marks, especially III and VII. Preserve the silhouettes of the pulley, guild banner, press wheel and clock tower. Verify contrast on researched, available and locked tiles before acceptance.

## Decentralised Industry

*Local Workshops* · Households, shared facilities and coordinated orders. Each row gives the incremental OWB modifiers. The population column is a recruitable population factor.

| Rank | Year | Technology | Icon | Slots | Factory output | Population | Dockyard output |
|---|---|---|---|---:|---:|---:|---:|
| I | 990 | Household Crafts | Yarn basket and spindle | +12% | +9% | +2% | +3% |
| II | 992 | Village Workshops | Small timber workshop | +12% | +9% | +2% | +3% |
| III | 993 | Shared Work Yards | Communal bench and hoist | +12% | +7% | +2% | +3% |
| IV | 994 | Travelling Artisans | Covered craftsman’s cart | +12% | +7% | +2% | +3% |
| V | 995 | Common Patterns | Parchment and wooden template | +12% | +7% | +2% | +3% |
| VI | 997 | Regional Workshop Networks | Three workshops joined by roads | +12% | +6% | +2% | +3% |
| VII | 999 | Coordinated Guild Orders | Contracts with different guild seals | +12% | +6% | +2% | +3% |
| Total | | Excluding shared start | | +84% | +51% | +14% | +21% |

## Centralised Industry

*Dedicated Works* · Specialised labour and machinery increase output at the cost of efficiency retention when switching production.

| Rank | Year | Technology | Icon | Slots | Factory output | Retention | Dockyard output |
|---|---|---|---|---:|---:|---:|---:|
| I | 990 | Assigned Trades | Crossed hammer and shears | +10% | +12% | −3% | +4% |
| II | 992 | Dedicated Workshops | Lit masonry forge | +10% | +12% | −3% | +4% |
| III | 993 | Guild Apprenticeships | Embroidered guild banner | +10% | +10% | −3% | +4% |
| IV | 994 | Contract Manufactories | Stone workshop with tall windows | +10% | +10% | −3% | +4% |
| V | 995 | Division of Labour | Three stages of a copper pot on a bench | +10% | +10% | −3% | +4% |
| VI | 997 | Purpose-Built Machinery | Mechanical screw press | +10% | +9% | −3% | +4% |
| VII | 999 | Integrated Production Halls | Water-powered industrial complex | +10% | +9% | −3% | +4% |
| Total | | Excluding shared start | | +70% | +72% | −21% | +28% |

**Final balance pass pending.** Retain all seven −3% steps. Compare otherwise identical production lines with a stable order and a product change at ranks II, V and VII. Record output lost during recovery and time to catch up. The −21% is the branch modifier alone, not a prediction of the loss on every switch.
