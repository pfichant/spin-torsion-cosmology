"""Légendes (secondes dans le corps de la vidéo), statuts et traductions."""
ET=('PHYSIQUE ÉTABLIE',(130,230,140));PR=('ECF · PROPOSÉ',(190,160,255));CO=('ECF · CONDITIONNEL',(90,215,255));HY=('ECF · HYPOTHÈSE NON DÉMONTRÉE',(255,170,70))
CA=('ECF · CALIBRÉ',(255,215,90));DE=("ECF · DÉRIVÉ DE L'ACTION ADOPTÉE",(150,240,200));OU=('PROBLÈME OUVERT',(255,120,110));CR=('CRITÈRE DE RÉFUTATION',(255,120,110));OB=('OBSERVATIONS',(130,230,140));LI=('LIMITE',(255,170,70))
CR2=('COMMENT TRANCHER',(255,120,110));IL=('SIMULATION SIMPLIFIÉE',(195,203,215));CH=('ECF · CALCULÉ SOUS HYPOTHÈSE',(90,215,255));HO=('ECF · HYPOTHÈSE · PO-F2-HORIZON',(255,170,70));GO=('PROBLÈME OUVERT · ORDRE DE GRANDEUR · PO-F2-6',(255,120,110));RO=('CRITÈRE DE RÉFUTATION · SEUIL 3σ',(255,120,110))
# début, fin, texte, statut
CAP=[(1,6,"L'Univers jeune baigne dans un fluide de torsion",PR),
(7,13,"Vers 159 GeV, une partie de ce fluide se fige en objets",PR),
(14,20.5,"Défauts calculés avec un champ supposé, que l'ECF n'a pas encore dérivé",IL),
(21.8,28.7,"Un astre nouveau : la taille d'une bille, près des 2/3 de la masse de la Terre",CH),
(30,36,"En halo autour des galaxies, ils seraient la matière noire",PR),
(38,43.5,"0D aussi : les macro-nœuds, environ 100 000 masses solaires",HY),
(44,49.5,"Leur formation reste ouverte ; ils ne viennent pas des micro-nœuds",OU),
(51,57,"1D : aucune corde de torsion n'est établie à ce jour",OU),
(59,65,"2D : des murs chiraux borderaient certains grands vides",CO),
(66,72,"Sans dilution, ils pèseraient beaucoup trop : calcul à faire",OU),
(74,77.9,"3D : le fluide resté libre serait l'énergie noire",PR),
(78.4,82.2,"Au repos, il agit comme une constante : w = −1",DE),
(82.7,88.4,"Tel qu'il est écrit, ce fluide créerait une force entre spins exclue par les mesures de laboratoire",GO),
(88.9,92.5,"Sa variation dans le temps, elle, est réglée sur les données DESI",CA),
# réfuter
(95,100.4,"Un agrégat d'au moins 36 nœuds amplifierait une étoile quelques heures",PR),
(100.8,107.2,"S'ils font tout le halo : réfuté si Roman ne voit pas d'excès de 1–10 h au-dessus des planètes errantes",RO),
(107.6,114,"En ordre de grandeur, leurs agrégats feraient au plus 1 à 2 % de la matière noire",('DONNÉES OGLE-IV · BORNE RIGOUREUSE NON ÉTABLIE · PO-F2-10',(255,215,90))),
(116,122,"Les murs feraient tourner la polarisation du fond cosmologique",CO),
(122.5,128.5,"Réfuté si LiteBIRD mesure une rotation inférieure à 0,1°, à 3σ",CR),
(130.5,136.5,"Variation réfutée si DESI établit w = −1 à 5σ (la branche statique resterait)",CR),
(137,143,"Aujourd'hui, les données DESI DR1 ne favorisent pas l'ECF",OB),
]
# Séquence insérée à 29,6 s (nœuds, anti-nœuds, structure) : tout ce qui suit est décalé de DEC secondes
DEC=60; INS=29.6
CAP=[c if c[0]<INS else (c[0]+DEC,c[1]+DEC)+c[2:] for c in CAP]+[
(30.4,36.5,"Nœud : le champ pointe vers l'extérieur ; anti-nœud : vers l'intérieur",PR),
(36.9,42.3,"Leur charge, +1 ou −1, les empêche de se défaire tout seuls",PR),
(42.8,48.3,"S'ils se rencontrent, ils s'annulent et rayonnent une part de leur énergie",CO),
(48.8,54.2,"Il doit rester un surplus de nœuds : son origine n'est pas démontrée",OU),
(54.7,60.2,"Vu comme un astre : un anneau tournant de 2,8 mm de rayon, sans horizon",HO),
(60.5,66,"Il tourne sur lui-même et entraîne l'espace-temps autour de lui",PR),
(66.3,71,"Du hérisson à l'anneau : ce passage reste à démontrer",OU),
(71.7,77.3,"Sa masse dévie la lumière des étoiles placées derrière lui",ET),
(77.6,82.9,"On peut donc le confondre avec une planète errante",PR),
(83.2,88.7,"La planète émet un peu de chaleur ; un nœud n'émettrait rien",CR2)]
CAP.sort(key=lambda c:c[0]); TOTAL=153+DEC
FIN=153.   # 144,5-153 : tableau de bilan
SEC=[(21,29.5,"0D · MICRO-NŒUDS, ASTRES TOPOLOGIQUES"),(29.61,54.3,"0D · NŒUDS ET ANTI-NŒUDS"),(54.4,71.2,"0D · STRUCTURE D'UN MICRO-NŒUD"),(71.3,88.9,"0D · LENTILLE GRAVITATIONNELLE"),(29.2,36.8,"0D · MICRO-NŒUDS, ASTRES TOPOLOGIQUES"),(37.2,49.9,"0D · MACRO-NŒUDS"),(50.3,57.8,"1D · CORDES"),(58.2,72.8,"2D · MURS CHIRAUX"),(73.2,93.3,"3D · FLUIDE DE TORSION"),(94.2,114.6,"RÉFUTER LE 0D · ROMAN"),(115.2,129.2,"RÉFUTER LE 2D · LITEBIRD"),(129.8,143.6,"RÉFUTER LE 3D · DESI")]
_n=0
for _i,(a,b,s) in enumerate(SEC):
    if _i>3: SEC[_i]=(a+DEC,b+DEC,s)   # les quatre premières sont déjà en temps réel
BILAN=[("Espèce","Rôle proposé","Statut","Test"),
("0D micro-nœuds","Matière noire","Proposé, déjà contraint par OGLE-IV","Roman"),
("0D macro-nœuds","Germes de trous noirs","Hypothèse non démontrée","JWST, ELT"),
("1D cordes","Aucun établi","Problème ouvert","–"),
("2D murs chiraux","Bords des grands vides","Conditionnel, masse à résoudre","LiteBIRD, Euclid"),
("3D fluide de torsion","Énergie noire","w = −1 dérivé (action adoptée)|variation calibrée · PO-F2-6 ouvert","DESI")]
from anglais import en
def tr(s,lg): return en(s) if lg=='en' else s
if __name__=='__main__':
    p=0
    for a,b,s,t in CAP:
        v=len(s)/(b-a); assert a>=p,(s,); p=b; print(f'{v:5.1f} car/s {b-a:4.1f}s {s}')
