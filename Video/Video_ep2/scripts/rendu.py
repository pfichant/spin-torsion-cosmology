"""python rendu.py simu.npz sortie.mp4 image_debut image_fin langue   (ou sortie .png avec une seule image)"""
import os,sys,subprocess,numpy as np,cv2
from numba import njit
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from textes import *
from rythme import scenario
cv2.setNumThreads(1)
W,H,FPS=1920,1080,30; w2,h2=480,270
D=np.load(sys.argv[1]); P,M,FL=D['P'],D['M'],D['F']; N=P.shape[1]; LG=sys.argv[5] if len(sys.argv)>5 else 'fr'
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','polices','DejaVuSans%s.ttf'); F=lambda s,b=0:ImageFont.truetype(FD%('-Bold' if b else ''),s)
f1,f2,f3,f4=F(34),F(20,1),F(26),F(30,1)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(max((x-a)/(b-a),0),1)); fen=lambda a,b,t,d=.8:ss(a,a+d,t)*(1-ss(b-d,b,t))
C=lambda *c:np.array(c,'f4')
@njit(fastmath=True,cache=True)
def lancer(V,ox,oy,oz,R,fov,w,h,pas,n,L,dd):
    """intégration le long du rayon de 3 volumes périodiques (interpolation trilinéaire)"""
    out=np.zeros((h,w,3),np.float32); K=V.shape[0]
    for j in range(h):
        for i in range(w):
            x=(i-w/2+.5)/(w/2)*fov; y=(j-h/2+.5)/(w/2)*fov; m=1/np.sqrt(x*x+y*y+1)
            dx=(R[0,0]*x+R[0,1]*y+R[0,2])*m; dy=(R[1,0]*x+R[1,1]*y+R[1,2])*m; dz=(R[2,0]*x+R[2,1]*y+R[2,2])*m
            jt=(52.9829189*((.06711056*i+.00583715*j)%1.))%1.
            for s in range(n):
                r=dd+(s+jt)*pas; a=ox+dx*r; b=oy+dy*r; c=oz+dz*r
                ia,ib,ic=int(np.floor(a)),int(np.floor(b)),int(np.floor(c)); fa,fb,fc=a-ia,b-ib,c-ic
                g=np.exp(-r/L)*min(1.,s/10.)
                for u in range(2):
                    ua=(fa if u else 1-fa); A=(ia+u)%K
                    for v in range(2):
                        ub=ua*(fb if v else 1-fb); B=(ib+v)%K
                        for q in range(2):
                            p=ub*(fc if q else 1-fc)*g; E=(ic+q)%K
                            out[j,i,0]+=p*V[A,B,E,0]; out[j,i,1]+=p*V[A,B,E,1]; out[j,i,2]+=p*V[A,B,E,2]
    return out*pas
def rot(a,b): ca,sa,cb,sb=np.cos(a),np.sin(a),np.cos(b),np.sin(b); return np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])@np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]])
def snap(X,s):
    s=min(max(s,0),len(X)-1.001); i=int(s); f=s-i; return X[i].astype('f4')*(1-f)/255+X[i+1].astype('f4')*f/255
def volume(t,sp,sm,ap,am,af,zoom=1.):
    """ap points, am murs, af fluide ; sp, sm : indices de cliché"""
    V=np.zeros((N,N,N,3),'f4')
    if ap>0: p=snap(P,sp); V[...,0]=np.clip((p-.13)/.35,0,1)**1.5*ap*np.clip(1.15-1.3*p.mean(),0,1)**3
    if am>0: m=snap(M,sm); V[...,1]=np.clip((m-.2)/.38,0,1)**2*am*np.clip(1.15-1.3*m.mean(),0,1)**3
    if af>0:
        k=.5+.5*np.sin(t*.25); f=FL[0].astype('f4')*k/255+np.roll(FL[1],int(t*1.5),0).astype('f4')*(1-k)/255; V[...,2]=np.clip((f-.42)*2.6,0,1)**1.6*af
    I=lancer(V,20+2.2*t,40+.8*t,64+1.1*t,rot(.4+.05*t,.18*np.sin(.09*t)),.75*zoom,w2,h2,1.1,75,38.,4.)
    I=cv2.GaussianBlur(I,(0,0),.7); I=np.stack([cv2.resize(I[...,i],(W,H),interpolation=cv2.INTER_CUBIC) for i in range(3)],-1); I=np.maximum(I,0)
    return I[...,:1]*C(.55,.8,1.3)+I[...,1:2]*C(.5,.32,1.15)*.32+I[...,2:]*C(1.,.55,.2)*.095
