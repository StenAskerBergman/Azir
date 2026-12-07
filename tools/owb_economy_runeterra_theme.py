"""Replace the OWB economy's Fallout presentation with Runeterra text and safe art.

The pass runs on the generated overlay after currencies are adapted. It never
changes mechanics: it rewrites localisation values, points Fallout pictures at
vanilla HOI4 textures, redraws coin art, and removes Fallout-only audio and the
dormant North America node map. `check_theme` fails the build if Fallout terms
or unresolved textures remain.
"""
from __future__ import annotations

import re
from pathlib import Path

from owb_economy_currency_art import FACES, coin, coin_pile, dds, jewel, placeholder, tga, vendor_flag
from owb_economy_currencies import CURRENCIES, DEFAULT_SLOT, IDEAS, SELECTORS
from owb_economy_ui_art import DRAWN, EQUIPMENT, equipment_picture
from owb_economy_runtime import assignments

ART = "gfx/interface/owb_economy/"

# Fallout pictures -> vanilla HOI4 textures that ship with the game.
VANILLA_TEXTURES = {
    "event_pictures/event_generic_raider_1.dds": "gfx/event_pictures/news_event_generic_riot.dds",
    "event_pictures/event_generic_ruins_1.dds": "gfx/event_pictures/news_event_generic_ruins.dds",
    "event_pictures/event_generic_ruins_2.dds": "gfx/event_pictures/news_event_kiev_ruins.dds",
    "event_pictures/event_generic_ruins_4.dds": "gfx/event_pictures/news_event_german_reichstag_ruins.dds",
    "event_pictures/event_generic_settlement_2.dds": "gfx/event_pictures/news_event_generic_handshake.dds",
    "event_pictures/event_generic_settlement_4.dds": "gfx/event_pictures/news_event_generic_rally_3.dds",
    "event_pictures/event_generic_caravan.dds": "gfx/event_pictures/news_event_generic_lend_lease.dds",
    "event_pictures/caravan_game.dds": "gfx/event_pictures/news_event_generic_lend_lease.dds",
    "event_pictures/generic/battle.dds": "gfx/event_pictures/news_event_generic_army.dds",
    "event_pictures/generic/house_1.dds": "gfx/event_pictures/news_event_generic_read_write.dds",
    "event_pictures/event_reservation_trade.dds": "gfx/event_pictures/news_event_generic_handshake.dds",
    "event_pictures/event_shi_shitown.dds": "gfx/event_pictures/news_event_worker_protests.dds",
    "event_pictures/event_car_1.dds": "gfx/event_pictures/news_event_generic_factory.dds",
    "event_pictures/event_navajo_1.dds": "gfx/event_pictures/news_event_generic_sign_treaty1.dds",
    "event_pictures/event_caps_slaves_chemaddiction.dds": "gfx/event_pictures/news_event_generic_strike.dds",
    "event_pictures/event_ach_fort_hood_entrance.dds": "gfx/event_pictures/news_event_generic_research_lab.dds",
    "event_pictures/event_bawls_poster.dds": "gfx/event_pictures/news_event_generic_rally.dds",
    "event_pictures/caps_tutorial_images/caps_overview.dds": "gfx/event_pictures/news_event_generic_read_write.dds",
    "event_pictures/caps_tutorial_images/caps_market_image.dds": "gfx/event_pictures/news_event_generic_handshake.dds",
    "event_pictures/caps_tutorial_images/caps_military_cost.dds": "gfx/event_pictures/news_event_soldiers_marching.dds",
    "event_pictures/caps_tutorial_images/caps_map_image.dds": "gfx/event_pictures/news_event_generic_sign_treaty1.dds",
    "event_pictures/caps_tutorial_images/caps_state_node_view.dds": "gfx/event_pictures/news_event_generic_factory.dds",
    "event_pictures/caps_tutorial_images/caps_trade_route.dds": "gfx/event_pictures/news_event_generic_lend_lease.dds",
    "interface/ideas/laws/wages/wages_mothball.dds": "gfx/interface/ideas/generic_manpower_bonus.dds",
    "interface/ideas/laws/wages/wages_guard.dds": "gfx/interface/ideas/idea_AST_australian_military_forces.dds",
    "interface/ideas/laws/wages/wages_standard.dds": "gfx/interface/ideas/idea_ETH_the_common_soldier.dds",
    "interface/ideas/laws/wages/wages_family.dds": "gfx/interface/ideas/idea_ARG_social_welfare_fund_ns.dds",
    "interface/ideas/laws/wages/wages_lifetime.dds": "gfx/interface/ideas/idea_AST_australian_comforts_fund_idea.dds",
    "interface/ideas/laws/wages/wages_commander.dds": "gfx/interface/ideas/generic_morale_bonus.dds",
    "interface/ideas/laws/wages_commander.dds": "gfx/interface/ideas/generic_morale_bonus.dds",
    "interface/ideas/chems_are_allowed.dds": "gfx/interface/ideas/idea_CHI_illicit_trade_1.dds",
    "interface/ideas/owbexp_psycho.dds": "gfx/interface/ideas/idea_CHI_illicit_trade_2.dds",
    "interface/ideas/vault_dwellers.dds": "gfx/interface/ideas/generic_research_bonus.dds",
    "interface/ideas/brotherhood_logistics.dds": "gfx/interface/ideas/generic_production_bonus.dds",
    "interface/ideas/bunker_blues.dds": "gfx/interface/ideas/generic_wall_line.dds",
    "interface/ideas/apocalypse_now.dds": "gfx/interface/ideas/generic_disjointed_gov.dds",
    "interface/ideas/bdt_realm_of_bone.dds": "gfx/interface/ideas/generic_disjointed_gov.dds",
    "interface/ideas/generic_food_neutral.dds": "gfx/interface/ideas/idea_ARG_argentine_beef_trade.dds",
    "interface/ideas/veg_good_business.dds": "gfx/interface/ideas/idea_ARG_civilian_economy_boost.dds",
    "interface/ideas/veg_middle_class_clientele.dds": "gfx/interface/ideas/generic_economic_increase.dds",
    "interface/ideas/monopolies.dds": "gfx/interface/ideas/idea_AUS_bankverein.dds",
    "interface/ideas/generic/cash.dds": "gfx/interface/ideas/idea_AFG_afghanistan_bank.dds",
    "interface/goals/unique/NCR/ncr_the_tip_of_the_spear.dds": "gfx/interface/goals/goal_generic_national_unity.dds",
    "interface/goals/unique/NEW/new_new_world_old_ideas.dds": "gfx/interface/goals/goal_generic_consumer_goods.dds",
    "interface/ideas/corruption_30.dds": "gfx/interface/ideas/idea_ARG_political_corruption_modifier.dds",
    "interface/equipment/generic/support_equipment_fallout.dds": "gfx/interface/archetypes/archetype_support_equipment.dds",
    "interface/decisions/decision_chems.dds": "gfx/interface/decisions/decision_generic_welfare.dds",
    "interface/decisions/decision_hammer.dds": "gfx/interface/decisions/decision_generic_construction.dds",
    "interface/decisions/decision_caf_trade_profits.dds": "gfx/interface/decisions/decision_generic_fundraising.dds",
    "interface/ideas/generic/medal.dds": "gfx/interface/ideas/generic_victors_of_ww1.dds",
    "interface/ideas/generic/shovel.dds": "gfx/interface/ideas/idea_ARG_construction_guilds.dds",
    # Frames 1-3 and 6 are the civilian factory, arms factory, infrastructure and naval base, as in vanilla.
    "interface/buildings/building_icon_strip.dds": "gfx/interface/buildings/building_icon_strip.dds",
}

