"""Bande-son synthetisee (26 s, 48 kHz). python audio.py sortie.wav"""
import sys,numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
S=48000;t=np.arange(26*S)/S;r=np.random.default_rng(3)
ss=lambda a,b:(lambda x:x*x*(3-2*x))(np.clip((t-a)/(b-a),0,1))
lp=lambda x,f:sosfilt(butter(3,f,fs=S,output='sos'),x)
ch=[]
for c in range(2):
    n=r.standard_normal(len(t)); br=lp(n,110); br/=br.std()
    f=62-34*ss(1,9); dr=np.sin(2*np.pi*np.cumsum(f)/S+c*.4)+.4*np.sin(4*np.pi*np.cumsum(f)/S)
    e=ss(0,1.5)*(1-ss(13.6,14.25)); x=e*(.10*br+.20*dr)*(.6+.6*ss(1,5))
    f2=70+500*ss(9.8,14.2)**2; w=lp(n,1800); w/=w.std()
    x+=(.07*np.sin(2*np.pi*np.cumsum(f2)/S)+.05*w)*ss(10,14)**1.5*(1-ss(14.1,14.25))
    x+=.012*np.sin(2*np.pi*(1200+3*c)*t)*ss(14.3,15)*(1-ss(15.9,16))
    u=np.clip(t-16,0,None);on=t>=16
    fb=34+70*np.exp(-u*3); x+=on*.75*np.exp(-u/1.3)*np.sin(2*np.pi*np.cumsum(fb*on)/S)*np.clip(u/.01,0,1)
    x+=on*.10*br*np.exp(-u/1.6)*np.clip(u/.02,0,1)
    for k,(g,p) in enumerate([(65.41,0),(98,.3),(130.81,.6),(196,1.2),(246.94,2.),(329.63,2.8),(392,3.6)]):
        for d in(-.25,.3): x+=.032*np.sin(2*np.pi*(g+d*(1+c*.5))*t+k+c)*ss(17+p,20+p)*(1+.25*np.sin(.9*t+k))
    x*=1-ss(25,26); ch.append(x)
a=np.tanh(np.array(ch).T*1.1); a*=.85/np.abs(a).max(); wavfile.write(sys.argv[1],S,(a*32767).astype('i2')); print('ok',np.abs(a[int(14.4*S):int(15.8*S)]).max())
