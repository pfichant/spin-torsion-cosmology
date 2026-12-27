"""python pages.py fond.png fond2.png sortie [voix]"""
import os,sys,numpy as np,cv2,qrcode,zxingcpp
from PIL import Image,ImageDraw,ImageFont
if os.environ.get('ECF_LANGUE')=='en': import anglais3
B1,B2,out=sys.argv[1:4]; VOIX=len(sys.argv)>4
FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','polices','DejaVuSans%s.ttf'); F=lambda s,b=0:ImageFont.truetype(FD%('-Bold' if b else ''),s)
BL=(150,215,255);W=(255,255,255);G=(195,203,215);O=(255,190,110)
fond=lambda f,k:Image.fromarray((cv2.GaussianBlur(cv2.imread(f)[...,::-1],(0,0),14)*k).astype('u1'))
def put(d,x,y,t,f,c,a='la'): b=d.textbbox((x,y),t,font=f,anchor=a); assert b[0]>=60 and b[2]<=1860 and b[3]<=1050,(t,b); d.text((x,y),t,font=f,fill=c,anchor=a)
p=fond(B1,.22);d=ImageDraw.Draw(p)
put(d,960,165,"Les micro-nœuds",F(70,1),W,'mm');put(d,960,245,"Une matière noire faite de géométrie ?",F(42),BL,'mm');put(d,960,300,"Einstein–Cartan Framework (ECF) · épisode 3",F(30),G,'mm')
put(d,960,385,"Pascal Fichant",F(44,1),W,'mm');put(d,960,437,"Chercheur indépendant, Montpellier",F(30),G,'mm');d.line((760,490,1160,490),fill=BL,width=2)
for i,t in enumerate(("Hypothèse : la matière noire serait faite de petits nœuds de torsion,","des astres topologiques de la taille d'une bille, et non de particules.","Cette vidéo montre leur naissance, leur structure, puis comment les réfuter.")): put(d,960,560+52*i,t,F(33),W,'mm')
put(d,960,760,"Travail théorique, non relu par des pairs.",F(28),O,'mm');put(d,960,806,"Chaque légende porte une étiquette : statut du résultat, précision du chiffre, ou problème ouvert.",F(28),O,'mm')
put(d,960,905,"Version 1.1  ·  27 décembre 2026",F(30,1),G,'mm');put(d,960,955,"© 2026 Pascal Fichant  ·  Licence CC BY 4.0",F(26),G,'mm');p.save(out+'/ouverture.png')
p=fond(B2,.13);d=ImageDraw.Draw(p);put(d,110,70,"Références scientifiques",F(50,1),W)
L=[("Théorie d'Einstein–Cartan","F. W. Hehl et al., Rev. Mod. Phys. 48, 393 (1976)"),("Naissance des défauts","T. W. B. Kibble, J. Phys. A 9, 1387 (1976) ; W. H. Zurek, Nature 317, 505 (1985)"),("Rotation des galaxies","F. Lelli, S. McGaugh & J. Schombert, Astron. J. 152, 157 (2016)"),("Disque de galaxie","K. C. Freeman, Astrophys. J. 160, 811 (1970)"),("Microlentilles","B. Paczyński, Astrophys. J. 304, 1 (1986)"),("Microlentilles, OGLE-IV","P. Mróz et al., Nature 548, 183 (2017) ; ApJS 244, 29 (2019)"),("Microlentilles, Subaru/HSC","H. Niikura et al., Nature Astronomy (2019)"),("Roman, planètes errantes","S. A. Johnson et al., Astron. J. 160, 123 (2020)"),("Ondes gravitationnelles","B. P. Abbott et al., Phys. Rev. Lett. 116, 061102 (2016)")]
for i,(a,b) in enumerate(L): put(d,110,165+57*i,a,F(27,1),BL);put(d,640,165+57*i,b,F(27),W)
put(d,110,715,"Où lire ces hypothèses dans l'ECF",F(30,1),W)
for i,(a,b) in enumerate([("Foundation II","§4.3, §6, §7.2, §9.3, annexe D.10 : https://doi.org/10.5281/zenodo.20629237"),("Architecture","statuts et problèmes ouverts : https://doi.org/10.5281/zenodo.22778507")]): put(d,110,770+50*i,a,F(27,1),BL);put(d,640,770+50*i,b,F(27),W)
put(d,110,945,"Problèmes ouverts : PO-F2-1 (surplus de nœuds), -7 (hérisson et anneau), -8 (variété du vide des défauts), -10 (OGLE-IV),",F(24),O);put(d,110,982,"PO-F2-HORIZON (absence d'horizon), PO-ECF-HALO (forme du halo)",F(24),O);p.save(out+'/fin1.png')
p=fond(B2,.13);d=ImageDraw.Draw(p);put(d,110,70,"Codes et fabrication",F(50,1),W)
put(d,110,165,"Codes, données et articles",F(30,1),BL);U="https://github.com/pfichant/spin-torsion-cosmology";put(d,110,210,U,F(28),W)
put(d,110,290,"Calculé pour cette vidéo",F(30,1),BL)
for i,t in enumerate(("Naissance d'un nœud : champ supposé sur une grille de 72³, charge vérifiée (+1)","Annihilation : équation d'onde pour le même type de champ, énergie contrôlée","Fusion : onde de deux masses en spirale, au premier ordre ; pic à c³/(6πGM)","Lentille, courbe de lumière (6,3 h, λ = 36), courbes de rotation types","Taille et masse : enveloppe de 5,56 mm de rayon et 3,74 × 10²⁴ kg (Foundation II, §4.3)")): put(d,110,332+34*i,t,F(24),W)
put(d,110,522,"Illustratif",F(30,1),O)
for i,t in enumerate(("Champs des simulations (supposés, non dérivés par l'ECF), aspect des nœuds,","fin du signal de fusion, longueur d'onde affichée, couleurs, durées et son")): put(d,110,568+42*i,t,F(26),W)
q=qrcode.QRCode(border=4,box_size=9);q.add_data(U);q.make();q=q.make_image().convert('RGB');p.paste(q,(1600-q.width//2,180));put(d,1600,180+q.height+30,"Dépôt GitHub",F(28),W,'mm')
put(d,110,700,"Contact : p.fichant.research@gmail.com",F(28),G)
put(d,960,810,"Théorie et scénario : Pascal Fichant."+(" Voix : Pascal Fichant." if VOIX else "")+" Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic.",F(25),W,'mm')
put(d,960,890,"© 2026 Pascal Fichant  ·  Vidéo sous licence CC BY 4.0",F(35,1),W,'mm');put(d,960,945,"Réutilisation libre en citant l'auteur : https://creativecommons.org/licenses/by/4.0/deed.fr",F(25),BL,'mm');p.save(out+'/fin2.png')
r=zxingcpp.read_barcodes(cv2.imread(out+'/fin2.png'))[0].text;assert r==U;print('QR lu',r)
