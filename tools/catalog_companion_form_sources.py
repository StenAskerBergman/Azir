"""Inventory alternate forms and companions overlooked by the top-level GLB scan."""
import csv,json,struct
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ARCHIVE=Path(r'E:\Downloads\League Universe\3D Models + Animations\Champions\Base Forms and Companions')
OUT=ROOT/'documentation/Runeterra Character Catalog - companion and form sources.csv'
FIELDS=('champion_filename','form_or_companion','source_glb','bytes','animations','materials','error','review')

def main():
 rows=[]
 for p in sorted(ARCHIVE.glob('*.glb')):
  champion,sep,form=p.stem.partition(' - ')
  row=dict(champion_filename=champion,form_or_companion=form if sep else '',source_glb=str(p),bytes=p.stat().st_size,animations='',materials='',error='',review='unreviewed source; ownership, appearance and runtime binding unverified')
  try:
   with p.open('rb') as f:
    magic,version,total,length,kind=struct.unpack('<4sIIII',f.read(20))
    if magic!=b'glTF' or version!=2 or kind!=0x4e4f534a:raise ValueError('not GLB v2')
    doc=json.loads(f.read(length).decode('utf-8'))
   row['animations']=len(doc.get('animations',[]));row['materials']=' | '.join(x.get('name','') for x in doc.get('materials',[]))
  except (OSError,ValueError,struct.error,json.JSONDecodeError) as e:row['error']=str(e)
  rows.append(row)
 with OUT.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
 print(f'{len(rows)} companion/form GLBs; {sum(bool(r["error"]) for r in rows)} read errors; names are leads')
if __name__=='__main__':main()
