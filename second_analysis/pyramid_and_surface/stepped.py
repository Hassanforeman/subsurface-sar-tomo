from sim import *
t=np.deg2rad(60);theta=np.deg2rad(17)
y,x=np.mgrid[-128:128,-148:149]
u=x*np.cos(theta)+y*np.sin(theta)
v=y*np.cos(theta)-x*np.sin(theta)
rad=np.maximum(abs(u),abs(v))
steps=np.clip(np.ceil((60-rad)/4),0,15)
rock=steps>0
face=np.where(abs(u)>abs(v),np.sign(u),np.sign(v)*2)
side=np.where(abs(u)>abs(v),v,u)
# masonry courses broken into stones with 3-unit tangential extent
stone,nid=np.unique(np.stack([steps[rock],face[rock],np.floor(side[rock]/3)],1),axis=0,return_inverse=True)
nid=nid.ravel()
def make(i,details=False):
 rng=np.random.default_rng([2312267,i])
 def noise(s):return (rng.normal(size=s)+1j*rng.normal(size=s))/np.sqrt(2)
 z=steps*2.5
 z[rock]+=rng.uniform(-.18,.18,len(stone))[nid]
 horizon=z+x/np.tan(t)
 visible=horizon>np.maximum.accumulate(np.c_[np.full(256,-np.inf),horizon[:,:-1]],axis=1)
 # radar at negative range. Ground-facing vertical rises represented by two additional samples.
 prev=np.roll(z,1,axis=1);rise=z-prev
 crest=visible & (rise>1)
 heights=[z,z-rise/3,z-2*rise/3]
 last=np.maximum.accumulate(np.c_[np.full(256,-np.inf),horizon[:,:-1]],axis=1)
 S=np.exp(rng.normal(0,.48,len(stone)))*np.where(rng.random(len(stone))<.04,8,1)*3
 perm=rng.permutation(len(stone))
 weights=np.ones(x.shape);weights[rock]=S[nid]
 shuffled=np.ones(x.shape);shuffled[rock]=S[perm][nid]
 shuffled[rock]*=np.linalg.norm(weights[rock])/np.linalg.norm(shuffled[rock])
 ims=np.zeros((2,256,256),complex)
 collisions=np.zeros((256,256),int)
 groundx=np.zeros_like(collisions)
 for h,wall in zip(heights,[False,True,True]):
  valid=(crest & (h+x/np.tan(t)>last)) if wall else visible
  proj=128+x*np.sin(t)-h*np.cos(t)
  ix=np.floor(proj).astype(int)
  valid &= (ix>=0)&(ix<255)
  iy=y[valid]+128;j=ix[valid];f=proj[valid]-j
  if not wall:
   np.add.at(collisions,(iy,j+(f>=.5)),1)
   np.add.at(groundx,(iy,j+(f>=.5)),rock[valid].astype(int))
  # Independent complex phase and height-related two-way phase term, no temporal variation.
  a=noise(x.shape)[valid]*np.exp(-4j*np.pi*proj[valid]/.031)*np.sqrt((np.sin(t)*.85) if wall else np.cos(t))
  for out,w in zip(ims,[weights,shuffled]):
   for k,b in [(0,1-f),(1,f)]:np.add.at(out,(iy,j+k),a*w[valid]*b)
 # small common receiver noise
 ims+=.12*noise((256,256))
 result=dict(pyramid=ims[0],stones=ims[1],pixels=rng.permutation(ims[0].ravel()).reshape(256,256),plain=noise((256,256)))
 if details:return result,dict(z=z,visible=visible,weights=weights,shuffled=shuffled,collisions=collisions,groundx=groundx,bright=sum(S>=16))
 return result
if __name__=='__main__':
 import csv
 with open('geometry.csv','w') as f:
  w=csv.writer(f);w.writerow('block stones bright16 area hiddenSurface hiddenGround multiRockBins pyramidRMS shuffledRMS energyRatio'.split())
  for i in range(48):
   a,d=make(i,True);vis=d['visible']
   assert np.array_equal(np.sort(abs(a['pyramid']).ravel()),np.sort(abs(a['pixels']).ravel()))
   rms=lambda x:np.sqrt(np.mean(abs(x)**2))
   w.writerow([i,len(stone),d['bright'],rock.sum(),sum((~vis)[rock]),sum((~vis)[~rock]),(d['groundx']>=2).sum(),rms(a['pyramid']),rms(a['stones']),rms(d['shuffled'][rock])/rms(d['weights'][rock])])
   if not i:np.savez_compressed('surface0.npz',**a,**d)
