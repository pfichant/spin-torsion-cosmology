"""Flashs (critère WCAG 2.3.1) : variations de luminance relative >= 10 % en sens opposés, côté sombre < 0,80, sur >= 25 % d'une fenêtre de 341x256 px (base 1024x768) ou plus. Limite : 3 par seconde."""
import subprocess as sp,numpy as np,sys
v=sys.argv[1];w,h=96,54;P=sp.Popen(['ffmpeg','-v','error','-i',v,'-vf',f'scale={w}:{h}:flags=area,format=rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
c=np.arange(256)/255;lin=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4).astype('f4');F=[]
while True:
    b=P.stdout.read(w*h*3)
    if len(b)<w*h*3: break
    F.append(lin[np.frombuffer(b,'u1').reshape(h,w,3)]@np.array([.2126,.7152,.0722],'f4'))
L=np.array(F);n=len(L)
# extremum suivi par pixel : transitions >= 0,10 entre extremums successifs
ext=L[0].copy();sens=np.zeros((h,w),int);T=np.zeros((n,h,w),bool);S=np.zeros((n,h,w),'i1')
mx=L[0].copy();mn=L[0].copy()
for i in range(1,n):
    x=L[i];up=(x-mn>=.1)&(mn<.8)&(sens!=1);dn=(mx-x>=.1)&(x<.8)&(sens!=-1)
    S[i][up]=1;S[i][dn]=-1;sens[up]=1;sens[dn]=-1;mx=np.where(up|dn,x,np.maximum(mx,x));mn=np.where(up|dn,x,np.minimum(mn,x))
from scipy.ndimage import uniform_filter
# transitions regroupées sur 1/3 s
k=10;kw,kh=int(w/3),int(h/3);res=[]
for sg in(1,-1):
    A=(S==sg);C=np.cumsum(A,0)
    for i in range(k,n):
        g=((C[i]-C[i-k])>0).astype('f4')
        if g.mean()>.02: res.append((i,sg,float(uniform_filter(g,(kh,kw),mode='constant').max()),float(g.mean())))
ev=[]
for i,sg,loc,gl in sorted(res):
    if loc>=.25:
        if ev and ev[-1][2]==sg and i-ev[-1][1]<=6: ev[-1][1]=i;ev[-1][3]=max(ev[-1][3],gl)
        else: ev.append([i,i,sg,gl])
f=lambda i:f'{int(i/30//60)}:{i/30%60:04.1f}'
m=L.mean((1,2));print('##',v.split('/')[-1],n,'images');print('transitions locales >=10% :',[(f(a-k),f(b),'+' if s>0 else '-',f'{100*g:.0f}% écran') for a,b,s,g in ev])
# transitions par pixel dans toute fenêtre d'une seconde : 2 transitions opposées = 1 flash
C=np.concatenate([np.zeros((1,h,w),'i4'),np.cumsum(S!=0,0,dtype='i4')]);pire=[]
for i in range(30,n+1):
    g=C[i]-C[i-30]
    if g.max()>=2: pire.append((float((g>=2).mean()),float((g>=4).mean()),float((g>=7).mean()),i))
a=max(pire);b=max(pire,key=lambda x:x[1]);c3=max(x[2] for x in pire)
print(f'>=1 flash en 1 s : au plus {100*a[0]:.0f}% écran (fin {f(a[3])}) ; >=2 : {100*b[1]:.1f}% (fin {f(b[3])}) ; >3 : {100*c3:.1f}%')
g=[];
for x in pire:
    if x[0]>=.1:
        if g and x[3]-g[-1][1]<=30: g[-1][1]=x[3];g[-1][2]=max(g[-1][2],x[0])
        else: g.append([x[3],x[3],x[0]])
print('flashs sur >=10 % écran :',[(f(max(p-30,0)),f(q),f'{100*s:.0f}%') for p,q,s in g])
