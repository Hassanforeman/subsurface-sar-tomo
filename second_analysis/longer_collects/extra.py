from run import *
import x,csv
def measure(f,W,d):
 if d:
  out=[]
  for i in range(0,32,4):
   a=mosaic(f,W[i:i+4]);h=mosaic(f,W[32+i:36+i])
   out.append(np.stack([shift(a,h,t)[0].reshape(4,-1) for t in [False,True]]))
  return np.concatenate(out,axis=1).transpose(0,2,1)
 F=mosaic(f,W)
 a=np.stack([shift(F[:-1],F[1:],t)[0].reshape(10,-1) for t in [False,True]])
 return np.pad(a.cumsum(1),((0,0),(1,0),(0,0))).transpose(0,2,1)
def inject(f,b,n,d,c,A,to):
 lo,hi=b; width=hi-lo; u=(np.arange(512)-(lo+hi-1)/2)/width
 W=win(b,n,d)
 phi=-A*(width/512)/c*np.sin(2*np.pi*c*u)
 h=measure(f*np.exp(1j*phi).astype('complex64'),W,d)
 ideal=(W**2@(A*np.cos(2*np.pi*c*u)))/(W**2).sum(1)
 g=ideal[n:]-ideal[:n] if d else ideal
 g-=g.mean()
 return [(float(np.median(z@g/(g@g))),float(np.median((z-o)@g/(g@g))),float(np.median(np.sqrt(((z-o)**2).mean(1)))/A),float(np.std(g)/A)) for z,o in zip(h,to)]
def run(job):
 s,k=job;a=read(s,k); b,count,gap=band(a); f=spec(cen(a)); S0,p=S(f,b,np.random.default_rng([20261222,s,0]));U0,q=U(f,b)
 corners=[U(spec(a[i:i+512,j:j+512]),b)[0] for i in (0,1536) for j in (0,1536)]
 R,T,pitch,V,theta,fc=x.geo[s]
 scale=.48*R*np.sin(np.radians(theta))/(64*V*T*.45/31)
 base=dict(band=b,count=count,gap=int(gap),S=S0.tolist(),U=U0,corner=corners,sprofile=p.tolist(),uprofile=q.tolist(),metres_per_cell=scale,labels=[scale*t for t in U0[2:]])
 with open('results/site%d%d.json'%(s,k),'w') as file:json.dump(base,file,indent=1)
 rows=[]
 for name,w,d,n in x.configs:
  for fac in ([1,.5,.25] if k==0 and d!=.2 else [1]):
   mid=sum(b)/2; r=(b[1]-b[0])*fac/2; bn=round(mid-r),round(mid+r)
   still=measure(f,win(bn,n,d),d)
   jobs=[('AE',c,D) for c in [1,2,3,4] for D in (1,4)] if fac==1 else []
   if k==0 and d!=.2:jobs.append(('AB',T*fac,4))
   for task,c,D in jobs:
    for tr,vals in zip(('NCC','PC'),inject(f,bn,n,d,c,D,still)):
     rows.append([task,s,names[k],fac,c,D,name,tr,*vals])
 return rows
if __name__=='__main__':
 with mp.Pool(5) as pool,open('results/real_injections.csv','w') as file:
  w=csv.writer(file);w.writerow('task sensor site fraction cycles pixels bank tracker gain paired_gain rms_fraction ideal_fraction'.split())
  for rows in pool.imap(run,[(s,k) for s in range(2) for k in range(3)]):w.writerows(rows);file.flush()
