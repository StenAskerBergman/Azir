from inspect_models import *
import numpy as np
from PIL import Image
from scipy.spatial.transform import Rotation
out=Path('gfx/models/rt_machinery')
here=Path(__file__).parent
def render(key,state=None):
 mesh=pdx.read_meshfile(str(out/(key+'.mesh'))).find('object')[0][0]
 xyz=np.array(mesh.get('p')).reshape(-1,3)
 uv=np.array(mesh.get('u0')).reshape(-1,2)
 tri=np.array(mesh.get('tri')).reshape(-1,3)
 if state:
  a=pdx.read_meshfile(str(out/(key+'_'+state+'.anim')))
  j=a.find('info').get('j')[0]-1
  q=np.array(a.find('samples').get('q')).reshape(-1,j,4)
  t=np.array(a.find('samples').get('t')).reshape(-1,j,3)
  i=len(q)//3;rot=Rotation.from_quat(q[i]).as_matrix()
  skin=mesh.find('skin')
  xyz=sum((np.einsum('bij,bj->bi',rot[ix-1],xyz)+t[i,ix-1])*w[:,None] for ix,w in zip(np.array(skin.get('ix')).reshape(-1,4).T,np.array(skin.get('w')).reshape(-1,4).T))
 xyz=xyz@Rotation.from_euler('yx',[-26,15],degrees=True).as_matrix().T
 xyz[:,1]*=-1
 xyz-=xyz.min(0);xyz*=425/max(xyz.max(0)[:2]);xyz[:,:2]+=(450-xyz.max(0)[:2])/2
 texture=np.asarray(Image.open(here/(key+'.png')).convert('RGB'))
 im=np.zeros((450,450,4),np.uint8);depth=np.full((450,450),-1e9)
 for f in tri:
  a,b,c=xyz[f];x,y=np.floor(xyz[f,:2].min(0)).astype(int);r,s=np.ceil(xyz[f,:2].max(0)).astype(int)
  if r<=x or s<=y:continue
  mat=np.stack([b[:2]-a[:2],c[:2]-a[:2]],1)
  if abs(np.linalg.det(mat))<1e-6:continue
  Y,X=np.mgrid[y:s,x:r].reshape(2,-1)
  u,v=np.linalg.inv(mat)@np.array([X-a[0],Y-a[1]])
  z=a[2]+u*(b[2]-a[2])+v*(c[2]-a[2])
  take=(u>=0)&(v>=0)&(u+v<=1)&(z>depth[Y,X])
  if not take.any():continue
  X=X[take];Y=Y[take];depth[Y,X]=z[take]
  U,V=(np.array([1-u-v,u,v])[:,take].T@uv[f]*len(texture)).astype(int).T
  im[Y,X,:3]=texture[V%len(texture),U%len(texture)];im[Y,X,3]=255
 Image.fromarray(im).save(here/(key+'_'+(state or 'rest')+'.png'))
if __name__=='__main__':
 for k in ['rustiest','rustier','rusty','blitzcrank','zac']:render(k)
 for s in ('move','attack'):render('zac',s)