rg=np.random.default_rng(3); cx=rg.uniform(0,W,900);cy=rg.uniform(0,H,900);cb=np.minimum(rg.pareto(2,900)*.16+.08,1.2)
ET0=np.zeros((H,W),'f4')
for x,y,b in zip(cx,cy,cb): cv2.circle(ET0,(int(x*8),int(y*8)),8,float(b),-1,cv2.LINE_AA,3)
ETO=ET0[...,None]*C(.8,.9,1.)
yy,xx=np.mgrid[0:H,0:W].astype('f4')
def splat(x,y,p,s,larg=W,haut=H):
    im=np.zeros(larg*haut,'f4'); i=np.floor(x).astype(int);j=np.floor(y).astype(int);ok=(i>=0)&(i<larg)&(j>=0)&(j<haut)
    im=np.bincount(j[ok]*larg+i[ok],weights=p[ok],minlength=larg*haut).reshape(haut,larg).astype('f4'); return cv2.GaussianBlur(im,(0,0),s) if s else im
# hérisson
def champ(x,y,z,d):
    """Direction du champ d'une paire nœud (z=-d/2, N=+1) / anti-nœud (z=+d/2, N=-1), axe z.
    Theta = theta1 - theta2 ; une torsion alpha(z) rend l'anti-nœud radial rentrant. d -> 0 : champ uniforme."""
    r=np.hypot(x,y); T=np.arctan2(r,z+d/2)-np.arctan2(r,z-d/2); q=np.clip(z/max(d,1e-6)+.5,0,1); al=np.pi*q*q*(3-2*q); p=np.arctan2(y,x)+al
    return -np.sin(T)*np.cos(p),-np.sin(T)*np.sin(p),-np.cos(T)
def amp(u): return (u*u+2)/(u*np.sqrt(u*u+4))
TE=6.3;U0=.35
def paire(t,e):
    s=150.; d=5.6*(1-ss(42.8,47.2,t)); im=np.zeros((H,W,3),'f4'); cy=490; vis=1-ss(46.9,47.3,t)
    for Y in np.arange(cy-300,cy+331,60):
        for X in np.arange(60,W-30,60):
            x=(cy-Y)/s; z=(X-W/2)/s; a,b,c=champ(x,1e-9,z,d); r1=np.hypot(x,z+d/2);r2=np.hypot(x,z-d/2)
            if min(r1,r2)<.16 and vis>.5: continue
            k1=np.exp(-r1/.95)*vis;k2=np.exp(-r2/.95)*vis; col=.16*C(.8,.85,1.)+.85*k1*C(.4,.75,1.35)+.85*k2*C(1.35,.6,.25)
            dx,dy=21*c,-21*a
            if dx*dx+dy*dy<9: continue
            cv2.arrowedLine(im,(int((X-dx)*8),int((Y-dy)*8)),(int((X+dx)*8),int((Y+dy)*8)),tuple(float(v) for v in col),2,cv2.LINE_AA,3,.35)
    for sg,co in((-1,C(.6,.85,1.3)),(1,C(1.35,.7,.35))):
        q=np.hypot(xx-(W/2+sg*d/2*s),yy-cy); im+=((1.3*np.exp(-(q/17)**2)+.22*np.exp(-q/50))*vis)[...,None]*co
    u=t-47.1
    if u>0: q=np.hypot(xx-W/2,yy-cy); im+=(.55*np.exp(-u*1.6)*np.exp(-((q-420*u)/(26+45*u))**2)*min(u/.25,1))[...,None]*C(1.,.85,.7)
    return im*e
