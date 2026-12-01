#!/usr/bin/env python3
"""Install the native 990 regional bookmark alpha into the live Azir checkout.
No external Python packages needed. No history, gameplay or descriptor edits.
"""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

BASE = Path(__file__).resolve().parent
OVERLAY = BASE / 'overlay'
GUI = Path('interface/frontendgamesetupview.gui')
BM = Path('common/bookmarks/990.txt')
BACKUPS = '.azir_region_alpha_backups'
REGIONS = json.loads((BASE / 'regions.json').read_text(encoding='utf-8'))
PREVIEWS = json.loads((BASE / 'country_previews.json').read_text(encoding='utf-8'))
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|#[^\r\n]*|[{}=]|[^\s{}=#"]+')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unquote(s):
    return s.strip('"')


class Script:
    def __init__(self, source):
        self.source = source
        self.t = [m for m in TOKEN.finditer(source) if not m.group().startswith('#')]
        self.close = {}
        stack = []
        for i, t in enumerate(self.t):
            if t.group() == '{':
                stack.append(i)
            elif t.group() == '}':
                require(bool(stack), 'Unexpected closing brace')
                self.close[stack.pop()] = i
        require(not stack, 'Unclosed brace')

    def value(self, i):
        return self.t[i].group()

    def text(self, i):
        end = self.close.get(i, i)
        return self.source[self.t[i].start():self.t[end].end()]

    def span(self, i):
        return (self.t[i].start(), self.t[self.close.get(i, i)].end())

    def children(self, block=None):
        start, stop = (0, len(self.t)) if block is None else (block + 1, self.close[block])
        i = start
        while i < stop:
            if i + 2 < stop and self.value(i + 1) == '=':
                val = i + 2
                yield unquote(self.value(i)), val
                i = self.close.get(val, val) + 1
            else:
                i = self.close.get(i, i) + 1

    def child(self, block, key, required=True):
        matches = [v for k, v in self.children(block) if k.lower() == key.lower()]
        require(len(matches) <= 1, f'Duplicate field {key}')
        if required:
            require(len(matches) == 1, f'Missing field {key}')
        return matches[0] if matches else None

    def named(self, block, typ, name):
        found = []
        for k, v in self.children(block):
            if k.lower() == typ.lower() and v in self.close:
                n = self.child(v, 'name', False)
                if n is not None and unquote(self.value(n)) == name:
                    found.append(v)
        require(len(found) == 1, f'Expected one {typ} named {name}; found {len(found)}')
        return found[0]


def block_field(raw, key, new):
    p = Script(raw)
    require(p.value(0) == '{', 'Expected a block')
    i = p.child(0, key, False)
    if i is None:
        at = p.t[p.close[0]].start()
        return raw[:at] + '\n\t\t\t' + key + ' = ' + new + '\n\t\t' + raw[at:]
    a, b = p.span(i)
    return raw[:a] + new + raw[b:]


def patch_fields(raw, fields):
    for key, new in fields.items():
        raw = block_field(raw, key, new)
    return raw


def patch_named(raw, typ, name, fields=None, fn=None):
    p = Script(raw)
    i = p.named(0, typ, name)
    a, b = p.span(i)
    old = raw[a:b]
    return raw[:a] + (fn(old) if fn else patch_fields(old, fields)) + raw[b:]


