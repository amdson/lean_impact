# LIFE.biophysics: Biophysics and structural biology (value pass)

## Before reading
This subfield measures and builds the machinery of the cell at atomic scale: structure determination by electron microscopy and crystallography, the design of new proteins and biologic drugs, molecular motors and mechanical parts of cells, and membranes with their channels and pumps. Money lies in biologic drugs and enzymes (design of new proteins), in drug discovery that depends on structures, and in water and chemical separations if membranes with biological selectivity could be built. Stalled or lab-only capabilities I thought of before searching, by topic. Protein design: enzymes as fast as natural ones made from scratch; proteins that switch between designed shapes on a signal; designed assemblies with controlled error. Structure determination: recovering the whole range of shapes of a flexible molecule, not a few snapshots; small proteins and membrane proteins routinely. Molecular motors: man-made motors that do work against a load, not just switch; DNA origami machines that assemble correctly at low cost. Membranes: man-made water channels with the selectivity of aquaporin; designed pumps and transporters.

## Sources
- S1 | De novo enzyme reviews: Korendovych and DeGrado 2014, Linder, Lovelock et al. Nature 2022 | read in full: no (search summaries only; Europe PMC full text returned an error) | designed enzymes trail natural ones; design handled only 3 to 4 catalytic elements (older sources, now superseded by S7) | new leaves: 1
- S2 | Reviews of multistate and allosteric design (nchembio.2503, PMC8860883, 2026 SwitchCraft preprint) | read in full: no (search summaries only; nature.com redirects to a blocked host, PMC8860883 returned an error) | small energy differences between states cannot be captured in design; large hinge motions work | new leaves: 0
- S3 | Cryo-EM sample preparation reviews (whiterose eprints, PMC7567993) | read in full: no (search summaries only) | air-water interface, preferred orientation, small particles have little signal | new leaves: 0
- S4 | Artificial molecular machine perspectives (Chemistry World, RSC d0sc03164j) | read in full: no (search summaries only; superseded by S8) | Brownian motion, heat loss, switches doing no work | new leaves: 0
- S5 | DNA origami reviews PMC9494698 (read as S9), PMC7467825, RSC d4nr04490h | read in full: no (summaries) except S9 | cost, yield, purification | new leaves: 0
- S6 | Chemical Society Reviews 2022 d1cs01061a, npj Clean Water 2018 on artificial water channels | read in full: no (search summaries only) | permeability-selectivity trade-off of polymer membranes; synthetic channels early | new leaves: 0
- S7 | Lauko et al. 2025, Computational design of serine hydrolases, Science (Europe PMC PMC12288761) | read in full: abstract and the whole Discussion read; methods not read | designs reach kcat/KM up to 4.3 thousand per molar per second, against 210 for the previous best design before four rounds of directed evolution; the best is more than four orders below acetylcholinesterase (over 100 million) but within the range seen for natural proteases on activated esters; the authors attribute the remaining gap to catalytic geometry, active-site preorganisation and active-site complexity, which are design questions | new leaves: 0; leaf 1 overturned in part
- S8 | Aprahamian 2020, The Future of Molecular Machines, ACS Central Science (PMC7099591) | read in full: abstract, the pump and information-ratchet case studies, and the closing outlook and conclusions read; early sections skimmed | the author says pumps and motors "need to be coupled with a load" to produce work; needs listed: control of catalysis rates, synchronised motion by intermolecular communication, molecular clocks, out-of-equilibrium assemblies fuelled and controlled by feedback, compartments, self-replication of worn components; he says applications should not be the field's purpose yet and bets the first one is photoswitchable liquid-crystal polymers with 3D printing; mostly a design and systems-chemistry question | new leaves: 2
- S9 | Hu 2021, Self-Assembly of DNA Molecules: Towards DNA Nanorobots for Biomedical Applications, Cyborg and Bionic Systems (PMC9494698) | read in full: yes (short perspective) | the most eminent challenge is controlling stability, cargo loading and release, analyte binding and dynamic switching together, because the fixes for stability (cross-linking, mineralisation) tend to block switching; laboratory synthesis costs over 1000 dollars per nanomole and a human dose is estimated at about 300 nanomoles, over 300,000 dollars, plus pharmaceutical-grade manufacturing rules | new leaves: 1; leaf 7 corrected
- S10 | Perry et al. 2015 (Aquaporin A/S authors), Challenges in Commercializing Biomimetic Membranes, Membranes (PMC4704006) | read in full: abstract, the production section, the seawater cost breakdown and the outlook read; middle sections skimmed | aquaporin protein is not yet a commodity, which is the major challenge in scaling up; membrane protein production is hard to scale; for seawater reverse osmosis about half of operating cost is electricity, about 6 percent membranes, 37 percent labour and chemicals to clean them; the authors report superior flux and rejection already and see entry in niches such as dialysis water and space water; mostly engineering and market barriers | new leaves: 0; leaf 8 corrected
- S11 | Gao et al. 2026, De novo protein design: a transformative frontier in clinical protein applications, J Transl Med (PMC12958671) | read in full: the limitations, challenges, directed-evolution and outlook sections read; the model-survey sections skimmed | deep-learning design models are trained mostly on static structures and "fail to represent" flexibility and functional motion, especially for membrane proteins, complexes and disordered proteins; beta-rich proteins lag because local design rules produce global strain; binders now reach nanomolar to picomolar affinity with little screening; clinical translation depends more on disease biology, pharmacokinetics and immunology | new leaves: 1; leaf 2 supported
- S12 | Zernike3D paper, Nature Communications 2023 (PMC9832421) | read in full: discussion read, methods skimmed | the authors call continuous heterogeneity analysis "a significant breakthrough" now spreading through new software; connecting landscapes to molecular dynamics is future work | new leaves: 0; leaf 4 corrected

