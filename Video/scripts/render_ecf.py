"""Version ECF (Einstein-Cartan Framework, P. Fichant). python render_ecf.py donnees images_v1 sortie debut fin pas"""
import os,sys, numpy as np, cv2
data,V1,out,F0,F1,FS=sys.argv[1:7]; W,H,FPS,END=1920,1080,30,1050
sys.argv=['render.py',data,out,str(W),str(H),'0','0','1']
import render as R
from rythme import RAL,Q
PB=min(RAL,2)   # à droite de l'écran partagé : images de base au pas 1/PB, interpolées
from traduction import tr as trad
from render import ss,TH,post,core,infall,up,noise,hw,hh
from PIL import Image,ImageDraw,ImageFont
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','polices','DejaVuSans%s.ttf')
f1=ImageFont.truetype(FD%'',34);f2=ImageFont.truetype(FD%'-Bold',20);f3=ImageFont.truetype(FD%'',27)
# --- Coeur de Cartan : poussiere, rho_eff=rho(1-rho/rho_c) => a'^2=2/a-1/(2a^4)-k, a''=-1/a^2+1/a^5
# rho/rho_c=1/(4a^3) : equilibre a=1 soit rho_c/4 (< rho_c/2, borne du coeur statique). Amortissement : hors corpus.
def coeur():
    a,v,o=.78,0.,[];dt=1/3000
    for i in range(20*3000):
        t=i*dt
        if i%100==0:o.append(a)
        g=.22*min(max((t-3)/3,0),1); w=4.1
        v+=dt*(w*w*(-1/a**2+1/a**5)-2*g*w*v*.35); a+=dt*v
    return np.array(o)