rs_=np.random.default_rng(8); PA=rs_.uniform([170,190],[1750,820],(34,2)); PB=PA+rs_.normal(0,75,(34,2)); TP=rs_.uniform(49,52.6,34); PS=rs_.uniform([260,240],[1660,780],(6,2))
def surplus(t,e):
    im=ETO*.3; pts=[]
    for a,b,tp in zip(PA,PB,TP):
        m=(a+b)/2; q=1-ss(tp-1.2,tp,t); v=1-ss(tp-.15,tp+.1,t); pts+=[(m+(a-m)*q,v,0),(m+(b-m)*q,v,1)]
        u=t-tp
        if 0<u<1: c=np.zeros((H,W),'f4'); cv2.circle(c,(int(m[0]),int(m[1])),int(8+60*u),.4*(1-u),3,cv2.LINE_AA); im=im+c[...,None]*C(1.,.85,.7)
    pts+=[(p,1.,0) for p in PS]
    for ch,co in((0,C(.6,.85,1.3)),(1,C(1.35,.7,.35))):
        c=np.zeros((H,W),'f4')
        for p,v,k_ in pts:
            if k_==ch and v>0: cv2.circle(c,(int(p[0]*8),int(p[1]*8)),72,float(v),-1,cv2.LINE_AA,3)
        im=im+(c+cv2.GaussianBlur(c,(0,0),10)*1.2)[...,None]*co
    return im*e
def anneau(t,e):
    """d'après F2 fig. 16 : Kerr extrémal, anneau a = r_s/2, ergosphère r = m(1+|sin theta|), horizon en pointillés (absent)"""
    cx,cy,m=700,480,150.; X=xx-cx;Y=yy-cy; r=np.hypot(X,Y); st=np.abs(X)/np.maximum(r,1); re=m*(1+st); a=np.arctan2(Y,X)
    I=ETO*.3+(.05*(r<re)+.5*np.exp(-((r-re)/2.)**2))[...,None]*C(.45,.7,1.2)+(.6*np.exp(-((r-2*m)/1.6)**2)*(np.sin(a*26)>0))[...,None]*C(.75,.78,.85)
    p=np.linspace(0,2*np.pi,241); im=np.zeros((H,W,3),'f4'); Q=np.stack([cx+m*np.cos(p),cy+.32*m*np.sin(p)],1)
    for i in range(240):
        c=.55+.75*(.5+.5*np.cos(p[i]*3-3.2*t))**3; cv2.line(im,tuple(np.int32(Q[i]*8).tolist()),tuple(np.int32(Q[i+1]*8).tolist()),(1.3*c,.42*c,.5*c),6,cv2.LINE_AA,3)
    for h in(0,2.094,4.189):
        p2=np.linspace(h+.5*t,h+.5*t+1.1,30); L=np.int32(np.stack([cx+1.5*m*np.cos(p2),cy+.48*m*np.sin(p2)],1)*8); cv2.polylines(im,[L[:-3]],False,(.4,.65,1.),3,cv2.LINE_AA,3); cv2.arrowedLine(im,tuple(L[-9].tolist()),tuple(L[-1].tolist()),(.4,.65,1.),3,cv2.LINE_AA,3,.5)
    return (I+im+cv2.GaussianBlur(im,(0,0),9)*.8)*e
