"""Read-only local raid regression. Interpret the policy conditions and settlement
branches, with explicit stand-ins for engine geography, stocks and random draws.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return re.sub(r"#.*", "", (ROOT / path).read_text(encoding="utf-8-sig"))


def blocks(text):
    tokens = iter(re.findall(r"[{}=<>]|[^\s{}=<>]+", text))

    def parse(nested=False):
        result = []
        for key in tokens:
            if key == "}":
                assert nested
                return result
            op, value = next(tokens), next(tokens)
            assert op in ("=", ">", "<")
            result.append((key, parse(True) if value == "{" else value))
        assert not nested
        return result

    return parse()


def load(folder):
    return dict(blocks(read(f"common/scripted_{folder}/WIN_local_raids.txt")))


rules, effects = load("triggers"), load("effects")
victim = "event_target:WIN_local_victim"


class Raid:
    def __init__(self, limited=True):
        self.flags = {"WIN_policy_raid", "WIN_pledge_restraint"}
        if limited:
            self.flags.add("WIN_raid_limited")
        self.focuses = {"WIN_the_borders_we_choose"}
        self.ideas = {"WIN_pledge_restraint", "WIN_rationing"}
        self.blocked = set()
        self.stock = 500
        self.deficit = 0
        self.pp = -15 if limited else -25
        self.men = self.xp = self.kit = self.loot = self.draw = 0
        self.peace = False

    def test(self, key, value, scope="WIN"):
        if key in rules:
            return self.all(rules[key], scope)
        if key in ("AND", "NOT"):
            return self.all(value, scope) == (key == "AND")
        if key in ("OR", "NOR"):
            return any(self.test(k, v, scope) for k, v in value) == (key == "OR")
        if key in ("WIN", victim):
            return self.all(value, key)
        if key == "has_country_flag":
            return value in self.flags
        if key == "has_completed_focus":
            return value in self.focuses
        if key == "has_idea":
            return value in self.ideas
        if key == "tag":
            return value == ("WIN" if scope == "WIN" else "AVA")
        if key == "FRE_winter_peace_active":
            return self.peace
        if key == "check_variable":
            name, number = value[0]
            return (self.loot if name == "WIN_raid_loot" else self.deficit) > int(number)
        if key == "WIN_raid_has_loot":
            return self.stock >= 25
        if key in ("exists", "has_manpower", "WIN_raid_has_kit", "is_neighbor_of",
                   "any_owned_state", "set_temp_variable", "subtract_from_temp_variable"):
            return key not in self.blocked
        if key in ("has_capitulated", "is_subject_of", "is_in_faction_with", "is_subject",
                   "has_war_with", "has_truce_with", "has_non_aggression_pact_with",
                   "has_military_access_to"):
            return (key in self.blocked) == (value != "no")
        raise AssertionError(key)

    def all(self, body, scope):
        return all(self.test(k, v, scope) for k, v in body)

    def run(self, body, scope="WIN"):
        taken = False
        for key, value in body:
            if key in effects:
                self.run(effects[key], scope)
            elif key in ("if", "else_if", "else"):
                if key == "if":
                    taken = False
                if not taken and (key == "else" or self.all(dict(value)["limit"], scope)):
                    self.run(value, scope)
                    taken = True
            elif key == "random_list":
                assert [k for k, v in value] == ["55", "30", "15"]
                self.run(value[self.draw][1], scope)
            elif key == victim:
                self.run(value, victim)
            elif key == "set_country_flag":
                self.flags.add(value if isinstance(value, str) else dict(value)["flag"])
            elif key == "clr_country_flag":
                self.flags.discard(value)
            elif key == "add_ideas":
                self.ideas.add(value)
            elif key == "remove_ideas":
                self.ideas.discard(value)
            elif key == "add_timed_idea":
                assert dict(value) == {"idea": "WIN_broken_word", "days": "180"}
                self.ideas.add("WIN_broken_word")
            elif key == "add_manpower":
                self.men += int(value)
            elif key == "add_political_power":
                self.pp += int(value)
            elif key == "army_experience":
                self.xp += int(value)
            elif key == "WIN_raid_commit_kit":
                self.kit -= 100
            elif key == "WIN_raid_return_kit":
                self.kit += 100
            elif key.startswith("WIN_raid_take_loot_"):
                assert scope == victim
                self.loot = min(self.stock, int(key.split("_")[-1]))
                self.stock -= self.loot
            else:
                assert key in ("limit", "country_event", "activate_mission", "modifier",
                               "add_opinion_modifier", "add_stability", "set_variable"), key


events = read("events/WIN_local_raids.txt")
dispatch = dict(next(v for k, v in blocks(events) if k == "country_event"
                     and dict(v)["id"] == "WIN_local.3"))["immediate"]
depart = effects["WIN_depart_local_raid"]
for limited in (False, True):
    for moved in (False, True):
        for draw, (cap, losses, xp) in enumerate([(300, 25, 5), (150, 75, 3), (0, 150, 2)]):
            r = Raid(limited)
            r.draw = draw
            r.run(depart)
            assert r.men == (-250 if limited else -500) and r.kit == -100
            assert not r.test("WIN_raid_idle", "yes")
            if moved:
                r.flags.add("WIN_raid_evacuated")
            r.run(dispatch)
            r.run(dispatch)  # stale delivery
            r.run(effects["WIN_review_restraint"])
            assert r.loot == cap // (2 if limited else 1) // (2 if moved else 1)
            assert (r.men, r.kit, r.xp) == (-losses, 0, xp)
            assert ("WIN_restraint_broken" in r.flags) == (not limited)
            assert r.pp == (-25 if not limited else 35 if cap else -15)
            assert not r.test("WIN_raid_can_prepare", "yes")

for reason in ("peace", "sufficient", "stock", "has_truce_with", "has_war_with", "is_subject_of",
               "has_non_aggression_pact_with", "is_in_faction_with", "has_military_access_to",
               "is_neighbor_of", "any_owned_state", "exists"):
    r = Raid()
    r.run(depart)
    if reason == "peace":
        r.peace = True
    elif reason == "sufficient":
        r.ideas.clear()
    elif reason == "stock":
        r.stock = 24
    else:
        r.blocked.add(reason)
    r.run(dispatch)
    assert (r.kit, r.men, r.loot, r.pp, r.xp) == (0, 0, 0, 0, 0), reason

r = Raid()
r.ideas.clear()
r.flags.update(["WIN_hunt_failed", "WIN_hunt_prepared"])
r.deficit = 249
assert not r.test("WIN_survival_need", "yes")
r.deficit = 250
assert r.test("WIN_survival_need", "yes")
r.flags.discard("WIN_policy_raid")
r.flags.add("WIN_policy_defend")
r.run(effects["WIN_review_restraint"])
assert "WIN_promise_kept" in r.ideas
r.run(effects["WIN_break_restraint"])
r.run(effects["WIN_review_restraint"])
assert "WIN_broken_word" in r.ideas and "WIN_promise_kept" not in r.ideas

loc = read("localisation/english/WIN_local_raids_l_english.yml")
for key in re.findall(r"(?:name|title|desc|text) = (WIN_local\.\d+\.\w+)", events):
    assert loc.count(" " + key + ":") == 1, key
decisions = read("common/decisions/FRE_freljord_decisions.txt")
assert decisions.count("FROM = { save_event_target_as = WIN_local_victim }") == 2
assert "WIN_raid_recovering days = 120" in read("common/scripted_effects/WIN_local_raids.txt")
assert "clr_country_flag = WIN_raid_warned" in read("common/scripted_effects/FRE_winter_peace.txt")
print("PASS local raid script simulation: 12 outcomes, 12 recalls, cooldown, stock, shortage and broken word")
