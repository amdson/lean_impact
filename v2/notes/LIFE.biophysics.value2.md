# LIFE.biophysics: Biophysics and structural biology (value pass)

## Before reading
This subfield measures and builds the machinery of the cell at atomic scale: structure determination by electron microscopy and crystallography, the design of new proteins and biologic drugs, molecular motors and mechanical parts of cells, and membranes with their channels and pumps. Money lies in biologic drugs and enzymes (design of new proteins), in drug discovery that depends on structures, and in water and chemical separations if membranes with biological selectivity could be built. Stalled or lab-only capabilities I thought of before searching, by topic. Protein design: enzymes as fast as natural ones made from scratch; proteins that switch between designed shapes on a signal; designed assemblies with controlled error. Structure determination: recovering the whole range of shapes of a flexible molecule, not a few snapshots; small proteins and membrane proteins routinely. Molecular motors: man-made motors that do work against a load, not just switch; DNA origami machines that assemble correctly at low cost. Membranes: man-made water channels with the selectivity of aquaporin; designed pumps and transporters.

## Sources
- S1 | De novo enzyme reviews: Korendovych and DeGrado 2014 (PMC4182119), Linder (PMC3962231), Lovelock et al. Nature 2022 (bakerlab.org PDF) (search summaries only) | read in full: no | designed enzymes still trail natural ones; method handles only 3 to 4 catalytic elements; many designs are false positives; small energy differences hard to compute; partly a modelling question | new leaves: 1
- S2 | Reviews of multistate and allosteric design (nchembio.2503, PMC8860883, 2026 SwitchCraft preprint) (search summaries only) | read in full: no | small energy differences between states cannot be captured in design; large hinge motions work, allostery within a domain has not been designed; a design question | new leaves: 1
- S3 | Cryo-EM sample preparation and flexibility reviews (whiterose eprints, PMC7567993, Punjani and Fleet 3DFlex PMC9832421, Nature Methods 2023) (search summaries only) | read in full: no | air-water interface and preferred orientation, small particles have little signal; discrete classes cannot describe continuous motion; unclear whether freezing preserves the real distribution of shapes; part experiment, part computation | new leaves: 2
- S4 | Artificial molecular machine perspectives (PMC7099591, Chemistry World, RSC d0sc03164j) (search summaries only) | read in full: no | Brownian motion; energy lost as heat; switches that do no work against a load; machines in solution are toys unless organised on interfaces or linked into systems; physics partly, linking is design | new leaves: 1
- S5 | DNA origami and DNA nanorobot reviews (PMC9494698, PMC7467825, 2025 RSC d4nr04490h) (search summaries only) | read in full: no | cost of DNA, self-assembly error rate, low yield and purification, stability, GMP manufacture | new leaves: 1
- S6 | Biomimetic membrane and artificial water channel reviews (PMC4704006 commercialising biomimetic membranes, Chemical Society Reviews 2022 d1cs01061a, npj Clean Water 2018) (search summaries only) | read in full: no | protein not a commodity, stability under pressure and salt, low packing density, defect-free membranes needing inhibitors that do not exist, permeability-selectivity trade-off | new leaves: 2

Every page fetch failed (the network blocks pmc.ncbi.nlm.nih.gov, arxiv.org, nature, springer, rsc and others, via both WebFetch and curl). No page was read in full; all source statements come from search summaries.

## Value leaves
### V: Enzymes designed from scratch that match natural catalytic speed for a reaction chosen in advance
- topic: IND-31
- wants: chemical and pharmaceutical makers, green chemistry, plastic recycling
- state: stalled
- worth: speculative: industrial biocatalysis is a market in the tens of billions of dollars; new reactions without natural enzymes would be new products
- model: fitted
- obstacles: reviews (S1) say the design method handles only 3 to 4 catalytic elements and many designs are false positives; energy models are fitted approximations, so partly a modelling question, partly missing mechanism knowledge
- practice: directed evolution of weak designs, which an expert team runs for months
- math: a transition-state energy model with proved error bound, or a search method that places many catalytic elements with a certificate of feasibility
- mark: in source
- source: S1

### V: Proteins designed to switch between chosen shapes on a signal, including allosteric action inside one domain
- topic: IND-31
- wants: biosensor and therapeutic makers, biologic drug developers (drugs that act only in diseased tissue)
- state: stalled
- worth: speculative: logic-gated biologics would be a drug class; no figure read
- model: fitted
- obstacles: energy gaps between states are too small for current design to capture (S2), a modelling question; large hinge switches already work
- practice: manual design plus screening of many variants
- math: a design objective for several states with a proved margin on state populations
- mark: in source
- source: S2

