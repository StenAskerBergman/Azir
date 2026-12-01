"""Inventory nonopaque texture alpha in converted model materials.

Nonopaque alpha can be a mask rather than transparency. These rows are review
leads, not proof of a rendering error. Requires Pillow and io_pdx_mesh.
"""
import argparse,csv,sys,types
from pathlib import Path
from check_champion_asset_packages import PACKAGES,ROOT
from PIL import Image

OUT=ROOT/'documentation/Runeterra Character Catalog - material alpha leads.csv'
FIELDS=('package','material_index','shader','texture','pixels','nonopaque_pixels','zero_alpha_pixels','status')

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--parser-dir',type=Path,default=Path(r'E:\Downloads\Azir-HOI4-conversion\io_pdx_mesh'))
 args=p.parse_args()
 if not (args.parser_dir/'pdx_data.py').is_file():p.error('io_pdx_mesh parser not found')
 pkg=types.ModuleType('io_pdx_mesh');pkg.__path__=[str(args.parser_dir)];sys.modules['io_pdx_mesh']=pkg
 from io_pdx_mesh.pdx_data import read_meshfile
 rows=[]
 for prefix in PACKAGES:
  folder=ROOT/'gfx/models/units'/prefix.lower()
  root=read_meshfile(str(folder/(prefix+'.mesh')))
  for i,mat in enumerate(root.iter('material')):
   for tex in mat.attrib.get('diff',[]):
    with Image.open(folder/tex) as source:
     im=source.convert('RGBA');h=im.getchannel('A').histogram();n=im.width*im.height
    nonopaque=sum(h[:255])
    rows.append(dict(package=prefix,material_index=i,shader='; '.join(mat.attrib.get('shader',[])),texture=tex,pixels=n,nonopaque_pixels=nonopaque,zero_alpha_pixels=h[0],status='alpha use needs review; not proof of transparency' if nonopaque else 'diffuse alpha fully opaque'))
 with OUT.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
 print(f'{len(rows)} material bindings; {sum(bool(r["nonopaque_pixels"]) for r in rows)} with nonopaque alpha; semantic use unverified')
if __name__=='__main__':main()