def patch_gui(source):
    p = Script(source)
    root = p.child(None, 'guiTypes')
    ent = p.named(root, 'containerWindowType', 'bookmark_entry')
    scen = p.named(root, 'containerWindowType', 'gamesetup_scenario_window')
    p.named(root, 'containerWindowType', 'gamesetup_interesting_countries_window')
    card = patch_fields(p.text(ent), {'size':'{ width = 188 height = 164 }'})
    card = patch_named(card, 'background', 'background', {'quadTextureSprite':'"GFX_azir_region_alpha_card_frame"'})
    card = patch_named(card, 'iconType', 'icon', {'spriteType':'"GFX_azir_region_alpha_freljord"', 'position':'{ x = 10 y = 8 }'})
    card = patch_named(card, 'instantTextBoxType', 'date', {'position':'{ x = 6 y = 138 }', 'font':'"hoi_16mbs"', 'maxWidth':'176', 'maxHeight':'21'})
    window = patch_fields(p.text(scen), {'size':'{ width = 1225 height = 717 }'})
    window = patch_named(window, 'background', 'single_player_date_bg', {'quadTextureSprite':'"GFX_azir_region_alpha_panel"'})
    window = patch_named(window, 'instantTextBoxType', 'title', {'position':'{ x = 30 y = 14 }','text':'"AZIR_REGION_ALPHA_TITLE"','maxWidth':'1165','maxHeight':'30'})
    def bookmarks(raw):
        raw = patch_fields(raw, {'position':'{ x = 35 y = 55 }','size':'{ width = 1158 height = 342 }'})
        return patch_named(raw, 'gridboxType', 'bookmarks_grid', {
            'position':'{ x = 0 y = 0 }','size':'{ width = 1158 height = 342 }',
            'slotsize':'{ width = 193 height = 171 }','add_horizontal':'yes',
            'max_slots_horizontal':'6','max_slots_vertical':'2','format':'"UPPER_LEFT"'})
    window = patch_named(window, 'containerWindowType', 'bookmarks', fn=bookmarks)
    window = patch_named(window, 'instantTextBoxType', 'history_title', {'position':'{ x = 30 y = 405 }','text':'"AZIR_REGION_ALPHA_OVERVIEW"','maxWidth':'1165','maxHeight':'25'})
    window = patch_named(window, 'instantTextBoxType', 'bookmark_title', {'position':'{ x = 45 y = 432 }','maxWidth':'1135','maxHeight':'28'})
    window = patch_named(window, 'instantTextBoxType', 'bookmark_desc', {'position':'{ x = 45 y = 463 }','maxWidth':'1125','maxHeight':'183','scrollbarType':'standardtext_slider'})
    window = patch_named(window, 'buttonType', 'select_button', {'buttonText':'"AZIR_REGION_ALPHA_SELECT"'})
    # Keep hard-coded widget names, Back, Esc, Return and all other windows untouched.
    edits = [(p.span(ent), card), (p.span(scen), window)]
    out = source
    for (a, b), value in sorted(edits, reverse=True):
        out = out[:a] + value + out[b:]
    q = Script(out)
    nr = q.child(None, 'guiTypes')
    old_country = p.text(p.named(root, 'containerWindowType', 'gamesetup_interesting_countries_window'))
    new_country = q.text(q.named(nr, 'containerWindowType', 'gamesetup_interesting_countries_window'))
    require(old_country == new_country, 'Existing country selector changed unexpectedly')
    return out


def read(path):
    try:
        return path.read_text(encoding='utf-8-sig')
    except UnicodeDecodeError:
        return path.read_text(encoding='cp1252')


def encode_like(text, original):
    if b'\r\n' in original and original.count(b'\r\n') == original.count(b'\n'):
        text = text.replace('\n', '\r\n')
    return text.encode('utf-8-sig' if original.startswith(b'\xef\xbb\xbf') else 'utf-8')


def token_signature(raw):
    return tuple(m.group() for m in TOKEN.finditer(raw) if not m.group().startswith('#'))


def existing_bookmark_data(source):
    p = Script(source)
    root = p.child(None, 'bookmarks')
    books = [v for k,v in p.children(root) if k == 'bookmark']
    require(books, 'No bookmarks in 990.txt')
    entries = {}
    effects = set()
    effect_raw = None
    default_tags = []
    for b in books:
        date = p.child(b, 'date')
        require(p.value(date) == '990.1.1.12', 'Unexpected start date; no automatic rewrite')
        e = p.child(b, 'effect')
        raw = p.text(e)
        effects.add(token_signature(raw))
        effect_raw = raw
        d = p.child(b, 'default', False)
        if d is not None and p.value(d) == 'yes':
            default_tags.append(unquote(p.value(p.child(b, 'default_country'))))
        for k, v in p.children(b):
            if re.fullmatch(r'[A-Z0-9]{3}|---', k):
                raw = p.text(v)
                if k in entries:
                    require(token_signature(entries[k]) == token_signature(raw), f'Conflicting country previews for {k}')
                else:
                    entries[k] = raw
    require(len(effects) == 1, 'Existing bookmarks have different world effects; no automatic rewrite')
    require(len(default_tags) == 1, 'Expected exactly one existing default bookmark')
    require(default_tags[0] in entries, 'Original default country is not an existing entry')
    return entries, effect_raw, default_tags[0]


def register_tags(layers):
    result = {}
    for layer in layers:
        for path in sorted((layer/'common/country_tags').glob('*.txt')):
            p = Script(read(path))
            for k, v in p.children():
                if re.fullmatch(r'[A-Z0-9]{3}', k):
                    result[k] = (layer, unquote(p.value(v)))
    return result