# Fallout cap art redrawn in place at the same size.
REDRAWN = {
    "interface/decisions/decision_single_bottlecap.dds": lambda w, h: coin("plain_gold", w, h),
    "interface/decisions/decision_category_caps_category.dds": coin_pile,
    "interface/ideas/generic/caps.dds": coin_pile,
    "interface/goals/goal_continuous_caps.dds": coin_pile,
    "interface/ideas/caps_crown_jewel.dds": jewel,
    "interface/gui/map_node_marker.dds": lambda w, h: coin("plain_gold", w, h),  # was a Nuka-Cola cap
    # The global node map window is never opened by OWB 5.1.13 or this overlay.
    "interface/gui/big_map_bg.dds": lambda w, h: placeholder(),
}

FLAGS = {"gfx/flags/OEV.tga": (82, 52), "gfx/flags/medium/OEV.tga": (41, 26), "gfx/flags/small/OEV.tga": (10, 7)}

# Fallout raider barks used only by raider events that no Runeterra country can fire.
DROPPED_SOUND_EFFECTS = {"BRK_infantry_positive_combat"}
DROPPED_EVENT_SOUNDS = ("BRK_infantry_positive_combat", "fx_explosion_mine_bottlecap_01", "wild_wasteland")

VENDOR = ("Runeterran Merchant Consortium", "the Runeterran Merchant Consortium", "Consortium")

RULES = {
    "RULE_CAPS_SYSTEM_TOGGLE": "Treasury and Trade Economy",
    "RULE_CAPS_SYSTEM_TOGGLE_ENABLED": "Enabled",
    "RULE_CAPS_SYSTEM_TOGGLE_ENABLED_DESC": "Realms keep a treasury in their own currency, pay their armies, run trade centres and buy from the merchant organizations.",
    "RULE_CAPS_SYSTEM_TOGGLE_DISABLED": "Disabled",
    "RULE_CAPS_SYSTEM_TOGGLE_DISABLED_DESC": "No treasury, currencies, trade centres or merchant markets. Improves performance.",
    "RULE_ORG_COOLDOWN_REMINDER": "Merchant Cooldown Reminder",
    "RULE_ORG_COOLDOWN_REMINDER_ENABLED": "Enabled",
    "RULE_ORG_COOLDOWN_REMINDER_ENABLED_DESC": "Notify the player when a merchant organization is ready to trade again.",
    "RULE_ORG_COOLDOWN_REMINDER_DISABLED": "Disabled",
    "RULE_ORG_COOLDOWN_REMINDER_DISABLED_DESC": "No reminder when merchant cooldowns end.",
    "RULE_MISC_OWB_WILD_WASTELAND": "Bandle City Whimsy",
    "RULE_MISC_OWB_WILD_WASTELAND_ENABLED": "Enabled",
    "RULE_MISC_OWB_WILD_WASTELAND_ENABLED_DESC": "Allows absurd yordle-flavoured events, including the Bandle Buttons currency.",
    "RULE_MISC_OWB_WILD_WASTELAND_DISABLED": "Disabled",
    "RULE_MISC_OWB_WILD_WASTELAND_DISABLED_DESC": "No yordle mischief.",
    "RULE_GROUP_MISC": "Miscellaneous",
}

