# CHEM.physical.reaction-kinetics-and-mechanisms: Reaction kinetics and mechanisms (result pass)

## Before reading
This topic produces five families of result. (1) Dynamics of mass-action networks (the rate equations of a mixture of reacting molecules): which networks must settle to one steady state, which can have several, which can oscillate, and which keep every concentration away from zero. This is the part with named open conjectures. (2) Realisation: which target dynamics can be produced by a network of real, mass-action reactions, and how to find one. This is the "designed chemistry" side, and it connects to molecular programming. (3) Rare-event theory: when a trajectory is trapped in a well and rarely hops, how to turn that into jump rates with proved error (transition state theory with a recrossing-free surface, quasi-stationary distributions). (4) Stochastic networks: limits as molecule numbers grow, separation of time scales, and what cannot be computed exactly. (5) Thermodynamic consistency: how the wiring of a network fixes the forces that drive it, and how to coarse-grain without breaking the second law. Already held in the tree (not repeated): Eyring-Kramers, transition path theory, Tikhonov reduction, deficiency zero, degree of rate control, absolute concentration robustness, product-form stationary distributions, the large-volume limit, Wegscheider conditions, identifiability, Petri-net reachability, and the general global attractor conjecture (RP-1166). I looked for what those leaves leave out: multistationarity, realisation, oscillation, recrossing-free dividing surfaces, mixed stochastic/deterministic thermodynamics, and the newest progress on the attractor conjecture.

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/2007.00719 (Esposito, "Open questions on nonequilibrium thermodynamics of chemical reaction networks", 2020) | read in full: yes (the whole text, short perspective) | open challenges: mixed stochastic/deterministic descriptions, coarse-graining, cost of chemical computation | new leaves: 4
- S2 | https://arxiv.org/pdf/1901.02544 (Craciun, "Polynomial dynamical systems, reaction networks, and toric differential inclusions", 2019) | read in full: partly. Read: abstract, introduction, section 2 (E-graphs and the stated open problems), the definition of toric differential inclusions, the statement of Theorem 4.1, and the closing discussion. Not read: proofs of sections 3 and 4 | persistence, permanence and global attractor conjectures | new leaves: 2
- S3 | https://arxiv.org/html/2609.24553 (Wiuf, "A proof of the Global Attractor Conjecture in a special case", September 2026; the paper says it is AI assisted) | read in full: partly. Read: abstract and the introduction (list of known special cases, the dichotomy proposition, the statement of the plan). Not read: the proofs and examples | newest progress on the attractor conjecture | new leaves: 1
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9574932/fullTextXML (Ismail, Chantreau Majerus, Habershon, "Graph-driven reaction discovery: progress, challenges, and future opportunities", 2022) | read in full: partly. Read: abstract, the introduction on reaction networks, the theory outline, the section "Challenges to reaction-discovery simulations" up to the machine-learning accuracy discussion, and the conclusions. Not read: the worked applications, the later challenge subsections | accuracy and completeness of computed mechanisms | new leaves: 2
- S5 | https://arxiv.org/pdf/1205.5524 (Goutsias and Jenkinson, "Markovian dynamics on complex reaction networks", review, 2012) | read in full: partly. Read: abstract, table of contents, introduction opening, section IX (outlook, all five parts) and section X (conclusion). Not read: sections II to VIII | what stays unsolved for stochastic networks | new leaves: 1
- S6 | https://arxiv.org/pdf/1108.5238 (Joshi and Shiu, "Atoms of multistationarity in chemical reaction networks", 2013) | read in full: partly. Read: abstract, introduction, the definitions of open flow reactors, the statements of the lifting and atom theorems, the classification count, the question list. Not read: the proofs | which networks can have several steady states | new leaves: 3
- S7 | arXiv abstract pages, read via the arXiv query interface: 2303.03960 (connectedness of multistationarity regions), 1810.05574 (multistationarity in structured networks), 2407.01760 (fully open networks), 1905.10599 (uniform boundedness for reaction-diffusion with mass dissipation) | read in full: no (abstract only) | recent progress statements | new leaves: 4
- S8 | no page (from memory, marked own) | read in full: not applicable | the remaining leaves | new leaves: 6

