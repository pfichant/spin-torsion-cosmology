"""Moteur de bruitage 48 kHz stéréo, entièrement synthétisé : nappes, réverbération à convolution, textures, impacts, mixage et sonie."""
import numpy as np
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d,minimum_filter1d
S=48000
def lis(x): x=np.clip(x,0,1);return x*x*(3-2*x)
class Piste:
    def __init__(s,duree,graine=1): s.n=int(duree*S);s.sec=np.zeros((s.n,2),'f4');s.rev=np.zeros((s.n,2),'f4');s.r=np.random.default_rng(graine)
    def pose(s,t,x,pan=.5,g=1.,rev=.3):
        """x mono ou stéréo ; pan constant ou courbe (puissance constante) ; rev = envoi vers la réverbération"""
        i=int(t*S);k=max(0,-i);i=max(i,0);x=x[k:][:max(0,s.n-i)]
        if not len(x): return
        if x.ndim==1:
            p=np.asarray(pan);p=p[k:][:len(x)] if p.ndim else p;x=np.stack([x*np.cos(p*np.pi/2),x*np.sin(p*np.pi/2)],1)*1.2
        s.sec[i:i+len(x)]+=(g*x).astype('f4');s.rev[i:i+len(x)]+=(g*rev*x).astype('f4')
    def bruit(s,d): return s.r.normal(size=(int(d*S),2))
    def bande(s,x,a,b,o=2): return sosfilt(butter(o,[a,b],'band',fs=S,output='sos'),x,axis=0)
    def nappe(s,t0,t1,notes,g=.05,brillance=5,fondu=2.5):
        """accord : 5 voix désaccordées par note, harmoniques qui s'ouvrent et se ferment lentement"""
        t0=max(t0-fondu/2,0);t1=t1+fondu/2;u=np.arange(int((t1-t0)*S))/S;env=lis(u/fondu)*lis((t1-t0-u)/fondu);o=np.zeros((len(u),2),'f4')
        for f in notes:
            for v in range(5):
                de=1+(v-2)*.0016+s.r.normal(0,.0003);vib=.0009*np.sin(2*np.pi*s.r.uniform(.07,.2)*u+s.r.uniform(0,6))/.12;ph=2*np.pi*f*de*u+vib*f*.12;p=.5+.4*(v-2)/2
                w=0
                for h in range(1,int(brillance)+1):
                    if f*h>5000: break
                    ouv=.55+.45*np.sin(2*np.pi*u/s.r.uniform(9,17)+s.r.uniform(0,6));w=w+np.sin(h*ph+s.r.uniform(0,6))*h**-1.7*(ouv if h>1 else 1)
                o[:,0]+=(w*np.cos(p*np.pi/2)).astype('f4');o[:,1]+=(w*np.sin(p*np.pi/2)).astype('f4')
        s.pose(t0,o*env[:,None],g=g/len(notes)**.6,rev=.45)
    def cloche(s,t,f,g=.06,pan=.5,d=4.,dure=1.):
        """cristal : partiels légèrement inharmoniques, chacun avec son amortissement"""
        u=np.arange(int(d*S))/S;x=0
        for m,a,k in((1,1,1),(2.003,.45,1.7),(3.01,.22,2.4),(4.17,.16,3.3),(5.43,.09,4.5),(6.8,.05,6)): x=x+a*np.sin(2*np.pi*f*m*u+m)*np.exp(-u*k*1.15*dure)
        s.pose(t,x*np.clip(u/.004,0,1)*np.clip((d-u)/.3,0,1),pan,g,.8)
    def boum(s,t,g=.5,f=42,d=4.5):
        """impact grave : fréquence qui descend, corps à 2f pour les petits haut-parleurs, souffle filtré, sans claquement"""
        u=np.arange(int(d*S))/S;ph=2*np.pi*np.cumsum(f*(1+1.1*np.exp(-u*7)))/S;x=np.tanh(1.5*np.sin(ph)*np.exp(-u*1.25)+.45*np.sin(2*ph)*np.exp(-u*2.2)+.2*np.sin(3*ph)*np.exp(-u*3))*lis(u/.03)*np.clip((d-u)/.5,0,1)
        s.pose(t,x,.5,g,.35);b=s.bande(s.bruit(d),70,900)*(np.exp(-u*1.7)*lis(u/.06))[:,None];s.pose(t,b,g=g*.22,rev=.9)
    def souffle(s,t0,t1,a,b,g=.1,montee=.7,rev=.6):
        """souffle dont la hauteur glisse de a à b Hz (montée puis relâche)"""
        d=t1-t0;n=int(d*S);x=s.r.normal(size=(n,2));o=np.zeros((n,2));pas=2400;w=np.hanning(2*pas)[:,None]
        for i in range(0,n-2*pas,pas): q=i/n;fc=a*(b/a)**q;y=x[max(i-4800,0):i+2*pas];o[i:i+2*pas]+=s.bande(y,fc*.72,min(fc*1.4,20000))[-2*pas:]*w
        u=np.arange(n)/n;e=np.where(u<montee,lis(u/montee)**1.5,lis((1-u)/(1-montee)));s.pose(t0,o*e[:,None],g=g,rev=rev)
    def fluide(s,t0,t1,g=.06):
        """texture de fluide : trois bandes de bruit très grave dont l'intensité ondule, large en stéréo"""
        d=t1-t0+3;t0=max(t0-1.5,0);u=np.arange(int(d*S))/S;o=0
        for a,b,k in((45,130,1.),(130,340,.7),(340,900,.28)):
            y=s.bande(s.bruit(d),a,b);m=np.stack([.55+.45*np.sin(2*np.pi*u/s.r.uniform(4,8)+s.r.uniform(0,6)) for _ in(0,1)],1);o=o+k*y/y.std()*m
        s.pose(t0,o*(lis(u/2.5)*lis((d-u)/2.5))[:,None],g=g,rev=.25)
    def fin(s,sortie,voix=None,cible=-16.):
        n=int(4.2*S);u=np.arange(n)/S;ir=np.random.default_rng(77).normal(size=(n,2));g1=sosfilt(butter(1,2600,fs=S,output='sos'),ir,axis=0);ir=(ir*.25*np.exp(-u*3.2)[:,None]+g1*np.exp(-u*1.45)[:,None])*lis(u/.012)[:,None]
        for q,a in((.019,.5),(.031,-.4),(.047,.32),(.071,-.25)): ir[int(q*S),0]+=a*6;ir[int(q*1.17*S),1]+=a*6
        ir/=np.sqrt((ir**2).sum(0));h=np.stack([fftconvolve(s.rev[:,c],ir[:,c])[:s.n] for c in(0,1)],1);x=s.sec+h*.9
        x=sosfiltfilt(butter(2,26,'high',fs=S,output='sos'),x,axis=0);t=np.arange(s.n)/S
        # égalisation : moins d'extrême grave, plus de médiums et d'aigus, et une couche d'air très faible
        x=x-.35*sosfilt(butter(1,75,fs=S,output='sos'),x,axis=0)+.7*sosfilt(butter(1,380,'high',fs=S,output='sos'),x,axis=0)+1.3*sosfilt(butter(1,1500,'high',fs=S,output='sos'),x,axis=0)
        air=s.bande(np.random.default_rng(5).normal(size=(s.n,2)),2500,9000,1);x=x+air/air.std()*np.sqrt((x**2).mean())*.022*(.6+.4*np.sin(2*np.pi*t/11))[:,None]
        if voix is not None:
            e=uniform_filter1d((uniform_filter1d(np.abs(voix),int(.7*S))>.01).astype(float),int(.35*S));x=x*(1-.68*np.clip(e,0,1))[:,None]+voix[:,None]*np.array([[1.,1.]])
        x*=(lis(t/1.5)*lis((s.n/S-t)/3))[:,None]
        import pyloudnorm as pl
        L=pl.Meter(S).integrated_loudness(x);x*=10**((cible-L)/20)
        pk=np.abs(x).max(1);red=minimum_filter1d(np.minimum(1,.80/np.maximum(pk,1e-9)),481);red=uniform_filter1d(red,481);x=x*red[:,None]    # limiteur à anticipation (5 ms)
        print('sonie avant',round(L,1),'après',round(pl.Meter(S).integrated_loudness(x),1),'LUFS ; crête',round(20*np.log10(np.abs(x).max()),1),'dB ; réduction maxi',round(20*np.log10(red.min()),1),'dB');assert np.abs(x).max()<.9
        wavfile.write(sortie,S,(x*2147483000).astype('i4'))
