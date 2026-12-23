from chain import *
import multiprocessing as mp,hashlib
from pathlib import Path
windows=[(12,32),(24,32),(36,32),(24,16),(24,48),(0,0)]
Y,X=np.indices((256,256))-128
centres=[(y,x) for y in [-25,25] for x in [-66,-22,22,66]]
sat=[(32,0),(-32,0),(0,32),(0,-32)]
stairs=[(-30,-24),(-18,12),(-6,-12),(6,24),(18,-24),(30,0)]
def circles(pts,r):return np.any([(Y-y)**2+(X-x)**2<=r*r for y,x in pts],0)
shapes={'empty':Y>400,'A':circles(centres,6),'B':(abs(X)<=48)&(abs(abs(Y)-9)<=1),'single':(abs(X)<=48)&(abs(Y)<=1),'C':((abs(X)<=8)&(abs(Y)<=8))|circles(sat,3),'D':circles(stairs,3)}
names=list(shapes)+['E','reverse','flat']
def scene(i,name,power=False):
 rng=np.random.default_rng([2312265,i])
 def noise():return (rng.normal(size=X.shape)+1j*rng.normal(size=X.shape))/np.sqrt(2)
 bg=noise();a=noise()
 if name in shapes:return 64.*shapes[name] if power else bg+8*shapes[name]*a
 t=np.deg2rad(40);inside=np.maximum(abs(X),abs(Y))<=48
 y=Y[inside];x=X[inside];s=-1 if name=='reverse' else 1
 h=30*(1-np.maximum(abs(x),abs(y))/48)
 normal=np.where(abs(x)>abs(y),np.sign(x)*.625,0)
 weights=(np.cos(t)-s*normal*np.sin(t))/np.sqrt(1+.625**2)
 if name=='flat':h=h*0;weights=weights*0+1
 u=128+x*np.sin(t)-s*h*np.cos(t)
 j=np.floor(u).astype(int);f=u-j
 alpha=8*np.sqrt(weights*len(y)/sum(weights*((1-f)**2+f*f)))
 b=np.zeros(X.shape,dtype=float if power else complex)
 for k,w in [(0,1-f),(1,f)]:np.add.at(b,(128+y,j+k),(alpha*w)**2 if power else alpha*w*a[inside])
 return b if power else bg+b
def compute(im,first=False):
 im=im.astype('F');im/=np.sqrt(np.mean(abs(im)**2))
 s=fftshift(fft(im,axis=0),axes=0)
 looks=[]
 for k in range(0,129,2):
  z=np.zeros_like(s);z[k:k+128]=s[k:k+128]
  looks.append(abs(ifft(ifftshift(z,axes=0),axis=0)))
 arr=np.empty((61,6,193,193),'F')
 for k,(a,b) in enumerate(zip(looks,looks[4:])):
  y,x=np.gradient((a+b)*.5)
  def solve(d,w):
   def box(u):return uniform_filter(u,w,mode='reflect')
   xx,xy,yy=box(x*x),box(x*y),box(y*y)
   reg=.01*(xx+yy)+1e-9
   xx+=reg;yy+=reg
   dx,dy=box(x*d),box(y*d)
   return (yy*dx-xy*dy+1j*(xx*dy-xy*dx))/(xx*yy-xy*xy)
  u=solve(a-b,128);d=a-b-x*u.real-y*u.imag
  vec=np.stack([u+solve(d,w) for w in windows[:-1]]+[u])[:,32:225,32:225]
  arr[k]=vec/np.maximum(1,2*abs(vec))
 h=arr.reshape(61,-1)
 w=(np.exp(-2j*np.pi*np.arange(8,31)[:,None]/8*np.arange(61)/60)*np.hanning(61)/30).astype('F')
 return gaussian_filter(np.hypot(abs(w@h),abs(w.conj()@h)).reshape(23,6,193,193),(0,0,2,2)).transpose(1,0,2,3)
def run(arg):
 i,name=arg
 f=Path(f'cache/{name}{i}.npy')
 if not f.exists():
  if name in names:im=scene(i,name)
  else:
   from stepped import make
   im=make(i)[name]
  v=compute(im)
  if i==0:assert np.allclose(volume(im),v[1],atol=1e-6)
  np.save(f.with_suffix('.temp.npy'),v)
  f.with_suffix('.temp.npy').replace(f)
if __name__=='__main__':
 import sys
 Path('cache').mkdir(exist_ok=True)
 todo=names if len(sys.argv)<2 else ['pyramid','stones','pixels','plain']
 with mp.Pool(3) as pool:
  for j,_ in enumerate(pool.imap(run,[(i,name) for i in range(48) for name in todo])):
   if j%len(todo)==len(todo)-1:print(1+j//len(todo),flush=True)