A=coeur(); acore=lambda t:np.interp(max(t-16,0)*30,np.arange(len(A)),A)/.78
RG=('RELATIVITÉ GÉNÉRALE · schématique',(130,230,140));EC=('ECF · CALCULÉ',(90,215,255));PR=('ECF · PROPOSÉ (F3)',(190,160,255));HY=('ECF · HYPOTHÈSE OUVERTE (F3)',(255,170,70))
SD=('ECF · SEMI-DÉRIVÉ (F2)',(255,215,90));PO=('ECF · POSTULAT (PIT)',(190,160,255));CO=('ECF · CONDITIONNEL',(90,215,255));HC=('HORS CORPUS PUBLIÉ',(255,120,110));ET=('PHYSIQUE ÉTABLIE',(130,230,140))
CAP=[(5.5,9.3,"La gravité du trou noir dévie la lumière des étoiles",ET),
(10,13.9,"À l'intérieur, la densité augmente",ET),(14.2,16,"La torsion, due au spin, freine l'effondrement quand ρ approche ρc",EC),
(16.1,17.9,"Cœur de Cartan : densité finie, pas de singularité",PR),(18.1,19.8,"Aplati par sa rotation, le cœur oscille et émet des ondes gravitationnelles",HC),
(20,22.6,"Un pont d'Einstein-Rosen transitoire s'ouvre",HY),(22.9,25.1,"Le cœur cède son énergie de rotation : il ralentit, le pont se referme",HY)]
L=[(25.8,27.5,"Gel chiral : la torsion choisit une main",CO),(27.6,29.3,"Phase raide, sans inflation : a ∝ t^(1/3)",CO),(29.4,31.1,"T ≈ 159 GeV : les micro-nœuds se figent",CO),(31.2,32.9,"Excès de matière, puis nucléons",SD),(33.2,38.3,"Structures cosmiques, espace plat (k = 0)",PO)]
Rr=[(25.8,28.3,"Ondes : elles s'accumulent à l'horizon, une part revient",RG),(28.5,31.1,"Elles amortissent l'oscillation du cœur",HC),(31.4,38.3,"Cœur ralenti : la masse irréductible reste ici",HY)]
SN=[(.5,2.9,"Dans une étoile massive, le cœur s'effondre",ET),(3.2,6.2,"Supernova : les couches externes sont éjectées",ET),(6.4,9.3,"S'il reste assez de masse au centre, un trou noir se forme",ET)]
NSN,DSN=285,120  # images de la séquence supernova, décalage de la suite
LAB=None
def text(img,t,sn=False):
    p=Image.fromarray(img);d=ImageDraw.Draw(p,'RGBA')
    for lst,cx,f in(((SN,960,f1),) if sn else ((CAP,960,f1),(L,480,f3),(Rr,1440,f3))):
        for a,b,s,(tag,c) in lst:
            if a<=t<=b:
                s,tag=trad(s),trad(tag)
                al=int(255*min(1,(t-a)/.3,(b-t)/.3)); w=max(d.textlength(s,font=f),d.textlength(tag,font=f2))/2+28
                d.rounded_rectangle((cx-w,945,cx+w,1040),14,fill=(0,0,0,int(al*.78)))
                d.text((cx,968),tag,font=f2,fill=c+(al,),anchor='mm');d.text((cx,1008),s,font=f,fill=(255,255,255,al),anchor='mm')
    if sn: return np.array(p)
    if t>25.6:
        al=int(255*min(1,(t-25.6)/.4,max(0,(38.85-t)/.5)))
        for cx,s in((480,'UNIVERS-ENFANT'),(1440,'TROU NOIR PARENT')):
            s=trad(s); w=d.textlength(s,font=f2)/2+20; d.rounded_rectangle((cx-w,34,cx+w,72),10,fill=(0,0,0,int(al*.78))); d.text((cx,53),s,font=f2,fill=(255,255,255,al),anchor='mm')
    if 18.7<t<25.4 and LAB: d.text((LAB[0]+14,LAB[1]),trad('horizon interne'),font=f2,fill=(255,175,90,int(255*min(1,(t-18.7)/.3,(25.4-t)/.3))),anchor='lm')
    if t>26: d.text((1440,540-378),trad('horizon interne'),font=f2,fill=(255,175,90,int(255*min(1,(t-26)/.4,max(0,(38.85-t)/.5)))),anchor='mm')
    if 18.4<t<25.5:
        al=int(255*min(1,(t-18.4)/.4,(25.5-t)/.3)); w=angles(t)[1]/.55
        d.rounded_rectangle((760,34,1160,112),10,fill=(0,0,0,int(al*.6))); d.text((960,56),trad('ROTATION DU CŒUR (illustratif)'),font=f2,fill=(255,255,255,al),anchor='mm')
        d.rounded_rectangle((790,80,1130,96),8,outline=(120,200,255,al),width=2); d.rounded_rectangle((790,80,790+int(340*w),96),8,fill=(120,200,255,al))
    return np.array(p)
rg=np.random.default_rng(5); ST=[(rg.uniform(0,W),rg.uniform(0,H),rg.pareto(2)*40+25) for _ in range(900)]
stars=np.zeros((H,W),'u1')
for x,y,b in ST: cv2.circle(stars,(int(x*8),int(y*8)),7,int(min(b,255)),-1,cv2.LINE_AA,3)
stars=(stars/255.)[...,None].astype('f4')*np.array([.8,.9,1.],'f4')
TA=16+np.arange(len(A))/30
def onde(t,ret):
    """signal retarde : ecart du rayon du coeur a l'equilibre, a(t-r/c)-1 ; nul avant l'emission"""
    tr=t-ret; return np.interp(tr,TA,A-1.)*np.clip((tr-16.1)/.5,0,1)
RH=.325 # rayon de l'horizon a l'ecran (schematique)
def aplat(t):
    """aplatissement : croit avec la vitesse de rotation (illustratif) + mode l=2"""
    return (.25*(angles(t)[1]/.55)**1.2+.12*float(onde(t,0)))*ss(16,16.6,t)
