"""Rythme de la vidéo. Chaque segment : (première image d'origine, dernière exclue, ralenti).
Réglé pour que chaque légende (phrase + étiquette) se lise à environ 15 caractères par seconde au plus."""
import os
import numpy as np
# 945-978 : écran blanc du Big Bang, laissé à vitesse normale pour qu'il dure environ 1 s
LECTURE=os.environ.get('ECF_RYTHME','lecture')=='lecture'
SEG=[(0,540,2),(540,720,4),(720,801,2),(801,945,4),(945,978,1),(978,1194,4),(1194,1374,2)] if LECTURE else [(0,1374,1)]
RAL=4 if LECTURE else 1   # finesse des images de base : le fichier n correspond à l'image d'origine n/RAL
Q=[a+k/r for a,b,r in SEG for k in range((b-a)*r)]          # image livrée -> image d'origine
Q=[int(round(q)) if abs(q-round(q))<1e-6 else q for q in Q]
DEB=np.cumsum([0]+[(b-a)*r for a,b,r in SEG])
def instant(q):
    """image d'origine -> secondes depuis le début de l'animation livrée"""
    for (a,b,r),d in zip(SEG,DEB):
        if q<=b: return (d+(q-a)*r)/30
