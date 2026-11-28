# CHEM.physical.thermodynamics-and-phase-equilibria: Thermodynamics and phase equilibria (result pass)

## Before reading
This topic yields results of five kinds. (1) Exact structural statements: phases as convexity, the Gibbs phase rule, the Gibbs-Duhem relation, and what these imply for consistency checks on data. (2) Rigorous statistical mechanics: when a model has a phase transition at all (Lee-Yang, Pirogov-Sinai, which is held), what is proved about fluids and crystals, and what is famously unproved (crystallisation, held as RP-758 and RP-379). (3) Inverse problems: given a wanted phase diagram or pair correlation, find the interactions that give it. This is the designed-chemistry part and the most promising one. (4) Computation with guarantees: global phase-equilibrium solvers (held), convex relaxations that can prove a design infeasible, and probabilistic phase diagrams. (5) Many-component behaviour: how the number of coexisting phases depends on the number of components, which a recent line of work has overturned in part. Already held and not repeated: Pirogov-Sinai, global phase-equilibrium computation, free-energy estimator cost, Becker-Doring, equilibrium composition as a convex problem (RP-814), Flory-Huggins miscibility (RP-403), crystallisation unproved (RP-758, RP-379), no certificate of crystal stability (RP-762), JMAK (RP-1780), eutectic from the phase rule (RP-1812), zero-free regions (RP-648). I looked for the inverse-design results, the many-component phase counts, uncertainty in assessed phase diagrams, and a few rigorous fluid results that are not held.

## Sources
- S1 | https://arxiv.org/pdf/2301.12958 (Chen and Jacobs, "Programmable phase behavior in fluids with designable interactions", 2023) | read in full: partly. Read: abstract, introduction, the start of the results (problem set-up, convex relaxation, the semidefinite program with its four constraints, the regularisation heuristic), the discussion of the Gibbs phase rule and of infeasibility when the number of phases exceeds the number of components, the lattice-gas verification, and the conclusions. Not read: the appendices and the interface-design sections | designing an interaction matrix for a target phase diagram | new leaves: 5
- S2 | https://arxiv.org/pdf/2405.01138 (Qiang, Luo, Zwicker, "Generic multicomponent mixtures are multistable", 2024, version 3 of May 2025) | read in full: partly. Read: abstract, introduction, set-up, the scaling statements in the main text, and the discussion. Not read: the derivations and the appendices | number of coexisting phases with random interactions | new leaves: 2
- S3 | https://arxiv.org/pdf/1901.10510 (Paulson, Bocklund, Otis, Liu, Stan, "Quantified uncertainty in thermodynamic modeling for materials design", 2019) | read in full: partly. Read: abstract, introduction, discussion and conclusions. Not read: the Cu-Mg worked example in detail | uncertainty of computed phase diagrams | new leaves: 1
- S4 | WebSearch result summaries, two queries: multicomponent design and phase counts (including arXiv 1810.03689 and an APS paper), and CALPHAD extrapolation and uncertainty (arXiv 2009.13557, PMC7512484, Gorsse and Senkov 2018 as reported) | read in full: no (search summary) | statements on extrapolation of binary assessments and the gap between density functional theory and CALPHAD uncertainty | new leaves: 2
- S5 | arXiv query result for cluster expansion ground states | read in full: no (abstract only; it was unrelated, a proof about the dilute Fermi gas), no leaf | nothing used | new leaves: 0
- S6 | no page (from memory, marked own) | read in full: not applicable | remaining leaves | new leaves: 6

Overturned by pages: S2 overturned a belief I had that many-component mixtures would have few coexisting phases because the homogeneous state becomes more stable as components are added (linear stability says so). The paper reports, from simulation and scaling, that the equilibrium number of coexisting phases typically increases with the number of components even while the homogeneous state stays metastable, and says this is why the nucleation-and-growth regime grows with component count. S1 overturned an assumption I would have made from the Gibbs phase rule: designs with more condensed phases than solute species (6 phases with 5 solutes) were realised both in mean-field theory and in a lattice-gas simulation, because the number of tunable pair parameters, N(N+1)/2, is not the binding count. I also did not know that a convex relaxation can certify a target phase diagram as impossible.

