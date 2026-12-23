import pandas as pd, numpy as np
d=pd.read_csv('individual.csv',dtype={'scene':str})
assert len(d)==14640
keys=['scene','ground','cycles','pixels','bank','tracker']
p=d.pivot(index=keys+['seed'],columns='method',values='gain')
p['paired_X_minus_T']=p.X-p.Tcontinuous
s=p.groupby(level=keys).median()
for j in ['X','paired_X_minus_T']:
    for q in [.25,.75]:s[j+str(q)]=p[j].groupby(level=keys).quantile(q)
s.to_csv('summary.csv',na_rep='NA',float_format='%.8g')
t=s.X.unstack(['bank','tracker'])
t.to_csv('gains.csv',na_rep='NA',float_format='%.6f')
print(t.round(3).to_string())
print(s.paired_X_minus_T.abs().nlargest(5))
