# CHEM.physical: Physical chemistry (result pass)

## Before reading
Physical chemistry theory has six result families. (1) Kinetics: exact statements about rates of rare events (Eyring-Kramers law, transition path theory), about reduction of reaction networks with proved error, and about thermodynamic consistency of mechanisms. (2) Thermodynamics and phase equilibria: stability of phases as a convexity statement, low-temperature phase diagrams determined by ground states (Pirogov-Sinai theory), reliable global computation of phase equilibria, and the sample cost of free-energy estimates. (3) Computational spectroscopy: exact constraints (sum rules, Kramers-Kronig relations) and the hardness of exact vibronic spectra. (4) Electrochemistry: exact screening sum rules for electrolytes, stability diagrams as convex hulls, Marcus theory, passive-circuit realisability of impedance. (5) Electronic structure and learned potentials: complexity limits on the universal energy functional, exact constraints on approximate functionals, convergence theory of coupled cluster, nearsightedness of electronic matter, and the completeness of structural descriptors for learned force fields. (6) Photochemistry: structure of electronic-state crossings, rigorous surface hopping, and the Woodward-Hoffmann symmetry selection rules. Note on method: the web search budget of this session ran out before this unit began, so I found no pages by search. I read six pages directly from addresses I already knew (three arXiv papers, three Wikipedia pages). Leaves marked "from memory" were not checked. Already held and not repeated: reaction network theory leaves (RP-335, RP-386 to RP-391), cost of fault-tolerant quantum chemistry (RP-701), quantum Gibbs sampling (RP-645), sampling error of molecular simulation (PHY-038).

## Sources
- S1 | https://arxiv.org/pdf/0712.0483 (Schuch and Verstraete, "Computational complexity of interacting electrons and fundamental limitations of density functional theory", Nature Physics 2009) | read in full: partly. Read: abstract, introduction, the statement of the main theorem and its argument, the start of the reduction chain, and part of the supplementary construction (exactly solvable Kronig-Penney lattice). Not read: the later gadgets in full | complexity of the universal functional | new leaves: 1
- S2 | https://arxiv.org/pdf/2001.11696 (Pozdnyakov, Willatt, Bartok, Ortner, Csanyi, Ceriotti, "On the completeness of atomic structure representations", PRL 2020) | read in full: yes for the main text (introduction, counterexample construction, discussion of global properties and remedies); supplementary information not read | descriptors for learned potentials | new leaves: 1
- S3 | https://arxiv.org/pdf/2302.14770 (Nigam, Pozdnyakov, Huguenin-Dumittan, Ceriotti, "Completeness of atomic structure representations", 2024) | read in full: partly. Read: abstract, introduction opening, and appendices on methods. Not read: the main theorems | which descriptors are complete | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/Conical_intersection | read in full: yes | seams, branching space, symmetry classes | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Woodward%E2%80%93Hoffmann_rules | read in full: partly. Read: introduction, history, the statement of the rule, the exceptions section; not the worked examples | symmetry selection rules | new leaves: 1
- S6 | https://en.wikipedia.org/wiki/Chemical_reaction_network_theory | read in full: partly. Read: the passages on steady states, stability, deficiency zero theorem, the L1-contraction theorem and the reference list on injectivity | stability results for reaction networks | new leaves: 1
- S7 | no search pages (search budget exhausted) | read in full: not applicable | the remaining leaves come from memory and are marked | new leaves: 19

Overturned by pages: S2 overturns a belief I held and the field held until 2020: that three-body descriptors (distance and angle histograms around an atom) identify an atomic environment uniquely. Counterexamples exist, and for four or more neighbours a family of degenerate environments exists with codimension 2 in configuration space, so models built on 3-body (or 4-body) features cannot distinguish them. S5 also reminds me that Woodward and Hoffmann claimed their rules have no violations, while the page says the rules predict only barriers from orbital symmetry and all known apparent violations are asynchronous mechanisms in which each step obeys the rules; it also notes that a mathematically equivalent statement (N + A is odd) holds, with a proof cited.

