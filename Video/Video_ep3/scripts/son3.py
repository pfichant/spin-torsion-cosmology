"""python son3.py sortie.wav TO TF voix.wav son_ep2.wav TO_ep2 son_collision.wav : nouvelles scènes + extraits déjà mixés, fondus enchaînés"""
import sys,json
from bruitage import *
out,TO,TF,vx,s2,TO2,sc=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5],float(sys.argv[6]),sys.argv[7]
M=json.load(open(sys.argv[8]));D=TO+M['corps']+TF;P=Piste(D,3);r=np.random.default_rng(9);V=lambda t:TO+t;TC=V(M['C']);TE=V(M['corps'])
for a,b,n in((0,TO,(65.41,130.81,196,246.94)),(V(0),V(17),(73.42,146.83,220,293.66)),(V(17),V(41.5),(61.74,92.5,146.83,185)),(V(41.5),V(62),(58.27,116.54,174.61,233.08)),(TC,TE,(65.41,130.81,196,329.63)),(TE,D,(65.41,130.81,196,261.63))): P.nappe(a,b,n,g=.05)
for q in np.linspace(1,16,16): P.cloche(V(q),r.choice([440,587.33,739.99,880]),.022,r.uniform(.1,.9),3.5)
P.cloche(V(1.5),293.66,.06,.7);P.cloche(V(4),440,.06,.7);P.fluide(V(16.5),V(33),.07);P.souffle(V(17.2),V(27),1600,350,.09,.25)
# désordre -> accord : 24 voix dont les hauteurs, d'abord aléatoires, convergent quand les régions s'alignent
u=np.arange(int(24*S))/S;k=lis((u-5)/12)
for i in range(24): f=[123.47,185,246.94,369.99][i%4];f0=f*2**r.uniform(-.45,.45);P.pose(V(17),np.sin(2*np.pi*np.cumsum(f0*(1-k)+f*k)/S+i)*lis(u/3)*lis((24-u)/3),r.uniform(0,1),.011,.6)
P.boum(V(34.5),.4,44,5);P.cloche(V(34.6),493.88,.08,.5,6);P.boum(V(42),.22,38);P.cloche(V(42.6),349.23,.07,.3,5);P.cloche(V(43.4),233.08,.06,.7,5);P.boum(V(51),.5,33,6)
for i in range(6): P.cloche(TC+.9+1.1*i,[261.63,329.63,392,493.88,523.25,659.26][i],.06,.2+.12*i,4.5)
P.cloche(TE+.4,261.63,.07,.5,6);P.cloche(TE+17.4,196,.07,.5,6)
s,v=wavfile.read(vx);assert s==S;v=v/32768.;v=np.r_[np.zeros(int(.8*S)),v];v=np.r_[v,np.zeros(P.n-len(v))];P.fin(out,v)
s,x=wavfile.read(out);x=x/2147483000.;A={'ep2':wavfile.read(s2)[1]/2147483000.,'col':wavfile.read(sc)[1]/2147483000.}
for w,a,d,t in M['extraits']:   # source, début dans la source, durée, instant dans le corps
    m=.5;o=TO2 if w=='ep2' else 0;i0=int((o+a)*S)-int(m*S);n=int((d+2*m)*S);y=A[w][max(i0,0):i0+n];y=np.r_[np.zeros((max(-i0,0),2)),y];y=np.r_[y,np.zeros((n-len(y),2))];u=np.arange(n)/S;y=y*(lis(u/(2*m))*lis((d+2*m-u)/(2*m)))[:,None];j=int((TO+t-m)*S);x[j:j+n]+=y
pk=np.abs(x).max(1);red=uniform_filter1d(minimum_filter1d(np.minimum(1,.80/np.maximum(pk,1e-9)),481),481);x*=red[:,None];import pyloudnorm as pl;print('épisode 3 :',round(pl.Meter(S).integrated_loudness(x),1),'LUFS, crête',round(20*np.log10(np.abs(x).max()),1),'dB, durée',round(len(x)/S,2));wavfile.write(out,S,(x*2147483000).astype('i4'))
