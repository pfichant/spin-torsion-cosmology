# Épisode 2 : flashs lumineux

| Version | Instant | Durée | Surface touchée | Séquence |
|---|---|---|---|---|
| FR | **1:03** (montée dès 1:02,5, pic à 1:03,2) | environ 0,4 s à mi-hauteur | environ 70 % de l'écran | Le fluide se fige vers 159 GeV |
| EN | **1:17** (montée dès 1:16,4, pic à 1:17,1) | environ 0,4 s à mi-hauteur | environ 70 % de l'écran | *The fluid freezes near 159 GeV* |

C'est **un flash unique**, bleu clair, non répété : la luminance moyenne passe de 0,06 à 0,30 puis revient à 0,06. Il reste sous la limite de trois flashs par seconde, mais il est assez net pour mériter un avertissement.

Changements de luminosité sans retour immédiat (transitions de scène, pas des flashs) : FR 0:50, 1:07, 1:16, 3:38, 3:57, 4:35 ; EN 1:04, 1:21, 1:30, 3:52, 4:11, 4:49.

## Méthode

Mesure sur le MP4 entier (`outils/mesure_flashs.py`), inspirée du critère WCAG 2.3.1 : variations opposées d'au moins 10 % de luminance relative, côté sombre sous 0,80, surface suivie point par point sur une image réduite à 96 × 54. Le seuil WCAG est de **trois flashs par seconde**. Le critère « rouge saturé » n'a pas été mesuré, et ceci **n'est pas une certification** (outil de référence : PEAT ou Harding).
