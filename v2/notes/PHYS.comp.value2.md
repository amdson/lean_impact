# PHYS.comp: Computational physics (value pass)

## Before reading
Computational physics builds the numerical machinery with which other sciences and engineers predict physical systems: molecular dynamics (following the motion of every atom with tiny time steps), Monte Carlo methods (random sampling of states), turbulence and fluid simulation (airframes, engines, weather), electromagnetic simulation (antennas, chips, quantum devices), multiscale methods that join descriptions at different scales, and machine-learned surrogates that imitate expensive simulations. Its money lies downstream: the cost of wind-tunnel and flight testing that simulation could replace, the cost of drug and materials experiments that atomistic simulation could replace, and the cost of the supercomputer time itself. Everything here is designed to obey a written model (a discretised equation, a force field, a closure model), so exact statements about the method carry to the code, although where the model is fitted to data I say so. Before searching, this is what I thought was promised and stalled. Turbulence: wall-modelled large-eddy simulation, which NASA named as a pacing item for predictive aircraft simulation, still fails for separated flow. Molecular dynamics: reaching the millisecond to second timescales of protein folding and materials change; machine-learned force fields that remain safe outside their training data. Multiscale: atomistic-to-continuum coupling without artefacts and with error control. Electromagnetics: solvers that work across low frequencies and over tiny and large features together. Surrogates: neural networks that solve partial differential equations reliably. Monte Carlo: the sign problem for fermions. Multiphysics: coupled codes with controlled error. The note rests on four pages I opened and partly read (S1 to S4) and two search summaries (S5, S6).

## Sources
- S1 | https://www.osti.gov/servlets/purl/1034263/ (Keyes, McInnes, Woodward, Gropp and others, "Multiphysics Simulations: Challenges and Opportunities", Argonne report, 2012) | read in full: abstract and the section "Required Breakthroughs" (5.3); the application examples, solver, software and insertion-path chapters not read | authors list breakthroughs needed: objective functions for optimising simulations, uncertainty characterisation across coupled components, "equidistribution and control of error" (one can spend nearly all resources in a component already more accurate than the limiting one), dynamic measures of cross-physics interaction strength to choose tight or loose coupling, fewer data transfers, relaxation of synchrony because future hardware will be less reliable, and combining continuum and discrete phenomena. Mathematical and algorithmic. The report is from 2012 so its hardware forecasts may be out of date | new leaves: 2
- S2 | https://arxiv.org/html/2109.01050v1 (Krishnapriyan, Gholami, Zhe, Kirby, Mahoney, "Characterizing Possible Failure Modes in Physics-Informed Neural Networks", 2021) | read in full: abstract, introduction, conclusions; sections 3 to 5 (experiments and remedies) not read | authors say physics-informed neural networks learn trivial problems but fail even for simple PDEs (convection, reaction, reaction-diffusion) at moderately harder physical parameters; the failure is not lack of expressivity but an ill-conditioned loss landscape created by the soft PDE penalty; two remedies (curriculum regularisation, sequence-to-sequence training) cut error by one to two orders of magnitude. A design question (training formulation) | new leaves: 1
- S3 | https://arxiv.org/pdf/2407.11390 (Agrawal, Bose, Moin, "Non-equilibrium wall model for large eddy simulations of complex flows exhibiting turbulent smooth body separation", 2024) | read in full: abstract and introduction; sections on the model and results not read | authors say equilibrium wall models, valid for thin boundary layers, are formally invalid under strong pressure gradients and need very fine grids near separation, with a recent bound giving grid points scaling as Reynolds number to the power 4/3 "intractable for many practical flows"; earlier non-equilibrium models gave marginal or worse results in some tests; grid refinement can converge non-monotonically for separation bubbles; "there remains a need for improvements in wall models". A modelling and mathematical question | new leaves: 1
- S4 | https://arxiv.org/pdf/2509.04291 (Zhu, Trizio, Zhang, Hou, Bonati, "Enhanced Sampling in the Age of Machine Learning", 2025) | read in full: abstract, introduction, section 7 (conclusions); methods and applications chapters not read | authors say two pressing problems are accurate-yet-cheap interactions (machine-learned potentials now give near-ab initio accuracy at a fraction of the cost) and the rare-event timescale problem (processes taking milliseconds to hours against femtosecond time steps); a "chicken-and-egg" paradox: good collective variables need configurations that need good variables; many methods validated only on toy models, with incremental variants; generative replacements for biasing "still in their infancy"; deployment still needs substantial chemical intuition. Design and algorithm question | new leaves: 3
- S5 | search summaries only (NASA CFD Vision 2030 and wall-modelled LES: arXiv 2012.10005, 2305.05786, 2107.01506) | read in full: no (search summary) | summaries say NASA treats wall-modelled LES as a pacing item for a 2030 predictive capability and lists separation, transition, corner flow and shocks as critical phenomena | new leaves: 0 (supports the wall-model leaf)
- S6 | search summaries only (atomistic-to-continuum coupling: arXiv 2304.13939, 1901.11401, 2610.33272; electromagnetic solvers: arXiv 2511.20774, 2401.10735, 1706.02971, 1705.00265) | read in full: no (search summary) | summaries say energy-based coupling has ghost-force artefacts at interfaces, timescales to bridge can be up to 15 orders of magnitude, integral-equation electromagnetic solvers suffer low-frequency, dense-mesh and topology breakdown that fixes remove only at extra cost | new leaves: 2
- Two leaves (stable machine-learned potentials, fermion sign problem) are my own with no page read on them.

