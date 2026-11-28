# PHYS.particle: Particle and nuclear physics (result pass)

## Before reading
Particle and nuclear physics produces mathematics of four kinds that matter to us. (1) Sampling and simulation of quantum field theories on a lattice: algorithms whose correctness is exact (Metropolis correction) but whose efficiency is the open question (critical slowing down, topological freezing, the fermion sign problem, chiral fermions without doublers). (2) Accuracy statements for simulation codes: what it means, with a proof or a test, for a parton shower (the algorithm that generates the cascade of quarks and gluons in a collision) to be correct to next-to-leading logarithmic order; how detector-effect removal (unfolding) fails when the detector model is wrong. (3) Designed systems with theorems: accelerator beam dynamics (Liouville conservation of emittance, mismatch and filamentation formulas, the transformer-ratio theorem for wakefield acceleration, beam breakup and its cure by energy-spread tuning, KAM and Nekhoroshev stability bounds, the Gluckstern momentum-resolution formula for trackers, Kalman filtering for track fitting). (4) Uncertainty quantification in nuclear theory (Bayesian truncation-error models for effective field theory, the tower of effective theories for neutrinoless double-beta decay). From memory before searching: Nielsen-Ninomiya and Ginsparg-Wilson; the Troyer-Wiese NP-hardness of the sign problem; Luscher-Weisz multilevel integration; the Neyman-Pearson lemma; the transformer-ratio limit of 2; BNS damping; Brown's minus-identity section; Gluckstern; Kalman filter and the Gaussian-sum filter. The searches added the state of flow-based sampling, the accuracy criteria and first results for NLL-accurate showers, the plasma-wakefield collider design requirements, and the uncertainty programme for neutrinoless double-beta decay matrix elements.

## Sources
- S1 | https://arxiv.org/pdf/2401.01297 | read in full: no (abstract, introduction, the fermion and higher-dimension paragraphs of section 3, and the whole outlook read; sections 2.1 to 2.4 skimmed) | Kanwar 2024: flow-based sampling for lattice field theories | new leaves: 5
- S2 | https://arxiv.org/pdf/2503.20214 | read in full: no (executive summary, the introduction to challenges, the PWFA and SWFA working-group sections and the passages on positrons and transformer ratio read; luminosity and detector sections not read) | Gessner and others 2025: design initiative for a 10 TeV wakefield collider | new leaves: 4
- S3 | https://arxiv.org/pdf/2207.01085 | read in full: no (abstract, the list of main conclusions, the tower-of-theories discussion and section on uncertainty quantification read; later methods sections not read) | Cirigliano and others 2022: scoping workshop report on precise calculation of neutrinoless double-beta decay | new leaves: 4
- S4 | https://arxiv.org/html/2002.11114 | read in full: no (abstract, introduction, the accuracy criteria and part of the discussion read; the shower algorithms and numerical tests skimmed) | Dasgupta, Dreyer, Hamilton, Monni, Salam, Soyez 2020: parton showers beyond leading logarithmic accuracy | new leaves: 3
- S5 | search summaries only (arxiv 2502.02670, 2611.09817, 2510.25704, 2605.27064, 2411.04268, 2208.13279, 2406.02661, 2111.01161, 2207.09467, 2308.15634, 2604.22727, 1610.06548, 2607.21702, 2404.18807, 2512.07074) | read in full: no (search summary) | sign problem and contour deformation, topological freezing remedies, plasma wakefield roadmaps, NNLL showers, ab initio neutrinoless double-beta decay uncertainty, unfolding with machine learning | new leaves: 5

What a page overturned: I believed the sign problem was the only unsolved obstacle to ML-assisted lattice sampling; S1 shows the current bottleneck for flows is the cost of training, which rises steeply as the continuum limit is approached (a systematic study of one architecture), and that the first demonstrations of benefit are expected inside existing calculations (variance reduction with correlated samples) rather than as a replacement. Also, S4 says that until 2020 no parton shower had demonstrated accuracy beyond leading logarithmic order, which is later than I had assumed.

