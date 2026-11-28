# CHEM.synthesis.inorganic-and-solid-state-synthesis: Inorganic and solid-state synthesis (value pass)

## Before reading
Solid-state synthesis makes ceramics, battery materials, magnets, catalysts and electronic oxides by mixing powders (the precursors) and heating them so that atoms diffuse and react into a new crystalline compound. Also in this topic: zeolites and other porous crystals grown from solution, and the preparation of metastable materials that are not the lowest-energy form but are kept by kinetic control. Welfare lies in new materials for batteries, solar cells, catalysts and separations, which computers now predict by the million (about 2.2 million "stable" crystals in one public machine-learning set) while laboratories make only a few. The held leaves are an autonomous lab that makes any predicted-stable solid (V-211) and automatic identification of what an X-ray diffraction pattern contains (V-212); I aim at what lies behind them. From memory before reading: (1) organic chemistry has a bond-by-bond language for planning; solid-state synthesis has none, and recipes come from heuristics (Tammann's rule), text-mined literature and trial; (2) the same target can be reached by dozens of precursor sets, most of which trap an inert by-product; (3) for competing phases with similar energies the product depends on how fast ions move, which the usual computed energies ignore; (4) the choice among polymorphs (same formula, different structure) is not predictable; (5) the autonomous A-Lab (Berkeley, 2023) reported 41 new compounds of 58 and was publicly challenged (the claim was reduced to 36 in a 2026 correction); (6) zeolite recipes are found by repeated trial. Stalled lines: Tammann's-rule style planning, the first-principles synthesis planning that was hoped for after the Materials Project, and sol-gel and molten flux design by rule.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10700133/fullTextXML (Szymanski et al., "An autonomous laboratory for the accelerated synthesis of inorganic materials", Nature 2023, with a correction of January 2026) | read in full: mostly (experimental outcomes, barriers to synthesis, outlook; the methods and the first sections' details skimmed) | authors say 36 of 57 targets were made over 17 days with 353 recipes, but only 30% of recipes produced their target; 17 targets failed: 11 by sluggish kinetics (steps with under 50 meV/atom driving force), 1 volatile precursor, 1 amorphisation, 3 wrong computed stability (for example LaMnO3 computed 120 meV/atom above the stability line though it is known to exist); fixes such as longer heating, regrinding and other precursors were "outside the domain" of their learning algorithm; automated X-ray interpretation "may not identify multi-phase mixtures conclusively" | new leaves: 4
- S2 | https://arxiv.org/pdf/2304.09353v2 (ARROWS3, "Autonomous decision making for solid-state synthesis of inorganic materials") | read in full: mostly (introduction, discussion, conclusion; methods skimmed) | authors say outcomes are "often difficult to predict", there is "no clear roadmap" to synthesis of novel materials; algorithm uses pairwise reaction analysis and the remaining reaction energy after intermediates; on a data set with 47 precursor sets for YBCO only 10 work; black-box optimisers did poorly because there is no universal representation for crystalline precursors; works only as pairwise reactions are learned | new leaves: 2
- S3 | https://arxiv.org/html/2501.08560v2 (Persson group, ion correlations and kinetic selectivity in diffusion-limited solid-state synthesis, Ba-Ti-O) | read in full: mostly (abstract, introduction, discussion of regimes, conclusion; methods skimmed) | authors say realising designed materials "lags behind organic synthesis due to the absence of a general mechanistic model for solid-state reactions"; reaction-energy-only predictions fail when competing phases differ by less than about 60 meV/atom (a threshold reported by Szymanski et al.); empirical rate expressions can only be fitted afterwards; they model ion transport through a liquid-like product layer and reproduce four reactions in one chemical system | new leaves: 1
- S4 | https://arxiv.org/pdf/2309.05800v1 (Zeng, Szymanski, Ceder et al., "Selective formation of metastable polymorphs in solid-state synthesis") | read in full: mostly (introduction, discussion, conclusion; methods skipped) | authors say creating specific polymorphs "remains one of the great unsolved challenges of rational materials design" and polymorph control is not understood; they show a three-variable rule (bulk energy difference, surface energy difference, reaction energy) for one compound, LiTiOPO4, assuming homogeneous nucleation and classical nucleation theory, which the real process violates (interfaces, amorphous intermediates) | new leaves: 1
- S5 | https://arxiv.org/html/2607.09903v1 (Walters et al., "The Precursor Genome", 2026) | read in full: partly (abstract, background and summary, start of methods) | authors say experimental synthesis is the persistent bottleneck, the literature reports almost only successes, and no large machine-readable dataset exists; they report 1,035 pairwise reactions of 46 precursors, run on the A-Lab, with raw X-ray patterns | new leaves: 1
- S6 | https://arxiv.org/html/2608.03760v1 (Olanrewaju et al., "Guided synthesis of EMT zeolites by machine learning", Phys. Rev. Materials 2026) | read in full: partly (introduction and conclusion) | authors say there are "fundamental gaps in understanding the factors governing zeolite synthesis"; small changes give different frameworks; 174 recipes without organic template gave a model that guided 5 of 6 new syntheses, two beyond the training range | new leaves: 1
- S7 | web search summary only (Chemistry World news, PRX Energy 2024 perspective by Leeman et al., Ceder's reply) | read in full: no (search summary) | said to claim: most A-Lab targets were misclassified or known already; predicted structures lacked compositional disorder, so two-thirds were ordered versions of known compounds; the authors replied that the compounds were made; a correction in January 2026 reduced the claim to 36 compounds (the correction is also noted in S1's change history, which I did read) | new leaves: 1

## Value leaves
### V: A mechanistic model of solid-state reactions that predicts which phases form, and when, from precursors, ratio, temperature and time, the way a mechanism does in organic chemistry
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: materials makers; builders of autonomous synthesis labs
- state: works at toy scale
- worth: speculative: S3 puts it as the reason realising designed materials "lags behind organic synthesis"
- model: designed
- obstacles: S3: no general mechanistic model; energy-only models fail when competing phases are within about 60 meV/atom, where ion transport decides; the first transport-based model works in one system (Ba-Ti-O) and relies on assumed liquid-like product layers; nucleation, interfaces and amorphous intermediates are not included (S4); a design question (what model class) with heavy computation
- practice: heuristics (Tammann's rule), literature recipes, pairwise thermodynamic reaction networks, trial runs
- math: a reduced reaction-diffusion model on phase diagrams with proven regimes (activation-, kinetics-, thermodynamics-controlled) and conditions for each
- mark: in source
- source: S3

### V: Predicting before any experiment which pairs of precursors react and what they form, so a precursor set can be chosen without the lab learning each pair itself
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: planners of solid-state syntheses
- state: works at toy scale
- worth: speculative: in S1 only 30% of 353 recipes made their target, and in S2 only 10 of 47 YBCO precursor sets worked, so most lab effort goes to failures
- model: fitted
- obstacles: S2: the algorithm gets better only as it collects pairwise reactions, so it cannot yet predict them in advance; S5: only 1,035 pairs for 46 precursors exist, and these are for 1-hour heating; pairwise assumption (reactions proceed two phases at a time) fails with melts or gases; a data and representation problem plus a model-design question
- practice: ARROWS3 learns from failures; literature-trained recipe models succeed more often when the target resembles known materials (S1)
- math: none seen; a proved bound on how pairwise analysis mispredicts when three-phase reactions occur would help
- mark: in source
- source: S2

### V: A rule that says which polymorph (same formula, different structure) will form in solid-state synthesis and how to pick precursors that favour a wanted metastable one
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: makers of metastable battery, catalyst and semiconductor materials
- state: works at toy scale
- worth: speculative: S4 calls it "one of the great unsolved challenges of rational materials design"
- model: designed
- obstacles: S4: the three-variable rule (bulk energy, surface energy, reaction energy) is shown for one compound and assumes homogeneous nucleation under classical nucleation theory; real nucleation is heterogeneous and may pass through amorphous states; surface energies need computation; a design question about how to model nucleation, with experimental checks
- practice: trial and error, low-temperature synthesis for some metastable phases
- math: a nucleation-selectivity criterion with a proved validity range, including interfaces
- mark: in source
- source: S4

### V: A heating-and-regrinding planner for sluggish reactions: it schedules temperatures, hold times and intermittent regrinding to finish reactions that have little driving force left
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: autonomous synthesis labs; ceramics chemists
- state: works at toy scale
- worth: speculative: 11 of 17 failed A-Lab targets were of this type (S1)
- model: designed
- obstacles: S1: heating schedule, multistep heating, intermittent regrinding and wider precursors were outside the active-learning algorithm; manual regrind and reheat made two more targets (success rate from 63% to 67%); the missing piece is a planner model that includes physical processing, a design question; the hardware needs regrinding stations
- practice: manual regrinding by chemists
- math: scheduling guarantees for diffusion-limited reaction progress under a phase-diagram model
- mark: in source
- source: S1

### V: Prediction of loss of a volatile precursor component or of glass formation during heating, so that precursors are chosen to trap the volatile element in the solid and to avoid amorphous traps
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: makers of phosphates, nitrides and halides
- state: stalled
- worth: speculative: S1 names volatility and amorphisation as failure modes for targets that were otherwise predicted stable
- model: designed
- obstacles: S1: ammonium phosphate precursors evaporate above 450 degrees Celsius, but recipes succeed when the phosphate reacts before it leaves; this was "in principle" learnable from pairwise data; amorphous phases as low as 61 meV/atom above the crystal were found for Mo(PO3)5, so glass formation reduces driving force; a model design question, partly experiment
- practice: chemists choose sealed tubes, excess volatile component or other precursors by experience
- math: none seen
- mark: in source
- source: S1

### V: Stability predictions with honest error bars, so a lab knows when a "predicted-stable" target is possibly not stable
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: labs that act on computed stability lists
- state: works at toy scale
- worth: speculative: S1 found 3 of 17 failures were wrong computed stability (LaMnO3 computed 120 meV/atom above the stability line though known), costing three of the 57 targets
- model: fitted
- obstacles: S1: electronic-structure limits (strong Jahn-Teller activity, off-stoichiometry, f electrons) and a pseudopotential choice in the database; mainly physics and method accuracy, with a design question on how to attach reliable uncertainty
- practice: experiment feeds corrections back to the database (S1 notes the A-Lab "provides feedback")
- math: calibrated uncertainty on formation energies across chemistries, with a guaranteed flag rate
- mark: in source
- source: S1

### V: Crystal-structure prediction that models site disorder, so a "new compound" is not just an ordered copy of a known disordered one
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: groups that claim or evaluate new materials, including autonomous labs
- state: stalled
- worth: speculative: the critique summarised in S7 said many claimed new compounds were ordered versions of known disordered phases, which damages trust in autonomous discovery
- model: designed
- obstacles: S7 (search summary only): predictions lacked compositional disorder; the claim was reduced from 41 to 36 in a 2026 correction; this is a design question for the predictor and for the criteria for "new"; the held leaf V-212 covers reading the diffraction pattern, this leaf is the prediction side and the definition of novelty
- practice: expert Rietveld refinement of the experimental pattern
- math: an equivalence relation between ordered and disordered structures (when does a partially ordered model count as the same phase), with a decision procedure
- mark: in source
- source: S7

### V: In-line detection and quantification of amorphous and minor phases in autonomous labs, beyond X-ray diffraction
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: autonomous synthesis labs, which steer by what they detect
- state: works at cost
- worth: speculative: S1 says automated X-ray interpretation may not identify multi-phase mixtures conclusively and calls for added characterisation (electron microscopy, mass spectrometry)
- model: designed
- obstacles: S1: X-ray diffraction sees crystalline majority phases only; amorphous products and minor impurities are invisible to it; instrument integration and physics; weak as a mathematical target
- practice: majority-phase identification guides the A-Lab's next experiment (S1)
- math: none seen
- mark: in source
- source: S1

### V: Given a target zeolite framework, a synthesis recipe (composition, temperature, time, template) from a model that has been shown to extrapolate beyond its data
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: makers of catalysts and separation materials
- state: works at toy scale
- worth: speculative: zeolites serve refining and molecular separations (S6); recipes now come from repeated trials
- model: fitted
- obstacles: S6: "fundamental gaps in understanding" of what controls framework selection; the success shown is one framework (EMT), 5 of 6 predictions, within 174 own experiments; two predictions went beyond the training range, hopeful but small; mostly data and experiment, with a design question in the representation
- practice: experience-guided recipes (lower success in S6)
- math: none seen
- mark: in source
- source: S6

### V: A broad table of how every pair of common precursors reacts at several temperatures, built by autonomous labs, so planning needs few new experiments
- topic: CHEM.synthesis.inorganic-and-solid-state-synthesis
- wants: planners of solid-state syntheses
- state: works at toy scale
- worth: speculative: S2 proposes it as the route to predicting synthesis routes "without requiring additional experiments"
- model: fitted
- obstacles: experiment and coordination at scale (46 precursors give 1,035 pairs; hundreds of precursors give tens of thousands), not a design problem; weak
- practice: the Precursor Genome data set (S5)
- math: none seen
- mark: in source
- source: S5

## Impressions
The most informative page is S1: it lists in numbers why predicted-stable compounds were not made (kinetics 11, volatility 1, amorphisation 1, wrong computed stability 3), and says the fixes for the largest class are outside what its algorithm could do. That makes "planning that includes heating schedule and regrinding" the plain unmet item. S3 and S4 support a theme: solid-state synthesis has no general mechanistic model, and the two partial models (transport and nucleation) each work for one system. A mathematical result seems decisive for a reaction-diffusion model with proven regimes, a nucleation criterion with a validity range, and the ordered/disordered equivalence relation. It would not help for the data leaves (pair tables) or for instrument needs. The controversy over the A-Lab (S7) matters because it marks the cost of unverifiable claims; I could not read the critique itself.

## Not covered
Thin-film and vapour-phase growth; molecular inorganic and cluster synthesis; metal-organic frameworks; hydrothermal and flux growth beyond zeolites; intercalation chemistry; the critique papers themselves (search summary only); the methods and supplementary notes of S1 to S4.