Overturned by pages: S3 and S2 together correct a loose impression I had from the parent note and RP-1166: the Global Attractor Conjecture is still treated as open in a September 2026 preprint that lists only four proved special cases (single linkage class, strongly endotactic, stoichiometric dimension at most three, first-order endotactic) and does not cite the 2015 general claim as settled. S6 overturned a belief that multistationarity classification was only partly systematic: for fully open flow reactors it is closed under "atoms" and fully enumerated for two-reaction bimolecular networks. S4 gave a number I would not have guessed so large: a 5 kilojoules per mole error in a barrier already changes a rate by a factor of 0.13 to 7.5 at 300 K, and machine-learned barrier predictors in the reaction-discovery literature reach only about 3 to 4 kilocalories per mole.

## Result leaves
### R: Global Attractor Conjecture for complex balanced mass-action networks with several linkage classes, under two structural conditions on the reachable siphons (sets of species that can all vanish together): then every positive trajectory converges to the single positive steady state in its conserved-quantity class. The argument uses at most one boundary steady state per prescribed zero set, plus an explicit Chetaev function (a function that grows near a boundary point and so repels trajectories) on the network obtained by freezing the surviving species.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: Wiuf, September 2026, preprint, stated to be AI assisted, not refereed; I read only the abstract and introduction. Earlier proved cases per S3: single linkage class (Anderson 2011), strongly endotactic networks (Gopalkrishnan, Miller, Shiu), stoichiometric dimension at most three (Craciun, Nazarov, Pantea; Pantea), first-order endotactic networks. Missing: the general case, and independent checking of the new conditions.
- type: stability theorem under structural hypotheses
- used: not used outside the field
- mark: in source
- source: S3

### R: Extended Persistence and Permanence Conjectures: for a weakly reversible mass-action network (every reaction lies on a cycle of reactions) whose rate constants vary arbitrarily with time between two fixed positive bounds, no concentration approaches zero (persistence), and in fact all concentrations eventually stay inside one fixed compact positive region (permanence).
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: Stated as the key open problems in S2; the persistence statement for fixed constants would imply the attractor conjecture. Proved in two dimensions (persistence) and three dimensions for the attractor case (Craciun, Nazarov, Pantea 2013); the general case remains open. Missing: any proof that the variable-constant version holds in four or more species.
- type: robustness conjecture for networks driven by uncontrolled external factors
- used: not used outside the field
- mark: in source
- source: S2

### R: Embedding in toric differential inclusions: any weakly reversible network with time-varying rate constants, indeed any polynomial dynamical system generated by a weakly reversible graph of exponent vectors, has trajectories that are trajectories of a piecewise-constant differential inclusion built from a polyhedral fan (the toric differential inclusion), whose velocity cone always points away from the boundary of the positive orthant and away from infinity.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: Craciun 2019 (S2, Theorem 4.1 stated, proof not read). It gives short proofs of the persistence result in two dimensions and the attractor conjecture in three, and invariant regions in higher dimension. Missing: a proof that these invariant regions can be built in every dimension so as to conclude persistence.
- type: reduction of nonlinear dynamics to a piecewise-constant geometric system
- used: not used outside the field
- mark: in source
- source: S2

### R: Atoms of multistationarity: for a fully open continuous-flow reactor network (every species flows in and out) with mass-action kinetics, the network admits several positive steady states for some rate constants if and only if it contains one of a family of minimal networks (the atoms) as an embedded subnetwork, because multiple steady states of a subnetwork lift to the larger one when the stoichiometric subspaces agree.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Joshi and Shiu (S6). Applied to all 386 bimolecular reversible two-reaction networks: exactly 35 are multistationary, each has a unique minimal multistationary subnetwork, and there are 11 atoms. Missing: the analogous reduction for networks that are not fully open.
- type: classification by minimal subnetworks
- used: used in design of biochemical switches in principle
- mark: in source
- source: S6

### R: Open: a structural characterisation of multistationarity that is both necessary and sufficient and checkable in polynomial time for arbitrary mass-action networks. Today the question is a statement about positive solutions of polynomial systems with unknown parameters, decidable in principle by real algebraic geometry but expensive, and criteria (deficiency theory, injectivity tests, critical-function sign tests) are each either one-directional or restricted to networks whose steady states have a positive parametrisation.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: S6 and S7 (1810.05574 abstract, 2407.01760 abstract: positive feedback loops relate to multistationarity, a first operation that generates infinitely many non-multistationary networks). Missing: a complete criterion; a way to find witness parameters with a guarantee.
- type: missing decision criterion
- used: not used outside the field
- mark: in source
- source: S6

