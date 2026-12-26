#!/usr/bin/env python3
"""Reproduit la vidéo ECF v6.3 à partir de zéro.

  python reproduire.py              vidéo complète (reprend où elle s'était arrêtée)
  python reproduire.py --langue en  version anglaise
  python reproduire.py --controle   ne calcule que quelques images et les compare aux références
Options : --rythme lecture|origine (défaut : lecture, animation ralentie pour lire les légendes, réglée dans scripts/rythme.py)
          --travail DOSSIER (défaut : travail)   --processus N (défaut : nombre de cœurs)
"""
import argparse, json, os, shutil, subprocess as sp, sys, time
ICI=os.path.dirname(os.path.abspath(__file__)); SC=os.path.join(ICI,'scripts')
a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('--controle',action='store_true'); a.add_argument('--langue',choices=('fr','en'),default='fr'); a.add_argument('--travail',default=os.path.join(ICI,'travail')); a.add_argument('--processus',type=int,default=os.cpu_count() or 1)
a.add_argument('--rythme',choices=('lecture','origine'),default='lecture')
o=a.parse_args(); RY='origine' if o.controle else o.rythme; LE=RY=='lecture'; sx='_lecture' if LE else ''; os.environ['ECF_RYTHME']=RY; sys.path.insert(0,SC); from rythme import Q; NI=len(Q); T=os.path.abspath(o.travail); p=lambda *x:os.path.join(T,*x)
D,V1,ECF,GEN=T,p('images_v1'+sx),p('images_ecf_'+o.langue+sx),p('generique_'+o.langue)
SNO=V1+'_sn'
for d in(T,V1,SNO,ECF,GEN): os.makedirs(d,exist_ok=True)
ENV=dict(os.environ,OMP_NUM_THREADS='1',PYTHONUTF8='1',ECF_LANGUE=o.langue,ECF_RYTHME=RY)
def py(n,*x): return [sys.executable,os.path.join(SC,n),*map(str,x)]
def run(c): sp.run(c,check=True,env=ENV)
def lots(cmds):
    """exécute les commandes, au plus --processus à la fois"""
    cmds=list(cmds); actifs=[]
    while cmds or actifs:
        while cmds and len(actifs)<o.processus: actifs.append(sp.Popen(cmds.pop(0),env=ENV))
        finis=[q for q in actifs if q.poll() is not None]
        if not finis: time.sleep(.1); continue
        for q in finis:
            actifs.remove(q)
            if q.returncode:
                for r in actifs: r.terminate()
                sys.exit('Échec : '+' '.join(q.args))
def manque(d,voulu):
    m=[]
    for i in voulu:
        f=os.path.join(d,f'{i:05d}.png')
        if not os.path.exists(f) or os.path.getsize(f)<1000 or open(f,'rb').read()[-8:-4]!=b'IEND': m.append(i)
    return m
def images(script,dossier,voulu,args):
    m=manque(dossier,voulu); print(f'{script} : {len(m)} images à calculer',flush=True)
    # beaucoup d'images : suites régulières partagées entre les processus (les scripts sautent celles qui existent) ; sinon une par une
    if len(m)>50:
        for i in m:
            f=os.path.join(dossier,f'{i:05d}.png')
            if os.path.exists(f): os.remove(f)   # image tronquée par une interruption
        suites=[]; k=0
        while k<len(voulu):
            d=voulu[k+1]-voulu[k] if k+1<len(voulu) else 1; e=k+1
            while e<len(voulu) and voulu[e]-voulu[e-1]==d: e+=1
            suites.append((voulu[k:e],d)); k=e
        B=32; M=set(m); blocs=[(v[z:z+B],d) for v,d in suites for z in range(0,len(v),B)]   # petits blocs : tous les cœurs restent occupés
        lots(args(b[0],b[-1]+1,d) for b,d in blocs if M&set(b))
    else: lots(args(i,i+1,1) for i in m)
    m=manque(dossier,voulu)
    if m: sys.exit(f'Images absentes : {m[:10]}')
if not shutil.which('ffmpeg') and not o.controle: sys.exit('ffmpeg est introuvable : installez-le (https://ffmpeg.org).')
print('1/5 données (ciel, bruit, toile cosmique)',flush=True)
if not all(os.path.exists(p(f)) for f in('sky.npy','noise.npy','web.npy','gal.npy')): run(py('prepare.py',D))
rv1=lambda a_,b,c:py('render.py',D,V1,1920,1080,a_,b,c); rsn=lambda a_,b,c:py('supernova.py',D,SNO,a_,b,c); recf=lambda a_,b,c:py('render_ecf.py',D,V1,ECF,a_,b,c)
if o.controle:
    if o.langue!='fr': sys.exit('Le contrôle se fait en français.')
    import cv2, numpy as np
    ref={75:[],150:[],540:[420],680:[],820:[],920:[],1050:[541,542],1270:[677,678]}   # image finale : images v1 nécessaires
    images('render.py',V1,sorted({i for v in ref.values() for i in v}),rv1); images('supernova.py',SNO,[75,150],rsn); images('render_ecf.py',ECF,list(ref),recf); ok=True
    for f in ref:
        x=cv2.resize(cv2.imread(os.path.join(ECF,f'{f:05d}.png')),(480,270),interpolation=cv2.INTER_AREA).astype(float); y=cv2.imread(os.path.join(ICI,'controle',f'{f:05d}.png')).astype(float)
        e=np.abs(x-y).mean(); ok&=e<1; print(f'image {f:5d} : écart moyen {e:.4f} niveau sur 255 ->','OK' if e<1 else 'DIFFÉRENT')
    sys.exit(0 if ok else 1)
