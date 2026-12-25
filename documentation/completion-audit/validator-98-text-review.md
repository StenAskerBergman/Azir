# Generic shared focus text and reward review

All 48 title/description pairs were compared with their live rewards. Five author-approved English description corrections are implemented. The remaining inherited strings resolve through the base English file. No wording decision remains pending.

## CAS Effort — CAS_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:499>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = CAS_bonus
			bonus = 1.0
			ahead_reduction = 2
			uses = 1
			category = cas_bomber
		}
```

## NAV Effort — NAV_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:564>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = nav_bomber_bonus
			bonus = 1.0
			ahead_reduction = 2
			uses = 1
			category = naval_bomber
		}
```

## Armor Effort — armor_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:218>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = armor_bonus
			bonus = 1.0
			uses = 2
			category = armor
		}
```

## Army Effort — army_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1>).

Source wording/reward comparison complete.

```text
army_experience = 25
		add_doctrine_cost_reduction = {
			name = land_doc_bonus
			cost_reduction = 0.5
			uses = 1
			category = land_doctrine
		}
```

## Aviation Effort — aviation_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:272>).

Source wording/reward comparison complete.

```text
air_experience = 25
		
		if = {
			limit = {
				capital_scope = {
					NOT = {
						free_building_slots = {
							building = air_base
							size > 1
						}
					}
				}
			}
			random_owned_controlled_state = {
				limit = {
					free_building_slots = {
						building = air_base
						size > 1
					}
				}
				add_building_construction = {
					type = air_base
					level = 2
					instant_build = yes
				}
				ROOT = { set_country_flag = aviation_effort_AB }
			}
		}
		if = {
			limit = {
				capital_scope = {
					free_building_slots = {
						building = air_base
						size > 1
					}
				}
			}
			capital_scope = {
				add_building_construction = {
					type = air_base
					level = 2
					instant_build = yes
				}
				ROOT = { set_country_flag = aviation_effort_AB }
			}
		}
		add_doctrine_cost_reduction = {
			name = air_doc_bonus
			cost_reduction = 0.5
			uses = 1
			category = air_doctrine
		}
```

## Aviation Effort II — aviation_effort_2

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:409>).

Source wording/reward comparison complete.

```text
air_experience = 25
		if = {
			limit = {
				capital_scope = {
					OR = {
						NOT = { is_controlled_by = ROOT }
						NOT = {
							free_building_slots = {
								building = air_base
								size > 1
							}
						}
					}
				}
			}
			random_owned_controlled_state = {
				limit = {
					free_building_slots = {
						building = air_base
						size > 1
					}
				}
				add_building_construction = {
					type = air_base
					level = 2
					instant_build = yes
				}
				ROOT = { set_country_flag = aviation_effort_2_AB }
			}
		}
		if = {
			limit = {
				capital_scope = {
					is_controlled_by = ROOT
					free_building_slots = {
						building = air_base
						size > 1
					}
				}
			}
			capital_scope = {
				add_building_construction = {
					type = air_base
					level = 2
					instant_build = yes
				}				
				ROOT = { set_country_flag = aviation_effort_2_AB }
			}
		}
		add_doctrine_cost_reduction = {
			name =  air_doc_bonus
			cost_reduction = 0.5
			uses = 1
			category = air_doctrine
		}
```

## Bomber Focus — bomber_focus

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:384>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = bomber_bonus
			bonus = 1.0
			uses = 2
			category = cat_strategic_bomber
			category = tactical_bomber
		}
```

## Capital Ship Effort — capital_ships_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:926>).

Source wording/reward comparison complete.

```text
navy_experience = 25
		add_tech_bonus = {
			name = capital_ships_bonus
			bonus = 1.0
			ahead_reduction = 2
			uses = 1
			category = bc_tech
			category = bb_tech
			category = cv_tech
		}
```

## Collectivist Ethos — collectivist_ethos

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1784>).

Source wording/reward comparison complete.

```text
add_timed_idea = { idea = collectivist_ethos_focus days = 1095 }
```

## Construction Effort — construction_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1010>).

Source wording/reward comparison complete.

```text
random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = industrial_complex
					size > 0
					include_locked = yes
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = industrial_complex
									size > 0
									include_locked = yes
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_extra_state_shared_building_slots = 1
			add_building_construction = {
				type = industrial_complex
				level = 1
				instant_build = yes
			}
		}
```

## Construction Effort II — construction_effort_2

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1159>).

Source wording/reward comparison complete.

```text
random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = industrial_complex
					size > 0
					include_locked = yes
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = industrial_complex
									size > 0
									include_locked = yes
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_extra_state_shared_building_slots = 1
			add_building_construction = {
				type = industrial_complex
				level = 1
				instant_build = yes
			}
		}
```