N = "\\n"
TEXT = {
    # Ledger and modifiers
    "CAPS_TOOLTIP_delayed": "Click to view the §YTreasury Ledger§!",
    "evo_income_source_1_1": "Treasury Mint",
    "evo_caps_ledger_title": "Treasury Ledger",
    "evo_ledger_progress_bar_tt_delayed": "The treasury is accounted every 3 months.",
    "caps_income_modifier": "Treasury Income",
    "caps_expense_modifier": "Treasury Expenses",
    "caps_flat_income_modifier": "Passive Income",
    "caps_base_income_5": "Base Treasury Income",
    "caps_economy_modifier_1": "Debug Treasury Income Modifier",
    "caps_military_wages_tt": None,  # handled by the word pass
    "caps_gift_subject_tt": "Grant economic support of §R15§!k per quarter to §Y[FROM.GetName]§!",
    "continuous_increase_caps_income": "Boost the Treasury",
    "caps_enable_help_hints_tt": "Enables §GHelp Tooltips§! for all treasury windows",
    "DECISION_INCOME_HINT_TT": "§CIncome§!§g is created from trade centres and from the '§!§CPassive Income§!§g' modifier. Income from trade centres is increased or decreased by the '§!§CTreasury Income§!§g' modifier, but '§!§CPassive Income§!§g' is not. §!",
    "RULE_CAPS_DEBUG_TOGGLE": "Treasury Data Logger",
    "RULE_CAPS_DEBUG_TOGGLE_ENABLED_DESC": "Log all treasury data into game.log for tracking purposes." + N + "Will reduce performance slightly.",
    "fallout_caps_income_map_mode": "Treasury Income",
    "MAPMODE_FALLOUT_CAPS_INCOME_MAP_MODE_DESCRIPTION": "Shows how much treasury income each country has.",
    "TRADE_NODE_NAME_HINT_TT": "§gEconomic nodes are collections of states with above-average commerce for their region. Each node has a central state and member states; developing either raises the node's level and income.§!",
    "TRADE_ROUTE_BUTTON_MAX_COUNTRY_TOOLTIP": "Must have fewer routes in the country than its limit [GetTradeCountryLimitCalculation]",
    "CAPS_SEND_GIFT_TITLE": "Send a Treasury Gift",
    "CAPS_SEND_GIFT_ACTION_DESC": "Send coin to another realm. Generosity buys goodwill, and sometimes loyalty.",
    "caps_market_tt": "Merchant Market",
    "chem_runner_open_tt": "Zaunite Chem Market",
    "chem_jet": "Purchase Shimmer",
    "chem_buffout": "Purchase Brawler's Tonic",
    "chem_psycho": "Purchase Rage Draught",
    # Wage laws and ideas
    "mothballed_divisions_desc": "The budget decides most of a realm's choices. Roads, foreign trade and bribes to keep bandits away all compete with the army for coin. Placing some divisions in reserve frees money for everything else.",
    "standard_military_desc": "Soldiers join for many reasons: loyalty, glory, brotherhood or plain bloodlust. The most common reason is also the most sensible: pay.",
    "lifetime_pension_desc": "Veterans have always struggled to return to ordinary life once their service ends, and too many end up on the streets. A pension for every soldier who signs on makes service far more attractive.",
    "mutant_wages_law": "Mutation Pools",
    "brotherhood_wages_law": "Centralized Stockpiles",
    "brotherhood_wages_law_desc": "Our warriors serve a sacred cause and are not paid in coin. The order supplies their every need from central stockpiles instead.",
    "caps_supermutant_idea": "Iron Circles",
    "caps_raise_wasteland_intelligence_budget": "Raise Intelligence Budget",
    "caps_recycling_subsidy": "Repurpose Spent Hextech Cores",
    "caps_unlock_recycling_decisions": "Unlocks Decision: §YRepurpose Spent Hextech Cores§!",
    "caps_send_caravan": "Send Caravan To §Y[From.GetName]§!",
    # Retired short currency labels (GetCapType now uses the currency names)
    "ncrdollar": "Golden Hexes", "cesdenarius": "Noxian Marks", "genericcap": "Mixed Coinage",
    "peso": "Securi", "canadiandollar": "Demacian Crowns", "usdollar": "Ionian Provincial Coin",
    "driedcacaobean": "Freljordian Barter", "computerchip": "Bound Souls", "bawlsguarana": "Bandle Buttons",
    "canadiandollar_desc": "Demacian silver crowns, struck under royal warrant.",
    "usdollar_desc": "Each Ionian province keeps its own measure of worth.",
    "driedcacaobean_desc": "Furs, iron, salt and livestock traded between Freljord holds.",
    "computerchip_desc": "The Black Mist values souls, not gold.",
    "bawlsguarana_desc": "Bright buttons that yordles insist are worth more than gold.",
    "accept_ncrdollar": "Piltovan Ties", "accept_denarius": "Noxian Ties", "accept_texdollar": "Zaunite Ties",
    # Tutorial
    "tutorial_caps.1.t": "§cTreasury Tutorial§!",
    "tutorial_caps.1.d": "Every realm in Runeterra keeps a treasury in its own coin, from Piltover's Golden Hexes to the Securi of Shurima. Coin pays armies, funds decisions, buys equipment from merchant organizations and flows along trade routes between the great trade centres." + N + N + "This tutorial is §RHIGHLY§! recommended for a first playthrough, along with the help tooltips offered at its end.",
    "tutorial_caps.1.c": "The game is running slowly!",
    "tutorial_caps.3.d": "Your treasury can be viewed at a glance on the §oTop Bar§!. Hover over it for a breakdown of your §oincome§! and §oexpenses§! and the modifiers applied to both." + N + "The main expense is military upkeep. Troops cost money, and each additional battalion costs more than the last." + N + "The 'Recruit and Deploy' menu estimates the cost of the troops in your training queue. Militia and other rudimentary units cost less per battalion than regular infantry." + N + "Your troops currently cost: §R[PrecalculateCapsExpenes]§! [GetCapType]." + N + "In times of strife or plenty, some realms can adjust their §oArmy Wages§!, raising or lowering army costs and strength. Army wages are an economic law with a 140-day timeout between changes.",
    "tutorial_caps.2.d": "§oIncome§! has two main sources. Minor realms earn most of their coin from §oPassive Income§!, granted by economic laws, focuses and decisions. You currently earn [?modifier@caps_flat_income_modifier|=+1] from passive income. The second source is §oEconomic Nodes§!, covered later in this tutorial." + N + N + "Every 92 days, expenses are subtracted from income and the treasury fills or empties. When net income is negative and the treasury is empty, your realm may suffer economic instability.",
    "tutorial_caps.4.t": "Centres of Trade",
    "tutorial_caps.6.t": "Roads and Routes",
    "tutorial_caps.6.d": "A realm with nodes should put its economic power to work. Each trade node can send §oTrade Routes§! to another node. The number of routes depends on node level, focuses, decisions and events. Routes follow pre-defined §oLinks§! through favourable terrain. A route is started from the state node view and requires:" + N + N + "   -No current route from the §oSource§! node" + N + "   -Fewer routes than the §oCountry Trade Route Limit§!" + N + "   -40 Political Power" + N + "   -No recent change along the same link" + N + N + "A route sends part of a node's development income to the receiving node, with a bonus for each incoming route, and a smaller share flows back to the source. Routes last indefinitely but cannot be changed for 120 days, and war disrupts them.",
    "tutorial_caps.7.t": "Reading the Ledger",
    "tutorial_caps.7.d": "The treasury ledger and the trade-node views break down where your coin comes from." + N + N + "The ledger sums development income, trade income and total income from all controlled nodes, lists the nodes you own, and shows every route to and from them." + N + N + "Selecting a node shows its income at a glance, its links in green and its routes in orange, and any alternate ways to send trade routes.",
    "tutorial_caps.8.d": "Merchant §oOrganizations§! across Runeterra trade equipment and favours. They set up shop in trade nodes, and when a route leaves a node where an organization is established, it may expand along it." + N + N + "The market is opened from the top bar. Buying and selling raises an organization's §oOpinion§! of your realm, and higher opinion means better prices." + N + N + "Opinion also buys favours. Most contracts need a minimum opinion, and some also spend opinion earned by trading with the organization directly." + N + N + "Each organization has its own speciality, so it may be wise to court them all." + N + N + "(Note: after §oBuying§! from or §oSelling§! to an organization, you cannot trade with it again for §R40 Days§!.)",
    "tutorial_caps.9.d": "This tutorial covered the basics of the treasury. Help tooltips are available for every major treasury window and can be toggled at any time." + N + N + "Would you like to enable them now?",
    "tutorial_caps.performance.d": "If the game is running slowly, the treasury economy can be switched off with the §YTreasury and Trade Economy§! game rule when starting a new game. This removes currencies, trade centres and merchant markets, and reduces the work done each month.",
    # Bankruptcy
    "bankrupt_events.3.b": "Maybe the chem-barons can spare some Shimmer...",
    "bankrupt_3_b_tt": "Chem-Baron Opinion: -50",
    # Flavor events
    "caps_molerat_damage_modifier": "Sump Rat Damage",
    "caps_flavor_events.1.d": "A merchant recently pitched us a brilliant idea: strap small message boxes to poros and let them carry letters across the realm. No more couriers, and poros work for snacks." + N + N + "The one thing nobody anticipated is that poros eat whatever they carry. Too bad we already paid for the whole herd.",
    "caps_flavor_events.1.b": "We can't afford this! Ask Treasurer Brennick for a small loan...",
    "caps_flavor_events.2.d": "A great hailstorm has struck our lands. Chunks of ice the size of a war-boar fell onto fields, roads, homes and a statue of our founder." + N + N + "The people are asking for relief for their pain, their losses and their newfound fear of the sky. What can we spare?",
    "caps_flavor_events.3.t": "Rats!",
    "caps_flavor_events.3.d": "Giant rats have infested the cellars of [mole_rat_damage_state.GetName]! Nobody knows how they nested undetected, but at least six people have been partly eaten." + N + N + "Only one man has died so far, Treasurer Brennick. Despite his profession, his death has caused an outcry, and people are leaving.",
    "caps_flavor_events.3.a": "Where are the rat-catchers when you need them?",
    "caps_flavor_events.4.d": "A trade caravan carrying goods between towns near [raided_state.GetName] has been ambushed. The brigands took the pack beasts and slaughtered everyone with them." + N + N + "Guards are reluctant to escort more caravans and merchants fear for their goods. A pursuit may steady their nerves, though the blood has already dried.",
    "caps_flavor_events.5.d": "A detachment of our militia found the hideout where the brigands were planning their next attack and took them after a short skirmish." + N + N + "Several brave soldiers fell, among them their sergeant, Brennick. Faith in our protection is restored, and the hideout held enough coin to raise a Brennick-sized golden statue.",
    "caps_flavor_events.8.d": "Nobody on the council quite understands what an investment fund is, or whether such a thing even exists. Against the advice of our esteemed treasurer Brennick, this one has done wonders for the wealth of our realm.",
    "caps_flavor_events.9.t": "Chem-Candle Shop",
    "caps_flavor_events.9.d": "On the outskirts of [business_boon_state.GetName], a family shop has made quite a splash selling Zaunite chem-candles scented with crushed sea-urchin spines." + N + N + "Some say they smell of raspberry with a hint of bergamot. Others detect only faint notes of DOOM. Either way, business is booming." + N + N + "Better still, the owners pay their taxes. We should buy a few; some of our advisors could use the calm, especially Brennick.",
    "caps_good_business_modifier": "Chem-Candle Business",
    "caps_flavor_events.10.d": "Under our rule, [THIS.GetName] has prospered. We have built towns, roads, communities and dreams. Walking through [business_boon_state.GetName] today, one of our advisors remarked that it has become a beacon for the whole region. It isn't perfect, but its flaws only give character to this jewel in our crown.",
    "caps_flavor_events.11.d": "A wandering yordle who goes only by 'T.' has arrived, claiming to come from a land none of our maps show. He looked deeply offended when we guessed Bandle City." + N + N + "Whatever his origins, he brings a secret: the finest homemade sauce recipe anyone here has ever tasted, and he is happy to share it. Our cooks have spread it across the realm, and travellers now make pilgrimages from distant lands just for a taste.",
    "caps_swiss_tomatos_idea": "Yordle Sauce",
    "caps_flavor_events.16.d": "A wandering yordle who goes only by 'T.' has arrived, claiming to come from a land none of our maps show. He looked deeply offended when we guessed Bandle City." + N + N + "Whatever his origins, he brings a secret: the finest homemade meatloaf recipe anyone here has ever tasted, and he is happy to share it. Our cooks have spread it across the realm, and travellers now make pilgrimages from distant lands just for a taste.",
    "caps_flavor_events.17.d": "A wandering yordle called 'T.' has arrived. We swear we have met him before, but he insists we never have, and nobody can quite remember." + N + N + "He brings the finest burger recipe anyone here has ever tasted, and he wants to share it. Our cooks have spread it across the realm, and travellers now make pilgrimages from distant lands just for a taste.",
    "caps_flavor_events.18.t": "The Forgotten Creamery",
    "caps_flavor_events.18.d": "While searching old ruins in §Y[215.GetName]§!, our scouts found a sealed cellar that the region was once famous for. After days of digging they uncovered it: wheels of perfectly aged cheese, untouched for generations, along with the creamery's secret recipe." + N + "With a revived cheese trade, our armies will have stronger bones and happier hearts.",
    "caps_mozzerella_idea": "Revived Cheesemaking",
    "caps_flavor_events.12.t": "The Lost Mint",
    "caps_flavor_events.12.d": "Our scouts have stumbled upon something magnificent: an ancient mint buried beneath the sand, its strongrooms still full of struck coin. We could cart it home and spend it on definitely-not-ale. Or we could seal the place and bring the roof down on it before the market drowns in old money. Your choice, [THIS.GetLeader].",
    "caps_pre_war_stash_idea": "Ancient Hoard Inflation",
    "caps_flavor_events.13.d": "A new profession has appeared in our towns. People calling themselves 'land brokers' keep buying and selling shacks for no apparent reason." + N + N + "It has caused some instability, but it is an easy way to part peasants from their [GetCapType].",
    "caps_flavor_events.14.d": "Dipping our toes into the shack trade has lured some sharks. Far too many shacks were built, more than anyone could ever sell to the candle makers." + N + N + "Now all these luxury shacks are losing value. Perhaps we could have prevented this if we had acted earlier...",
    "caps_flavor_events.15.t": "Sand Skitter Plague",
    "caps_flavor_events.15.d": "A new pest has appeared: the §RSpatula-Tongued Sand Skitter§!, which is decimating the pack beasts our caravans depend on." + N + N + "There seems to be no easy way to stop it, but we must not lose hope.",
    "caps_brahmin_plague": "Sand Skitter §RPlague§!",
    "leafy_footed_mantis": N + "§gThe Spatula-Tongued Sand Skitter is a new breed of desert pest, perhaps touched by the Void. It preys on pack beasts, and every beast it weakens slows the caravans that carry our trade.§!",
    "caps_flavor_events.19.t": "Our Master of Coin",
    "caps_flavor_events.19.d": "Economics is not a popular subject at court. Building a market and currency system from the ground up challenges even the finest number-crunchers. Our master of coin, however, has a keen eye and remarkable fiscal acumen, and has turned a tidy profit for the realm.",
    "caps_flavor_events.20.t": "Button Fever",
    "caps_flavor_events.20.d": "A band of yordles has arrived from Bandle City insisting that buttons are the only honest currency. Bright buttons, shiny buttons, buttons with four holes and buttons with two." + N + N + "Somehow the idea has caught on. Merchants hoard them, soldiers trade them, and the council has started counting the treasury in buttons. Nobody can say exactly why a button is worth anything, but everyone agrees that it is.",
    "caps_flavor_events.20.a": "Long live the button!",
    # Organizations
    "energy_runner_family_vaults": "§Y[GetEnergyRunnerName]'§!: Clan Strongrooms",
    "motorized_runner_hola_girls": "§Y[GetMotorizedRunnerName]§!: Hired Outriders",
    "motorized_runner_anti_muffler": "§Y[GetMotorizedRunnerName]§!: Chem-Engine Tuning",
    "motorized_runner_fuzzy_dice": "§Y[GetMotorizedRunnerName]§!: Lucky Charms",
    "motorized_runner_door_shotguns": "§Y[GetMotorizedRunnerName]§!: Mounted Scatterguns",
    "melee_runner_hunt_mirelurks": "§Y[GetMeleeRunnerName]§!: How to Hunt Sea Monsters",
    "melee_runner_faee_cocktail": "§Y[GetMeleeRunnerName]§!: Grog Barrels",
    "melee_runner_half_bar": "§Y[GetMeleeRunnerName]§!: Hardtack Rations",
    "caps_organization_events.12.d": "[GetOrganizationNameEvent] cannot afford to repay their loan. They seem stable for now, but we are unlikely to see our coin again.",
    "caps_organization_events.2.d": "The heads of [GetOrganizationNameEvent] have asked us to sponsor an expedition into a ruin nearby. They believe it holds a trove of ancient Shuriman or hextech devices that could help them develop new equipment.",
    "caps_organization_events.21.d": "Our expedition found not only fragments of ancient devices but one that still works. [GetOrganizationNameEvent] is delighted and offers a favour of our choosing in return.",
    "caps_organization_events.22.d": "When our men descended into the ruin scouted by [GetOrganizationNameEvent], most of them never came back. A survivor reports that the old guardians of the place woke the moment they crossed the threshold.",
    "caps_organization_events.151.t": "The Relic Brokers",
    "caps_organization_events.151.d": "A curious group has been undermining our expeditions near certain ruins, appearing out of thin air. Several parties report being smoked out, tied up and blindfolded, then left with a polite note inviting us to work with them instead.",
    "organization_5_setup_idea": "Relic Broker Allies",
    "caps_organization_events.152.d": "It has been weeks since we last heard from the Relic Brokers. Our scout left a message at the drop marked on their note. Days later a reply arrived describing what they want from us and what they offer in return.",
    "follower_runner_name_tt": "The Menders' Guild",
    "followers_runner_equip_1": "Basic Guild Weaponry", "followers_runner_equip_2": "Slashing Guild Weaponry",
    "followers_runner_equip_3": "Heavy Guild Weaponry", "followers_runner_equip_4": "Powered Guild Weaponry",
    "organization_floor_modifier_6": "Menders' Opinion",
    "org_gun_runners_name": "Ferros Armaments", "org_gente_arms_name": "Bilgewater Gunwrights",
    "org_hawkmoon_name": "Noxian Arsenal", "org_taa_name": "Zaunite Gunsmiths",
    "org_chop_shop_name": "Sump Haulage", "org_nas_garages_name": "Nashramae Caravanserai",
    "org_battleford_motorshop_name": "Frostguard Sledworks", "org_lone_star_caravans_name": "Sun Road Caravans",
    "org_van_graffs_name": "Clan Medarda Hextech", "org_lady_lasers_name": "Piltover Lens Guild",
    "org_warden_remnants_name": "Icathian Remnants", "org_induction_name": "Zaunite Induction Works",
    "org_butcher_petes_name": "Slaughter Docks Outfitters", "org_velasquez_choppers_name": "Bel'zhun Bladeworks",
    "org_middlemark_surplus_name": "Demacian Surplus", "org_bayou_name": "Freljord Forgehall",
    "org_vancouver_mavens_name": "The Relic Brokers", "org_xiuhcoatl_name": "Ixaocan Artificers",
    "org_yorkton_arms_name": "Targonian Smiths", "org_pit_armaments_name": "Hextech Vanguard Works",
    "node_events.2.d": None,  # word pass removes the one Fallout term
    # Market item labels (the host's imported research keeps its own equipment names)
    "gun_runner_equip_1": "Improvised Firearms", "gun_runner_equip_6": "Squad Repeater",
    "gun_runner_equip_7": "Light Repeater",
    "energy_runner_equip_1": "Hextech Musket", "energy_runner_equip_2": "Hextech Rifles",
    "energy_runner_equip_3": "Advanced Hextech Rifles", "energy_runner_equip_4": "Hextech Carbine",
    "energy_runner_equip_5": "Hextech Gatling Gun",
    "TRADE_NODE_MAP_CONNECTION_ACTIVE_TT": "Trade route to §Y[This.GetName]§! from §Y[?node_map_selector.GetName]§! generates [?temp_trade_from_target|1=+] [GetCapCurrencyType] in §Y[?ROOT.node_map_selector.GetName]§!",
}

