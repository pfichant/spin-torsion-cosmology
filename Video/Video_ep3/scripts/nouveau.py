"""Scènes propres à l'épisode 3 : python nouveau.py naissance.npz sortie.mp4|.png a b partie(A|C)"""
import sys,os,subprocess;_a=sys.argv[:];sys.argv=['x','','','0','0']
from collision import *
from collision import _q
sys.argv=_a;TA,TC=62.,24.
ET=('PHYSIQUE ÉTABLIE',(130,230,140));OU=('PROBLÈME OUVERT',(255,120,110));CA=('ECF · CALCULÉ SOUS HYPOTHÈSE',(90,215,255))
CAPA=[(1,8.5,"Les étoiles tournent trop vite pour la seule matière visible",ET),(9,16.5,"Il manque une masse : c'est l'énigme de la matière noire",ET),
(18,25,"Au début, chaque région choisit une direction au hasard",ET),(25.5,32.5,"En refroidissant, les régions voisines s'alignent",ET),(33,40.5,"Là où elles ne peuvent pas s'accorder, un nœud reste figé",PR),
(42.5,50,"L'enveloppe de cet astre aurait la taille d'une bille : 11 mm de diamètre",CA),(51,60.5,"Dans cette bille : près des 2/3 de la masse de la Terre",CA)]
SECA=[(.4,17,"POURQUOI UNE MATIÈRE NOIRE ?"),(17.4,41.2,"LA NAISSANCE D'UN MICRO-NŒUD"),(41.8,61.5,"0D · UN ASTRE TOPOLOGIQUE")]
g_=np.random.default_rng(3);n=60000;ra=g_.exponential(1.,n);br=np.floor(g_.uniform(0,2,n))*np.pi;an=np.where(g_.uniform(size=n)<.62,br+2.1*np.log(ra+.25)+g_.normal(0,.28,n),g_.uniform(0,2*np.pi,n));zg=g_.normal(0,.05,n)
def splat(x,y,p,s):
    i=np.floor(x).astype(int);j=np.floor(y).astype(int);ok=(i>=0)&(i<W)&(j>=0)&(j<H);return cv2.GaussianBlur(np.bincount(j[ok]*W+i[ok],weights=p[ok],minlength=W*H).reshape(H,W).astype('f4'),(0,0),s)
# courbes types : disque exponentiel de Freeman et halo pseudo-isotherme (profil adopté par F2)
from scipy.special import i0,i1,k0,k1
R_=np.linspace(.12,8,200);y_=R_/2;VD=np.sqrt(4*y_**2*(i0(y_)*k0(y_)-i1(y_)*k1(y_)));VD/=VD.max();VH=1.02*np.sqrt(1-np.arctan(R_/1.6)/(R_/1.6));VT=np.hypot(VD,VH)
def rotation(t,e):
    v=np.interp(ra,R_,VT);a=an+.22*t*v/(ra+.35);X=ra*np.cos(a);Z=ra*np.sin(a);Y=zg;c,s=np.cos(1.0),np.sin(1.0);sx=470+105*X;sy=490+105*(Z*c-Y*s)
    I=splat(sx,sy,np.full(n,.55),1.3)[...,None]*C(.85,.88,1.)+splat(sx,sy,np.exp(-ra*1.3),8)[...,None]*C(1.,.8,.5)*2.6;im=np.zeros((H,W,3),'f4')
    gx=1000+R_/8*740;gy=lambda w:720-w/1.5*400;cv2.rectangle(im,(1000,270),(1740,720),(.25,.28,.33),2);q=lambda a_:max(2,int(200*ss(a_,a_+2.5,t)))
    k=q(1.5);lin(im,np.stack([gx,gy(VD)],1)[:k],(1.,.62,.3),4);k=q(4);lin(im,np.stack([gx,gy(VT)],1)[:k],(.5,.85,1.3),4);return (I+ETO*.3+im)*e
