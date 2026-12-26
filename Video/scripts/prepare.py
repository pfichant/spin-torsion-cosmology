"""Precalcule: ciel etoile, bruit plasma, toile cosmique (Zel'dovich), galaxies."""
import sys, numpy as np, numba as nb
from scipy import fft, ndimage as ndi
out=sys.argv[1]; N=256; rng=np.random.default_rng(7)
k=np.fft.fftfreq(N)*N; kz=np.fft.rfftfreq(N)*N
K2=(k[:,None,None]**2+k[None,:,None]**2+kz[None,None,:]**2).astype('f4'); K2[0,0,0]=1; K=np.sqrt(K2)
def field(P):
    w=fft.rfftn(rng.standard_normal((N,N,N),dtype='f4'),workers=4)
    w*=np.sqrt(P); w[0,0,0]=0; return w
def real(w): return fft.irfftn(w,s=(N,N,N),workers=4).astype('f4')
n=real(field(K**-3.4*(K>2))); n/=n.std(); np.save(out+'/noise.npy',n)
# spectre de type matiere noire froide (forme approchee), lisse a petite echelle
w=field(K/(1+(K/5)**1.5)**2.9*np.exp(-(K/45)**2))
d=real(w); w/=d.std()
psi=[real(1j*kk*w/K2)*N/(2*np.pi)*(2*np.pi) /(2*np.pi) for kk in (k[:,None,None],k[None,:,None],kz[None,None,:])]
@nb.njit(fastmath=True)
def cic(px,py,pz,D,N):
    r=np.zeros((N,N,N),np.float32)
    for i in range(N):
        for j in range(N):
            for l in range(N):
                x=(i+D*px[i,j,l])%N;y=(j+D*py[i,j,l])%N;z=(l+D*pz[i,j,l])%N
                a=int(x);b=int(y);c=int(z);fx=x-a;fy=y-b;fz=z-c
                for u in range(2):
                    for v in range(2):
                        for t in range(2):
                            r[(a+u)%N,(b+v)%N,(c+t)%N]+=(fx if u else 1-fx)*(fy if v else 1-fy)*(fz if t else 1-fz)
    return r
st=[]
for D in (.25,.6,1.0,1.4):
    r=ndi.gaussian_filter(cic(*psi,D,N),.7,mode='wrap'); st.append(np.log1p(r).astype('f4')); print(D,r.mean(),r.max())
np.save(out+'/web.npy',np.stack(st))
pk=(r==ndi.maximum_filter(r,5,mode='wrap'))&(r>np.percentile(r,97)); p=np.argwhere(pk); m=r[pk]
o=np.argsort(-m)[:6000]; np.save(out+'/gal.npy',np.c_[p[o]/N,m[o]/m.max()].astype('f4')); print('galaxies',len(o))
# ciel 8192x4096
H,W=4096,8192; sky=np.zeros((H,W,3),'f4')
ns=60000; z=rng.uniform(-1,1,ns); ph=rng.uniform(0,W,ns); y=np.arccos(z)/np.pi*H
f=.12*rng.pareto(1.25,ns)+.05; f=np.minimum(f,30); T=rng.uniform(0,1,ns)
c=np.c_[1.15-.5*T,np.full(ns,.9),.6+.7*T]
xx,yy=np.meshgrid(np.arange(-4,5),np.arange(-4,5))
for i in range(ns):
    a=int(ph[i]);b=int(y[i]); s=max(np.sin(np.pi*y[i]/H),.05)
    g=np.exp(-(((xx-(ph[i]-a))*s)**2+(yy-(y[i]-b))**2)/(2*.75**2))
    np.add.at(sky,((b+yy)%H,(a+xx)%W),(g*f[i])[...,None]*c[i])
la=np.linspace(0,np.pi,1024)[:,None];lo=np.linspace(0,2*np.pi,2048,endpoint=False)[None]
v=np.stack([np.sin(la)*np.cos(lo),np.sin(la)*np.sin(lo),np.cos(la)*np.ones_like(lo)])
q=ndi.map_coordinates(n,(v*.3%1)*N,order=1,mode='wrap'); q2=ndi.map_coordinates(n,((v*.23+.4)%1)*N,order=1,mode='wrap')
band=np.exp(-((v[2]*.8+v[0]*.45+.1)/.3)**2)
neb=np.exp(.8*q)*band; ne=np.stack([neb*.040*np.exp(.4*q2),neb*.030,neb*.045*np.exp(-.4*q2)],-1)
sky+=np.stack([ndi.zoom(ne[...,i],4,order=1) for i in range(3)],-1); np.save(out+'/sky.npy',sky.astype('f4'))
