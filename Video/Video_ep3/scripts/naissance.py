"""Naissance d'un nœud : champ O(3) SUPPOSÉ (PO-F2-8), relaxation dphi/dt = Lap(phi)+(1-|phi|^2)phi depuis un désordre, boîte 72^3.
On suit une coupe passant par un défaut qui survit ; contrôle : charge topologique autour de ce défaut."""
import sys,numpy as np
from scipy.ndimage import gaussian_filter as gf,minimum_filter
N=72;dt=.1;PAS=400;r=np.random.default_rng(int(sys.argv[2]));p=np.stack([gf(r.normal(size=(N,)*3),1.,mode='wrap') for _ in range(3)]);p*=.12/p.std();H=[]
for k in range(PAS+1):
    if k%4==0: H.append(p.astype('f4').copy())
    L=sum(np.roll(p,s,a) for a in(1,2,3) for s in(1,-1))-6*p;p=p+dt*(L+(1-(p**2).sum(0))*p)
m=np.sqrt((p**2).sum(0));c=np.argwhere((m==minimum_filter(m,7,mode='wrap'))&(m<.45))
def charge(q,c,R=4):
    t=(np.arange(60)+.5)*np.pi/60;f=np.arange(120)*np.pi/60;T,F=np.meshgrid(t,f,indexing='ij');from scipy.ndimage import map_coordinates as mc
    P=[c[0]+R*np.sin(T)*np.cos(F),c[1]+R*np.sin(T)*np.sin(F),c[2]+R*np.cos(T)];v=np.stack([mc(q[a],P,order=1,mode='grid-wrap') for a in range(3)]);v/=np.sqrt((v**2).sum(0));vt=np.gradient(v,axis=1);vf=(np.roll(v,-1,2)-np.roll(v,1,2))/2;return (v*np.cross(vt,vf,axis=0)).sum()/4/np.pi
Q=[(charge(p,x),tuple(x)) for x in c];print('défauts restants',[(round(q,2),x) for q,x in Q])
print('nœuds',sum(q>.5 for q,_ in Q),'anti-nœuds',sum(q<-.5 for q,_ in Q))
g=np.array([v for v in np.ndindex(9,9,9)])-4;g=g[(np.linalg.norm(g,axis=1)>2)&(np.linalg.norm(g,axis=1)<4.3)];rad=g/np.linalg.norm(g,axis=1)[:,None]
def rot(x):   # rotation globale du champ (orientation interne : simple convention) qui l'aligne au mieux sur la direction radiale
    f=p[:,(g[:,0]+x[0])%N,(g[:,1]+x[1])%N,(g[:,2]+x[2])%N].T;f=f/np.linalg.norm(f,axis=1)[:,None];U,S,Vt=np.linalg.svd(f.T@rad);R=Vt.T@np.diag([1,1,np.sign(np.linalg.det(Vt.T@U.T))])@U.T;return R,((f@R.T)*rad).sum(1).mean()
q,x=max([a for a in Q if a[0]>.9],key=lambda a:rot(a[1])[1]);R,al=rot(x);print('alignement radial moyen',round(al,2));H=np.einsum('ab,kbxyz->kaxyz',R,np.stack(H));H=np.roll(H,[N//2-v for v in x],(2,3,4))[:,:,:,:,N//2]      # coupe z = z0, défaut au centre
np.savez(sys.argv[1],H=H,q=q);print('retenu',round(q,3),H.shape)
