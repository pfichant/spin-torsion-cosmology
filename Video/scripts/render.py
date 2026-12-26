"""python render.py donnees sortie largeur hauteur debut fin pas"""
import sys, os, numpy as np, numba as nb, cv2
cv2.setNumThreads(1)
data,out=sys.argv[1:3]; W,H,F0,F1,FS=map(int,sys.argv[3:8]); FPS=30
from rythme import RAL
def graine(f): return int(f) if float(f).is_integer() else 1000000+int(round(f*1000))
L=lambda n:np.ascontiguousarray(np.load(f'{data}/{n}.npy',mmap_mode='r'))
sky,noise,web,gal=L('sky'),L('noise'),L('web'),L('gal')[:2600]
TH=.5  # tan(demi-champ vertical)
J=dict(fastmath=True,cache=True)
def ss(a,b,x): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
@nb.njit(**J)
def tri(T,x,y,z):
    N=T.shape[0]; x=(x-np.floor(x))*N;y=(y-np.floor(y))*N;z=(z-np.floor(z))*N
    a=int(x);b=int(y);c=int(z);fx=x-a;fy=y-b;fz=z-c;m=N-1;a&=m;b&=m;c&=m;A=(a+1)&m;B=(b+1)&m;C=(c+1)&m
    return ((T[a,b,c]*(1-fz)+T[a,b,C]*fz)*(1-fy)+(T[a,B,c]*(1-fz)+T[a,B,C]*fz)*fy)*(1-fx)+((T[A,b,c]*(1-fz)+T[A,b,C]*fz)*(1-fy)+(T[A,B,c]*(1-fz)+T[A,B,C]*fz)*fy)*fx
@nb.njit(**J)
def table(r0,Rhit,thmax,n):
    """Rayons lumineux de Schwarzschild (M=1): u''=-u+3u^2. type 0=ciel 1=surface/horizon"""
    ty=np.zeros(n,np.int8);ph=np.zeros(n);em=np.zeros(n);f0=np.sqrt(1-2/r0)
    for i in range(n):
        th=thmax*(i+.5)/n;b=r0*np.sin(th)/f0;u=1/r0;p=0.;e=0.
        v=np.sqrt(max(1/b**2-u*u*(1-2*u),0.))
        while p<40:
            h=min(.02,.03*max(u,.004)/(abs(v)+1e-9));up=u
            k1=v;l1=-u+3*u*u;a=u+.5*h*k1;k2=v+.5*h*l1;l2=-a+3*a*a
            a=u+.5*h*k2;k3=v+.5*h*l2;l3=-a+3*a*a;a=u+h*k3;k4=v+h*l3;l4=-a+3*a*a
            u+=h*(k1+2*k2+2*k3+k4)/6;v+=h*(l1+2*l2+2*l3+l4)/6
            if u>=1/Rhit: ty[i]=1;ph[i]=p+h*(1/Rhit-up)/(u-up);break
            if u<=0: ph[i]=p+h*up/(up-u);break
            p+=h;f=max(1-2*u,0.)
            e+=h/(u*u*b)*f*u**3.6*(1. if u>.03 else (u/.03)**2)
        em[i]=e
    return ty,ph,em
