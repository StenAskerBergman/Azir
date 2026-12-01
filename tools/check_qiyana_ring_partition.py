"""Check whether Qiyana's current exported body and ring are separable.

This is structural evidence for a possible attached entity; it does not
establish attachment transforms, synchronization or engine behavior.
"""
import sys,types
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LIB=Path('E:/Downloads/Azir-HOI4-conversion/io_pdx_mesh')
m=types.ModuleType('io_pdx_mesh');m.__path__=[str(LIB)];sys.modules['io_pdx_mesh']=m
from io_pdx_mesh.pdx_data import read_meshfile

def main():
 root=read_meshfile(str(ROOT/'gfx/models/units/ixt_qiyana/IXT_qiyana.mesh'))
 bones=list(next(root.iter('skeleton')));byid={x.attrib['ix'][0]:x for x in bones};ring=next(x.attrib['ix'][0] for x in bones if x.tag=='Ring_Blade');members=set()
 for i in byid:
  j=i;seen=set()
  while j is not None and j not in seen:
   if j==ring:members.add(i);break
   seen.add(j);j=byid[j].attrib.get('pa',[None])[0]
 print('ring branch:',', '.join(byid[i].tag for i in sorted(members)))
 for n,part in enumerate(root.iter('mesh')):
  skin=part.find('skin');ix=skin.attrib['ix'];w=skin.attrib['w'];slots=skin.attrib['bones'][0]
  if len(ix)!=len(w) or len(ix)%slots:raise SystemExit('Invalid skin arrays')
  types=[]
  for j in range(0,len(ix),slots):
   active={i in members for i,x in zip(ix[j:j+slots],w[j:j+slots]) if x>1e-7}
   if not active:raise SystemExit('Unweighted vertex')
   types.append('mixed' if len(active)>1 else 'ring' if True in active else 'body')
  triangles=part.attrib['tri'];faces=Counter(tuple(sorted({types[t] for t in triangles[j:j+3]})) for j in range(0,len(triangles),3))
  print(f'material {n}: vertices {dict(Counter(types))}; triangles {dict(faces)}')
  if 'mixed' in types or any(len(k)!=1 for k in faces):raise SystemExit('Ring and body are not cleanly separable')
 print('Static partition possible; attachment behavior and animation synchronization unverified')
if __name__=='__main__':main()
