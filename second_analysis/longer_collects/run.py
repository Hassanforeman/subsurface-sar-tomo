import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np,sys, json, time, multiprocessing as mp
from scipy import fft,ndimage,signal
from pathlib import Path
from functools import lru_cache
data=Path(os.environ.get('SAR_DATA','/tmp/catalog'))
names=['Khafre','Khufu','Menkaure']
ns=[11,16,32,64,128]
def read(s,k,power=4):
 a=np.load(data/(('ICEYE_' if s else '')+names[k]+'.npy')).astype(float)
 x,y=a.transpose(2,0,1)
 z=(x/x.mean())**power*np.exp((2j*np.pi/65536)*y) if s else x+1j*y
 return (z/np.sqrt(np.mean(abs(z)**2))).astype('complex64')
def band(a):
 v=ndimage.uniform_filter1d((abs(fft.fftshift(fft.fft(a),axes=1))**2).mean(0),33,mode='wrap')
 ok=np.flatnonzero(v>.25*np.median(np.sort(v)[1024:]))
 return tuple(round(int(x)/4) for x in [ok[0],ok[-1]+1]),len(ok),np.max(np.diff(ok))
def cen(a):return a[768:1280,768:1280]
def spec(a):return fft.fftshift(fft.fft(a),axes=1)
def win(b,n,d=0):
 l,r=b; B=r-l
 w=B*.5 if d else B/(1+.2*(n-1))
 a=l+np.linspace(0,B-w-d*B,n)
 pairs=np.stack((np.rint(a),np.rint(a+w)),1).astype(int)
 if d:pairs=np.vstack([pairs,pairs+round(d*B)])
 out=np.zeros((len(pairs),512),np.float32)
 for h,(i,j) in zip(out,pairs):h[i:j]=np.hanning(j-i)
 return out
def shift(a,b,pc):
 x=b*a.conj()
 if pc:x/=abs(x)+1e-12
 else:x[...,0,0]=0
 c=fft.irfft2(x).reshape(-1,64,64)
 y,z=divmod(c.reshape(len(c),-1).argmax(1),64);i=np.arange(len(c));m=c[i,y,z]
 def par(k,u,v):
  t=2*m-u-v;f=k+.5*(v-u)/np.where(t==0,1,t)
  return np.where(f>=32,f-64,f)
 return par(z,c[i,y,z-1],c[i,y,(z+1)%64]),par(y,c[i,y-1,z],c[i,(y+1)%64,z])
def mosaic(f,W):
 # crop rows must be multiples of 64. Undo frequency shift only up to a sign (magnitudes).
 a=abs(fft.ifft(W[:,None,:]*f))
 return fft.rfft2(a.reshape(len(W),-1,64,8,64).transpose(0,1,3,2,4).reshape(len(W),-1,64,64))
def fixed(f,b,d=.05,pc=False):
 W=win(b,32,d); X=[]
 for j in range(0,32,4):
  a=mosaic(f,W[j:j+4]);v=mosaic(f,W[32+j:36+j])
  x,y=shift(a,v,pc);X.append((x+1j*y).reshape(4,-1))
 return np.vstack(X).T
def focus(y,z):return abs(y@np.exp(-2j*np.pi*np.outer(np.arange(y.shape[1]),z)/y.shape[1]))**2
def U(f,b):
 y=fixed(f,b); z=np.linspace(-16,16,599);P=focus(y-y.mean(1,keepdims=True),z);p=P.sum(0);q=abs(z)>=2; t=P[:,q]
 return [p[q].max()/np.median(p[q]),np.mean(t.max(1)/np.median(t,axis=1)),abs(z[p.argmax()]),abs(z[q][p[q].argmax()])],p
def align(T,rng):
 p=T.sum(0); c=p.max()/np.median(p)
 shifts=rng.integers(300,size=(200,len(T)))
 m=sum(np.lib.stride_tricks.sliding_window_view(np.tile(t,2),300)[300-j] for t,j in zip(T,shifts.T))
 return c/np.median(m.max(1)/np.median(m,axis=1))
def S(f,b,rng,full=True):
 out=[]
 for n in ns if full else [11]:
  W=win(b,n); x=[];prev=None
  for j in range(0,n,8):
   L=abs(fft.ifft(f[None,224:288]*W[j:j+8,None,:]))
   A=fft.rfft2(np.stack([L[:,:,i:i+64] for i in np.linspace(0,448,24).astype(int)],axis=1).astype(float))
   if prev is not None:A=np.concatenate([prev,A])
   prev=A[-1:].copy()
   if len(A)>1:x.append(shift(A[:-1],A[1:],True)[0].reshape(-1,24))
  a=np.c_[np.zeros(24),np.vstack(x).T.cumsum(1)]
  v=np.vander(np.linspace(-1,1,n),3); y=signal.hilbert(a-(a@v)@np.linalg.pinv(v))
  z=np.linspace(0,n/2,300);t=focus(y,z);p=t.sum(0)
  if n==11:p11=p
  out.append([align(focus(y,np.linspace(0,5.5,300)),rng),align(t,rng),p[z>=2].max()/np.median(p),z[p.argmax()]])
 return np.array(out),p11
def prepare(s):
 global real,b,tex,scale
 a=read(s,0); b=band(a)[0];real=cen(a)
 tex=np.sqrt(ndimage.uniform_filter(abs(real.astype(complex))**2,9)).astype(np.float32)
 p=abs(fft.fft2(real))**2
 v,w=np.sqrt(p.mean(0)),np.sqrt(p.mean(1))
 scale=(w/w.mean())[:,None]*(v/v.mean())
def simulate(job):
 s,j=job;rng=np.random.default_rng([20261222,s,j])
 if j:
  a=fft.ifft2(fft.fft2(tex*(rng.standard_normal(real.shape,np.float32)+1j*rng.standard_normal(real.shape,np.float32))/np.sqrt(np.float32(2)))*scale)
 else:a=real
 f=spec(a); stats,_=S(f,b,rng);u,_=U(f,b)
 return np.r_[stats.ravel(),u]
if __name__=='__main__':
 for s in map(int,sys.argv[1:]):
  prepare(s);print('sensor',s,b,flush=True)
  t=time.time();path=Path('results/AA%d.csv'%s)
  with mp.Pool(6) as pool,open(path,'w') as out:
   for j,row in enumerate(pool.imap(simulate,[(s,i) for i in range(250)])):
    print(','.join(map(str,row)),file=out,flush=True)
    if j%10==0:print(s,j,time.time()-t,flush=True)
