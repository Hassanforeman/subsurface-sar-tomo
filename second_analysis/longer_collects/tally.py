import itertools,json,numpy as np,pandas as pd
from pathlib import Path
def assess(f):
 a=np.loadtxt('results/'+f+'.csv',delimiter=',')
 assert len(a)==250 and np.isfinite(a).all()
 x=a[:,:20].reshape(len(a),5,4)[:,:,:3].reshape(len(a),15)
 m=((x-x.mean(0))/x.std(0)).max(1)
 s=float((m>=m[0]).mean())
 if a.shape[1]==20:
  print(f,'S rank',s,'S11',a[0,3]);return
 u=(a[:,20:22]>=a[0,20:22]).mean(0)
 print(f,'S, U-stack, U-patch, U-combined:',s,*u,min(1,2*u.min()),'S11, U peak:',a[0,3],a[0,22])
 print('U 5/50/95',np.percentile(a[1:,20:22],[5,50,95],axis=0))
 return s,min(1.,2*u.min())
r=np.array([assess('AA0'),assess('AA1')]).flatten()
i=np.argsort(r);print('Holm S0 U0 S1 U1',np.minimum(1,np.maximum.accumulate(r[i]*np.arange(4,0,-1)))[np.argsort(i)])
for f in ['phase65535','power2','round0','round1']:assess(f)
sites=[json.load(open('results/site%d%d.json'%(s,k))) for s in [0,1] for k in range(3)]
for d in sites:print(d['band'],d['count'],d['gap'],d['S'][0][-1],d['U'],[a[0] for a in d['corner']],d['metres_per_cell'],d['labels'])
for n in ['sprofile','uprofile']:
 m=np.corrcoef([a[n] for a in sites])[:3,3:];print(n,m, [float(m[range(3),p].mean()) for p in itertools.permutations(range(3))])
a=pd.read_csv('results/AE_sim.csv');assert len(a)==3936
print(a.groupby(['sensor','ground','bank','tracker','cycles','pixels']).gain.median().groupby(level=[0,1,2,3]).median().unstack())
b=pd.read_csv('results/real_injections.csv');assert len(b)==312
print(b[b.task=='AB'][['sensor','fraction','bank','tracker','rms_fraction','ideal_fraction']].to_string())
print(b[b.task=='AE'].groupby(['sensor','site','bank','tracker'])[['gain','paired_gain']].median().to_string())
