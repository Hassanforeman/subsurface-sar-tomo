import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.fft import fft,fftshift,ifft,ifftshift
from scipy.ndimage import gaussian_filter,uniform_filter
def flow(a,b):
 y,x=np.gradient((a+b)*.5)
 def solve(d,w):
  def box(u):return uniform_filter(u,w,mode='reflect')
  xx,xy,yy=box(x*x),box(x*y),box(y*y)
  reg=.01*(xx+yy)+1e-9
  xx+=reg;yy+=reg
  dx,dy=box(x*d),box(y*d)
  return (yy*dx-xy*dy+1j*(xx*dy-xy*dx))/(xx*yy-xy*xy)
 u=solve(a-b,128)
 u+=solve(a-b-x*u.real-y*u.imag,(24,32))
 u=u[32:225,32:225]
 return u/np.maximum(1,2*abs(u))
def volume(im):
 im=im.astype('F');im/=np.sqrt(np.mean(abs(im)**2))
 s=fftshift(fft(im,axis=0),axes=0)
 a=[]
 for k in range(0,129,2):
  z=np.zeros_like(s);z[k:k+128]=s[k:k+128]
  a.append(abs(ifft(ifftshift(z,axes=0),axis=0)))
 h=np.stack([flow(m,n) for m,n in zip(a,a[4:])]).reshape(61,-1)
 w=(np.exp(-2j*np.pi*np.arange(8,31)[:,None]/8*np.arange(61)/60)*np.hanning(61)/30).astype('F')
 return gaussian_filter(np.hypot(abs(w@h),abs(w.conj()@h)).reshape(23,193,193),(0,2,2))
