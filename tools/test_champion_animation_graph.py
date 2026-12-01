"""Check that duplicate converted-animation registrations are not hidden."""
from check_champion_asset_packages import ROOT, animation_graph_errors


def main():
    prefix = 'XER_renekton'
    entity = (ROOT / 'gfx/entities/xer_renekton_champion.asset').read_text(encoding='utf-8-sig')
    mesh = (ROOT / 'gfx/entities/xer_renekton_champion.gfx').read_text(encoding='utf-8-sig')
    animation = (ROOT / 'gfx/models/units/xer_renekton/xer_renekton_animations.asset').read_text(encoding='utf-8-sig')
    if animation_graph_errors(prefix, entity, mesh, animation):
        raise SystemExit('Baseline Renekton animation graph failed')
    wrong_mesh = mesh.replace('XER_renekton.mesh', 'wrong.mesh', 1)
    if not any('gfx mesh file' in error for error in animation_graph_errors(prefix, entity, wrong_mesh, animation)):
        raise SystemExit('Wrong graphics mesh file fixture was not rejected')
    fixtures = (
        ('state', entity.replace('state = { name = "idle"',
                                 'state = { name = "idle" animation = "wrong" }\n    state = { name = "idle"', 1), mesh, animation),
        ('mesh animation ID', entity, mesh.replace('animation = { id = "idle"',
                                                   'animation = { id = "idle" type = "wrong" }\n        animation = { id = "idle"', 1), animation),
        ('animation name', entity, mesh, 'animation = { name = "XER_renekton_idle_animation" file = "wrong.anim" }\n' + animation),
    )
    for label, entity_case, mesh_case, animation_case in fixtures:
        errors = animation_graph_errors(prefix, entity_case, mesh_case, animation_case)
        if not any('duplicate ' + label in error for error in errors):
            raise SystemExit(f'Duplicate {label} fixture was not rejected')
    print('Wrong graphics mesh and conflicting duplicate animation graph fixtures rejected.')


if __name__ == '__main__':
    main()
