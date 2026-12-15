from pathlib import Path
import csv,html
folder=Path('E:/Downloads/League Universe/Audio Quotes/Blitzcrank/Wiki Audio')
rows=list(csv.DictReader((folder/'index.csv').open(encoding='utf-8-sig')))
active={x.stem for x in Path('sound/rt_machinery').glob('Blitzcrank*.wav')}
page=['''<!doctype html><meta charset="utf-8"><title>Blitzcrank audio</title>
<style>body{background:#121c24;color:#eef6fa;font:16px system-ui;max-width:980px;margin:auto;padding:2rem}header{position:sticky;top:0;background:#121c24;padding:1rem 0;border-bottom:1px solid #547783}a,span{color:#ffc666}input{padding:.75rem;width:64%;border-radius:8px}article{display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid #324753;padding:.6rem 0;gap:12px}audio{width:300px;height:36px}small{color:#9edfd4}article[hidden]{display:none}</style>
<h1>Blitzcrank audio</h1><a href="https://wiki.leagueoflegends.com/en-us/Blitzcrank/Audio">League of Legends Wiki</a>
<header><input type="search" placeholder="Search skin or action" id="query"> <label><input style="width:auto" id="used" type="checkbox"> Installed only</label> <span id="count"></span></header>''']
for row in rows:
 p=Path(row['path']);title=p.stem.removeprefix('Blitzcrank_').replace('_',' ')
 badge='<small>Installed</small>' if p.stem in active else ''
 page.append(f'<article><div><a href="{html.escape(row["url"])}">{html.escape(title)}</a> {badge}</div><audio controls preload="none" src="{p.as_uri()}"></audio></article>')
page.append('''<script>const rows=[...document.querySelectorAll('article')];function show(){let n=0;for(let r of rows){r.hidden=!r.innerText.toLowerCase().includes(query.value.toLowerCase())||(used.checked&&!r.querySelector('small'));if(!r.hidden)n++}count.innerText=n+' / '+rows.length}query.oninput=used.onchange=show;show();document.addEventListener('play',e=>{for(let a of document.querySelectorAll('audio'))if(a!==e.target)a.pause()},true)</script>''')
(folder/'Browse.html').write_text('\n'.join(page),encoding='utf-8')
print(len(rows),len(active))