## Result leaves
### R: Inverse phase design as a semidefinite program: for a pairwise mean-field fluid (Flory-Huggins or regular solution) with N solute species and a solvent, finding an interaction matrix and chemical potentials so that K prescribed condensed phases coexist with a dilute phase is, after a convex relaxation (depleted components treated as inequalities, osmotic pressure at coexistence set near zero, a lower bound on the smallest eigenvalue of the stability matrix), a semidefinite program in the interaction matrix and the chemical potentials; its infeasibility is provable and proves that the target phase diagram cannot be realised in that relaxed model.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: proven
- detail: Chen and Jacobs 2023 (S1). The relaxation yields candidate solutions only; a common tangent plane construction then corrects the chemical potentials and the true coexistence is checked numerically. Missing: a feasibility certificate for the unrelaxed problem, and handling of non-equimolar compositions.
- type: construction with infeasibility certificate
- used: used by one research group in the design of multicomponent fluids
- mark: in source
- source: S1

### R: More condensed phases than solute species can coexist by design: in mean-field models, designs with K greater than N were found (N = 5 with K = 6), and the lattice-gas simulation confirmed coexistence of all six phases to within 0.007 kT in grand potential; the count of tunable pair parameters, N(N+1)/2, exceeds the count of constraints, so the Gibbs phase rule is not violated, but random condensed-phase compositions are always infeasible when K exceeds N.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: partial
- detail: S1 (statement about random compositions is numerical, not a theorem; the Gibbs rule allows up to N+2 phases in all with a solvent). Missing: a theorem that characterises exactly which composition sets with K greater than N are realisable.
- type: realisability of phase counts
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: a certificate that a designed interaction matrix makes the target phases the globally stable ones. At the designed coexistence point an off-target condensed phase may have lower grand potential, in which case the target phases are only metastable; the design method addresses this by a regularisation heuristic (minimise the variance of the chemical potentials, and keep the matrix near the mean value) that tends to destabilise off-target phases but proves nothing.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: open
- detail: S1. This is the design version of the global phase-equilibrium problem held under the same topic (tangent plane stability test with global optimisation), where the search is over off-target phases in N-dimensional composition space. Missing: a convex or branch-and-bound certificate of global stability inside the design problem.
- type: missing global stability certificate for a design
- used: not used outside the field
- mark: in source
- source: S1

### R: From mean-field design to a lattice gas: interaction matrices designed in the mean-field model, used as nearest-neighbour well depths on a three-dimensional lattice gas with excluded volume, reproduce the identities of the enriched components in every designed phase and bring all phases into coexistence, but composition errors grow as the number of enriched components per phase grows.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: partial
- detail: S1, grand-canonical Monte Carlo and free-energy landscape reconstruction on five-component examples. Missing: error bounds for the mean-field-to-simulation step, and tests with continuous pair potentials or real molecules.
- type: transfer of a design from a model to a more detailed model
- used: not used outside the field
- mark: in source
- source: S1

### R: Many-component random mixtures are multistable: for a Flory-Huggins mixture with random pairwise interactions (off-diagonal entries with mean and standard deviation), numerical search and analytic scaling laws show that the equilibrium number of coexisting phases grows with the number of components while linear stability of the homogeneous state grows more robust; the interaction strength needed for many phases grows only logarithmically with the number of components (a strength of about 3 plus the logarithm of components minus one is quoted for as many phases as components in the equal-interaction case).
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: partial
- detail: Qiang, Luo, Zwicker (S2). The authors say some scaling laws are analytic estimates and one is speculative; validated numerically up to a modest component count. Missing: a proof of the scaling laws and a count of metastable states.
- type: scaling law for phase count
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: for many-component mixtures, the number of metastable states, the magnitude of the energy barriers between them and whether droplets nucleate in a hierarchy are not known; this decides whether a mixture can be driven to form chosen droplet types independently.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: open
- detail: S2 discussion lists these as open questions. Missing: any theorem on the count of local minima of the multi-phase free energy, or nucleation barriers between them.
- type: missing count of metastable states
- used: not used outside the field
- mark: in source
- source: S2

