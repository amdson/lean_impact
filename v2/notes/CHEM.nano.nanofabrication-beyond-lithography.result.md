# CHEM.nano.nanofabrication-beyond-lithography: Nanofabrication beyond lithography (result pass)

## Before reading
Nanofabrication beyond ordinary projection lithography covers writing and copying methods that do not rely on a single mask exposure at the diffraction limit: two-photon direct laser writing, directed self-assembly of block copolymers, nanoimprint (stamping), multiple patterning (splitting a layout across several masks), area-selective deposition, and the computational methods (inverse lithography, layout decomposition) that surround them. The mathematics that lives here is: (1) throughput and energy limits of writing a very large number of small features; (2) combinatorial design problems (colouring a conflict graph with a limited number of masks); (3) geometric and variational definitions of what a manufacturable pattern is; (4) probability of failure of a feature when the exposing dose is a small random number of photons. I already hold three leaves on defect-tolerant layouts and crossbars (T-M01, RP-382, RP-383) and one on directed self-assembly with a guarantee (RP-410 in CHEM.soft). From memory I expected: layout decomposition as graph colouring, shot-noise failure of EUV (extreme ultraviolet) features, inverse lithography as a non-convex inverse problem, and an energy-per-feature limit for parallel writing. I was unsure whether anything had been proved about nanoimprint.

## Sources
- S1 | https://arxiv.org/pdf/2611.29010 (Stavrou, Loukakos, Gray, Farsari, "Parallel two-photon lithography: from optical nonlinearities to energy limits, dose control and throughput benchmarks", review, Nov 2026) | read in full: no (abstract, section 1 introduction to the throughput limit, sections 13 outlook and open questions and 14 conclusions, and the lines on energy per voxel; about 3,200 of 20,000 words; the derivation in section 2 and the survey of parallel methods were not read) | energy and throughput limits of parallel direct writing, open questions | new leaves: 5
- S2 | https://arxiv.org/pdf/2610.22214 (Feng, Zhou, Wang, Xu, Geng, Deng, Xu, Xiong, "GNN-guided local refinement for efficient layout decomposition with DSA-MP", ICCAD 2026) | read in full: no (abstract, introduction, conclusion; about 1,800 of 6,900 words; methods and experiments not read) | layout decomposition when block copolymer self-assembly is combined with multiple patterning | new leaves: 2
- S3 | https://arxiv.org/pdf/2611.32742 (Bellaard, Smets, van der Leek, Onose, Duits, "A morphological approach to inverse lithography", 24 Nov 2026) | read in full: no (abstract, introduction, section 2 definitions, statements of Propositions and Theorems 1 and 2, conclusion; about 2,300 of 5,000 words; the proofs and experiments were not read) | what a manufacturable mask is, and a differentiable test for it | new leaves: 3
- S4 | https://en.wikipedia.org/wiki/Extreme_ultraviolet_lithography | read in full: no (the section on stochastic issues, the tables of energy and throughput, the summary table, sections on pellicles and SMO; about 2,000 of 20,000 words) | shot noise and stochastic printing failure, energy cost per wafer | new leaves: 3
- S5 | memory, no page (graph colouring complexity of multiple patterning; area-selective deposition) | read in full: no | | new leaves: 3

## Result leaves
### R: Throughput ceiling of parallel two-photon writing is set by energy per voxel: every voxel must receive enough absorbed energy to exceed the curing threshold, so the voxel rate is at most (optical power times efficiency) divided by (energy per voxel); in a model built from the measured nonlinear absorption coefficients of the resist, the energy per voxel depends on the order n of the absorption and, when a voxel is built from M pulses, scales as M to the power (1 minus 1 over n) relative to single-pulse writing; serial writing time grows with the cube of the part's size at fixed voxel size and density; published systems reach 10 to the 8 voxels per second with scanned focus arrays and 1.7 times 10 to the 9 with grayscale projection, and a single shaped pulse printing a whole architecture is estimated (by other authors) at 10 to the 20 to 10 to the 21.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: partial
- detail: S1 abstract, introduction, outlook. The framework is a model fitted to measured coefficients with costs for non-uniform foci, coherent crosstalk, side lobes and weaker axial confinement; the exponent statement is read from a figure caption. Rates differ about twentyfold with the definition of a voxel. Not a theorem with a lower bound over all resists.
- type: energy-per-feature bound for parallel writing
- used: used for benchmarking; not used as a proved guarantee
- mark: in source
- source: S1

