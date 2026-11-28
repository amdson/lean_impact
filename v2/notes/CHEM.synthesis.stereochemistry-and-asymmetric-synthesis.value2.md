# CHEM.synthesis.stereochemistry-and-asymmetric-synthesis: Stereochemistry and asymmetric synthesis (value pass)

## Before reading
Many molecules, including most drugs and crop chemicals, come in two mirror-image forms (enantiomers) that act differently in the body, so makers need one form only. There are three ways to get it: build it selectively with a chiral catalyst (asymmetric catalysis), separate a 50:50 mixture (resolution, for example by crystallisation), or convert the unwanted half into the wanted half (deracemisation). Welfare lies in cheaper, cleaner single-form drugs and fine chemicals. The held leaf (V-214, stalled) asks for computer-designed catalysts that work as designed. This pass goes inside it and next to it. From memory before reading: (1) enantioselectivity is set by tiny energy differences (about 1 kcal/mol, or 4 kJ/mol, between two competing routes turns 50:50 into roughly 80:20), which is below the accuracy of standard quantum calculations, so calculation tends to explain after the fact; (2) machine-learning models for selectivity need a lot of data per reaction and are trained on successes; (3) catalyst discovery is still screening of a few hundred ligands per substrate; (4) hard substrate classes of famous reactions (such as Sharpless dihydroxylation, 1980s) have stayed hard for decades; (5) resolution by crystallisation works only for the minority of compounds that form conglomerates (crystals that are pure enantiomer), and nobody can say beforehand which compounds do; (6) deracemisation by driven cycles is known for a few compounds; (7) real-time measurement of enantiomer ratio in a slurry is not standard. Stalled lines recalled: ab initio enantioselectivity prediction, the Virtual Chemist (Moitessier) and Q2MM catalyst-evaluation tools.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11352728/fullTextXML (Pidko, Janssen and Politecnico di Milano authors, Chem. Sci. 2024: machine learning from a high-throughput experiment set on asymmetric rhodium hydrogenation, 3,552 data points, 192 chiral ligands, 5 substrates) | read in full: mostly (introduction, results and discussion on out-of-domain and in-domain modelling, conclusions; methods and descriptor construction skimmed) | authors say finding the right catalyst for a new substrate "remains a very empirical exercise"; their models for reactivity worked modestly, those for enantioselectivity failed (R-squared below 0.2 within one substrate); random numbers as ligand descriptors did as well as costly quantum-chemistry descriptors when the substrate was new; strong-looking fits on small subsets (R-squared up to 0.98 with 25 training points) were shown to be chance | new leaves: 3
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13495154/fullTextXML (J. Cheminformatics 2026, benchmark of molecular representations for asymmetric catalysis on 103 palladium allylic alkylation reactions, 19 more for outside testing) | read in full: partly (abstract, introduction, results on unseen exemplars and conclusions; explainability and splits skimmed) | authors say data in early catalyst development are small; representation matters most when extrapolating to new substrate scaffolds; models extrapolate poorly in the target value itself, so cannot predict "enantioselectivities higher than those seen during training"; best external-test error about 1.6 to 2 kJ/mol | new leaves: 2
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8453751/fullTextXML (Krieger and Pidko, ChemCatChem 2021: how uncertainties in quantum-chemical energies change predicted enantiomeric excess for a manganese transfer-hydrogenation catalyst) | read in full: mostly (introduction, abstract, results summary, conclusion) | authors say "computational elucidation of enantioselectivity still mostly follows synthesis instead of leading it"; "chemical accuracy" (5 kJ/mol) is itself hard to reach, and errors inside it can reverse the predicted excess; steps other than the one that sets handedness can move the predicted excess by up to 25 percentage points; the standard practice of comparing only the two stereo-determining barriers is shown to be a poor shortcut | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12464766/fullTextXML (Illinois group, ACS Cent. Sci. 2025: data-driven prediction for Sharpless asymmetric dihydroxylation, 1,007 literature reactions) | read in full: partly (abstract, introduction, start of methods; model details and conclusion not read) | authors say the reaction has "unexpected cases of lower selectivity"; fixes by Sharpless and Corey were "empirical, hypothesis-driven" and "not necessarily generalizable"; the best general quantum-guided tool (ACE/Q2MM) had error about 1 kcal/mol (R-squared 0.61) on this reaction, "insufficient" for broad trends | new leaves: 1
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13647125/fullTextXML (Hein group, Chem. Sci. 2026: autonomous continuous preferential crystallisation with in-line chiral chromatography) | read in full: mostly (introduction, platform design, long-run results, conclusions) | authors say preferential crystallisation needs conglomerate-forming compounds (long thought 5-10% of racemates, a revised lower bound near 19%), is fragile because the unwanted enantiomer's spontaneous nucleation is "inevitable" over long runs, and lacks a real-time instrument that reports enantiomer ratio; their control loop ran five days, gave about 3 g of both enantiomers (97:3 and 4:96 at best) for one model compound and cannot lift limits set by solid solutions | new leaves: 3
- S6 | Europe PMC abstracts only for PMC11066838 (temperature-cycling deracemisation, Crystal Growth & Design 2024) and PMC12629982 (Nature 2025, enzyme deracemisation of binaphthol atropisomers); a titles-only list of other 2025-26 photochemical deracemisation papers | read in full: no (abstracts and titles only) | the first says higher temperature gives faster deracemisation but lower recovery; the second says P450 enzymes can deracemise binaphthols by bond rotation | new leaves: 1