## Result leaves
### R: Eyring-Kramers law: for diffusion over a potential with two wells separated by a saddle, with small noise strength epsilon, the mean escape time from a well is 2 pi over the unstable-direction rate times the square root of the ratio of Hessian determinants (well over saddle) times exp(barrier height over epsilon), with relative error vanishing as epsilon goes to zero. With several wells the exit rates give a Markov chain between wells.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Kramers 1940 (formal); proved rigorously by Bovier, Eckhoff, Gayrard, Klein 2004 (potential-theoretic method), from memory, not read. Missing: versions for non-gradient (driven) systems, for high dimension with explicit constants, and for systems where the saddle is flat or degenerate.
- type: asymptotically exact rate formula
- used: used in kinetic Monte Carlo and transition state theory justification
- mark: own
- source: prior

### R: Transition path theory: for a Markov process the committor (the probability to reach product before reactant) solves a boundary value problem and gives exact formulas for the reactive current, the rate of reaction, and the distribution of reactive trajectories, with no assumption of a single reaction coordinate.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: E and Vanden-Eijnden 2006 (from memory, not read). Missing: efficient committor estimation in high dimension with error guarantees.
- type: exact characterisation
- used: used with learned committors in rare-event simulation
- mark: own
- source: prior

### R: A procedure that, from one starting molecule or reaction mixture, returns every elementary reaction below a stated energy barrier (the full reaction network to that depth) with a guarantee of completeness does not exist. Existing explorers (force-biased, growing string, graph-based enumeration) have no proof they find all low-barrier paths.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: From memory; no page read. A precise form: given a potential energy surface from a stated electronic model, find all minima within an energy window and all saddle points connecting them below a barrier. Missing: any complete method; the problem of enumerating all stationary points of a general smooth function has no polynomial guarantee, and even deciding whether a given point is a global minimum is hard in general.
- type: missing algorithm with completeness guarantee
- used: not used outside the field
- mark: own
- source: prior

### R: Quasi-steady-state and timescale reduction: for a reaction network with fast and slow species, the Tikhonov-Fenichel theorem proves that trajectories stay within order epsilon of the slow manifold, so the reduced model (with fast species set to their steady values) has error of order epsilon uniformly on finite time intervals; for networks that are not given in a fast/slow form no method produces a reduction with a computable error bound.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: Tikhonov 1952, Fenichel 1979 (from memory). Missing: automatic reduction with a bound for large mechanisms (combustion, atmospheric chemistry), where heuristics (computational singular perturbation, level of importance) have no guarantee.
- type: reduction theorem
- used: used in enzyme kinetics (Michaelis-Menten) and in mechanism reduction heuristics
- mark: own
- source: prior

### R: Stability results for mass-action networks: for networks of deficiency zero that are weakly reversible, a Lyapunov function in free-energy form exists whatever the rate constants (deficiency zero theorem); for networks whose reactions are of the form n_k A_i giving products with a conserved weighted total, the weighted L1 distance between two solutions with the same total decreases monotonically.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Feinberg 1987 and the contraction theorem, as stated on S6 (the page gives both statements). Missing: Lyapunov functions with a design role for networks of positive deficiency.
- type: stability certificate independent of rate constants
- used: used for qualitative mechanism analysis
- mark: in source
- source: S6

### R: Degree of rate control and the energetic span: the degrees of rate control of all elementary steps sum to one (a summation theorem like that of metabolic control analysis), and for a single catalytic cycle the exact steady-state turnover rate is a closed function of the cycle's intermediates and transition-state energies, dominated by the energetic span between the turnover-determining intermediate and transition state.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Campbell 1994; Kozuch and Shaik 2011 (from memory, not read); the exact formula is the single-cycle case of the spanning-tree steady-state formula. Missing: branched networks with exact bounds on how a given intermediate energy error changes the rate.
- type: exact formula for steady-state rate
- used: used in computational catalysis
- mark: own
- source: prior

### R: Pirogov-Sinai theory: for a lattice model with finite-range interaction (such as a cluster-expansion alloy model) at low temperature, the stable phases are the stable ground states of an effective Hamiltonian (the ground-state energies plus corrections from small excitations), and phase boundaries are the lines where these effective energies cross, provided the ground states are finitely many and periodic.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: proven
- detail: Pirogov and Sinai 1975, Zahradnik 1984 (from memory, not read). Missing: quantitative accuracy bounds at moderate temperature, and a computable ground-state search with a certificate for interactions of realistic range (the general ground-state problem for lattice models is undecidable for some interaction sets, see RP-313 for the tiling analogue).
- type: low-temperature phase diagram theorem
- used: not used outside mathematical physics
- mark: own
- source: prior