@nb.njit(**J)
def bh(W,H,TH,ty,ph,em,thmax,rot,R,bright,gas,t,sky,noise):
    I=np.zeros((H,W,3),np.float32);n=len(ty);SH,SW=sky.shape[:2];cr,sr=np.cos(rot),np.sin(rot)
    lim=0
    for i in range(n):
        if ty[i]==1: lim=i
    for j in range(H):
        for i in range(W):
            x=(2*(i+.5)/W-1)*TH*W/H;y=(1-2*(j+.5)/H)*TH;q=np.sqrt(x*x+y*y)+1e-9;th=np.arctan(q)
            s=th/thmax*n-.5;k=min(max(int(s),0),n-2);f=min(max(s-k,0.),1.)
            if ty[k]==ty[k+1]: p=ph[k]*(1-f)+ph[k+1]*f
            else: p=ph[k] if f<.5 else ph[k+1]
            hit=ty[k]*(1-f)+ty[k+1]*f;g=em[k]*(1-f)+em[k+1]*f
            cx,cy=x/q,y/q;sp=np.sin(p);dx=-np.cos(p);dy=sp*cx;dz=sp*cy
            X=dx*cr-dy*sr;Y=dx*sr+dy*cr
            r=gg=bb=0.
            if hit<1:
                a=(np.arctan2(Y,X)/(2*np.pi)%1)*SW;b=np.arccos(min(max(dz,-1.),1.))/np.pi*(SH-1)
                a0=int(a);b0=int(b);fa=a-a0;fb=b-b0;a0%=SW;a1=(a0+1)%SW;b1=min(b0+1,SH-1)
                w0=(1-fa)*(1-fb)*(1-hit);w1=fa*(1-fb)*(1-hit);w2=(1-fa)*fb*(1-hit);w3=fa*fb*(1-hit)
                r+=sky[b0,a0,0]*w0+sky[b0,a1,0]*w1+sky[b1,a0,0]*w2+sky[b1,a1,0]*w3
                gg+=sky[b0,a0,1]*w0+sky[b0,a1,1]*w1+sky[b1,a0,1]*w2+sky[b1,a1,1]*w3
                bb+=sky[b0,a0,2]*w0+sky[b0,a1,2]*w1+sky[b1,a0,2]*w2+sky[b1,a1,2]*w3
            if hit>0 and bright>1e-5:
                o=t*.006
                wx=tri(noise,X*.2+o,Y*.2,dz*.2)*.02
                n1=tri(noise,X*.33+wx,Y*.33+o,dz*.33+wx);n2=tri(noise,X*1.1+wx*2,Y*1.1-o,dz*1.1+.3)
                mu=np.sqrt(max(1-((th/thmax*n)/(lim+1))**2,0.))
                h=np.exp(.45*n1+.30*n2)*(.25+.75*mu)*bright*hit*.62
                r+=2.6*h;gg+=1.05*h**1.25;bb+=.42*h**1.6
            if gas>0:
                an=.16;lr=np.log(q+.02)
                st=tri(noise,cx*an+.5,cy*an+.2,lr*.10+t*.03);s2=tri(noise,cx*.5+.1,cy*.5+.7,lr*.12+t*.045)
                e=gas*g*np.exp(.45*st+.3*s2)*(1-hit);r+=e*1.5;gg+=e*.72;bb+=e*.36
            I[j,i,0]=r;I[j,i,1]=gg;I[j,i,2]=bb
    return I
@nb.njit(**J)
def infall(W,H,TH,a,heat,gain,sw,noise):
    I=np.zeros((H,W,3),np.float32);D=3.;NS=120;R=2.7*a;c,s=np.cos(sw),np.sin(sw)
    for j in range(H):
        for i in range(W):
            x=(2*(i+.5)/W-1)*TH*W/H;y=(1-2*(j+.5)/H)*TH;l=np.sqrt(1+x*x+y*y);dx=1/l;dy=x/l;dz=y/l
            B=D*dx;q=R*R-D*D+B*B
            if q<=0: continue
            q=np.sqrt(q);s0=max(B-q,.05);ds=(B+q-s0)/NS
            hs=np.sin(i*12.9898+j*78.233)*43758.5453;hs-=np.floor(hs);E=0.;Hh=0.
            for m in range(NS):
                S=s0+(m+hs)*ds;px=-D+dx*S;py=dy*S;pz=dz*S;r=np.sqrt(px*px+py*py+pz*pz)+1e-4;rr=r/R
                if rr>1: continue
                X=(px*c-py*s)/r;Y=(px*s+py*c)/r;Z=pz/r;k=.42+.10*rr
                v=1.15*tri(noise,X*k+.3,Y*k+.6,Z*k+.1)+.6*tri(noise,X*k*2.7,Y*k*2.7+.5,Z*k*2.7+rr*.3)
                d=np.exp(1.7*v-1.9)*(1-rr)**1.5/(rr+.22)*min((S/.8)**2,1.);E+=d;Hh+=d/(1+7*rr)
            e=E*gain/NS;h=Hh*gain/NS*heat
            I[j,i,0]=e+h;I[j,i,1]=.30*e+.85*h;I[j,i,2]=.12*e+.75*h
    return I