### R: Injectivity test (Craciun and Feinberg): if the map from concentrations to the net production rates of the species, restricted to one stoichiometric compatibility class, is injective on the positive orthant, then the network has at most one positive steady state for every choice of rate constants; for mass-action networks injectivity is decided by the signs of the coefficients of a determinant polynomial built from the stoichiometric and kinetic-order matrices.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Craciun and Feinberg 2005 and later work of Banaji, Donnell, Baigent (named in S6, content from memory). Missing: a sharp test for networks that are non-injective but still never multistationary.
- type: sign-condition certificate for single steady state
- used: used in software for network analysis (CRN Toolbox, named in S6)
- mark: own
- source: S6

### R: Multistationarity regions for small networks are connected: for networks with one species and up to three reactions, and with two species and up to two reactions, the set of positive rate constants giving two or more positive steady states is a connected set.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: Proved for those two families (abstract of arXiv 2303.03960, S7, not read further). Missing: any general theorem on connectedness or on the geometry of these regions, which decides how robust a designed switch is to rate-constant drift.
- type: topology of the bistable parameter region
- used: not used outside the field
- mark: in source
- source: S7

### R: Critical-function test: for a network whose positive steady states can be written as a positive parametrisation (explicit formulas in free parameters), multiple positive steady states occur for some parameters if and only if the determinant-based critical function takes a sign change on the parametrised set; the structured-network extension makes the parametrisation easier to find and gives witness parameter values.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Conradi, Feliu, Mincheva, Wiuf; extension in arXiv 1810.05574 (abstract only, S7). Missing: networks with no positive parametrisation (many large mechanisms).
- type: sign-change criterion
- used: not used outside the field
- mark: in source
- source: S7

### R: Global existence and bounded solutions for reaction-diffusion systems whose reactions dissipate total mass: if the diffusion coefficients are close to each other, or large compared with the initial data, the classical solution exists for all time in any space dimension and is bounded uniformly in time; as a consequence the Global Attractor Conjecture holds for complex-balanced reaction systems with large diffusion.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: abstract of arXiv 1905.10599 (S7, not read further). Missing: the case of unequal diffusion coefficients of arbitrary size, which is the realistic one (the long-standing question for quadratic reactions).
- type: a priori bound for reaction-diffusion
- used: not used outside the field
- mark: in source
- source: S7

### R: Kinetic ODE characterisation and compilation: a polynomial ordinary differential equation on the positive orthant is the rate equation of a mass-action network exactly when no variable's equation has a negative term that does not contain that variable (no negative cross effect); and any polynomial system, including the real-time dynamics of any program, can be compiled into a finite mass-action network of reactions of at most two reactants by adding species (a "strong Turing completeness" statement for continuous networks).
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Hars and Toth 1979 for the characterisation; compilation results of Fages, Le Guludec, Bournez, Pouly 2017 (all from memory, not read). Missing: bounds on the number of added species and reactions needed for a given target, and compilation that keeps rate constants in a realistic range.
- type: realisation theorem
- used: used in synthetic biochemistry and molecular programming compilers
- mark: own
- source: prior

### R: Realisation with structure: given a mass-action system, deciding whether it is dynamically equivalent (same rate equations) to a weakly reversible, a complex-balanced or a detailed-balanced network, and finding one with the fewest reactions or complexes, can be done by linear or mixed-integer linear programming over the possible reaction rates.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Szederkenyi 2010 (sparse and dense realisations by mixed-integer programming) and Craciun, Jin, Yu around 2020 (efficient characterisation of complex-balanced, detailed-balanced and weakly reversible systems), from memory and not read; I am unsure of the exact statement of the 2020 result. Missing: realisations that also respect a physical cost (a limited library of real molecules), see V-034.
- type: computable realisation test
- used: used in network design and in structural identifiability studies
- mark: own
- source: prior

### R: Open: the largest number of limit cycles (isolated periodic concentration oscillations) of a planar mass-action network with reactions of at most two reactants is not known; this is the chemistry case of Hilbert's sixteenth problem for quadratic systems, and no general theorem classifies which small networks oscillate.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: From memory. Known: complex-balanced and detailed-balanced systems cannot oscillate (their entropy function is a Lyapunov function, S3 gives it); explicit small oscillating networks exist. Missing: a bound for quadratic planar systems, and a proof of what the smallest oscillating network is.
- type: bound on number of oscillations
- used: not used outside the field
- mark: own
- source: prior

