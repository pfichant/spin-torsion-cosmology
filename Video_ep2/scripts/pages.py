"""python pages.py fond.png fond2.png sortie [voix]"""
import os,sys,numpy as np,cv2,qrcode,zxingcpp
from PIL import Image,ImageDraw,ImageFont
B1,B2,out=sys.argv[1:4]; VOIX=len(sys.argv)>4
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','polices','DejaVuSans%s.ttf'); F=lambda s,b=0:ImageFont.truetype(FD%('-Bold' if b else ''),s)
BL=(150,215,255);W=(255,255,255);G=(195,203,215);O=(255,190,110)
fond=lambda f,k:Image.fromarray((cv2.GaussianBlur(cv2.imread(f)[...,::-1],(0,0),14)*k).astype('u1'))
from anglais import en
def put(d,x,y,t,f,c,a='la'):
    if os.environ.get('ECF_LANGUE')=='en': t=en(t)
    b=d.textbbox((x,y),t,font=f,anchor=a); assert b[0]>=60 and b[2]<=1860 and b[3]<=1050,(t,b); d.text((x,y),t,font=f,fill=c,anchor=a)
p=fond(B1,.22);d=ImageDraw.Draw(p)
put(d,960,165,"Le secteur sombre",F(70,1),W,'mm');put(d,960,245,"Une géométrie, plusieurs espèces",F(42),BL,'mm');put(d,960,300,"Einstein–Cartan Framework (ECF) · épisode 2",F(30),G,'mm')
put(d,960,385,"Pascal Fichant",F(44,1),W,'mm');put(d,960,437,"Chercheur indépendant, Montpellier",F(30),G,'mm');d.line((760,490,1160,490),fill=BL,width=2)
for i,t in enumerate(("Hypothèse : la matière noire et l'énergie noire ne seraient pas","des particules inconnues, mais des formes de la torsion de l'espace-temps.","Cette vidéo présente chaque espèce, puis ce qui pourrait la réfuter.")): put(d,960,560+52*i,t,F(33),W,'mm')
put(d,960,760,"Travail théorique, non relu par des pairs.",F(28),O,'mm');put(d,960,806,"Chaque légende porte une étiquette : statut du résultat, précision du chiffre, ou problème ouvert.",F(28),O,'mm');put(d,960,852,"Attention : cette vidéo contient un flash lumineux intense (vers 1:03).",F(28,1),W,'mm')
put(d,960,905,"Version 1.1  ·  27 décembre 2026",F(30,1),G,'mm');put(d,960,955,"© 2026 Pascal Fichant  ·  Licence CC BY 4.0",F(26),G,'mm');p.save(out+'/ouverture.png')
p=fond(B2,.13);d=ImageDraw.Draw(p);put(d,110,70,"Références scientifiques",F(50,1),W)
L=[("Théorie d'Einstein–Cartan","F. W. Hehl et al., Rev. Mod. Phys. 48, 393 (1976)"),("Défauts et transitions rapides","T. W. B. Kibble, J. Phys. A 9, 1387 (1976) ; W. H. Zurek, Nature 317, 505 (1985)"),("Défauts topologiques","A. Vilenkin & E. P. S. Shellard, Cambridge Univ. Press (1994)"),("Murs de domaine","A. Vilenkin, Phys. Rep. 121, 263 (1985)"),("Microlentilles, OGLE-IV","P. Mróz et al., Nature 548, 183 (2017) ; ApJS 244, 29 (2019)"),("Microlentilles, Subaru/HSC","H. Niikura et al., Nature Astronomy (2019)"),("Polarisation, Planck","P. Diego-Palazuelos et al., Phys. Rev. Lett. 128, 091302 (2022)"),("Polarisation, ACT","P. Diego-Palazuelos & E. Komatsu, Phys. Rev. D 113, L101302 (2026)"),("DESI DR1 et DR2","JCAP 2025(02), 021 ; Phys. Rev. D 112, 083515 (2025)")]
for i,(a,b) in enumerate(L): put(d,110,165+57*i,a,F(27,1),BL);put(d,640,165+57*i,b,F(27),W)
put(d,110,715,"Où lire ces hypothèses dans l'ECF",F(30,1),W)
for i,(a,b) in enumerate([("Foundation II","§4.3, §6, §7.2, §9.3 (fig. 16 et 21), annexe J : https://doi.org/10.5281/zenodo.20629237"),("Foundation III","comparaison à DESI : https://doi.org/10.5281/zenodo.22359982"),("Architecture","statuts et problèmes ouverts : https://doi.org/10.5281/zenodo.22778507")]): put(d,110,770+50*i,a,F(27,1),BL);put(d,640,770+50*i,b,F(27),W)
put(d,110,945,"Problèmes ouverts : PO-F2-1 (surplus de nœuds), -3 (évolution des murs), -4 (partage fluide / défauts), -6 (force entre spins),",F(24),O);put(d,110,982,"-7 (hérisson et anneau), -8 (variété du vide des défauts, cordes comprises), -10 (OGLE-IV), PO-F2-HORIZON (absence d'horizon)",F(24),O);p.save(out+'/fin1.png')
p=fond(B2,.13);d=ImageDraw.Draw(p);put(d,110,70,"Codes et fabrication",F(50,1),W)
put(d,110,165,"Codes, données et articles",F(30,1),BL);U="https://github.com/pfichant/spin-torsion-cosmology";put(d,110,210,U,F(28),W)
put(d,110,290,"Calculé pour cette vidéo",F(30,1),BL)
for i,t in enumerate(("Formation de points et de murs : champs simplifiés sur une grille de 128³ (Ginzburg-Landau)","Nœud et anti-nœud : champ de deux charges opposées (N = ±1) qui se rapprochent","Lumière déviée par une masse ponctuelle","Courbe de lumière : microlentille ponctuelle, durée type 6,3 h (Foundation II, λ = 36)","Courbe w(z) : w₀ = −0,904 et wₐ = −0,153, valeurs calibrées de Foundation I")): put(d,110,332+34*i,t,F(24),W)
put(d,110,522,"Illustratif",F(30,1),O)
for i,t in enumerate(("Champs de la simulation (supposés, non dérivés par l'ECF), aspect du fluide,","des nœuds, du halo et des galaxies, échelles, couleurs, durées et son")): put(d,110,568+42*i,t,F(26),W)
q=qrcode.QRCode(border=4,box_size=9);q.add_data(U);q.make();q=q.make_image().convert('RGB');p.paste(q,(1600-q.width//2,180));put(d,1600,180+q.height+30,"Dépôt GitHub",F(28),W,'mm')
put(d,110,700,"Contact : p.fichant.research@gmail.com",F(28),G)
put(d,960,810,"Théorie et scénario : Pascal Fichant."+(" Voix : Pascal Fichant." if VOIX else "")+" Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic.",F(25),W,'mm')
put(d,960,890,"© 2026 Pascal Fichant  ·  Vidéo sous licence CC BY 4.0",F(35,1),W,'mm');put(d,960,945,"Réutilisation libre en citant l'auteur : https://creativecommons.org/licenses/by/4.0/deed.fr",F(25),BL,'mm');p.save(out+'/fin2.png')
r=zxingcpp.read_barcodes(cv2.imread(out+'/fin2.png'))[0].text;assert r==U;print('QR lu',r)