@nb.njit(**J)
def cosmic(W,H,TH,cam,M,a,A,B,mix,noise):
    I=np.zeros((H,W,3),np.float32);NS=130;far=1.15
    for j in range(H):
        for i in range(W):
            x=(2*(i+.5)/W-1)*TH*W/H;y=(1-2*(j+.5)/H)*TH;l=np.sqrt(1+x*x+y*y)
            d0=(M[0,0]+M[0,1]*x+M[0,2]*y)/l;d1=(M[1,0]+M[1,1]*x+M[1,2]*y)/l;d2=(M[2,0]+M[2,1]*x+M[2,2]*y)/l
            hs=np.sin(i*12.9898+j*78.233)*43758.5453;hs-=np.floor(hs);r=g=b=0.
            for m in range(NS):
                u=(m+hs)/NS;S=.03+far*u**1.4;w=1.4*u**.4;Q=S/a
                X=cam[0]+d0*Q;Y=cam[1]+d1*Q;Z=cam[2]+d2*Q
                q=tri(A,X,Y,Z)*(1-mix)+tri(B,X,Y,Z)*mix
                q=max(q-.75,0.);e=q*q*w*np.exp(-1.7*u)*min((S/.25)**2,1.);h=e*q*q*.55
                r+=.13*e+1.05*h;g+=.17*e+.60*h;b+=.55*e+.30*h
            I[j,i,0]=r/NS;I[j,i,1]=g/NS;I[j,i,2]=b/NS
    return I
@nb.njit(**J)
def galaxies(I,TH,cam,M,a,gal,tau):
    H,W=I.shape[:2];sc=H/2/TH
    for k in range(len(gal)):
        h1=(k*.61803399)%1;h2=(k*.75487767)%1;h3=(k*.56984029)%1
        on=min(max((tau-4.0-3.5*h1)/.5,0.),1.)
        if on<=0: continue
        fl=on*(1+2.5*np.exp(-((tau-4.5-3.5*h1)/.25)**2))
        for ox in range(-1,2):
            for oy in range(-1,2):
                for oz in range(-1,2):
                    X=gal[k,0]-cam[0]%1+ox;Y=gal[k,1]-cam[1]%1+oy;Z=gal[k,2]-cam[2]%1+oz
                    f=M[0,0]*X+M[1,0]*Y+M[2,0]*Z
                    S=f*a
                    if S<.05 or S>1.1: continue
                    u=W/2+(M[0,1]*X+M[1,1]*Y+M[2,1]*Z)/f*sc;v=H/2-(M[0,2]*X+M[1,2]*Y+M[2,2]*Z)/f*sc
                    fade=min((S-.05)/.08,1.)*min((1.1-S)/.2,1.)
                    R=max(.0016*(.5+1.6*gal[k,3]+h2)/S*sc,.55*H/1080);P=int(4*R)+1
                    if u<-P or u>W+P or v<-P or v>H+P: continue
                    am=fl*fade*(.35+1.6*h2*h2)*min(.5/S,2.5)*.5
                    ca,sa=np.cos(6.28*h3),np.sin(6.28*h3);el=.3+.7*h1
                    for y in range(max(int(v)-P,0),min(int(v)+P+1,H)):
                        for x in range(max(int(u)-P,0),min(int(u)+P+1,W)):
                            dx=x+.5-u;dy=y+.5-v;p=(dx*ca+dy*sa)/R;q=(-dx*sa+dy*ca)/R
                            if R>2: q/=el
                            r2=p*p+q*q
                            if r2>16: continue
                            r=np.sqrt(r2);co=np.exp(-r2*2.2)
                            di=.45*np.exp(-1.3*r)*(1-r/4)
                            if R>2: di*=1+.8*np.cos(2*np.arctan2(q,p)-5*np.log(r+.15))
                            I[y,x,0]+=am*(1.3*co+di*.7);I[y,x,1]+=am*(1.05*co+di*.8);I[y,x,2]+=am*(.75*co+di*1.25)
def up(I): return cv2.resize(I,(W,H),interpolation=cv2.INTER_CUBIC).clip(0)
yy,xx=np.mgrid[0:H,0:W].astype('f4'); X=(2*(xx+.5)/W-1)*TH*W/H; Y=(1-2*(yy+.5)/H)*TH; RR=np.sqrt(X*X+Y*Y)
hw,hh=W//2,H//2
def core(rad,amp,halo):
    s=1/(1+np.exp(np.clip((RR-rad)/(rad*.13),-30,30)))
    g=halo*(.012/(RR+.02))**1.6
    return amp*s[...,None]*np.array([1,.96,.92],'f4')+g[...,None]*np.array([1,.62,.36],'f4')
