"""Version anglaise de l'épisode 3 : complète le dictionnaire de l'épisode 2 et traduit au moment de l'affichage. Un texte absent arrête le programme."""
import os,sys,re
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','ecf_ep2_secteur_sombre','scripts'))
from anglais import EN as E2
from PIL import ImageDraw
EN={**E2,
"ECF · ESTIMATION":"ECF · ESTIMATE","SIMULATION SIMPLIFIÉE · CHAMP SUPPOSÉ":"SIMPLIFIED SIMULATION · ASSUMED FIELD","ECF · CALCULÉ SOUS HYPOTHÈSE":"ECF · COMPUTED UNDER AN ASSUMPTION",
"Deux nœuds de même charge peuvent fusionner : +1 et +1 donnent +2":"Two knots of the same charge can merge: +1 and +1 make +2",
"La fusion lance un sursaut d'ondes gravitationnelles, vers 3 GHz":"The merger sends out a burst of gravitational waves, near 3 GHz",
"Un nœud et un anti-nœud s'attirent":"A Knot and an Anti-Knot attract each other",
"Ils s'annulent : +1 et −1 donnent 0":"They annihilate: +1 and −1 make 0",
"Il ne reste aucune charge topologique ; une part de l'énergie est rayonnée":"No topological charge remains; part of the energy is radiated",
"La fusion donnerait surtout des ondes gravitationnelles":"A merger would give mostly gravitational waves",
"L'annihilation, elle, donnerait surtout des rayons gamma et X":"Annihilation would instead give mostly gamma and X-rays",
"À 3 GHz, aucun détecteur actuel ne peut entendre ce sursaut":"At 3 GHz, no current detector can hear this burst",
"Les macro-nœuds, s'ils existent, émettraient dans la bande de LISA":"Macro-Knots, if they exist, would emit in the LISA band",
"FUSION : NŒUD + NŒUD":"MERGER: KNOT + KNOT","ANNIHILATION : NŒUD + ANTI-NŒUD":"ANNIHILATION: KNOT + ANTI-KNOT","OÙ PART L'ÉNERGIE ?":"WHERE DOES THE ENERGY GO?","PEUT-ON LES ENTENDRE ?":"CAN WE HEAR THEM?",
"Équation d'onde résolue pour un champ supposé : l'ECF ne l'a pas encore dérivé (PO-F2-8)":"Wave equation solved for an assumed field, not yet derived in the ECF (PO-F2-8)",
"Part de l'énergie rayonnée : fourchettes de travail, non dérivées ; rendement total ouvert (Foundation II, tables 15 et 17)":"Share of the radiated energy: working ranges, not derived; total efficiency open (Foundation II, Tables 15 and 17)",
"Fusion (+1 et +1)":"Merger (+1 and +1)","Annihilation de micro-nœuds (+1 et −1)":"Micro-Knot annihilation (+1 and −1)",
"Ondes gravitationnelles":"Gravitational waves","Mouvement du plasma":"Plasma motion","Gamma et lumière":"Gamma rays and light","Gamma et X immédiats":"Prompt gamma and X-rays","Neutrinos":"Neutrinos","X thermiques":"Thermal X-rays",
"Fréquence des ondes gravitationnelles":"Gravitational-wave frequency","Pulsars":"Pulsars","LISA":"LISA","LIGO, Virgo":"LIGO, Virgo","Micro-nœuds":"Micro-Knots","Macro-nœuds (hypothèse)":"Macro-Knots (hypothesis)",
"Une fusion de macro-nœuds ressemblerait à celle de deux trous noirs de même masse :":"A Macro-Knot merger would look like that of two black holes of the same mass:","aucun signe distinctif n'est établi à ce jour (Foundation II, annexe D.10).":"no distinguishing sign is established to date (Foundation II, Appendix D.10).",
"Fréquence du pic : c³ / (6πGM), Foundation II, éq. 158 et table 16. Bandes des détecteurs approximatives.":"Peak frequency: c³ / (6πGM), Foundation II, Eq. 158 and Table 16. Detector bands are approximate.",
"Les étoiles tournent trop vite pour la seule matière visible":"Stars orbit too fast for the visible matter alone","Il manque une masse : c'est l'énigme de la matière noire":"Some mass is missing: this is the dark matter puzzle",
"Au début, chaque région choisit une direction au hasard":"At first, each region picks a direction at random","En refroidissant, les régions voisines s'alignent":"As it cools, neighbouring regions align","Là où elles ne peuvent pas s'accorder, un nœud reste figé":"Where they cannot agree, a knot stays frozen in",
"L'enveloppe de cet astre aurait la taille d'une bille : 11 mm de diamètre":"The envelope of this star would be the size of a marble: 11 mm across","Dans cette bille : près des 2/3 de la masse de la Terre":"Inside this marble: nearly 2/3 of the Earth's mass",
"POURQUOI UNE MATIÈRE NOIRE ?":"WHY DARK MATTER?","LA NAISSANCE D'UN MICRO-NŒUD":"THE BIRTH OF A MICRO-KNOT","0D · UN ASTRE TOPOLOGIQUE":"0D · A TOPOLOGICAL STAR",
"Vitesse des étoiles selon leur distance au centre":"Speed of stars versus distance from the centre","Distance au centre":"Distance from the centre","matière visible seule":"visible matter alone","vitesse observée":"observed speed",
"Courbes types : disque visible et halo pseudo-isotherme, le profil adopté par Foundation II, §6.6":"Typical curves: visible disc and pseudo-isothermal halo, the profile adopted in Foundation II, §6.6",
"Calcul sur une grille de 72³, champ supposé (PO-F2-8). Charge vérifiée au centre : +1":"Computed on a 72³ grid, assumed field (PO-F2-8). Charge checked at the centre: +1",
"Micro-nœud":"Micro-Knot","Pièce de 1 euro":"1-euro coin","3,74 millions de milliards de milliards de kg":"3.74 trillion trillion kg","(3,74 × 10²⁴ kg)":"(3.74 × 10²⁴ kg)","7,5 grammes":"7.5 grams",
"Tailles relatives respectées. Hypothèse : une masse d'horizon par nœud, à 159 GeV (Foundation II, §4.3)":"Relative sizes to scale. Assumption: one horizon mass per knot, at 159 GeV (Foundation II, §4.3)",
"Bilan : les micro-nœuds":"Summary: Micro-Knots","Proposé":"Proposed","des nœuds de torsion figés vers 159 GeV, invisibles et massifs":"torsion knots frozen near 159 GeV, invisible and massive",
"Conditionnel":"Conditional","0,63 masse terrestre et une enveloppe de 5,56 mm de rayon, si chaque nœud reçoit une masse d'horizon":"0.63 Earth mass and an envelope 5.56 mm in radius, if each knot receives one horizon mass",
"À démontrer":"To be proven","variété du vide (PO-F2-8), surplus (-1), rotation (-7), absence d'horizon (-HORIZON), halo (PO-ECF-HALO)":"vacuum manifold (PO-F2-8), surplus (-1), spin (-7), absence of a horizon (-HORIZON), halo (PO-ECF-HALO)",
"Déjà contraint":"Constrained","au moins 36 nœuds par agrégat (Subaru/HSC) ; ≤ 1 à 2 % de matière noire (OGLE-IV, ordre de grandeur)":"aggregates of 36+ knots (Subaru/HSC); at most 1 to 2% of dark matter (OGLE-IV, order of magnitude)",
"Réfuté si":"Ruled out if","s'ils font tout le halo : Roman ne voit pas d'excès de 1 à 10 h au-dessus des planètes errantes, à 3σ":"they form the whole halo and Roman sees no 1–10 h excess above free-floating planets, at 3σ",
"À revoir si":"To revise if","une particule de matière noire est confirmée à 5σ : les nœuds seuls ne suffiraient plus":"a dark matter particle is confirmed at 5σ: knots alone would no longer suffice",
"Ce test vise les micro-nœuds, pas toute la théorie.":"This test targets Micro-Knots, not the whole theory.",
# pages
"Les micro-nœuds":"Micro-Knots","Une matière noire faite de géométrie ?":"Dark matter made of geometry?","Einstein–Cartan Framework (ECF) · épisode 3":"Einstein–Cartan Framework (ECF) · Episode 3",
"Hypothèse : la matière noire serait faite de petits nœuds de torsion,":"Hypothesis: dark matter would be made of small torsion knots,","des astres topologiques de la taille d'une bille, et non de particules.":"topological stars the size of a marble, rather than particles.",
"Cette vidéo montre leur naissance, leur structure, puis comment les réfuter.":"This video shows their birth, their structure, then how to rule them out.",
"Chaque légende porte une étiquette : statut du résultat, précision du chiffre, ou problème ouvert.":"Each caption carries a label: status of the result, precision of the figure, or open problem.",
"Naissance des défauts":"Birth of defects","Rotation des galaxies":"Galaxy rotation","Disque de galaxie":"Galaxy disc","Microlentilles":"Microlensing","Roman, planètes errantes":"Roman, free-floating planets",
"§4.3, §6, §7.2, §9.3, annexe D.10 : https://doi.org/10.5281/zenodo.20629237":"§4.3, §6, §7.2, §9.3, Appendix D.10: https://doi.org/10.5281/zenodo.20629237",
"Problèmes ouverts : PO-F2-1 (surplus de nœuds), -7 (hérisson et anneau), -8 (variété du vide des défauts), -10 (OGLE-IV),":"Open problems: PO-F2-1 (knot surplus), -7 (hedgehog and ring), -8 (vacuum manifold of the defects), -10 (OGLE-IV),","PO-F2-HORIZON (absence d'horizon), PO-ECF-HALO (forme du halo)":"PO-F2-HORIZON (absence of a horizon), PO-ECF-HALO (halo shape)",
"Naissance d'un nœud : champ supposé sur une grille de 72³, charge vérifiée (+1)":"Birth of a knot: assumed field on a 72³ grid, charge checked (+1)",
"Annihilation : équation d'onde pour le même type de champ, énergie contrôlée":"Annihilation: wave equation for the same type of field, energy monitored",
"Fusion : onde de deux masses en spirale, au premier ordre ; pic à c³/(6πGM)":"Merger: wave from two inspiralling masses, at leading order; peak at c³/(6πGM)",
"Lentille, courbe de lumière (6,3 h, λ = 36), courbes de rotation types":"Lensing, light curve (6.3 h, λ = 36), typical rotation curves",
"Taille et masse : enveloppe de 5,56 mm de rayon et 3,74 × 10²⁴ kg (Foundation II, §4.3)":"Size and mass: envelope 5.56 mm in radius and 3.74 × 10²⁴ kg (Foundation II, §4.3)",
"Champs des simulations (supposés, non dérivés par l'ECF), aspect des nœuds,":"Simulation fields (assumed, not derived by the ECF), appearance of the knots,",
"fin du signal de fusion, longueur d'onde affichée, couleurs, durées et son":"end of the merger signal, displayed wavelength, colours, durations and sound"}
VAL=set(EN.values());REGLES=[(r'^(\d+) à (\d+) %$',r'\1 to \2%'),(r'^moins de (\d+) %$',r'less than \1%'),(r'^environ (\d+) %$',r'about \1%'),
(r"^Onde calculée pour deux masses de 0,63 Terre : (\d+) nanosecondes, très ralenties\. Longueur d'onde raccourcie, fin du signal illustrative\.$",r"Wave computed for two masses of 0.63 Earth: \1 nanoseconds, greatly slowed down. Wavelength shortened, end of signal illustrative.")]
NEUTRE=("https://","F. W. Hehl","F. Lelli","K. C. Freeman","B. Paczy","S. A. Johnson","B. P. Abbott","H. Niikura","Pascal Fichant","Foundation II","Architecture","© 2026 Pascal Fichant · CC BY 4.0","Roman")
def en(s):
    if s in EN: return EN[s]
    for a,b in REGLES:
        if re.match(a,s): return re.sub(a,b,s)
    if s in VAL or s.startswith(NEUTRE) or re.match(r'^(N = [+−]\d|[≈\d ]+ ?(mm|[mkMGnµ]?Hz))$',s) or not re.search(r'[A-Za-zÀ-ÿ]{2}',s): return s
    raise KeyError('traduction manquante : '+s)
def _p(n,k):
    f=getattr(ImageDraw.ImageDraw,n)
    def g(self,*a,**q): a=list(a);a[k]=en(a[k]);return f(self,*a,**q)
    setattr(ImageDraw.ImageDraw,n,g)
_p('text',1);_p('textbbox',1);_p('textlength',0)
