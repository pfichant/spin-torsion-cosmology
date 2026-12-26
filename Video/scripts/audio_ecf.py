"""python audio_ecf.py audio_v1.wav sortie.wav"""
import sys,numpy as np
from scipy.io import wavfile
S,a=wavfile.read(sys.argv[1]);a=a/32768.;N=int(39*S);t=np.arange(N)/S;o=np.zeros((N,2))
ss=lambda x,y:(lambda q:q*q*(3-2*q))(np.clip((t-x)/(y-x),0,1))
n=len(a);k=int(18.0*S);o[:k]=a[:k];o[:k]*=(1-ss(16.8,18.0))[:k,None]
sh=int(5.4*S) # pad v1 recale sur les galaxies
i0=int(20*S);seg=a[i0:]*1.3;m=min(len(seg),N-i0-int(7.45*S));j=i0+int(7.45*S);fi=np.clip(np.arange(m)/S/1.5,0,1);o[j:j+m]+=seg[:m]*fi[:,None]
for c in(0,1):
    osc=.5+.5*np.cos(2*np.pi*1.125*(t-16)-2)
    x=.16*np.sin(2*np.pi*(48+c*.3)*t)*(.35+.65*osc)*ss(16.8,18)*(1-.6*ss(20,26))*(1-ss(36.95,38.85))
    f=90+260*ss(19.9,22.5)-250*ss(22.8,24.2);x+=.09*np.sin(2*np.pi*np.cumsum(f)/S+c)*ss(19.9,21)*(1-ss(23.7,24.3))
    for q,g in((24.0,.35),(25.6,.6)):
        u=np.clip(t-q,0,None);x+=(t>=q)*g*np.exp(-u/.8)*np.sin(2*np.pi*(40*u+12*(1-np.exp(-4*u))))*np.clip(u/.01,0,1)
    for h in(130.8,196,261.6,329.6):x+=.022*np.sin(2*np.pi*(h+c*.4)*t+h)*ss(25.8,28)*(1-ss(36.95,38.85))
    o[:,c]+=x
o=np.tanh(o);o*=.85/np.abs(o).max();wavfile.write(sys.argv[2],S,(o*32767).astype('i2'))
