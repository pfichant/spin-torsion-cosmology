"""Annihilation nœud (+1) / anti-nœud (-1) : champ O(3) SUPPOSÉ (PO-F2-8), équation d'onde relativiste
phi_tt = Lap(phi) - (|phi|^2-1) phi, symétrie de révolution : phi=(R cos f, R sin f, Z)(rho,z,t). Unités du modèle.
Contrôles : énergie totale (conservée hors couche absorbante), charge (degré), positions des zéros."""
import sys,numpy as np
from numba import njit,prange
H=.25;NR,NZ=320,640;DT=.1;D0=36.
r=(np.arange(NR)+.5)*H;z=(np.arange(NZ)-NZ/2+.5)*H;Rr,Zz=np.meshgrid(r,z,indexing='ij')
def init():
    T=np.arctan2(Rr,Zz+D0/2)-np.arctan2(Rr,Zz-D0/2);f=lambda s:np.tanh(s/2.)
    m=f(np.hypot(Rr,Zz+D0/2))*f(np.hypot(Rr,Zz-D0/2));return -np.sin(T)*m,-np.cos(T)*m
@njit(parallel=True,fastmath=True)
def acc(A,B,r,h,aA,aB):
    n,m=A.shape
    for i in prange(n):
        for j in range(m):
            jp=min(j+1,m-1);jm=max(j-1,0);ip=min(i+1,n-1)
            am=-A[0,j] if i==0 else A[i-1,j]; bm=B[0,j] if i==0 else B[i-1,j]
            fp=(r[i]+h/2)/r[i];fm=(r[i]-h/2)/r[i];p=A[i,j]**2+B[i,j]**2-1
            aA[i,j]=(fp*(A[ip,j]-A[i,j])-fm*(A[i,j]-am)+A[i,jp]+A[i,jm]-2*A[i,j])/h**2-A[i,j]/r[i]**2-p*A[i,j]
            aB[i,j]=(fp*(B[ip,j]-B[i,j])-fm*(B[i,j]-bm)+B[i,jp]+B[i,jm]-2*B[i,j])/h**2-p*B[i,j]
def dens(A,B,VA,VB):
    gA=np.gradient(A,H);gB=np.gradient(B,H);cin=.5*(VA**2+VB**2);return cin,cin+.5*(gA[0]**2+gA[1]**2+gB[0]**2+gB[1]**2+A**2/Rr**2)+.25*(A**2+B**2-1)**2
def charge(A,B):
    """degré sur une surface entourant la moitié z<0 (demi-cercle autour du zéro) par l'intégrale de sin(Theta)dTheta"""
    c=-D0/2;a=np.linspace(0,np.pi,400);i=np.clip((8*np.sin(a)/H-.5).round().astype(int),0,NR-1);j=((c+8*np.cos(a))/H+NZ/2-.5).round().astype(int);n=np.hypot(A[i,j],B[i,j]);x=B[i,j]/n;return -.5*(x[-1]-x[0])
if __name__=='__main__':
    A,B=init();VA=np.zeros_like(A);VB=np.zeros_like(B);aA=np.zeros_like(A);aB=np.zeros_like(A)
    w=np.maximum(Rr-(r[-1]-14),0)+np.maximum(np.abs(Zz)-(z[-1]-14),0);G=.06*(w/14)**2*3
    acc(A,B,r,H,aA,aB);S=[];q0=charge(A,B);inn=(np.hypot(Rr,Zz)<40)
    N=int(float(sys.argv[2])/DT)
    for k in range(N+1):
        if k%5==0:
            c,e=dens(A,B,VA,VB);m=np.hypot(A,B);ax=m[0];S.append((A.astype('f4'),B.astype('f4'),c.astype('f4')))
            if k%100==0: print(f't={k*DT:6.1f} E={2*np.pi*(e*Rr).sum()*H*H:9.2f} E(r<40)={2*np.pi*(e*Rr*inn).sum()*H*H:9.2f} min|phi|={ax.min():.3f} en z={z[ax.argmin()]:.2f}',flush=True)
        VA+=.5*DT*aA;VB+=.5*DT*aB;A=A+DT*VA;B=B+DT*VB;acc(A,B,r,H,aA,aB);VA+=.5*DT*aA;VB+=.5*DT*aB;VA*=np.exp(-G*DT*5);VB*=np.exp(-G*DT*5)
    print('charge initiale autour du nœud',round(q0,3))
    np.savez(sys.argv[1],A=np.array([s[0] for s in S]),B=np.array([s[1] for s in S]),K=np.array([s[2] for s in S]),dt=DT*5,h=H)