## Value leaves
### V: Wall-modelled large-eddy simulation that predicts flow separation on real aircraft shapes at flight Reynolds numbers without tuning to the case
- topic: PHYS.comp.turbulence-and-fluid-simulation
- wants: aircraft, turbine and automotive designers; certification authorities that now rely on wind-tunnel and flight tests
- state: stalled
- worth: speculative: S5 summary says NASA flagged this as a pacing item for its 2030 predictive-CFD vision; no dollar figure in S3 or S5
- model: fitted
- obstacles: S3: equilibrium wall models assume a thin boundary layer and fail under adverse pressure gradients, the regime near separation; a recent error bound gives a grid-point count growing as Reynolds number to the 4/3, intractable at flight scale; non-equilibrium models tried so far gave mixed results; grid refinement may not converge monotonically. The authors treat it as a modelling and mathematical question of including the pressure-gradient effect in the closure. This is a model-design question; the closure is fitted to reference data, so a theorem about it is harder to get.
- practice: wall-modelled LES with equilibrium models predicted lift, pitching moment and drag for a full aircraft near stall (S3, citing others); experts tune grids and models by case
- math: a wall-stress model with a proved error bound that is uniform over pressure-gradient regimes, or a coupling of wall model and resolved flow with convergence under grid refinement
- mark: in source
- source: S3

### V: Coupled multiphysics simulations (fluid with structure, reactor fuel with heat and neutrons, climate components) in which the error is controlled across the whole coupled system
- topic: PHYS.comp.multiscale-methods
- wants: nuclear, aerospace, climate and energy modellers who rely on coupled codes built from separate parts
- state: stalled
- worth: speculative: no figure in S1; coupled simulation underlies reactor, aircraft and climate design
- model: designed
- obstacles: S1 (2012) lists as breakthroughs still needed: error control across components ("one can be deceived into spending nearly all of the execution resources in a component whose accuracy is already much better than the limiting accuracy"), measures of interaction strength to choose how tightly to couple, and uncertainty characterisation that crosses components. These are mathematical questions. The age of the report means I do not know how much has been solved since.
- practice: component codes each carry their own error controls; coupling is tuned by experts and checked by integral conservation
- math: a posteriori error estimators for coupled systems that split error into component and interface parts, with an adaptive rule to spend effort where the limiting error sits
- mark: in source
- source: S1

