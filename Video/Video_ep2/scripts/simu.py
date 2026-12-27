"""Transition de phase simplifiée (modèle A, Ginzburg-Landau dissipatif), boîte périodique N^3.
Champ à 3 composantes O(3) -> défauts ponctuels (hérissons, pi_2(S^2)) ; champ réel Z2 -> murs (pi_0).
Illustre le mécanisme de Kibble-Zurek : ces champs sont SUPPOSÉS, l'ECF ne les a pas encore dérivés (PO-F2-8).
python simu.py sortie.npz"""
import sys,numpy as np
from numba import njit,prange
N=128;DT=.08
@njit(parallel=True,fastmath=True)
def pas(F,G,eps):
    C=F.shape[0]
    for i in prange(N):
        a,b=(i+1)%N,(i-1)%N
        for j in range(N):
            c,d=(j+1)%N,(j-1)%N
            for k in range(N):
                e,f=(k+1)%N,(k-1)%N; r=0.
                for q in range(C): r+=F[q,i,j,k]**2
                for q in range(C):
                    x=F[q,i,j,k]; G[q,i,j,k]=x+DT*(F[q,a,j,k]+F[q,b,j,k]+F[q,i,c,k]+F[q,i,d,k]+F[q,i,j,e]+F[q,i,j,f]-6*x+x*(eps-r))
def charge(F):
    """charge topologique par cellule : somme des angles solides sur les 12 triangles du cube"""
    n=F/np.sqrt((F**2).sum(0)+1e-12); v=lambda a,b,c:np.roll(n,(-a,-b,-c),(1,2,3))
    def om(A,B,C):
        num=(A*np.cross(B,C,axis=0)).sum(0); den=1+(A*B).sum(0)+(B*C).sum(0)+(C*A).sum(0); return 2*np.arctan2(num,den)
    def face(a,b,c,d): return om(a,b,c)+om(a,c,d)
    q=0
    for x in(0,1): f=face(v(x,0,0),v(x,1,0),v(x,1,1),v(x,0,1)); q=q+(f if x else -f)
    for y in(0,1): f=face(v(0,y,0),v(0,y,1),v(1,y,1),v(1,y,0)); q=q+(f if y else -f)
    for z in(0,1): f=face(v(0,0,z),v(1,0,z),v(1,1,z),v(0,1,z)); q=q+(f if z else -f)
    return np.rint(q/4/np.pi).astype(int)
if __name__=='__main__':
    rg=np.random.default_rng(7); O=rg.normal(0,.05,(3,N,N,N)).astype('f4'); Z=rg.normal(0,.05,(1,N,N,N)).astype('f4'); o2=O.copy(); z2=Z.copy()
    P,M,nb=[],[],[]
    T=1500
    for s in range(T+1):
        if s%25==0:
            r=np.sqrt((O**2).sum(0)); P.append((np.clip(1-r,0,1)*255).astype('u1')); M.append((np.clip(1-np.abs(Z[0]),0,1)*255).astype('u1'))
            if s%250==0 and s: q=charge(O); nb.append((s,int((q>0).sum()),int((q<0).sum()),int(q.sum()))); print('pas',s,'hérissons +',nb[-1][1],'-',nb[-1][2],'somme',nb[-1][3],flush=True)
        e=min(-.4+1.4*s/250,1.); pas(O,o2,e); O,o2=o2,O
        if s<700: pas(Z,z2,e); Z,z2=z2,Z
    k=np.fft.fftfreq(N)*N; K=np.sqrt(k[:,None,None]**2+k[None,:,None]**2+k[None,None,:]**2); K[0,0,0]=1
    fl=[]
    for i in range(2):
        h=np.fft.ifftn(np.fft.fftn(rg.normal(size=(N,)*3))*K**-1.9*(K<40)*(K>1.5)).real; h/=h.std(); fl.append((np.clip(.5+.17*h,0,1)*255).astype('u1'))
    from scipy.ndimage import gaussian_filter as gf   # lissage d'affichage (1,2 maille) : évite le moirage
    np.savez(sys.argv[1],P=np.array([gf(x,.7,mode='wrap') for x in P]),M=np.array([gf(x,1.2,mode='wrap') for x in M]),F=np.array(fl),nb=np.array(nb))