## Construction Effort III — construction_effort_3

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1573>).

Source wording/reward comparison complete.

```text
random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = industrial_complex
					size > 1
					include_locked = yes
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = industrial_complex
									size > 1
									include_locked = yes
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_extra_state_shared_building_slots = 2
			add_building_construction = {
				type = industrial_complex
				level = 2
				instant_build = yes
			}
		}
```

## Cruiser Effort — cruiser_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:850>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = cr_bonus
			bonus = 1.0
			ahead_reduction = 2
			uses = 1
			category = ca_tech
		}
```

## Destroyer Effort — destroyer_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:888>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = dd_bonus
			bonus = 1.0
			ahead_reduction = 2
			uses = 1
			category = dd_tech
		}
```

## Deterrence — deterrence

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:3834>).

Source wording/reward comparison complete.

```text
add_ideas = deterrence
```

## Doctrine Effort — doctrine_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:76>).

Author-approved English wording implemented.

Current description — Develop new methods for land warfare and give our officers the experience to put them into practice.

Reward — 25 army XP and one 50% land-doctrine cost reduction.

```text
army_experience = 25
		add_doctrine_cost_reduction = {
			name = land_doc_bonus
			cost_reduction = 0.5
			uses = 1
			category = land_doctrine
		}
```

## Doctrine Effort II — doctrine_effort_2

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:163>).

Author-approved English wording implemented.

Current description — Refine our methods of land warfare through further study and practical experience.

Reward — 25 army XP and one 50% land-doctrine cost reduction.

```text
army_experience = 25
		add_doctrine_cost_reduction = {
			name = land_doc_bonus
			cost_reduction = 0.5
			uses = 1
			category = land_doctrine
		}
```

## Equipment Effort — equipment_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:22>).

Source wording/reward comparison complete.

```text
add_breakthrough_progress = {
			specialization = specialization_land
			value = 0.1
		}
		
		add_tech_bonus = {
			name = infantry_artillery_bonus
			bonus = 1.0
			uses = 1
			category = infantry_weapons
			category = support_fireteam_tech_category
		}
```

## Equipment Effort II — equipment_effort_2

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:100>).

Source wording/reward comparison complete.

```text
add_breakthrough_progress = {
			specialization = specialization_land
			value = 0.1
		}
		
		add_tech_bonus = {
			name = infantry_artillery_bonus
			bonus = 1.0
			uses = 1
			category = infantry_weapons
			category = support_fireteam_tech_category
		}
```

## Equipment Effort III — equipment_effort_3

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:187>).

Source wording/reward comparison complete.

```text
add_breakthrough_progress = {
			specialization = specialization_land
			value = 0.1
		}
		
		add_tech_bonus = {
			name = infantry_artillery_bonus
			ahead_reduction = 2
			uses = 1
			category = infantry_weapons
			category = support_fireteam_tech_category
		}
```

## Extra Research Slot — extra_tech_slot

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1685>).

Source wording/reward comparison complete.

```text
add_research_slot = 1
```

## Extra Research Slot II — extra_tech_slot_2

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1703>).

Source wording/reward comparison complete.

```text
add_research_slot = 1
```

## Fighter Focus — fighter_focus

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:359>).

Author-approved English wording implemented.

Current description — Improve the design and employment of fighter aircraft so our forces can contest the skies.

Reward — Two 100% technology bonuses covering light/heavy fighter categories.

```text
add_tech_bonus = {
			name = fighter_bonus
			bonus = 1.0
			uses = 2
			category = light_fighter
			category = cat_heavy_fighter
		}
```

## Flexible Navy — flexible_navy

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:719>).

Source wording/reward comparison complete.

```text
add_mastery_bonus = {
			name = flexible_navy
			bonus = 0.1
			days = 240
			grand_doctrine = new_convoy_raiding
			track = submarines
		}
		
		add_doctrine_cost_reduction = {
			name = flexible_navy
			cost_reduction = 0.5
			uses = 2
			category = naval_doctrine
		}
```

## Foreign Expeditions — foreign_expeditions

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:3912>).

Source wording/reward comparison complete.

```text
add_ideas = foreign_expeditions_focus
```

## Ideological Fanaticism — ideological_fanaticism

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:3969>).

Source wording/reward comparison complete.

```text
add_ideas = ideological_fanaticism_focus
		set_rule = {
			can_create_factions = yes
		}
		hidden_effect = {
			set_rule = { can_use_kamikaze_pilots = yes }
		}
		custom_effect_tooltip = kamikaze_focus_tooltip
```