### R: Open: dose prediction for an arbitrary part. The dose for every voxel of an arbitrary 3D part must be predicted accounting for proximity effects (neighbouring foci exposed together), non-uniformity across the field, heating, and radical diffusion and oxygen quenching in the resist; per-spot dose control exists in projection, metalens arrays and holography, but a predictive model that closes the loop with in situ measurement and transfers between resists, objectives and geometries is missing.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: open
- detail: S1 section 13. A result would be a forward model with a bound on its error and a proof that the dose-correction loop converges.
- type: model-based control with convergence guarantee
- used: not used
- mark: in source
- source: S1

### R: Open: resolution at speed. Peripheral photoinhibition narrowed lines to about 20 nm at about 10 to the 7 voxels per second with ten channels and co-confinement chemistry reached 30 nm critical dimensions; whether this scales to thousands of foci without losing sensitivity, and whether features in truly three-dimensional parallel exposure (several depths at once, with out-of-plane overlap growing with focus density) can be written with predictable thresholds, is open.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: open
- detail: S1 section 13, "resolution at speed" and "truly 3D parallelism".
- type: scaling of a trade-off
- used: not used
- mark: in source
- source: S1

### R: Open: compilation of a computer-aided design into dose-corrected patterns for thousands of foci fast enough to keep the laser busy. A printer at 10 to the 9 voxels per second needs data at a comparable rate; pattern streaming, hologram computation and compression are being developed, and the authors say that converting CAD models into dose-corrected patterns for thousands of foci at that speed remains an open problem.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: open
- detail: S1 section 13. The algorithmic content is a streaming computation with proved time and dose-error bounds.
- type: compilation problem with real-time bound
- used: not used
- mark: in source
- source: S1

### R: Open: inverse design of three-dimensional light fields for two-photon resists. In one-photon lithography inverse-designed masks already project prescribed 3D intensity distributions through thick resist; for two-photon resists, which have sharp thresholds, no method produces computed fields so that a whole building block is written in one exposure.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: open
- detail: S1 section 13, "designed light fields". Shaped beams (tubes, rings, cages) exist only in established families.
- type: inverse problem with thresholded response
- used: not used
- mark: in source
- source: S1

### R: Layout decomposition for directed self-assembly combined with multiple patterning (DSA-MP) is NP-hard: for contact and via holes, one must assign each via to a mask and also decide which conflicting vias to group so that they can share one self-assembled template; the density of conflicts relative to vias has grown from about 1 to 2 in earlier nodes to 2 to 1 or 3 to 1 at 7 nm and 5 nm, exact integer-programming solves take over 20 hours (72,000 seconds), and a trained graph-network method that reassigns only a predicted subset of vias gives about 45 times speed-up with 0.1 percent higher cost on 7 nm synthetic benchmarks.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: partial
- detail: S2 (introduction and contributions). The hardness is cited from earlier work; the method is heuristic with no guarantee. Missing: an approximation ratio or a fixed-parameter algorithm (for example in the treewidth of the conflict graph), and a proof that the new conflict model with edge-to-edge template spacing is the right one.
- type: NP-hardness plus heuristic
- used: used in design-automation research
- mark: in source
- source: S2

### R: Multiple patterning as graph colouring: assigning features of a layout to k masks so that features closer than the minimum spacing get different masks is colouring the conflict graph with k colours; for k equal 2 it is possible exactly when the conflict graph has no odd cycle (checkable in linear time), for k equal 3 the decision is NP-complete in general (it remains NP-complete for the unit-disk-type graphs that arise from geometric spacing rules), and for planar conflict graphs four masks always suffice by the four-colour theorem but the conflict graphs of real layouts need not be planar.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: proven
- detail: from memory (S5, no page read for the colouring facts); S2 cites triple patterning layout decomposition as a hard problem (Yu, Yuan, Ding, Pan 2015). I did not verify the unit-disk and planar remarks against a source.
- type: complexity classification for a manufacturing rule
- used: used in layout decomposition tools
- mark: own
- source: S5

