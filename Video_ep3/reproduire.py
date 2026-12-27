#!/usr/bin/env python3
"""Reproduit l'épisode 3 à partir de zéro (lanceur écrit le 27/12/2026 d'après lanceurs_origine/ ; les scripts sont ceux de la vidéo publiée).
L'épisode reprend trois extraits de l'épisode 2 : lancez d'abord ../Video_ep2/reproduire.py dans la même langue.

  python reproduire.py              version française (reprend où elle s'était arrêtée)
  python reproduire.py --langue en  version anglaise
  python reproduire.py --controle   recalcule 6 images et les compare à controle/ (sans l'épisode 2)
Options : --processus N   --voix fichier.wav (défaut : voix/voix_fr.wav ou voix/voix_en.wav si présent, sinon ouverture muette de 12 s)
"""
import argparse,os,sys,json,subprocess as sp
from concurrent.futures import ThreadPoolExecutor
a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);a.add_argument('--voix');a.add_argument('--langue',choices=('fr','en'),default='fr');a.add_argument('--processus',type=int,default=os.cpu_count());a.add_argument('--controle',action='store_true');o=a.parse_args();LG='fr' if o.controle else o.langue
if o.voix: o.voix=os.path.abspath(o.voix)
os.chdir(os.path.dirname(os.path.abspath(__file__)));T0='travail';T=T0 if LG=='fr' else T0+'/en';E2='../Video_ep2';PY=sys.executable
if not os.path.exists(E2+'/scripts/anglais.py'): sys.exit('Le dossier Video_ep2 doit se trouver à côté de Video_ep3.')
if not o.voix and os.path.exists(f'voix/voix_{LG}.wav'): o.voix=f'voix/voix_{LG}.wav'
os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',PYTHONUTF8='1',ECF_LANGUE=LG,PYTHONPATH=os.path.abspath(E2+'/scripts'))
for d in(T+'/seg',T+'/seg3',T0+'/controle'): os.makedirs(d,exist_ok=True)
run=lambda *c:sp.run([PY,*map(str,c)],check=True)
NAI,ANN=T0+'/naissance.npz',T0+'/annih.npz'
if not os.path.exists(NAI): run('scripts/naissance.py',NAI,3)      # 3 : graine utilisée pour la vidéo
if not os.path.exists(ANN): run('scripts/annihilation.py',ANN,100)
if o.controle:
    import cv2,numpy as np
    ok=True
    for f in sorted(os.listdir('controle')):
        p,i=f[0],int(f[1:6]);s=T0+'/controle/'+f
        if p=='K': run('scripts/collision.py',ANN,s,i,i+1)
        else: run('scripts/nouveau.py',NAI,s,i,i+1,p)
        x=cv2.resize(cv2.imread(s),(480,270),interpolation=cv2.INTER_AREA).astype(float);e=np.abs(x-cv2.imread('controle/'+f).astype(float)).mean();ok&=e<1;print(f'image {f[:6]} : écart moyen {e:.4f} niveau sur 255 ->','OK' if e<1 else 'DIFFÉRENT')
    sys.exit(0 if ok else 1)
sys.path.insert(0,E2+'/scripts');from rythme import livre,N as N2
if not os.path.exists(f'{E2}/{T}/son.wav'): sys.exit(f"Il manque l'épisode 2 : lancez d'abord  python {E2}/reproduire.py --langue {LG}")
NA,NC=62*30,24*30;NK=int(sp.check_output([PY,'-c',"import sys;sys.path.insert(0,'scripts');sys.argv=['x'];import collision;print(collision.NI)"]))
def seg(x):
    p,i,n=x;f=f'{T}/seg3/{p}{i:05d}.mp4' if p!='K' else f'{T}/seg/{i:05d}.mp4';e=str(min(i+90,n))
    if not os.path.exists(f): run(*(('scripts/collision.py',ANN,f+'.tmp.mp4',i,e) if p=='K' else ('scripts/nouveau.py',NAI,f+'.tmp.mp4',i,e,p)));os.replace(f+'.tmp.mp4',f);print('segment',p,i,'fini',flush=True)
