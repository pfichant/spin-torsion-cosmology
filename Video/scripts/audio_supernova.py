"""Allonge l'intro de 4 s et ajoute l'explosion (choc à 3 s). python audio_supernova.py corps.wav sortie.wav"""
import sys,numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt
S,a=wavfile.read(sys.argv[1]);a=a/32768.;n4=4*S;i=5*S;k=S//2
o=np.zeros((len(a)+n4,2));o[:i+k]=a[:i+k];w=np.linspace(0,1,k)[:,None]
o[i:i+k]=o[i:i+k]*np.cos(w*np.pi/2)+a[i-n4:i-n4+k]*np.sin(w*np.pi/2);o[i+k:]=a[i-n4+k:]
t=np.arange(int(7*S))/S;r=np.random.default_rng(12)
for c in(0,1):
    n=r.standard_normal(len(t));lo=sosfilt(butter(3,140,fs=S,output='sos'),n);lo/=lo.std();hi=sosfilt(butter(2,[200,1500],btype='band',fs=S,output='sos'),n);hi/=hi.std()
    x=.60*np.sin(2*np.pi*(34*t+16*(1-np.exp(-3*t))))*np.exp(-t/1.1)+.17*lo*np.exp(-t/1.9)+.05*hi*np.exp(-t/.7)
    o[3*S:3*S+len(t),c]+=x*np.clip(t/.02,0,1)*np.clip((7-t)/1,0,1)
m=np.arange(int(1.5*S))/S;o[int(1.5*S):3*S]+=(.10*np.sin(2*np.pi*(60*m+45*m**2))*(m/1.5)**2)[:,None]*np.clip((1.5-m)/.05,0,1)[:,None]
o=np.tanh(o);p=np.abs(o).max();o*=.85/p;wavfile.write(sys.argv[2],S,(o*32767).astype('i2'));print('corps',len(o)/S,'s')
