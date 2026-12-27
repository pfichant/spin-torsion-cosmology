# Du trou noir à l'univers-enfant — vidéo animée

*[English version](README.md)*

**Série :** ce dossier est l'épisode 1 · [Épisode 2 : Le secteur sombre](Video_ep2/README_FR.md) · [Épisode 3 : Les micro-nœuds](Video_ep3/README_FR.md)

Une vidéo animée, entièrement calculée par des programmes, qui illustre un scénario de l'Einstein-Cartan Framework (ECF) : l'effondrement d'une étoile massive, un trou noir dont le cœur est arrêté par la torsion, et la naissance possible d'un univers-enfant.

**Version 6.3** · 26 décembre 2026 · Pascal Fichant, chercheur indépendant, Montpellier · Licence CC BY 4.0 · doi : [10.5281/zenodo.25656026](https://doi.org/10.5281/zenodo.25656026)

![Quatre images de la vidéo : trou noir après la supernova, cœur et ondes gravitationnelles, pont, écran partagé](preview.jpg)

> **Personnes photosensibles.** La vidéo contient deux flashs lumineux intenses, vers 0:49 (1,8 s) et 2:08 (1,1 s) dans la version française, deux secondes plus tôt dans la version anglaise.

> **C'est une vidéo de vulgarisation, pas un résultat.** Travail théorique, non relu par des pairs. Le lien entre le cœur, le pont et l'univers-enfant est une **hypothèse ouverte** (PO-F3-1). Les ondes gravitationnelles émises par le cœur **ne figurent pas dans le corpus publié**. Pour toute affirmation scientifique, les articles font foi.

## Regarder

Sur YouTube : **[version française](https://youtu.be/CCo6-_yyWSY)** (3 min 42) · **[version anglaise](https://youtu.be/dgAQCgdCkaE)** (3 min 40)

Pour télécharger : les fichiers MP4 (1080p, environ 107 Mo chacun) sont trop lourds pour l'historique Git. Ils sont joints à la version `video-v6.3`, dans la [page Releases](https://github.com/pfichant/spin-torsion-cosmology/releases).

| Fichier | Langue | Durée | Voix de l'introduction |
|---|---|---|---|
| `ecf_univers_enfant_v6_3.mp4` | Français | 3 min 42 | Voix de l'auteur |
| `ecf_child_universe_v6_3_EN.mp4` | Anglais | 3 min 40 | Voix de synthèse, clonée de celle de l'auteur avec son accord |

Le dépôt Zenodo archive ce dépôt GitHub au moment de la Release. Il ne contient pas les fichiers MP4.

Empreintes : [`SHA256SUMS_videos.txt`](SHA256SUMS_videos.txt).

## Ce que disent les légendes

| Séquence | Statut affiché à l'écran |
|---|---|
| Effondrement de l'étoile, supernova, trou noir, lentille gravitationnelle | Physique établie |
| La torsion freine l'effondrement | ECF, calculé |
| Cœur de Cartan : densité finie, pas de singularité | ECF, proposé (F3) |
| Cœur aplati, ondes gravitationnelles ; amortissement du cœur | Hors corpus publié |
| Ondes qui s'accumulent à l'horizon | Relativité générale, schématique |
| Pont d'Einstein-Rosen, perte de rotation, masse irréductible | ECF, hypothèse ouverte (F3) |
| Nouveau Big Bang | Rebond calculé ; origine par le pont : hypothèse ouverte |
| Gel chiral, phase raide, micro-nœuds | ECF, conditionnel |
| Excès de matière, nucléons | ECF, semi-dérivé (F2) |
| Structures cosmiques, espace plat | ECF, postulat (PIT) |

**Calculé dans les images :** la lentille gravitationnelle (rayons lumineux de Schwarzschild), l'oscillation radiale du cœur avec ρ_eff = ρ(1 − ρ/ρc), et la toile cosmique (approximation de Zel'dovich ; cosmologie standard, *pas* un résultat de l'ECF).

**Illustratif ou ajouté pour l'affichage :** la supernova (un dessin, pas une simulation), l'amortissement de l'oscillation, l'aplatissement et la vitesse de rotation du cœur, l'amplitude et le retour partiel des ondes, la forme du pont, les couleurs, le son et les durées. L'horizon n'est pas un miroir : le retour des ondes est schématique.

## Reproduire

Il faut Python 3.13 (version utilisée), [ffmpeg](https://ffmpeg.org) avec le filtre `rubberband` (6.1 utilisé), environ 12 Go de disque (19 Go pour les deux langues) et 4 Go de mémoire. Aucune carte graphique n'est nécessaire.

```bash
cd Video
pip install -r requirements.txt
python reproduire.py --controle        # d'abord : recalcule 8 images et les compare à controle/
python reproduire.py                   # version française
python reproduire.py --langue en       # version anglaise
python reproduire.py --rythme origine  # animation plus rapide, légendes plus difficiles à lire
```

- **Durée :** environ 1 h 15 pour la première langue sur 4 cœurs (estimation), environ 30 min pour la seconde. En cas d'interruption, relancez la même commande : seules les images manquantes sont calculées.
- **Voix :** les pistes de voix ne sont pas dans le dépôt. Sans elles, le programme fabrique la même vidéo avec une ouverture muette de 10 s ; son empreinte diffère donc de celle des fichiers publiés.
- **Testé sous Linux seulement.** Le lanceur est en Python pur et devrait convenir à Windows et macOS, mais cela n'a pas été essayé.

| Chemin | Rôle |
|---|---|
| `reproduire.py` | Lanceur unique |
| `scripts/` | Images (`prepare.py`, `render.py`, `supernova.py`, `render_ecf.py`), son (`audio*.py`), génériques (`generique.py`), rythme (`rythme.py`), traductions (`traduction.py`) |
| `controle/` | 8 images de référence réduites, utilisées par `--controle` |
| `polices/` | Police DejaVu Sans, sous sa propre licence |

## Références et licence

Les références scientifiques sont dans la [version anglaise](README.md#references), les articles de l'ECF et leurs DOI dans le [README principal](../README.md).

Théorie et scénario : Pascal Fichant. Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic.

© 2026 Pascal Fichant, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). La police DejaVu Sans garde sa propre licence ([`polices/LICENCE_DejaVu.txt`](polices/LICENCE_DejaVu.txt)).