with ThreadPoolExecutor(o.processus) as x: list(x.map(seg,[(p,i,n) for p,n in(('A',NA),('C',NC),('K',NK)) for i in range(0,n,90)]))
def dur(f): return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
nb=lambda f:int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f]).strip())   # un segment tronqué décale tout le montage
def liste(n,fs,t):
    assert sum(map(nb,fs))==t,f'segments incomplets ({n})';open(f'{T}/{n}.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in fs))
g=lambda d,p='':[f'{d}/{f}' for f in sorted(os.listdir(d)) if f.startswith(p) and 'tmp' not in f]
liste('lA',g(T+'/seg3','A'),NA);liste('lC',g(T+'/seg3','C'),NC);liste('l2',g(f'{E2}/{T}/seg'),N2);liste('lK',g(T+'/seg'),NK)
q=lambda s:round(livre(s)*30)/30
X=[(q(54.42),q(71.2)),(q(71.4),q(89.1)),(q(154.45),q(174.7))];K=NK/30
L=[62.]+[X[0][1]-X[0][0],K,X[1][1]-X[1][0],X[2][1]-X[2][0]]+[24.];P=[sum(L[:i]) for i in range(7)]
json.dump({'corps':P[6],'C':P[5],'extraits':[['ep2',X[0][0],L[1],P[1]],['col',0,L[2],P[2]],['ep2',X[1][0],L[3],P[3]],['ep2',X[2][0],L[4],P[4]]]},open(T+'/montage.json','w'))
TF=32;vx=o.voix
if not vx:   # sans voix : piste muette, ouverture de 12 s
    vx=T+'/muet.wav';sp.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=48000:cl=mono','-t','9.8','-c:a','pcm_s16le',vx],check=True)
TO=round(dur(vx)+2.2,1);TO2=round(dur(f'{E2}/{T}/son.wav')-N2/30-32,1)   # TO2 : durée de l'ouverture dans la bande-son de l'épisode 2
if not os.path.exists(T0+'/son.wav'): run('scripts/son_collision.py',T0+'/son.wav')
run('scripts/pages.py','fonds/n28.png','fonds/n40.png',T,*(['voix'] if o.voix else []))
run('scripts/son3.py',T+'/son3.wav',TO,TF,vx,f'{E2}/{T}/son.wav',TO2,T0+'/son.wav',T+'/montage.json')
im=lambda f,d:['-loop','1','-framerate','30','-t',str(d),'-i',f'{T}/{f}.png'];cc=lambda n:['-f','concat','-safe','0','-i',f'{T}/{n}.txt'];ff='format=yuv420p,setsar=1'
AS=''
if LG=='en' and o.voix: run('scripts/sous_titres_en.py',T+'/voix.ass');AS=f'ass={T}/voix.ass:fontsdir=polices,'
fd=lambda i,d,x='':f"[{i}:v]{x}{ff},fade=in:st=0:d=0.8,fade=out:st={d-.8}:d=0.8[v{i}]";ex=lambda i,a,b,n:f"[{i}]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS,{ff},fade=in:st=0:d=0.4,fade=out:st={b-a-.4:.3f}:d=0.4[{n}]"
fc=';'.join([fd(0,TO,AS),f'[1:v]{ff}[A]','[2:v]split=3[e0][e1][e2]',ex('e0',*X[0],'x0'),ex('e1',*X[1],'x1'),ex('e2',*X[2],'x2'),f'[3:v]{ff}[K]',f'[4:v]{ff}[C]',fd(5,17),fd(6,15),'[v0][A][x0][K][x1][x2][C][v5][v6]concat=n=9:v=1[v]'])
S,TI=('ecf_ep3_micro_noeuds_FR.mp4','Les micro-nœuds : une matière noire faite de géométrie ? (ECF, épisode 3)') if LG=='fr' else ('ecf_ep3_micro_knots_EN.mp4','Micro-Knots: Dark Matter Made of Geometry? (ECF, Episode 3)')
if os.path.exists(S): S=S.replace('.mp4','_nouveau.mp4')
sp.run(['ffmpeg','-v','error','-y',*im('ouverture',TO),*cc('lA'),*cc('l2'),*cc('lK'),*cc('lC'),*im('fin1',17),*im('fin2',15),'-i',T+'/son3.wav','-filter_complex',fc,'-map','[v]','-map','7:a','-c:v','libx264','-preset','fast','-crf','18','-maxrate','20M','-bufsize','40M','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','320k','-movflags','+faststart','-metadata','title='+TI,'-metadata','artist=Pascal Fichant','-metadata','copyright=© 2026 Pascal Fichant, CC BY 4.0',S],check=True)
sp.run(['ffmpeg','-v','error','-i',S,'-f','null','-'],check=True);print('Terminé, lecture complète vérifiée :',S)