# Applied to remaining localisation text outside tokens, after TEXT.
WORDS = [
    (r"\bBottle ?[Cc]aps\b", "Coin"), (r"\bbottle ?caps?\b", "coin"),
    (r"\bCaps\b", "Treasury"), (r"\bcaps\b", "coin"), (r"\bCap\b", "Coin"),
    (r"\bwasteland\b", "realm"), (r"\bWasteland\b", "Realm"), (r"\bthe wastes\b", "the realm"),
    (r"\bHub\b", "capital"), (r"\bpipboy\b", "decision menu"),
]

FALLOUT = re.compile(
    r"\b(caps?|bottle ?caps?|wastelands?|wastelanders?|NCR|Legion|Great War|pre-?war|vaults?|enclave|"
    r"brotherhood of steel|super ?mutants?|nuka|ghouls?|caesar|mojave|texas|texan|mexic\w*|canad\w*|"
    r"americ\w*|dollars?|denarius|pesos?|psycho|pip-?boy|overseer|deathclaws?|bawls|stimpaks?|synths?|"
    r"minutemen|gun runners|fallout|old world|nuclear|atomic|radiation|rad-?stag|brahmin|mole ?rats?|"
    r"mirelurks?|vegas|reno|followers of the apocalypse|wild wasteland|jet|buffout|mordino)\b", re.I)