## Industrial Effort — industrial_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:966>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = industrial_bonus
			bonus = 1.0
			uses = 1
			category = industry
		}
```

## Infrastructure Effort — infrastructure_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1307>).

Source wording/reward comparison complete.

```text
random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = infrastructure
					size > 0
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = infrastructure
									size > 0
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_building_construction = {
				type = infrastructure
				level = 1
				instant_build = yes
			}
		}
		random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = infrastructure
					size > 1
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = infrastructure
									size > 1
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_building_construction = {
				type = infrastructure
				level = 2
				instant_build = yes
			}
		}
```

## Infrastructure Effort II — infrastructure_effort_2

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1477>).

Source wording/reward comparison complete.

```text
random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = infrastructure
					size > 0
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = infrastructure
									size > 0
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_building_construction = {
				type = infrastructure
				level = 1
				instant_build = yes
			}
		}
		random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = infrastructure
					size > 1
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = infrastructure
									size > 1
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_building_construction = {
				type = infrastructure
				level = 2
				instant_build = yes
			}
		}
```

## Interventionism Focus — interventionism_focus

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:3852>).

Source wording/reward comparison complete.

```text
if = {
			limit = { has_idea = neutrality_idea }
			remove_ideas = neutrality_idea
		}	
		set_rule = { can_send_volunteers = yes }
		add_political_power = 150
```

## Large Navy — large_navy

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:765>).

Source wording/reward comparison complete.

```text
add_mastery_bonus = {
			name = large_navy
			bonus = 0.1
			days = 240
			grand_doctrine = new_fleet_in_being
			track = capital_ships
		}
		add_doctrine_cost_reduction = {
			name = large_navy
			cost_reduction = 0.25
			uses = 2
			category = naval_doctrine
		}
```

## Liberty Ethos — liberty_ethos

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:3024>).

Source wording/reward comparison complete.

```text
add_ideas = liberty_ethos_focus
```

## Mechanization Effort — mechanization_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:131>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = motorized_bonus
			ahead_reduction = 2
			uses = 1
			category = motorized_equipment
		}
		IF = {
			limit = {
				has_tech = motorised_infantry
			}
			add_equipment_to_stockpile = { 
				type = motorized_equipment
				amount = 1
			}
		}
```

## Motorization Effort — motorization_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:53>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = motorized_bonus
			bonus = 1.0
			technology = motorised_infantry
		}
```

## Naval Effort — naval_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:590>).

Author-approved English wording implemented.

Current description — Gain 25 naval experience and, where control and construction space permit, build three dockyards.

Reward — 25 navy XP and conditional construction of three dockyards.

```text
navy_experience = 25
		if = {
			limit = {
				NOT = {
					any_owned_state = {
						dockyard > 0
						free_building_slots = {
							building = dockyard
							size > 2
							include_locked = yes
						}
					}
				}
				any_owned_state = {
					is_coastal = yes
				}
			}
			random_owned_controlled_state = {
				limit = {
					is_coastal = yes
					free_building_slots = {
						building = dockyard
						size > 2
						include_locked = yes
					}
				}
				add_extra_state_shared_building_slots = 3
				add_building_construction = {
					type = dockyard
					level = 3
					instant_build = yes
				}
			}
			set_country_flag = naval_effort_built
		}
		if = {
			limit = {
				NOT = { has_country_flag = naval_effort_built }
				any_owned_state = {
					dockyard > 0
					free_building_slots = {
						building = dockyard
						size > 2
						include_locked = yes
					}
				}
			}
			random_owned_controlled_state = {
				limit = {
					dockyard > 0
					free_building_slots = {
						building = dockyard
						size > 2
						include_locked = yes
					}
				}
				add_extra_state_shared_building_slots = 3
				add_building_construction = {
					type = dockyard
					level = 3
					instant_build = yes
				}
			}
			set_country_flag = naval_effort_built
		}
		if = {
			limit = {
				NOT = { has_country_flag = naval_effort_built }
				NOT = {
					any_owned_state = {
						free_building_slots = {
							building = dockyard
							size > 2
							include_locked = yes
						}
					}
				}
			}
			random_state = {
				limit = {
					controller = { tag = ROOT }
					free_building_slots = {
						building = dockyard
						size > 2
						include_locked = yes
					}
				}
				add_extra_state_shared_building_slots = 3
				add_building_construction = {
					type = dockyard
					level = 3
					instant_build = yes
				}
			}
		}
