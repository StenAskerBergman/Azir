"""Offline structural and installer round-trip test; not native HOI4 validation."""
import tempfile
from pathlib import Path
import subprocess, sys, re, json, struct
from install import Script, REGIONS, PREVIEWS, BASE, GUI, BM, patch_gui, existing_bookmark_data, token_signature

# Minimal fixture based on inspected Azir frontend widget names and dimensions.
# Full local GUI is patched by the installer, not replaced by this fixture.
GUI_SOURCE='''guiTypes = {
 containerWindowType = { name = "proxy_window" position = { x=0 y=0 } size = { width=1 height=1 } }
 containerWindowType = {
   name = "bookmark_entry"
   position = { x=0 y=0 }
   size = { width=232 height=211 }
   clipping = no
   fade_time = 500
   fade_type = linear
   background = { name = "background" quadTextureSprite = "GFX_bookmark_entry_bg" clicksound = click_checkbox }
   iconType = { name = "icon" spriteType = "GFX_select_date_1936" position = { x=27 y=28 } alwaystransparent = yes }
   instantTextBoxType = { name = "date" position = { x=22 y=147 } font = "hoi_20b" borderSize = {x=0 y=0} text = "FE_BOOKMARK_DATE" maxWidth=185 maxHeight=20 fixedsize=yes format=centre }
 }
 containerWindowType = { name = "gamesetup_scenario_window" size = { width=579 height=512 } clipping=yes orientation=center origo=center moveable=yes
   instantTextBoxType = { name = "title" position={x=120 y=14} textureFile="" font="hoi_20b" text="FE_SELECT_SCENARIO" maxWidth=340 maxHeight=30 format=center }
   background = { name = "single_player_date_bg" quadTextureSprite = "GFX_select_date_bg" }
   containerWindowType = { name = "bookmarks" position={x=43 y=55} size={width=-10 height=120}
     gridboxType = { name="bookmarks_grid" position={x=130 y=0} size={width=100%% height=100%%} slotsize={width=100000 height=0} add_horizontal=yes max_slots_vertical=1 format="UPPER_LEFT" }
   }
   instantTextBoxType = { name="history_title" position={x=110 y=274} font="hoi_20b" text="BM_HISTORY_TITLE" maxWidth=340 maxHeight=30 format=centre }
   instantTextBoxType = { name="bookmark_title" position={x=25 y=305} font="hoi4_typewriter22" maxWidth=340 maxHeight=30 format=left }
   instantTextBoxType = { name="bookmark_desc" position={x=25 y=330} font="hoi4_typewriter16" maxWidth=540 maxHeight=30 format=left }
   ButtonType = { name="back_button" position={x=30 y=-57} quadTextureSprite="GFX_button_221x34" buttonText="BACK" shortcut="ESCAPE" }
   ButtonType = { name="select_button" position={x=-252 y=-57} quadTextureSprite="GFX_button_221x34" buttonText="FE_SELECT_SCENARIO" shortcut="RETURN" }
 }
 containerWindowType = { name="gamesetup_interesting_countries_window" size={width=1225 height=717} ButtonType={name="back_button" shortcut="ESCAPE"} ButtonType={name="select_button" shortcut="RETURN"} }
 containerWindowType = { name="gamesetup_country_details" size={width=1200 height=800} }
}
'''
ORIGINAL={'DEM':'royalist','NOX':'oligarchy','SHU':'absolutists','NAZ':'chiefdom','XER':'mages','TAR':'theocracy','AUR':'royalist','VOI':'desolation','FRO':'theocracy','URS':'theocracy','AVA':'chiefdom','WIN':'chiefdom','SHK':'fascism'}
entries='\n'.join(f'"{tag}" = {{ history = "{tag}_990_DESC" ideology = {ideology} {"minor = yes" if tag in ("AUR","VOI","FRO","URS","AVA","WIN","SHK") else ""} ideas = {{ }} {"focuses = { SHU_sundisc_has_risen }" if tag=="SHU" else ""} }}' for tag,ideology in ORIGINAL.items())+'\n"---" = { history = "OTHER_990_DESC" }'
BM_SOURCE='bookmarks = {\n'+'\n'.join('bookmark = { name="990_BOOKMARK_NAME" desc="990_BOOKMARK_DESC" date=990.1.1.12 picture="GFX_990_bookmark" default_country="SHU" default='+yes+' effect={ randomize_weather = 22345 # obligatory\n }\n'+entries+'\n}' for yes in ('yes','no'))+'\n}'

def put(root,rel,txt):
    p=root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(txt,encoding='utf-8');return p

def run(*args,expected=0):
    r=subprocess.run([sys.executable,str(BASE/'install.py'),*map(str,args)],capture_output=True,text=True)
    assert r.returncode==expected,(r.stdout,r.stderr)
    print(r.stdout.strip())
    if r.stderr:print(r.stderr.strip())
    return r

