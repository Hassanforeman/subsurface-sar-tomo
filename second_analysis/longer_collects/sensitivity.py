from run import *
import run
if __name__=='__main__':
 for label,den,power in [('phase65535',65535,4),('power2',65536,2)]:
  orig=read
  def alt(s,k):
   x,y=np.load(data/'ICEYE_Khafre.npy').astype(float).transpose(2,0,1)
   z=(x/x.mean())**power*np.exp((2j*np.pi/den)*y)
   return (z/np.sqrt(np.mean(abs(z)**2))).astype('complex64')
  run.read=alt;run.prepare(1)
  print(label,run.b,flush=True)
  with mp.Pool(5) as pool:
   np.savetxt(f'results/{label}.csv',pool.map(simulate,[(1,j) for j in range(250)]),delimiter=',')