## Result leaves
### R: Flow-based sampling with exact correction: a normalising flow (an invertible map from a simple distribution to approximations of the lattice field distribution) used as a proposal in an independent Metropolis step, or with reweighting, gives asymptotically unbiased estimates of lattice expectation values whatever the quality of the flow; quality only affects the efficiency (acceptance rate or effective sample size). Gauge-equivariant flows build the gauge symmetry exactly into the transformation.
- topic: PHYS.particle.lattice-field-theory
- status: proven
- detail: Albergo, Kanwar, Shanahan 2019 and Kanwar and others 2020 (from memory); the review S1 states the tasks flows support (sampling, partition function estimation, correlated samples at different parameters). Missing: guarantees on the autocorrelation or effective sample size as a function of lattice spacing.
- type: algorithm with exact correctness and open efficiency
- used: used in research lattice calculations (scalar, U(1), SU(N) gauge theories in low dimension)
- mark: in source
- source: S1

### R: Open: the scaling of training cost of flow-based samplers towards the continuum limit and for large volumes. A systematic study of one architecture found a steep increase in training time as the lattice spacing decreases; whether more modern flows scale better is unknown; continuous normalising flows are parameter-efficient for some gauge theories (a generalisation of trivialising maps) and how to combine them with discrete flows is unknown.
- topic: PHYS.particle.lattice-field-theory
- status: open
- detail: S1 section 3 and outlook. Missing: a bound on the training cost for a stated target acceptance as a function of lattice spacing and volume, or a proof that it must grow; flows have eliminated critical slowing down and topological freezing for certain theories only; a small SU(2) test lattice (8 by 8) is said in a search summary (S5) to be too benign to test severe regimes.
- type: open problem (complexity of learning a sampler)
- used: not used outside the field
- mark: in source
- source: S1

### R: Fermions in flow-based sampling: after integrating out the fermions the bosonic field has an effective action given by a determinant of the Dirac operator; exact determinant evaluation does not scale, and a pseudofermion representation combined with a conditional flow that produces pseudofermion samples with a normalised density gives an unbiased estimator of the determinant, compatible with even-odd and Hasenbusch preconditioning.
- topic: PHYS.particle.lattice-field-theory
- status: partial
- detail: S1 (section 2.5 and 3.3); demonstrated for the two-flavour Schwinger model up to 128 by 128 sites, pure Yang-Mills in 3+1 dimensions, and two-flavour QCD in a small volume. Missing: scaling to state-of-the-art QCD volumes with light quarks.
- type: algorithm with unbiasedness proof, scale open
- used: used in research
- mark: in source
- source: S1

