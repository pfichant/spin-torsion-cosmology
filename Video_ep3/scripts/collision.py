"""Séquence « collisions » : python collision.py annih.npz sortie.mp4|.png image_debut image_fin"""
import os,sys,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
if os.environ.get('ECF_LANGUE')=='en': import anglais3
cv2.setNumThreads(1);W,H,FPS,FIN=1920,1080,30,62.
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','polices','DejaVuSans%s.ttf');F=lambda s,b=0:ImageFont.truetype(FD%('-Bold' if b else ''),s)
f1,f2,f4=F(34),F(20,1),F(30,1);C=lambda *c:np.array(c,'f4')
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(max((x-a)/(b-a),0),1));fen=lambda a,b,t,d=.6:ss(a,a+d,t)*(1-ss(b-d,b,t))
PR=('ECF · PROPOSÉ',(190,160,255));ES=('ECF · ESTIMATION',(255,215,90));SI=('SIMULATION SIMPLIFIÉE · CHAMP SUPPOSÉ',(195,203,215));LI=('LIMITE',(255,170,70));CO=('ECF · CONDITIONNEL',(90,215,255))
SEG=[(0,15.5,1.6),(15.5,34.85,1.6),(34.85,48.45,1.8),(48.45,62,1.8)]   # ralenti par scène
_q=np.array([0]+[b for _,b,_ in SEG],float);_d=np.cumsum([0]+[(b-a)*r for a,b,r in SEG]);TOT=float(_d[-1]);NI=int(round(TOT*30))
scenario=lambda t:np.interp(t,_d,_q);livre=lambda s:np.interp(s,_q,_d)
CAP=[(1,6.6,"Deux nœuds de même charge peuvent fusionner : +1 et +1 donnent +2",PR),
(7,12.8,"La fusion lance un sursaut d'ondes gravitationnelles, vers 3 GHz",ES),
(16.6,22,"Un nœud et un anti-nœud s'attirent",SI),(22.5,28,"Ils s'annulent : +1 et −1 donnent 0",SI),(28.4,33.8,"Il ne reste aucune charge topologique ; une part de l'énergie est rayonnée",SI),
(35.5,41.3,"La fusion donnerait surtout des ondes gravitationnelles",ES),(41.7,47.6,"L'annihilation, elle, donnerait surtout des rayons gamma et X",ES),
(49.5,54.8,"À 3 GHz, aucun détecteur actuel ne peut entendre ce sursaut",LI),(55.2,61,"Les macro-nœuds, s'ils existent, émettraient dans la bande de LISA",CO)]
SEC=[(.3,15.4,"FUSION : NŒUD + NŒUD"),(15.8,34.6,"ANNIHILATION : NŒUD + ANTI-NŒUD"),(35,48.2,"OÙ PART L'ÉNERGIE ?"),(48.8,61.6,"PEUT-ON LES ENTENDRE ?")]
# --- onde de coalescence : quadrupôle au premier ordre, deux masses ponctuelles, puis amortissement (illustratif) à f_pic
G,c=6.674e-11,2.998e8;m=3.74e24;M=2*m;TG=G*M/c**3;FP=1/(6*np.pi*TG);eta=.25;Tch=TG*eta**.6
FI=c**3/(6**1.5*np.pi*G*M);tau=lambda f:5/256*(np.pi*f)**(-8/3)*Tch**(-5/3)
f0=2.2e8;t0=tau(f0);tI=tau(FI);TR=22*TG;DUR=t0-tI+TR
ts=np.linspace(0,DUR,60000);dt_=ts[1]-ts[0];ta=np.maximum(t0-ts,tI);fr=(5/256/ta)**(3/8)*Tch**(-5/8)/np.pi;x=np.clip((ts-(t0-tI))/(6*TG),0,1);fr=np.where(ts<t0-tI,fr,FI+(FP-FI)*x*x*(3-2*x))
PH=2*np.pi*np.cumsum(fr)*dt_;AM=np.where(ts<t0-tI,(fr/FI)**(2/3),np.exp(-np.maximum(ts-(t0-tI)-3*TG,0)/(4.5*TG)));HH=AM*np.cos(PH);SEPA=(G*M/(np.pi*fr)**2)**(1/3)
def tp(t):
    """temps vidéo -> temps physique : ralenti croissant à l'approche de la fusion (fusion à 9,6 s)"""
    q=np.interp(t,[0,3,5.5,7.5,9.8,15.5],[0,.45,.78,.955,1,1.125]);return q*(t0-tI)
