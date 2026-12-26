"""Séquence supernova : 285 images (9,5 s), raccordée à l'image de base 165 (t = 5,5 s) de render.py.
python supernova.py donnees sortie debut fin pas
Cœur qui s'effondre (vue en coupe) -> onde de choc -> éjection (loi d'expansion choisie pour l'affichage) -> trou noir au centre. Dessin illustratif, pas une simulation."""
import sys
data,out,F0,F1,FS=sys.argv[1:6]; W,H=1920,1080
sys.argv=['render.py',data,out,str(W),str(H),'0','0','1']
import numpy as np, numba as nb, cv2, render as R
from render import ss,TH,tri,table,bh,up,post,noise,sky,RR,hw,hh
TC=3.0; D=3.; RE=1.06   # sortie du choc (s), distance de la caméra, rayon de l'étoile (unités de la scène)
@nb.njit(fastmath=True,cache=True)
def ejecta(W,H,TH,Re,tau,heat,noise):
    """couleur et opacité des couches éjectées ; la texture suit la matière (coordonnées r/Re)"""
    I=np.zeros((H,W,3),np.float32); A=np.zeros((H,W),np.float32); NS=130; D=3.
    for j in range(H):
        for i in range(W):
            x=(2*(i+.5)/W-1)*TH*W/H; y=(1-2*(j+.5)/H)*TH; l=np.sqrt(1+x*x+y*y); dx=1/l;dy=x/l;dz=y/l
            B=D*dx; q=Re*Re-D*D+B*B
            if q<=0: continue
            q=np.sqrt(q); s0=max(B-q,.05); ds=(B+q-s0)/NS
            hs=np.sin(i*12.9898+j*78.233)*43758.5453; hs-=np.floor(hs); T=1.; r=g=b=0.
            for m in range(NS):
                S=s0+(m+hs)*ds; px=(-D+dx*S)/Re; py=dy*S/Re; pz=dz*S/Re; rr=np.sqrt(px*px+py*py+pz*pz)+1e-4
                rb=rr*(1+.10*tri(noise,px/rr*.22+.2,py/rr*.22+.5,pz/rr*.22+.8))   # bord bosselé
                if rb>1: continue
                n1=tri(noise,px*.33+.1,py*.33+.4,pz*.33+.7); n2=tri(noise,px*.95+.6,py*.95+.2,pz*.95+.3)
                f=np.exp(-((n1+.45*n2)/.22)**2)                                   # nappes et filaments
                sh=min(max((rb-.30)/.35,0.),1.)*min((1-rb)/.10,1.)
                d=(.04+f)*(.12+sh)*min((S/.9)**2,1.)
                al=1-np.exp(-tau*d*ds/Re); e=al*T
                c=min(max(.5+.55*n2+1.6*(rb-.72),0.),1.)                          # rouge/orange dedans, bleu-vert dehors
                r+=e*(heat+(1-c)*1.25+c*.22); g+=e*(.86*heat+(1-c)*.40+c*.62); b+=e*(.74*heat+(1-c)*.16+c*.85); T*=1-al
                if T<.004: break
            I[j,i,0]=r;I[j,i,1]=g;I[j,i,2]=b;A[j,i]=1-T
    return I,A
def fond(t,R0,br):
    """étoile ou trou noir : mêmes formules que render.frame pour t < 9,6 (raccord exact)"""
    r0=42-6*ss(0,5.5,t); r0=r0*np.exp(-np.log(r0/5.)*ss(5.2,9.6,t)); tm=np.arctan(TH*np.hypot(1,W/H))*1.01
    ty,ph,em=table(r0,R0,tm,7000)
    return bh(W,H,TH,ty,ph,em,tm,.3+.035*t,R0,br,.35+1.5*ss(2,5.2,t),t,sky,noise)
def frame(s):
    t=s-4.; av=s<TC
    I=fond(t,14. if av else 2.002,1. if av else 0.)
    if av:
        o=ss(.9,1.5,s); w=o/(1+np.exp(np.clip((RR-.215)/.012,-30,30)))[...,None]
        x=ss(1.5,2.65,s); rc=.105*(1-x)**1.3+.012
        co=np.exp(-(RR/.13)**2)[...,None]*np.array([1.1,.42,.12],'f4')*.8+.06*np.array([1,.35,.1],'f4')
        co=co+(3+9*x)/(1+np.exp(np.clip((RR-rc)/(rc*.12),-30,30)))[...,None]*np.array([.75,.88,1.],'f4')
        I=I*(1-w)+co*w
        k=np.clip((s-2.65)/(TC-2.65),0,1)
        if k>0: # onde de choc du cœur vers la surface
            rs=.012+.37*k**1.4; I=I+(8*k**.6/(1+np.exp(np.clip((RR-rs)/(rs*.10),-30,30))))[...,None]*np.array([1,.93,.85],'f4')
    else:
        u=s-TC; Re=RE*(1+.42*(1-np.exp(-u/.45))+.17*u); tau=45*np.exp(-u/.42)+5.5*np.exp(-u/2.2)
        E,A=ejecta(hw,hh,TH,Re,tau,3.2*np.exp(-u/.30)+.10*np.exp(-u/1.5),noise)
        E=up(cv2.GaussianBlur(E,(0,0),1.2)); A=np.clip(up(cv2.GaussianBlur(A,(0,0),1.2)),0,1)[...,None]
        am=(1.15+4*np.exp(-u/.22))*(1-ss(4.4,6.4,u)); A=A*(1-ss(4.4,6.4,u))
        I=I*(1-A)+E*am
        I=I+(1.6*np.exp(-u/.9)*(.05/(RR+.06))**1.3)[...,None]*np.array([1,.75,.5],'f4')*(1-ss(4.4,6.4,u))
    # éclair : inonde tout le champ (une seule montée, puis décroissance)
    fl=11*ss(TC-.22,TC+.08,s)*np.exp(-max(s-TC-.14,0)/.36)
    if fl>.004: I=I+(fl*(.25/(RR+.25))**1.35)[...,None]*np.array([1,.95,.90],'f4')
    return I.astype('f4')
if __name__=='__main__':
    for f in range(int(F0),int(F1),int(FS)):
        if R.os.path.exists(f'{out}/{f:05d}.png'): continue
        cv2.imwrite(f'{out}/{f:05d}.png',post(frame(f/R.RAL/30),9000+f/R.RAL)[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