def vue_coeur(t):
    """coeur aplati (l=2) + ondes en sin^2(theta), confinees sous l'horizon"""
    e=aplat(t); rad=.017*acore(t)
    q=np.sqrt((R.X/(1+e))**2+(R.Y/(1-e))**2)
    I=9/(1+np.exp(np.clip((q-rad)/(rad*.13),-30,30)))[...,None]*np.array([1,.96,.92],'f4')
    I=I+(2.45*acore(t)**.5*(.012/(R.RR+.02))**1.6)[...,None]*np.array([1,.62,.36],'f4')
    # dr/dt = c(1-r^2/RH^2) : les cretes ralentissent et se serrent ; 30 % renvoyes depuis 0,8 RH (schematique)
    tort=lambda x:RH/.17*np.arctanh(np.clip(x/RH,0,.995)); dl=tort(np.maximum(R.RR-.03,0)); dm=tort(.8*RH)
    h=onde(t,dl)+.3*onde(t,2*dm-dl)*np.clip((.8*RH-R.RR)/.04,0,1); an=.2+.8*(R.X/(R.RR+1e-6))**2
    f=np.clip((R.RR-.035)/.03,0,1)*np.clip((RH-R.RR)/.006,0,1)*(.07/(R.RR+.04))**.5*(1+1.2*np.clip(R.RR/RH,0,1)**8)*an*(2.6 if t>25 else 1.) # contraste d'affichage
    I=I+(np.maximum(h,0)**1.3*f*1.5)[...,None]*np.array([.45,.55,1.5],'f4')+(np.maximum(-h,0)**1.3*f*1.2)[...,None]*np.array([.9,.25,.9],'f4')
    m=ss(16.3,17.2,t); an=np.arctan2(R.Y,R.X); dash=(np.sin(an*36)>-.2)
    I=I+(np.exp(-((R.RR-RH)/.0014)**2)*dash*.55*m)[...,None]*np.array([1.5,.7,.2],'f4')
    return I.astype('f4')
def angles(t):
    """rotation (rad) et vitesse du coeur parent : .55 -> .13 (unites arbitraires) entre t=20 et 24 s ; affichage x6"""
    q=min(max((t-20)/4,0),1); th=.55*(min(t,20)-18)+4*(.55*q-.42*(q**3-q**4/2))+.13*max(t-24,0)
    return 6*th,.55-.42*(3*q*q-2*q**3)
def spin(I,x,y,R0,t,k=1.):
    """deux trainees sur l'equateur du coeur ; longueur proportionnelle a la vitesse"""
    th,w=angles(t); L=np.zeros((H,W),'u1'); n=26
    for h in(0,np.pi):
        a=th+h-np.linspace(0,1,n)*(.25+3.6*w)*.62; X=x+R0*np.cos(a); Y=y+.36*R0*np.sin(a)
        for m in range(n-2,-1,-1):
            cv2.line(L,(int(X[m]*16),int(Y[m]*16)),(int(X[m+1]*16),int(Y[m+1]*16)),int(255*(1-m/n)),7 if m<5 else 4,cv2.LINE_AA,4)
    return I+(L/255.).astype('f4')[...,None]*np.array([.5,2.2,4.5],'f4')*k
