"""python audio_rythme.py entree.wav sortie.wav : étire le son selon rythme.py, sans changer la hauteur (ffmpeg, filtre rubberband)"""
import sys,os,subprocess,numpy as np
from scipy.io import wavfile
from rythme import SEG,DEB
S=48000; e,s=sys.argv[1:3]; V={}
for r in {x[2] for x in SEG}:
    t=f'{s}.{r}.wav'; subprocess.run(['ffmpeg','-v','error','-y','-i',e,'-af',f'rubberband=tempo={1/r}:pitchq=quality:transients=crisp','-c:a','pcm_f32le',t] if r>1 else ['ffmpeg','-v','error','-y','-i',e,'-c:a','pcm_f32le',t],check=True)
    V[r]=wavfile.read(t)[1].astype(float); os.remove(t)
N=int(DEB[-1])*1600; o=np.zeros((N,2)); F=int(.12*S)   # fondu enchaîné de part et d'autre de chaque raccord
for (a,b,r),d in zip(SEG,DEB):
    i0,i1=int(d)*1600,int(d)*1600+(b-a)*r*1600; j0,j1=max(i0-F,0),min(i1+F,N); x=V[r]; k=a*r*1600+np.arange(j0,j1)-i0
    y=np.where(((k>=0)&(k<len(x)))[:,None],x[np.clip(k,0,len(x)-1)],0); n=np.arange(j0,j1); g=np.ones(len(n))
    if i0>0: g*=np.sin(np.pi/2*np.clip((n-(i0-F))/(2*F),0,1))
    if i1<N: g*=np.cos(np.pi/2*np.clip((n-(i1-F))/(2*F),0,1))
    o[j0:j1]+=y*g[:,None]
p=np.abs(o).max(); o*=min(1,.95/p); wavfile.write(s,S,(o*32767).astype('i2')); print('animation',N/S,'s, pic',round(p,3))