D=np.load(sys.argv[1])['H']
_g=np.mgrid[24:49,24:49];_w=np.stack([np.clip(.75-np.sqrt((h[:,24:49,24:49]**2).sum(0)),0,1)**2*np.exp(-((_g[0]-36)**2+(_g[1]-36)**2)/40) for h in D]);_s=_w.sum((1,2));POS=np.stack([(_w*_g[k]).sum((1,2))/_s for k in(0,1)],1)   # position calculée du nœud dans la coupe
from scipy.ndimage import uniform_filter1d as _u;POS=_u(POS,9,axis=0,mode='nearest')
def naiss(t,e):
    s=np.interp(t,[17,25,33,41.5],[0,9,55,99]);i=int(min(s,len(D)-2));f=s-i;q=D[i]*(1-f)+D[i+1]*f;im=np.zeros((H,W,3),'f4');P=52;z=ss(32.5,36,t);ce=(960,480)
    m=np.sqrt((q**2).sum(0));from scipy.ndimage import map_coordinates as mc;PX=P*(1+.25*z)
    for a in range(-19,20):
        for b in range(-9,10):
            X,Y=ce[0]+a*PX,ce[1]+b*PX
            if not(-20<X<W+20 and 110<Y<868): continue
            x=36+a*.75;y=36-b*.75;v=np.array([mc(q[k],[[x],[y]],order=1,mode='grid-wrap')[0] for k in range(2)]);mm=mc(m,[[x],[y]],order=1,mode='grid-wrap')[0];l=np.hypot(*v)
            if l<.04: continue
            v=v*(21/max(mm,.25))*min(1,mm/.18);h=np.arctan2(v[1],v[0]);r=np.hypot(a,b)*.75;k=1+1.1*z*np.exp(-r/3.);base=np.array([.55+.35*np.cos(h),.55+.35*np.cos(h-2.1),.75+.35*np.cos(h+2.1)])*(1-z)+np.array([.4,.72,1.25])*z
            cv2.arrowedLine(im,(int((X-v[0])*8),int((Y+v[1])*8)),(int((X+v[0])*8),int((Y-v[1])*8)),tuple(float(w) for w in base*(.62-.25*z)*k),2,cv2.LINE_AA,3,.35)
    px,py=np.array([np.interp(s,np.arange(len(D)),POS[:,k]) for k in(0,1)])-36;d=np.hypot(xx-ce[0]-px/.75*PX,yy-ce[1]+py/.75*PX);im+=z*(1.3*np.exp(-(d/17)**2)+.25*np.exp(-d/60))[...,None]*C(.6,.85,1.3);return im*e
def echelle(t,e):
    I=ETO*.4;E=14.;y0=500  # 14 px par mm, échelle vraie entre la bille et la pièce
    X,Y=xx-1240,yy-y0;d=np.hypot(X,Y);r=23.25/2*E;I=I+((d<r)*(.38+.10*np.clip((-X-Y)/r,-1,1)))[...,None]*C(.72,.74,.8)+((d<r)&(d>17./2*E))[...,None]*C(.35,.24,.0)+(np.exp(-((d-r)/2)**2)*.5)[...,None]*C(1.,.9,.6)
    X,Y=xx-690,yy-y0;d=np.hypot(X,Y);r=5.56*E;z=np.sqrt(np.maximum(1-(d/r)**2,0));I=I*(d>r)[...,None]+((d<r)*(.03+.10*(1-z)**1.5))[...,None]*C(.45,.7,1.3)+((d>=r)*np.exp(-(d-r)/14)*.55+np.exp(-((d-r)/2)**2)*.8)[...,None]*C(.45,.72,1.3)
    return I*e