yy,xx=np.mgrid[0:H,0:W].astype('f4');rg=np.random.default_rng(3);ETO=np.zeros((H,W),'f4')
for a,b,l in zip(rg.uniform(0,W,700),rg.uniform(0,H,700),np.minimum(rg.pareto(2,700)*.14+.06,.9)): cv2.circle(ETO,(int(a*8),int(b*8)),8,float(l),-1,cv2.LINE_AA,3)
ETO=ETO[...,None]*C(.8,.9,1.);disc=lambda x,y,s:np.exp(-((xx-x)**2+(yy-y)**2)/s**2)
lin=lambda im,P,col,l:cv2.polylines(im,[np.int32(np.asarray(P)*8)],False,col,l,cv2.LINE_AA,3)
def fusion(t,e):
    p=tp(t);cx,cy=960,385;X=(xx-cx);Y=(yy-cy)/.45;r=np.hypot(X,Y);ph=np.arctan2(Y,X)
    ech=26/(G*M/c**2);a=np.interp(p,ts,SEPA)*ech*(1-ss(.985,1.02,p/(t0-tI)));v=5.7e10 # px/s : longueur d'onde raccourcie environ 25 fois pour la rendre visible
    ret=p-r/v;A=np.interp(ret,ts,AM,left=0)*(ret>0);Q=np.interp(ret,ts,PH);h=A*np.cos(2*ph-Q)*np.clip((r-30)/60,0,1)*(90/(r+90))**.55
    I=ETO*.6*np.ones((1,1,1),'f4')+np.maximum(h,0)[...,None]*C(.25,.6,1.5)*.9+np.maximum(-h,0)[...,None]*C(1.1,.35,.6)*.65;o=np.interp(p,ts,PH)/2
    if a>14:
        for s in(1,-1): I=I+(1.8*disc(cx+s*a/2*np.cos(o),cy+s*a/2*np.sin(o)*.45,13)+.3*disc(cx+s*a/2*np.cos(o),cy+s*a/2*np.sin(o)*.45,38))[...,None]*C(.7,.9,1.2)
    else: I=I+(2*disc(cx,cy,19)+.4*disc(cx,cy,60))[...,None]*C(.7,.9,1.25)
    I=I*np.clip((770-yy)/120,0.08,1)[...,None];im=np.zeros((H,W,3),'f4');q=ts<=p;d=slice(None,None,12);gx=260+1400*ts/DUR;gy=800-62*HH
    lin(im,np.stack([gx,gy],1)[d],(.10,.13,.17),2)
    if q.sum()>30: lin(im,np.stack([gx,gy],1)[q][d],(.55,.85,1.3),3)
    return (I+im)*e
