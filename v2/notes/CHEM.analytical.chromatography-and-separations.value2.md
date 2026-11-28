# CHEM.analytical.chromatography-and-separations: Chromatography and separations (value pass)

## Before reading
Chromatography pushes a mixture through a column packed with particles; each compound sticks to the particles to a different degree and so emerges at a different time, which both measures and purifies it. High-pressure liquid chromatography, gas chromatography, and two-dimensional versions (one column after another with different chemistry) are workhorses of every drug, food, environmental and clinical laboratory, and column chromatography is the main purification step in making protein drugs. What is designed: the choice of column chemistry, solvent programme (the gradient), temperature, flow, column geometry and packing, and for two-dimensional systems the pairing and timing. Today most methods are found by trial and error by a skilled person. Stalled or toy-scale capabilities I thought of before reading: (1) a method developed with no human in the loop for a sample of unknown composition; (2) two-dimensional separations optimised globally; (3) separations that place compounds far apart by design, instead of by luck; (4) retention predicted across mobile phases, columns and instruments; (5) chiral (mirror-image molecule) separations chosen in advance; (6) columns whose packing is computed so that the performance is known; (7) ordered, lithographed beds or obstacle arrays that replace random packing; (8) adsorbents and membranes designed for a named hard separation; (9) matching peaks between runs without a mass spectrometer. Leaf V-575 already holds retention prediction from structure, so I only add what extends it.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9685588/fullTextXML (Bos, Boelrijk, Molenaar and colleagues, Chemometric strategies for fully automated interpretive method development in liquid chromatography, Analytical Chemistry 2022) | read in full: no (read the introduction and the conclusions and outlook; skipped methods and results) | commercial tools (DryLab, ChromSword, LC and GC Simulator) exist but need structure or retention information about every compound; two-dimensional liquid chromatography "still is challenging to use routinely, requiring a large number of parameters to be simultaneously optimized"; peak detection and peak tracking are the weak link: the new algorithm "heavily relies on peak detection and tracking"; they found "15 background correction algorithms developed in the past 10 years ... yet not a single study that offered any meaningful comparison"; Bayesian optimisation reached improvements in 8 to 10 experiments with 4 parameters without peak tracking; the authors say "the algorithm ... [is not] a finished product" and the user still picks column chemistry and flow. A design and data-processing framing | new leaves: 2
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11983366/fullTextXML (In silico high-performance liquid chromatography method development via machine learning, Analytical Chemistry 2025) | read in full: no (read the introduction and the conclusions and perspectives; skipped the model construction) | methods are "commonly developed via trial-and-error experimental campaigns"; for complex samples these are "at high risk of failing" because sample is scarce early on; the ideal is digital HPLC twins; the new method predicts mobile-phase-dependent retention factors of small molecules on one column type from structure alone with mean absolute percentage error under 25 percent, but the step that fixes the solvent-interaction parameters used only 35 solutes of similar size and polarity, and the authors say solutes that differ "are unlikely to allow for accurate prediction" | new leaves: 1
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5814945/fullTextXML (Pirok, Gargano and colleagues, Optimizing separations in online comprehensive two-dimensional liquid chromatography, Journal of Separation Science 2018) | read in full: no (read the introduction in full and the concluding remarks; skipped the middle review of modulation, orthogonality and optimisation) | by the statistical overlap theory of Davis and Giddings, for 1000 components a peak capacity of 1000 separates fully only a sample with no more than 370 peaks, and 95 percent resolved needs a peak capacity of 20,000; two-dimensional liquid chromatography raises capacity, but "the number of parameters is such that finding the overall (global) optimum has become a daunting task"; method development is "one of the major obstacles to the proliferation of LC x LC". Design and optimisation | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10227049/fullTextXML (Retention time prediction for chromatographic enantioseparation by quantile geometry-enhanced graph neural network, Nature Communications 2023) | read in full: no (read the introduction and the discussion; skipped the model and methods) | mirror-image molecules are separated by trying many conditions; the authors built a data set of 25,847 molecules from 644 papers and a model that gives a probability that two enantiomers separate; shortcomings: data from the literature are biased, uncertainty is learned from similar molecules, and "prediction accuracy still needs to be improved when faced with unfamiliar molecules with low similarity". Data and representation | new leaves: 1
- S5 | https://arxiv.org/html/2412.00601 (Sphere packing on a quantum computer for chromatography modeling, 2024) | read in full: no (read the abstract and the introduction; skipped quantum hardware sections) | "current approaches to mechanistic modeling typically abstract the particle-level adsorption kinetics through the use of generic isotherms"; an optimally packed column is modelled as bounded sphere packing and the authors argue classical solution difficulty scales exponentially with size while a quantum computer might solve it in polynomial time. I do not accept the quantum claim from this page: only the simplest case was run on hardware | new leaves: 1
- S6 | https://arxiv.org/abs/1404.1474 and https://arxiv.org/abs/0711.0347 (deterministic lateral displacement) | read in full: no (abstracts only) | an obstacle array separates particles by size continuously; simple models give the critical diameter, but diffusion and size spread cause "systematic deviation" for small particles | new leaves: 1
- S7 | search summary of Sholl and Lively, Seven chemical separations to change the world, Nature 2016 (https://doi.org/10.1038/532435a) | read in full: no (search summary) | thermal separations such as distillation use roughly 10 to 15 percent of world energy; alternatives to heat-driven separation, such as membranes, could improve most separation processes; I do not rank anything by this figure | new leaves: 1

## Value leaves
### V: Method development with no person in the loop, for a sample of unknown composition, including the choice of column and solvent programme
- topic: CHEM.analytical.chromatography-and-separations
- wants: pharmaceutical, environmental and food laboratories; early drug development where sample is scarce
- state: works at toy scale
- worth: speculative: S1 and S2 call method development time-consuming, costly and dependent on highly skilled staff; S2 says trial-and-error campaigns are at high risk of failing when sample is scarce; no sourced figure
- model: fitted
- obstacles: S1: the interpretive algorithm still needs peak detection and tracking, which needs expertise and has no comparative evaluation; the column chemistry and kinetic parameters remain a human choice; Bayesian optimisation avoids tracking but was shown with only four parameters. Design question (formulating a correct objective on unlabelled peaks and a search method), plus data
- practice: DryLab, ChromSword, LC and GC Simulator (S1); design of experiments; Bayesian optimisation of four parameters in 8 to 10 experiments (S1)
- math: a guarantee that the unsupervised objective improves true resolution when peaks are mis-tracked at a stated rate; optimisation with bounds for objectives with unknown peak identity
- mark: in source
- source: S1, S2

### V: Matching the same compound across chromatograms run under different conditions, in a sample of unknown composition and without a mass spectrometer, with a guarantee on the matching
- topic: CHEM.analytical.chromatography-and-separations
- wants: the automated method development above; laboratories without mass spectrometers
- state: works at toy scale
- worth: speculative: S1 treats peak tracking as the part the interpretive method depends on; no sourced figure
- model: fitted
- obstacles: S1: heavy reliance on peak tracking; it needs a mass spectrometer or ultraviolet spectra, and the highly complex mixtures of two-dimensional and ultrahigh-pressure work make manual assignment infeasible. Design question (data association under shifting retention)
- practice: ultraviolet or mass spectra for tracking; manual assignment
- math: a data-association algorithm for monotone but unknown retention shifts with identifiability conditions and an error bound
- mark: in source
- source: S1

### V: Comprehensive two-dimensional liquid chromatography whose many parameters are optimised globally and automatically for a given sample
- topic: CHEM.analytical.chromatography-and-separations
- wants: laboratories analysing complex mixtures (polymers, proteome, natural products, environmental)
- state: works at cost
- worth: speculative: S3 attributes the slow spread of the technique to its method-development burden; the technique itself gives far higher resolving power
- model: fitted
- obstacles: S3: "finding the overall (global) optimum has become a daunting task"; separate second-dimension gradient for every fraction multiplies parameters; the tools exist piecemeal and the S1 authors name 2D as an extension still to be done. Design and optimisation question
- practice: sensible choice of two different retention mechanisms, then manual tuning of the physical parameters (S3)
- math: optimisation under a retention model with provable near-optimal solutions in few experiments, and orthogonality measures that provably predict achievable resolution for a given sample
- mark: in source
- source: S3, S1

### V: Separation of a mixture of a thousand components with a peak capacity near a thousand, by arranging retention so that peaks do not fall on top of each other by chance
- topic: CHEM.analytical.chromatography-and-separations
- wants: proteomics, metabolomics, petroleum and environmental analysis
- state: stalled
- worth: speculative: S3 notes that without design, resolving 95 percent of 1000 components needs a peak capacity of 20,000, twenty times more than the number of components
- model: designed
- obstacles: S3: statistical overlap theory (Davis and Giddings) says randomly placed peaks overlap far below the nominal peak capacity; the authors of S3 say analysts try to "beat statistics by optimizing the chromatographic selectivity" or by mass spectrometry, which has its own limits. Nobody in S3 offers a way to place the retention times of a given mixture by design. Whether retention can be steered per compound depends on chemistry (physics) as well as on a predictive model (design). My own thought is to use retention prediction to choose conditions that spread predicted retention; the gap is a theory of how prediction error limits it
- practice: longer columns, higher pressure, smaller particles (they help speed more than capacity, S3); two-dimensional separation; mass-spectrometric deconvolution
- math: an extension of statistical overlap theory to non-random placement: how fraction resolved depends on prediction error and number of tunable dimensions; optimal arrangements
- mark: own
- source: S3

### V: A digital model of a liquid chromatography system that predicts the whole separation on any column from a few measurements, so validation runs can be skipped
- topic: CHEM.analytical.chromatography-and-separations
- wants: pharmaceutical method developers and regulators of analytical methods
- state: works at toy scale
- worth: speculative: S2 states the aim (digital twins that allow methods to be developed and validated in the computer)
- model: fitted
- obstacles: S2: prediction error about 25 percent in retention factor on one column type; the step that characterises solvent interactions uses only 35 similar solutes and fails for others; training chemistry must resemble the target. Column-to-column and brand-to-brand differences are not treated in the pages (my addition). Mostly data and model design, with physics of retention a hidden input. Extends V-575
- practice: empirical fitting of a few scouting runs; retention models for gradient programmes
- math: a transferable retention model with identifiable column parameters and error bounds across solute classes
- mark: in source
- source: S2

### V: Choosing in advance the column and solvent that will separate a given pair of mirror-image molecules
- topic: CHEM.analytical.chromatography-and-separations
- wants: asymmetric-catalysis and pharmaceutical chemists; drug development (single-mirror-image drugs)
- state: works at toy scale
- worth: speculative: S4 describes the present practice as multiple trials under different conditions; no sourced figure
- model: fitted
- obstacles: S4: scarce, biased literature data; the model's accuracy on unfamiliar molecules is poor; three-dimensional shape is hard to represent. A mechanistic model of chiral recognition at the column surface is absent from the pages (my addition). Data and design
- practice: screening a set of commercial chiral columns and solvents (S4)
- math: none seen directly; a validated physical model of chiral recognition would be the missing object
- mark: in source
- source: S4

### V: Prediction of a packed column's band broadening from its actual particle packing, so column performance is known before it is built or scaled
- topic: CHEM.analytical.chromatography-and-separations
- wants: makers of columns; biopharmaceutical purification process designers
- state: works at toy scale
- worth: speculative: S5 says an optimally packed column is central to separation process performance and that mechanistic models today abstract the particle level
- model: designed
- obstacles: S5: models use generic isotherms and ignore particle-level packing; the packing problem for particles of mixed size is hard to solve exactly. I do not accept S5's claim that a quantum computer is the route: the paper runs only the simplest case on hardware, and real packing is produced by dynamics, not optimisation. Design question (what the packing model should be)
- practice: empirical packing protocols; plate-height measurements per column; ordered micro-fabricated pillar-array beds exist (own knowledge) but at small scale
- math: bounds on dispersion in random packings of polydisperse spheres; designs of ordered beds that provably minimise it
- mark: in source
- source: S5

### V: Continuous separation of nanometre-scale particles (vesicles, viruses, proteins) by designed obstacle arrays, with the sizes and sharpness predicted exactly
- topic: CHEM.analytical.chromatography-and-separations
- wants: makers of vesicle and gene-therapy products; diagnostics
- state: works at toy scale
- worth: speculative: no sourced figure
- model: designed
- obstacles: S6 (abstracts only): size-based separation is predicted well by a simple geometric critical diameter, but diffusion and size spread cause systematic deviations for small particles, which is the physics limit near the nanometre scale; the fabrication of nanometre gaps at scale is my addition. Mixed design and physics
- practice: arrays at micrometre scale for blood cells and larger particles
- math: a transport model with diffusion giving resolution and throughput bounds and an optimal array geometry for a stated size distribution
- mark: in source
- source: S6

### V: An adsorbent or membrane designed to a specification for a named hard separation (for example two gases of nearly the same size), chosen by computation and not by screening
- topic: CHEM.analytical.chromatography-and-separations
- wants: chemical and gas-processing industries; any process now using heat-driven distillation
- state: works at toy scale
- worth: speculative: S7 (search summary only, not read) quotes thermal separations at 10 to 15 percent of world energy and says alternatives could greatly improve most separations; I do not use that figure to rank
- model: fitted
- obstacles: not from a page I read in full. Predicting selective adsorption of a mixture in a flexible, wet framework is hard; stability and manufacture are engineering. Mixed design and experiment
- practice: computational screening of frameworks for single gases, then synthesis (own knowledge)
- math: none seen
- mark: own
- source: S7

### V: Detecting hidden co-elution: a guarantee that a peak holds one compound, from the chromatogram and detector signals alone
- topic: CHEM.analytical.chromatography-and-separations
- wants: purity testing in drug quality control
- state: works at cost
- worth: speculative: no sourced figure
- model: fitted
- obstacles: my own thought, not in the pages read. Spectral purity tests miss compounds of similar spectra and shape; the claim of purity cannot be certified. Design question
- practice: diode-array peak purity indices; mass-spectral checks; orthogonal methods
- math: a test with a stated detection limit for a second component under a noise model, with identifiability conditions
- mark: own
- source: prior

## Impressions
The most useful find is the statistical-overlap result in S3: peak capacity has to be twenty times the number of components to resolve 95 percent of them when peaks fall by chance. That says the real limit of one-dimensional separation is not column quality but the lack of control over where each compound lands, and it frames a design problem (steer retention by computation) that I did not find anyone attacking. The second finding is that the three automation sources (S1, S2, S3) all say the missing piece is the closed loop: tracking peaks, optimising many parameters, and predicting retention beyond a narrow chemical class; each leaves a design object missing, and each source says plainly that its own algorithm is not finished. Mathematics looks decisive for the overlap leaf, for matching peaks, and for global optimisation with guarantees; it would not help adsorbent design (chemistry and stability) or nanometre-scale particle sorting (diffusion and fabrication). One page (S5) made a quantum-computing claim I do not trust. No abandoned programme was found in these pages; the two-dimensional technique is described as slow to spread, not abandoned. The sources are method-development specialists writing about their own area.

## Not covered
Gas chromatography, supercritical-fluid and ion chromatography, capillary electrophoresis, simulated moving bed and continuous multicolumn operation, protein-ligand affinity design (Protein A replacements), solid-phase extraction and sample preparation, and detectors. S3 was read only in its introduction and concluding remarks; the middle sections on orthogonality metrics and modulation were not read.
