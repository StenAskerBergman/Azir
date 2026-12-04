"""Install the source text icons referenced by imported research tooltips."""
import re
from pathlib import Path

from import_owb_tech_levels import SOURCE, named_block


def build_research_tooltip_icons(outputs):
    source = (SOURCE / 'interface/z_fallout_texticons.gfx').read_text('utf-8-sig')
    bindings = []
    for key, target in (
        ('GFX_hard_attack_texticon', 'GFX_hard_attack_texticon'),
        ('GFX_movement_texticon', 'GFX_movement_texticon'),
        # The source localized token literally includes GFX_.
        ('GFX_cell_usage_texticon', 'GFX_GFX_cell_usage_texticon'),
    ):
        sprite = named_block(source, 'spriteType', key)
        texture = re.search(r'\btexturefile\s*=\s*"([^"]+)"', sprite, re.I)[1]
        asset = SOURCE / texture
        if not asset.is_file():
            raise ValueError(f'Missing source research text icon {asset}')
        dest = 'gfx/interface/owb_baseline/texticons/' + Path(texture).name
        data = asset.read_bytes()
        if dest in outputs and outputs[dest] != data:
            raise ValueError(f'Conflicting text icon asset {dest}')
        outputs[dest] = data
        sprite = sprite.replace('"' + texture + '"', '"' + dest + '"')
        bindings.append(sprite)
        if target != key:
            bindings.append(sprite.replace('"' + key + '"', '"' + target + '"'))
    outputs['interface/owb_research_tooltip_icons.gfx'] = (
        'spriteTypes = {\n' + '\n'.join(bindings) + '\n}\n').encode()