RS=2.6 # horizon sur le feuillet
def embed(t):
    """Diagramme de plongement : feuillet parent + gorge + bulle"""
    b=.42*ss(20,21.4,t)*(1-ss(22.8,24.0,t)); closed=t>=24.0; op=ss(19.9,20.6,t)
    Rd=.5+4.6*ss(20.6,25.4,t)**1.2; r0=.45; zb=-3.0; Lt=1.1*op
    drift=.9*ss(24,25.6,t)
    P=[] # listes (r,z,couleur) de profils
    r=r0+(6.5-r0)*np.linspace(1,0,64)**1.8; z=zb*((r0+.55)/(r+.55))**1.25
    hh_=onde(t,RS/1.15*np.arctanh(np.clip((r-r0)/(RS-r0),0,.99)))*np.clip((RS-r)/.3,0,1)*np.clip((r-r0)/.15,0,1)*ss(18.2,18.8,t); z=z+.42*hh_
    BL=(70,150,255);VI=(200,110,255);GO=(255,190,90)
    P.append((r,z,BL)); lx=r0; zt=zb-Lt-drift
    if op<=0 : th=np.linspace(np.pi/2,0,8); P.append((r0*np.sin(th),zb-.35*np.cos(th),BL))
    else:
        u=np.linspace(0,1,21); rr=np.where(u<.5,b+(r0-b)*(1-2*u)**2,b+(lx-b)*(2*u-1)**2)
        k=ss(24.0,24.9,t)*.6
        P.append((rr[:11],zb-Lt*u[:11]*(1-k),VI)); P.append((rr[10:],zt+Lt*(1-u[10:])*(1-k),VI))
        rd=r0+(Rd-r0)*np.linspace(0,1,34)**1.6; dp=.95*(1-.85*ss(24,25.4,t))
        P.append((rd,zt-dp*(1-((r0+.55)/(rd+.55))**1.25)-0*rd,GO))
    el=.42; q=ss(19.8,22,t); zl=zb+1.6*ss(18.4,20,t)-1.9*q-.5*ss(23.5,25.4,t); dist=7.5+2*ss(18.4,20,t)+4.5*q-3*ss(24.4,25.8,t); q1=min(max((t-20)/4,0),1); rot=.55*(min(t,20)-18)+4*(.55*q1-.42*(q1**3-q1**4/2))+.13*max(t-24,0); rot2=4*.42*(q1**3-q1**4/2)+.42*max(t-24,0)
    def proj(x,y,z):
        z=z-zl; X=y; D=dist-(x*np.cos(el)+z*np.sin(el)); Y=z*np.cos(el)-x*np.sin(el); s=H/2/TH/D
        return W/2+X*s,H/2-Y*s,D
    im=np.zeros((H,W,3),'u1'); seg=[]; M=48; ph0=np.arange(M+1)*2*np.pi/M
    for n,(r,z,col) in enumerate(P):
        ph=ph0+(rot2 if n>=2 else rot); c,s=np.cos(ph),np.sin(ph)
        x,y,d=proj(r[:,None]*c,r[:,None]*s,z[:,None]*np.ones_like(c))
        fade=np.clip((6.5-r)/2.5,0,1) if n<3 else np.clip((Rd-r)/(.45*Rd),0,1)*(1+1.2*ss(24.4,25.6,t)); col=np.array(col)
        for i in range(len(r)):
            for j in range(M):
                for (k,l) in ((i,j+1),(i+1,j)):
                    if k>=len(r) or (l==j and j%2): continue
                    if l!=j and i%2: continue
                    seg.append((d[i,j],x[i,j],y[i,j],x[k,l],y[k,l],(col*fade[i] if n else col*fade[i]*(1-min(1,2.2*abs(hh_[i])))+np.array((215,190,255))*min(1,2.2*abs(hh_[i])))*np.clip(1.25-.12*(d[i,j]-dist+3),.3,1)))
    seg.sort(key=lambda e:-e[0])
    for _,a0,b0,a1,b1,cc in seg:
        cv2.line(im,(int(a0*16),int(b0*16)),(int(a1*16),int(b1*16)),tuple(float(v) for v in cc),1,cv2.LINE_AA,4)
    a=np.linspace(0,2*np.pi,145); x,y,d=proj(RS*np.cos(a),RS*np.sin(a),zb*((r0+.55)/(RS+.55))**1.25)
    for m in range(0,144,3): cv2.line(im,(int(x[m]*16),int(y[m]*16)),(int(x[m+2]*16),int(y[m+2]*16)),(255,150,50),3,cv2.LINE_AA,4)
    I=(im/255.).astype('f4')**1.6*1.5+stars*.5
    global LAB; LAB=(float(x[0:144].max()),float(y[36]))
    def glow(z,rad,amp,col,e=0.):
        x,y,d=proj(0,0,z); rp=rad*H/2/TH/d; q=np.hypot((R.xx-x)/(1+e),(R.yy-y)/(1-e))
        return ((amp/(1+np.exp(np.clip((q-rp)/(rp*.12+.5),-30,30)))+amp*.05*np.exp(-q/(rp*2.2)))[...,None]*np.array(col,'f4')).astype('f4')
    I+=glow(zb+.02,.13*acore(t),7,(1,.9,.75),aplat(t)); x,y,d=proj(0,0,zb+.02); I=spin(I,x,y,.70*H/2/TH/d,t)
    if op>0: I+=glow(zt-.5*(1-ss(24,25.4,t)),.10+.12*ss(24.6,25.6,t),5*ss(21.2,22.8,t),(1,.80,.5))
    return I
