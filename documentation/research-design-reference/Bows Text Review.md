# Longbows research

The two starting bow technologies lead to a fork. The bottom row develops longbows. The upper branch opens four crossbow equipment tiers. This is the existing fork in the Infantry research tree, with draft names for Runeterra.

| Research Name | Draft Description | Existing Effects |
|---|---|---|
| **1. Simple Bows** | Supply local levies and infantry with simple bows. | Unlocks Pipe Guns and enables the Militia Platoon and Infantry battalions. |
| **2. Infantry Bows** | Issue bows suited to regular infantry service. | Unlocks Basic Weaponry. Opens the choice between the bow and crossbow branches. |
| **3. Bow Drills** | Train archers to support infantry as it advances. | +0.05 breakthrough for eligible infantry battalions. Mutually exclusive with the first Crossbows node under the current rules. |
| **4. Longbows** | Issue longbows as standard equipment for the army's archers. | Unlocks Common Weaponry. |
| **5. Defensive Archery** | Train archers to support troops holding a position. | +0.05 defence for the same battalions. |
| **6. Improved Longbows** | Issue a better longbow pattern for regular service. | Unlocks Advanced Weaponry. |
| **7. Archer Coordination** | Practise keeping archers organised alongside the rest of the infantry. | +5 maximum organisation for the same battalions. |
| **8. Masterwork Longbows** | Issue the best longbow pattern available to the regular army. | Unlocks Elite Weaponry. |

## Draft research choice

The author confirmed that Longbow players should still be able to research Crossbows I as a limited answer to armour. Move the exclusive choice from Bow Drills versus Crossbows I to **Longbows versus Standard Crossbows (Crossbows II)**. Crossbow specialisation can then block the Longbows path while a Longbow army can use the basic crossbow. This gameplay decision is recorded for later implementation. The table above describes the current effects.

The existing Longbows–Lightened Kit exclusion is a separate rule. A later patch needs to retain it when adding the Crossbows II exclusion. Two timed research decisions also award Crossbows II and Longbows directly. They currently check access and whether their own reward is already held, then grant the tech when the decision expires. Apply the same exclusions to these decisions when they start and when they award the tech, so two projects taken close together cannot grant both sides. Crossbows I stays available to a Longbows player through its ordinary access route. [Research decision source](../../common/decisions/owb_science_projects.txt)

The existing **Bow Workshops** technology on Ranged Arms unlocks an **Archer Company** and its separate bow kit. This Infantry draft covers the main weapons issued to line battalions. Those are two separate equipment families with separate consumers. Preserve the support company's access and equipment when adapting the line infantry weapons. [Ranged Arms research](../../common/technologies/rt_ranged_arms.txt) · [Archer Company definition](../../common/units/rt_ranged_companies.txt)

[Crossbows draft](<Crossbows Text Review.md>) · [Live Infantry technology definitions](../../common/technologies/owb_tech_infantry.txt)
