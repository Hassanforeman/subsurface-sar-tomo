from measure import *
def job(arg):
 i,n=arg
 v=read(i,n);out=[];pairs=[]
 for site,(y,x) in enumerate(pts(i,n)):
  store=[]
  for j in range(6):
   a=tile(v[j],y,x,37);ring,room,_,_=holes(a)
   out.append([i,n,j,site,runlength(ring),runlength(room)])
   b=np.full((23,4),np.nan)
   cuts=a[:,35:40,35:40].mean((1,2))*1.25
   for k in np.where(ring)[0]:
    z=label(a[k]<cuts[k])[0];p=np.argwhere(z==z[37,37]);l=p.min(0);u=p.max(0)
    b[k]=np.r_[u-l+1,(u+l)/2]
   store.append(b)
  if site:
   for j,k,axis in [(0,2,'height'),(3,4,'width')]:
    d=store[k]-store[j];ok=np.isfinite(d[:,0])
    if runlength(ok)>=6:
     q=d[ok];pairs.append([i,n,axis,site,sum(ok),*np.median(q[:,:2],0),np.median(np.linalg.norm(q[:,2:],axis=1))])
 return out,pairs
if __name__=='__main__':
 with mp.Pool(5) as pool:data=pool.map(job,[(i,n) for i in range(48) for n in pnames])
 a=pd.DataFrame([r for z,_ in data for r in z],columns='block name variant site rim room'.split())
 a.to_csv('wide.csv',index=False)
 b=pd.DataFrame([r for _,z in data for r in z],columns='block name axis site bins dy dx motion'.split())
 b.to_csv('tracked.csv',index=False)
 c=(a.groupby(['name','variant','block'])[['rim','room']].max()>=6).groupby(level=[0,1]).sum()
 c.to_csv('wide_summary.csv')
 e=b.groupby(['name','axis','block'])[['dy','dx','motion']].median().groupby(level=[0,1])
 g=e.median();g['blocks']=e.size();g['sites']=b.groupby(['name','axis']).size()
 g.to_csv('tracked_summary.csv')