### V: Simulation algorithms that run correctly on unreliable, asynchronous hardware without waiting at global synchronisation points
- topic: PHYS.comp.multiscale-methods
- wants: operators of the largest supercomputers; modellers whose codes spend energy waiting
- state: stalled
- worth: speculative: S1 argues energy per result becomes the figure of merit ("accuracy per joule"); no number
- model: designed
- obstacles: S1 (2012 forecast) says future systems would have less reliable performance and arithmetic that may need redoing, so bulk-synchronous load balancing breaks; asynchronous algorithms "typically compromise robustness", so mathematics must be revisited, for example predicting missing data and rolling back if the prediction proves wrong. A design and mathematical question. The forecast was of hardware; whether the hardware turned out that way I did not check.
- practice: bulk-synchronous parallel codes with checkpointing
- math: convergence theorems for asynchronous and speculative iterative solvers in coupled PDE settings, with bounds on how stale data may be
- mark: in source
- source: S1

### V: Neural-network PDE solvers that stay correct for realistic physical parameters (strong convection, stiff reaction), with a warning when they are wrong
- topic: PHYS.comp.machine-learned-surrogate-models
- wants: engineers who want fast simulation replacing slow solvers; designers running many variants
- state: works at toy scale
- worth: speculative: no figure; benefit is speed-ups of orders of magnitude over classical solvers if reliable
- model: designed
- obstacles: S2: the basic method fails for moderately harder physical regimes, the cause is an ill-conditioned loss landscape from soft penalties and not the network's expressiveness; curriculum and sequence-to-sequence training reduce error one to two orders of magnitude; the penalty "does not guarantee the network obeys conservation laws". Search summaries (not opened) add that low training loss can coexist with a wrong solution. A formulation and optimisation design question.
- practice: classical numerical solvers remain the standard; hybrid methods use networks for closures only
- math: a formulation with hard constraints (conservation built in) and a certificate that bounds the solution error from the residual, so that low residual means a correct solution
- mark: in source
- source: S2

### V: Molecular dynamics that reaches millisecond-to-hour processes (protein folding, drug binding, phase change, catalysis) automatically, without a chemist choosing the variables
- topic: PHYS.comp.molecular-dynamics-methods
- wants: drug discovery, materials and catalysis groups
- state: works at cost
- worth: speculative: S4 gives no figure; the benefit is replacing experiments that cost months in drug and materials programmes
- model: designed
- obstacles: S4: processes take milliseconds to hours against femtosecond time steps; enhanced sampling needs collective variables and a "chicken-and-egg paradox" (good variables need configurations that need good variables); methods are often tested only on toy systems and add incremental variants; scaling to disordered proteins, assemblies and realistic catalysts is "formidable"; use "still requires substantial chemical intuition". An algorithm design question, with an evaluation gap (no rigorous benchmarks).
- practice: metadynamics and replica exchange run by experts; adaptive sampling restarts trajectories
- math: a sampler with a convergence guarantee that does not need the right variables in advance, or a proved bound on the bias from approximate variables
- mark: in source
- source: S4

### V: Recovering reaction rates and pathways (kinetics), not only equilibrium averages, from accelerated molecular simulation
- topic: PHYS.comp.molecular-dynamics-methods
- wants: pharmaceutical groups (drug residence time), catalysis and materials groups
- state: works at toy scale
- worth: speculative: no figure; drug residence time is a key quantity in drug design (my general knowledge)
- model: designed
- obstacles: a search result summary (arXiv 2307.09664 and 2510.11148, not opened) says biased methods keep thermodynamics but can lose kinetic information while adaptive sampling restarts trajectories to keep the ensemble. S4 says generative replacements of sampling are in infancy. Design and mathematics question.
- practice: long unbiased runs on special hardware for a few systems; adaptive sampling with Markov state models
- math: an unbiasing scheme with proved recovery of rates from biased trajectories, with error bars
- mark: in source
- source: S4

### V: Machine-learned force fields that are safe to run far from their training data, with a certified bound on error or a reliable alarm when they leave their range
- topic: PHYS.comp.molecular-dynamics-methods
- wants: simulation groups in materials, chemistry and biology who now spend heavily on quantum calculations
- state: works at toy scale
- worth: speculative: S4 says machine-learned potentials give near-ab initio accuracy at a fraction of the cost; no money figure
- model: fitted
- obstacles: S4 does not discuss failure outside training data and the search returned nothing on extrapolation failures; from my own general knowledge such potentials can fail silently in unseen configurations and their quality depends on training-set coverage. Design question for uncertainty estimates; the fit to quantum data is fitted, not exact.
- practice: active learning loops that add new quantum calculations when the model is uncertain (search summary, not opened)
- math: a bound on the force error in terms of distance from the training set under assumptions on smoothness, or an uncertainty estimate with a coverage guarantee
- mark: own
- source: prior