def history_path(tag, layers):
    for layer in reversed(layers):
        folder = layer/'history/countries'
        if not folder.is_dir():
            continue
        matches = [p for p in folder.glob('*.txt') if re.match(r'^'+re.escape(tag)+r'(?:[\s_-]|\.txt$)',p.name,re.I)]
        if matches:
            require(len(matches) == 1, f'Ambiguous history for {tag}: {matches}')
            return matches[0]
        # Quarior replaces country history. Do not silently use older history if missing.
        desc = layer/'descriptor.mod'
        if desc.is_file() and re.search(r'replace_path\s*=\s*"history/countries"',read(desc)):
            break
    raise ValueError(f'No effective country history found for {tag}; check Runeterra/Quarior paths')


def ideology_at_start(path):
    p = Script(read(path))
    choices = []
    def party(block, date):
        for k, v in p.children(block):
            if k == 'set_politics' and v in p.close:
                n = p.child(v, 'ruling_party', False)
                if n is not None:
                    choices.append((date,unquote(p.value(n))))
    party(None,(0,0,0,0))
    for k,v in p.children():
        if re.fullmatch(r'\d+\.\d+\.\d+(?:\.\d+)?',k) and v in p.close:
            date = tuple(map(int,k.split('.')))
            date += (0,)*(4-len(date))
            if date <= (990,1,1,12):
                party(v,date)
    require(choices, f'No starting ruling_party in {path}')
    choices.sort(key=lambda x:x[0])
    ideology = choices[-1][1]
    require(re.fullmatch(r'[A-Za-z0-9_]+',ideology),f'Invalid ideology {ideology} in {path}')
    return ideology


def build_bookmarks(source,layers):
    existing, effect, old_default = existing_bookmark_data(source)
    tags = register_tags(layers)
    config_tags = [t for r in REGIONS for t in r['tags']]
    require(len(config_tags)==len(set(config_tags)), 'Duplicate regional country assignment')
    unmapped=set(existing)-set(config_tags)-{'---'}
    require(not unmapped, f'Existing country previews not mapped: {sorted(unmapped)}. Add them to regions.json rather than losing local work.')
    missing=set(config_tags)-set(tags)
    require(not missing, f'Unregistered tags in local layers: {sorted(missing)}')
    other = existing.get('---','{ history = "AZIR_REGION_ALPHA_OTHER" }')
    blocks=[]
    added={}
    for r in REGIONS:
        rid=r['id']; members=r['tags']; default = old_default in members
        default_country=old_default if default else members[0]
        lines=['\tbookmark = {',f'\t\tname = "AZIR_REGION_ALPHA_{rid.upper()}_NAME"',f'\t\tdesc = "AZIR_REGION_ALPHA_{rid.upper()}_DESC"','\t\tdate = 990.1.1.12',f'\t\tpicture = "GFX_azir_region_alpha_{rid}"',f'\t\tdefault_country = "{default_country}"',f'\t\tdefault = {"yes" if default else "no"}','\t\teffect = '+effect,'']
        for tag in members:
            minor=tag in r.get('minor_tags',[])
            if tag in existing:
                raw=block_field(existing[tag],'minor','yes' if minor else 'no')
            else:
                require(tag in PREVIEWS, f'No preview description for {tag}')
                ideology=ideology_at_start(history_path(tag,layers))
                added[tag]=ideology
                raw='{\n\t\t\tminor = '+('yes' if minor else 'no')+'\n\t\t\thistory = "AZIR_REGION_ALPHA_'+tag+'_HISTORY"\n\t\t\tideology = '+ideology+'\n\t\t}'
            lines.extend([f'\t\t"{tag}" = '+raw,''])
        lines.extend(['\t\t"---" = '+other,'\t}'])
        blocks.append('\n'.join(lines))
    output='bookmarks = {\n'+ '\n\n'.join(blocks)+'\n}\n'
    # Validate exactly one default, matching dates and identical effect tokens.
    validated, new_effect, new_default=existing_bookmark_data(output)
    require(set(validated)==set(config_tags)|{'---'},'Regional roster mismatch')
    require(token_signature(new_effect)==token_signature(effect),'World effect changed')
    require(new_default==old_default,'Default country changed')
    return output, added


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_local_bookmark_files(layers):
    # The supplied project already replaces 990.txt across layers. Report other
    # effective files rather than silently deleting or editing them.
    effective={}
    for layer in layers:
        desc=layer/'descriptor.mod'
        if desc.is_file() and re.search(r'replace_path\s*=\s*"common/bookmarks"',read(desc)):
            effective.clear()
        for p in (layer/'common/bookmarks').glob('*.txt'):
            effective[p.name]=p
    unexpected=[]
    for name,p in effective.items():
        if name!='990.txt':
            try:
                s=Script(read(p)); root=s.child(None,'bookmarks',False)
                if root is not None and any(k=='bookmark' for k,v in s.children(root)):
                    unexpected.append(str(p))
            except ValueError:
                unexpected.append(str(p))
    require(not unexpected,'Other effective mod bookmark files found; avoid overflow: '+', '.join(unexpected))