### R: Reliable global phase equilibrium computation: for common activity-coefficient models (NRTL, UNIQUAC, UNIFAC-type) the tangent-plane stability test and the minimisation of the Gibbs free energy can be solved to a guaranteed global solution by interval methods or branch-and-bound with convex underestimators, finding all stationary points of the tangent-plane distance.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: proven
- detail: Stadtherr and coauthors (interval Newton, 1990s); McDonald and Floudas 1995; Floudas and coauthors (from memory, not read). Missing: scaling to many components and to equations of state with association terms, and use inside process simulators in place of local solvers that can miss phases.
- type: global optimisation with certificate
- used: little; process simulators mostly use local methods
- mark: own
- source: prior

### R: Cost of free-energy estimation: the exponential-average estimator of a free-energy difference from nonequilibrium work values needs a number of samples growing like exp(dissipated work / k_B T), and the Bennett acceptance ratio estimator is the asymptotically minimum-variance estimator from forward and reverse work.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: proven
- detail: Jarzynski 2006 (convergence of exponential averages) and Bennett 1976 (from memory, not read). Missing: sample bounds for estimators that use learned flows or biased sampling, which promise much better scaling.
- type: sample-complexity law
- used: used in alchemical free-energy calculation
- mark: own
- source: prior

### R: Becker-Doring equations (nucleation as a chain of single-molecule attachment and detachment): solutions exist and are unique, and in the subcritical regime they converge to an equilibrium; for supersaturated systems the long-time coarsening of large clusters is characterised in limiting regimes; a theorem predicting the whole size distribution of nuclei formed in a given process (as needed to guarantee a narrow particle size) is missing.
- topic: CHEM.physical.thermodynamics-and-phase-equilibria
- status: partial
- detail: Ball, Carr, Penrose 1986; Niethammer 2003 (from memory, not read). Missing: a rigorous link between the kinetic model and the width of the final distribution under controlled temperature or addition schedules.
- type: well-posedness plus partial asymptotics
- used: used in nucleation modelling
- mark: own
- source: prior

### R: Sum rules and dispersion relations as certificates for computed spectra: any computed absorption spectrum of an N-electron system must have integrated oscillator strength N (Thomas-Reiche-Kuhn sum rule), and the real and imaginary parts of the response must be related by the Kramers-Kronig relations; they hold exactly for the exact Hamiltonian and are violated in predictable ways by truncated basis sets and approximate methods.
- topic: CHEM.physical.computational-spectroscopy
- status: proven
- detail: Standard quantum mechanics (from memory). Missing: error bounds on the spectrum that convert a sum-rule violation into a bound on the error of a peak position or intensity.
- type: exact constraint
- used: used as checks
- mark: own
- source: prior

### R: Vibronic spectra: in the harmonic model with a displacement and a rotation of the normal modes between electronic states, exact Franck-Condon factors are given by matrix functions of hafnian or permanent type, so exact computation is #P-hard in the worst case, while the full spectrum can be sampled by Gaussian boson sampling on a photonic device.
- topic: CHEM.physical.computational-spectroscopy
- status: partial
- detail: Huh, Guerreschi, Peropadre, McClean, Aspuru-Guzik 2015 (from memory, not read, and I am not certain of the exact hardness statement for single factors versus the whole spectrum). Missing: classical algorithms with an error bound for spectra of large flexible molecules, and a clear statement of what is hard for classical machines on realistic cases.
- type: complexity statement
- used: not used outside the field
- mark: own
- source: prior

