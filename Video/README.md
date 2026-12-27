# From Black Hole to Child Universe — animated video

*[Version française](README_FR.md)*

**Series:** this folder is episode 1 · [Episode 2: The Dark Sector](Video_ep2/README.md) · [Episode 3: Micro-Knots](Video_ep3/README.md)

An animated video, computed entirely by code, that illustrates one scenario of the Einstein-Cartan Framework (ECF): the collapse of a massive star, a black hole whose core is halted by torsion, and the possible birth of a child universe.

**Version 6.3** · 26 December 2026 · Pascal Fichant, independent researcher, Montpellier · Licence CC BY 4.0 · doi: [10.5281/zenodo.25656026](https://doi.org/10.5281/zenodo.25656026)

![Four frames of the video: black hole after the supernova, core and gravitational waves, bridge, split screen](preview.jpg)

> **Photosensitivity warning.** The video contains two intense light flashes, around 0:47 (1.8 s) and 2:06 (1.1 s) in the English version, two seconds later in the French one.

> **This is an outreach video, not a result.** Theoretical work, not peer-reviewed. The link between the core, the bridge and the child universe is an **open hypothesis** (PO-F3-1). The gravitational waves emitted by the core are **not part of the published corpus**. For any scientific claim, the papers prevail.

## Watch

On YouTube: **[English version](https://youtu.be/dgAQCgdCkaE)** (3 min 40) · **[French version](https://youtu.be/CCo6-_yyWSY)** (3 min 42)

To download: the MP4 files (1080p, about 107 MB each) are too large for the Git history. They are attached to the release `video-v6.3` on the [Releases page](https://github.com/pfichant/spin-torsion-cosmology/releases).

| File | Language | Length | Introduction voice |
|---|---|---|---|
| `ecf_child_universe_v6_3_EN.mp4` | English | 3 min 40 | Synthetic, cloned from the author's voice with the author's consent |
| `ecf_univers_enfant_v6_3.mp4` | French | 3 min 42 | The author's own voice |

The Zenodo record archives this repository at the time of the release. It does not contain the MP4 files.

Checksums: [`SHA256SUMS_videos.txt`](SHA256SUMS_videos.txt).

## What the captions mean

| Sequence | Status shown on screen |
|---|---|
| Stellar collapse, supernova, black hole, gravitational lensing | Established physics |
| Torsion slows the collapse | ECF, computed |
| Cartan core: finite density, no singularity | ECF, proposed (F3) |
| Flattened core, gravitational waves; damping of the core | Not in the published corpus |
| Waves piling up at the horizon | General relativity, schematic |
| Einstein-Rosen bridge, loss of rotation, irreducible mass | ECF, open hypothesis (F3) |
| New Big Bang | Bounce computed; origin via the bridge: open hypothesis |
| Chiral freeze-out, stiff phase, Micro-Knots | ECF, conditional |
| Matter excess, nucleons | ECF, semi-derived (F2) |
| Cosmic structures, flat space | ECF, postulate (PIT) |

**Computed in the images:** gravitational lensing (Schwarzschild light rays), radial oscillation of the core with ρ_eff = ρ(1 − ρ/ρc), and the cosmic web (Zel'dovich approximation; standard cosmology, *not* an ECF result).

**Illustrative or added for display:** the supernova (a drawing, not a simulation), the damping of the oscillation, the flattening and rotation speed of the core, the amplitude and partial return of the waves, the shape of the bridge, colours, sound and durations. The horizon is not a mirror: the returning waves are schematic.

## Reproduce

Requires Python 3.13 (version used), [ffmpeg](https://ffmpeg.org) with the `rubberband` filter (6.1 used), about 12 GB of disk (19 GB for both languages) and 4 GB of memory. No graphics card is needed. Program messages and comments are in French.

```bash
cd Video
pip install -r requirements.txt
python reproduire.py --controle        # first: recomputes 8 frames and compares them with controle/
python reproduire.py --langue en       # English version
python reproduire.py                   # French version
python reproduire.py --rythme origine  # faster animation, captions harder to read
```

- **Time:** about 1 h 15 for the first language on 4 cores (estimate), about 30 min for the second. If interrupted, run the same command again: only the missing frames are computed.
- **Voice:** the voice tracks are not in the repository. Without them the script builds the same video with a silent 10 s opening, so its checksum differs from the released files.
- **Tested on Linux only.** The launcher is plain Python and should run on Windows and macOS, but this has not been tried.

| Path | Role |
|---|---|
| `reproduire.py` | Single launcher |
| `scripts/` | Images (`prepare.py`, `render.py`, `supernova.py`, `render_ecf.py`), sound (`audio*.py`), credits (`generique.py`), pace (`rythme.py`), translations (`traduction.py`) |
| `controle/` | 8 reduced reference frames used by `--controle` |
| `polices/` | DejaVu Sans font, under its own licence |

## References

- A. Heger et al., Astrophys. J. 591, 288 (2003), arXiv:astro-ph/0212469
- F. W. Hehl et al., Rev. Mod. Phys. 48, 393 (1976)
- N. Popławski, Phys. Lett. B 694, 181 (2010), arXiv:1007.0587; arXiv:1410.3881; arXiv:2307.12190
- S. A. Hayward, Phys. Rev. Lett. 96, 031103 (2006)
- D. Christodoulou, Phys. Rev. Lett. 25, 1596 (1970)
- E. Poisson and W. Israel, Phys. Rev. D 41, 1796 (1990)
- Ya. B. Zel'dovich, Astron. Astrophys. 5, 84 (1970)

ECF papers and DOIs: see the [main README](../README.md).

## Credits and licence

Theory and scenario: Pascal Fichant. Video design, code and sound made with Claude, an AI by Anthropic.

© 2026 Pascal Fichant, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The DejaVu Sans font keeps its own licence ([`polices/LICENCE_DejaVu.txt`](polices/LICENCE_DejaVu.txt)).
