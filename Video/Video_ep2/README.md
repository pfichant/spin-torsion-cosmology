# The Dark Sector: One Geometry, Several Species — animated video (ECF, episode 2)

*[Version française](README_FR.md)*

An animated video, computed by code, that presents the dark sector proposed by the Einstein-Cartan Framework (ECF), species by species (0D, 1D, 2D, 3D), then what could rule each one out.

**Version 1.1** · 27 December 2026 · Pascal Fichant, independent researcher, Montpellier · Licence CC BY 4.0 · doi: none yet (not deposited)

![Four frames of the video: torsion fluid, Knot and Anti-Knot, Roman test, DESI test](preview.jpg)

> **Photosensitivity warning.** The video contains one bright, full-screen light flash, at 1:17 in the English version and 1:03 in the French one (about 0.4 s). Details: [`FLASHS.md`](FLASHS.md) (in French).

> **This is an outreach video, not a result.** Theoretical work, not peer-reviewed. The fields used in the simulations are **assumed**, not derived by the ECF (PO-F2-8). For any scientific claim, the papers prevail.

## Watch

On YouTube: **[English version](https://youtu.be/pT2qGv7wZks)** (6 min 56) · **[French version](https://youtu.be/Tz8B1hM7ydQ)** (6 min 42)

| File | Language | Length | Introduction voice |
|---|---|---|---|
| `ecf_ep2_dark_sector_EN.mp4` | English | 6 min 56 | The author's own voice |
| `ecf_ep2_secteur_sombre_FR.mp4` | French | 6 min 42 | The author's own voice |

The MP4 files (1080p, about 106 MB each) are not in this folder. Checksums: [`SHA256SUMS_videos.txt`](SHA256SUMS_videos.txt).

Only the title page is spoken; the rest is on-screen captions, music and sound effects. Spoken text: [`TEXTE_PARLE.md`](TEXTE_PARLE.md).

## Changes since version 1.0

Version 1.1 follows Foundation II preprint v7 and Architecture v3.

- The Roman criterion applies to a halo made entirely of aggregates, with a 3σ threshold; the OGLE-IV limit is given as an order of magnitude (PO-F2-10).
- Annihilation radiates only part of the energy; the absence of a horizon is a hypothesis (PO-F2-HORIZON).
- New caption: as written, the Torsion Fluid would create a spin-spin force ruled out by laboratory measurements (PO-F2-6, open problem).
- 3σ threshold added to the LiteBIRD criterion, flash warning on the title page.

## What the captions mean

| Sequence | Status shown on screen |
|---|---|
| Torsion Fluid, freeze-out near 159 GeV | ECF, proposed; defects: simplified simulation, assumed field |
| Micro-Knots: size, mass | ECF, computed under an assumption |
| Micro-Knots: charge, spin, halo | ECF, proposed |
| Annihilation | ECF, conditional |
| Ring without horizon | ECF, hypothesis (PO-F2-HORIZON) |
| Knot surplus; from hedgehog to ring | Open problem |
| Gravitational lensing | Established physics |
| Macro-Knots | ECF, unproven hypothesis; formation: open problem |
| Strings (1D) | Open problem |
| Chiral Walls (2D) | ECF, conditional; their weight: open problem |
| Dark energy (3D) | ECF, proposed; w = −1: derived from the adopted action; variation: calibrated; spin-spin force: open problem (PO-F2-6) |
| Roman, LiteBIRD, DESI tests | Falsification test |
| OGLE-IV limit | OGLE-IV data, order of magnitude; no rigorous bound established (PO-F2-10) |

All captions, with times and both languages: [`LEGENDES.md`](LEGENDES.md).

**Computed in the images:** formation of points and walls (simplified fields on a 128³ grid), field of two opposite charges, deflection of light by a point mass, microlensing light curve (6.3 h, λ = 36), w(z) curve with the calibrated values of Foundation I.

**Illustrative or added for display:** the simulation fields themselves, the appearance of the fluid, knots, halo and galaxies, scales, colours, durations and sound.

## Reproduce

Requires Python 3.13 (version used), [ffmpeg](https://ffmpeg.org) with libx264 and libass (6.1 used), about 1.5 GB of disk for both languages. No graphics card is needed. Program messages and comments are in French.

```bash
cd Video/Video_ep2
pip install -r requirements.txt
python reproduire.py --controle     # first: recomputes 6 frames and compares them with controle/
python reproduire.py --langue en    # English version
python reproduire.py                # French version
```

- **Time:** about 1 h per language on 4 cores (estimate). If interrupted, run the same command again: only the missing segments are computed.
- **Voice:** the voice recordings are not in this folder. Without them the script builds the same video with a silent 12 s opening, so its checksum differs from the released files.
- **Tested on Linux only.**

| Path | Role |
|---|---|
| `reproduire.py` | Single launcher, used for version 1.1 (`lanceurs_origine/` holds the one used for version 1.0) |
| `scripts/` | Images (`simu.py`, `rendu.py`), captions (`textes.py`), pace (`rythme.py`), sound (`son.py`, `bruitage.py`), title and credits (`pages.py`), translation (`anglais.py`), subtitles (`sous_titres_en.py`), voice processing (`voix.py`) |
| `controle/` | 6 reduced reference frames used by `--controle` |
| `outils/` | Flash measurement |
| `polices/` | DejaVu Sans font, under its own licence |

## References

- F. W. Hehl et al., Rev. Mod. Phys. 48, 393 (1976)
- T. W. B. Kibble, J. Phys. A 9, 1387 (1976); W. H. Zurek, Nature 317, 505 (1985)
- A. Vilenkin and E. P. S. Shellard, Cambridge Univ. Press (1994); A. Vilenkin, Phys. Rep. 121, 263 (1985)
- P. Mróz et al., Nature 548, 183 (2017); ApJS 244, 29 (2019)
- H. Niikura et al., Nature Astronomy (2019)
- P. Diego-Palazuelos et al., Phys. Rev. Lett. 128, 091302 (2022); P. Diego-Palazuelos and E. Komatsu, Phys. Rev. D 113, L101302 (2026)
- DESI DR1, JCAP 2025(02), 021; DESI DR2, Phys. Rev. D 112, 083515 (2025)

ECF papers: Foundation II, [10.5281/zenodo.20629237](https://doi.org/10.5281/zenodo.20629237); Foundation III, [10.5281/zenodo.22359982](https://doi.org/10.5281/zenodo.22359982); Architecture, [10.5281/zenodo.22778507](https://doi.org/10.5281/zenodo.22778507).

## Credits and licence

Theory and scenario: Pascal Fichant. Voice: Pascal Fichant. Video design, code and sound made with Claude, an AI by Anthropic.

© 2026 Pascal Fichant, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The DejaVu Sans font keeps its own licence ([`polices/LICENCE_DejaVu.txt`](polices/LICENCE_DejaVu.txt)).
