# CHEM.physical.photochemistry: Photochemistry (result pass)

## Before reading
Photochemistry's theory literature produces four kinds of result. (1) Geometric and symmetry statements about excited-state surfaces (conical intersections, Woodward-Hoffmann rules, the sign change of the wave function around an intersection); these are already held. (2) Justifications of dynamics algorithms: surface hopping as a limit, exact quantum solvers (multiconfigurational time-dependent Hartree), trajectory-based methods, with proofs only in limits and many open conceptual points. (3) Photophysical laws that govern designed molecules: the photostationary state of a switch, the energy-gap law for non-radiative decay, Forster energy transfer, Baird's rule for excited-state aromaticity. These are used by chemists as design rules and are rarely stated as theorems. (4) Benchmarks and calibration: community exercises that turn a vague claim ("nonadiabatic dynamics is predictive") into a measured one. This topic is thin on theorems with machine-checkable statements and thick on precisely posed missing guarantees; that shapes the leaves, many of which are open items of the form "no method comes with a bound". Already held and not repeated: conical intersections and the geometric phase (RP-807), surface hopping justification, time-dependent density functional theory foundations (Runge-Gross), Woodward-Hoffmann (RP-810), Landau-Zener spin crossing (RP-1761), excited-state potentials of photocatalysts (RP-1772), the photon-limited throughput of photochemical flow reactors (RP-1758), photo-driven ratchets (RP-1366).

## Sources
- S1 | https://arxiv.org/pdf/2604.12749 (Janos, List, Orr-Ewing, ... Curchod, "Perspective on a challenge: predicting the photochemistry of cyclobutanone", 2026) | read in full: partly. Read: abstract, the introduction (design of the challenge, the two electron-diffraction experiments), and section 4, summary of the results and outlook. Not read: sections 2 and 3 (details of excitation, electronic structure, dynamics, observables) | prediction challenge and its lessons | new leaves: 4
- S2 | https://arxiv.org/pdf/2502.14569 (Roadmap for molecular benchmarks in nonadiabatic dynamics, a CECAM workshop perspective, 2025) | read in full: partly. Read: abstract, introduction, the summary of the benchmarked phenomena, the section "Computational methods for nonadiabatic dynamics" (all of it), and the outlook with the roadmap. Not read: the sections on electronic structure choices, initial conditions and observables | the families of methods and what is missing from benchmarking | new leaves: 3
- S3 | https://arxiv.org/pdf/2404.10214 (Simulating chemistry on bosonic quantum devices, perspective, 2024) | read in full: partly. Read: the section on photochemical reaction dynamics and conical intersections (with the circuit proposal) and the concluding challenges. Not read: the electronic structure and graph sections in detail | analog quantum simulation of conical intersection dynamics | new leaves: 1
- S4 | https://arxiv.org/pdf/2606.04337 (Han, Wang, Mosallanejad, Liu, Dou, "Floquet nonadiabatic dynamics for light-matter interactions", perspective, 2026) | read in full: partly. Read: abstract, introduction opening, the whole section "Challenges and opportunities" and the summary. Not read: the application sections | dynamics under periodic driving by light | new leaves: 2
- S5 | arXiv abstract page 2008.03226 (data-driven discovery of molecular photoswitches with multioutput Gaussian processes), read via the arXiv query interface | read in full: no (abstract only) | learned prediction of transition wavelengths | new leaves: 1
- S6 | WebSearch result summary (one query on photoswitch limits; the pages it listed are publisher sites that do not open here, so only the summary was used) | read in full: no (search summary) | quantum yield, fatigue resistance and photostationary state as the design criteria of switches | new leaves: 0
- S7 | no page (from memory, marked own) | read in full: not applicable | remaining leaves | new leaves: 5

Overturned by pages: S1 overturned my expectation that excited-state dynamics predictions would scatter wildly between methods on a six-atom-heavy molecule: with electronic-structure methods that include both static and dynamic correlation, several predictions reproduced the main features of the measured electron-diffraction signal nearly quantitatively, and all contributions agreed that intersystem crossing is unimportant for gas-phase cyclobutanone at 200 nanometres. I had also assumed that the choice of dynamics algorithm would be the dominant source of difference; S1 says the level of electronic-structure theory was the critical factor and that the effect of the dynamics method is hard to assess. S2 says the outcome of trajectory methods can depend on how many trajectories are run for the observable: photoelectron spectra converge with comparatively few trajectories, branching ratios need more, which I had not thought of as a benchmark issue.