### R: Probabilistic phase diagrams: if the parameters of an assessed Gibbs energy model (Redlich-Kister polynomials in the compound energy formalism) have a joint distribution from Markov chain Monte Carlo, then sampling gives the distribution of phase diagrams and, at any composition-temperature-pressure point, the probability that each phase is stable, the distribution of phase fractions, composition, activity and Gibbs energy, for any number of components.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: partial
- detail: Paulson et al. 2019 (S3), demonstrated on copper-magnesium only; the authors plan ternary and higher systems and use inside inverse design. Missing: coverage guarantees (the true phase is stable with the stated probability), and treatment of model-form error, which sampling of parameters does not capture.
- type: uncertainty propagation
- used: used in the open-source assessment tool ESPEI for the copper-magnesium example
- mark: in source
- source: S3

### R: Open: a bound on the error of extrapolating assessed binary Gibbs energies to ternary and higher systems (CALPHAD extrapolation). Extrapolation is correct for a quaternary alloy only under specific conditions in one 2018 analysis (as reported), and multi-principal-element alloys need large extrapolations.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: open
- detail: from search summaries (S4), not read: Gorsse and Senkov 2018; a 2020 review states uncertainty in CALPHAD predictions has rarely been treated rigorously. Missing: a theorem or a calibrated bound, even for the Muggianu or Kohler interpolation formulas.
- type: missing extrapolation guarantee
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: the relation between uncertainty in density functional energies and uncertainty in assessed phase boundaries. Atomistic data are used to calibrate the phase models, yet few studies connect the two uncertainties.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: open
- detail: from a search summary of the 2020 review (arXiv 2009.13557), S4, not read. Missing: a propagation rule with a bound from first-principles error to phase diagram error (see V-200).
- type: missing error propagation
- used: not used outside the field
- mark: in source
- source: S4

### R: Lee-Yang circle theorem: for a ferromagnetic Ising model (equivalently a lattice gas with attractive pair interaction) the zeros of the partition function in the complex magnetic-field or fugacity variable all lie on the unit circle; therefore the free energy is analytic for real nonzero field and a phase transition can occur only at zero field (the real axis point where the zeros accumulate).
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: proven
- detail: Lee and Yang 1952; Ruelle and others for generalisations (from memory, not read). Missing: any analogue for molecular fluids with realistic repulsive-attractive interactions.
- type: location of partition function zeros
- used: used as a model for experiments that measure zeros
- mark: own
- source: prior

### R: Henderson uniqueness and the inverse problem in statistical mechanics: for a classical fluid with pair interactions at a given temperature and density, the pair correlation function determines the pair potential uniquely (up to the usual constant); existence of a potential for a given correlation function (v-representability) is proved for lattice gases (Chayes, Chayes, Lieb 1984) and is open for general continuum fluids.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: partial
- detail: Henderson 1974; Chayes, Chayes, Lieb 1984 (from memory, not read). Missing: the continuum existence theorem and a stable algorithm that returns a short-range potential for a wanted structure.
- type: uniqueness and partial existence theorem
- used: used in coarse-graining by iterative Boltzmann inversion
- mark: own
- source: prior

### R: Open: necessary and sufficient conditions for a function to be the pair correlation function (or structure factor) of a point process or a classical fluid at a given density. Known necessary conditions are non-negativity of the structure factor and a family of positivity constraints on g(r); sufficiency is open, which blocks designing particles for a specified structure.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: open
- detail: from memory (Yamada, Torquato and coworkers). Missing: a characterisation of realisable pair correlation functions, even in one dimension.
- type: missing realisability criterion
- used: not used outside the field
- mark: own
- source: prior

