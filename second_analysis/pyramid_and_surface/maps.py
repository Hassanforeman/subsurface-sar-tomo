from measure import *
med={};first={}
for n in names+pnames:
 med[n]=np.median(np.stack([read(i,n).mean(1) for i in range(48)]),0)
 first[n]=read(0,n).mean(1)
np.savez_compressed('medians.npz',**med);np.savez_compressed('first.npz',**first)
z=lambda n:med[n][:,32:161,32:161]
pd.DataFrame([dict(variant=j,original=corr(a,b),aligned=corr(a,b[::-1,::-1]),**{n:corr(z(n)[j],scene(0,n,True)[64:193,64:193]) for n in ['E','flat','reverse']}) for j,(a,b) in enumerate(zip(z('E'),z('reverse')))]).to_csv('look.csv',index=False)
