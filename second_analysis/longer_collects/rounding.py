from run import *
import run
def legacy(b,n,d=0):
 if d:return win(b,n,d)
 w=(b[1]-b[0])/(n-(n-1)*.8)
 a=b[0]+np.arange(n)*w*(1-.8)
 out=np.zeros((n,512),np.float32)
 for h,l,r in zip(out,np.rint(a).astype(int),np.rint(a+w).astype(int)):h[l:r]=np.hanning(r-l)
 return out
run.win=legacy
def row(j):
 rng=np.random.default_rng([20261222,s,j])
 if j:
  a=fft.ifft2(fft.fft2(run.tex*(rng.standard_normal(run.real.shape,np.float32)+1j*rng.standard_normal(run.real.shape,np.float32))/np.sqrt(np.float32(2)))*run.scale)
 else:a=run.real
 return S(spec(a),run.b,rng)[0].ravel()
if __name__=='__main__':
 for s in [0,1]:
  prepare(s)
  with mp.Pool(4) as p:np.savetxt(f'results/round{s}.csv',p.map(row,range(250)),delimiter=',')