print('2/5 images de base',flush=True); images('render.py',V1,list(range(780)) if not LE else [0]+sorted({round((q-120)*4) for q in Q if 285<=q<600})+list(range(1920,3120,2)),rv1); images('supernova.py',SNO,list(range(285)) if not LE else list(range(0,1140,2)),rsn)
print('3/5 images ECF',flush=True); images('render_ecf.py',ECF,list(range(NI)),recf)
print('4/5 son et génériques',flush=True)
run(py('audio.py',p('a1.wav'))); run(py('audio_ecf.py',p('a1.wav'),p('a2.wav'))); run(py('audio_bigbang.py',p('a2.wav'),p('a1.wav'),p('a3.wav'))); run(py('audio_supernova.py',p('a3.wav'),p('a3b.wav')));
CORPS=p('a3b.wav')
if LE: CORPS=p('a3r.wav'); run(py('audio_rythme.py',p('a3b.wav'),CORPS))
D1,D2=(24,28) if LE else (12,14)   # durée des deux pages finales
 # voix facultative : voix/voix_fr.wav et voix/voix_fr.json {"duree": s, "blocs": [apparition des blocs 1 à 4, en s], "reelle": true si ce n'est pas une voix de synthèse}
vx=os.path.join(ICI,'voix','voix_'+o.langue); VO=json.load(open(vx+'.json')) if os.path.exists(vx+'.wav') else None
run(py('audio_final.py',CORPS,p('a4.wav'),*((vx+'.wav',VO['duree']) if VO else ()),D1+D2))
run(py('generique.py',V1,GEN,*(['reelle' if VO.get('reelle') else 'voix'] if VO else [])))
print('5/5 assemblage',flush=True); S=os.path.join(ICI,'ecf_univers_enfant_v6_3.mp4' if o.langue=='fr' else 'ecf_child_universe_v6_3_EN.mp4')
if os.path.exists(S): S=S.replace('.mp4','_nouveau.mp4')
g=lambda n:os.path.join(GEN,n); im=lambda t,f:['-loop','1','-framerate','30','-t',str(t),'-i',g(f)]
F=f"[0]fade=in:0:20,fade=out:285:15,format=yuv420p,setsar=1[a];[1][4]overlay=0:0,fade=in:0:15,fade=out:{NI-14}:14,format=yuv420p,setsar=1[b];[2]fade=in:0:15,fade=out:{D1*30-15}:15,format=yuv420p,setsar=1[c];[3]fade=in:0:15,fade=out:{D2*30-25}:25,format=yuv420p,setsar=1[d];[a][b][c][d]concat=n=4:v=1[v]"
M=dict(title="Du trou noir à l'univers-enfant (ECF)",artist='Pascal Fichant',copyright='© 2026 Pascal Fichant, CC BY 4.0, https://creativecommons.org/licenses/by/4.0/',comment="Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic",date='2026-12-26')
if o.langue=='en': M.update(title='From Black Hole to Child Universe (ECF)',comment='Video design, code and sound made with Claude, an AI by Anthropic')
ouv=[]; T0=10
if VO:   # ouverture animée : le fond, puis chaque bloc en fondu à l'instant de la phrase correspondante
    T0=VO['duree']; n=round(T0*30); ouv=sum((im(T0,f'ouv_{k}.png') for k in range(1,5)),[]); c='[0]format=rgb24[o0];'
    for k,t in enumerate(VO['blocs'],1): c+=f'[{5+k}]format=rgba,fade=in:st={t}:d=0.8:alpha=1[l{k}];[o{k-1}][l{k}]overlay=0:0:format=rgb[o{k}];'
    F=F.replace('[0]fade=in:0:20,fade=out:285:15',c+f'[o4]fade=in:0:20,fade=out:{n-15}:15')
run(['ffmpeg','-v','error','-y',*im(T0,'ouverture.png' if not VO else 'ouv_0.png'),'-framerate','30','-i',os.path.join(ECF,'%05d.png'),*im(D1,'fin1.png'),*im(D2,'fin2.png'),'-i',g('marque.png'),'-i',p('a4.wav'),*ouv,'-filter_complex',F,'-map','[v]','-map','5:a','-c:v','libx264','-preset','fast','-crf','18','-maxrate','25M','-bufsize','50M','-c:a','aac','-b:a','192k','-movflags','+faststart',*sum((['-metadata',f'{k}={v}'] for k,v in M.items()),[]),S])
run(['ffmpeg','-v','error','-i',S,'-f','null','-']); print('Terminé, lecture complète vérifiée :',S)
