"""Independent narrowband azimuth-only Test X. Run with OPENBLAS_NUM_THREADS=1 python x.py"""
import numpy as np, csv, os
from scipy import fft
from multiprocessing import Pool
pi=np.pi
N=256; M=1024; lam=.0312
geo=[(754207.8737,32.873661557,.042137206954,np.linalg.norm([103.13555,5331.77932,-4931.71126]),38.579146,9.6e9),(711184.072737,17.835,.065632,np.linalg.norm([3916.682,775.88,-6522.575]),35.482478,9.8e9)]
configs=[('adj',1/3,0,11),('pair05',.5,.05,32),('pair20',.5,.20,32)]
def bank(w,d,n):
    l=np.linspace(-.5+w/2,.5-w/2-d,n)
    return np.r_[l,l+d] if d else l
def hann(t,w):return .5+.5*np.cos(2*pi*np.clip(t/w,-.5,.5))
def design(scene):
    R,T,p,V,theta,fc=geo[scene];lam=299792458/fc
    a=(np.arange(M)+.5)/M-.5
    x=(np.arange(N)-N//2)*p
    y=V*T*a[:,None]
    # remove known reference chirp identically in forward and adjoint
    dr=(x*x-2*x*y)/(np.hypot(R,y-x)+np.hypot(R,y))
    H=np.exp(-4j*pi/lam*dr)
    B=2*V*T*p/(lam*R)
    q=-np.fft.fftfreq(N)/B
    W=np.vstack([hann(q[None,:]-bank(w,d,n)[:,None],w) for _,w,d,n in configs])
    return H,a,W,q
def sky(kind,seed):
    rng=np.random.default_rng(71142+seed)
    if kind=='one':
        S=np.zeros((1,N),complex);S[0,N//2]=1
        return S
    S=(rng.standard_normal((64,N))+1j*rng.standard_normal((64,N)))/np.sqrt(2)
    if kind in ('sparse','patch20'):
        S*=.1*(np.sqrt(2/4096) if kind=='patch20' else 1) # power per reflectivity cell 1% of a unit point
        for i in range(0,N,64):
            for j in [6,40]:
                S[j+rng.integers(16),i+rng.integers(10,54)]+=np.exp(2j*pi*rng.random())
        # centre patch straddles two tiles; roll to centre a tile
        S=np.roll(S,32,axis=1)
    return S
def shifts(F,d,n):
    A,B=(F[:n],F[n:]) if d else (F[:-1],F[1:])
    P=B*A.conj()
    pc=P/np.maximum(abs(P),1e-12*abs(P).max((1,2),keepdims=True))
    # circular demeaned NCC: lag-independent positive divisor omitted for argmax
    C=fft.irfft2(np.stack([P,pc]),s=(A.shape[1],64),axes=(-2,-1))
    # global 2D maximum, 3-point quadratic azimuth refinement
    i=C.reshape(2,len(P),-1).argmax(-1)
    r,j=divmod(i,64)
    def get(k):return C[np.arange(2)[:,None],np.arange(len(P)),r,(j+k)%64]
    l,m,h=get(-1),get(0),get(1)
    out=(j+32)%64-32+.5*(h-l)/np.maximum(2*m-l-h,1e-30)
    return out if d else np.c_[np.zeros(2),out.cumsum(axis=1)]
def measure(slcfft,W):
    z=abs(fft.ifft(slcfft[None,:,:]*W[:,None,:],axis=-1)[:,:,N//2-32:N//2+32])
    F=fft.rfft2(z,axes=(-2,-1)); F[:,0,0]=0
    k=0;out=[]
    for _,w,d,n in configs:
        j=k+n*(2 if d else 1)
        out.append(shifts(F[k:j],d,n));k=j
    return out
def ideal(w,d,n,c,D):
    # normalized FT of Hann squared
    b=c*w
    h=np.sinc(b)+2/3*(np.sinc(b-1)+np.sinc(b+1))+(np.sinc(b-2)+np.sinc(b+2))/6
    g=D*h*np.cos(2*pi*c*bank(w,d,n))
    return (g[n:]-g[:n] if d else g),h
def run(job):
    s,kind,seed=job
    R,T,p,V,theta,fc=geo[s];lam=299792458/fc
    H,a,W,q=design(s); S=sky(kind,seed);raw=S@H.T
    deskew=np.exp(-2j*pi*((np.arange(N)-N//2)*p)**2/(lam*R))
    def focus(e):return fft.fft(((raw*e)@H.conj()/M)*deskew,axis=1)
    rows=[]
    for c in (1,2,3,4):
        for D in (1,4):
            v=p*D*V/R
            z=focus(np.exp(4j*pi/lam*v*T/(2*pi*c)*np.sin(2*pi*c*a)))
            for (name,w,d,n),obs in zip(configs,measure(z,W)):
                g,h=ideal(w,d,n,c,D);g-=g.mean()
                for tr,o in zip(['NCC','PC'],obs):
                    o=o-o.mean()
                    rows.append([s,kind,seed,c,D,name,tr,v,h,np.std(g),np.std(o),o@g/(g@g)])
    return rows
if __name__=='__main__':
    with Pool(4) as pool,open('results/AE_sim.csv','w') as f:
        writer=csv.writer(f);writer.writerow('sensor ground seed cycles pixels bank tracker v_m_s H rms_ideal rms_measured gain'.split())
        for rows in pool.imap(run,[(s,k,r) for s in (0,1) for k in ('one','patch20','speckle') for r in range(1 if k=='one' else 20)]):
            writer.writerows(rows)