rl=np.random.default_rng(21); FO=np.zeros((H+400,W+400),'f4')
for x,y,b,g in zip(rl.uniform(0,W+400,1500),rl.uniform(0,H+400,1500),np.minimum(rl.pareto(1.6,1500)*.3+.15,1.6),rl.uniform(1,2.6,1500)): cv2.circle(FO,(int(x*8),int(y*8)),int(8*g),float(b),-1,cv2.LINE_AA,3)
NB=cv2.resize(cv2.GaussianBlur(rl.normal(size=(74,116)).astype('f4'),(0,0),5),(W+400,H+400),interpolation=cv2.INTER_CUBIC); NB=np.clip(NB/NB.std()*.09+.1,0,.4)
FOND=(cv2.GaussianBlur(FO,(0,0),1.1)*1.3+cv2.GaussianBlur(FO,(0,0),5)*.8)[...,None]*C(.9,.95,1.1)+NB[...,None]*C(.35,.4,.9)
def lentille(t,e):
    """image d'un ciel derrière une lentille ponctuelle : beta = theta - theta_E^2/theta (theta_E très agrandi)"""
    x0=560+130*(t-71.2); y0=470; TEp=115.; X=xx-x0;Y=yy-y0; q=1-TEp**2/np.maximum(X*X+Y*Y,1.)
    I=cv2.remap(FOND,(x0+X*q+200).astype('f4'),(y0+Y*q+200).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    d=np.hypot(X,Y); return (I*np.clip((d-8)/10,0,1)[...,None]+(.9*np.exp(-((d-13)/2.2)**2))[...,None]*C(1.2,.45,.5))*e
def planete(t,e):
    I=ETO*.3; im=np.zeros((H,W,3),'f4'); ir=ss(83.2,84.6,t)
    X,Y=xx-500,yy-310; d=np.hypot(X,Y); z=np.sqrt(np.maximum(1-(d/78)**2,0)); l=np.clip((X*-.5-Y*.45)/78+z*.6,0,1)
    I=I+((d<78)*(.06+.5*l*(.85+.15*np.sin(Y/9))))[...,None]*C(.75,.8,.9)+(ir*(.75*np.exp(-np.maximum(d-70,0)/38)))[...,None]*C(1.2,.28,.12)
    g=np.random.default_rng(5).normal(0,34,(36,2)); a=.25*t; g=g@np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])
    for p in g: cv2.circle(im,(int((1420+p[0])*8),int((310+p[1])*8)),32,(.35,.6,1.),1,cv2.LINE_AA,3)
    v=np.linspace(-16,16,200); h=-16+32*ss(77.6,82.5,t)
    for x0 in(500,1420):
        cv2.rectangle(im,(x0-260,500),(x0+260,770),(.25,.28,.33),2,cv2.LINE_AA); q=v<=h
        pt=np.stack([x0+v/16*260,752-(amp(np.hypot(U0,v/TE))-1)/2.2*232],1)
        if q.sum()>1: cv2.polylines(im,[np.int32(pt[q]*8)],False,(1.,.85,.45),4,cv2.LINE_AA,3)
    return (I+im)*e
k=np.arange(150)+.5; ph=np.arccos(1-2*k/150); th=np.pi*(1+5**.5)*k; SPH=np.stack([np.cos(th)*np.sin(ph),np.cos(ph),np.sin(th)*np.sin(ph)],1)
def herisson(t,e):
    im=np.zeros((H,W,3),'f4'); R=rot(.35*t,.35); g=[]
    for r in(.38,.72,1.1): 
        A=SPH@R.T*r; Bp=SPH@R.T*(r+.2); g+=[(a[2],a,b,r) for a,b in zip(A,Bp)]
    pj=lambda v:(int((W/2+345*v[0]*3.2/(3.2+v[2]))*8),int((490+345*v[1]*3.2/(3.2+v[2]))*8))
    for z,a,b,r in sorted(g,key=lambda q:-q[0]):
        c=(.75-.38*z)*np.exp(-.55*(r-.38)); col=(.35*c,.65*c,1.1*c); cv2.arrowedLine(im,pj(a),pj(b),tuple(float(x) for x in col),2,cv2.LINE_AA,3,.35)
    yy,xx=np.mgrid[0:H,0:W]; d=np.hypot(xx-W/2,yy-490); im+=(1.6*np.exp(-(d/26)**2)+.35*np.exp(-d/75))[...,None]*C(.8,.92,1.2); return (im+cv2.GaussianBlur(im,(0,0),7)*.6)*e
# galaxie et halo pseudo-isotherme rho0/(1+(r/Rs)^2) (F2) coupé à R=9 Rs
n=60000; ra=rg.exponential(1.,n); ph0=rg.uniform(0,2*np.pi,n); br=np.floor(rg.uniform(0,2,n))*np.pi; an=np.where(rg.uniform(size=n)<.62,br+2.1*np.log(ra+.25)+rg.normal(0,.28,n),ph0); zg=rg.normal(0,.05,n)
rr=np.linspace(0,9,4000); cdf=np.cumsum(rr**2/(1+rr**2)); rh=np.interp(rg.uniform(size=2600),cdf/cdf[-1],rr); u=rg.normal(size=(2600,3)); u/=np.linalg.norm(u,axis=1)[:,None]; HA=u*rh[:,None]*.62
def galaxie(t,e,app):
    R=rot(0,-1.05); a=an+.05*t*2/(ra+.6); X=np.stack([ra*np.cos(a),zg,ra*np.sin(a)],1)@R.T; s=150
    g=splat(W/2+s*X[:,0],480+s*X[:,1],np.full(n,.3),1.3); b=splat(W/2+s*X[:,0],480+s*X[:,1],np.exp(-ra*1.2),9)
    a=.03*t; Y=HA@rot(a,0).T@R.T; vis=np.clip(app*1.3-rh/9,0,.3)/.3
    h=splat(W/2+s*Y[:,0],480+s*Y[:,1],vis*18,1.5); hh=splat(W/2+s*Y[:,0],480+s*Y[:,1],vis*150,26)
    return (g[...,None]*C(.85,.85,1.)+b[...,None]*C(1.,.8,.5)*2.2+h[...,None]*C(.4,.7,1.3)+hh[...,None]*C(.12,.28,.6))*e
