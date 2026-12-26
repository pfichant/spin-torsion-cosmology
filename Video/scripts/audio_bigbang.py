"""Insere le Big Bang de l'univers-enfant (2,8 s a 25,2 s). python audio_bigbang.py audio_ecf.wav audio_v1.wav sortie.wav"""
import sys,numpy as np
from scipy.io import wavfile
S,a=wavfile.read(sys.argv[1]);_,b=wavfile.read(sys.argv[2]);a=a/32768.;b=b/32768.
i=int(25.2*S);n=int(2.8*S);k=int(.15*S)
o=np.concatenate([a[:i],np.zeros((n,2)),a[i:]]);r=np.linspace(1,0,k)[:,None]
o[i-k:i]*=r;o[i+n:i+n+k]*=r[::-1]
s=i+int(.7*S);m=int(4*S);g=b[16*S:16*S+m]*1.0;g[-S:]*=np.linspace(1,0,S)[:,None];o[s:s+m]+=g
o=np.tanh(o*1.05);o*=.85/np.abs(o).max();wavfile.write(sys.argv[3],S,(o*32767).astype('i2'));print(len(o)/S)