## Value leaves
### V: A first-principles prediction of a catalyst's enantiomeric excess that carries its uncertainty through the whole catalytic cycle and says when the answer is not reliable
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: catalyst developers who want to choose a ligand on the computer before making it
- state: stalled
- worth: speculative: this is the "long-standing dream of rational design" (S3); today screening of hundreds of ligands per substrate is normal (S1)
- model: designed
- obstacles: S3: quantum-chemical energies carry errors that can reverse the predicted excess even at "chemical accuracy"; the common shortcut (two barriers only) ignores the other steps, which shift the result by up to 25 points; S4: the best general quantum-guided tool reaches about 1 kcal/mol error; the shortcut and the missing uncertainty bookkeeping are design questions, the energy accuracy is physics and computation
- practice: ligand screening in high-throughput experiments (192 chiral ligands in S1)
- math: an uncertainty-propagation theorem for microkinetic models: given error bars on each barrier, a guaranteed interval for excess at each conversion
- mark: in source
- source: S3

### V: A predictor of enantioselectivity for a new substrate from fewer than twenty experiments that refuses to answer when it cannot know, instead of returning chance correlations
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: process chemists at the start of a new reaction, when substrate is scarce
- state: stalled
- worth: speculative: S1 notes substrate is often available "in low quantity" at the start of a drug programme
- model: fitted
- obstacles: S1: within one substrate, models for enantioselectivity failed (R-squared below 0.2); small subsets give R-squared up to 0.98 by chance; descriptors from costly quantum chemistry did not beat random numbers in out-of-domain tests; mostly an experiment and data limit, with a design question in how uncertainty is stated
- practice: chemists screen ligands and read results by eye; Sigman-style transition-state-based models work with very few points for specific reaction classes (S2, citing prior work, not read)
- math: valid statistical inference under model selection (guarantees that a reported fit is not produced by searching over subsets)
- mark: in source
- source: S1

