from run import *
import tests_s_to_w as ref
import lookpair as lp
for s in [0,1]:
 a=read(s,0);img=cen(a);b=band(a)[0];assert b==tuple(round(i/4) for i in lp.support(a))
 rng=np.random.default_rng([20261222,s,0]); expected=np.loadtxt(f'results/AA{s}.csv',delimiter=',')[0]
 stats=ref.s_stats(img,*b,rng); actual=np.array(list(stats.values())).ravel()
 print('S',s,'max abs difference',abs(expected[:20]-actual).max(),actual[3::4])
 f=lp.spectrum(img);m,sl=lp.pair_bank(*b,32);dy,dx=lp.pair_shifts(lp.looks(f,m),lp.looks(f,sl),*lp.grid(*img.shape),'ncc')
 Y=dx+1j*dy;z=np.linspace(-16,16,599);t=lp.focus(Y-Y.mean(1,keepdims=True),z);g=abs(z)>=2;p=t.sum(0);us=np.array([p[g].max()/np.median(p[g]),np.mean(t[:,g].max(1)/np.median(t[:,g],1)),abs(z[p.argmax()])]);print('U',s,'actual',us,'abs diff',abs(us-expected[20:23]))
