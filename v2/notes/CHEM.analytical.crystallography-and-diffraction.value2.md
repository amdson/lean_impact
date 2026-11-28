# CHEM.analytical.crystallography-and-diffraction: Crystallography and diffraction (value pass)

## Before reading
Diffraction shines X-rays, electrons or neutrons through a crystal (or powder) and records where the waves emerge; the pattern is the Fourier transform of the atoms' arrangement, but only its strength is recorded and not its phase, so a structure has to be inferred. What is designed: the algorithms that solve and refine structures, the way patterns are indexed and merged, the energy models that predict which crystals can form, and the beamline and sampling schemes. The welfare lies in drug development (the crystal form of a drug decides how it dissolves and whether it can be made), in materials, in protein structure for medicine, and in catalysts and batteries made of powders and nanoparticles that cannot be grown as large crystals. Two leaves are already held: V-571 (provably convergent phase retrieval) and V-572 (single molecule imaging with X-ray pulses), which I do not repeat. Stalled or toy-scale capabilities I thought of before reading: (1) predicting from the molecule alone every crystal form it can ever take; (2) solving a structure from a powder pattern of nanocrystals or of large unit cells; (3) phasing a protein crystal at ordinary resolution with no prior model; (4) solving and refining from electron diffraction, where electrons scatter many times; (5) measuring the electron density of bonds and hydrogen positions; (6) indexing every pattern of a serial femtosecond experiment, including sparse ones; (7) finding the structure of a disordered material from total scattering with a unique answer; (8) refinement that finds the best fit, not a local one. I believed that multiple scattering of electrons made quantitative electron diffraction an open problem; a page contradicted that.

## Sources
- S1 | https://arxiv.org/html/2406.10796 (Guo, Saidi, Terban, Valsecchi, Billinge and Lipson, Ab initio structure solutions from nanocrystalline powder diffraction data via diffusion models, 2024) | read in full: no (read the abstract, the introduction, the discussion and the limitations; skipped the model and training sections) | "a major challenge in materials science is the determination of the structure of nanometer sized objects"; in powder patterns peaks overlap and in nanocrystals they broaden, so "it is rarely possible to solve the structure ab initio"; the diffusion model solved the structure about four times in five with an average post-refinement error of 7 percent on test cases, with limits: the chemical formula must be known, structures have at most 20 atoms in the cell, and the failures are not yet understood; the authors say Rietveld refinement is not tuned to correct the generated errors. Data and information question (peak overlap), partly physics | new leaves: 2
- S2 | https://arxiv.org/html/2602.08935 (Colmey, Doherty, Malik and Midgley, The role of absorption in three-dimensional electron diffraction dynamical structure refinement, 2026) | read in full: no (read the abstract, the introduction and the conclusion; skipped the derivation and simulation sections) | electron diffraction has become "an established tool" for nanocrystals, and dynamical refinement (multiple scattering built in) has "enabled a continuing series of breakthroughs, including hydrogen localization, multipolar refinements and ionisation-state analysis"; inelastic scattering "has generally been neglected"; leaving it out gives a systematic error growing about linearly with crystal thickness, worst near zone axes, and explains "a longstanding observation" of high residuals there; the effect is small for light elements, and for lead bromide perovskite the fit improved from 6.4 to 5.3 percent; temperature effects and the effect on bonding charge density "remain unclear". Contradicts my belief: refinement against electron diffraction is working, and the remaining question is the precision of the forward model | new leaves: 2
- S3 | https://arxiv.org/html/2605.28905 (Midgley and colleagues, DFT accuracy on crystal structure prediction with machine learning interatomic potentials, 2026) | read in full: no (read the abstract, the introduction and the conclusion; skipped methods and per-compound results) | crystal structure prediction (CSP) works by generating "often in the millions" of candidate packings, pre-ranking them cheaply, then ranking about 1000 with dispersion-corrected density functional theory, which "has consistently dominated the seven CSP blind tests"; DFT is slow ("hours" per structure, "days" for free energies); the latest blind test included learned potentials for the first time and they "showed subpar performance relative to DFT"; the new potential reaches DFT-level accuracy on 19 and 28 compounds, ordering of polymorphs across temperature "was not always correct"; polymorphism risk is "late-appearing forms" in manufacture or storage | new leaves: 1
- S4 | https://arxiv.org/html/2511.22875 (Robust indexing for challenging serial X-ray diffraction patterns, 2025) | read in full: no (read the abstract, the lattice-decoding part of the method and the conclusion; skipped the experiments) | each of thousands of diffraction patterns from randomly oriented crystals must be indexed (orientation recovered) "from a small set of measured reflections"; patterns "can contain only a small number of reliable peaks, are contaminated by background and spuriously detected reflections, or arise from crystals with highly skewed unit cells", making indexing "unstable precisely in the small-N regime"; the proposed method beats two established indexers with the largest gain for sparse patterns but "is slower"; the unit cell must be known; the paper proves a success region for nearest-plane lattice decoding in a reduced basis | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Direct_methods_(crystallography) | read in full: yes (the main text, which is short) | direct methods are "the preferred method for phasing crystals of small molecules having up to 1000 atoms in the asymmetric unit"; "however, they are generally not feasible by themselves for larger molecules such as proteins" | new leaves: 1
- S6 | search summary of a web search that surfaced Hendrickson's IUCrJ perspective, Cerny's 2017 review of powder structure solution and Palatinus's slides on electron diffraction | read in full: no (search summary) | direct methods were inadequate for typical macromolecules; powder solution "far from being routine" after 20 years; strong dynamical effects make electron-data solution "possible but very cumbersome" | new leaves: 0