## Result leaves
### R: Calibration result for nonadiabatic dynamics: in a blind prediction challenge for the 200-nanometre photochemistry of gas-phase cyclobutanone, fifteen predictions were made before the electron-diffraction experiment; those using electronic-structure methods with static and dynamic correlation reproduced the main features of the measured time-resolved signal nearly quantitatively and obtained the same families of photoproducts (formed mostly on the ground state after non-radiative decay), and all agreed that intersystem crossing is unimportant.
- topic: CHEM.physical.photochemistry
- status: partial
- detail: S1. Two experiments exist (excited-state lifetime about 0.29 and 0.23 picoseconds; branching between the two main product channels about 5 to 3 in one). A signal feature assigned to inelastic scattering from the S2 state was missed by all predictions. Missing: the effect of the dynamics method with the electronic structure held fixed; a second challenge on model systems was proposed.
- type: empirical benchmark outcome
- used: used as a guide for method choice in computational photochemistry
- mark: in source
- source: S1

### R: Open: uncertainty quantification for nonadiabatic molecular dynamics. A simulation offers a wide parameter space (excitation, electronic structure, dynamics, observable); there is no standard way to put an error bar on a predicted time scale or product yield, and the participants of S1 suggest that a paragraph on validity and limits should become standard in reports.
- topic: CHEM.physical.photochemistry
- status: open
- detail: S1 outlook. Missing: a method with a stated confidence on product yield, with coverage tested against experiment.
- type: missing uncertainty bound
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: a controlled test separating the error of the nuclear-dynamics method from the error of the electronic-structure method. S1 proposes using model systems with fixed, common electronic-structure quantities for all simulations and with exact quantum dynamics reachable, plus experiments designed as stress tests of one aspect of the theory.
- topic: CHEM.physical.photochemistry
- status: open
- detail: S1 outlook and S2 roadmap. The ideal test (rerun every method with the best electronic-structure input) is said to be too expensive for some methods. Missing: a model-system benchmark set with exact quantum reference dynamics at molecular dimension.
- type: missing benchmark design
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: from simulated dynamics to experimental observables with an error bound. Computing a measured signal (electron diffraction, photoelectron spectra) on top of a trajectory ensemble introduces extra uncertainty: S2 notes that photoelectron spectra converge with few trajectories but branching ratios need many, so convergence judged on one observable can mislead about another; S1 notes a measured feature (inelastic scattering from an excited state) was omitted by every prediction.
- topic: CHEM.physical.photochemistry
- status: open
- detail: S1 and S2. Missing: observable-specific convergence criteria and a bound on the observable error in terms of trajectory count and electronic-structure error.
- type: missing convergence criterion
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: an optimal surface-hopping algorithm. Conceptual foundations and the best treatment of several details are unsettled: velocity rescaling after a hop, frustrated (energy-forbidden) hops, and trivial crossings; alternatives (exact-factorisation based, mapping approaches, quantum-trajectory versions that conserve energy only over the ensemble) exist, and no one is proved to dominate.
- topic: CHEM.physical.photochemistry
- status: open
- detail: S2 methods section. The held leaf on surface hopping justification covers the limit in which the algorithm is derived; this leaf is the choice among variants at finite parameters. Missing: an error bound for any variant against exact quantum dynamics on a class of molecular models.
- type: missing optimal algorithm and error bound
- used: used in nearly all excited-state molecular dynamics
- mark: in source
- source: S2

### R: Exact quantum wavepacket methods need separable potentials: the multiconfigurational time-dependent Hartree family (and its tree and tensor-network versions, which solve the same equations) requires the potential surfaces and couplings in sum-of-products or tree form, preferably in a diabatic representation to avoid the singularities of the adiabatic picture at conical intersections.
- topic: CHEM.physical.photochemistry
- status: partial
- detail: S2 methods section. Missing: a construction of a separable diabatic surface for a general molecule with a proved approximation error, which is the bottleneck for exact dynamics beyond about a dozen nuclear coordinates.
- type: representability condition
- used: used in quantum dynamics of small and medium molecules
- mark: in source
- source: S2