### V: Atomistic-to-continuum coupled simulation (defects and cracks in a solid) without artefacts at the interface and with a computable error estimate
- topic: PHYS.comp.multiscale-methods
- wants: materials and structural engineers modelling fracture, fatigue and defects
- state: works at toy scale
- worth: speculative: no figure; crack and defect behaviour sets component life
- model: designed
- obstacles: search summaries only (S6, not opened): energy-based coupling has ghost forces at the interface, timescales may span up to 15 orders of magnitude, and a posteriori error control exists for model problems (a periodic chain). I read none of these papers. Mathematical design question.
- practice: engineers use continuum models with empirical laws and run atomistic simulation separately
- math: coupling schemes with proved absence of ghost forces and a posteriori error estimates valid for real crystal defects
- mark: in source
- source: S6

### V: Electromagnetic solvers for chips, antennas and quantum circuits that work from static to optical frequencies and across features of very different size, without breakdown
- topic: PHYS.comp.electromagnetic-simulation
- wants: designers of chips, antennas, packages and superconducting quantum devices
- state: works at cost
- worth: speculative: no figure; electromagnetic simulation is central to hardware design cycles
- model: designed
- obstacles: search summaries only (S6, not opened): integral-equation solvers suffer low-frequency, dense-mesh and topology breakdown; fixes (loop-star decomposition, augmented or potential-based formulations) add cost; multiscale geometry in quantum-circuit modelling is a challenge. Mathematical design question.
- practice: engineers use finite-element or finite-difference solvers and accept long run times, picking the method per problem
- math: well-conditioned integral-equation formulations stable in all three breakdown regimes, with fast solvers whose accuracy and cost are provable
- mark: in source
- source: S6

### V: Quantum Monte Carlo for strongly interacting electrons (the Hubbard model and relatives) free of the sign problem at realistic sizes
- topic: PHYS.comp.monte-carlo-methods-in-physics
- wants: condensed-matter and materials theorists (high-temperature superconductors, correlated materials)
- state: stalled
- worth: speculative: a controlled solution of the Hubbard model at low temperature could guide superconductor design; no figure
- model: designed
- obstacles: from my own knowledge, not from a page read in this pass: the fermion sign problem makes sampling cost grow exponentially with system size and inverse temperature, and the Troyer and Wiese result (cited as an NP-hardness statement in the lattice-QCD review that I read for the particle-physics note) shows it is hard in general. Design and mathematical question; the same problem as the lattice QCD sign problem in the particle-physics note.
- practice: approximate methods (constrained-path Monte Carlo, tensor networks, dynamical mean-field theory) with uncontrolled bias
- math: a sign-free reformulation for a useful class of fermion models, or a proof of which classes admit one
- mark: own
- source: prior

## Impressions
- The common thread of the leaves with real mathematical content is "a method works on easy cases and a clean theorem would extend it to hard ones": wall models under pressure gradients, PDE learners at stiff parameters, coupled-code error control, sampling with unknown variables. The authors blame the formulation, not hardware or experiments.
- A warning against over-trust: only four pages were read, one of them 14 years old (S1) and another the introduction of a single model paper (S3). The turbulence leaf rests on one paper's literature review plus a search summary that cited NASA's report, which I did not read.
- Surprise: the Argonne report (S1) forecast hardware that makes synchronous codes inefficient; I did not check whether that came true, so the asynchronous leaf is weak. S4 says the machine-learning enhanced-sampling field is full of incremental variants tested on toy systems, which is a reason to doubt any single method.
- Where a result would be decisive: wall-model error bounds, hard-constraint PDE learners, sign-free formulations. Where it would not: machine-learned force fields (data coverage), kinetics (experimental validation needed).

## Not covered
Climate and weather models, plasma and fusion simulation (another subfield), quantum chemistry methods, linear solver algorithms, and software engineering of simulation codes. I read none of the method chapters of S4, the results of S2, or most of S1. No search was made for Monte Carlo in general; the Monte Carlo leaf is my own.