### R: Virial series: the density expansion of the pressure of a classical gas with a stable, finite-range pair interaction converges for a density below an explicit radius that is bounded below in terms of the interaction (Penrose 1963, Ruelle 1963; improvements by Lebowitz and Penrose 1964 and by later authors); whether the radius reaches the liquid-vapour critical density, or what limits it, is not known.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: partial
- detail: from memory, not read, and I do not know the best current numerical constant. Missing: a convergence radius that matches the physics for any realistic fluid, and error bounds for a truncated series used in equations of state.
- type: convergence radius lower bound
- used: used in the virial equation of state in textbook form
- mark: own
- source: prior

### R: Open: the nature of melting of two-dimensional hard disks. Numerical simulation indicates a first-order liquid-hexatic transition followed by a continuous hexatic-solid transition, against the Kosterlitz-Thouless-Halperin-Nelson-Young prediction of two continuous transitions; no proof of either scenario exists, although the Mermin-Wagner type theorem excludes continuous symmetry breaking in two dimensions.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: open
- detail: from memory (Bernard and Krauth 2011 for simulation). Missing: a rigorous proof of any phase transition for hard disks, the simplest continuum model of a crystal.
- type: open phase-transition problem
- used: not used outside the field
- mark: own
- source: prior

### R: Gibbs-Duhem consistency is necessary but not sufficient: any set of isothermal vapour-liquid equilibrium data for a binary mixture must satisfy the Gibbs-Duhem equation, which gives the area test (the integral of the log ratio of activity coefficients over the composition range must vanish) and the point test; passing them does not prove that the data are correct and no sufficient test exists.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: proven
- detail: Redlich and Kister 1948, Van Ness 1970 (from memory, not read). Missing: a consistency test for multicomponent and associating mixtures that is sufficient given the model class, as needed for V-101 (provably consistent property models).
- type: necessary consistency condition
- used: used to screen published data
- mark: own
- source: prior

## Link hints
- Inverse phase design with V-623: storing several target structures in one suspension is a many-phase design problem; the semidefinite program is the tool and global stability the missing piece.
- Inverse phase design with V-360: one stock mixture that grows any of many stored structures needs interactions designed for several coexisting phases.
- Henderson uniqueness and the realisability open problem with V-050: interaction rules for a single target crystal are an inverse problem whose existence side is open.
- Henderson uniqueness with V-012: patchy particle design to one chosen crystal is an inverse problem of the same type.
- Certificate of global stability with V-624: macroscopic crystals from programmed particles need the target phase to be the global minimum, not a metastable one.
- Probabilistic phase diagrams with V-200: finite-temperature phase diagrams from chemistry need a stated probability that a phase is stable.
- Extrapolation bound with V-029: heat-treatment schedules with a proved target phase mix depend on correct multicomponent phase boundaries.
- Gibbs-Duhem and consistency with V-101: provably consistent property models are exactly models that satisfy such conditions by construction.
- Metastable-state count with V-051: multi-step assembly into finite structures with provable yield is limited by the number and barriers of metastable states.
- Many-component multistability with V-627: independently addressable droplets suggest designs for held non-equilibrium steady states of several assemblies.
- Error propagation from density functional energies with V-199: a list of every crystal form of a drug molecule needs the phase-stability error from energy errors.

## Impressions
The inverse-design results (semidefinite program with an infeasibility certificate; the designed-versus-metastable question; the realisability of pair correlations) are the most useful ones: they are constructions for things that would be built (mixtures, particles) and they are posed in convex-optimisation language that a prover could check. The many-component phase-count scaling is a clean statement with numerical evidence that lacks a proof. The rigorous fluid results (Lee-Yang, virial, hard disks) are old results or old open problems that have not travelled outside mathematical physics. A caution: the S1 relaxation changes the problem, so what is proved is a statement about the relaxed model, not the real fluid.

## Not covered
Thermodynamics of electrolyte solutions and polyelectrolyte complexes, equations of state for associating fluids (SAFT), glass transition and metastability theory, spinodal decomposition kinetics (Cahn-Hilliard well-posedness), critical phenomena and renormalisation group (not rigorous), nucleation theory beyond Becker-Doring, and high-pressure phase diagrams.
