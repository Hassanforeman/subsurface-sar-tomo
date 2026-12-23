import test_x as x
import numpy as np
for scene,(R,T,p) in x.geo.items():
    for x.M in (1024,2048):
        H,t,W,q=x.design(scene)
        raw=x.sky('one',0)@H.T
        def y(e):return (raw*e)@H.conj()/x.M
        # constant velocity sign test
        print(scene,x.M,'static and +1 locations', [abs(y(np.exp(4j*np.pi/x.lam*p/82.7*T*t*i))).argmax()-128 for i in (0,1)])
        gains=[]
        for c in [1,2,3,4,6]:
            for D in [1,4]:
                m=y(np.exp(4j*np.pi/x.lam*D*p/82.7*T/(2*np.pi*c)*np.sin(2*np.pi*c*t)))
                for (_,w,d,n),o in zip(x.configs,x.measure(np.fft.fft(m),W)):
                    g,h=x.ideal(w,d,n,c,D);g-=g.mean()
                    if g.std()>1e-10:gains.append(o@g/(g@g))
        if x.M==1024:base=np.array(gains)
        else:print('max change NCC/PC',abs(base-gains).max(0))