### R: Manufacturable masks defined: a mask is manufacturable if it is binary, its exposed regions have a minimum width set by the writing beam, and its unexposed gaps have a minimum width (thin gaps are lost to small beam misplacement); formally a set X in the plane is (r0, r1)-regular if X is a union of closed discs of radius r0 (r0-open) and its complement is a union of closed discs of radius r1; every set that is R-open is r-open for r at most R; for a mask encoded as a function u with values in [0,1], a "dyamorph" is one whose feature region is r1-open and gap region is r0-open with a bounded boundary curvature.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: proven
- detail: Bellaard, Smets, van der Leek, Onose and Duits 2026 (S3 section 2, Lemma 1 and Proposition 1). Mathematical morphology (Serra) supplies the definitions.
- type: definition and structural lemma
- used: not yet used outside the paper; the aim is mask-writing tools
- mark: in source
- source: S3

### R: Characterisation by a subdifferentiable score: the dyamorph score of a mask function (a morphological measure of how far the mask is from being regular) is zero for every dyamorph (Theorem 1), and conversely any continuous mask function with score zero is a dyamorph for radii above one half (Theorem 2), so the score can serve as a regulariser in gradient-based inverse lithography that returns manufacturable masks with print quality close to unconstrained (but unmanufacturable) masks on the ICCAD-13 benchmark.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: proven
- detail: S3 abstract, theorem statements and conclusion (proofs not read). The equivalence is a clean verifiable statement about open and closed morphological operators; the empirical claim concerns one benchmark.
- type: equivalence of a constraint and a differentiable penalty
- used: not used outside the paper
- mark: in source
- source: S3

### R: Open: printability under manufacturability. For which target patterns does an (r0, r1)-regular mask exist whose print, under the optical model, matches the target within a stated tolerance and process variation, and is the nonconvex inverse lithography problem with the regularity constraint solvable to global optimality or approximable with a bound? The paper's algorithm is a local method.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: open
- detail: formulation mine from S3, which claims only competitive nominal fidelity and process-variation band. A characterisation of printable targets in terms of the optical system's transfer function and the radii is not stated.
- type: realizability and approximation of a nonconvex inverse problem
- used: not used
- mark: own
- source: S3

### R: Stochastic failure of extreme ultraviolet features: because the number of photons absorbed in a feature is a random (Poisson) count, a few percent dose variation at three standard deviations is unavoidable, the probability of a missing contact or bridging line rises exponentially as feature size falls and also rises as spacing between features grows, yield needs failure rates below one in 10 to the 12 to be detected, stochastic defect density exceeded 1 per square centimetre at 36 nm pitch and an ASML test showed a floor above 0.25 per square centimetre for 32 nm pitch contact holes (2024); raising dose reduces shot noise but increases secondary-electron blur, outgassing, resist loss and cost, so a narrow window of acceptable dose remains between a low-dose and a high-dose cliff.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: partial
- detail: S4 (the section on stochastic issues, citing papers, so a secondary source); the physics is a Poisson shot-noise argument plus electron-blur statistics, not a closed theorem. Energy cost on the same page: 9.64 kilowatt-hours per wafer pass for EUV against 0.45 for 193 nm immersion, and 136 against 296 wafers per hour.
- type: stochastic failure rate versus dose and feature size
- used: used in lithography roadmaps
- mark: in source
- source: S4

