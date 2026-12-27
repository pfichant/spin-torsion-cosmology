# Micro-Knots: Dark Matter Made of Geometry? — animated video (ECF, episode 3)

*[Version française](README_FR.md)*

An animated video, computed by code, on the Micro-Knots proposed by the Einstein-Cartan Framework (ECF): their birth, structure, merger and annihilation, then how to rule them out.

**Version 1.1** · 27 December 2026 · Pascal Fichant, independent researcher, Montpellier · Licence CC BY 4.0 · doi: none yet (not deposited)

![Four frames of the video: birth of a knot, size next to a 1-euro coin, merger, energy shares](preview.jpg)

> **Light flashes.** None measured over more than 3% of the screen. Method and limits: [`FLASHS.md`](FLASHS.md) (in French).

> **This is an outreach video, not a result.** Theoretical work, not peer-reviewed. The fields used in the simulations are **assumed**, not derived by the ECF (PO-F2-8). The energy shares are working ranges, not derived. For any scientific claim, the papers prevail.

## Watch

On YouTube: **[English version](https://youtu.be/K_8XcZg88aA)** (6 min 22) · **[French version](https://youtu.be/zYIgjH93L9A)** (6 min 00)

| File | Language | Length | Introduction voice |
|---|---|---|---|
| `ecf_ep3_micro_knots_EN.mp4` | English | 6 min 22 | The author's own voice |
| `ecf_ep3_micro_noeuds_FR.mp4` | French | 6 min 00 | The author's own voice |

The MP4 files (1080p, about 73 to 75 MB each) are not in this folder. Checksums: [`SHA256SUMS_videos.txt`](SHA256SUMS_videos.txt).

Only the title page is spoken; the rest is on-screen captions, music and sound effects. Spoken text: [`TEXTE_PARLE.md`](TEXTE_PARLE.md).

## Changes since version 1.0

Version 1.1 follows Foundation II preprint v7 and Architecture v3.

- The Roman criterion applies to a halo made entirely of aggregates, with a 3σ threshold; the OGLE-IV limit is given as an order of magnitude (PO-F2-10).
- Annihilation radiates only part of the energy; the absence of a horizon is a hypothesis (PO-F2-HORIZON).
- The 5.56 mm envelope is stated as a radius; the English introduction is a new recording by the author.

## What the captions mean

| Sequence | Status shown on screen |
|---|---|
| Galaxy rotation; regions choosing a direction and aligning | Established physics |
| A knot stays frozen in | ECF, proposed |
| Size (11 mm) and mass (0.63 Earth) | ECF, computed under an assumption; summary page: conditional |
| Ring without horizon | ECF, hypothesis (PO-F2-HORIZON) |
| Spin | ECF, proposed |
| From hedgehog to ring | Open problem |
| Merger of two knots | ECF, proposed; gravitational waves near 3 GHz: estimate |
| Annihilation | Simplified simulation, assumed field |
| Where the energy goes | ECF, estimate |
| Detection at 3 GHz | Limit |
| Macro-Knots in the LISA band | ECF, conditional |
| Lensing | Established physics |
| Roman test | Falsification test |
| OGLE-IV limit | OGLE-IV data, order of magnitude; no rigorous bound established (PO-F2-10) |

All captions, with times and both languages: [`LEGENDES.md`](LEGENDES.md).

**Computed in the images:** birth of a knot (72³ grid, charge +1 checked), annihilation (wave equation, energy monitored), merger wave of two inspiralling masses at leading order (peak at c³/(6πGM)), lensing and light curve, typical rotation curves.

**Illustrative or added for display:** the simulation fields themselves, the appearance of the knots, the end of the merger signal, the displayed wavelength, colours, durations and sound.

## Reproduce

Requires Python 3.13 (version used), [ffmpeg](https://ffmpeg.org) with libx264 and libass (6.1 used), about 1.5 GB of disk for both languages, plus episode 2. No graphics card is needed. Program messages and comments are in French.

**This episode reuses three extracts of episode 2.** Keep `Video_ep2/` next to `Video_ep3/` and build episode 2 first, in the same language.

```bash
cd Video/Video_ep3
pip install -r requirements.txt
python reproduire.py --controle                 # first: recomputes 6 frames and compares them with controle/
python ../Video_ep2/reproduire.py --langue en   # episode 2, English
python reproduire.py --langue en                # episode 3, English
```

For the French version, run the last two commands without `--langue en`.

- **Time:** about 25 min per language on 4 cores (estimate), after episode 2. If interrupted, run the same command again: only the missing segments are computed.
- **Voice:** the voice recordings are not in this folder. Without them the script builds the same video with a silent 12 s opening, so its checksum differs from the released files.
- **Tested on Linux only.**

| Path | Role |
|---|---|
| `reproduire.py` | Single launcher, used for version 1.1 (`lanceurs_origine/` holds those used for version 1.0) |
| `scripts/` | Simulations (`naissance.py`, `annihilation.py`), images and captions (`nouveau.py`, `collision.py`), sound (`son3.py`, `son_collision.py`, `bruitage.py`), title and credits (`pages.py`), translation (`anglais3.py`), subtitles (`sous_titres_en.py`), voice processing (`voix.py`) |
| `fonds/` | The two background frames of the title and credits pages |
| `controle/` | 6 reduced reference frames used by `--controle` |
| `outils/` | Flash measurement |
| `polices/` | DejaVu Sans font, under its own licence |

## References

- F. W. Hehl et al., Rev. Mod. Phys. 48, 393 (1976)
- T. W. B. Kibble, J. Phys. A 9, 1387 (1976); W. H. Zurek, Nature 317, 505 (1985)
- F. Lelli, S. McGaugh and J. Schombert, Astron. J. 152, 157 (2016); K. C. Freeman, Astrophys. J. 160, 811 (1970)
- B. Paczyński, Astrophys. J. 304, 1 (1986)
- P. Mróz et al., Nature 548, 183 (2017); ApJS 244, 29 (2019)
- H. Niikura et al., Nature Astronomy (2019)
- S. A. Johnson et al., Astron. J. 160, 123 (2020)
- B. P. Abbott et al., Phys. Rev. Lett. 116, 061102 (2016)

ECF papers: Foundation II, [10.5281/zenodo.20629237](https://doi.org/10.5281/zenodo.20629237); Architecture, [10.5281/zenodo.22778507](https://doi.org/10.5281/zenodo.22778507).

## Credits and licence

Theory and scenario: Pascal Fichant. Voice: Pascal Fichant. Video design, code and sound made with Claude, an AI by Anthropic.

© 2026 Pascal Fichant, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The DejaVu Sans font keeps its own licence ([`polices/LICENCE_DejaVu.txt`](polices/LICENCE_DejaVu.txt)).