Step 1 of this note was written when pages were blocked. Step 2 read S7 to S12 through Europe PMC full text. Europe PMC returned errors for some articles (PMC4182119, PMC8860883), and nature.com and biorxiv.com were not usable (one redirected to a blocked host, one returned a rate-limit refusal), so those were not read.

## Value leaves
### V: Enzymes designed from scratch that match natural catalytic speed for a reaction chosen in advance
- topic: IND-31
- wants: chemical and pharmaceutical makers, green chemistry, plastic recycling
- state: works at toy scale
- worth: speculative: industrial biocatalysis is a market in the tens of billions of dollars; new reactions without natural enzymes would be new products
- model: fitted
- obstacles: OVERTURNED IN PART by S7 (read): the 2025 serine hydrolase designs reach 4.3 thousand per molar per second with atomic-accuracy structures and no directed evolution, against 210 for the earlier best design (which needed four rounds of directed evolution to reach about 3 thousand); this is inside the range of natural proteases on activated esters but more than four orders below the best natural esterase; the authors attribute the gap to catalytic geometry, preorganisation and active-site complexity, so it is a design question; the older claim that design handles only 3 to 4 catalytic elements (S1) is out of date for this case
- practice: directed evolution of weak designs, which an expert team runs for months; large-scale generative design plus neural-network filtering now gives the first working catalysts in low-throughput screens
- math: a transition-state energy model with proved error bound, or a search method that places many catalytic elements with a certificate of feasibility
- mark: in source
- source: S1

### V: Proteins designed to switch between chosen shapes on a signal, including allosteric action inside one domain
- topic: IND-31
- wants: biosensor and therapeutic makers, biologic drug developers (drugs that act only in diseased tissue)
- state: stalled
- worth: speculative: logic-gated biologics would be a drug class; no figure read
- model: fitted
- obstacles: energy gaps between states are too small for current design to capture (S2, summary only); S11 (read in part) adds that deep-learning design models are trained mostly on static structures and cannot represent functional motion; a modelling question; large hinge switches already work
- practice: manual design plus screening of many variants
- math: a design objective for several states with a proved margin on state populations
- mark: in source
- source: S11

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
- state: works at cost
- worth: speculative: most drug targets are flexible and today are seen as a few snapshots
- model: fitted
- obstacles: discrete classes cannot describe continuous motion, and flexible methods handle simple or large motions (S3, S12 summaries); S12 (discussion read) says continuous heterogeneity analysis is now widely seen as a breakthrough with several software tools, so the capability exists without a guarantee; whether freezing changes the distribution of shapes is experiment; the missing piece is a statement of when the recovered landscape is correct
- practice: 3D variability analysis, 3DFlex, Zernike3D and similar methods, checked by eye
- math: identifiability theory: when does a noisy set of projections of a continuous family of shapes determine the family
- mark: in source
- source: S12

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
- obstacles: Aprahamian (S8, read in part) says the pumps and information ratchets built so far need to be coupled to a load before they do work, and lists the missing pieces: control of catalytic rates, synchronised motion through communication, fuelled out-of-equilibrium systems with feedback, compartments, self-replacement of worn parts; Brownian motion and heat loss (S4, summary) are physics, linking components is design
- practice: ad hoc synthesis of one switch at a time; a pump was made in 2015; efficiency above 75 percent reported for a few machines doing work
- math: a design principle (ratchet and energy landscape) that proves directed motion and bounds efficiency at given dissipation
- mark: in source
- source: S8

### V: Molecular machines made from DNA that assemble correctly and cheaply, so they can be produced by the gram
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- wants: drug delivery developers, sensor makers
- state: stalled
- worth: speculative: nanorobotic therapeutics; S9 (read) estimates a human dose at about 300 nanomoles, over 300,000 dollars at laboratory prices, before pharmaceutical-grade manufacture
- model: designed
- obstacles: CORRECTED by S9 (read): the review does not name assembly error as the main problem; it names controlling stability, loading and release, binding and switching together, because stability fixes block switching (a design trade-off), and cost and manufacturing rules (chemistry and process); earlier summaries (S5) name low yield and purification
- practice: trial-and-error folding conditions
- math: sequence and staple-set design with proved yield under competing structures
- mark: in source
- source: S9