def macro(t,e):
    d=np.hypot(xx-W/2,yy-480); a=np.arctan2(yy-480,xx-W/2)+.12*t; I=ETO*.8*np.clip((d-150)/12,0,1)[...,None]
    I=I+(np.exp(-((d-150)/2.2)**2)*(np.sin(a*22)>-.1)*(1+.0*t))[...,None]*C(1.2,.65,.2)+(.12*np.exp(-np.abs(d-150)/60)*(d>150))[...,None]*C(1.,.5,.15); return I*e
def corde(t,e):
    x=np.linspace(260,1660,300); y=480+60*np.sin(x/190+.9*t)+22*np.sin(x/71-1.3*t); im=np.zeros((H,W),'f4'); q=1-.75*ss(53,56.5,t)
    for i in range(0,299,6): cv2.line(im,(int(x[i]*8),int(y[i]*8)),(int(x[min(i+3,299)]*8),int(y[min(i+3,299)]*8)),float(q),3,cv2.LINE_AA,3)
    return ((im+cv2.GaussianBlur(im,(0,0),8)*.8)[...,None]*C(.75,.75,.85)+ETO*.5)*e
def expansion(t):
    """galaxies qui s'éloignent (illustratif), pour le fluide 3D"""
    r=np.random.default_rng(11); p=r.uniform(-1,1,(260,2)); s=.55*np.exp(.045*(t-73)); x=W/2+p[:,0]*W*s; y=500+p[:,1]*W*s*.75
    return splat(x,y,r.uniform(20,60,260),2.2)[...,None]*C(1.,.95,.85)+splat(x,y,np.full(260,220.),7)[...,None]*C(.6,.6,.8)
def roman(t,e):
    """microlentille ponctuelle de Paczynski, t_E = 6,3 h (agrégat, lambda = 36), u0 = 0,35 choisi"""
    q=np.clip((t-95.5)/11,0,1); h=-16+32*q; A=amp(np.hypot(U0,h/TE)); I=ETO*.35; X,Y=500,430
    d=np.hypot(xx-X,yy-Y); I=I+((1.2*np.exp(-(d/(15))**2)+.10*np.exp(-d/38))*A)[...,None]*C(1.,.9,.7)
    lx,ly=X+h/TE*150,Y-U0*150; dl=np.hypot(xx-lx,yy-ly); I=I*(1-np.exp(-(dl/9)**4))[...,None]+(np.exp(-((dl-11)/2)**2)*.7)[...,None]*C(.4,.7,1.3)
    im=np.zeros((H,W,3),'f4'); gx=lambda v:1000+(v+16)/32*740; gy=lambda a:690-(a-1)/2.4*420
    cv2.rectangle(im,(1000,230),(1740,690),(.25,.28,.33),2,cv2.LINE_AA)
    v=np.linspace(-16,16,400); pt=np.stack([gx(v),gy(amp(np.hypot(U0,v/TE)))],1); m=v<=h
    cv2.polylines(im,[np.int32(pt*8)],False,(.16,.18,.22),2,cv2.LINE_AA,3)
    if m.sum()>1: cv2.polylines(im,[np.int32(pt[m]*8)],False,(1.,.85,.45),4,cv2.LINE_AA,3)
    cv2.circle(im,(int(gx(h)*8),int(gy(A)*8)),64,(1.2,1.1,.8),-1,cv2.LINE_AA,3); return (I+im)*e
