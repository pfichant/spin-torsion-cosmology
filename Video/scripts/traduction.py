"""Textes anglais. Langue choisie par la variable ECF_LANGUE (fr ou en). Un texte sans traduction arrête le programme."""
import os
LANGUE=os.environ.get('ECF_LANGUE','fr'); assert LANGUE in('fr','en')
EN={
# légendes : statuts
"RELATIVITÉ GÉNÉRALE · schématique":"GENERAL RELATIVITY · schematic","ECF · CALCULÉ":"ECF · COMPUTED","ECF · PROPOSÉ (F3)":"ECF · PROPOSED (F3)","ECF · HYPOTHÈSE OUVERTE (F3)":"ECF · OPEN HYPOTHESIS (F3)",
"ECF · SEMI-DÉRIVÉ (F2)":"ECF · SEMI-DERIVED (F2)","ECF · POSTULAT (PIT)":"ECF · POSTULATE (PIT)","ECF · CONDITIONNEL":"ECF · CONDITIONAL","HORS CORPUS PUBLIÉ":"NOT IN THE PUBLISHED CORPUS","PHYSIQUE ÉTABLIE":"ESTABLISHED PHYSICS",
# légendes : phrases
"Dans une étoile massive, le cœur s'effondre":"Inside a massive star, the core collapses","Supernova : les couches externes sont éjectées":"Supernova: the outer layers are ejected","S'il reste assez de masse au centre, un trou noir se forme":"If enough mass remains at the centre, a black hole forms","La gravité du trou noir dévie la lumière des étoiles":"The gravity of the black hole bends the light of the stars",
"À l'intérieur, la densité augmente":"Inside, the density rises","La torsion, due au spin, freine l'effondrement quand ρ approche ρc":"Torsion, sourced by spin, slows the collapse as ρ approaches ρc",
"Cœur de Cartan : densité finie, pas de singularité":"Cartan core: finite density, no singularity","Aplati par sa rotation, le cœur oscille et émet des ondes gravitationnelles":"Flattened by its rotation, the core oscillates and emits gravitational waves",
"Un pont d'Einstein-Rosen transitoire s'ouvre":"A transient Einstein–Rosen bridge opens","Le cœur cède son énergie de rotation : il ralentit, le pont se referme":"The core gives up its rotational energy: it slows down, the bridge closes",
"Gel chiral : la torsion choisit une main":"Chiral freeze-out: torsion picks a handedness","Phase raide, sans inflation : a ∝ t^(1/3)":"Stiff phase, no inflation: a ∝ t^(1/3)","T ≈ 159 GeV : les micro-nœuds se figent":"T ≈ 159 GeV: Micro-Knots freeze out",
"Excès de matière, puis nucléons":"Matter excess, then nucleons","Structures cosmiques, espace plat (k = 0)":"Cosmic structures, flat space (k = 0)",
"Ondes : elles s'accumulent à l'horizon, une part revient":"Waves: they pile up at the horizon, some return","Elles amortissent l'oscillation du cœur":"They damp the oscillation of the core","Cœur ralenti : la masse irréductible reste ici":"Slowed core: the irreducible mass stays here",
"UNIVERS-ENFANT":"CHILD UNIVERSE","TROU NOIR PARENT":"PARENT BLACK HOLE","horizon interne":"inner horizon","ROTATION DU CŒUR (illustratif)":"CORE ROTATION (illustrative)",
"Nouveau Big Bang : un rebond à densité finie, sans singularité":"New Big Bang: a bounce at finite density, no singularity","ECF · REBOND CALCULÉ, ORIGINE PAR LE PONT : HYPOTHÈSE OUVERTE":"ECF · BOUNCE COMPUTED, ORIGIN VIA THE BRIDGE: OPEN HYPOTHESIS",
# ouverture
"Du trou noir à l'univers-enfant":"From Black Hole to Child Universe","Un scénario de l'Einstein–Cartan Framework (ECF)":"A scenario within the Einstein–Cartan Framework (ECF)","Chercheur indépendant, Montpellier":"Independent Researcher, Montpellier, France",
"But de cette vidéo : montrer comment, dans l'ECF, la torsion liée au spin":"Purpose of this video: to show how, in the ECF, spin-induced torsion","pourrait remplacer la singularité d'un trou noir par un cœur de densité finie,":"could replace the singularity of a black hole with a core of finite density","et donner naissance à un nouvel univers.":"and give birth to a new universe.",
"Travail théorique, non relu par des pairs.":"Theoretical work, not peer-reviewed.","Chaque légende indique le statut du résultat : calculé, proposé, hypothèse ouverte ou hors corpus.":"Each caption states the status of the result: computed, proposed, open hypothesis or not in the corpus.",
"Version 6.3  ·  26 décembre 2026":"Version 6.3  ·  26 December 2026","© 2026 Pascal Fichant  ·  Licence CC BY 4.0":"© 2026 Pascal Fichant  ·  CC BY 4.0 licence",
# corpus
"Pour aller plus loin : le corpus ECF":"Further reading: the ECF corpus","DOI Zenodo : chaque lien mène à la dernière version":"Zenodo DOIs: each link leads to the latest version","Architecture du corpus (carte et statuts)":"Architecture of the corpus (map and statuses, in French)",
"Lettre PIT : Exact Spatial Flatness and the Spin–Torsion Link":"PIT Letter: Exact Spatial Flatness and the Spin–Torsion Link","Foundation I : The Metric Universe":"Foundation I: The Metric Universe","Foundation II : The Chiral Universe":"Foundation II: The Chiral Universe","Foundation III : Cosmological Physics":"Foundation III: Cosmological Physics",
"Codes, données et articles":"Code, data and papers","En préparation, non déposés : Strong Gravity (cœur de Cartan, pont), Chiral Bounce, Foundation IV":"In preparation, not yet deposited: Strong Gravity (Cartan core, bridge), Chiral Bounce, Foundation IV","Contact : p.fichant.research@gmail.com":"Contact: p.fichant.research@gmail.com","Dépôt GitHub":"GitHub repository",
# références
"Références scientifiques":"Scientific references","Supernova et trou noir":"Supernova and black hole","Théorie d'Einstein–Cartan":"Einstein–Cartan theory","Rebond par la torsion":"Torsion-driven bounce","Univers dans un trou noir":"Universe in a black hole","Trou noir sans singularité":"Nonsingular black hole","Énergie de rotation, masse irréductible":"Rotational energy, irreducible mass","Instabilité de l'horizon interne":"Inner-horizon instability","Toile cosmique":"Cosmic web",
"N. Popławski, arXiv:1410.3881 ; arXiv:2307.12190":"N. Popławski, arXiv:1410.3881; arXiv:2307.12190",
"Ce qui est calculé dans l'image":"What is computed in the images","Lentille gravitationnelle (Schwarzschild), oscillation radiale du cœur (ρ − ρ²/ρc), toile cosmique (standard, non ECF)":"Gravitational lensing (Schwarzschild), radial oscillation of the core (ρ − ρ²/ρc), cosmic web (standard, non-ECF)",
"Ce qui est illustratif ou ajouté":"What is illustrative or added","Supernova, vitesse de rotation, aplatissement, amplitude et retour des ondes, amortissement, couleurs, durées":"Supernova, rotation speed, flattening, wave amplitude and return, damping, colours, durations",
"Théorie et scénario : Pascal Fichant. Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic.":"Theory and scenario: Pascal Fichant. Video design, code and sound made with Claude, an AI by Anthropic.",
"Théorie et scénario : Pascal Fichant. Conception vidéo, code et son réalisés avec Claude, une IA d'Anthropic. Voix de synthèse, clonée de celle de l'auteur.":"Theory and scenario: Pascal Fichant. Video design, code and sound made with Claude, an AI by Anthropic. Synthetic voice, cloned from the author's.",
"© 2026 Pascal Fichant  ·  Vidéo sous licence CC BY 4.0":"© 2026 Pascal Fichant  ·  Video licensed under CC BY 4.0","Réutilisation libre en citant l'auteur : https://creativecommons.org/licenses/by/4.0/deed.fr":"Free to reuse with attribution: https://creativecommons.org/licenses/by/4.0/deed.en","Le corpus ECF est publié sous la même licence.":"The ECF corpus is released under the same licence."}
NEUTRE=("https://","A. Heger","F. W. Hehl","N. Popławski, Phys","S. A. Hayward","D. Christodoulou","E. Poisson","Ya. B.","Pascal Fichant")
def tr(s):
    if LANGUE=='fr' or s.startswith(NEUTRE): return s
    return EN[s]