def anni(t,e):
    s=np.interp(t,[15.6,22.3,25.5,33,34.8],[0,30,46,84,88])/DT;i=int(min(s,len(AA)-2));f=s-i;L=lambda Q:Q[i].astype('f4')*(1-f)+Q[i+1].astype('f4')*f
    A,B,K=L(AA),L(BB),np.maximum(L(KK),0);m=np.hypot(A,B);gA=np.gradient(A,HS);gB=np.gradient(B,HS);e_=.5*(gA[0]**2+gA[1]**2+gB[0]**2+gB[1]**2)+.5*(A/((np.arange(A.shape[0])+.5)*HS)[:,None])**2
    P=24.;ji=((xx-W/2)/P/HS+A.shape[1]/2-.5);ri=np.abs((yy-455)/P)/HS-.5;S=lambda Q:cv2.remap(Q.astype('f4'),ji.astype('f4'),ri.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    I=(np.sqrt(S(e_))*1.15)[...,None]*C(.28,.38,.95)+(np.sqrt(S(K))*4.2)[...,None]*C(1.1,.6,.22);co=np.clip(1-S(m),0,1)**1.5;I=I+1.6*co[...,None]*np.where((xx<W/2)[...,None],C(.6,.9,1.3),C(1.35,.75,.4))
    return I*np.clip((905-yy)/90,0,1)[...,None]*e
BAR=[(560,[("Ondes gravitationnelles",90,99,(.45,.75,1.3)),("Mouvement du plasma",1,5,(.6,.62,.68)),("Gamma et lumière",0,1,(1.2,.65,.3))]),(1440,[("Gamma et X immédiats",40,60,(1.2,.65,.3)),("Mouvement du plasma",25,40,(.6,.62,.68)),("Neutrinos",5,15,(.5,.9,.6)),("X thermiques",5,5,(.9,.5,.35)),("Ondes gravitationnelles",1,5,(.45,.75,1.3))])]
def barres(t,e):
    im=np.zeros((H,W,3),'f4')
    for k,(x0,L) in enumerate(BAR):
        g=ss(35.6+6*k,37.2+6*k,t)
        if t<35.4+6*k: continue
        for i,(n,a,b,co) in enumerate(L):
            y=330+105*i;X=lambda v:int(x0-340+6.*v*g);cv2.rectangle(im,(x0-340,y),(x0+260,y+30),(.07,.08,.1),-1);cv2.rectangle(im,(x0-340,y),(max(X(b),x0-338),y+30),tuple(float(q)*.45 for q in co),-1);cv2.rectangle(im,(x0-340,y),(max(X(a),x0-339),y+30),tuple(float(q) for q in co),-1)
    return (im+ETO*.3)*e
LX=lambda f:200+(np.log10(f)+9.5)/20*1520
BD=[("Pulsars",1e-9,1e-7),("LISA",1e-4,1e-1),("LIGO, Virgo",10,1e3)]
def freq(t,e):
    im=np.zeros((H,W,3),'f4');cv2.line(im,(200,620),(1720,620),(.6,.65,.7),2)
    for _,a,b in BD: cv2.rectangle(im,(int(LX(a)),420),(int(LX(b)),620),(.10,.26,.20),-1);cv2.rectangle(im,(int(LX(a)),420),(int(LX(b)),620),(.3,.6,.48),2)
    for p in range(-9,11,3): cv2.line(im,(int(LX(10.**p)),620),(int(LX(10.**p)),632),(.6,.65,.7),2)
    for f,co,a in((2.86e9,C(.6,.9,1.3),49.6),(.05,C(1.35,.75,.4),55.3)):
        q=ss(a,a+.8,t);x=int(LX(f));cv2.line(im,(x,int(620-250*q)),(x,620),tuple(float(v)*q for v in co),4,cv2.LINE_AA);im+=(q*np.exp(-((xx-x)**2+(yy-370)**2)/200))[...,None]*co
    return (im+ETO*.3)*e
def lab(d,x,y,s,f=F(24),c=(225,230,240),al=255,a='mm'):
    if al>=1: d.text((x,y),s,font=f,fill=c+(int(al),),anchor=a)
def textes(I,t):
    p=Image.fromarray(I);d=ImageDraw.Draw(p,'RGBA')
    for a,b,s,(g,co) in CAP:
        if a<t<b:
            al=int(255*min(1,(t-a)/.3,(b-t)/.3));w=max(d.textlength(s,font=f1),d.textlength(g,font=f2))/2+28;d.rounded_rectangle((960-w,935,960+w,1032),14,fill=(0,0,0,int(al*.78)));lab(d,960,959,g,f2,co,al);lab(d,960,1000,s,f1,(255,255,255),al)
    for a,b,s in SEC:
        if a<t<b: al=int(255*min(1,(t-a)/.4,(b-t)/.4));w=d.textlength(s,font=f4);d.rounded_rectangle((60,44,100+w,100),12,fill=(0,0,0,int(al*.7)),outline=(150,215,255,al),width=2);lab(d,80,72,s,f4,(255,255,255),al,'lm')
    g=(195,203,215);e=255*fen(.5,15.4,t);lab(d,960,896,f"Onde calculée pour deux masses de 0,63 Terre : {DUR*1e9:.0f} nanosecondes, très ralenties. Longueur d'onde raccourcie, fin du signal illustrative.",F(22),g,e)
    lab(d,960,300,"N = +2",F(28,1),(150,215,255),255*fen(10.4,15.2,t))
    e=255*fen(15.9,34.6,t);lab(d,960,896,"Équation d'onde résolue pour un champ supposé : l'ECF ne l'a pas encore dérivé (PO-F2-8)",F(22),g,e)
    e=255*fen(16,22.6,t);lab(d,520,250,"N = +1",F(28,1),(150,215,255),e);lab(d,1400,250,"N = −1",F(28,1),(255,190,110),e)
    e=255*fen(35.2,48.2,t);lab(d,960,896,"Part de l'énergie rayonnée : fourchettes de travail, non dérivées ; rendement total ouvert (Foundation II, tables 15 et 17)",F(22),g,e)
    for k,(x0,L) in enumerate(BAR):
        ek=e*ss(35.4+6*k,36.2+6*k,t);lab(d,x0-340,235,("Fusion (+1 et +1)","Annihilation de micro-nœuds (+1 et −1)")[k],F(30,1),(150,215,255) if k==0 else (255,190,110),ek,'lm')
        for i,(n,a,b,_) in enumerate(L): lab(d,x0-340,330+105*i-22,n,F(24),(225,230,240),ek,'lm');lab(d,x0+275,330+105*i+15,f'{a} à {b} %' if a and a!=b else (f'moins de {b} %' if not a else f'environ {b} %'),F(22),(225,230,240),ek,'lm')
    e=255*fen(49,61.7,t);lab(d,960,190,"Fréquence des ondes gravitationnelles",F(30,1),(255,255,255),e)
    for n,a,b in BD: lab(d,(LX(a)+LX(b))/2,395,n,F(24),(150,230,190),e)
    for q,s in((-9,'1 nHz'),(-6,'1 µHz'),(-3,'1 mHz'),(0,'1 Hz'),(3,'1 kHz'),(6,'1 MHz'),(9,'1 GHz')): lab(d,LX(10.**q),656,s,F(24),(225,230,240),e)
    lab(d,LX(2.86e9),302,"Micro-nœuds",F(26,1),(150,215,255),e*ss(49.8,50.6,t));lab(d,LX(2.86e9),334,"≈ 3 GHz",F(24),(150,215,255),e*ss(49.8,50.6,t));lab(d,LX(.05)+20,302,"Macro-nœuds (hypothèse)",F(26,1),(255,190,110),e*ss(55.5,56.3,t));lab(d,LX(.05)+20,334,"≈ 50 mHz",F(24),(255,190,110),e*ss(55.5,56.3,t))
    lab(d,960,760,"Une fusion de macro-nœuds ressemblerait à celle de deux trous noirs de même masse :",F(24),(225,230,240),e*ss(55.5,56.3,t));lab(d,960,796,"aucun signe distinctif n'est établi à ce jour (Foundation II, annexe D.10).",F(24),(225,230,240),e*ss(55.5,56.3,t))
    lab(d,960,896,"Fréquence du pic : c³ / (6πGM), Foundation II, éq. 158 et table 16. Bandes des détecteurs approximatives.",F(22),g,e)
    d.text((1896,1066),"© 2026 Pascal Fichant · CC BY 4.0",font=F(20),fill=(255,255,255,165),stroke_width=2,stroke_fill=(0,0,0,150),anchor='rs');return np.array(p)
def image(i):
    t=float(scenario(i/FPS));I=np.zeros((H,W,3),'f4')
    for f,a,b in((fusion,0,15.6),(anni,15.5,34.9),(barres,34.8,48.5),(freq,48.4,62)):
        e=fen(a,b,t)
        if e>0: I=I+f(t,e)
    I=I+cv2.resize(cv2.GaussianBlur(cv2.resize(np.maximum(I-.6,0),(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),8),(W,H))*.25
    I=(1-np.exp(-1.25*np.maximum(I,0)))**.85*255+np.random.default_rng(i).uniform(-.6,.6,(H,W,1));return textes(np.clip(I,0,255).astype('u1'),t)
if __name__=='__main__':
    D=np.load(sys.argv[1]);AA,BB,KK=D['A'],D['B'],D['K'];DT,HS=float(D['dt']),float(D['h']);a,b=int(sys.argv[3]),int(sys.argv[4])
    if sys.argv[2].endswith('.png'): print(f'durée {DUR*1e9:.1f} ns, f pic {FP/1e9:.2f} GHz, f ISCO {FI/1e9:.2f} GHz');cv2.imwrite(sys.argv[2],image(a)[...,::-1]);sys.exit()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',sys.argv[2]],stdin=subprocess.PIPE)
    for i in range(a,b): p.stdin.write(image(i).tobytes())
    p.stdin.close();sys.exit(p.wait())