### V: A model that proposes catalysts better than any in its training data (higher enantiomeric excess than ever measured), not only interpolations
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: groups searching for new ligands
- state: stalled
- worth: speculative: finding a catalyst better than all known is the whole purpose of catalyst design
- model: fitted
- obstacles: S2: models "will be unable to predict accurately enantioselectivities higher than those seen during training"; extrapolation in chemical space works better than extrapolation in value; a design question (the representation must have physical structure that supports extrapolation, such as additivity of energy contributions from fragments), plus small data
- practice: chemists include a few high-selectivity examples in early data sets by hand (S2's advice)
- math: extrapolation guarantees for models whose form is fixed by physical structure (energy additivity, linear free-energy relations) with a stated validity domain
- mark: in source
- source: S2

### V: Ligand design for the substrates a famous reaction still handles badly, by rule instead of by trial, shown on the Sharpless dihydroxylation's weak alkene classes
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: chemists who need single-form diols from cis-disubstituted and other poorly handled alkenes
- state: stalled
- worth: speculative: the reaction is a "cornerstone of chemical synthesis" (S4); the weak classes have remained after about four decades
- model: fitted
- obstacles: S4: early improvements were hypothesis-driven and not general; the quadrant mnemonic fails when polarisability drives selectivity; quantum-guided tools reach about 1 kcal/mol error; the 1,007-reaction data set gave machine-learning models with error up to 0.3 kcal/mol for some alkene classes inside their range (the abstract's claim, not checked by me); a design question about what to change in the ligand
- practice: empirical ligand variants (Corey-Zhang, DHQD-IND) for individual classes
- math: none seen
- mark: in source
- source: S4

### V: A prediction from molecular structure, before any experiment, of whether a racemic compound crystallises as pure-enantiomer crystals (a conglomerate), so cheap resolution by crystallisation can be planned
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: makers of chiral building blocks, especially where both mirror-image forms are wanted
- state: stalled
- worth: speculative: S5 quotes a chiral chemicals market of about 77 billion US dollars in 2024, but I do not weigh value by market size; the point is that resolution needs no chiral catalyst, if the right compounds can be found
- model: designed
- obstacles: S5: such compounds were thought to be 5-10% of racemates, with a revised lower bound near 19% after reanalysis of crystal databases; no reliable predictor is named; crystal-structure prediction accuracy for small energy differences is a physics and method problem, with a design question in how to score the competing packings
- practice: crystallise and look; salt or derivative screening
- math: none seen; a certified bound on the energy gap between racemic and conglomerate packings would be the object
- mark: in source
- source: S5

### V: A designed derivative or salt that forces any chiral compound to crystallise as a conglomerate, then is removed afterwards, making crystallisation resolution general
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: makers of chiral intermediates
- state: works at toy scale
- worth: speculative: would widen the share of compounds open to preferential crystallisation from a small minority to most
- model: designed
- obstacles: salt and derivative screening is done by hand and is known to work for some compounds; no design rule; I have not read a source that attempts it as a design problem
- practice: manual screening of salt forms and derivatives
- math: none seen
- mark: own
- source: prior

### V: A self-running resolution plant for any conglomerate, which detects and repairs its own failures over weeks, not days, and knows its yield limit in advance
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: operators of continuous chiral resolution
- state: works at toy scale
- worth: speculative: a five-day run of one compound gave 76% recovery of what could be isolated (S5)
- model: designed
- obstacles: S5: the controller was tuned by hand over the first 1,500 minutes (threshold too close to baseline, temperature ramp too aggressive); non-ideal behaviour (solid solution) caps purity and cannot be lifted by control; the feedback law is a design question, solid-solution limits are physics
- practice: expert-supervised batch protocols (AS3PC) that "remain highly manual" (S5)
- math: a control law with a proved bound on the probability of irreversible failure and on yield loss per recovery cycle
- mark: in source
- source: S5

### V: A real-time instrument that reports the enantiomer ratio of both the liquid and the solid in a slurry, within seconds and without manual sampling
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: anyone running chiral crystallisation or deracemisation at scale
- state: works at cost
- worth: speculative: S5 says the lack of such an instrument is why continuous resolution "remains heavily reliant on periodic manual sampling"
- model: designed
- obstacles: S5: standard in-line tools (particle counters, infrared, Raman) cannot tell enantiomers apart; polarimetry is insensitive and affected by temperature and solvent; the new direct-inject chromatography cycle takes at least 10 minutes and needs a nitrogen supply that ran out mid-run; instrument design and physics, with no theory needed
- practice: chiral HPLC offline; the new in-line chromatography module
- math: none seen
- mark: in source
- source: S5

### V: Deracemisation that converts a 50:50 mixture of almost any chiral compound fully into one enantiomer, with a design rule for catalyst and driving cycle
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: makers of chiral intermediates (theoretical 100% yield, no waste half)
- state: works at toy scale
- worth: speculative: the "other half" of every racemate is currently discarded or recycled
- model: designed
- obstacles: S6 (abstracts only): temperature cycling needs conglomerate formers that racemise in solution, and higher speed costs recovery; enzyme deracemisation works for binaphthols through bond rotation; many separate photochemical systems appear in 2025-26 titles; there is no general principle for which driven cycle suits which compound; design question plus experiment
- practice: case-by-case discovery
- math: stationary-state analysis of driven racemising systems with a proved yield ceiling and speed
- mark: in source
- source: S6

### V: Stereo-aware synthesis planning in which each step comes with a predicted stereochemical outcome and a flag when the planner cannot say
- topic: CHEM.synthesis.stereochemistry-and-asymmetric-synthesis
- wants: planners of routes to molecules with several stereocentres
- state: stalled
- worth: speculative: the URSA benchmark (read for the planning topic) counts stereoselectivity consistency as part of plausibility
- model: fitted
- obstacles: needs the step-level predictors in the leaves above; today route planners track stereo labels but do not predict whether a step would deliver them; design question for the interface
- practice: chemists judge stereo outcomes by experience
- math: none seen
- mark: own
- source: prior

## Impressions
The most informative finding is a plain negative: S1, a large clean data set from a pharmaceutical laboratory, found that learning enantioselectivity for a new substrate did not work, and that random numbers did as well as quantum-chemistry descriptors in the out-of-domain test. This contradicts what I believed (that DFT-derived descriptors help generally), and it conflicts with the other note's descriptor leaf (see CHEM.synthesis.reaction-optimisation; there, one source says DFT features helped, a later study says not). S3 gives the clearest design-flavoured obstacle: the shortcut of comparing two barriers is wrong in a quantified way, and the uncertainty is never carried through. S5 shows the most concrete near-capability in this topic (self-correcting resolution), and the hard limits it cannot cross (solid solution, conglomerate prevalence). Where a mathematical result looks decisive: uncertainty propagation through the whole cycle; honest small-data inference; and a control law with proven failure bounds. It clearly would not help: the energy accuracy of the electronic-structure calculation itself, or data scarcity.

## Not covered
Biocatalytic and enzyme design (directed evolution) for stereocontrol; organocatalysis; chiral materials and spin effects; atroposelective synthesis beyond the one abstract; the machine-learning model details in S4 (conclusion not read); the Virtual Chemist and Q2MM papers themselves (only S4's description).