def litebird(t,e):
    im=np.zeros((H,W,3),'f4'); a=.42*ss(116.5,121.5,t) # angle fortement exagéré
    for i in range(9):
        for j in range(7):
            x=190+80*i;y=250+80*j; b=.6*np.sin(i*.9+.4*j)+.5*np.cos(j*1.1-.3*i); f=ss(190,830,x)
            for g,c in((b,(.22,.25,.3)),(b+a,(.55,.8,1.3))): dx,dy=27*np.cos(g),27*np.sin(g); cv2.line(im,(int((x-dx)*8),int((y-dy)*8)),(int((x+dx)*8),int((y+dy)*8)),c,3,cv2.LINE_AA,3)
    X=lambda v:1010+v/.5*720
    cv2.rectangle(im,(1010,560),(int(X(.1)),600),(.75,.2,.16),-1); cv2.rectangle(im,(int(X(.1)),560),(1730,600),(.16,.3,.22),-1); cv2.rectangle(im,(1010,560),(1730,600),(.5,.55,.6),2)
    for v,s,y in((.30,.11,400),(.215,.074,480)): cv2.line(im,(int(X(v-s)),y),(int(X(v+s)),y),(.8,.85,.9),3,cv2.LINE_AA); cv2.circle(im,(int(X(v)),y),9,(1.1,1.1,1.1),-1,cv2.LINE_AA)
    cv2.line(im,(int(X(.35)),520),(int(X(.35)),640),(1.1,.9,.35),4,cv2.LINE_AA); return im*e
zg_=np.linspace(0,3,200); WZ=-.904-.153*zg_/(1+zg_); dX=lambda z:300+z/3*1320; dY=lambda w:480-(w+1)/.13*260
def desi(t,e):
    im=np.zeros((H,W,3),'f4'); cv2.rectangle(im,(300,200),(1620,760),(.25,.28,.33),2,cv2.LINE_AA)
    for x in range(300,1620,28): cv2.line(im,(x,int(dY(-1))),(min(x+16,1620),int(dY(-1))),(.45,.9,.7),3,cv2.LINE_AA)
    q=ss(130,134,t); m=max(2,int(200*q)); cv2.polylines(im,[np.int32(np.stack([dX(zg_),dY(WZ)],1)[:m]*8)],False,(1.1,.9,.35),5,cv2.LINE_AA,3); return im*e
def lab(d,x,y,s,f=f3,c=(225,230,240),al=255,a='mm'):
    if al>=1: d.text((x,y),tr(s,LG),font=f,fill=c+(int(al),),anchor=a)
