from chain import *
import csv,multiprocessing as mp
from pathlib import Path
def top(z,p):
 n=round(z.size*p);m=np.zeros(z.size,bool);m[np.argpartition(z.ravel(),-n)[-n:]]=True
 return m.reshape(z.shape)
def task(i):
 rng=np.random.default_rng([2312268,i])
 y,x=np.indices((256,256))
 P=np.ones(y.shape)
 if i<12:
  for _ in range(14):
   a,b=rng.uniform(48,208,2);s=rng.uniform(3,12)
   P+=rng.uniform(3,15)*np.exp(-((y-a)**2+(x-b)**2)/(2*s*s))
  P*=np.where(rng.random(y.shape)<.007*P,100,1)
 def make():return np.sqrt(P/2)*(rng.normal(size=y.shape)+1j*rng.normal(size=y.shape))
 im=make()
 def hot(a):
  v=volume(a)[:,16:177,16:177].max(0)
  return v,top(v,.02)
 I=abs(im)**2;K=(uniform_filter(I**2,25)/uniform_filter(I,25)**2)[48:209,48:209]
 mask=top(K,.1)
 score,h=hot(im)
 def frac(z):return float(mask[z].mean())
 obs=frac(h)
 sh=[]
 while len(sh)<139:
  dy,dx=rng.integers(161,size=2)
  if dx or dy:sh.append(frac(np.roll(h,(dy,dx),axis=(0,1))))
 cond=[frac(hot(make())[1]) for _ in range(39)]
 p=lambda a:(1+sum(v>=obs for v in a))/(len(a)+1)
 np.savez_compressed(f'control/{i}.npz',power=P,im=im,K=K,mask=mask,score=score,h=h,shift=sh,conditional=cond)
 return [i,obs,np.median(sh),p(sh),np.median(cond),p(cond)]
if __name__=='__main__':
 Path('control').mkdir(exist_ok=True)
 with mp.Pool(5) as pool,open('control.csv','w') as f:
  w=csv.writer(f);w.writerow('scene observed median_global p_global median_conditional p_conditional'.split())
  for r in pool.imap(task,range(32)):w.writerow(r);f.flush()
