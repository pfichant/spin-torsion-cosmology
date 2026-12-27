"""python voix.py original.m4a voix.wav : nettoyage léger, sans changer le timbre ; pauses de plus de 0,8 s ramenées à 0,8 s"""
import sys,subprocess as sp,numpy as np
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d
S=48000;x=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',sys.argv[1],'-af','highpass=f=70,afftdn=nr=8:nf=-55:tn=1','-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True,check=True).stdout,'f4').copy()
h=S//100;n=len(x)//h;e=20*np.log10(np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))+1e-7);act=maximum_filter1d((e>-46).astype(int),25)>0   # marge de 0,12 s
print('fond %.0f dB, parole %.0f dB'%(np.percentile(e,8),np.percentile(e,85)))
i=np.where(act)[0];a,b=i[0],i[-1]+1;out=[];k=a;f=int(.02*S);ramp=np.linspace(0,1,f)
while k<b:
    j=k
    while j<b and act[j]==act[k]: j+=1
    y=x[k*h:j*h].copy()
    if not act[k] and len(y)>int(.56*S):
        m=int(.28*S);g=y[:m].copy();d=y[-m:].copy();g[-f:]=g[-f:]*(1-ramp)+d[:f]*ramp;y=np.r_[g,d[f:]]
    out.append(y);k=j
y=np.concatenate(out);y[:f]*=ramp;y[-f:]*=1-ramp;wavfile.write('/tmp/v0.wav',S,y.astype('f4'))
sp.run(['ffmpeg','-v','error','-y','-i','/tmp/v0.wav','-af','equalizer=f=3200:t=q:w=1:g=1.5,acompressor=threshold=-26dB:ratio=2:attack=10:release=160,loudnorm=I=-17:TP=-2:LRA=7','-ar',str(S),'-ac','1','-c:a','pcm_s16le',sys.argv[2]],check=True);print('durée',round(len(y)/S,1),'s (original',round(len(x)/S,1),')')