def textes(img,t):
    p=Image.fromarray(img);d=ImageDraw.Draw(p,'RGBA')
    for a,b,s,(tag,c) in CAP:
        if a<=t<=b:
            al=int(255*min(1,(t-a)/.3,(b-t)/.3)); s,tag=tr(s,LG),tr(tag,LG); w=max(d.textlength(s,font=f1),d.textlength(tag,font=f2))/2+28; assert w<940,s
            d.rounded_rectangle((960-w,935,960+w,1032),14,fill=(0,0,0,int(al*.78))); d.text((960,959),tag,font=f2,fill=c+(al,),anchor='mm'); d.text((960,1000),s,font=f1,fill=(255,255,255,al),anchor='mm')
    for a,b,s in SEC:
        if a<=t<=b:
            al=int(255*min(1,(t-a)/.4,(b-t)/.4)); s=tr(s,LG); w=d.textlength(s,font=f4); d.rounded_rectangle((60,44,100+w,100),12,fill=(0,0,0,int(al*.7)),outline=(150,215,255,al),width=2); d.text((80,72),s,font=f4,fill=(255,255,255,al),anchor='lm')
    if 29.6<t<54.3:
        e=255*fen(29.7,47.,t,.6); lab(d,540,140,"NŒUD   N = +1",F(28,1),(150,215,255),e); lab(d,1380,140,"ANTI-NŒUD   N = −1",F(28,1),(255,190,110),e)
        lab(d,960,880,"Coupe du champ calculée, orientation conventionnelle (Foundation II, fig. 21 et éq. 80 à 82)",F(22),(195,203,215),255*fen(29.7,48.4,t,.6))
        lab(d,960,880,"Illustratif : 34 paires s'annulent, 6 nœuds restent (nombres choisis)",F(22),(195,203,215),255*fen(48.7,54.3,t,.6))
    if 71.3<t<77.8: lab(d,960,880,"Déviation calculée pour une lentille ponctuelle ; effet très agrandi",F(22),(215,218,225),255*fen(71.4,77.7,t,.6))
    if 77.4<t<89.2:
        e=255*fen(77.5,89.1,t,.6); lab(d,500,160,"Planète errante",F(30,1),(255,255,255),e); lab(d,1420,160,"Agrégat de nœuds (invisible)",F(30,1),(150,215,255),e)
        for x in(500,1420): lab(d,x,475,"Éclat de l'étoile située derrière",F(24),(225,230,240),e)
        ei=e*ss(83.2,84.2,t); lab(d,500,425,"Infrarouge : visible par JWST si elle est proche",F(26,1),(255,130,90),ei); lab(d,1420,425,"Infrarouge : rien",F(26,1),(195,203,215),ei)
        lab(d,960,880,"Même masse, même courbe (calculée). Comparaison d'après Foundation II, §9.3 ; aspect illustratif",F(22),(195,203,215),e)
    if 54.3<t<71.5:
        e=255*fen(54.5,71.4,t,.6)
        for y,s,c in((300,"Horizon d'un astre immobile (rayon : 5,56 mm) :",(215,218,225)),(338,"absent ici, selon l'ECF",(215,218,225)),(440,"Anneau de 2,78 mm de rayon",(255,150,155)),(540,"Ergosphère : l'espace-temps y est entraîné",(130,190,255)),(600,"Vitesse d'entraînement à 5,56 mm : environ",(130,190,255)),(638,"4 milliards de tours par seconde (estimation)",(130,190,255)),(735,"Masse : 0,63 fois celle de la Terre",(255,255,255))): lab(d,1090,y,s,F(26),c,e,'lm')
        lab(d,960,880,"Schéma d'après Foundation II, fig. 16. Géométrie de Kerr : physique établie ; absence d'horizon : hypothèse",F(22),(195,203,215),e)
    t=t if t<INS else (-1 if t<INS+DEC-.6 else t-DEC)
    if 38<t<49.6: lab(d,960,480,'?',F(150,1),(255,190,110),255*fen(38,49.6,t))
    if 52<t<57.6: lab(d,960,300,'?',F(110,1),(255,120,110),255*fen(53,57.6,t))
    if 95<t<114.8:
        e=255*fen(95,114.8,t,.6); lab(d,1370,200,"Éclat de l'étoile (calculé, passage type d'un agrégat)",F(24),al=e); lab(d,985,690,'×1',F(24),al=e,a='rm'); lab(d,985,515,'×2',F(24),al=e,a='rm'); lab(d,985,340,'×3',F(24),al=e,a='rm')
        for v in(-12,-6,0,6,12): lab(d,1000+(v+16)/32*740,718,f'{v:+d} h'.replace('-','−') if v else '0',F(24),al=e)
        lab(d,500,690,"Nœud : point sombre, agrandi pour être visible",F(24),(195,203,215),e)
    if 115.6<t<129.4:
        e=255*fen(115.6,129.4,t,.6); lab(d,510,200,"Polarisation (rotation très exagérée)",F(24),al=e); lab(d,1370,340,"Rotation mesurée du fond cosmologique",F(24),al=e)
        X=lambda v:1010+v/.5*720
        for v in(0,.1,.2,.3,.4,.5): lab(d,X(v),660,f'{v:.1f}°'.replace('.',',' if LG=='fr' else '.'),F(24),al=e)
        lab(d,X(.42)+14,400,'Planck',F(24),al=e,a='lm'); lab(d,X(.295)+14,480,'ACT',F(24),al=e,a='lm'); lab(d,X(.05),700,'réfuté',F(24,1),(255,120,110),e); lab(d,X(.35),700,'ECF, valeur calibrée',F(24,1),(255,215,90),e)
    if 129.6<t<143.8:
        e=255*fen(129.6,143.8,t,.6); lab(d,960,160,"w = pression / densité de l'énergie noire",F(26),al=e)
        for v in(-.9,-1.,-1.1): lab(d,285,dY(v),f'{v:.1f}'.replace('-','−').replace('.',',' if LG=='fr' else '.'),F(24),al=e,a='rm')
        for z in(0,1,2,3): lab(d,dX(z),790,str(z),F(24),al=e)
        lab(d,960,830,"Décalage vers le rouge z (vers le passé)",F(24),al=e); lab(d,1600,dY(-1)-26,"w = −1 : branche statique, dérivée",F(24,1),(150,240,200),e,'rm'); lab(d,dX(.42),dY(-.93)-30,"Variation calibrée sur DESI",F(24,1),(255,215,90),e*ss(131.5,132.5,t),'lm')
    if t>144.3:
        e=255*fen(144.3,FIN,t,.6); lab(d,960,120,"Bilan : une géométrie, plusieurs espèces",F(44,1),(255,255,255),e)
        for i,L in enumerate(BILAN):
            y=240+92*i; ei=e*ss(144.8+.35*i,145.4+.35*i,t)
            for x,s in zip((150,560,980,1540),L): [lab(d,x,y+(0 if '|' not in s else 32*j-16),l,F(27,1) if i==0 or x==150 else F(27),(150,215,255) if i==0 else (255,255,255),ei,'lm') for j,l in enumerate(s.split('|'))]
            d.line((150,y+44,1790,y+44),fill=(150,215,255,int(ei*.35)),width=1)
        lab(d,960,850,"Aucun de ces tests ne réfute à lui seul toute la théorie : chacun vise une espèce.",F(27),(255,190,110),e*ss(147,147.6,t))
    d.text((1896,1066),"© 2026 Pascal Fichant · CC BY 4.0",font=F(20),fill=(255,255,255,165),stroke_width=2,stroke_fill=(0,0,0,150),anchor='rs')
    return np.array(p)
