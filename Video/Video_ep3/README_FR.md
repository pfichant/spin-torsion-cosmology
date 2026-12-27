# Les micro-nœuds : une matière noire faite de géométrie ? — vidéo animée (ECF, épisode 3)

*[English version](README.md)*

Une vidéo animée, calculée par le code, sur les micro-nœuds proposés par l'Einstein-Cartan Framework (ECF) : naissance, structure, fusion et annihilation, puis comment les réfuter.

**Version 1.1** · 27 décembre 2026 · Pascal Fichant, chercheur indépendant, Montpellier · Licence CC BY 4.0 · doi : aucun pour l'instant (non déposée)

![Quatre images de la vidéo : naissance d'un nœud, taille à côté d'une pièce de 1 euro, fusion, parts d'énergie](preview.jpg)

> **Flashs lumineux.** Aucun mesuré sur plus de 3 % de l'écran. Méthode et limites : [`FLASHS.md`](FLASHS.md).

> **C'est une vidéo de vulgarisation, pas un résultat.** Travail théorique, non relu par des pairs. Les champs des simulations sont **supposés**, l'ECF ne les a pas dérivés (PO-F2-8). Les parts d'énergie sont des fourchettes de travail, non dérivées. Pour toute affirmation scientifique, les articles font foi.

## Voir la vidéo

Sur YouTube : **[version française](https://youtu.be/zYIgjH93L9A)** (6 min 00) · **[version anglaise](https://youtu.be/K_8XcZg88aA)** (6 min 22)

| Fichier | Langue | Durée | Voix de l'introduction |
|---|---|---|---|
| `ecf_ep3_micro_noeuds_FR.mp4` | Français | 6 min 00 | La voix de l'auteur |
| `ecf_ep3_micro_knots_EN.mp4` | Anglais | 6 min 22 | La voix de l'auteur |

Les MP4 (1080p, environ 73 à 75 Mo chacun) ne sont pas dans ce dossier. Empreintes : [`SHA256SUMS_videos.txt`](SHA256SUMS_videos.txt).

Seule la page de titre est parlée ; le reste, ce sont des légendes à l'écran, de la musique et des bruitages. Texte parlé : [`TEXTE_PARLE.md`](TEXTE_PARLE.md).

## Ce qui change par rapport à la version 1.0

La version 1.1 suit Foundation II préprint v7 et l'Architecture v3.

- Le critère Roman vaut pour un halo entièrement fait d'agrégats, avec un seuil de 3σ ; la limite OGLE-IV est donnée en ordre de grandeur (PO-F2-10).
- L'annihilation ne rayonne qu'une part de l'énergie ; l'absence d'horizon est une hypothèse (PO-F2-HORIZON).
- L'enveloppe de 5,56 mm est désignée comme un rayon ; l'introduction anglaise est un nouvel enregistrement de l'auteur.

## Ce que veulent dire les légendes

| Séquence | Statut affiché à l'écran |
|---|---|
| Rotation des galaxies ; régions qui choisissent une direction et s'alignent | Physique établie |
| Un nœud reste figé | ECF, proposé |
| Taille (11 mm) et masse (0,63 Terre) | ECF, calculé sous hypothèse ; page de bilan : conditionnel |
| Anneau sans horizon | ECF, hypothèse (PO-F2-HORIZON) |
| Rotation | ECF, proposé |
| Du hérisson à l'anneau | Problème ouvert |
| Fusion de deux nœuds | ECF, proposé ; ondes gravitationnelles vers 3 GHz : estimation |
| Annihilation | Simulation simplifiée, champ supposé |
| Où part l'énergie | ECF, estimation |
| Détection à 3 GHz | Limite |
| Macro-nœuds dans la bande de LISA | ECF, conditionnel |
| Lentille | Physique établie |
| Test Roman | Critère de réfutation |
| Limite OGLE-IV | Données OGLE-IV, ordre de grandeur ; borne rigoureuse non établie (PO-F2-10) |

Toutes les légendes, avec les instants et les deux langues : [`LEGENDES.md`](LEGENDES.md).

**Calculé dans les images :** naissance d'un nœud (grille de 72³, charge +1 vérifiée), annihilation (équation d'onde, énergie contrôlée), onde de fusion de deux masses en spirale au premier ordre (pic à c³/(6πGM)), lentille et courbe de lumière, courbes de rotation types.

**Illustratif ou ajouté pour l'affichage :** les champs des simulations eux-mêmes, l'aspect des nœuds, la fin du signal de fusion, la longueur d'onde affichée, les couleurs, les durées et le son.

## Reproduire

Il faut Python 3.13 (version utilisée), [ffmpeg](https://ffmpeg.org) avec libx264 et libass (6.1 utilisé), environ 1,5 Go de disque pour les deux langues, en plus de l'épisode 2. Aucune carte graphique n'est nécessaire.

**Cet épisode reprend trois extraits de l'épisode 2.** Garder `Video_ep2/` à côté de `Video_ep3/` et produire d'abord l'épisode 2, dans la même langue.

```bash
cd Video/Video_ep3
pip install -r requirements.txt
python reproduire.py --controle      # d'abord : recalcule 6 images et les compare à controle/
python ../Video_ep2/reproduire.py    # épisode 2, français
python reproduire.py                 # épisode 3, français
```

Pour la version anglaise, ajouter `--langue en` aux deux dernières commandes.

- **Temps :** environ 25 min par langue sur 4 cœurs (estimation), après l'épisode 2. En cas d'interruption, relancer la même commande : seuls les segments manquants sont calculés.
- **Voix :** les enregistrements ne sont pas dans ce dossier. Sans eux, le script produit la même vidéo avec une ouverture muette de 12 s ; son empreinte diffère donc de celle des fichiers publiés.
- **Testé sous Linux seulement.**

| Chemin | Rôle |
|---|---|
| `reproduire.py` | Lanceur unique, utilisé pour la version 1.1 (`lanceurs_origine/` contient ceux de la version 1.0) |
| `scripts/` | Simulations (`naissance.py`, `annihilation.py`), images et légendes (`nouveau.py`, `collision.py`), son (`son3.py`, `son_collision.py`, `bruitage.py`), titre et générique (`pages.py`), traduction (`anglais3.py`), sous-titres (`sous_titres_en.py`), traitement de la voix (`voix.py`) |
| `fonds/` | Les deux images de fond des pages de titre et de générique |
| `controle/` | 6 images de référence réduites, utilisées par `--controle` |
| `outils/` | Mesure des flashs |
| `polices/` | Police DejaVu Sans, sous sa propre licence |

## Références

Voir la [version anglaise](README.md#references) : la liste est la même.

## Crédits et licence

Théorie et scénario : Pascal Fichant. Voix : Pascal Fichant. Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic.

© 2026 Pascal Fichant, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). La police DejaVu Sans garde sa propre licence ([`polices/LICENCE_DejaVu.txt`](polices/LICENCE_DejaVu.txt)).