```

## Neutrality Focus — neutrality_focus

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:3786>).

Source wording/reward comparison complete.

```text
if = {
			limit = { NOT = { has_idea = neutrality_idea } }
			add_ideas = neutrality_idea
		}
		add_political_power = 150
```

## Nuclear Effort — nuclear_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1647>).

Author-approved English wording implemented.

Current description — Advance nuclear research and accumulate knowledge for future breakthroughs.

Reward — 0.75 nuclear breakthrough progress and one-year nuclear ahead reduction.

```text
add_breakthrough_progress = {
			specialization = specialization_nuclear
			value = 0.75
		}
		
		add_tech_bonus = {
			name = nuclear_bonus
			ahead_reduction = 1 
			category = nuclear
		}
```

## Political Effort — political_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1763>).

Source wording/reward comparison complete.

```text
add_political_power = 120
```

## Armament Effort — production_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1085>).

Source wording/reward comparison complete.

```text
random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = arms_factory
					size > 0
					include_locked = yes
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = arms_factory
									size > 0
									include_locked = yes
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_extra_state_shared_building_slots = 1
			add_building_construction = {
				type = arms_factory
				level = 1
				instant_build = yes
			}
		}
```

## Armament Effort II — production_effort_2

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1233>).

Source wording/reward comparison complete.

```text
random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = arms_factory
					size > 0
					include_locked = yes
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = arms_factory
									size > 0
									include_locked = yes
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_extra_state_shared_building_slots = 1
			add_building_construction = {
				type = arms_factory
				level = 1
				instant_build = yes
			}
		}
```

## Armament Effort III — production_effort_3

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1403>).

Source wording/reward comparison complete.

```text
random_owned_controlled_state = {
			limit = {
				free_building_slots = {
					building = arms_factory
					size > 0
					include_locked = yes
				}
				OR = {
					is_in_home_area = yes
					NOT = {
						owner = {
							any_owned_state = {
								free_building_slots = {
									building = arms_factory
									size > 0
									include_locked = yes
								}
								is_in_home_area = yes
							}
						}
					}
				}
			}
			add_extra_state_shared_building_slots = 1
			add_building_construction = {
				type = arms_factory
				level = 1
				instant_build = yes
			}
		}
```

## Rocket Effort — rocket_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:524>).

Source wording/reward comparison complete.

```text
add_breakthrough_progress = {
			specialization = specialization_air
			value = 0.5
		}
		
		add_tech_bonus = {
			name = jet_rocket_bonus
			ahead_reduction = 2
			uses = 1 
			category = rocketry
			category = jet_technology
		}
```

## Secret Weapons — secret_weapons

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:1726>).

Source wording/reward comparison complete.

```text
add_ideas = generic_secret_weapons_ns
```

## Special Forces — special_forces

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:241>).

Source wording/reward comparison complete.

```text
add_ideas = special_forces
		add_tech_bonus = {
			name = special_forces_bonus
			bonus = 1.0
			uses = 1
			technology = paratroopers
			technology = paratroopers2
			technology = marines
			technology = marines2
			technology = tech_mountaineers
			technology = tech_mountaineers2
		}
```

## Submarine Effort — submarine_effort

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:812>).

Source wording/reward comparison complete.

```text
add_tech_bonus = {
			name = ss_bonus
			bonus = 1.0
			ahead_reduction = 2
			uses = 1
			category = ss_tech
		}
```

## Technology Sharing — technology_sharing

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:4003>).

Source wording/reward comparison complete.

```text
if = {
			limit = {
				original_research_slots < 3
			}
			add_research_slot = 1
		}
		if = {
			limit = {
				original_research_slots > 2
			}
			add_tech_bonus = {
				name = electronics_bonus
				bonus = 1.0
				uses = 1
				category = electronics
			}
			add_tech_bonus = {
				name = industrial_bonus
				bonus = 1.0
				uses = 1
				category = industry
			}	
			add_tech_bonus = {
				name = infantry_artillery_bonus 
				bonus = 1.0
				uses = 1
				category = infantry_weapons
				category = support_fireteam_tech_category
			}				
		}
```

## Volunteer Corps — volunteer_corps

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:3894>).

Source wording/reward comparison complete.

```text
add_ideas = volunteer_corps_focus
```

## Why We Fight — why_we_fight

Source [generic-shared_focus.txt](<C:/Users/stena/Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir/common/national_focus/generic-shared_focus.txt:3930>).

Source wording/reward comparison complete.

```text
add_ideas = why_we_fight_focus
		custom_effect_tooltip = why_we_fight_effect
		hidden_effect = {
			if = {
				limit = { NOT = { has_idea = neutrality_idea } }
				set_rule = { can_create_factions = yes }
			}			
		}
```