def image(i):
    tr_=t=scenario(i/FPS); I=np.zeros((H,W,3),'f4')
    if INS-.8<=t<INS+DEC+.2:
        for f,a,b in((paire,29.5,48.9),(surplus,48.5,54.5),(anneau,54.2,71.6),(lentille,71.2,77.7),(planete,77.3,89.2)):
            e=fen(a,b,t,.6)
            if e>0: I+=f(t,e)
    t=t if t<INS else (-1. if t<INS+DEC-.6 else t-DEC)
    e=fen(0,21.4,t)
    if e>0:
        s=(t-6.5)/14*40; I+=volume(t,max(s,0),max(s*.55,0),2.2*ss(9.8,13.2,t),.42*ss(7.5,11,t),1-.45*ss(7,15,t))*e
    e=fen(21,29.6,t)
    if e>0 and tr_<INS: I+=herisson(t,e)+ETO*.4*e
    e=fen(29,37.2,t)
    if e>0 and tr_>INS: I+=galaxie(t,e,ss(29.5,34,t))+ETO*.3*e
    e=fen(36.9,50.2,t)
    if e>0: I+=macro(t,e)
    e=fen(50,58.2,t)
    if e>0: I+=corde(t,e)
    e=fen(57.9,73.4,t)
    if e>0: I+=volume(t,0,14+.35*(t-58),0,1.5,.12)*e
    e=fen(73,94,t)
    if e>0: I+=volume(t,0,0,0,0,1.25,1-.012*(t-73))*e+expansion(t)*e
    e=fen(94.4,115,t)
    if e>0: I+=roman(min(t,107),e)
    e=fen(115,129.6,t)
    if e>0: I+=litebird(t,e)
    e=fen(129.4,144,t)
    if e>0: I+=desi(t,e)
    if t>144: I+=ETO*.25*fen(144,FIN,t)
    I=I+cv2.GaussianBlur(cv2.resize(np.maximum(I-.6,0),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),8).repeat(4,0).repeat(4,1)*.25
    I=1-np.exp(-1.25*np.maximum(I,0)); I=I**.85*255+(np.random.default_rng(i).uniform(-.6,.6,(H,W,1)))
    I=np.clip(I,0,255).astype('u1'); return I if os.environ.get('SANS_TEXTE') else textes(I,tr_)
if __name__=='__main__':
    a,b=int(sys.argv[3]),int(sys.argv[4])
    if sys.argv[2].endswith('.png'): cv2.imwrite(sys.argv[2],image(a)[...,::-1]); sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(image(i).tobytes())
    p.stdin.close(); sys.exit(p.wait())