### R: Open: an algorithm that returns every conical intersection point of a given molecule below a stated energy, with a completeness guarantee. Searches for same-symmetry intersections exist (minimum-energy crossing optimisers) but they find some, not all, seam points; this is the photochemical analogue of the held complete reaction search.
- topic: CHEM.physical.photochemistry
- status: open
- detail: S4 of the parent subfield (the Wikipedia page on conical intersections) says searches exist without claiming completeness; from memory otherwise. Missing: a method with a certificate that no lower-energy seam region has been missed.
- type: missing algorithm with completeness guarantee
- used: not used outside the field
- mark: own
- source: prior

### R: Open: Floquet nonadiabatic dynamics (dynamics of a molecule under a periodic light field, treated in a time-independent extended space) needs a truncation rule: convergence may require many Floquet replicas at large amplitude and low frequency, and no method states how many are enough for a given accuracy; Floquet theories with memory kernels for structured environments, and with electron-electron interaction and electron-nuclear coupling together, are unresolved.
- topic: CHEM.physical.photochemistry
- status: open
- detail: S4 challenges section (scalability and truncation, non-Markovian effects, electron-electron interactions). Missing: a truncation bound for the Floquet space, and a Floquet quantum master equation with proved validity beyond the Born-Markov regime.
- type: missing truncation bound
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: nuclear quantum effects in light-driven dynamics. Practical Floquet and surface-hopping simulations treat nuclei classically; zero-point motion, tunnelling and light atoms matter; combining path-integral methods (ring-polymer dynamics) with nonadiabatic and Floquet dynamics is an unresolved direction with no accuracy statement.
- topic: CHEM.physical.photochemistry
- status: open
- detail: S4. Missing: a method for nonadiabatic dynamics with a bound on the error from quantum nuclear effects.
- type: missing method
- used: not used outside the field
- mark: in source
- source: S4

### R: Engineered conical intersections on a bosonic superconducting circuit: a minimal two-dimensional linear vibronic coupling model has been realised in a hybrid circuit-QED processor with five microwave drives and tunable dissipation, wavepacket branching was observed through Wigner state tomography, and a circuit with a transmon and three cavities has been proposed for the anharmonic retinal photoisomerisation model (a two-surface, two-coordinate model with a cosine reaction coordinate).
- topic: CHEM.physical.photochemistry
- status: partial
- detail: S3 describes the experiment and the proposal (the experiment is cited there as reference 105, not read). The challenges named: more coupled oscillators, more resolvable levels per oscillator, validation of dynamical-decoupling protection. Missing: a proved resource count (oscillators, levels, gate depth) for simulating vibronic dynamics of a molecule beyond the reach of classical grids.
- type: analog simulation construction
- used: not used outside the field
- mark: in source
- source: S3

### R: Learned wavelength prediction for photoswitch design: a multioutput Gaussian process trained jointly on four transition wavelengths of a curated photoswitch dataset predicts electronic transition wavelengths better than single-output models, to be used for discovering switches with separated isomer absorption bands and red-shifted absorption.
- topic: CHEM.physical.photochemistry
- status: partial
- detail: abstract of arXiv 2008.03226 (S5, abstract only). Missing: a guarantee (conformal coverage) on predicted wavelengths and prediction of quantum yield and thermal lifetime, which the abstract does not claim.
- type: learned property predictor
- used: not used outside the field
- mark: in source
- source: S5

### R: Photostationary state of a switch: under monochromatic light in an optically thin solution, two isomers interconverting by absorption alone reach the composition at which the forward and backward photon-driven rates are equal, so the ratio of the two isomers equals the ratio of (absorption coefficient times quantum yield) for the reverse and forward steps at that wavelength; complete conversion needs a wavelength at which the product isomer does not absorb or does not react back, and the best attainable composition over all wavelengths is set by the largest such ratio.
- topic: CHEM.physical.photochemistry
- status: proven
- detail: elementary kinetics (from memory); S6 summary says the photostationary ratio, quantum yield and fatigue resistance are the design criteria of switches. Missing: a spectral design rule that gives, for a stated molecular scaffold, the maximal photostationary ratio and the shift needed to reach red or near-infrared light.
- type: exact steady-state composition
- used: used in photoswitch design (photopharmacology, molecular solar-thermal storage)
- mark: own
- source: S6