### R: Recrossing-free dividing surface: for a Hamiltonian system near an index-one saddle, a hypersurface through the normally hyperbolic invariant manifold of the saddle can be built that every reactive trajectory crosses exactly once; the classical rate through such a surface then equals the true rate (transition state theory is exact), whereas any other dividing surface gives an upper bound on the classical rate.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: Wigner 1938 and Keck for the upper bound; Wiggins, Waalkens, Schubert and Uzer, 2001 to 2008, for the invariant-manifold construction, and time-dependent versions for driven systems (all from memory, not read). Missing: constructions valid away from the saddle, in high dimension with friction (a molecule in solution), and computable from a learned potential.
- type: exactness of transition state theory by geometric construction
- used: used in variational transition state theory software
- mark: own
- source: prior

### R: Jump-chain justification of accelerated dynamics: for a diffusion trapped in a well at low temperature, the exit time from the well, started from the quasi-stationary distribution, is exponentially distributed and independent of the exit point; the sequence of wells visited converges to a Markov jump chain whose rates follow the Eyring-Kramers formula, with explicit error estimates.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: Le Bris, Lelievre, Luskin, Perez 2012 (parallel replica dynamics); Di Gesu, Lelievre, Le Peutrec, Nectoux 2019 (from memory, not read). Missing: bounds for entropic barriers and many nearly equal wells, where accelerated molecular dynamics methods have no guarantee (see V-780).
- type: error-controlled coarse-graining of rare events
- used: used in kinetic Monte Carlo and parallel replica dynamics
- mark: own
- source: prior

### R: Multiscale averaging for stochastic reaction networks: when some species and reactions run on much faster time scales, the slow species converge in law to a reduced process in which fast species are replaced by their stationary averages, as the scale ratio goes to infinity.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: Kang and Kurtz 2013 (from memory, not read). Missing: quantitative error bounds at a finite scale ratio and an automatic choice of fast and slow groups, which is what a time-scale-adaptive simulator (V-736) needs.
- type: limit theorem without rate
- used: used in stochastic simulation of cellular networks
- mark: own
- source: prior

### R: Topology fixes the forces: for a mass-action network with some species held at fixed concentration (chemostatted), the dissipation rate splits into products of fluxes and thermodynamic forces, where the number and form of the forces (combinations of chemostatted chemical potentials, one per emergent cycle) are determined by the stoichiometric matrix and the identity of the chemostatted species, and the network free energy that is stored is a Lyapunov function; this holds for deterministic and stochastic dynamics.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: proven
- detail: Rao and Esposito 2016 and 2018, as summarised in S1 (original papers not read). Missing: the extension to nonideal solutions, nonisothermal reactions, photo- and electro-chemistry, named in S1 as open.
- type: structural decomposition of dissipation
- used: used in studies of synthetic energy-storing networks
- mark: in source
- source: S1

### R: Open: thermodynamically consistent coarse-graining of a network that contains non-elementary reactions beyond steady state. At steady state the effective rate laws for enzyme-catalysed non-elementary steps (cytosolic enzymes) satisfy local detailed balance; for transient behaviour and for genetic networks no such statement is known.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: S1 reports the steady-state result (Wachtel, Rao, Esposito 2018) and states the transient case as open. Missing: a coarse-graining map that keeps the entropy production bounded below by the true value and preserves the second law at all times.
- type: missing consistency theorem
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: a thermodynamics of reaction networks that treat some species stochastically (few molecules) and others deterministically (many molecules) in one description, with a second law and a proper entropy production.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: S1 states it as needed for cells where few-molecule species give versatility and many-molecule species give stability. Missing: the definition of entropy production and fluctuation relations for the mixed dynamics.
- type: missing framework
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: trade-offs between cost, accuracy, precision and speed for a chemical network that computes (sensing, copying, proofreading, logic), valid for arbitrary nonlinear networks and comparable with electronic computation; and the thermodynamic cost of generating and maintaining chemical patterns (waves, Turing patterns) in realistic rather than hand-picked minimal models.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: S1. Held leaves give trade-offs for particular schemes (kinetic proofreading RP-1116, RP-1362). Missing: a bound for general nonlinear networks and a calculation for a pattern-forming network that is not a minimal toy.
- type: missing universal bound
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: error-controlled moment closure. For a stochastic reaction network with nonlinear propensities, the moment equations do not close; no closure scheme comes with a computable bound on its error, and for bistable networks second-order closure gives the wrong qualitative answer.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: S5, outlook: "much work is needed for developing appropriate closure schemes and evaluating the errors", because no method can solve the master equation in full generality (networks can compute like a Turing machine). Missing: closure with a rigorous bound for a stated class of networks.
- type: missing error bound
- used: not used outside the field
- mark: in source
- source: S5

