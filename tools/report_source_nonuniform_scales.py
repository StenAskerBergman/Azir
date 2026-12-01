from pathlib import Path
import csv,json,struct,collections
root=Path(r'E:/Downloads/League Universe/3D Models + Animations/Champions')
out=Path(r'documentation/Runeterra Character Catalog - source nonuniform animation scales.csv')
rows=[]; errors=[]
companions=[root/'Base Forms and Companions'/f'{name}.glb' for name in ('Nidalee - Cougar','Quinn - Valor','Shyvana - Dragon','Elise - Spider')]
missing=[str(p) for p in companions if not p.is_file()]
if missing:raise SystemExit(f'Missing companion sources: {missing}')
legacy_sources={
 'legacy:shurima_azir_champion':Path('E:/Downloads/Azir-HOI4-conversion/khada-azir/azir-editable.glb'),
 **{f'legacy:voi_{n}':Path(f'E:/Downloads/Azir-Void-Roster-Expansion/{n}/model.glb') for n in ('remora','kogmaw','chogath','kaisa','jax','zilean')},
 'legacy:voi_belveth':Path('E:/Downloads/Azir-BelVeth-Playtest/belveth/model.glb'),
 'legacy:voi_reksai':Path('E:/Downloads/Azir-RekSai-Playtest/reksai.glb'),
 'legacy:voi_voidling':Path('E:/Downloads/Azir-Voidling-Playtest/voidling.glb'),
 'legacy:voi_rift_herald':Path('E:/Downloads/Azir-Rift-Herald-Playtest/herald.glb'),
}
missing=[str(p) for p in legacy_sources.values() if not p.is_file()]
if missing:raise SystemExit(f'Missing legacy source models: {missing}')
labels={p:name for name,p in legacy_sources.items()}
inputs=sorted(root.glob('*.glb'))+companions+list(legacy_sources.values())
for path in inputs:
 try:
  with path.open('rb') as f:
   head=f.read(12);magic,version,total=struct.unpack('<4sII',head)
   if magic!=b'glTF' or version!=2:raise ValueError('not glTF 2')
   chunks=[]
   while f.tell()<total:
    length,typ=struct.unpack('<II',f.read(8));start=f.tell();chunks.append((typ,start,length));f.seek(length,1)
   j=next(c for c in chunks if c[0]==0x4E4F534A);f.seek(j[1]);g=json.loads(f.read(j[2]));binary=next(c for c in chunks if c[0]==0x004E4942)
   for animation in g.get('animations',[]):
    affected=[];unsupported=0;scale_channels=0;peak=0
    for ch in animation.get('channels',[]):
     if ch.get('target',{}).get('path')!='scale':continue
     scale_channels+=1;sampler=animation['samplers'][ch['sampler']];a=g['accessors'][sampler['output']]
     if a.get('componentType')!=5126 or a.get('type')!='VEC3' or 'sparse' in a or 'bufferView' not in a:unsupported+=1;continue
     v=g['bufferViews'][a['bufferView']]
     if v.get('buffer',0)!=0:unsupported+=1;continue
     stride=v.get('byteStride',12);offset=binary[1]+v.get('byteOffset',0)+a.get('byteOffset',0);count=a['count'];values=[]
     if offset<binary[1] or offset+(count-1)*stride+12>binary[1]+binary[2]:raise ValueError('accessor outside binary chunk')
     for i in range(count):
      if sampler.get('interpolation')=='CUBICSPLINE' and i%3!=1:continue
      f.seek(offset+i*stride);x=struct.unpack('<fff',f.read(12));values.append(max(x)-min(x))
     diff=max(values,default=0);peak=max(peak,diff)
     if diff>0.0001:
      idx=ch['target'].get('node');affected.append(g.get('nodes',[])[idx].get('name',str(idx)) if idx is not None else 'unnamed')
    rows.append({'champion':labels.get(path,path.stem),'animation':animation.get('name',''),'scale_channels':scale_channels,'nonuniform_channels':len(affected),'max_axis_difference':f'{peak:.7f}','affected_nodes':'; '.join(affected),'unsupported_channels':unsupported,'source_glb':str(path)})
 except Exception as e: errors.append((path.name,str(e)))
if errors:
 raise SystemExit(f'Source scan failed: {errors}')
if any(r['unsupported_channels'] for r in rows):
 raise SystemExit('Unsupported scale accessors found; report not written')
with out.open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=['champion','animation','scale_channels','nonuniform_channels','max_axis_difference','affected_nodes','unsupported_channels','source_glb']);w.writeheader();w.writerows(rows)
print('files',len(inputs),'animations',len(rows),'animations with scale channels',sum(r['scale_channels']>0 for r in rows),'nonuniform animations',sum(int(x['nonuniform_channels'])>0 for x in rows),'champions',len({x['champion'] for x in rows if int(x['nonuniform_channels'])>0}),'unsupported',sum(x['unsupported_channels'] for x in rows),'errors',errors[:10], 'error_count',len(errors)); print('Senna attack', [r for r in rows if r['champion']=='Senna' and r['animation']=='Attack1_0'])
