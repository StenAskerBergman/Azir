-- Quarior's replacement 00_defines.lua predates these engine defaults.
-- Keep any values already supplied by an updated dependency.
local ai = NDefines.NAI
if ai.DIVISION_TEMPLATE_DIRECT_MATCH == nil then
    ai.DIVISION_TEMPLATE_DIRECT_MATCH = true
end
if ai.DIVISION_TEMPLATE_XP_COST_FACTOR == nil then
    ai.DIVISION_TEMPLATE_XP_COST_FACTOR = 0.5
end
if ai.MAX_AIR_WINGS_RELEASED_PER_UPDATE == nil then
    ai.MAX_AIR_WINGS_RELEASED_PER_UPDATE = 1
end
if ai.AIR_WING_UNDERSTRENGTH_RATIO_FOR_REQUESTS == nil then
    ai.AIR_WING_UNDERSTRENGTH_RATIO_FOR_REQUESTS = 0.7
end
if ai.FUEL_CONSUMPTION_MULT_REGULAR_FUEL_MODE_HIGH == nil then
    ai.FUEL_CONSUMPTION_MULT_REGULAR_FUEL_MODE_HIGH = 1.5
end
if ai.FUEL_RATIO_FOR_REGULAR_FUEL_MODE_MULT == nil then
    ai.FUEL_RATIO_FOR_REGULAR_FUEL_MODE_MULT = 0.4
end
if ai.FUEL_RATIO_FOR_REGULAR_FUEL_MODE_MULT_HIGH == nil then
    ai.FUEL_RATIO_FOR_REGULAR_FUEL_MODE_MULT_HIGH = 0.8
end
