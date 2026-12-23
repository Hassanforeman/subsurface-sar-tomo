from measure import *
d=pd.read_csv('trials.csv');s=pd.read_csv('sites.csv')
assert len(d)==3744 and len(s)==5760
s['rim']=s.shaft_run>=6;s['room']=s.cavity_run>=6
rng=np.random.default_rng(2312266);ix=rng.integers(0,48,(5000,48))
stats=[]
def ci(name,metric,val,fn=np.median):
 a=np.asarray(val,float);assert a.shape==(48,)
 stats.append([name,metric,fn(a),*np.percentile(fn(a[ix],axis=1),[2.5,97.5])])
def save(a,n):pd.DataFrame(a).to_csv(n+'.csv',index=False,float_format='%.6g')
def get(n,j):return d[(d.name==n)&(d.variant==j)].set_index('block')
rows=[];check=[]
for n in names+pnames:
 for j,(h,w) in enumerate(windows):
  a=get(n,j);r=dict(name=n,variant=j,h=h,w=w)
  for k in 'peak apex az rg bsep nclosed nenclosed original aligned power_r'.split():
   if a[k].count():r[k]=a[k].median()
  for k in 'A4 A6 A8 corridor cclosed connected joint chamber diagonal spiral'.split():
   if a[k].count():
    thresh=1 if k in ['chamber','diagonal','spiral'] else 6
    r[k]=(a[k]>=thresh).sum()
    if n in ('A','B','C','D','single'):ci(n,k+'-empty v'+str(j),(a[k]>=thresh).astype(float)-(get('empty',j)[k]>=thresh).astype(float),np.mean)
  if n=='E':ci(n,'aligned-original v'+str(j),a.aligned-a.original)
  if n in pnames:
   b=s[(s.name==n)&(s.variant==j)]
   for k in ['rim','room']:
    r[k]=b.groupby('block')[k].max().sum();r[k+'Sites']=b[k].sum();r[k+'Apex']=b[b.site==0][k].sum()
   for k in ['az','rg']:r[k+'Bright']=b[b.site>0].groupby('block')[k].median().median()
  rows.append(r)
 for j,l,k in [(0,2,'az'),(3,4,'rg')]:
  a=get(n,j);b=get(n,l)
  ci(n,k+' peak movement',np.hypot(b.peak_y-a.peak_y,b.peak_x-a.peak_x))
  ci(n,k+' centre spacing',b[k]-a[k])
  if n in ['B','empty','single'] and not j:ci(n,'B spacing',b.bsep-a.bsep)
  if n in pnames:
   t=s[s.name==n];p=t[t.variant==j];q=t[t.variant==l]
   def bright(x):return x[x.site>0].groupby('block')[k].median()
   ci(n,k+' bright spacing',bright(q)-bright(p))
   for m in ['rim','room']:
    x=p[m].values;y=q[m].values
    check.append(dict(name=n,axis=k,test=m,both=sum(x&y),lost=sum(x&~y),gained=sum(~x&y),neither=sum(~x&~y)))
for n in pnames[1:]:
 for j in range(6):
  for m in ['rim','room']:
   def rate(n):return s[(s.name==n)&(s.variant==j)].groupby('block')[m].max().astype(float)
   ci('pyramid',m+' minus '+n+' v'+str(j),rate('pyramid')-rate(n),np.mean)
save(rows,'summary');save(check,'persistence')
save(pd.DataFrame(stats,columns=['name','comparison','estimate','low','high']),'paired')
ctrl=pd.read_csv('control.csv')
ctrl['first39']=[(1+sum(np.load(f'control/{i}.npz')['shift'][:39]>=round(v*518)/518))/40 for i,v in enumerate(ctrl.observed)]
save(ctrl,'sensitivity')
print(ctrl.iloc[:12].first39.le(.05).sum())
print(pd.DataFrame(rows).iloc[-24:][['name','variant','rim','rimSites','rimApex','room','roomSites','roomApex','diagonal','spiral','azBright','rgBright']].to_string(index=False))