# particules : position pseudo-aleatoire, paires puis triplets
rp=np.random.default_rng(11); NP=130; pa=np.c_[rp.uniform(20,936,NP),rp.uniform(90,920,NP),rp.uniform(0,6.28,NP),rp.uniform(0,1,NP)]
def parts(img,t):
    o=img.copy(); I4=lambda *v:tuple(int(q*16) for q in v)
    def dot(x,y,r,c): cv2.circle(o,I4(x,y),int(r*16),c,-1,cv2.LINE_AA,4)
    def curl(x,y,sg,an,c,e):
        a=np.linspace(0,4.6,22)*sg+an+sg*2.2*t; p=np.c_[x+17*np.cos(a),y+17*np.sin(a)]
        cv2.polylines(o,[np.int32(p*16)],False,c,2,cv2.LINE_AA,4)
        d=p[-1]-p[-3]; d=d/np.hypot(*d); n=np.array([-d[1],d[0]]); q=p[-1]
        cv2.fillPoly(o,[np.int32(np.array([q+9*d,q+6*n,q-6*n])*16)],c,cv2.LINE_AA,4)
    def knot(x,y,c,e):
        for m in range(8):
            u=np.array([np.cos(m*np.pi/4),np.sin(m*np.pi/4)]); cv2.line(o,I4(x+6*u[0],y+6*u[1]),I4(x+(6+11*e)*u[0],y+(6+11*e)*u[1]),c,2,cv2.LINE_AA,4)
        dot(x,y,5,c)
    if t<27.6: # deux mains, puis une seule
        for x,y,an,h in pa[:90]:
            fl=26.0+1.0*h; sg=1 if (int(h*1000)%2==0 or t>fl) else -1
            curl(x,y,sg,an,(20,120,215) if sg>0 else (225,60,60),1)
        a=ss(27.35,27.6,t)*(1); a=max(a,1-ss(25.7,26.0,t)); o=cv2.addWeighted(img,float(a),o,float(1-a),0)
    elif t<29.5: # phase raide : reseau comobile, a ~ t^(1/3)
        d=42*(1+8*(t-27.6))**(1/3)
        for sg in(-1,1):
            for n in range(60):
                u=(n+.5)*d*sg
                if abs(u)>560: break
                cv2.line(o,I4(478+u,0),I4(478+u,1080),(170,100,20),2,cv2.LINE_AA,4); cv2.line(o,I4(0,540+u),I4(956,540+u),(170,100,20),2,cv2.LINE_AA,4)
        a=float(1-.75*ss(27.6,27.85,t)*(1-ss(29.2,29.5,t))); o=cv2.addWeighted(img,a,o,1-a,0)
    if 29.3<t<33.0:
        for k,(x,y,an,h) in enumerate(pa[:95]):
            e=ss(29.4+.3*h,29.7+.3*h,t)*(1-.0*h)
            if e<=0: continue
            f=1-ss(31.3,31.9,t)
            if k%5<3: # paire noeud / anti-noeud : annihilation
                q=ss(29.9,30.5+.3*h,t); l=30*(1-q)
                if q<.97:
                    knot(x+l*np.cos(an),y+l*np.sin(an),(255,245,200),e); knot(x-l*np.cos(an),y-l*np.sin(an),(60,20,90),e)
                elif t<30.75+.3*h: dot(x,y,9,(255,255,255))
            elif f>0: knot(x,y,(255,245,200),e*f)
    if t>31.1:
        for k,(x,y,an,h) in enumerate(pa):
            q=(t-(31.2+.4*h))/1.35
            if k%3 or not 0<q<1.6: continue
            e=min(1,q/.2,(1.6-q)/.4); l=34*(1-ss(0,.6,q))+9
            if q>.55: cv2.circle(o,I4(x,y),int(21*16),(255,235,190),2,cv2.LINE_AA,4)
            for m,c in enumerate(((255,70,60),(70,220,90),(70,130,255))): dot(x+l*np.cos(an+3*q+m*2.094),y+l*np.sin(an+3*q+m*2.094),7*e,c)
    return o
