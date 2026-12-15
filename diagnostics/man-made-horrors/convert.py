from inspect_models import *
import numpy as np
from scipy.spatial.transform import Rotation
from xml.etree.ElementTree import Element,SubElement as add
import subprocess
here=Path(__file__).parent
out=Path('gfx/models/rt_machinery')
out.mkdir(exist_ok=True)
def flat(x):return np.array(x).ravel().tolist()
def convert(f,key):
 raw=f.read_bytes(); size=struct.unpack_from('<I',raw,12)[0]; j=json.loads(raw[20:20+size]); data=raw[28+size:]
 def get(i):
  a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];dt=np.dtype({5126:'f',5123:'H',5121:'B',5125:'I'}[a['componentType']])
  w={'SCALAR':1,'VEC3':3,'VEC4':4,'VEC2':2,'MAT4':16}[a['type']]
  return np.ndarray((a['count'],w),dt,data,v.get('byteOffset',0)+a.get('byteOffset',0),(v.get('byteStride',w*dt.itemsize),dt.itemsize)).copy()
 prim=j['meshes'][0]['primitives'];a=prim[0]['attributes']
 selected={'command_victorious':[0,1,2],'zac_pink':[0,1,2],'zac_orange':[0,1,2],'zac_honey':[0,1,2],'riot_blitzcrank':[0,1],'timeless_victorious_blitzcrank':[0,1,2],'witchs_brew':[0,1,2,3,5],'victorious_blitzcrank':[0,1,2],'special_weapon_zac':[0,1,2],'zac':[0,1,2],'lancer_paragon':[0,1],'lancer_rogue':[0,1]}.get(key,[0])
 parts=[];faces=[];offset=0
 for index in selected:
  part=prim[index]
  ids,local=np.unique(get(part['indices']),return_inverse=True)
  faces.append(local.reshape(-1,3)+offset)
  parts.append([get(part['attributes'][x])[ids] for x in ('POSITION','TEXCOORD_0','JOINTS_0','WEIGHTS_0')])
  offset+=len(ids)
 tri=np.concatenate(faces)
 pos,uv,bi,bw=map(np.concatenate,zip(*parts))
 bw=bw/bw.sum(1,keepdims=True)
 nodes=j['nodes'];skin=j['skins'][0];joints=skin['joints'];inv=get(skin['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1)
 parent={c:i for i,n in enumerate(nodes) for c in n.get('children',[])}
 used=sorted(set(bi[bw>0].tolist()),key=lambda i:-bw[bi==i].sum())
 print(key,len(used),pos.min(0),pos.max(0),('uv',uv.min(),uv.max()),[x['name'] for x in j['animations'] if 'attack1' in x['name'].lower()])
 def clip(name):
  if key=='chassis':name={'Idle1':'Idle2','Attack1':'Attack2'}.get(name,name)
  if key=='iblitzcrank':name=name+'_Base'
  if key=='riot_blitzcrank' and name=='Idle1':name='Idle1_Base'
  if key.startswith('zac_') or key=='special_weapon_zac':name={'Idle1':'Idle1_Base','Attack1':'Attack1_BASE'}.get(name,name)
  anim=next(x for x in j['animations'] if x['name'].lower()==name.lower())
  end=max(float(get(s['input']).max()) for s in anim['samplers']);times=np.linspace(0,end,round(end*24)+1);count=len(times)
  tracks={}
  for c in anim['channels']:
   s=anim['samplers'][c['sampler']];t=c['target'];v=get(s['output']).astype(float);ts=get(s['input']).ravel()
   if t['path']=='rotation':
    for k in range(1,len(v)):
     if v[k]@v[k-1]<0:v[k]*=-1
   tracks[t['node'],t['path']]=np.stack([np.interp(times,ts,col) for col in v.T],axis=1)
  world={}
  def calc(i):
   if i in world:return world[i]
   n=nodes[i]
   def values(k,default):return tracks.get((i,k),np.broadcast_to(n.get(k,default),(count,len(default))))
   mat=np.tile(np.eye(4),(count,1,1))
   mat[:,:3,3]=values('translation',[0]*3)
   mat[:,:3,:3]=Rotation.from_quat(values('rotation',[0,0,0,1])).as_matrix()*values('scale',[1]*3)[:,None,:]
   if 'matrix' in n:mat[:]=np.array(n['matrix']).reshape(4,4).T
   world[i]=calc(parent[i])@mat if i in parent else mat
   return world[i]
  return np.stack([calc(i) for i in joints],axis=1)@inv
 clips={k:clip(n) for k,n in [('idle','Idle1_Base' if key=='zac' else 'Idle1'),('move','Run'),('attack','Zac_attack1.anm' if key=='zac' else 'Attack1')]}
 idle=clips['idle'][0]
 print('scale',np.linalg.det(idle[used,:3,:3]).min(),np.linalg.det(idle[used,:3,:3]).max(), 'uv',uv[:1])
 def pose(m,bw=bw):
  return (np.einsum('vbij,vj->vbi',m[bi],np.c_[pos,np.ones(len(pos))])*bw[:,:,None]).sum(1)[:,:3]
 rest=pose(idle)
 print('rest',rest.min(0),rest.max(0))
 v=j['bufferViews'][j['images'][j['textures'][0]['source']]['bufferView']];start=v.get('byteOffset',0)
 (here/(key+'.png')).write_bytes(data[start:start+v['byteLength']])
 # Bake the measured idle pose, then export rigid joint deltas in model space.
 # Merge low influence joints into retained ancestors on rigs over 49 bones.
 keep=used[:49]
 lookup=np.zeros(len(joints),int)
 for i in used:
  n=joints[i]
  while n in parent and n not in [joints[k] for k in keep]:n=parent[n]
  lookup[i]=keep.index(joints.index(n))+1 if n in [joints[k] for k in keep] else 0
 ix=lookup[bi];ix[bw==0]=-1
 size=16/np.ptp(rest[:,1]);rest*=size
 def unit(x):return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-10)
 def accumulate(v):
  r=np.zeros_like(rest)
  for col in tri.T:np.add.at(r,col,v)
  return unit(r)
 a,b,c=rest[tri].transpose(1,0,2)
 if np.sum(a*np.cross(b,c))<0:tri=tri[:,::-1];b,c=c,b
 normal=accumulate(np.cross(b-a,c-a))
 u,v,w=uv[tri].transpose(1,0,2)
 dv=v-u;dw=w-u
 tangent=accumulate(((b-a)*dw[:,1:2]-(c-a)*dv[:,1:2])*np.sign(dv[:,0:1]*dw[:,1:2]-dw[:,0:1]*dv[:,1:2]))
 if key=='zac' or len(used)>49 or key=='special_weapon_zac':
  # Approximate stretch using 49 virtual joints. Fit up to four weights per vertex
  # against displacement across the entire set of animation clips.
  from scipy.cluster.vq import kmeans2
  allframes=np.concatenate(list(clips.values()))
  D=np.stack([pose(c)*size-rest for c in allframes],axis=1).reshape(len(rest),-1)
  basis=np.linalg.svd(D,full_matrices=False)[2][:36]
  P=D@basis.T
  C=kmeans2(P,len(keep),minit='++',iter=12,seed=1)[0]
  K=np.arange(len(rest))
  for step in range(12):
   err=P.copy();ix=np.zeros((len(rest),4),int);bw=np.zeros_like(ix,dtype=float)
   ix[:,0]=np.argmin((C*C).sum(1)-2*P@C.T,axis=1);bw[:,0]=1
   for slot in range(1,4):
    approx=(C[ix]*bw[:,:,None]).sum(1)
    vec=P-approx
    dot=vec@C.T-(vec*approx).sum(1,keepdims=True)
    dist=np.maximum(1e-8,(C*C).sum(1)+(approx*approx).sum(1,keepdims=True)-2*approx@C.T)
    fraction=np.clip(dot/dist,0,1)
    gain=(2*dot-dist*fraction)*fraction
    for prior in range(slot):gain[K,ix[:,prior]]=-1
    best=gain.argmax(1);ix[:,slot]=best
    ratio=fraction[K,best];bw*=1-ratio[:,None];bw[:,slot]=ratio
   for passnum in range(3):
    for l,r in [(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]:
     residual=P-(C[ix]*bw[:,:,None]).sum(1);diff=C[ix[:,l]]-C[ix[:,r]]
     change=np.clip((diff*residual).sum(1)/np.maximum((diff*diff).sum(1),1e-9),-bw[:,l],bw[:,r])
     bw[:,l]+=change;bw[:,r]-=change
   W=np.zeros((len(rest),len(keep)));W[K[:,None],ix]=bw
   fit=np.linalg.pinv(W)
   C=fit@P
  order=np.argsort(-bw,axis=1);bw=bw[K[:,None],order];ix=ix[K[:,None],order]+1;ix[bw==0]=-1
  offsets=(fit@D).reshape(len(keep),-1,3).transpose(1,0,2)
  cursor=0
 root=Element('File',pdxasset=[1,0]);shape=add(add(root,'object'),key)
 mesh=add(shape,'mesh',p=flat(rest),n=flat(normal),ta=flat(np.c_[tangent,np.ones(len(rest))]),u0=flat(uv),tri=flat(tri.astype(int)))
 add(mesh,'aabb',min=flat(rest.min(0)),max=flat(rest.max(0)))
 add(mesh,'material',shader=['PdxMeshStandard'],diff=[key+'.dds'],n=['neutral_n.dds'],spec=['neutral_s.dds'])
 add(mesh,'skin',bones=[4],ix=flat(ix),w=flat(bw))
 skel=add(shape,'skeleton')
 for i in range(len(keep)+1):
  bone=add(skel,'joint'+str(i),ix=[i],tx=flat(np.eye(4)[:,:3]))
  if i:bone.set('pa',[0])
 add(root,'locator')
 pdx.write_meshfile(str(out/(key+'.mesh')),root)
 for state,clipdata in clips.items():
  delta=clipdata[:,keep]@np.linalg.inv(idle[keep])
  U,S,V=np.linalg.svd(delta[:,:,:3,:3]);rot=U@V
  rot[np.linalg.det(rot)<0]*=-1
  cent=np.array([np.average(rest,axis=0,weights=(bw*(bi==i)).sum(1)) for i in keep])
  trans=delta[:,:,:3,3]*size+np.einsum('tbij,bj->tbi',delta[:,:,:3,:3]-rot,cent)
  if key=='zac' or len(used)>49 or key=='special_weapon_zac':
   rot[:]=np.eye(3)
   trans=offsets[cursor:cursor+len(delta)]
   cursor+=len(delta)
  q=Rotation.from_matrix(rot.reshape(-1,3,3)).as_quat().reshape(len(delta),-1,4)
  for i in range(1,len(q)):q[i,(q[i]*q[i-1]).sum(1)<0]*=-1
  anim=Element('File',pdxasset=[1,0]);info=add(anim,'info',fps=[24.0],sa=[len(q)],j=[len(keep)+1])
  add(info,'joint0',sa=[''],t=[0.,0.,0.],q=[0.,0.,0.,1.],s=[1.])
  for i in range(len(keep)):add(info,'joint'+str(i+1),sa=['tq'],t=flat(trans[0,i]),q=flat(q[0,i]),s=[1.])
  add(anim,'samples',t=flat(trans),q=flat(q))
  path=out/(key+'_'+state+'.anim');pdx.write_animfile(str(path),anim)
  rd=pdx.read_meshfile(str(path)).find('samples')
  assert np.allclose(rd.get('q'),flat(q),atol=1e-5)
  errors=[]
  for i in range(0,len(q),4):
   approx=np.zeros_like(rest)
   for joint,weight in zip(ix.T,bw.T):
    approx+=(np.einsum('bij,bj->bi',rot[i,joint-1],rest)+trans[i,joint-1])*weight[:,None]
   errors.append(np.linalg.norm(approx-pose(clipdata[i])*size,axis=1))
  print(state,'relative rms',round(float(np.sqrt(np.mean(np.square(errors)))/16),4))
if __name__=='__main__':
 for f,k in zip(files,['rustiest','rustier','rusty','blitzcrank','zac']):convert(f,k)