### R: Spin-dynamics simulation for nuclear magnetic resonance: the exact simulation of n coupled spins costs exponentially in n, but if the coupling graph has bounded degree and the pulse sequence is short, the propagator is well approximated within a restricted state space whose size grows polynomially; a rigorous bound on this restriction error for realistic molecules is not known.
- topic: CHEM.physical.computational-spectroscopy
- status: open
- detail: From memory (Kuprov's restricted state-space methods are heuristic). Missing: Lieb-Robinson style bounds specialised to NMR Hamiltonians that bound the error of a restricted state space.
- type: missing error bound
- used: used in software
- mark: own
- source: prior

### R: Exact conditions on electrolytes: in an ionic fluid with screening the second moment of the charge-charge correlation function is fixed exactly (Stillinger-Lovett sum rule), and for the primitive model Debye screening has been proved in specified lattice and continuum versions; the Debye-Huckel limiting law is the exact limit at vanishing density.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: Stillinger and Lovett 1968; Brydges and Federbush 1980 (from memory, not read). Missing: exact statements at the concentrations of battery electrolytes (molar), where ion pairing, clusters and collective motion dominate; the strong-coupling regime lacks theorems.
- type: sum rule and limiting law
- used: used to test electrolyte models
- mark: own
- source: prior

### R: Pourbaix stability as a convex hull: the stable phases of a material in water as a function of electrode potential and pH are given by the lower convex hull of free energies in the extended (composition, potential, pH) space after a Legendre transform; given the energies the diagram is exact and computed by linear programming.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: Thermodynamics (Pourbaix 1938), from memory. Missing: energies for solvated ions to chemical accuracy; kinetics (what forms in practice) is not in the diagram.
- type: exact stability construction
- used: used in materials databases
- mark: own
- source: prior

### R: Marcus theory: when the solvent responds linearly (Gaussian fluctuations of the energy gap), the free energy curves of reactant and product are parabolas of equal curvature, and the rate of electron transfer is exactly exp(-(reorganisation energy + driving force)^2 / (4 reorganisation energy k_B T)), with an inverted region at large driving force.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: Marcus 1956; exact within the linear response model (from memory, not read). Missing: bounds on the departure from linear response at an electrode, where electrons come from a continuum of levels (Marcus-Hush-Chidsey), and computation of the reorganisation energy with a stated error.
- type: exact rate formula in a model class
- used: yes
- mark: own
- source: prior

### R: Realisability of impedance spectra: a measured electrochemical impedance is the response of a passive linear system only if it is a positive-real function; every positive-real rational function can be realised by a network of resistors, capacitors, inductors (Brune 1931, Bott-Duffin 1949), and any admissible spectrum has infinitely many equivalent circuits (Foster and Cauer forms). Kramers-Kronig consistency is a necessary test of data validity.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: From memory. Missing: a procedure that picks, among equivalent circuits, the physically meaningful one, with a guarantee; and inversion from impedance to distribution of relaxation times with error control (this inversion is ill-posed).
- type: realisability theorem
- used: used implicitly; equivalent-circuit fitting is common and often over-interpreted
- mark: own
- source: prior

### R: Complexity of the universal density functional: computing the universal functional F[rho] of density functional theory to polynomial accuracy in the number of electrons is QMA-hard (the quantum analogue of NP), because finding the ground-state energy of the two-dimensional Hubbard model with local magnetic fields is QMA-complete and can be reduced to Hubbard through a chain of perturbation-theory gadgets, then to continuum electrons. Hence an efficiently computable exact functional would give QMA = P.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: proven
- detail: Schuch and Verstraete 2009 (S1). The authors stress that constant accuracy suffices for much of practice, so this does not condemn practical functionals. Missing: complexity results for the accuracy actually needed (chemical accuracy at fixed system class), and for restricted classes such as weakly correlated closed-shell molecules.
- type: hardness result
- used: not used outside theory
- mark: in source
- source: S1

### R: Exact constraints on approximate energy functionals: the Lieb-Oxford bound limits how negative the exchange-correlation energy can be in terms of the integral of density to the 4/3 power; the exact energy as a function of fractional electron number or spin is piecewise linear (flat-plane condition), a property violated by common approximations (delocalisation error), and the SCAN functional was built to satisfy 17 known exact constraints. No functional is known that satisfies all exact constraints and is accurate for bond breaking, charge transfer and strong correlation together.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: open
- detail: Lieb and Oxford 1981; Perdew, Parr, Levy, Balduz 1982; Cohen, Mori-Sanchez, Yang 2008; Sun, Ruzsinszky, Perdew 2015 (all from memory, not read). Missing: an actual functional, or a proof that finitely many local constraints cannot suffice.
- type: constraint satisfaction target
- used: constraint-based functionals widely used
- mark: own
- source: prior

### R: Coupled cluster theory has a rigorous numerical analysis: the coupled cluster equations are locally strongly monotone near a ground state with a spectral gap, which gives existence and local uniqueness of the solution and quasi-optimal error estimates for truncated excitation spaces (including truncation by excitation rank).
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: partial
- detail: Schneider 2009; Rohwedder 2013; Rohwedder and Schneider 2013 (from memory, not read). Missing: explicit constants that connect to a one kilocalorie per mole target, and statements for transition-metal and strongly correlated cases, where the gap is small and single-reference coupled cluster fails.
- type: error theory
- used: used as support for the method's trustworthiness
- mark: own
- source: prior

### R: Nearsightedness of electronic matter: for insulators and for systems at finite temperature, the electron density at a point changes by an amount that decays (exponentially in the insulating case) with the distance of a perturbation of the potential, so local properties depend only on a nearby neighbourhood up to a controlled error; the statement fails for metals at zero temperature and is the justification for finite-range learned potentials and linear-scaling electronic structure.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: proven
- detail: Kohn 1996; Prodan and Kohn 2005 (from memory, not read). Missing: explicit decay length in terms of gap and temperature for realistic systems; a treatment of long-range electrostatics and charge transfer that needs non-local descriptors, which is the gap behind a single learned potential for all of chemistry.
- type: locality theorem
- used: used to justify cutoffs
- mark: own
- source: prior

### R: Atom-centred descriptors are not complete: for four or more neighbouring atoms there are pairs of environments that cannot be superimposed by rotation, reflection and relabelling, yet have identical lists of distances and angles (identical 3-body correlations, equivalently power spectrum), forming a degenerate family of codimension 2 in configuration space; three or fewer neighbours are identified by 3-body features. Models using 3-body features (symmetry functions, SOAP power spectrum, MBTR, FCHL) cannot give different outputs for such pairs, and near-degenerate environments hurt learning efficiency in numerical tests on methane. Atom-density correlations of all orders are provably complete, and a construction based on triplets of particles gives complete descriptors with finite correlation order.
- topic: CHEM.physical.machine-learned-interatomic-potentials
- status: partial
- detail: Pozdnyakov and coauthors 2020 (S2) for the counterexamples and the sharpness claims (items for 3 or fewer neighbours, codimension 2 for 4 or more); Nigam and coauthors 2024 (S3, abstract and methods only) for the complete construction. A 2-body counterexample to completeness of the set of all atom-centred distance lists is given in the supplementary information, not read. Missing: tight bounds on the codimension of degenerate sets and on the multiplicity; theory of how near-degeneracy limits sample efficiency.
- type: impossibility for a descriptor class, plus completeness construction
- used: it changed descriptor design (higher body orders, ACE, equivariant networks)
- mark: in source
- source: S2

### R: Conical intersections: two electronic energy surfaces of a polyatomic molecule (three or more atoms) generically touch at a seam of dimension 3N - 8 (N atoms), the energy splitting being lifted to first order in a two-dimensional branching plane spanned by the difference of the gradients and the non-adiabatic coupling vector; the wave function changes sign around a loop encircling the seam (geometric phase); in diatomics there is no cone, only avoided crossings. Intersections are classified as symmetry-required, accidental symmetry-allowed and accidental same-symmetry. For rigorous dynamics, wave packets passing through energy-level crossings have been analysed with proved transition probabilities (Hagedorn 1994, from memory).
- topic: CHEM.physical.photochemistry
- status: proven
- detail: S4 states the geometry, dimension count and classification; the sign change is from memory (Longuet-Higgins 1975), and the 1929 non-crossing rule (von Neumann and Wigner) as the origin of the two-dimensional branching space is also from memory. Missing: algorithms that find all low-energy seams of a given molecule with a guarantee (S4 says efficient searches exist for same-symmetry intersections, no completeness is claimed).
- type: geometric theorem
- used: yes, as the standard picture for ultrafast decay
- mark: in source
- source: S4

### R: Surface hopping justification: the fewest-switches surface hopping algorithm for non-adiabatic dynamics can be derived as an asymptotic limit of the quantum dynamics (frozen Gaussian approximation combined with a hopping rule), with Landau-Zener probability for a linear crossing.
- topic: CHEM.physical.photochemistry
- status: partial
- detail: Lu and Zhou 2018 (Mathematics of Computation; from memory, not read). The derivation does not cover decoherence, which is known to be a failure of standard surface hopping. Missing: error bounds in the physically relevant regime and rigorous treatment of the many-body (condensed phase) case.
- type: asymptotic justification of an algorithm
- used: surface hopping is used in practice for photochemistry simulation
- mark: own
- source: prior

### R: Time-dependent density functional theory: the Runge-Gross theorem proves that, for a fixed initial state, the time-dependent density determines the potential uniquely; and the adiabatic approximation (kernel with no memory) cannot produce double excitations, a limit that affects states of mixed character in photochemistry.
- topic: CHEM.physical.photochemistry
- status: proven
- detail: Runge and Gross 1984; Maitra, Zhang, Cave, Burke 2004 (from memory, not read). Missing: memory kernels that are exact in a stated class, or any proven error bound for the computed excitation energies of large molecules.
- type: existence theorem plus no-go
- used: widely used as a method (linear response TDDFT)
- mark: own
- source: prior

### R: Woodward-Hoffmann rules: for a ground-state pericyclic reaction the process is symmetry-allowed if and only if the number of electron pairs N plus the number of antarafacial components A is odd; photochemical processes reverse the rule. The rule follows from conservation of orbital symmetry in model Hamiltonians and is equivalent to the statement about aromatic (Hueckel or Moebius) transition states. It predicts barrier heights from symmetry only: strain or sterics can override an allowed route, and apparent violations are asynchronous mechanisms whose individual steps obey the rule.
- topic: CHEM.physical.photochemistry
- status: proven
- detail: Woodward and Hoffmann 1965 and 1969; the page cites a proof of the equivalence of the two forms. Statement and exceptions read on S5. Missing: a rule or theorem for polar and stepwise processes giving the same quality of prediction, and an automatic classifier of which routes a proposed reaction can take (useful to a synthesis planner).
- type: selection rule from symmetry
- used: yes, throughout organic chemistry teaching and synthesis planning
- mark: in source
- source: S5

## Link hints
- Complexity of the universal functional with V-202: no single efficient exact functional exists unless QMA equals P, so the target "one approximate formula for bond breaking, charge transfer and strongly correlated systems" has to be about approximations with weaker guarantees.
- Exact functional constraints with V-202 and V-004: a functional that satisfies the flat-plane and sum conditions is the concrete open object.
- Coupled cluster error theory with V-004: 1 kcal/mol for transition-metal chemistry needs explicit constants in the error estimates.
- Descriptor incompleteness with V-196: a single learned stand-in across the periodic table needs complete descriptors; the degenerate-environment result tells where models silently fail.
- Nearsightedness with V-196 and V-198: locality justifies cutoffs but not charge transfer or long-range electrostatics in electrolytes.
- Stillinger-Lovett and Debye-Huckel statements with V-198 and V-197: test conditions for electrolytes designed by computer.
- Conical intersection geometry with V-201: simulations through crossings in large molecules in solution.
- Surface hopping justification with V-201: error bounds for non-adiabatic simulation.
- Woodward-Hoffmann with V-209 and V-210: synthesis planning that returns routes a chemist can run needs symmetry-allowed step classes.
- Eyring-Kramers and transition path theory with V-197 and V-195: rates from simulation and mapping the full reaction network.
- Reliable phase equilibrium computation with V-200: finite-temperature phase diagrams without missed phases.
- Pirogov-Sinai theory with V-200 and V-005: low-temperature phase diagrams determined by ground states, and a guarantee that no more stable form was missed.
- Sum rules with V-203: spectra of large flexible molecules that match experiment without fitting, using exact certificates.
- Pourbaix convex hull with V-197: electrode simulation at a chosen voltage and acidity.

## Impressions
The most transferable results are the descriptor-incompleteness theorem and the exact-constraint family: they tell a builder of learned or approximate methods exactly where a model class must fail, in a form that can be checked by machine. The Eyring-Kramers and transition path results give exact rates, which is the right target for comparing simulations. The leaves with no guarantee at all (completeness of reaction exploration, certified reduction of large mechanisms, error bounds for restricted-space spin simulation) are open and precisely stated, which makes them candidate targets. I could not run searches, so the recency of the list is weaker than for the other units.

## Not covered
Electronic structure algorithms beyond complexity and convergence (density matrix renormalisation, quantum Monte Carlo sign problem); molecular dynamics integrators; solvation theory (integral equations, Born model); rotational and vibrational spectroscopy line-shape theory; spin chemistry; atmospheric chemistry kinetics; femtochemistry experiments.