### R: Multilevel integration and exponential noise reduction: for observables that factorise over regions separated by a physical distance, hierarchical sampling of sub-lattices (with the boundary fixed) reduces the statistical error of correlators of Polyakov loops and glueballs exponentially in the separation, a gain over standard Monte Carlo whose noise-to-signal ratio grows exponentially.
- topic: PHYS.particle.lattice-field-theory
- status: partial
- detail: Luscher and Weisz 2001 for pure gauge theory (cited in S1's outlook as a route for hybrid methods; I did not read the originals). Missing: a full-QCD version with dynamical fermions where locality is broken by the determinant.
- type: exponential variance reduction with a locality condition
- used: used in pure-gauge calculations; hybrid with flows suggested in S1
- mark: in source
- source: S1

### R: Fermion doubling theorem: no local, translation-invariant, hermitian lattice Dirac operator can have exact chiral symmetry and the right continuum limit without extra copies (doublers) of the fermion (Nielsen and Ninomiya 1981); the Ginsparg-Wilson relation is a way around it: an operator satisfying it has an exact modified lattice chiral symmetry (Luscher 1998), with overlap and domain-wall fermions as explicit constructions that are local but costly.
- topic: PHYS.particle.lattice-field-theory
- status: proven
- detail: From memory. Missing: a cheap construction with the Ginsparg-Wilson property for general gauge fields, and chiral lattice gauge theories (such as the Standard Model with its chiral gauge couplings) have no accepted lattice formulation.
- type: no-go theorem with a constructive evasion
- used: overlap and domain-wall fermions are used in lattice QCD calculations
- mark: own
- source: prior

### R: The fermion sign problem is NP-hard in general (Troyer and Wiese 2005): no algorithm can compute the partition function of every sign-problematic model in polynomial time unless P equals NP; the real-time (Schwinger-Keldysh) formulation has a severe sign problem; contour deformation of the integration (Cauchy's theorem lets the integral be computed on a shifted contour) has reduced the problem in small systems but not in lattice QCD.
- topic: PHYS.particle.lattice-field-theory
- status: partial
- detail: Troyer and Wiese 2005 from memory; contour-deformation status from a search summary (S5, reviews of machine learning for lattice QCD). Missing: an efficient method for a physically interesting class such as finite-density QCD or real-time dynamics, or a proof of hardness restricted to physical models; the sign problem for the Hubbard model is the project's capability V-325.
- type: hardness result, partial algorithms
- used: not used outside the field
- mark: own
- source: S5

### R: Topological freezing: as the lattice spacing decreases, the Markov chain of standard samplers fails to change the topological charge, with the autocorrelation exponent growing; open boundary conditions in the time direction remove it at the cost of boundary effects; flow-based topology sampling (SU(3) studies in 2025 and 2026) is under test.
- topic: PHYS.particle.lattice-field-theory
- status: open
- detail: Search summaries only (S5: FLAG review 2024, 2510.25704, 2601.20708); not read. Missing: a sampler with a proved bound on autocorrelation time independent of lattice spacing for SU(3) gauge theory in four dimensions.
- type: open problem (sampler with spacing-independent mixing)
- used: open boundary conditions are used in large lattice ensembles
- mark: in source
- source: S5

### R: Criteria for next-to-leading logarithmic (NLL) accuracy of a parton shower: the shower must reproduce the correct effective squared tree-level matrix element when every pair of emissions differs in both logarithmic variables (leading log) or in at least one (NLL), and must reproduce known all-order analytic NLL resummation for a range of observables (recursively infrared and collinear safe global and non-global observables, and subjet multiplicities).
- topic: PHYS.particle.collider-physics-and-event-simulation
- status: proven
- detail: Dasgupta and others 2020 (S4): criteria stated; new final-state shower classes (large number-of-colours limit) shown numerically to agree with all-order NLL calculations, "something never so far achieved for any parton shower". Missing: a proof that the shower algorithm satisfies the criteria (the demonstration is numerical against analytic results), the extension to hadron collisions with full colour and spin correlations (a search summary says spin correlations are not optional from NLL onward) and the all-order validation for hadron collisions (2207.09467, search summary only).
- type: accuracy criterion plus validation for a simulation algorithm
- used: used in PanScales showers; standard showers are only leading-log
- mark: in source
- source: S4

### R: Showers beyond NLL: a 2024 paper reports next-to-next-to-leading-logarithmic accuracy for final-state showers on event shapes in Z to quark-antiquark and Higgs to two-gluon decays (2406.02661), and a 2023 paper higher-logarithmic accuracy for soft emissions (2307.11142).
- topic: PHYS.particle.collider-physics-and-event-simulation
- status: partial
- detail: Search summaries only (S5); not read. Missing: initial-state and hadron-collision cases, hadronisation matching, and a statement of the observables for which the accuracy holds.
- type: accuracy extension for a simulation algorithm
- used: not used outside the field
- mark: in source
- source: S5

### R: Unfolding and likelihood-free inference: the Neyman-Pearson lemma says the likelihood-ratio test is the most powerful test of a given size, and a classifier trained to separate two simulated samples estimates the likelihood ratio, which is the basis of machine-learning-based inference; OmniFold-type unfolding corrects simulated distributions for detector effects without binning but is biased if the simulated detector response is misspecified, and profile versions estimate nuisance parameters of the response jointly; frequentist coverage guarantees of these methods are not established.
- topic: PHYS.particle.detectors-triggers-and-reconstruction
- status: partial
- detail: Neyman-Pearson (1933) and the classifier likelihood-ratio trick from memory; the unfolding statements come from search summaries (S5: 2404.18807, 2512.07074, 2607.21702), where an explicit coverage analysis was not found. Missing: a coverage theorem under misspecified simulation with a stated class of misspecification (compare the shift-robust guarantees wanted for diagnostic imaging, V-483).
- type: optimality theorem plus open guarantee for a learned method
- used: used in LHC analyses
- mark: own
- source: S5

### R: Transformer-ratio limit in collinear wakefield acceleration: for a drive bunch with a symmetric current profile in a linear wake the energy gain of a trailing witness bunch is at most twice the energy lost by the driver (transformer ratio at most 2, the fundamental theorem of beam loading), so one drive stage gives about the drive energy; ratios above 2 need asymmetric (ramped) drive profiles, which the design study uses to improve energy-transfer efficiency.
- topic: PHYS.particle.accelerator-design-and-beam-dynamics
- status: proven
- detail: Wilson 1987 and Bane, Chen, Wilson 1985 (from memory, not verified here); S2 mentions that tailoring the drive current profile enables transformer ratios above 2 and increases the effective interaction length. For electron-driven plasma stages the witness gain is limited to about the drive energy (tens of GeV), so TeV energies need many stages (S2).
- type: theorem bounding the efficiency of a design
- used: used in design of wakefield stages
- mark: in source
- source: S2

### R: Matching and filamentation (Courant-Snyder theory): in a linear focusing channel (including the plasma ion channel, with matched beta function proportional to the square root of twice the Lorentz factor over the plasma wave number), a beam whose phase-space ellipse is mismatched relative to the channel increases its projected emittance by filamentation to a factor of half of (beta over matched beta plus matched beta over beta) for a beam with no correlation, even though the Liouville emittance is conserved; a matched beam keeps its emittance.
- topic: PHYS.particle.accelerator-design-and-beam-dynamics
- status: proven
- detail: Textbook (Courant and Snyder 1958); the ion-channel matched beta is from Esarey and others (from memory, not verified). Missing: staging optics from one plasma stage to the next with a proof of emittance preservation including chromatic effects of the energy spread (the central challenge named in S2: staging while preserving the beam quality and maintaining a high geometric gradient).
- type: exact formula for emittance growth from mismatch
- used: used in beamline matching sections and in plasma-lens design
- mark: own
- source: prior

### R: BNS damping of beam breakup: in the two-particle model of a linac with a transverse wakefield the head particle drives the tail unstable and the amplitude grows; an energy correlation along the bunch (the tail with lower energy, chosen to cancel the growth) can keep the oscillation bounded, at the price of chromatic emittance growth; analogous mechanisms are the single-bunch beam break-up in structure wakefield accelerators and the hose instability in beam-driven plasma accelerators named in S2.
- topic: PHYS.particle.accelerator-design-and-beam-dynamics
- status: partial
- detail: Balakin, Novokhatsky, Smirnov 1983 and Chao 1993 (from memory); the instability names are from S2. Missing: a stability theorem for the plasma-wakefield analogue in a realistic stage with a proved bound on emittance growth and energy spread.
- type: instability and cure in a designed system
- used: used in linear colliders; hose-instability control is research
- mark: own
- source: S2

### R: Open: acceleration of positrons in a plasma with collider-quality beam. Plasma is made of electrons, so the wake focusing and accelerating regions overlap for electrons but not for positrons; positron acceleration by beam-driven plasma wakefields has been demonstrated but not while maintaining beam quality (few-percent energy spread, emittance above 50 millimetre-milliradian reported in a search summary), and alternatives are asymmetric collisions and use of beamstrahlung-generated positrons.
- topic: PHYS.particle.accelerator-design-and-beam-dynamics
- status: open
- detail: S2 (positron paragraphs read; a statement that the challenge arises from the intrinsic charge asymmetry in plasmas) and S5 (search summary). Missing: a plasma or structure design (hollow channel, structured plasma, other medium) with a proof or at least a model-based demonstration of simultaneous efficiency and emittance preservation; collider targets are energy spread below 1 percent and emittance below 100 nanometres.
- type: open design problem (positron beam quality in plasma)
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: staging of plasma accelerator modules: efficient transfer of beams between sequential modules while limiting emittance growth and keeping synchronisation, with an end-to-end design having self-consistent parameters from drive to interaction point (the stated goal of the 10 TeV design initiative); the best simultaneous result quoted in the project's capability list is a 2.8 millimetre-milliradian emittance against the collider need of about 0.1.
- topic: PHYS.particle.accelerator-design-and-beam-dynamics
- status: open
- detail: S2 (working-group descriptions, staging called the most outstanding challenge for electron-driven PWFA; thin-film plasma mirrors, plasma-based phase-space manipulation to control chromatic emittance growth named in search summaries of white papers, S5). Missing: a design with a proof of emittance preservation, using the matching and chromatic formulas above, for a stage-to-stage transfer line, and the end-to-end consistent parameter table.
- type: open design problem with a quantified target
- used: not used outside the field
- mark: in source
- source: S2

### R: Long-time stability of orbits in accelerators by Nekhoroshev and KAM theory: for a near-integrable Hamiltonian system (for instance a ring with weak nonlinear magnets) the action variables of orbits stay near their initial values for a time that grows exponentially in the inverse of the perturbation, and a set of orbits of large measure is stable forever (KAM); the rigorous time estimates are pessimistic compared with tracking and measured dynamic aperture.
- topic: PHYS.particle.accelerator-design-and-beam-dynamics
- status: partial
- detail: Nekhoroshev 1977, Bazzani, Giovannozzi and coauthors for accelerator applications (from memory, not verified). Missing: explicit sharp constants for realistic lattices; related field-line problems for fusion devices (stellarator coil tolerance, V-002).
- type: long-time stability theorem with a gap to practice
- used: used qualitatively in dynamic aperture studies
- mark: own
- source: prior

### R: Gluckstern formula for tracker resolution: for N equally spaced measurement planes of resolution sigma over a length L in a magnetic field B, the relative transverse momentum resolution of a track is proportional to transverse momentum times sigma divided by (0.3 B L squared times square root of N over 720) (multiple scattering adds a term independent of momentum), and the Kalman filter is the best linear unbiased track fit for linear dynamics with Gaussian noise, with Gaussian-sum filters used for non-Gaussian electron energy loss.
- topic: PHYS.particle.detectors-triggers-and-reconstruction
- status: proven
- detail: Gluckstern 1963, Kalman 1960 and Fruhwirth 1987 for track fitting (from memory, not verified here). Missing: a fit with a proven bound for strongly non-Gaussian cases and for the combinatorial track finding stage (pattern recognition at high pile-up has no guarantee).
- type: resolution bound and optimal estimator for a designed detector
- used: used in all collider detector design and reconstruction
- mark: own
- source: prior

### R: Open: track finding (assigning measured points to particle tracks) at high pile-up with a guarantee of completeness and cost bound; trigger decisions with hard latency limits are made by hand-designed or learned algorithms on programmable hardware, with efficiency measured on simulation, and no result I know gives a worst-case latency-and-efficiency certificate for a learned trigger.
- topic: PHYS.particle.detectors-triggers-and-reconstruction
- status: open
- detail: From memory; the idea of a certified latency for model predictive control on a cheap chip appears as a project capability (V-119) and the shift-robustness question (V-483) is related. Missing: a worst-case analysis for a class of trigger algorithms, with a bound on missed signal events under a stated shift of conditions.
- type: open problem (certificate for a real-time classifier)
- used: not used outside the field
- mark: own
- source: prior

### R: Tower of effective field theories for neutrinoless double-beta decay: an end-to-end chain (beyond-the-Standard-Model lepton-number violation, Standard Model effective field theory, chiral perturbation theory, chiral effective field theory for nucleons, nuclear many-body theory) shows how to evolve the decay down to the nuclear scale; a previously unrecognised zero-range neutron-neutron to proton-proton transition operator appears already at leading order for both light Majorana neutrino exchange and TeV-scale violation, with low-energy constants that must be determined, possibly by lattice QCD.
- topic: PHYS.particle.nuclear-structure-and-reactions
- status: partial
- detail: S3 (Cirigliano and others 2022): the end-to-end EFT chain is developed; lattice QCD for the two-nucleon system is being set up. Missing: values of the low-energy constants with uncertainty, and the many-body matrix elements; the report says O(1) uncertainties remain in the matrix elements, which will prevent learning about the sources of lepton number violation even if experiments detect the process.
- type: effective field theory chain with undetermined constants
- used: used in planning of experiments
- mark: in source
- source: S3

### R: Open: a unified, calibrated uncertainty quantification for ab initio nuclear many-body calculations of neutrinoless double-beta decay: parametric uncertainty (error bars on parameters, propagated) has tools; model uncertainty (the many-body truncation, the transition operator truncation, the Hamiltonian truncation) has methodology under development; the report states that uncertainty in nuclear many-body calculations is largely unquantified, and the first ab initio budget for germanium-76 splits error into chiral-EFT truncation, many-body method, operator truncation and emulation, with the many-body part estimated by comparing two methods.
- topic: PHYS.particle.nuclear-structure-and-reactions
- status: open
- detail: S3 (section on uncertainty quantification; the conclusion list) and search summaries (S5: 2308.15634, 2604.22727, 2408.02169). Differences between methods are used as a rough proxy for truncation error. Missing: a statistical model for method discrepancy with proved calibration (coverage), and agreement of methods beyond light nuclei (relative deviations large for some transitions with isospin change of 2 in light-nuclei benchmarks).
- type: open problem (calibration of model discrepancy)
- used: not used outside the field
- mark: in source
- source: S3

### R: Bayesian truncation errors of effective field theory: for an observable computed order by order in a small expansion parameter, a statistical model for the coefficients of the series (assumed to be of natural size) turns the pattern of the computed orders into a probability interval for the omitted terms, which can be checked for calibration on cases where higher orders are known; it is the basis for the uncertainty estimate of the nuclear force model.
- topic: PHYS.particle.nuclear-structure-and-reactions
- status: partial
- detail: Furnstahl, Klco, Phillips, Wesolowski 2015 and later (from memory); S3 says chiral effective field theory permits estimation of the uncertainty associated with the model of the nuclear force. Missing: correlation structure of the omitted terms across observables and energies, and extension to many-body truncations.
- type: statistical method for a truncated series with checkable calibration
- used: used in nuclear theory
- mark: own
- source: S3

### R: Half-life sensitivity of a neutrinoless double-beta experiment: with exposure (mass times time) Mt, detection efficiency epsilon, background index B per unit mass, time and energy, and energy resolution Delta E, the half-life sensitivity grows as epsilon times Mt in the background-free regime and only as epsilon times the square root of Mt over (B times Delta E) when background dominates.
- topic: PHYS.particle.neutrino-and-astroparticle-experiments
- status: proven
- detail: Standard counting-experiment statistics (from memory). Missing: optimal design under uncertain background shape with proved coverage; the nuclear matrix elements convert half-life limits into neutrino mass limits with the uncertainty described above.
- type: sensitivity scaling law for experiment design
- used: used in experiment proposals
- mark: own
- source: prior

## Link hints
- Flow-based sampler exact correction with V-346: a method whose output is certified by an exact accept-reject test is a model for certifying a simulator that cannot be checked directly.
- Sign problem hardness with V-325: states the hardness result and contour-deformation partial remedies for the Hubbard model.
- Transformer ratio, matching and BNS damping with V-512: the formulas that a stage-to-stage emittance-preserving design must satisfy.
- Positron beam-quality gap with V-518: a precise statement of what is missing (efficiency and quality together).
- Nekhoroshev bounds with V-002: orbit and field-line stability estimates for stellarator coil tolerance.
- Ginsparg-Wilson construction with V-566: exact protection by structure rather than tuning is the same theme as a protected qubit.
- NLL shower criteria with V-483: a defined accuracy test on a statistical simulator, analogous to a shift-robust diagnostic model.
- Unfolding bias under misspecified simulator with V-488: a model that knows when it does not know applies equally to detector simulation mismatch.
- Gluckstern resolution bound with V-123: state estimator with a guaranteed bound, here for tracks.
- Trigger certificate with V-119: worst-case latency and efficiency guarantee for real-time classifiers.
- Bayesian truncation error with V-004-style certified-error simulation: not a numbered link; skipped.
- Uncertainty calibration for many-body methods with V-519: certified error in multiscale models.
- Matching formula with V-494: bending and focusing design for compact proton gantries uses the same Courant-Snyder optics.

## Impressions
The strongest transferable pieces are (a) the exact-correction pattern (a learned proposal made exact by a Metropolis step; transferable to any simulation where the learned model is allowed to be wrong but the answer is not); (b) the accuracy criterion with an all-order analytic check (a way to certify a stochastic simulator against a calculation that is only available in a limit); (c) the transformer-ratio and mismatch formulas, which are short statements that bound designs; (d) calibrated model-discrepancy statistics in nuclear theory. Open items that look precise enough to be asked of a prover are the stage-to-stage emittance preservation with energy spread and the spacing-independent mixing of an SU(3) sampler.

## Not covered
Parton distribution functions and global fits, heavy-ion collisions, dark matter direct detection statistics, cosmic-ray propagation, neutrino oscillation analysis, nuclear reaction theory (R-matrix, optical potentials), nuclear reactor physics, detector radiation damage, quantum computing for lattice gauge theory.