# Keys whose values are allowed to keep a match (mechanical names that are not Fallout here).
FALLOUT_ALLOWED = {"brotherhood_wages_law", "standard_military_desc"}
TOKEN = re.compile(r"(\[[^\]]*\]|\$[^$]*\$|£\w+£?|§.|\\n)")


def _replace_words(value):
    parts = TOKEN.split(value)
    for i in range(0, len(parts), 2):
        for pattern, new in WORDS:
            parts[i] = re.sub(pattern, new, parts[i])
    return "".join(parts)


def _plain(value):
    return "".join(TOKEN.split(value)[0::2])


def _sprite_blocks(text):
    for match in re.finditer(r"spriteType\s*=\s*\{", text, re.I):
        depth, i = 0, match.end() - 1
        while True:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
            if depth == 0:
                break
        yield match.start(), i, text[match.start():i]


def _size(raw, default=(64, 64)):
    import io
    from PIL import Image
    try:
        return Image.open(io.BytesIO(raw)).size
    except Exception:  # BC7 and other formats Pillow cannot read
        return default


def _currency_textures(outputs):
    """Map each currency idea to its display, text-icon and idea-picture textures."""
    sprites = {}
    for relative in [k for k in outputs if k.endswith(".gfx")]:
        for _, _, block in _sprite_blocks(outputs[relative].decode("utf-8-sig")):
            name = re.search(r'name\s*=\s*"([^"]+)"', block)
            texture = re.search(r'(?i)texturefile\s*=\s*"([^"]+)"', block)
            if name and texture:
                sprites[name[1]] = texture[1]
    loc = {}
    for relative in [k for k in outputs if k.startswith("localisation/") and k.endswith(".yml")]:
        loc.update(re.findall(r'(?m)^\s*([\w.\-]+):\d*\s*"(.*)"', outputs[relative].decode("utf-8-sig")))
    selectors = outputs[SELECTORS].decode("utf-8-sig")
    branches = re.findall(r'(?s)\n\ttext = \{(.*?)\n\t\}', selectors)
    ideas = outputs[IDEAS].decode("utf-8-sig")
    found = {}
    for currency in CURRENCIES:
        keys = {re.search(r'localization_key = "(capdisplay\w*)"', b)[1] for b in branches
                if re.search(rf"\bhas_idea = {currency.ident}\b", re.sub(r"#.*", "", b))
                and re.search(r'localization_key = "capdisplay', b)}
        if currency.slot == DEFAULT_SLOT and not keys:  # the default is the unconditional fallback branch
            keys = {re.search(r'localization_key = "(capdisplay\w*)"', b)[1] for b in branches
                    if "has_idea" not in re.sub(r"#.*", "", b) and re.search(r'localization_key = "capdisplay', b)}
        display = [k for k in keys if not k.endswith("txt")]
        text = [k for k in keys if k.endswith("txt")]
        picture = re.search(rf"(?s)\b{currency.ident} = \{{\s*picture = (\w+)", ideas)
        if len(display) != 1 or len(text) != 1 or not picture:
            raise ValueError(f"Cannot resolve the art of {currency.ident}: {sorted(keys)}")
        found[currency.ident] = (sprites[loc[display[0]]], sprites["GFX_" + loc[text[0]].lstrip("£")],
                                 sprites.get("GFX_idea_" + picture[1]))  # hidden ideas may lack a picture
    return found


