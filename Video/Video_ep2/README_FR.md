# Le secteur sombre : une géométrie, plusieurs espèces — vidéo animée (ECF, épisode 2)

*[English version](README.md)*

Une vidéo animée, calculée par le code, qui présente le secteur sombre proposé par l'Einstein-Cartan Framework (ECF), espèce par espèce (0D, 1D, 2D, 3D), puis ce qui pourrait réfuter chacune.

**Version 1.1** · 27 décembre 2026 · Pascal Fichant, chercheur indépendant, Montpellier · Licence CC BY 4.0 · doi : aucun pour l'instant (non déposée)

![Quatre images de la vidéo : fluide de torsion, nœud et anti-nœud, test Roman, test DESI](preview.jpg)

> **Avertissement photosensibilité.** La vidéo contient un flash lumineux intense en plein écran, à 1:03 dans la version française et à 1:17 dans la version anglaise (environ 0,4 s). Détails : [`FLASHS.md`](FLASHS.md).

> **C'est une vidéo de vulgarisation, pas un résultat.** Travail théorique, non relu par des pairs. Les champs des simulations sont **supposés**, l'ECF ne les a pas dérivés (PO-F2-8). Pour toute affirmation scientifique, les articles font foi.

## Voir la vidéo

Sur YouTube : **[version française](https://youtu.be/Tz8B1hM7ydQ)** (6 min 42) · **[version anglaise](https://youtu.be/pT2qGv7wZks)** (6 min 56)

| Fichier | Langue | Durée | Voix de l'introduction |
|---|---|---|---|
| `ecf_ep2_secteur_sombre_FR.mp4` | Français | 6 min 42 | La voix de l'auteur |
| `ecf_ep2_dark_sector_EN.mp4` | Anglais | 6 min 56 | La voix de l'auteur |

Les MP4 (1080p, environ 106 Mo chacun) ne sont pas dans ce dossier. Empreintes : [`SHA256SUMS_videos.txt`](SHA256SUMS_videos.txt).

Seule la page de titre est parlée ; le reste, ce sont des légendes à l'écran, de la musique et des bruitages. Texte parlé : [`TEXTE_PARLE.md`](TEXTE_PARLE.md).

## Ce qui change par rapport à la version 1.0

La version 1.1 suit Foundation II préprint v7 et l'Architecture v3.

- Le critère Roman vaut pour un halo entièrement fait d'agrégats, avec un seuil de 3σ ; la limite OGLE-IV est donnée en ordre de grandeur (PO-F2-10).
- L'annihilation ne rayonne qu'une part de l'énergie ; l'absence d'horizon est une hypothèse (PO-F2-HORIZON).
- Nouvelle légende : tel qu'il est écrit, le fluide de torsion créerait une force entre spins exclue par les mesures de laboratoire (PO-F2-6, problème ouvert).
- Seuil de 3σ ajouté au critère LiteBIRD, avertissement de flash sur la page de titre.

## Ce que veulent dire les légendes

| Séquence | Statut affiché à l'écran |
|---|---|
| Fluide de torsion, gel vers 159 GeV | ECF, proposé ; défauts : simulation simplifiée, champ supposé |
| Micro-nœuds : taille, masse | ECF, calculé sous hypothèse |
| Micro-nœuds : charge, rotation, halo | ECF, proposé |
| Annihilation | ECF, conditionnel |
| Anneau sans horizon | ECF, hypothèse (PO-F2-HORIZON) |
| Surplus de nœuds ; du hérisson à l'anneau | Problème ouvert |
| Lentille gravitationnelle | Physique établie |
| Macro-nœuds | ECF, hypothèse non démontrée ; formation : problème ouvert |
| Cordes (1D) | Problème ouvert |
| Murs chiraux (2D) | ECF, conditionnel ; leur poids : problème ouvert |
| Énergie noire (3D) | ECF, proposé ; w = −1 : dérivé de l'action adoptée ; variation : calibrée ; force entre spins : problème ouvert (PO-F2-6) |
| Tests Roman, LiteBIRD, DESI | Critère de réfutation |
| Limite OGLE-IV | Données OGLE-IV, ordre de grandeur ; borne rigoureuse non établie (PO-F2-10) |

Toutes les légendes, avec les instants et les deux langues : [`LEGENDES.md`](LEGENDES.md).

**Calculé dans les images :** formation de points et de murs (champs simplifiés, grille de 128³), champ de deux charges opposées, déviation de la lumière par une masse ponctuelle, courbe de microlentille (6,3 h, λ = 36), courbe w(z) avec les valeurs calibrées de Foundation I.

**Illustratif ou ajouté pour l'affichage :** les champs de la simulation eux-mêmes, l'aspect du fluide, des nœuds, du halo et des galaxies, les échelles, les couleurs, les durées et le son.

## Reproduire

Il faut Python 3.13 (version utilisée), [ffmpeg](https://ffmpeg.org) avec libx264 et libass (6.1 utilisé), environ 1,5 Go de disque pour les deux langues. Aucune carte graphique n'est nécessaire.

```bash
cd Video/Video_ep2
pip install -r requirements.txt
python reproduire.py --controle     # d'abord : recalcule 6 images et les compare à controle/
python reproduire.py                # version française
python reproduire.py --langue en    # version anglaise
```

- **Temps :** environ 1 h par langue sur 4 cœurs (estimation). En cas d'interruption, relancer la même commande : seuls les segments manquants sont calculés.
- **Voix :** les enregistrements ne sont pas dans ce dossier. Sans eux, le script produit la même vidéo avec une ouverture muette de 12 s ; son empreinte diffère donc de celle des fichiers publiés.
- **Testé sous Linux seulement.**

| Chemin | Rôle |
|---|---|
| `reproduire.py` | Lanceur unique, utilisé pour la version 1.1 (`lanceurs_origine/` contient celui de la version 1.0) |
| `scripts/` | Images (`simu.py`, `rendu.py`), légendes (`textes.py`), rythme (`rythme.py`), son (`son.py`, `bruitage.py`), titre et générique (`pages.py`), traduction (`anglais.py`), sous-titres (`sous_titres_en.py`), traitement de la voix (`voix.py`) |
| `controle/` | 6 images de référence réduites, utilisées par `--controle` |
| `outils/` | Mesure des flashs |
| `polices/` | Police DejaVu Sans, sous sa propre licence |

## Références

Voir la [version anglaise](README.md#references) : la liste est la même.

## Crédits et licence

Théorie et scénario : Pascal Fichant. Voix : Pascal Fichant. Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic.

© 2026 Pascal Fichant, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). La police DejaVu Sans garde sa propre licence ([`polices/LICENCE_DejaVu.txt`](polices/LICENCE_DejaVu.txt)).