def lignes(t,e): return ETO*.25*e
BIL=[("Proposé","des nœuds de torsion figés vers 159 GeV, invisibles et massifs",(190,160,255)),("Conditionnel","0,63 masse terrestre et une enveloppe de 5,56 mm de rayon, si chaque nœud reçoit une masse d'horizon",(90,215,255)),("À démontrer","variété du vide (PO-F2-8), surplus (-1), rotation (-7), absence d'horizon (-HORIZON), halo (PO-ECF-HALO)",(255,120,110)),("Déjà contraint","au moins 36 nœuds par agrégat (Subaru/HSC) ; ≤ 1 à 2 % de matière noire (OGLE-IV, ordre de grandeur)",(255,170,70)),("Réfuté si","s'ils font tout le halo : Roman ne voit pas d'excès de 1 à 10 h au-dessus des planètes errantes, à 3σ",(255,120,110)),("À revoir si","une particule de matière noire est confirmée à 5σ : les nœuds seuls ne suffiraient plus",(255,120,110))]
def textesA(I,t):
    p=Image.fromarray(I);d=ImageDraw.Draw(p,'RGBA');G_=(195,203,215)
    for a,b,s,(g,co) in CAPA:
        if a<t<b: al=int(255*min(1,(t-a)/.5,(b-t)/.5));w=max(d.textlength(s,font=f1),d.textlength(g,font=f2))/2+28;d.rounded_rectangle((960-w,935,960+w,1032),14,fill=(0,0,0,int(al*.78)));lab(d,960,959,g,f2,co,al);lab(d,960,1000,s,f1,(255,255,255),al)
    for a,b,s in SECA:
        if a<t<b: al=int(255*min(1,(t-a)/.5,(b-t)/.5));w=d.textlength(s,font=f4);d.rounded_rectangle((60,44,100+w,100),12,fill=(0,0,0,int(al*.7)),outline=(150,215,255,al),width=2);lab(d,80,72,s,f4,(255,255,255),al,'lm')
    e=255*fen(.6,16.9,t);lab(d,1370,232,"Vitesse des étoiles selon leur distance au centre",F(26),al=e);lab(d,1370,752,"Distance au centre",F(24),al=e);lab(d,1720,610,"matière visible seule",F(24,1),(255,170,90),e*ss(3,3.8,t),'rm');lab(d,1720,325,"vitesse observée",F(24,1),(140,215,255),e*ss(5.5,6.3,t),'rm');lab(d,960,890,"Courbes types : disque visible et halo pseudo-isotherme, le profil adopté par Foundation II, §6.6",F(22),G_,e)
    lab(d,960,904,"Calcul sur une grille de 72³, champ supposé (PO-F2-8). Charge vérifiée au centre : +1",F(22),G_,255*fen(17.5,41.2,t));lab(d,1100,430,"N = +1",F(28,1),(150,215,255),255*fen(35.5,41,t),'lm')
    e=255*fen(41.9,61.6,t);lab(d,690,260,"Micro-nœud",F(30,1),(150,215,255),e);lab(d,690,640,"11 mm",F(28,1),(255,255,255),e);lab(d,1240,260,"Pièce de 1 euro",F(30,1),(230,215,170),e);lab(d,1240,710,"23 mm",F(28,1),(255,255,255),e)
    k=e*ss(51,52,t);lab(d,690,690,"3,74 millions de milliards de milliards de kg",F(24),(150,215,255),k);lab(d,690,724,"(3,74 × 10²⁴ kg)",F(24),(150,215,255),k);lab(d,1240,755,"7,5 grammes",F(24),(230,215,170),k);lab(d,960,850,"Tailles relatives respectées. Hypothèse : une masse d'horizon par nœud, à 159 GeV (Foundation II, §4.3)",F(22),G_,e);return fini(p,d)
def fini(p,d): d.text((1896,1066),"© 2026 Pascal Fichant · CC BY 4.0",font=F(20),fill=(255,255,255,165),stroke_width=2,stroke_fill=(0,0,0,150),anchor='rs');return np.array(p)
def textesC(I,t):
    p=Image.fromarray(I);d=ImageDraw.Draw(p,'RGBA');e=255*fen(.3,TC,t);lab(d,960,120,"Bilan : les micro-nœuds",F(46,1),(255,255,255),e)
    for i,(a,b,co) in enumerate(BIL):
        k=e*ss(.8+1.1*i,1.6+1.1*i,t);y=245+98*i;lab(d,130,y,a,F(29,1),co,k,'lm');lab(d,400,y,b,F(27),(255,255,255),k,'lm');assert d.textlength(b,font=F(27))<1440,b;d.line((130,y+48,1845,y+48),fill=(150,215,255,int(k*.3)),width=1)
    lab(d,960,900,"Ce test vise les micro-nœuds, pas toute la théorie.",F(28),(255,190,110),e*ss(8.5,9.5,t));return fini(p,d)
def image(i,P):
    t=i/FPS;I=np.zeros((H,W,3),'f4')
    for f,a,b in(((rotation,0,17.3),(naiss,17,41.6),(echelle,41.4,TA)) if P=='A' else ((lignes,0,TC),)):
        e=fen(a,b,t)
        if e>0: I=I+f(t,e)
    I=I+cv2.resize(cv2.GaussianBlur(cv2.resize(np.maximum(I-.6,0),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),8),(W,H))*.25;I=(1-np.exp(-1.25*np.maximum(I,0)))**.85*255+np.random.default_rng(i).uniform(-.6,.6,(H,W,1));return (textesA if P=='A' else textesC)(np.clip(I,0,255).astype('u1'),t)
if __name__=='__main__':
    a,b,P=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
    if sys.argv[2].endswith('.png'): cv2.imwrite(sys.argv[2],image(a,P)[...,::-1]);sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(image(i,P).tobytes())
    p.stdin.close();sys.exit(p.wait())