### R: Energy-gap law: for non-radiative decay between two electronic states in the weak-coupling limit, the golden-rule rate falls roughly exponentially with the energy gap measured in quanta of the accepting vibrational mode, so that low-gap (red and near-infrared) emitters decay non-radiatively faster, and deuteration or rigidification slows decay.
- topic: CHEM.physical.photochemistry
- status: proven
- detail: Englman and Jortner 1970 (from memory, not read). Valid for weak coupling and a single accepting mode family; fails near conical intersections. Missing: a bound on the non-radiative rate for a stated molecular structure that holds beyond the weak-coupling limit.
- type: exponential law for decay rate
- used: used in design of near-infrared dyes and emitters
- mark: own
- source: prior

### R: Baird's rule: a cyclic conjugated system with 4n pi electrons (anti-aromatic in the ground state) is aromatic in its lowest triplet state, and a 4n plus 2 system is anti-aromatic there; derived by simple Huckel analysis and extended to the lowest excited singlet state with caveats.
- topic: CHEM.physical.photochemistry
- status: partial
- detail: Baird 1972 (from memory, not read). Used as a qualitative design rule for photochemical ring-opening barriers and photoswitch stability. Missing: a precise statement of validity beyond Huckel theory with a computed criterion.
- type: reversal of an electron-counting rule on excitation
- used: used qualitatively in photochemical design
- mark: own
- source: prior

### R: Forster energy transfer: for two chromophores with distance large compared with their size, the rate of singlet excitation transfer by dipole-dipole coupling falls as the inverse sixth power of distance, with a characteristic distance fixed by the overlap of donor emission and acceptor absorption, the donor lifetime and the relative orientation factor; it is the weak-coupling golden-rule rate and fails at short distance (Dexter exchange) and in strong coupling (delocalised excitons).
- topic: CHEM.physical.photochemistry
- status: proven
- detail: Forster 1948 (from memory, not read). Missing: efficiency bounds for energy transfer networks of many chromophores (light-harvesting designs) with positions given, with the effect of disorder, covered neither by this law nor by a theorem.
- type: distance law
- used: used as a spectroscopic ruler and in light-harvesting design
- mark: own
- source: prior

## Link hints
- Uncertainty quantification open problem with V-201: simulation of light-driven reactions with controlled error needs a stated error bar on yield and time scale.
- Separable diabatic surface open problem with V-201: exact quantum dynamics in large molecules is limited by the separability condition.
- Surface hopping variants open problem with V-201: an error bound against exact dynamics is the missing piece.
- Complete conical intersection search with V-195: a complete map of a photochemical process must include every seam, which no method guarantees.
- Photostationary state formula with V-532: light-driven shape-changing materials built from switches depend on the maximum switch composition, which is this ratio.
- Photostationary state formula with V-598: light motors that stop at the photostationary state are exactly this limit; the formula says which spectral separation lifts it.
- Bosonic circuit simulation with V-350: a chemistry calculation on a quantum machine that classical methods cannot match could be a conical intersection dynamics at molecular size, with a proved resource count.
- Learned wavelength predictor with V-606: a general rule for adding a new switch to a polymer actuator needs predicted absorption wavelengths with coverage.
- Baird's rule with V-532: ring-closing and ring-opening switches built from conjugated rings have excited-state stability set by this rule.
- Observable error bound with V-780: recovering rates from simulation shares the problem of linking trajectory statistics to measured quantities.

## Impressions
The most transferable pieces are the exact elementary laws (photostationary composition, energy-gap law, Forster rate, Baird's rule) which are design rules for light-driven chemistry that could be stated and used as lemmas in a design compiler for photoswitches and light-harvesting arrays, and the benchmarking items, which turn "is it predictive?" into specific testable statements. Real mathematical statements with open status are few: the surface-hopping optimality question, the truncation bound for Floquet spaces, and the representability of exact quantum dynamics are the clearest. The theory here is mostly approximate methods without error bounds, so the most valuable results are error bounds, which do not yet exist.

## Not covered
Photoredox catalysis mechanisms, atmospheric photochemistry and photolysis rate parameterisation, photodynamics of proteins (rhodopsin, photoactive yellow protein), polaritonic chemistry in cavities (strong coupling), triplet fusion and singlet fission yield limits (spin statistics), attosecond and strong-field control, and photoinitiated polymerisation.
