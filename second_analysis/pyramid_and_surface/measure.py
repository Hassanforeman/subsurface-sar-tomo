from sim import *
import pandas as pd
from itertools import groupby
from scipy.ndimage import label
from stepped import make
pnames=['pyramid','stones','pixels','plain']
def runlength(a):return max([len(list(g)) for k,g in groupby(a) if k]+[0])
def boundary(z):
 return np.unique(np.r_[0,z[0].ravel(),z[-1].ravel(),z[:,0].ravel(),z[:,-1].ravel(),z[:,:,0].ravel(),z[:,:,-1].ravel()])
def holes(a,c=False):
 r=a.shape[1]//2
 cut=1.25*a[:,r-2:r+3,r-2:r+3].mean((1,2))
 low=a<cut[:,None,None]
 z,_=label(low);ids=z[:,r,r];inside=(~np.isin(ids,boundary(z))) & (np.bincount(z.ravel())[ids]>=100)
 ring=[];link=[]
 for k,sl in enumerate(low):
  b,_=label(sl);i=b[r,r]
  ring.append(bool(i and not(np.any(b[[0,-1]]==i) or np.any(b[:,[0,-1]]==i))))
  if c:
   t,_=label(~sl,np.ones((3,3)))
   yy,xx=np.indices(sl.shape)-r
   core=np.unique(t[r-16:r+17,r-16:r+17])
   hit=[np.unique(t[(yy-y)**2+(xx-x)**2<=256]) for y,x in sat]
   link.append(any(j>0 and sum(j in h for h in hit)>=3 for j in core))
 return np.array(ring),inside,np.array(link,dtype=bool),~np.isin(ids,boundary(z))
def fit(z):
 t=np.linspace(-.5,.5,len(z))
 slope=t@z/(t@t)
 pred=z.mean(0)+np.outer(t,slope)
 return np.linalg.norm(slope),1-((z-pred)**2).sum()/max(1e-12,((z-z.mean(0))**2).sum())
def track(xy):
 dist,q=fit(xy);steps=np.linalg.norm(np.diff(xy,axis=0),axis=1).max()
 angle=np.rad2deg(np.unwrap(np.arctan2(xy[:,0],xy[:,1])))
 deg,qa=fit(angle[:,None]);jump=abs(np.diff(angle)).max();rad=np.linalg.norm(xy,axis=1)
 return dict(dist=dist,r2=q,maxstep=steps,deg=deg,angle_r2=qa,maxjump=jump,diagonal=bool(dist>=20 and q>=.8 and steps<=10),spiral=bool(deg>=270 and qa>=.8 and jump<=60 and rad.min()>=8 and rad.max()<=50))
def moving(a):
 v=uniform_filter(a,(1,5,5))[:,56:137,56:137];ix=v.reshape(23,-1).argmax(1)
 return track(np.stack(np.unravel_index(ix,(81,81)),1)-40)
def sep(profile):
 n=len(profile)//2
 return 2+np.argmax(profile[n+1:])+np.argmax(profile[:n][::-1])
def tile(a,y,x,r=20):
 return a[:,96+y-r:97+y+r,96+x-r:97+x+r]
def pts(i,name):
 im=make(i)[name]
 loc=[(0,round(-37.5*np.cos(np.pi/3)))]
 for k in (-abs(im[73:184,73:184])).ravel().argsort():
  y=k//111-55;x=k%111-55
  if all((y-Y)**2+(x-X)**2>=32**2 for Y,X in loc[1:]):loc.append((y,x))
  if len(loc)==5:return loc
def read(i,name):return np.load('cache/'+name+str(i)+'.npy',mmap_mode='r')
def corr(a,b):return np.corrcoef(a.ravel(),b.ravel())[0,1]
def analyze(arg):
 i,name=arg
 data=read(i,name);rows=[];sites=[]
 if name in pnames:coords=pts(i,name)
 for j,(h,w) in enumerate(windows):
  v=data[j];a=v.mean(0);z=a[32:161,32:161]
  d=dict(block=i,name=name,variant=j,h=h,w=w)
  py,px=np.unravel_index(z.argmax(),z.shape)
  d.update(peak_y=py-64,peak_x=px-64,peak=z.max(),apex=z[64,45])
  for dim in ['az','rg']:
   d[dim]=sep((z if dim=='az' else z.T)[:,61:68].mean(1))
  if name in ('A','empty'):
   res=[holes(tile(v,*xy)) for xy in centres]
   rings=np.array([t[0] for t in res])
   d['nclosed']=sum(runlength(r)>=6 for r in rings)
   d['nenclosed']=sum(t[3].any() for t in res)
   for l in (4,6,8):d['A'+str(l)]=runlength(rings.sum(0)>=l)
  if name in ('B','single','empty'):
   col=v[:,:,64:129];mid=col[:,94:99].mean(1)
   flanks=np.minimum(col[:,61:86].max(1),col[:,107:132].max(1))
   d['corridor']=runlength((flanks>=1.25*mid).mean(1)>=.75)
   d['bsep']=sep(col.mean((0,2))[56:137])
  if name in ('C','empty'):
   ring,_,link,inside=holes(tile(v,0,0,32),True)
   d.update(cclosed=runlength(ring),connected=runlength(link),joint=runlength(ring&link),chamber=int(inside.any()))
  if name in ('D','empty') or name in pnames:d.update(moving(v))
  if name=='E':
   rev=read(i,'reverse')[j].mean(0)[32:161,32:161]
   d.update(original=corr(z,rev),aligned=corr(z,rev[::-1,::-1]))
  if name in ('E','reverse','flat'):
   d['power_r']=corr(z,scene(i,name,True)[64:193,64:193])
  if name in pnames:
   for l,(y,x) in enumerate(coords):
    ring,en,_,inside=holes(tile(v,y,x))
    q=tile(v,y,x,32).mean(0)
    sites.append(dict(block=i,name=name,variant=j,site=l,y=y,x=x,shaft_run=runlength(ring),cavity_run=runlength(en),any3d=int(inside.any()),az=sep(q[:,29:36].mean(1)),rg=sep(q[29:36,:].mean(0))))
  rows.append(d)
 return rows,sites
if __name__=='__main__':
 import time
 t=np.linspace(0,2*np.pi,23)
 assert track(np.c_[t*5,t*5])['diagonal'] and track(20*np.c_[np.sin(t),np.cos(t)])['spiral']
 Path('rows').mkdir(exist_ok=True)
 import json
 with mp.Pool(2) as pool:
  while True:
   todo=[(i,n) for i in range(48) for n in names+pnames if not Path(f'rows/{n}{i}.json').exists()]
   if not todo:break
   ready=[(i,n) for i,n in todo if Path(f'cache/{n}{i}.npy').exists() and (n!='E' or Path(f'cache/reverse{i}.npy').exists())]
   for (i,n),r in zip(ready,pool.imap(analyze,ready)):
    Path(f'rows/{n}{i}.json').write_text(json.dumps(r,default=float))
   if not ready:time.sleep(3)
 allrows=[json.load(open(f'rows/{n}{i}.json')) for i in range(48) for n in names+pnames]
 for j,file in enumerate(['trials','sites']):pd.DataFrame([row for f in allrows for row in f[j]]).to_csv(file+'.csv',index=False)