def coreview(t,cloud):
    I=vue_coeur(t)
    if cloud>0: I+=up(cv2.GaussianBlur(infall(hw,hh,TH,.20,1.2,.16*cloud,.05*(t-16),noise),(0,0),1.6))
    return spin(I.astype('f4'),W/2,H/2,125,t,ss(16.3,17.2,t)*(1-ss(17.95,18.05,t)*(t<25)))
def frame(f):
    t=f/FPS
    if f<480: return cv2.imread(f'{V1}/{round(f*RAL):05d}.png')[...,::-1].copy()
    if t<25.6:
        m=ss(18.0,18.7,t); I=0
        if m<1: I=I+(1-m)*coreview(t,0)
        if m>0: I=I+m*embed(t)
        I=np.asarray(I,'f4')*(1+3*ss(25.2,25.6,t)); a=post(I,f)
        return a
    T=1+(t-25.6)*.4 if t<32.85 else 3.9+(t-32.85)   # ralenti x2 avant les galaxies
    GM=780*PB-1; G=min((T+16)*30*PB,GM); g=int(G+1e-6); w=max(G-g,0); rd=lambda n:cv2.imread(f'{V1}/{min(n,GM)*(RAL//PB):05d}.png')[:,482:1438,::-1]
    lf=rd(g) if w<.01 else cv2.addWeighted(rd(g),1-w,rd(g+1),w,0)
    lf=parts(np.ascontiguousarray(lf),t); rt=post((coreview(t,ss(25.6,27,t))*(1-ss(38.15,38.85,t))).astype('f4'),f)[:,482:1438]
    o=np.zeros((H,W,3),'u1'); o[:,:956]=lf;o[:,964:]=rt; o[:,956:964]=int(60*(1-ss(38.15,38.85,t)))
    m=ss(25.6,26.0,t)
    return o if m>=1 else (o*m+np.array([255,250,240])*(1-m)*.95).astype('u1')
def bang(n):
    u=n/30; tr=1+.04*np.sin(70*u)*(u<.7); v=max(u-.7,0)
    I=core(.012*tr*np.exp(1.9*v),8,(1.6+5*v)*tr)
    if v>0:
        a=.03+1.5*(v/2.3)**1.5
        g=up(cv2.GaussianBlur(infall(hw,hh,TH,a,3.0,1.1*min(v/.3,1),.1*u,noise),(0,0),1.6)); I=I+g
        I=I+12*ss(1.5,2.45,v)*np.array([1,.96,.88],'f4')
    p=Image.fromarray(post(I.astype('f4'),5000+n)); d=ImageDraw.Draw(p,'RGBA')
    if .25<u<3.0:
        al=int(255*min(1,(u-.25)/.3,(3.0-u)/.3)); q=trad("Nouveau Big Bang : un rebond à densité finie, sans singularité"); w=d.textlength(q,font=f1)/2+28
        d.rounded_rectangle((960-w,945,960+w,1040),14,fill=(0,0,0,int(al*.78))); d.text((960,968),trad('ECF · REBOND CALCULÉ, ORIGINE PAR LE PONT : HYPOTHÈSE OUVERTE'),font=f2,fill=HY[1]+(al,),anchor='mm'); d.text((960,1008),q,font=f1,fill=(255,255,255,al),anchor='mm')
        d.rounded_rectangle((860,34,1060,72),10,fill=(0,0,0,int(al*.6))); d.text((960,53),trad('UNIVERS-ENFANT'),font=f2,fill=(255,255,255,al),anchor='mm')
    return np.array(p)
for N in range(int(F0),int(F1),int(FS)):
    if os.path.exists(f'{out}/{N:05d}.png'): continue
    q=Q[N]; F=q-DSN
    if q<NSN: o=text(cv2.imread(f'{V1}_sn/{round(q*RAL):05d}.png')[...,::-1].copy(),q/FPS,True)
    elif 756<=F<852:
        o=bang(F-756); m=(F-756)/8
        if m<1: o=(o*m+text(np.ascontiguousarray(frame(756)),756/30)*(1-m)).astype('u1')
    else:
        f=F if F<756 else F-84
        o=text(np.ascontiguousarray(frame(f)),f/FPS)
    cv2.imwrite(f'{out}/{N:05d}.png',o[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