def frame(t):
    I=np.zeros((H,W,3),'f4')
    if t<9.6:
        x=np.clip((t-.8)/4.4,0,1); R=2.002+12*(1-x**2.2)**1.6
        g=np.sqrt(1-2/R)/np.sqrt(1-2/14.); br=g**4*(1+.9*x) if x<1 else 0.
        r0=42-6*ss(0,5.5,t); r0=r0*np.exp(-np.log(r0/5.)*ss(5.2,9.6,t))
        tm=np.arctan(TH*np.hypot(1,W/H))*1.01
        ty,ph,em=table(r0,max(R,2.002),tm,7000)
        I=bh(W,H,TH,ty,ph,em,tm,.3+.035*t,R,br,.35+1.5*ss(2,5.2,t),t,sky,noise)
        I*=1-ss(9.0,9.6,t)
    elif t<16:
        x=np.clip((t-9.6)/4.6,0,1); a=.03+1.6*(1-x)**2.0*(1+.6*x)
        st=ss(9.6,10.8,t); fz=min(t,14.2)
        I=up(cv2.GaussianBlur(infall(hw,hh,TH,a,.5+2*x,.62*st*(1+1.5*x),.12*(fz-9.6)+.5*x*x,noise),(0,0),max(H/1080,.3)))
        tr=1+(.035*np.sin(2*np.pi*11*t)+.02*np.sin(2*np.pi*17.3*t))*ss(14.2,14.8,t)
        I+=core(.017*tr,9*ss(12,14.2,t),(.25*st+2.2*ss(11,14.2,t))*tr)
    else:
        T=t-16
        rad=.017*np.exp(6.2*T) if T<1.2 else 99.
        # temperature du fond homogene: blanc > or > orange > noir (T ~ 1/a)
        c=ss(.6,4.6,T); lum=5*(1-c)**3.4
        bg=np.array([1,.96*(1-c)**1.6,.92*(1-c)**4],'f4')*lum
        a=.30+.80*(1-np.exp(-T/4.5)); cam=np.array([.2+.004*T,.35,.6+.003*T])
        A,B=.2+.045*T,.12+.01*T
        fw=np.array([np.cos(A)*np.cos(B),np.sin(A)*np.cos(B),np.sin(B)]);rt=np.array([np.sin(A),-np.cos(A),0.]);M=np.c_[fw,rt,np.cross(rt,fw)]
        if T<1.2:
            I+=core(rad,5+4*np.exp(-T*3),2.2*(1+6*T))
            I=np.minimum(I,9.) if T<.6 else I*(1-ss(.8,1.2,T))+bg*ss(.8,1.2,T)
        else: I+=bg
        if T>.8:
            s=ss(1.5,8,T)*2.999; k=int(s)
            w=up(cv2.GaussianBlur(cosmic(hw,hh,TH,cam,M,a,web[k],web[k+1],s-k,noise),(0,0),max(1.4*H/1080,.3)))
            fl=w.mean(2,keepdims=True); I*=1+.35*ss(.8,2.2,T)*(cv2.GaussianBlur(fl,(0,0),H/250)[...,None]/(fl.mean()+1e-6)-1).clip(-1,3)
            I+=w*1.7*ss(2.2,5.5,T)
            galaxies(I,TH,cam,M,a,gal,T)
        I*=1-ss(9.3,10,T)
    return I
def post(I,f):
    s=cv2.resize(I,(W//4,H//4),interpolation=cv2.INTER_AREA).clip(0,12); b=0
    for sg,w in ((H/360,.10),(H/90,.05),(H/28,.035)): b=b+w*cv2.GaussianBlur(s,(0,0),sg)
    I=I+cv2.resize(b.astype('f4'),(W,H),interpolation=cv2.INTER_LINEAR)
    I=I*(1-.28*(RR/RR.max())**2)[...,None]*.85
    I=(I*(2.51*I+.03))/(I*(2.43*I+.59)+.14)
    I=np.clip(I,0,1)**(1/2.2)
    I+=np.random.default_rng(graine(f)).normal(0,.006,(H,W,1)).astype('f4')
    return (I.clip(0,1)*255+.5).astype('u1')
if __name__=='__main__':
    for f in range(F0,F1,FS):
        if os.path.exists(f'{out}/{f:05d}.png'): continue
        cv2.imwrite(f'{out}/{f:05d}.png',post(frame(f/RAL/FPS).astype('f4'),f/RAL)[...,::-1],[cv2.IMWRITE_PNG_COMPRESSION,1])