def restore(mod):
    root=mod/BACKUPS
    require(root.is_dir(),'No alpha backup found')
    candidates=sorted(p for p in root.iterdir() if (p/'manifest.json').is_file() and not (p/'restored').exists())
    require(candidates,'No active alpha backup found')
    backup=candidates[-1]
    manifest=json.loads((backup/'manifest.json').read_text(encoding='utf-8'))
    for rel,item in manifest.items():
        dst=mod/rel
        require(dst.is_file() and sha(dst.read_bytes())==item['installed'],f'File changed after alpha install: {rel}. Restore manually from {backup}; no files touched.')
    for rel,item in manifest.items():
        dst=mod/rel
        if item['existed']:
            shutil.copy2(backup/'original'/rel,dst)
        else:
            dst.unlink()
    (backup/'restored').touch()
    print('Restored:',backup)


def main():
    home=Path.home()
    mod_default=home/'Documents/Paradox Interactive/Hearts of Iron IV/mod/Azir'
    workshop=Path('E:/SteamLibrary/steamapps/workshop/content/394360')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--mod',type=Path,default=mod_default)
    ap.add_argument('--runeterra',type=Path,default=workshop/'3032467701')
    ap.add_argument('--quarior',type=Path,default=workshop/'3297129305')
    modes=ap.add_mutually_exclusive_group(required=True)
    modes.add_argument('--apply',action='store_true')
    modes.add_argument('--check',action='store_true')
    modes.add_argument('--restore',action='store_true')
    a=ap.parse_args()
    mod=a.mod.resolve()
    require((mod/'descriptor.mod').is_file(),f'Not a mod root: {mod}')
    if a.restore:
        restore(mod); return
    layers=[a.runeterra.resolve(),a.quarior.resolve(),mod]
    for l in layers:
        require((l/'descriptor.mod').is_file(),f'Missing dependency mod root: {l}')
    require(len(set(layers))==3,'Dependency and Azir roots must be different')
    for rel in (BM,GUI):
        require((mod/rel).is_file(),f'Expected existing Azir file: {rel}')
    require('AZIR_REGION_ALPHA_TITLE' not in read(mod/GUI),'Alpha already installed; restore before reapplying')
    check_local_bookmark_files(layers)
    new_bm,added=build_bookmarks(read(mod/BM),layers)
    new_gui=patch_gui(read(mod/GUI))
    changes={BM:encode_like(new_bm,(mod/BM).read_bytes()),GUI:encode_like(new_gui,(mod/GUI).read_bytes())}
    for src in OVERLAY.rglob('*'):
        if src.is_file():
            rel=src.relative_to(OVERLAY)
            require(not (mod/rel).exists(),f'Alpha asset path already exists: {rel}')
            changes[rel]=src.read_bytes()
    print(f'Validated {len(REGIONS)} regional bookmarks; new previews: {added}')
    print(f'{len(changes)} files to install. Existing country selection window unchanged.')
    if a.check:
        print('CHECK PASSED. No files written.'); return
    backup=mod/BACKUPS/dt.datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    backup.mkdir(parents=True)
    manifest={}
    for rel,data in changes.items():
        dest=mod/rel
        existed=dest.is_file()
        manifest[rel.as_posix()]={'existed':existed,'installed':sha(data)}
        if existed:
            old=backup/'original'/rel
            old.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(dest,old)
    written=[]
    try:
        for rel,data in changes.items():
            dest=mod/rel
            dest.parent.mkdir(parents=True,exist_ok=True)
            written.append(rel)
            tmp=dest.with_name(dest.name+'.azir_region_alpha_tmp')
            require(not tmp.exists(),f'Temporary path already exists: {tmp}')
            tmp.write_bytes(data)
            tmp.replace(dest)
        (backup/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    except BaseException:
        for rel in reversed(written):
            dest=mod/rel
            if manifest[rel.as_posix()]['existed']:
                shutil.copy2(backup/'original'/rel,dest)
            elif dest.is_file():
                dest.unlink()
        raise
    print('INSTALLED. Backup:',backup)
    print('Launch existing Azir playset; New Game -> region -> Select Region -> country.')
    print('Native game testing is still required. Use restore.cmd to revert.')


if __name__=='__main__':
    try:
        main()
    except (ValueError,OSError) as exc:
        print('ERROR:',exc,file=sys.stderr)
        sys.exit(1)
