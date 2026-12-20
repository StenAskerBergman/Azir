from pathlib import Path
src=Path('documentation/Ionian graphs/build.py').read_text('utf8')
exec(src.split('trees={}')[0])
for f in P('common/national_focus').glob('*.txt'):
 if f.stem.split('_')[0] not in 'DEM MRE NOX targon rt'.split():continue
 s=re.sub('#.*','',f.read_text('utf-8-sig'))
 bs=list(blocks(s,'(?:shared_)?focus'))
 print(f.name,len(bs))
 print(' / '.join(loc.get(val(b,'id'),val(b,'id') or '?') for b in bs if re.search('mutually_exclusive|promote_character|set_politics|create_country_leader',b)))
 for b in bs:
  k=val(b,'id') or ''
  if 'mutually_exclusive' in b or 'rt_' in f.name: print(k,loc.get(k+'_desc','')[:97])
 if 'NOX' in f.name: print(' / '.join(loc.get(val(b,'id'),val(b,'id') or '?') for b in bs))
 for b in bs:
  k=val(b,'id') or ''
  hits=set(re.findall(r'\b(ARB|SKA|NOC|RIJ|KLS|VAR|TGC|TOK|BLH|PLY|FOC|STP|AVA|DEL|WAR|BLZ|STO|HLD|PLT|CRY|XER|NAZ|TRS|UZR|NIO)\b',b))
  if hits: print('H',k,','.join(sorted(hits))[:19],loc.get(k+'_desc','')[:94])