### V: Protein building blocks that self-assemble into large specified structures with a proved low error rate
- topic: IND-31
- wants: vaccine makers (designed particles), materials makers, nanofabrication
- state: works at toy scale
- worth: speculative: the molecular-assembly case at protein scale, programmable nanomaterials
- model: designed
- obstacles: assemblies of a few dozen to a few hundred subunits exist; error-free growth to large sizes is a design question about competing misfolded structures
- practice: screen designs and keep the few that form well
- math: proofs that a tile or subunit set forms the target as the unique stable product, with error rate bounds
- mark: own
- source: prior

### V: Recovering the whole range of shapes of a flexible molecule from cryo-electron microscope images, with a guarantee that the recovered range matches the real one
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- wants: drug discovery teams (moving targets, drug binding), structural biologists
- state: works at toy scale
- worth: speculative: most drug targets are flexible and today are seen as a few snapshots
- model: fitted
- obstacles: discrete classes cannot describe continuous motion, and current flexible methods handle only simple or large motions (S3), a computation question; whether freezing changes the distribution of shapes is experiment
- practice: 3D variability analysis, 3DFlex and similar neural methods, checked by eye
- math: identifiability theory: when does a noisy set of projections of a continuous family of shapes determine the family
- mark: in source
- source: S3

### V: Structures of small proteins and membrane proteins routinely, through designed image-collection and grid strategies
- topic: LIFE.biophysics.structure-determination-by-electron-micr
- wants: drug makers, since most drug targets are small or in membranes
- state: works at cost
- worth: speculative: unlocks targets now outside reach
- model: fitted
- obstacles: little signal from few atoms is physics; preferred orientation and sample damage at the air-water interface are experiment (S3)
- practice: graphene supports, fiducial scaffolds, fast grid-making (10 milliseconds), case-by-case
- math: optimal tilt and collection schedules for missing views, with proved reconstruction error; modest
- mark: in source
- source: S3

### V: Man-made molecular motors that pull, pump or lift against a load and are linked into working systems
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- wants: materials and nanotechnology makers; long term, drug delivery and energy conversion
- state: works at toy scale
- worth: speculative: the 2016 chemistry Nobel prize recognised the machines; no commercial use yet
- model: designed
- obstacles: Brownian motion, energy lost as heat, switches that perform no work, solution-phase machines that cannot pass their action on (S4); thermal noise is physics, linking components is design
- practice: ad hoc synthesis of one switch at a time; a pump was made in 2015; efficiency above 75 percent reported for a few machines doing work
- math: a design principle (ratchet and energy landscape) that proves directed motion and bounds efficiency at given dissipation
- mark: in source
- source: S4

### V: Molecular machines made from DNA that assemble correctly and cheaply, so they can be produced by the gram
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- wants: drug delivery developers, sensor makers
- state: stalled
- worth: speculative: nanorobotic therapeutics, but a 2012 review put one build at about 700 dollars of DNA, and reviews say clinical grade needs scalable purification (S5)
- model: designed
- obstacles: self-assembly error rate, low yield and purification, stability (S5); error rate and yield are a design question, DNA cost is chemistry
- practice: trial-and-error folding conditions
- math: sequence and staple-set design with proved yield under competing structures
- mark: in source
- source: S5

### V: Man-made water channels with the selectivity of aquaporin, packed densely and stable at industrial pressure and salt
- topic: LIFE.biophysics.membranes-and-transport
- wants: desalination and water treatment, chemical separation
- state: stalled
- worth: speculative: desalination uses a major share of its cost in energy; conventional membranes face a permeability-selectivity trade-off (S6)
- model: designed
- obstacles: low packing density, instability under pressure and salt, protein cost, no inhibitors to close defects (S6); packing and channel geometry are design, protein production is engineering
- practice: aquaporin-polymer membranes at pilot stage, one firm commercialising for brackish water
- math: channel geometry constructions that prove selective transport rates, and packing patterns that avoid defects
- mark: in source
- source: S6

### V: Designed pumps and transporters that move a chosen molecule across a membrane, built from scratch
- topic: LIFE.biophysics.membranes-and-transport
- wants: drug delivery, bioreactors, biosensors, synthetic cells
- state: works at toy scale
- worth: speculative: transport is the missing part of programmable cells
- model: fitted
- obstacles: membrane proteins are hard to model and to make; the search found nothing direct, so this is my guess
- practice: modifying natural transporters
- math: none seen
- mark: own
- source: prior

## Impressions
The decisive mathematical leaves are the ones where the designed model is the target: assembly with a proved error rate (protein and DNA), motor and ratchet principles, channel geometry. Cryo-EM heterogeneity is an identifiability problem, a mathematical question with large value in drug discovery. Protein-design leaves are mostly fitted energy models, so they are weaker for exact results. Physics limits (signal from few atoms, Brownian noise) would not be removed by mathematics.

## Not covered
No page read in full. Eight searches, summaries only. Not covered: crystallography and the phase problem (largely addressed by structure prediction), muscle and cytoskeleton mechanics, antibody and biologic drug design specifics, membrane-protein folding.
