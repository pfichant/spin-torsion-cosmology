"""python audio_final.py corps.wav sortie.wav [voix.wav duree] fin : ouverture (10 s, ou duree avec voix) + corps + ambiance des pages finales (fin, en s)"""
import sys,numpy as np
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
FIN=float(sys.argv.pop()); S,a=wavfile.read(sys.argv[1]);a=a/32768.   # FIN : durée des deux pages finales
def pad(T,notes):
    t=np.arange(int(round(T*S)))/S;e=np.clip(t/2,0,1)*np.clip((T-t)/2,0,1);o=[]
    for c in(0,1): o.append(e*sum(.035*np.sin(2*np.pi*(f+d*(1+.5*c))*t+k+c)*(1+.25*np.sin(.7*t+k)) for k,f in enumerate(notes) for d in(-.25,.3)))
    return np.array(o).T
if len(sys.argv)>3:
    _,v=wavfile.read(sys.argv[3]);assert _==S; v=v/32768.;T=float(sys.argv[4]);p=.8*pad(T,(130.81,196,261.63,329.63));n=len(p);v=np.r_[v,np.zeros(max(n-len(v),0))][:n]
    # musique baissée de 9 dB tant que la voix parle (enveloppe lissée)
    k=int(.35*S);U=lambda x,m:uniform_filter1d(x.astype(float),m);env=U(np.abs(v)>.012,2*k)>.01;g=U(env,k);p=p*(1-.65*np.clip(g,0,1))[:,None]+v[:,None]
else: p=pad(10,(65.41,98,130.81,196))
o=np.concatenate([p,a,pad(FIN,(65.41,98,130.81,196,246.94,329.63))])
wavfile.write(sys.argv[2],S,(np.clip(o,-1,1)*32767).astype('i2'));print(len(o)/S,'pic',np.abs(o).max())