def main():
    with tempfile.TemporaryDirectory() as td:
        t=Path(td);base=t/'base';q=t/'quarior';mod=t/'azir'
        for p in (base,q,mod):put(p,'descriptor.mod','name="fixture"')
        gb=put(mod,GUI,GUI_SOURCE).read_bytes();bb=put(mod,BM,BM_SOURCE).read_bytes()
        alltags=[x for r in REGIONS for x in r['tags']]
        put(q,'common/country_tags/test.txt','\n'.join(f'{tag} = "countries/{tag}.txt"' for tag in alltags))
        for tag in PREVIEWS:
            # Synthetic histories verify extraction; real ideologies are read from user layers.
            put(q,f'history/countries/{tag} - Test.txt','set_politics = { ruling_party = royalist }\n989.1.1 = { set_politics = { ruling_party = oligarchy } }\n991.1.1 = { set_politics = { ruling_party = fascism } }')
        args=['--mod',mod,'--runeterra',base,'--quarior',q]
        run(*args,'--check')
        assert (mod/GUI).read_bytes()==gb and (mod/BM).read_bytes()==bb
        run(*args,'--apply')
        gui=(mod/GUI).read_text();p=Script(gui);root=p.child(None,'guiTypes');w=p.named(root,'containerWindowType','gamesetup_scenario_window');b=p.named(w,'containerWindowType','bookmarks');g=p.named(b,'gridboxType','bookmarks_grid')
        assert p.value(p.child(g,'max_slots_horizontal'))=='6' and p.value(p.child(g,'max_slots_vertical'))=='2'
        for name,shortcut in [('back_button','ESCAPE'),('select_button','RETURN')]:
            v=p.named(w,'buttonType',name);assert p.value(p.child(v,'shortcut'))==f'"{shortcut}"'
        oldp=Script(GUI_SOURCE);oldroot=oldp.child(None,'guiTypes');
        for name in ['gamesetup_interesting_countries_window','gamesetup_country_details','proxy_window']:
            assert p.text(p.named(root,'containerWindowType',name))==oldp.text(oldp.named(oldroot,'containerWindowType',name))
        bm=(mod/BM).read_text();bp=Script(bm);root=bp.child(None,'bookmarks');bookmarks=[v for k,v in bp.children(root) if k=='bookmark'];assert len(bookmarks)==12
        parsed,eff,default=existing_bookmark_data(bm);old,oldeff,olddefault=existing_bookmark_data(BM_SOURCE)
        assert token_signature(eff)==token_signature(oldeff) and default==olddefault=='SHU'
        for tag in PREVIEWS:assert 'ideology = oligarchy' in parsed[tag]
        for tag in ORIGINAL:assert f'ideology = {ORIGINAL[tag]}' in parsed[tag]
        assert 'SHU_sundisc_has_risen' in parsed['SHU']
        for b in bookmarks:
            assert '---' in dict(bp.children(b));assert bp.value(bp.child(b,'date'))=='990.1.1.12'
        gfx=(mod/'interface/azir_region_alpha.gfx').read_text();gp=Script(gfx);loc=(mod/'localisation/english/azir_region_alpha_l_english.yml').read_bytes();assert loc.startswith(b'\xef\xbb\xbf')
        assert len(set(re.findall(rb'^ (\w+):0 ',loc,re.M)))==4+24+len(PREVIEWS)
        for k,v in gp.children(gp.child(None,'spriteTypes')):
            path=mod/gp.value(gp.child(v,'texturefile')).strip('"');data=path.read_bytes();assert data[:4]==b'DDS ';h,w=struct.unpack_from('<II',data,12);assert (w,h) in [(168,124),(564,164),(1225,717)]
        # No accidental overwrite of an already-installed version.
        run(*args,'--apply',expected=1)
        # Restore must not clobber concurrent edits.
        orig_installed=(mod/GUI).read_bytes();(mod/GUI).write_bytes(orig_installed+b'\n# new local change\n')
        run(*args,'--restore',expected=1);assert (mod/GUI).read_bytes().endswith(b'# new local change\n')
        (mod/GUI).write_bytes(orig_installed)
        run(*args,'--restore');assert (mod/GUI).read_bytes()==gb and (mod/BM).read_bytes()==bb
        assert not (mod/'interface/azir_region_alpha.gfx').exists()
        # Dependency error fails before any write.
        (q/'history/countries/IXT - Test.txt').unlink();run(*args,'--apply',expected=1)
        assert (mod/GUI).read_bytes()==gb and (mod/BM).read_bytes()==bb
    print('PASS: 12 bookmarks, shared world effect, original previews, 14 DDS headers, unique loc keys, install/rollback, concurrent-edit guard and missing-history failure.')

if __name__=='__main__':main()