### V: Man-made water channels with the selectivity of aquaporin, packed densely and stable at industrial pressure and salt
- topic: LIFE.biophysics.membranes-and-transport
- wants: desalination and water treatment, chemical separation
- state: stalled
- worth: CORRECTED by S10 (read in part): in seawater reverse osmosis about half of operating cost is electricity, about 6 percent is membranes and 37 percent is labour and chemicals for cleaning, so a better membrane saves less than first assumed unless it also resists fouling; the authors see first markets in niches (dialysis water, space water, solute-critical reuse)
- model: designed
- obstacles: S10 (read in part) says the aquaporin protein is not yet a commodity, which it calls the major challenge in scale-up, and that membrane protein production is hard to scale; earlier summaries name low packing density, instability and no inhibitors to close defects (S6); mostly engineering and market barriers, with packing and channel geometry as the design part
- practice: aquaporin-polymer membranes are already sold by one firm for selected applications and report superior flux and rejection (S10, written by that firm's authors)
- math: channel geometry constructions that prove selective transport rates, and packing patterns that avoid defects
- mark: in source
- source: S10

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

### V: Designed beta-sheet proteins (barrels, large sheets) of arbitrary topology that fold to the target
- topic: IND-31
- wants: designers of binders, pores and sensors that need beta structure; membrane pore designers
- state: stalled
- worth: speculative: beta-rich folds are most of the shapes not yet designed; transmembrane pores and many binders need them
- model: fitted
- obstacles: S11 (read) says natural beta sheets use bulges, twists and edge defects, and that with more strands locally reasonable rules produce global backbone strain so the target is not the lowest-energy state and strands swap; a geometry and design question
- practice: all-helical and mixed alpha-beta designs dominate; beta designs are screened in bulk
- math: a theory of how local geometric rules sum into global strain, with a design rule whose total strain is bounded
- mark: in source
- source: S11

### V: Molecular switches and motors in solution that talk to each other and move in step, turning many small motions into a chemical gradient
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- wants: builders of molecular pumps and of materials that do work
- state: works at toy scale
- worth: speculative: S8 says solution machines remain "toys" until their actions are passed on and organised
- model: designed
- obstacles: S8 (read in part) lists synchronised motion through intermolecular communication, molecular clocks and fuelled out-of-equilibrium assemblies with feedback as undone; a systems design question
- practice: single pumps and ratchets studied one at a time
- math: synchronisation and control results for populations of noisy molecular oscillators or ratchets, with a bound on net transport
- mark: in source
- source: S8

### V: DNA nanodevices that are stable in blood and still switch on command, binding and releasing cargo
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- wants: drug delivery developers
- state: stalled
- worth: speculative: S9 calls this the most eminent challenge; cost per human dose is over 300,000 dollars at laboratory prices
- model: designed
- obstacles: S9 (read in full): stabilising chemistry (cross-linking, mineralisation) tends to block dynamic switching; a design trade-off that a model could characterise; cost is chemistry
- practice: trial of stabilisation methods per device
- math: a bound on the trade-off between resistance to degradation and switching speed for a given DNA structure family
- mark: in source
- source: S9

### V: Light-driven shape-changing materials built from molecular switches, with the final shape specified in advance and printed
- topic: LIFE.biophysics.molecular-motors-and-mechanics
- wants: soft robotics, actuators; the author of S8 bets this will be the first real application of molecular machines
- state: works at toy scale
- worth: speculative: the nearest route from molecular switches to a product
- model: designed
- obstacles: S8 says this direction is the most developed in linking scales; remaining work is designing a molecular orientation pattern that gives a prescribed shape change, which is a geometry question
- practice: photoswitchable liquid crystal polymers made into small actuators, patterned by hand
- math: inverse design of an orientation field that morphs a flat sheet into a target surface, with proved existence conditions
- mark: own
- source: S8

## Impressions
Step 2 reading changed the picture in three places: de novo enzymes are no longer stalled (the 2025 serine hydrolases reach thousands per molar per second without directed evolution, and the authors blame design details for the rest), aquaporin membranes are already sold and the seawater cost split shrinks the prize, and DNA robots are limited by a stability-versus-switching trade-off more than assembly error. The decisive mathematical leaves are the ones where the designed model is the target: assembly with a proved error rate (protein and DNA), motor and ratchet principles, channel geometry. Cryo-EM heterogeneity is an identifiability problem, a mathematical question with large value in drug discovery. Protein-design leaves are mostly fitted energy models, so they are weaker for exact results. Physics limits (signal from few atoms, Brownian noise) would not be removed by mathematics.

## Not covered
Pages S7 to S12 were read in part or in full (see Sources); S1 to S6 remain search summaries only. Not read: any open review of multistate protein design (two attempts failed), any review of small-protein cryo-EM limits, and the crystallography phase-problem literature. Not covered: crystallography and the phase problem (largely addressed by structure prediction), muscle and cytoskeleton mechanics, antibody and biologic drug design specifics, membrane-protein folding.
