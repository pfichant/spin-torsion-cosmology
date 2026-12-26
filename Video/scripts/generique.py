"""Ouverture, fin et copyright. python generique.py images_v1 dossier_sortie"""
import os,sys,numpy as np,cv2,qrcode,zxingcpp
from PIL import Image,ImageDraw,ImageFont
from traduction import tr
V1,out=sys.argv[1:3]; VOIX=sys.argv[3] if len(sys.argv)>3 else ''; FD=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','polices','DejaVuSans%s.ttf')
F=lambda s,b=0:ImageFont.truetype(FD%('-Bold' if b else ''),s)
BL=(150,215,255);W=(255,255,255);G=(195,203,215);O=(255,190,110)
def fond(n,k): return Image.fromarray((cv2.GaussianBlur(cv2.imread(f'{V1}/{n:05d}.png'),(0,0),7)[...,::-1]*k).astype('u1'))
def put(d,x,y,t,f,c,a='la'):
    t=tr(t); b=d.textbbox((x,y),t,font=f,anchor=a); assert b[0]>=60 and b[2]<=1860 and b[3]<=1050,(t,b); d.text((x,y),t,font=f,fill=c,anchor=a)
# ouverture : ouverture.png (complète) et ouv_0..4.png (fond, puis blocs transparents pour la version avec voix)
def blocs():
    f=lambda *L:lambda d:[put(d,*x) for x in L]
    yield f((960,175,"Du trou noir à l'univers-enfant",F(66,1),W,'mm'),(960,255,"Un scénario de l'Einstein–Cartan Framework (ECF)",F(38),BL,'mm'),(960,900,"Version 6.3  ·  26 décembre 2026",F(30,1),G,'mm'),(960,955,"© 2026 Pascal Fichant  ·  Licence CC BY 4.0",F(26),G,'mm'))
    def nom(d):
        put(d,960,350,"Pascal Fichant",F(44,1),W,'mm'); put(d,960,405,"Chercheur indépendant, Montpellier",F(30),G,'mm'); d.line((760,465,1160,465),fill=BL,width=2)
    yield nom
    yield f(*[(960,530+52*i,t,F(33),W,'mm') for i,t in enumerate(("But de cette vidéo : montrer comment, dans l'ECF, la torsion liée au spin","pourrait remplacer la singularité d'un trou noir par un cœur de densité finie,","et donner naissance à un nouvel univers."))])
    yield f((960,740,"Travail théorique, non relu par des pairs.",F(28),O,'mm'))
    yield f((960,786,"Chaque légende indique le statut du résultat : calculé, proposé, hypothèse ouverte ou hors corpus.",F(28),O,'mm'))
p=fond(0,.16); q=p.copy(); d=ImageDraw.Draw(q)
for k,b in enumerate(blocs()):
    b(d); m=p.copy() if k==0 else Image.new('RGBA',(1920,1080),(0,0,0,0)); b(ImageDraw.Draw(m)); m.save(f'{out}/ouv_{k}.png')
q.save(out+'/ouverture.png')
# fin 1 : corpus
p=fond(740,.17);d=ImageDraw.Draw(p)
put(d,110,80,"Pour aller plus loin : le corpus ECF",F(50,1),W); put(d,110,152,"DOI Zenodo : chaque lien mène à la dernière version",F(28),G)
R=[("Architecture du corpus (carte et statuts)","22778507"),("Lettre PIT : Exact Spatial Flatness and the Spin–Torsion Link","19798923"),("Foundation I : The Metric Universe","19577447"),("Foundation II : The Chiral Universe","20629237"),("Foundation III : Cosmological Physics","22359982")]
for i,(t,n) in enumerate(R): put(d,110,235+100*i,t,F(31,1),W); put(d,110,278+100*i,"https://doi.org/10.5281/zenodo."+n,F(28),BL)
put(d,110,765,"Codes, données et articles",F(31,1),W); put(d,110,808,"https://github.com/pfichant/spin-torsion-cosmology",F(28),BL)
put(d,110,880,"En préparation, non déposés : Strong Gravity (cœur de Cartan, pont), Chiral Bounce, Foundation IV",F(26),O)
put(d,110,945,"Contact : p.fichant.research@gmail.com",F(28),G)
U="https://github.com/pfichant/spin-torsion-cosmology"; q=qrcode.QRCode(border=4,box_size=9);q.add_data(U);q.make(); q=q.make_image().convert('RGB')
p.paste(q,(1635-q.width//2,300)); put(d,1635,300+q.height+30,"Dépôt GitHub",F(28),W,'mm'); p.save(out+'/fin1.png')
r=zxingcpp.read_barcodes(cv2.imread(out+'/fin1.png'))[0].text; assert r==U,r; print('QR lu :',r)
# fin 2 : litterature
p=fond(740,.17);d=ImageDraw.Draw(p)
put(d,110,70,"Références scientifiques",F(50,1),W)
L=[("Supernova et trou noir","A. Heger et al., Astrophys. J. 591, 288 (2003), arXiv:astro-ph/0212469"),("Théorie d'Einstein–Cartan","F. W. Hehl et al., Rev. Mod. Phys. 48, 393 (1976)"),("Rebond par la torsion","N. Popławski, Phys. Lett. B 694, 181 (2010), arXiv:1007.0587"),("Univers dans un trou noir","N. Popławski, arXiv:1410.3881 ; arXiv:2307.12190"),("Trou noir sans singularité","S. A. Hayward, Phys. Rev. Lett. 96, 031103 (2006)"),("Énergie de rotation, masse irréductible","D. Christodoulou, Phys. Rev. Lett. 25, 1596 (1970)"),("Instabilité de l'horizon interne","E. Poisson & W. Israel, Phys. Rev. D 41, 1796 (1990)"),("Toile cosmique","Ya. B. Zel'dovich, Astron. Astrophys. 5, 84 (1970)")]
for i,(a,b) in enumerate(L): put(d,110,160+57*i,a,F(27,1),BL); put(d,800,160+57*i,b,F(27),W)
put(d,110,630,"Ce qui est calculé dans l'image",F(30,1),W); put(d,110,675,"Lentille gravitationnelle (Schwarzschild), oscillation radiale du cœur (ρ − ρ²/ρc), toile cosmique (standard, non ECF)",F(25),G)
put(d,110,735,"Ce qui est illustratif ou ajouté",F(30,1),O); put(d,110,780,"Supernova, vitesse de rotation, aplatissement, amplitude et retour des ondes, amortissement, couleurs, durées",F(25),G)
put(d,960,862,"Théorie et scénario : Pascal Fichant. Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic."+{"voix":" Voix de synthèse, clonée de celle de l'auteur.","reelle":" Voix : Pascal Fichant."}.get(VOIX,""),F(23),W,'mm')
put(d,960,925,"© 2026 Pascal Fichant  ·  Vidéo sous licence CC BY 4.0",F(35,1),W,'mm'); put(d,960,978,"Réutilisation libre en citant l'auteur : https://creativecommons.org/licenses/by/4.0/deed.fr",F(25),BL,'mm'); put(d,960,1020,"Le corpus ECF est publié sous la même licence.",F(24),G,'mm'); p.save(out+'/fin2.png')
# mention discrete
m=Image.new('RGBA',(1920,1080),(0,0,0,0));d=ImageDraw.Draw(m); d.text((1896,1066),"© 2026 Pascal Fichant · CC BY 4.0",font=F(20),fill=(255,255,255,165),stroke_width=2,stroke_fill=(0,0,0,150),anchor='rs'); m.save(out+'/marque.png')