def apply_theme(outputs, layers):
    """Rewrite text, art and audio in place; return a summary for the build report."""
    summary = {"text": 0, "worded": 0, "remapped": 0, "redrawn": 0, "removed": []}
    for relative in [k for k in outputs if k.startswith("localisation/") and k.endswith(".yml")]:
        lines = outputs[relative].decode("utf-8-sig").splitlines()
        for n, line in enumerate(lines):
            match = re.match(r'(\s*)([\w.\-]+):(\d*)\s*"(.*)"(\s*#.*)?$', line)
            if not match:
                continue
            key, value = match[2], match[4]
            if relative.endswith("owb_economy_vendor_l_english.yml") and key.startswith("OEV_"):
                value = VENDOR[2] if key.endswith("_ADJ") else VENDOR[1] if key.endswith("_DEF") else VENDOR[0]
                summary["text"] += 1
            elif TEXT.get(key):
                value = TEXT[key]
                summary["text"] += 1
            new = _replace_words(value)
            summary["worded"] += new != value
            lines[n] = f'{match[1]}{key}:{match[3] or 0} "{new}"'
        outputs[relative] = ("\n".join(lines) + "\n").encode("utf-8-sig")
    outputs["localisation/english/azir_owb_economy_runeterra_rules_l_english.yml"] = (
        "l_english:\n" + "".join(f' {k}:0 "{v}"\n' for k, v in RULES.items())).encode("utf-8-sig")

    def vanilla(path):
        return any((Path(layer) / path).is_file() for layer in layers)

    remove = set()
    for old, new in VANILLA_TEXTURES.items():
        if not vanilla(new):
            raise ValueError(f"Vanilla replacement texture is missing: {new}")
        remove.add(ART + old)
    for relative in [k for k in outputs if k.endswith(".gfx")]:
        text = outputs[relative].decode("utf-8-sig")
        for old, new in VANILLA_TEXTURES.items():
            text, count = re.subn(r'(?i)(texturefile\s*=\s*)"' + re.escape(ART + old) + '"', rf'\1"{new}"', text)
            summary["remapped"] += count
        outputs[relative] = text.encode("utf-8-sig")
    for old, draw in REDRAWN.items():
        key = ART + old
        if key not in outputs:
            raise ValueError(f"Expected OWB art is missing: {key}")
        outputs[key] = dds(draw(*_size(outputs[key])))
        summary["redrawn"] += 1
    drawn = set()
    for ident, textures in _currency_textures(outputs).items():
        for texture in filter(None, textures):
            outputs[texture] = dds(coin(ident, *_size(outputs[texture])))
            drawn.add(texture)
            summary["redrawn"] += 1
    for texture in [k for k in outputs if re.match(ART + r"(interface/icons/bottle_cap|texticons/currency_|"
                                                   r"interface/ideas/gov_idea_)", k) and k not in drawn]:
        outputs[texture] = dds(coin("currency_mixed_coinage", *_size(outputs[texture])))
        summary["redrawn"] += 1
    for key, size in FLAGS.items():
        outputs[key] = tga(vendor_flag(*size))

    # OWB interface art: redraw in place (same size and frame strip) or centre an Azir/vanilla icon.
    frames = {}
    for relative in [k for k in outputs if k.endswith(".gfx")]:
        for _, _, block in _sprite_blocks(outputs[relative].decode("utf-8-sig")):
            texture = re.search(r'(?i)texturefile\s*=\s*"([^"]+)"', block)
            count = re.search(r'(?i)noOfFrames\s*=\s*(\d+)', block)
            if texture:
                frames[texture[1]] = max(frames.get(texture[1], 1), int(count[1]) if count else 1)
    for relative, draw in DRAWN.items():
        key = ART + relative
        if key not in outputs:
            raise ValueError(f"Expected OWB interface art is missing: {key}")
        width, height = _size(outputs[key])
        outputs[key] = dds(draw(width, height, frames.get(key, 1)))
        summary["redrawn"] += 1
    for stem, icon in EQUIPMENT.items():
        key = f"{ART}interface/equipment/generic/{stem}.dds"
        source = next((Path(layer) / icon for layer in reversed(layers) if (Path(layer) / icon).is_file()), None)
        if key not in outputs or source is None:
            raise ValueError(f"Cannot build market picture {key} from {icon}")
        outputs[key] = dds(equipment_picture(source, *_size(outputs[key])))
        summary["redrawn"] += 1

    # The vanilla building strip has 31 frames and puts the naval base on frame 6, not OWB's 4.
    for relative in [k for k in outputs if k.endswith(".gfx")]:
        text = outputs[relative].decode("utf-8-sig")
        new = re.sub(r'(name = "GFX_owb_economy_buildings_strip"\s*texturefile = "[^"]+"\s*noOfFrames = )25',
                     r"\g<1>31", text, flags=re.I)
        if new != text:
            outputs[relative] = new.encode("utf-8-sig")
            summary["building_strip"] = "vanilla, 31 frames"
    node_view = "interface/azir_owb_economy_state_node_view.gui"
    text = outputs[node_view].decode("utf-8-sig")
    text, count = re.subn(r'(frame = )4(\s*pdx_tooltip = "TRADE_NODE_NAVAL_BASE_LEVEL_TT")', r"\g<1>6\2", text)
    if count != 1 or "building_strip" not in summary:
        raise ValueError("Could not move the economy building icons onto the vanilla strip")
    outputs[node_view] = text.encode("utf-8-sig")

    # OWB's bitmap font: use the vanilla font the rest of the ledger already uses.
    for relative in [k for k in outputs if k.endswith(".gui")]:
        text = outputs[relative].decode("utf-8-sig")
        new = re.sub(r'"owb_economy_pipboy_16(?:_green)?"', '"hoi_16mbs"', text)
        if new != text:
            outputs[relative] = new.encode("utf-8-sig")
    for key in [k for k in outputs if "pipboy_16" in k or k.endswith("azir_owb_economy_z_fallout_font.gfx")]:
        outputs.pop(key)
        summary["removed"].append(key)
    for key in sorted(remove):
        if outputs.pop(key, None) is not None:
            summary["removed"].append(key)

    # OWB's water resource does not exist on Runeterra: the sanitation subsidy keeps its building slots only.
    for relative in [k for k in outputs if k.startswith("common/") and k.endswith(".txt")]:
        text = outputs[relative].decode("utf-8-sig")
        new = re.sub(r"\n\s*add_resource\s*=\s*\{\s*type\s*=\s*water\s+amount\s*=\s*\d+\s*\}", "", text)
        if new != text:
            outputs[relative] = new.encode("utf-8-sig")
            summary.setdefault("dropped_water_grants", []).append(relative)

    # Audio: remove the calls that play Fallout jingles, keep only soundeffects something still plays,
    # Node level-ups play vanilla's research_complete soundeffect (categorised by vanilla) instead of OWB's sample.
    for relative in [k for k in outputs if k.endswith((".txt", ".gui"))]:
        text = outputs[relative].decode("utf-8-sig")
        text = text.replace("node_level_up_notification_effect", "research_complete")
        for sound in DROPPED_EVENT_SOUNDS:
            text = re.sub(r'hidden_effect\s*=\s*\{\s*scoped_sound_effect\s*=\s*"' + sound + r'"\s*\}', "", text)
            text = re.sub(r'scoped_sound_effect\s*=\s*"' + sound + '"', "", text)
        outputs[relative] = text.encode("utf-8-sig")
    code = "\n".join(re.sub(r"#[^\n]*", "", raw.decode("utf-8-sig", errors="replace")) for key, raw in outputs.items()
                     if key.endswith((".txt", ".gui")))
    played = set(re.findall(r'\b(?:scoped_sound_effect|show_sound|hide_sound|clicksound|oversound)\s*=\s*"?([\w.-]+)',
                            code))
    asset_key = "sound/azir_owb_economy_soundeffects.asset"
    effects, samples = [], {}
    for item in assignments(outputs[asset_key].decode("utf-8-sig")):
        name = re.search(r'\bname\s*=\s*"?([\w.-]+)', item.value)[1]
        if item.key == "sound":
            samples[name] = item
        elif item.key == "soundeffect" and name in played:
            effects.append((item.key, item.value))
        else:
            summary.setdefault("dropped_sound_effects", []).append(name)
    needed = {sound for _, value in effects for sound in re.findall(r'\bsound\s*=\s*"?([\w.-]+)', value)}
    kept = [(item.key, item.value) for name, item in samples.items() if name in needed]
    for name, item in samples.items():
        if name not in needed:
            for file in re.findall(r'\bfile\s*=\s*"([^"]+)"', item.value):
                key = file if file.startswith("sound/") else "sound/" + file
                if outputs.pop(key, None) is not None:
                    summary["removed"].append(key)
    for key in [k for k in outputs if k.startswith("sound/raider/")]:
        outputs.pop(key)
        summary["removed"].append(key)
    outputs[asset_key] = ("\n\n".join(f"{key} = {value}" for key, value in kept + effects) + "\n").encode("utf-8")
    return summary


