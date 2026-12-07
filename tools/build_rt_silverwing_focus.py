"""Adapt the two inherited Demacian/Mage Rebellion raptor rewards to Swiftwings."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "DEM_MRE_shared_focus_tree.txt"
SOURCE = Path("E:/SteamLibrary/steamapps/workshop/content/394360/3297129305/common/national_focus") / NAME
TARGET = ROOT / "common/national_focus" / NAME


def build() -> str:
    data = SOURCE.read_text(encoding="utf-8-sig")
    bonding = data.index("\tid = DEM_silverwing_bonding\n")
    stockpile = data.index("\tid = DEM_develop_a_stockpile\n")
    next_focus = data.index("\tid = DEM_develop_an_advantage\n", stockpile)
    bonding_reward = "\t\tair_experience = 25\n"
    assert data[bonding:stockpile].count(bonding_reward) == 1
    data = (data[:bonding] + data[bonding:stockpile].replace(bonding_reward,
            bonding_reward + "\t\tset_technology = { rt_swiftwing_flight = 1 popup = no }\n")
            + data[stockpile:next_focus].replace("type = fighter_equipment_0", "type = rt_swiftwing_1")
            + data[next_focus:])
    assert data.count("type = rt_swiftwing_1") == 1
    return "# Azir: Silverwing Bonding and its stockpile use the Swiftwing Flight model.\n" + data


if __name__ == "__main__":
    TARGET.write_bytes(build().replace("\n", "\r\n").encode("utf-8-sig"))