## Value leaves
### V: From the molecule alone, every crystal form it can take at a given temperature, with their stability order known and no form missed
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: drug developers and regulators; makers of pigments, explosives and organic electronics
- state: works at cost
- worth: speculative: S3 states that late-appearing forms in manufacture or storage "alter product performance" and create regulatory problems; no figure in the page
- model: fitted
- obstacles: S3: ranking by dispersion-corrected DFT is the accepted standard and costs hours to days per structure; learned potentials were weaker in the latest blind test and now match DFT on 47 compounds; the temperature ordering of forms "was not always correct". The generation stage samples candidates at random and gives no guarantee that the true form is among them. Ranking accuracy is physics and energy modelling; completeness of the search is a design question
- practice: generate millions, pre-rank, DFT-rank about 1000, rerank by free energy (S3); experimental screening that "may not capture all relevant forms"
- math: a complete search with a certificate: a bound that every packing below a stated energy has been found, using lattice symmetry and the geometry of molecular packing
- mark: in source
- source: S3

### V: Structure solution from a powder pattern of nanocrystals or of a large unit cell, with the formula unknown
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: catalyst, battery and pharmaceutical powder chemists; nanomaterials makers
- state: works at toy scale
- worth: speculative: S1 calls this a major challenge in materials science; most functional materials do not come as single crystals; no figure
- model: fitted
- obstacles: S1: peak overlap and size broadening destroy information; the new generative method solves about four in five test cases, but only for cells of at most 20 atoms and with a known formula, and failures are not understood. Part is physics and information (how much a broadened pattern really determines), part is algorithm design. Distinct from V-571 (phase retrieval from a single crystal's intensities)
- practice: indexing then direct methods or global search for simple powder structures; Rietveld refinement of a proposed model; for nanocrystals, pair distribution function modelling
- math: an identifiability theorem: how many structures are consistent with a size-broadened powder pattern of given resolution, and under what conditions the answer is unique
- mark: in source
- source: S1

### V: Phasing a protein crystal at ordinary resolution with no prior model and no heavy-atom derivative
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: structural biologists working on proteins with no known relatives
- state: abandoned
- worth: speculative: no sourced figure
- model: designed
- obstacles: S5: direct methods work for up to about 1000 atoms but "are generally not feasible by themselves for larger molecules such as proteins"; the search summary S6 adds that mathematical direct methods were found inadequate for typical macromolecules and were used for heavy-atom substructures. The programme did not stop for lack of cost but because the statistics of phases degrade at moderate resolution (information, physics-adjacent) and because other routes (heavy atoms, molecular replacement, and, from my knowledge, predicted models supplying starting phases) moved the field on. Contradicts a belief that the phase problem still gates protein structures: in practice it is bypassed. Weak leaf for that reason
- practice: heavy-atom or selenium phasing, molecular replacement with a known or predicted model, then refinement
- math: a phase-retrieval algorithm for the unusual case of a protein with a novel fold and no phasing model, using positivity, solvent flatness and non-crystallographic symmetry, with a stated resolution at which it succeeds
- mark: in source
- source: S5, S6

### V: Electron density of bonds and positions of hydrogen atoms from electron diffraction of tiny crystals, with a forward model accurate enough to trust them
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: pharmaceutical and materials chemists with crystals too small for X-rays
- state: works at toy scale
- worth: speculative: electron diffraction already reaches nanocrystals inaccessible to X-ray work (S2); hydrogen positions and bonding charge are what X-rays resolve poorly; no figure
- model: designed
- obstacles: S2: dynamical refinement already delivers hydrogen localisation and charge-state analysis, but inelastic scattering is usually neglected, the error grows with thickness and near zone axes, temperature effects are expected to matter and the effect on bonding charge density "remains unclear". The remaining gap is the fidelity of the forward model, a design and physics question. Contradicts my earlier belief that multiple scattering was the barrier
- practice: dynamical refinement in software such as JANA2020 (S2); thin crystals chosen by hand; discarding bad orientations
- math: a forward model with bounded error for inelastic scattering, giving a proved error budget on refined atomic positions and charges as a function of thickness and composition
- mark: in source
- source: S2

### V: Indexing every diffraction pattern of a serial experiment, including patterns with only a few reflections, with a proved condition for success
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: X-ray free-electron laser users, time-resolved structure studies
- state: works at cost
- worth: speculative: beam time is scarce and patterns that cannot be indexed are thrown away; no sourced figure
- model: designed
- obstacles: S4: indexing is "unstable precisely in the small-N regime", with spurious peaks and skewed cells; the new algorithm raises the rate on three protein data sets, but it is slower than rivals and assumes a known unit cell. The reduction to lattice decoding is a design choice and the paper proves a success region in a reduced basis. Design question
- practice: established indexers (XGANDALF, TORO, per S4); discarding sparse patterns
- math: a success guarantee for orientation recovery from very few peaks, with unknown unit cell, spurious peaks and symmetry ambiguity (an indexing algorithm with provable noise tolerance)
- mark: in source
- source: S4

### V: Structure of a disordered or nanostructured material from total scattering with a certified list of all structures consistent with the data
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: researchers on glasses, battery materials, catalysts and nanoparticles
- state: works at toy scale
- worth: speculative: no sourced figure
- model: fitted
- obstacles: S1 names this the "nanostructure problem" and says solving it ab initio is rarely possible; it gives no theory of non-uniqueness. Pair distribution data can be matched by many structures; classically different structures can give identical pair distances (homometric structures, my knowledge). Information question
- practice: reverse Monte Carlo and fitting of trial models; generative solvers for small clusters (S1)
- math: a theory of which structural features are determined by a pair distribution function of given range and resolution, with an enumeration of the equivalence classes
- mark: in source
- source: S1

### V: Structure refinement that finds the globally best-fitting model, with a certificate, instead of the nearest local minimum
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: anyone refining structures from electron, X-ray or neutron data
- state: works at cost
- worth: speculative: no sourced figure
- model: designed
- obstacles: S2 describes refinement as an iterative adjustment until convergence; whether it converged to the best model is not examined. S1 notes that Rietveld refinement is not tuned to correct errors in a proposed model. My own thought: guarantees of global optimality are absent. Design question
- practice: refinement from a good starting model, restraints, expert checks
- math: global optimisation with bounds for structure-factor fitting problems, or certified basins of convergence
- mark: own
- source: S1, S2

### V: Automatic determination of a magnetic structure from neutron diffraction, returning every arrangement of atomic moments consistent with the data
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: researchers on magnets, superconductors and quantum materials
- state: works at cost
- worth: speculative: no sourced figure
- model: designed
- obstacles: not from a page read; my own knowledge. Several arrangements of moments produce the same powder pattern, and the search over symmetry-allowed arrangements is done by hand with software support. Information question and algorithm design
- practice: symmetry analysis plus manual fitting
- math: a classification of symmetry-allowed moment configurations and which are distinguishable by powder data
- mark: own
- source: prior

### V: Choosing in advance the conditions that make a given protein form crystals that diffract well
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: structural biologists and drug-discovery groups
- state: works at cost
- worth: speculative: no sourced figure
- model: fitted
- obstacles: not from a page read. Crystallisation is empirical screening; the obstacle is mostly experiments and chemistry, not a design model. Recorded as a weak leaf, and not a target for mathematics
- practice: robotic screening of hundreds of conditions
- math: none seen
- mark: own
- source: prior

## Impressions
Three contradictions of my beliefs shaped the note. Dynamical electron diffraction refinement works and is advancing (S2). Direct methods were not so much stalled as bypassed for proteins (S5, S6). And generative models now solve nanocrystal powder structures where the 20-year effort was called "far from routine" (S1, S6). The leaves with the clearest design obstacle are the proof-of-success indexing (S4) and the complete search for crystal forms (S3), where the existing methods have no certificate. The strongest mathematical gap I see is non-uniqueness: how much a broadened powder pattern or a pair distribution function actually determines (S1). Mathematics would not help the protein crystallisation leaf (experiments) or the inelastic-scattering fidelity in S2, which is physics. I found no source that documents a programme abandoned for design reasons in this topic. The sources are two machine-learning papers, one electron-microscopy paper, one algorithm paper and a very short encyclopedia stub, so the picture is heavily tilted toward computation.

## Not covered
Neutron and magnetic scattering beyond one leaf, small-angle scattering, ptychography and coherent imaging (V-571 and V-572 already hold the main leaves), diffraction at high pressure, time-resolved crystallography, and beamline design. I did not read the macromolecular phasing perspectives that the search surfaced because they are on a publisher site that does not open.
