# CHEM.soft.gels-foams-and-emulsions: Gels, foams and emulsions (result pass)

## Before reading
Gels, foams and emulsions are soft materials in which a second phase (a polymer network, gas bubbles or liquid droplets) is spread through a liquid. The mathematics that lives here is of five kinds. (1) Geometry of interfaces: minimal surfaces and bubble clusters (Plateau's laws, honeycomb and double-bubble theorems) and the Willmore-type energies of surfactant films. (2) Coarsening kinetics: Ostwald ripening (the Lifshitz-Slyozov-Wagner theory), the von Neumann-Mullins law, and drainage equations. (3) Network statistics: gelation as percolation, rigidity percolation, rubber elasticity and fracture of a network. (4) Continuum mechanics of yield-stress materials: variational inequalities for Bingham flow, and the geometric (Cheeger set) description of when flow stops. (5) Thin-film rupture. The constructions of most use for design are the ones that say how a recipe sets a size, a stability or a stiffness: the trapped-species criterion for emulsions, bounds on stiffness of two-phase structures, and exact rigidity counting. Parent-subfield notes already hold the Plateau laws, honeycomb theorem, von Neumann-Mullins law, Flory-Stockmayer gelation, particle detachment energy, Weaire-Phelan conjecture and Smoluchowski gelation; those are not repeated.

## Sources
- S1 | https://arxiv.org/pdf/2604.23850 (Kabalnov, April 2026, Ostwald ripening controlled by diffusion of a sparingly soluble component) | read in full: no (read abstract, whole introduction, the one-component LSW review, the section on lock-in and the insoluble-component simulations, the summary table and concluding remarks; skipped the derivation of the extrapolatory rate equation and the appendix details) | the "lock-in" criterion for stopping droplet ripening with a trapped second component, the bimodal split when it fails, and what is not yet modelled | new leaves: 3
- S2 | https://arxiv.org/pdf/2604.03467 (Choi, Kim and Cho, Physics of Fluids 2026, solid-based constitutive equation for yield-stress fluids) | read in full: no (read abstract, whole introduction, the whole conclusion; skipped derivations and numerical tests) | what a constitutive law for microgel pastes must reproduce (overshoot, non-zero fully relaxed stress, creep transition) and where earlier models fail | new leaves: 2
- S3 | https://arxiv.org/pdf/1812.06403 (Lin et al., Science Advances 2018, anti-fatigue-fracture hydrogels) | read in full: no (read abstract, whole introduction, the patterned-annealing results and the whole discussion; skipped the characterisation and methods) | single-layer-of-chains fatigue threshold, crystalline domains exceeding it, patterning | new leaves: 2
- S4 | https://arxiv.org/pdf/1608.01200 (Frigaard, Iglesias, Mercier, Poeschl, Scherzer, critical yield numbers of particles settling in Bingham fluids and Cheeger sets) | read in full: no (read abstract, whole introduction, the Cheeger-set definitions and the explicit-geometry examples; skipped the proofs of existence of piecewise constant minimisers) | Mosolov-Miasnikov result tying the stopping of a Bingham flow to Cheeger sets; explicit critical numbers | new leaves: 2
- S5 | https://arxiv.org/pdf/2101.09932 (Wang, Fang, Xu, Deng 2021, two-scale scenario of rigidity percolation of sticky particles) | read in full: yes for the main text (a short letter; figures skimmed) | rigid-cluster statistics for attractive particle gels found with the pebble game; the claim that the old single-scale view is wrong | new leaves: 2
- S6 | https://arxiv.org/pdf/2008.08130 (Suja, Rodriguez-Hakim, Tajuelo, Fuller 2020, single bubble and drop techniques) | read in full: no (read abstract, introduction, the part on coalescence time distributions, and the whole conclusion and outlook; skipped film-profile reconstruction details) | Villermaux Weibull law for bubble lifetimes and the missing theory for drops | new leaves: 1
- S7 | https://arxiv.org/abs/math/9808010 and https://arxiv.org/abs/cond-mat/9808036 and https://arxiv.org/abs/0803.3521 (Niethammer and Pego, and Niethammer and Velazquez, rigorous Lifshitz-Slyozov-Wagner theory) | read in full: no (abstracts only, through the arXiv query interface; not a search summary but not the papers) | well-posedness of the LSW size-distribution equation and non-universality of its long-time limit | new leaves: 2
- S8 | web search summary only (a search for foam-physics reviews; hits were core.ac.uk, Soft Matter and Comptes Rendus pages, which do not open from here) | read in full: no (search summary) | a list of review titles: Weaire and co-authors "Frontiers of the physics of foams", Saint-Jalmes on drainage and coarsening | new leaves: 0

Something a page contradicted: I expected the Carbopol-type yield-stress pastes to be settled by the standard elastoviscoplastic model (Saramito). S2 states that this model predicts stress freezing once the unyielded state is reached, while experiments (Vinutha et al. 2024, cited in S2) show a finite fully relaxed stress, so no standard model matches all four of overshoot, Herschel-Bulkley flow, relaxation and creep. I also expected the Lifshitz-Slyozov-Wagner size distribution to be the universal late-time result; S7 shows it is not (see the leaf on non-universality).

## Result leaves
### R: Trapped-species criterion against Ostwald ripening (Kabalnov, Pertsov and Shchukin 1987; Webster and Cates 1998): in an emulsion whose droplets hold a soluble oil plus a second component that cannot leave the droplet, small droplets lose the soluble oil and become richer in the trapped component until the osmotic (Raoult) effect exactly balances the Laplace pressure; for a single narrow size distribution the mass transfer then stops (a "lock-in") when the dimensionless lock-in number, built from the trapped fraction, the interfacial tension, the molar volume and the mean radius, exceeds about one. For an ideal mixture with equal molar volumes this is a closed condition, and the lock-in is metastable if the initial distribution is broader than the window between the two turning points of the chemical-potential curve.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: The single-drop dissolution and lock-in condition are derived for ideal mixtures. Kabalnov 2026 (S1) extends the ripening-rate law to unequal molar volumes and non-ideal solutions, but the ripening rate with a continuous size distribution rests on the assumption that composition changes are small over a drop's life, which fails for the smallest drops whatever the trapped fraction. A rigorous proof of lock-in for a continuous distribution is not given.
- type: stability criterion from a balance of two pressures
- used: used qualitatively by formulators (long-chain alkanes or fats added to oil drops); not as a certified design rule
- mark: in source
- source: S1

### R: Below the lock-in threshold (lock-in number much less than one) a two-component emulsion does not stop ripening but splits into two populations: a ripening main fraction that coarsens as if the additive were absent, and a fraction of "fines" that is enriched in the trapped component and sits in quasi-equilibrium; the number of drops no longer falls as one over time. Open: the case of a trapped component with small but non-zero solubility and lock-in number below one, where the fines are predicted to leak slowly back into the main fraction, has no model.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: open
- detail: The bimodal prediction is stated analytically for zero solubility and checked numerically for uniform, log-normal and gamma initial distributions (S1). What is missing is the rate law for the leaking fines at finite solubility, and any statement for droplets stabilised by surfactant micelles, several oils and salts at once (the real formulations in V-1338).
- type: classification of long-time behaviour by one dimensionless group
- used: not used outside the field
- mark: in source
- source: S1

### R: Lifshitz-Slyozov-Wagner (LSW) mean-field ripening equation is well posed: for measure-valued size distributions with compact support, global existence, uniqueness and continuous dependence on the initial data hold in the Wasserstein metric (Niethammer and Pego 1999), and the equation is the rigorous macroscopic limit of the Becker-Doering cluster equations (Niethammer 2003; gradient-structure version by 2016 work).
- topic: CHEM.soft.gels-foams-and-emulsions
- status: proven
- detail: Proofs are for the dilute mean-field model with a common diffusing monomer concentration. Not covered: spatial correlations at finite volume fraction (ripening in concentrated emulsions and foams), and surfactant-controlled kinetics.
- type: well-posedness of a coarsening model, with a continuum limit
- used: not used outside the field
- mark: own
- source: S7

### R: Non-universality of the LSW size distribution: the classical cubic law (mean radius cubed grows linearly in time) holds, but the long-time size distribution is not the single textbook function. For initial distributions of compact support, the late-time limit depends sensitively on how the number of the largest particles falls off at the maximum size; convergence to the smooth LSW similarity solution is impossible unless the initial tail has a particular form (Niethammer and Pego 1999, "Non-self-similar behavior"). Lifshitz and Slyozov's suggested repair, a model with encounters, has an exponentially decaying self-similar solution proved to exist and be isolated (Niethammer and Velazquez 2008), but no one has proved it is the attractor.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: Proven: dependence on initial tail, and existence of an isolated encounter-model self-similar solution. Missing: a proof (or a counterexample) that realistic emulsions with encounters, or a finite volume fraction, converge to a universal distribution, and a computable map from initial size distribution to the late distribution.
- type: classification of attractors of a nonlocal evolution equation
- used: not used outside the field
- mark: own
- source: S7

### R: Mosolov-Miasnikov criterion for flow stopping: for a Bingham fluid (a fluid with a yield stress) driven along an infinite duct of cross-section Omega by a constant pressure gradient, the flow is zero if and only if the gradient is at most the yield stress times the Cheeger constant of Omega (the smallest ratio of perimeter to area over subsets of Omega); the critical yield number is therefore a purely geometric quantity, with explicit values (for a square duct of side L, the optimal subset is the square with corners rounded by circles and the critical number follows from radius L over (2 plus pi)).
- topic: CHEM.soft.gels-foams-and-emulsions
- status: proven
- detail: Mosolov and Miasnikov 1965 for anti-plane duct flow; Frigaard and co-authors 2017 (S4) extend to a dense particle settling inside a bounded Bingham domain by solving two Cheeger-type set problems, constructing minimisers with three values, with explicit geometries. Not covered: three-dimensional flows without anti-plane symmetry, flow around a sphere (known only numerically and by bounds), and Herschel-Bulkley exponents other than one.
- type: exact threshold from a geometric optimisation (Cheeger sets)
- used: used in oilfield cementing and tailings transport analysis; not used in formulation design
- mark: in source
- source: S4

### R: Open: exact critical yield number for a rigid sphere settling in a Bingham fluid and for a gas bubble held in a yield-stress gel, in three dimensions. The anti-plane theory gives exact answers through Cheeger sets, but for axisymmetric flow only estimates (upper and lower bounds) and numerics exist; the missing piece is a geometric characterisation of the stopped state when the velocity field is vector-valued.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: open
- detail: Frigaard et al. (S4) cite estimates for the sphere and the disc and note the exact theory is restricted to a single anti-plane velocity component. The question is whether a variational (calibration) argument gives sharp bounds for vector flows.
- type: threshold problem for a variational inequality
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: a single constitutive equation for soft yield-stress pastes (Carbopol-type microgel dispersions, electrode slurries, printing inks) that reproduces four observed facts at once: Herschel-Bulkley steady flow, stress overshoot in start-up shear without thixotropy, a non-zero fully relaxed stress after flow stops, and the switch in creep from strain saturation to unbounded strain at a stress near the yield stress. The 2026 Zener-element model with Kroener-Lee decomposition (S2) reproduces all four qualitatively, with overshoot only in three dimensions, but it is verified numerically and by limited analysis, not proved thermodynamically consistent or well posed.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: The older Saramito elastoviscoplastic model freezes the stress once unyielded and so cannot give non-zero relaxation of the observed kind (S2). What is missing is a proof of frame invariance plus dissipation inequality plus existence of solutions for the new model in general flows, and any quantitative (not qualitative) match across tests.
- type: constitutive law with a thermodynamic admissibility proof still to do
- used: not used outside the field
- mark: in source
- source: S2

### R: Duvaut-Lions well-posedness of Bingham flow: the incompressible flow of a Bingham fluid in a bounded domain is a variational inequality, and weak solutions exist and are unique for given data (Duvaut and Lions 1976); regularisation by a smooth viscosity (Papanastasiou) converges to it. Open: regularity of the yield surface (whether the boundary between plug and flow regions is smooth) and the existence of true (not apparent) unyielded regions in three dimensions.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: Well-posedness is classical; the geometry of yielded and unyielded sets is only characterised in anti-plane cases. Numerical solvers (augmented Lagrangian) work but come without sharp error bounds on the plug boundary.
- type: variational inequality, solution theory
- used: used in numerical codes for muds, cement and printing flows
- mark: own
- source: prior

### R: Lake-Thomas intrinsic fracture energy of a polymer network: the energy per unit area to advance a crack through a network of strands is about the number of strands crossing a unit area times the number of bonds per strand times the energy stored per bond at breaking (every bond in the strand is loaded to rupture when one breaks), which sets the fatigue threshold of ordinary hydrogels at about 1 to 100 joules per square metre (S3 gives 1 to 100, best 418 for a double network). Crystalline domains of polyvinyl alcohol raise the fatigue threshold above 1,000 joules per square metre at 18.9 percent crystallinity, and annealing only selected regions keeps the water content near 83 to 88 percent and the Young's modulus low (S3).
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: The single-layer estimate is a derivation under uniform strand loading; the crystalline-domain mechanism is shown by experiment on one polymer. Missing: a proved or derived fatigue-threshold law giving the threshold from domain size, spacing and crystallinity, and a rule for which pattern of reinforced and soft regions gives the highest threshold at a given modulus.
- type: fracture threshold from network geometry
- used: used as the benchmark in hydrogel toughening papers
- mark: in source
- source: S3

### R: Open: optimal patterning of reinforced regions in a soft gel. Given a sheet or body with a crack-prone geometry (cuts, holes, a kirigami pattern), which spatial pattern of crystalline or highly crosslinked regions maximises fatigue threshold (or fatigue life) subject to limits on average stiffness and water content? S3 tried a tip ring, a mesh and tip-reinforced kirigami by hand (thresholds 236 and 290 joules per square metre from a base of 15; kirigami strength 14.4 times the unreinforced).
- topic: CHEM.soft.gels-foams-and-emulsions
- status: open
- detail: The problem is a topology-optimisation problem with a fracture constraint; no formulation with a fracture threshold law of the Lake-Thomas type plus a crystalline law is on the page. A formal statement exists only for the static elastic part of the problem.
- type: design optimisation with a fracture constraint
- used: not used outside the field
- mark: own
- source: S3

### R: Rigidity percolation counted exactly in two dimensions: a generic network of springs in the plane with n nodes is rigid and minimally so exactly when it has 2n minus 3 bonds and every subset of k nodes carries at most 2k minus 3 bonds (Laman 1970); the pebble game decides this in time of order n squared and also finds the rigid clusters, and every minimally rigid network is built from one bond by adding a node with two bonds or splitting a bond (Henneberg moves). This is the exact tool used to locate the stiffness onset of particle gels (S5).
- topic: CHEM.soft.gels-foams-and-emulsions
- status: proven
- detail: Laman's theorem is proven for generic positions. Real gels have nearly-aligned or non-generic positions and bond bending; contact networks of attractive particles are analysed by the pebble game (S5), which assumes central forces only.
- type: combinatorial characterisation of rigidity, with a polynomial algorithm
- used: used in physics of network glasses and particle gels; not used by gel formulators
- mark: own
- source: S5

### R: Open: a combinatorial characterisation of generic rigidity of bar-and-joint frameworks in three dimensions. The 2n minus 3 counting rule becomes 3n minus 6 but it is necessary and not sufficient (the double banana framework is a counterexample); no polynomial algorithm for generic 3D rigidity is known, so exact rigidity percolation of gels in three dimensions is not computable by a pebble game.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: open
- detail: Open since Maxwell and the counterexamples of the 1970s. The molecular version (frameworks with bending-like constraints at each joint) was proved to follow a counting rule by Katoh and Tanigawa (2011). The general bar-joint 3D case remains the missing idea.
- type: open combinatorial characterisation
- used: not used outside the field
- mark: own
- source: prior

### R: Open: nature of the rigidity transition of attractive particle packings. Wang, Fang, Xu and Deng (2021, S5) find, in two dimensions with short-range attraction, a gap in the rigid-cluster size distribution (power-law small clusters, then a peak near system size) and show that the largest and second largest clusters both diverge with system size but with different exponents, satisfying a generalised hyperscaling relation; their conclusion is that the transition is continuous with two length scales, overturning the single-scale view. No proof of continuity, and no exponents in three dimensions.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: open
- detail: Numerical evidence for system sizes up to 16,384 disks in two dimensions; the generalised hyperscaling relation is derived under a stated scenario, not proven. Missing: an analytic theory of the two scales (the dense rigid core versus fragmented small clusters) and a test in three dimensions, where gels live.
- type: percolation universality class question
- used: not used outside the field
- mark: in source
- source: S5

### R: Critical exponents of ordinary (connectivity) percolation, which sets the gel point of a random network and its viscosity and modulus exponents, are known rigorously only in two dimensions for site percolation on the triangular lattice (Smirnov, with Smirnov and Werner for the exponents, for example 5/36 for the order parameter and 4/3 for correlation length) and in high dimension (above about 10, Hara and Slade lace expansion); in three dimensions all values are numerical.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: The mean-field gel exponents of Flory-Stockmayer (already held) are exact only above the upper critical dimension 6 by physics argument. Missing: any exact exponent for three-dimensional percolation, which would fix gel viscosity and modulus scaling; the mechanical (rigidity) exponents are separate and less understood.
- type: critical exponents, partial proofs
- used: used in the gel-point literature as numerical constants
- mark: own
- source: prior

### R: Plateau-border drainage equation: for a foam of liquid fraction phi(z,t) the foam drainage equation, derived by Weaire and co-workers from Plateau-border geometry and Poiseuille-type flow, is a degenerate nonlinear parabolic equation in one dimension; it has exact steady and solitary-wave solutions (a travelling front of constant shape) under forced drainage, which agree with experiments on dry foams and are the standard way to read off surfactant mobility from drainage.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: Exact solutions of the equation are known; the equation itself is a derived model with a fitted permeability parameter. Missing: a derivation with error control from the bubble-scale Stokes problem, extension to wet foams (liquid fraction above about 0.1), and the coupling to coarsening, which the review literature (search summary S8, not read) names as the main open step.
- type: exact travelling-wave solutions of a model PDE
- used: used by foam experimenters (forced-drainage method); not elsewhere
- mark: own
- source: S8

### R: Double bubble theorems: the standard double bubble (two spherical caps meeting a flat film at 120 degrees) is the least-area enclosure of two given volumes in three dimensions (Hutchings, Morgan, Ritore and Ros 2002), in the plane (Foisy, Alfaro, Brock, Hodges and Zimba 1993) and in higher dimensions (Reichardt and co-authors 2000 to 2008). In the plane the triple bubble is also the standard one (Wichiramala 2004). Open: the standard triple bubble in three dimensions, and the least-perimeter cluster of four or more planar bubbles.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: Standard double and planar triple clusters are proven minimisers; for three or more bubbles in space and four or more in the plane the answer is conjectured, and verified only by numerics. These dates and attributions are from memory, not from a page read in this pass.
- type: isoperimetric problem for clusters
- used: not used outside the field
- mark: own
- source: prior

### R: Thin-film rupture is finite-time blow-up: for lubrication-model thin-film equations with a destabilising van der Waals-type attraction, solutions that start with enough energy rupture (the film height reaches zero) in finite time, and the approach is self-similar with exponents that depend on the power of the attraction (Bertozzi, Pugh and co-authors; Witelski and Bernoff). This is the model of how a soap film between two bubbles or two droplets ruptures when disjoining pressure wins over drainage.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: Blow-up proven for classes of equations in one dimension; self-similar profiles found by matched asymptotics. Missing: a predictive statement of when a given film (with surfactant, viscoelastic interface and fluctuations) ruptures and the full distribution of lifetimes; the observed lifetimes of bubbles follow a Weibull law with exponent 4/3 from Villermaux's thickness-fluctuation argument (S6), but S6 says no equivalent law explains lifetimes of drops or anti-bubbles, and the variance, which falls with dispersed-phase viscosity, is unexplained.
- type: finite-time singularity with known similarity solutions
- used: used in coalescence-time analysis (Villermaux Weibull fit)
- mark: own
- source: S6

### R: Open: a generalised theory of coalescence-time distributions for bubbles, anti-bubbles (a droplet of gas inside a liquid shell) and drops, with a derived scale parameter (the Villermaux scale of order bubble radius over capillary length to the 3/4, times ambient viscosity, over surface tension times a rupture efficiency) and a derived shape; the Weibull exponent 4/3 for bubbles is derived from physical arguments but the rupture efficiency is a free fit parameter.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: open
- detail: S6 lists this as a named future direction (item c of the first category). A precise form would be a theorem about first-passage times of a stochastic thin-film equation.
- type: first-passage distribution for a stochastic thin-film model
- used: not used outside the field
- mark: in source
- source: S6

### R: Stiffness bounds for two-phase gels and foams: the Voigt (parallel) and Reuss (series) averages bound the effective modulus of a mixture; the tighter Hashin-Shtrikman bounds hold for isotropic two-phase composites and are attained by coated-sphere assemblages and hierarchical laminates (Hashin and Shtrikman 1963; Milton). For porous solids at low density, bending-dominated open-cell foams have modulus falling as density squared and stretch-dominated structures as density to the first power (Gibson and Ashby); isotropic closed-cell plate lattices and certain truss lattices have been built that reach the Hashin-Shtrikman bounds (Berger, Wadley and McMeeking, Nature 2017).
- topic: CHEM.soft.gels-foams-and-emulsions
- status: proven
- detail: Bounds proven; attainability is by explicit construction for solids. Missing for gels and foams: a certified bound for a random (not designed) network or foam microstructure from measured statistics such as the contact number and the liquid fraction, so the "stiffness from structure" rule in V-055 is only available as a bound, not as a prediction.
- type: bounds attained by explicit constructions
- used: used in lightweight-structure design; not used in formulation of gels or foams
- mark: own
- source: prior

### R: Open: Princen-Kiss and Mason-Weitz foam and emulsion elasticity from structure: the shear modulus and yield stress of a monodisperse dry foam or emulsion scale as surface tension over drop radius times a function of the liquid fraction that vanishes at the jamming fraction (about 0.64 in three dimensions); an exact derivation from Plateau-border geometry exists only in two dimensions and in an approximate form in three. The Herschel-Bulkley exponent of one half for flow is fitted, not derived.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: open
- detail: What is missing is a proof, from interface geometry plus Plateau's laws, of the shear modulus of an ordered foam as a function of liquid fraction, then a bound for disordered foams. Recalled from the foam literature, not from a page read here (S8 is a search summary).
- type: elasticity as a function of interface geometry
- used: used as scaling rule in emulsion rheology
- mark: own
- source: S8

## Link hints
- Trapped-species lock-in criterion with V-1338: gives the stated droplet-size-for-years goal a closed condition; the open part (several oils, micelles) is the stated obstacle
- Bimodal split below lock-in with V-1338: a testable prediction of the failure mode
- Mosolov-Miasnikov Cheeger criterion with V-1337: printing sag and spread of a yield-stress paste is a stopping problem; the exact criterion gives a no-sag condition for a duct-like or filament geometry
- Open constitutive law for yield-stress pastes with V-1336: names the four facts a flow law must fit
- Open constitutive law for yield-stress pastes with V-045: same thermodynamic-admissibility question for polymer melts
- Lake-Thomas threshold and crystalline domains with V-1335: gives the single-layer estimate and the missing law
- Optimal patterning of reinforced regions with V-1335: a topology optimisation with fracture constraint
- Exact 2D rigidity percolation (Laman, pebble game) with V-055: the exact stiffness-onset tool for network gels
- Stiffness bounds attained by constructions with V-359: the catalogue-of-stiffness idea is the same bound-plus-construction logic
- Stiffness bounds attained by constructions with V-020: Hashin-Shtrikman-attaining lattices
- Coalescence-time distribution theory with V-1334: replaces a large fire test by a film lifetime law (partial)
- Thin-film rupture with V-1332: film rupture under fuel contact is the stability step of the foam layer
- Surfactant synergy and drainage-equation limits with V-1333: the drainage equation's mobility parameter is where a surfactant pair would enter
- Double bubble theorems with V-055: geometry of foam microstructure at the smallest clusters
- Open percolation exponents with V-1339: gel-network design of aerogels needs gel-point scaling

## Impressions
Two kinds of result look most transferable. First, results that turn a recipe into a threshold: the lock-in criterion (stability of emulsions), the Mosolov-Miasnikov Cheeger rule (stopping of yield-stress flow), and Laman counting (rigidity onset). They are exact, geometric, and none is used by formulators. The Cheeger rule especially looks like an unused construction for printing and coating. Second, the open core of this topic is thermodynamic-admissibility proofs for constitutive laws of pastes and foams and the derivation of elasticity from interface geometry, which are precise enough to state in a prover for the two-dimensional cases. The firefighting-foam value leaves lack results of their own on this topic; the nearest are film-rupture and drainage results, which are model-level.

## Not covered
Surfactant adsorption kinetics and Marangoni stabilisation (no precise theorems found); aerogel drying cracks and critical cracking thickness (formula not verified); Willmore and Helfrich vesicle shape theory (Marques-Neves proof of the Willmore conjecture, existence with isoperimetric constraint), which belongs partly to this topic and was left out for lack of a page read; bijel and arrested spinodal gel theory; microfluidic droplet-generation scaling laws (semi-empirical, no proof). Only four search calls were allowed; one was used.