### R: Open: a stochastic printing limit as a theorem. For a threshold exposure model with Poisson photon arrival, absorption in a film of given thickness, secondary-electron blur with a stated kernel and a feature of given size, derive the smallest feature pitch printable at failure probability below 10 to the minus 12 per feature as a function of photon energy and resist absorption, with the optimal dose; and show how the limit changes with a thicker film or with a different readout (for example etch with lateral selectivity).
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: open
- detail: my formulation from S4's list of mechanisms (shot noise, blur, resist thinning); the page quantifies each separately but no combined bound is given.
- type: failure-probability bound under multiple noise sources
- used: not used
- mark: own
- source: S4

### R: Open: source-mask optimisation that is robust over all pitches. For features near 20 nm and below, optimising the illumination and mask for one pitch gives varying performance for other pitches; standard pupil shapes are insufficient; parts of the pupil (often over half) must be excluded asymmetrically, with the excluded part depending on the pattern; no method with a guarantee over a stated family of layouts exists.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: open
- detail: S4 (section on source-mask optimisation). Formulation as a minimax problem is mine.
- type: robust optimisation over a pattern family
- used: not used
- mark: in source
- source: S4

### R: Selectivity window of area-selective deposition: if on the non-growth area each deposition cycle has a small probability q per unit area of nucleating a stray island, the number of cycles before the first stray island on an area A is geometric with mean 1 over (q times A), so the selective thickness falls as the patterned area grows; interleaving etch-back steps ("supercycles") restores selectivity, and the optimal schedule of deposition and correction steps for a given area, nucleation law and etch loss has no proved bound.
- topic: CHEM.nano.nanofabrication-beyond-lithography
- status: open
- detail: from memory of the area-selective deposition literature (a 2026 arXiv paper on inhibitor coverage by machine learning, arXiv 2610.22911, was seen by title only); the geometric-waiting statement is elementary and the optimal schedule question is my formulation.
- type: reliability of sequential selective steps with correction
- used: not used
- mark: own
- source: S5

## Link hints
- Throughput ceiling of parallel writing with V-043: many-probe parallel writing with a throughput guarantee, via the energy-per-voxel bound.
- Dose prediction with V-043: error compensation and scheduling for parallel probes.
- Compilation of CAD to dose-corrected patterns with V-194: compile a layout into a fabrication sequence verified in simulation.
- Layout decomposition (DSA-MP) with V-048: guide pattern design for provably defect-free block-copolymer lines and holes.
- Layout decomposition with V-032: DSA defect rate low enough for chip patterning, through decomposition of the pattern.
- Manufacturable-mask theorems with V-190: nanoimprint templates with mask-writing constraints and low defect rates.
- Manufacturable-mask theorems with V-139: photonic layout robust to fabrication variation.
- Manufacturable-mask theorems with V-022: metamaterial designs with a proved performance floor over fabrication errors.
- Stochastic printing limit with V-190: defect rates in stamping versus exposure.
- Stochastic printing limit with V-009: patterns below lithography reach need a failure-rate limit to compare against tile assembly.
- Resolution at speed (3D parallelism) with V-342: three-dimensional photonic crystals made at wafer scale.
- Selectivity window with V-189: pathway-designed large devices from sequential selective steps.

## Impressions
The cleanest checkable statements are in design automation: the colouring classification of multiple patterning and the morphological definition and score equivalence (Theorems 1 and 2 in S3). The most transferable concept is "what the manufacturing process can write" turned into an exact mathematical class of sets, which could be used to prove that a design can be made. The throughput statements are exact bookkeeping of energy and not theorems about all methods. The nanoimprint case is the weakest: I found no page with a proved statement. All pages concern the established lithography ecosystem, so "beyond lithography" is thin; an honest reading is that the theory of truly non-lithographic nanofabrication (stamping, self-assembly with templates) remains thin.

## Not covered
Nanoimprint (resist filling, overlay and defectivity theory, template replication), block-copolymer physics beyond the layout problem (held in CHEM.soft), focused ion beam and electron beam writing, scanning-probe lithography throughput (see unit atomically-precise-manufacturing), colloidal and nanosphere lithography, atomic layer deposition surface chemistry. The derivation of the energy-per-voxel model, the survey of parallel methods, the methods of S2 and the proofs of S3 were not read.
