"""Épisode 3 : python fabriquer_ep3.py --voix voix.wav [--langue en]. Assemble les scènes nouvelles, la séquence des collisions et des extraits de l'épisode 2 (dossier voisin)."""
import argparse,os,sys,json,subprocess as sp
from concurrent.futures import ThreadPoolExecutor
a=argparse.ArgumentParser();a.add_argument('--voix');a.add_argument('--langue',choices=('fr','en'),default='fr');a.add_argument('--processus',type=int,default=4);a.add_argument('--scenes',action='store_true',help='ne calculer que les scènes nouvelles');o=a.parse_args();LG=o.langue;assert o.voix or o.scenes
os.chdir(os.path.dirname(os.path.abspath(__file__)));T0='travail';T=T0 if LG=='fr' else T0+'/en';E2='../ecf_ep2_secteur_sombre';PY=sys.executable;os.environ.update(OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',ECF_LANGUE=LG);os.makedirs(T+'/seg3',exist_ok=True)
NA,NC=62*30,24*30
def seg(x):
    p,i,n=x;f=f'{T}/seg3/{p}{i:05d}.mp4'
    if not os.path.exists(f): sp.run([PY,'scripts/nouveau.py',T0+'/naissance.npz',f+'.tmp.mp4',str(i),str(min(i+90,n)),p],check=True);os.replace(f+'.tmp.mp4',f)
with ThreadPoolExecutor(o.processus) as x: list(x.map(seg,[('A',i,NA) for i in range(0,NA,90)]+[('C',i,NC) for i in range(0,NC,90)]))
if LG=='en':   # la séquence des collisions, avec les textes anglais
    os.makedirs(T+'/seg',exist_ok=True);sys.path.insert(0,'scripts');NK=int(sp.check_output([PY,'-c',"import sys;sys.path.insert(0,'scripts');sys.argv=['x'];import collision;print(collision.NI)"]))
    def sk(i):
        f=f'{T}/seg/{i:05d}.mp4'
        if not os.path.exists(f): sp.run([PY,'scripts/collision.py',T0+'/annih.npz',f+'.tmp.mp4',str(i),str(min(i+90,NK))],check=True);os.replace(f+'.tmp.mp4',f)
    with ThreadPoolExecutor(o.processus) as x: list(x.map(sk,range(0,NK,90)))
if o.scenes: sys.exit()
def dur(f): return float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
sys.path.insert(0,E2+'/scripts');from rythme import livre
def liste(n,fs): open(f'{T}/{n}.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in fs))
g=lambda d,p='':[f'{d}/{f}' for f in sorted(os.listdir(d)) if f.startswith(p) and 'tmp' not in f]
liste('lA',g(T+'/seg3','A'));liste('lC',g(T+'/seg3','C'));liste('l2',g(E2+'/'+T+'/seg'));liste('lK',g(T+'/seg'))
nb=lambda f:int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',f]).strip())   # un segment tronqué décale tout le montage
from rythme import N as N2
for n,t in(('lA',NA),('lC',NC),('l2',N2),('lK',3139)): assert sum(nb(l.split("'")[1]) for l in open(f'{T}/{n}.txt'))==t,f'{n} incomplet'
q=lambda s:round(livre(s)*30)/30
X=[(q(54.42),q(71.2)),(q(71.4),q(89.1)),(q(154.45),q(174.7))];K=dur('ecf_collision_micro_noeuds_FR.mp4');K=round(K*30)/30
L=[62.]+[X[0][1]-X[0][0],K,X[1][1]-X[1][0],X[2][1]-X[2][0]]+[24.];P=[sum(L[:i]) for i in range(7)]
json.dump({'corps':P[6],'C':P[5],'extraits':[['ep2',X[0][0],L[1],P[1]],['col',0,L[2],P[2]],['ep2',X[1][0],L[3],P[3]],['ep2',X[2][0],L[4],P[4]]]},open(T+'/montage.json','w'))
TO=round(dur(o.voix)+2.2,1);TO2=round(dur(E2+'/voix_PRIVE/voix.wav')+2.2,1);TF=32
sp.run([PY,'scripts/pages.py',T0+'/n28.png',T0+'/n40.png',T,'voix'],check=True)
sp.run([PY,'scripts/son3.py',T+'/son3.wav',str(TO),str(TF),o.voix,E2+'/travail/son.wav',str(TO2),T0+'/son.wav',T+'/montage.json'],check=True)
im=lambda f,d:['-loop','1','-framerate','30','-t',str(d),'-i',f'{T}/{f}.png'];cc=lambda n:['-f','concat','-safe','0','-i',f'{T}/{n}.txt'];ff='format=yuv420p,setsar=1'
AS=''
if LG=='en': sp.run([PY,'scripts/sous_titres_en.py',T+'/voix.ass'],check=True);AS=f'ass={T}/voix.ass:fontsdir=polices,'
fd=lambda i,d,x='':f"[{i}:v]{x}{ff},fade=in:st=0:d=0.8,fade=out:st={d-.8}:d=0.8[v{i}]";ex=lambda i,a,b,n:f"[{i}]trim={a:.4f}:{b:.4f},setpts=PTS-STARTPTS,{ff},fade=in:st=0:d=0.4,fade=out:st={b-a-.4:.3f}:d=0.4[{n}]"
fc=';'.join([fd(0,TO,AS),f'[1:v]{ff}[A]','[2:v]split=3[e0][e1][e2]',ex('e0',*X[0],'x0'),ex('e1',*X[1],'x1'),ex('e2',*X[2],'x2'),f'[3:v]{ff}[K]',f'[4:v]{ff}[C]',fd(5,17),fd(6,15),'[v0][A][x0][K][x1][x2][C][v5][v6]concat=n=9:v=1[v]'])
S,TI=('ecf_ep3_micro_noeuds_FR.mp4','Les micro-nœuds : une matière noire faite de géométrie ? (ECF, épisode 3)') if LG=='fr' else ('ecf_ep3_micro_knots_EN.mp4','Micro-Knots: Dark Matter Made of Geometry? (ECF, Episode 3)')
sp.run(['ffmpeg','-v','error','-y',*im('ouverture',TO),*cc('lA'),*cc('l2'),*cc('lK'),*cc('lC'),*im('fin1',17),*im('fin2',15),'-i',T+'/son3.wav','-filter_complex',fc,'-map','[v]','-map','7:a','-c:v','libx264','-preset','fast','-crf','18','-maxrate','20M','-bufsize','40M','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','320k','-movflags','+faststart','-metadata','title='+TI,'-metadata','artist=Pascal Fichant','-metadata','copyright=© 2026 Pascal Fichant, CC BY 4.0',S],check=True)
sp.run(['ffmpeg','-v','error','-i',S,'-f','null','-'],check=True);print('Terminé, lecture complète vérifiée :',S,'corps',round(P[6],2),'ouverture',TO)