def check_theme(outputs, layers, source=None):
    """Raise if Fallout text or audio, an unresolved texture or copied OWB art remains."""
    resources = set()
    for layer in layers:
        for path in (Path(layer) / "common" / "resources").glob("*.txt"):
            resources |= set(re.findall(r"(?m)^\s+([a-z_]+) = \{", path.read_text("utf-8-sig", errors="replace")))
    for relative in [key for key in outputs if key.startswith("common/") and key.endswith(".txt")]:
        code = re.sub(r"#[^\n]*", "", outputs[relative].decode("utf-8-sig", errors="replace"))
        unknown = {kind for kind in re.findall(r"add_resource\s*=\s*\{\s*type\s*=\s*(\w+)", code) if kind not in resources}
        if resources and unknown:
            raise ValueError(f"{relative} grants resources no layer defines: {sorted(unknown)}")
    for relative in [key for key in outputs if key.endswith(".gfx")]:
        # The engine ignores (and logs) any sprite outside the file's top-level container.
        text = re.sub(r"#[^\n]*", "", outputs[relative].decode("utf-8-sig", errors="replace"))
        depth, top = 0, []
        for token in re.finditer(r"[{}]|[\w.\-]+", text):
            if token[0] == "{":
                depth += 1
            elif token[0] == "}":
                depth -= 1
            elif depth == 0 and text[token.end():].lstrip().startswith("="):
                top.append(token[0])
        stray = [key for key in top if key.lower() not in ("spritetypes", "objecttypes", "bitmapfonts", "fonts")]
        if depth or stray:
            raise ValueError(f"{relative} has entries outside its container: {stray or 'unbalanced braces'}")
    if source is not None:
        copies = [key for key in outputs if key.startswith("gfx/") and "/owb_economy/" in key
                  and (Path(source) / "gfx" / key.split("/owb_economy/", 1)[1]).is_file()
                  and (Path(source) / "gfx" / key.split("/owb_economy/", 1)[1]).read_bytes() == outputs[key]]
        if copies:
            raise ValueError("OWB art is still shipped:\n" + "\n".join(sorted(copies)))
    if re.search(r"owb_economy_pipboy_16|fonts/pipboy", "\n".join(raw.decode("utf-8-sig", errors="replace") for key, raw in outputs.items()
                                     if key.endswith((".gui", ".gfx")))):
        raise ValueError("The OWB bitmap font is still referenced")
    leaks = []
    for relative, raw in outputs.items():
        if not (relative.startswith("localisation/") and relative.endswith(".yml")):
            continue
        for line in raw.decode("utf-8-sig").splitlines():
            match = re.match(r'\s*([\w.\-]+):\d*\s*"(.*)"', line)
            if match and match[1] not in FALLOUT_ALLOWED and (hit := FALLOUT.search(_plain(match[2]))):
                leaks.append(f"{relative}: {match[1]} ({hit[0]})")
    if leaks:
        raise ValueError("Fallout text remains:\n" + "\n".join(leaks))
    for relative, raw in outputs.items():
        if relative.endswith(".yml") and re.search("Â[£§]|Ã.", raw.decode("utf-8-sig")):
            raise ValueError(f"Double-encoded text in {relative}")
    for relative, raw in outputs.items():
        if not relative.endswith(".gfx"):
            continue
        for path in re.findall(r'(?i)\btexturefile[12]?\s*=\s*"([^"]+)"', raw.decode("utf-8-sig")):
            path = re.sub(r"/+", "/", path.replace("\\", "/"))
            if path not in outputs and not any((Path(layer) / path).is_file() for layer in layers):
                raise ValueError(f"{relative} points at a missing texture: {path}")
    script = "\n".join(raw.decode("utf-8-sig", errors="replace") for key, raw in outputs.items()
                       if key.endswith((".txt", ".asset")))
    for sound in DROPPED_EVENT_SOUNDS:
        if re.search(r'scoped_sound_effect\s*=\s*"' + sound, script):
            raise ValueError(f"Fallout sound effect still played: {sound}")
    if any(key.startswith("sound/") and key.endswith((".wav", ".ogg")) for key in outputs):
        raise ValueError("OWB audio is still shipped: " + ", ".join(k for k in outputs if k.endswith((".wav", ".ogg"))))
    return len(leaks)
