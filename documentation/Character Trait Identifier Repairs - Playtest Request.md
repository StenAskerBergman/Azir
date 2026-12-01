# Character trait identifier repairs — prepared playtest request

Status: prepared, not sent. Use the exact intended playset and build; effective layer order is not established by this packet.

1. Start or load a suitable Nazumah game. Inspect K'Sante's leader traits and the Tribal Elder Council when that existing route makes it the leader. Check the displayed pride and trust traits and their effects against the existing source definitions.
2. Inspect Xerath's leader traits in an Arcanum game, including the hedonist and dictator entries. Record the separately unresolved `Fascist_Populist` reference without assuming it is fixed.
3. In the existing Mage Rebellion route, inspect Sylas and Sirius as corps commanders. Check the game's `trait_reckless` and `trait_cautious` display, planning speed and wounded-chance effects, preserving their other attributes. Record both character availability and any character/trait errors in a fresh log.

Test fresh-game behavior and, if appropriate, a pre-change save separately. Do not assume identifier case sensitivity or that the local same-path Mage Rebellion character overlay has loaded. `tools/check_character_trait_repairs.py` compares the overlay with the installed dependency, but neither that check nor this packet proves native behavior, save migration, route access or multiplayer compatibility.
