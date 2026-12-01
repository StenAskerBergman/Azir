"""Compare the local Mage Rebellion focus overlay with its dependency source."""
from pathlib import Path
from validate_hoi4_mod import load_localization

ROOT = Path(__file__).resolve().parents[1]
BASE = Path('E:/SteamLibrary/steamapps/workshop/content/394360/3297129305/common/national_focus/MRE.txt')
LOCAL = ROOT / 'common/national_focus/MRE.txt'
BEFORE = b'custom_effect_tooltip = available_military_high_command\r\n\t\t\t\tcustom_effect_tooltip = "Wisteria"'
AFTER = b'custom_effect_tooltip = DEM_wisteria_unavailable_tt'


def main():
    original = BASE.read_bytes()
    if original.count(BEFORE) != 1:
        raise SystemExit('Dependency Wisteria feedback changed; review the overlay')
    if LOCAL.read_bytes() != original.replace(BEFORE, AFTER, 1):
        raise SystemExit('Mage Rebellion overlay differs beyond the Wisteria feedback change')
    keys, _ = load_localization(ROOT)
    if 'DEM_wisteria_unavailable_tt' not in keys:
        raise SystemExit('Wisteria unavailable feedback localization missing')
    print('Mage Rebellion focus overlay matches dependency except targeted Wisteria feedback; native behavior unverified.')


if __name__ == '__main__':
    main()
