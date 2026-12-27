#!/usr/bin/env python3
"""Reproduit l'épisode 2 à partir de zéro (lanceur écrit le 27/12/2026 d'après lanceurs_origine/fabriquer.py ; les scripts sont ceux de la vidéo publiée).

  python reproduire.py              version française (reprend où elle s'était arrêtée)
  python reproduire.py --langue en  version anglaise
  python reproduire.py --controle   recalcule 6 images et les compare à controle/
Options : --processus N   --voix fichier.wav (défaut : voix/voix_fr.wav ou voix/voix_en.wav si présent, sinon ouverture muette de 12 s)
"""
import argparse,os,subprocess as sp,sys
from concurrent.futures import ThreadPoolExecutor
a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);a.add_argument('--voix');a.add_argument('--processus',type=int,default=os.cpu_count());a.add_argument('--langue',choices=('fr','en'),default='fr');a.add_argument('--controle',action='store_true');o=a.parse_args()
if o.voix: o.voix=os.path.abspath(o.voix)
R=os.path.dirname(os.path.abspath(__file__));os.chdir(R);SIM='travail/simu.npz';LG='fr' if o.controle else o.langue;T='travail' if LG=='fr' else 'travail/en';os.makedirs(T+'/seg',exist_ok=True);PY=sys.executable;sys.path.insert(0,'scripts');from rythme import N,livre;PAS=135
if not o.voix and os.path.exists(f'voix/voix_{LG}.wav'): o.voix=f'voix/voix_{LG}.wav'
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',PYTHONUTF8='1',ECF_LANGUE=LG)
if not os.path.exists(SIM): sp.run([PY,'scripts/simu.py',SIM],check=True)
if o.controle:
    import cv2,numpy as np
    os.makedirs('travail/controle',exist_ok=True);ok=True
    for f in sorted(os.listdir('controle')):
        i=int(f[:5]);s='travail/controle/'+f;sp.run([PY,'scripts/rendu.py',SIM,s,str(i),'0','fr'],check=True)
        x=cv2.resize(cv2.imread(s),(480,270),interpolation=cv2.INTER_AREA).astype(float);e=np.abs(x-cv2.imread('controle/'+f).astype(float)).mean();ok&=e<1;print(f'image {i:5d} : écart moyen {e:.4f} niveau sur 255 ->','OK' if e<1 else 'DIFFÉRENT')
    sys.exit(0 if ok else 1)
nb=lambda f:int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f]).strip())   # un segment tronqué décale tout le montage
def seg(i):
    f=f'{T}/seg/{i:05d}.mp4'
    if not os.path.exists(f): sp.run([PY,'scripts/rendu.py',SIM,f+'.tmp.mp4',str(i),str(min(i+PAS,N)),LG],check=True);os.replace(f+'.tmp.mp4',f);print('segment',i,'fini',flush=True)
seg(0)
with ThreadPoolExecutor(o.processus) as x: list(x.map(seg,range(PAS,N,PAS)))
for i in range(0,N,PAS): assert nb(f'{T}/seg/{i:05d}.mp4')==min(PAS,N-i),f'segment {i} incomplet : supprimez-le et relancez'
open(T+'/liste.txt','w').write(''.join(f"file 'seg/{i:05d}.mp4'\n" for i in range(0,N,PAS)))
for s,f in((17,'b1'),(129,'b2')): sp.run([PY,'scripts/rendu.py',SIM,f'{T}/{f}.png',str(int(livre(s)*30)),'0'],check=True,env={**os.environ,'SANS_TEXTE':'1'})
sp.run([PY,'scripts/pages.py',T+'/b1.png',T+'/b2.png',T]+(['voix'] if o.voix else []),check=True)
TO=12.
if o.voix: TO=round(float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o.voix]))+2.2,1)
TF=32.;sp.run([PY,'scripts/son.py',T+'/son.wav',str(TO),str(TF)]+([o.voix] if o.voix else []),check=True)
im=lambda f,d:['-loop','1','-framerate','30','-t',str(d),'-i',f'{T}/{f}.png'];fd=lambda i,d,x='':f"[{i}:v]{x}format=yuv420p,setsar=1,fade=in:st=0:d=0.8,fade=out:st={d-.8}:d=0.8[v{i}]"
AS=''
if o.voix and LG=='en': sp.run([PY,'scripts/sous_titres_en.py',T+'/voix.ass'],check=True);AS=f'ass={T}/voix.ass:fontsdir=polices,'
S,TI=('ecf_ep2_secteur_sombre_FR.mp4','Le secteur sombre : une géométrie, plusieurs espèces (ECF, épisode 2)') if LG=='fr' else ('ecf_ep2_dark_sector_EN.mp4','The Dark Sector: One Geometry, Several Species (ECF, Episode 2)')
if os.path.exists(S): S=S.replace('.mp4','_nouveau.mp4')
sp.run(['ffmpeg','-v','error','-y',*im('ouverture',TO),'-f','concat','-i',T+'/liste.txt',*im('fin1',17),*im('fin2',15),'-i',T+'/son.wav','-filter_complex',';'.join([fd(0,TO,AS),'[1:v]format=yuv420p,setsar=1[v1]',fd(2,17),fd(3,15)])+';[v0][v1][v2][v3]concat=n=4:v=1[v]','-map','[v]','-map','4:a','-c:v','libx264','-preset','fast','-crf','18','-maxrate','20M','-bufsize','40M','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','320k','-movflags','+faststart','-metadata','title='+TI,'-metadata','artist=Pascal Fichant','-metadata','copyright=© 2026 Pascal Fichant, CC BY 4.0',S],check=True)
sp.run(['ffmpeg','-v','error','-i',S,'-f','null','-'],check=True);print('Terminé, lecture complète vérifiée :',S)