### R: Barrier errors become rate errors exponentially: in transition state theory the ratio of a computed rate to the true rate is exp(minus the barrier error divided by R T); a 5 kilojoules per mole error at 300 K gives a factor 0.13 or 7.5. For a network, a certified statement is missing: how large barrier errors in each step can be, with the identity of the dominant pathway and the product ratio staying correct.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: partial
- detail: The arithmetic is in S4; learned barrier predictors reach about 3 to 4 kilocalories per mole against density functional data (S4), which exceeds what network-level fidelity needs. Known: for a single catalytic cycle the steady-state rate is a closed formula (RP-790, RP-1765), so perturbation bounds can be derived there. Missing: bounds for branched networks.
- type: sensitivity bound
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: a reaction explorer whose output includes uncertainty on conformers. Graph-driven discovery treats each molecule as one structure or one graph; the conformational flexibility of reactants (many conformers, conformer-specific reactivity) is described in S4 as an unsolved problem, and no method gives a bound on the rate error caused by ignoring it.
- topic: CHEM.physical.reaction-kinetics-and-mechanisms
- status: open
- detail: S4. Missing: a Curtin-Hammett-style (RP-816) reduction with a bound for networks of flexible molecules.
- type: missing guarantee for automated mechanism construction
- used: not used outside the field
- mark: in source
- source: S4

## Link hints
- Attractor and persistence results with V-541: genome-scale kinetic models need a statement that the fitted network stays positive and settles; persistence for weakly reversible parts would be one.
- Atoms of multistationarity with V-034: a compiled network of real molecules must keep or avoid bistability; atoms say which sub-networks cause it.
- Realisation by linear programming with V-034: finding a sparse, weakly reversible equivalent of a target network before compiling it to molecules.
- Kinetic ODE characterisation and compilation with V-610: a chemical timer or counter is a compile target for polynomial dynamics with at most two reactants per reaction.
- Quasi-stationary jump chain with V-780: gives the justification missing for recovering rates from accelerated molecular simulation.
- Recrossing-free surface with V-779: a collective variable with a guarantee (the invariant-manifold surface) is what the chicken-and-egg problem lacks.
- Multiscale averaging with V-736: the limit theorem is the base for chance-aware simulation across time scales; the missing rate of convergence is the open piece.
- Moment closure open problem with V-733: whole-cell stochastic simulation would use closure with a bound.
- Barrier-error propagation with V-195, V-204: a map of a mechanism or a computer-chosen catalyst needs a stated confidence that the dominant path survives energy errors.
- Topology fixes the forces with V-627: designing a fuelled non-equilibrium steady state needs the number and form of forces from the wiring.
- Conformer reduction open problem with V-195: complete mechanism maps cannot treat flexible reactants as single structures.
- Realisation compile result with V-208: a chemistry programming language compiles a rate-equation specification to reactions.

## Impressions
The most transferable pieces are the realisation results (what dynamics a network of reactions can produce, and how to find the sparsest weakly reversible network doing it) because they are constructions for designed systems: they link to molecular programming and to compilers for chemical circuits. The attractor, persistence and multistationarity results are theorems about a designed network keeping its intended behaviour whatever the rate constants are, so they bear on circuits built from unreliable parts. The rare-event results give the bridge from molecular simulation to rate constants with a proof, and that is currently the weakest link between simulation and kinetics. One caution: the freshest claim (Wiuf 2026) is an unrefereed AI-assisted preprint.

## Not covered
Combustion mechanism reduction methods (heuristic, no theorem found), heterogeneous surface kinetics (lattice gas rate equations and mean-field failure), kinetics of polymerisation and sequence statistics, enzyme kinetics (Michaelis-Menten validity beyond quasi-steady state), spatial stochastic simulation, and chemical oscillator design rules in experiments.
