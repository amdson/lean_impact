# CHEM.materials: Materials science (result pass)

## Before reading
Mathematics about materials appears in nine pockets matching the topics. (1) Crystal structure prediction: classification of possible crystal symmetries (a finished theory), the unsolved crystallization conjecture (why atoms settle on a periodic lattice), hardness of finding the lowest-energy arrangement, and the lack of any certificate that nothing more stable was missed. (2) Alloys: exact theory of when two solid phases can meet without strain (Ball-James and the cofactor conditions, which have been used to design low-hysteresis alloys), coarsening laws, transformation kinetics. (3) Ceramics and glasses: weakest-link statistics, proof testing, variational fracture theory, rigidity theory of glass networks. (4) Batteries: critical size for thermal runaway, onset of dendrites, observers for charge state. (5) Electronic materials: gap theorems, upper limits on solar conversion, the theory that predicts superconducting temperature for phonon superconductors. (6) Catalysts and surfaces: equilibrium crystal shapes. (7) Composites: fibre-bundle strength, convex design of laminates, stress singularities. (8) Materials informatics: complete and continuous descriptors for periodic crystals, extrapolation guarantees. (9) Porous materials: the theory behind the permeability-selectivity trade-off, classification of nets. Note on method: the shared web search budget ran out before my fifth unit, so no pages were found by search for this unit. I read seven pages directly (two arXiv papers and five Wikipedia pages) and everything else is from memory and marked as such. Already held and not repeated: sphere packing results (RP-315, RP-151, RP-175), Hashin-Shtrikman bounds and achievable elasticity tensors (RP-220, RP-221), homogenisation (RP-139, RP-140, RP-141), percolation (RP-338 to RP-341), thin-structure derivations and buckling (RP-227, RP-229), photonic band gaps (RP-233), generic rigidity (RP-304, RP-305), defects in liquid crystals (RP-324), twisted bilayer graphene (RP-325).

## Sources
- S1 | https://arxiv.org/pdf/1504.01153 (Blanc and Lewin, "The crystallization conjecture: a review", EMS Surveys 2015) | read in full: partly. Read: abstract, contents, introduction, section 1.1 and the start of 1.2 (binding, subadditivity), section 2.3 (crystallization results and sphere packing) and the start of 2.4 (fixed density). Not read: Coulomb crystals, extensions, quantum and discrete models | what is proved about why atoms form crystals | new leaves: 2
- S2 | https://arxiv.org/pdf/2108.04798 (Widdowson and Kurlin, "Pointwise distance distributions for detecting near-duplicates in large materials databases", SIAM J. Appl. Math. 2025) | read in full: partly. Read: abstract, the introduction and statement of properties required of a complete invariant. Not read: proofs, experiments | descriptors for periodic crystals | new leaves: 1
- S3 | https://en.wikipedia.org/wiki/Crystallographic_group | read in full: partly. Read: introduction, the history and counts in two and three dimensions, Bieberbach's theorems, the table of counts in small dimensions | classification of crystal symmetries | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/Shockley%E2%80%93Queisser_limit | read in full: partly. Read: introduction, the figures for single-junction and infinite-junction limits, a skim of the derivation | solar conversion limits | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Frank-Kamenetskii_theory | read in full: partly. Read: the critical values for slab, cylinder and sphere, near-critical explosion time | thermal runaway criterion | new leaves: 1
- S6 | https://en.wikipedia.org/wiki/Wulff_construction | read in full: yes (first half; the rest is applications) | equilibrium crystal shape | new leaves: 1
- S7 | https://en.wikipedia.org/wiki/Rigidity_theory_(physics) | read in full: partly. Read: introduction, history, derivation of the isostatic condition | constraint counting for glasses | new leaves: 1
- S8 | no search pages (budget exhausted) | read in full: not applicable | the other 21 leaves are from memory and are marked | new leaves: 21

Overturned by pages: (a) S1: I believed crystallization (atoms freezing into a periodic lattice at zero temperature) had been proved for realistic potentials at least in one dimension. The review says that even in one dimension no crystallization result is proved under the usual assumptions (smooth, stable, non-increasing then non-decreasing), that for some potentials the minimiser is not a lattice at all, and that aperiodic minimisers can arise from an arbitrarily small, rapidly oscillating perturbation of a potential that crystallises. In two dimensions only restrictive potentials are covered (Theil), in three dimensions only with an added three-body term, and the sphere-packing link is the main tool. (b) S5: the sphere case of the thermal runaway criterion has no closed form; the value 3.322 is numerical, with only the slab (0.8785) and cylinder (2) solved in closed form. (c) S2: completeness of the pointwise distance distribution is proved for periodic sets in general position, not for all periodic sets; the conference version's appendix proofs were not reviewed, and the extended version proves the properties rigorously.

## Result leaves
### R: Crystallization is unproved: for N classical particles with a radial pair potential that is repulsive at short and attractive at long range (such as Lennard-Jones), it is not known that the energy minimisers become periodic as N grows, in any dimension under natural assumptions on the potential. Proved cases: in one dimension, equally spaced configurations for a wide class of potentials (Ventevogel and Nijboer) and convergence for Lennard-Jones (Gardner and Radin); in two dimensions the hexagonal lattice for restricted potentials (Radin; Theil 2006); in three dimensions only with an added angle-favouring three-body term; and the sticky hard-sphere case equals sphere packing (hexagonal in 2D, face-centred cubic or others in 3D). For some potentials the minimiser is aperiodic or a periodic cluster, even after a tiny oscillating perturbation.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: Blanc and Lewin 2015 (S1). Missing: any theorem for realistic potentials in 3D, and the effect of several species (periodic but not Bravais lattices, small groups of atoms repeated). The review notes it is conjectured that crystallisation occurs only in low dimension for physical interactions.
- type: open conjecture with known partial results
- used: not used outside mathematical physics
- mark: in source
- source: S1

### R: Fixed-density version and the link to sphere packing: by the Heitmann-Radin construction (potential infinity below distance 1, minus 1 at distance 1, zero beyond) the crystallization problem equals the sphere packing problem; the Kepler conjecture (face-centred cubic densest, with many other solutions including non-periodic ones) has a computer-assisted proof by Hales (1999 to 2005) and a fully formal proof by the Flyspeck project (validated August 2014 with Isabelle and HOL Light); among lattices alone face-centred cubic is the unique densest (Gauss).
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: S1 section 2.3. Missing: a bridge from hard-sphere results to soft potentials that is not restricted to potentials close to the sticky-sphere case.
- type: reduction plus formal proof
- used: the formal proof is a flagship machine-checked result
- mark: in source
- source: S1

### R: Classification of crystal symmetries: a space group in n dimensions is a discrete group of isometries with compact fundamental domain; Bieberbach proved its translations contain n independent directions with finite index, that only finitely many isomorphism classes exist in each dimension, and that two isomorphic groups are conjugate by an affine map (this answers part of Hilbert's eighteenth problem). Counts: 17 wallpaper groups in 2D (completeness proved in 1891), 230 space group types in 3D (219 affine classes, 65 chirality-preserving Sohncke groups), 4783 types in 4D (4894 with enantiomorphic pairs counted separately).
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: S3. Missing for structure prediction: a symmetry-adapted search with a certificate (random structure generators sample space groups without coverage proof).
- type: finished classification
- used: yes, universally in crystallography and structure search
- mark: in source
- source: S3

### R: Finding the minimum-energy arrangement of N atoms with a given pair potential (such as Lennard-Jones clusters) is NP-hard in general, and the number of local minima appears to grow exponentially with N; rigorous global minima are certified only for very small clusters.
- topic: CHEM.materials.crystal-structure-prediction
- status: proven
- detail: Wille and Vennik 1985 for hardness (from memory, not read); the exponential growth of minima is empirical (Stillinger). The certified-small-cluster statement is from memory and uncertain in the cluster size. Missing: any structure-prediction method with a certificate that the returned structure is the global minimum, even approximately.
- type: hardness
- used: not used outside the field
- mark: own
- source: prior

### R: No certificate that a predicted crystal structure is stable against unknown competitors: stability of a compound is a statement about the lower convex hull of energies over all possible competing phases, but only known phases enter the computed hull. There is no bound on how far below the known hull an unknown structure of the same composition could lie, and none follows from the hardness of global search.
- topic: CHEM.materials.crystal-structure-prediction
- status: open
- detail: From memory; the open statement is the target of V-005. Missing: a verified lower bound on the energy of any structure of a given composition (a lattice-energy analogue of a convex-relaxation bound), even for model potentials.
- type: missing certificate
- used: not used outside the field
- mark: own
- source: prior

### R: Wulff theorem: the shape of a crystal of fixed volume that minimises total surface energy is the Wulff shape, the intersection of half-spaces with distance from the centre proportional to the surface energy of that face orientation; stated without proof by Wulff 1901, first complete proofs by Laue (1943) and Dinghas, extended to curved surfaces by Herring (1953); there are variants for particles on substrates (Winterbottom) and for growth velocities in place of energies (kinetic Wulff construction). Quantitative stability (shapes with near-minimal energy are near the Wulff shape) is known (Fonseca and Mueller; Figalli and Maggi, from memory).
- topic: CHEM.materials.catalysts-and-surfaces
- status: proven
- detail: S6. Missing: error propagation from surface energies computed with a stated error to the predicted particle shape and to the fraction of each facet exposed, which is what a catalyst design needs.
- type: variational theorem
- used: yes, nanoparticle shape modelling
- mark: in source
- source: S6

### R: Coarsening bounds: for the Cahn-Hilliard equation (phase separation of an alloy) the energy cannot decay faster than a power of time, so the characteristic domain size grows at most like t to the 1/3; for Ostwald ripening in dilute systems the Lifshitz-Slyozov-Wagner theory predicts the same 1/3 law and has been given an initial-value theory.
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Kohn and Otto 2002 for the upper bound on coarsening; Niethammer and Pego 2001 for LSW (from memory, not read). Missing: a matching lower bound valid for general initial data, and bounds that cover the role of elasticity, which stops coarsening in many alloys.
- type: rate bound
- used: used to interpret precipitate growth
- mark: own
- source: prior

### R: Compatible phases (Ball-James theory): an austenite phase and a martensite variant can meet across a stress-free planar interface if and only if the transformation stretch tensor satisfies the twinning-type compatibility equation (solvable exactly in terms of the middle eigenvalue of the stretch matrix and a vector condition); the cofactor conditions (middle eigenvalue exactly one plus further conditions) give supercompatibility, with all interfaces between phases and their twins stress-free. Alloys designed to meet the middle-eigenvalue-equals-one condition show very low hysteresis and ultra-low fatigue (titanium-nickel based films and Heusler alloys).
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Ball and James 1987, 1992; James, Zhang, Chen, Song and coauthors 2013 to 2015 (from memory, not read). This is a case where a mathematical condition predicted a materials property that was then realised by composition design. Missing: conditions for polycrystals and for realistic loading cycles with a guarantee of lifetime.
- type: exact compatibility condition used as a design rule
- used: yes, to design shape memory alloys
- mark: own
- source: prior

### R: Johnson-Mehl-Avrami-Kolmogorov kinetics: for nucleation at random (Poisson) locations with isotropic growth of the nuclei, the transformed fraction after time t is exactly 1 minus exp(-extended volume fraction), which gives the form 1 - exp(-k t^n); the Scheil additivity rule (adding up fractions of the incubation time over a changing temperature schedule) is valid exactly when nucleation and growth rates have the same temperature dependence (isokinetic condition, Cahn 1956).
- topic: CHEM.materials.alloys-and-metallurgy
- status: proven
- detail: Kolmogorov 1937; Avrami 1939; Cahn 1956 (from memory, not read). Missing: bounds for non-isokinetic transformations, which are the usual case in heat treatment, and for spatially correlated nucleation; a guarantee that a given time-temperature schedule reaches a target phase mix therefore holds only for the idealised cases.
- type: exact kinetic law with validity condition
- used: yes, in heat treatment modelling
- mark: own
- source: prior

### R: Weakest-link statistics and proof testing: if a brittle part fails when its worst flaw fails and flaw strengths are independent with a power-law lower tail, strength follows the Weibull distribution, with size effect (strength proportional to volume to the minus 1/m, m the Weibull modulus); after a proof test at stress sigma_p every surviving flaw is smaller than the critical flaw at that stress, which gives a guaranteed minimum lifetime under slow crack growth (Evans and Wiederhorn).
- topic: CHEM.materials.ceramics-and-glasses
- status: proven
- detail: Weibull 1939; Evans 1974 (from memory, not read). Missing: guarantees when flaws interact or when the part sees multiaxial stress and environment-dependent slow crack growth, to certify glass and ceramic parts by design rather than test.
- type: statistical limit law plus guarantee after test
- used: yes, for ceramics and optical glass
- mark: own
- source: prior

### R: Variational fracture: quasi-static brittle crack growth is modelled as energy minimisation with a surface energy per unit crack area (Francfort and Marigo 1998); minimisers exist in a space of special functions of bounded variation (Dal Maso and Toader), and the phase-field approximation of Ambrosio and Tortorelli converges to it (Gamma-convergence). The pure Griffith model has one material parameter (toughness) and cannot predict where a crack starts in an uncracked body without a flaw; nucleation needs a strength condition as a second parameter, and a single theory with both is not settled.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: From memory (Francfort and Marigo; Dal Maso and Toader; Ambrosio and Tortorelli; recent work on nucleation in phase-field models by Tanne, Kumar, Lopez-Pamies and coauthors). Missing: a validated, convergent model that predicts both nucleation and propagation with parameters from independent tests, with an error bound.
- type: existence and convergence theory with an open modelling gap
- used: phase-field fracture codes are used widely
- mark: own
- source: prior

### R: Rigidity theory of glass networks: constraint counting (Maxwell 1864; Phillips 1979; Thorpe 1983) gives an isostatic condition of 3 constraints per atom in three dimensions (degrees of freedom F = 3N - N_c - 6), with floppy networks below and stressed-rigid networks above; glass formation is best near the isostatic point. For bond-bending networks the exact rigidity of generic 3D structures is decided by a polynomial algorithm because the molecular conjecture of Tay and Whiteley (molecular frameworks behave like body-and-hinge frameworks, whose rigidity is characterised by tree decompositions) was proved by Katoh and Tanigawa in 2011.
- topic: CHEM.materials.ceramics-and-glasses
- status: proven
- detail: S7 for the counting argument and history; the molecular conjecture proof is from memory, not read. General generic rigidity of bar-joint frameworks in 3D remains open (RP-305). Missing: an exact link between topological rigidity and glass properties beyond the counting level, with bounds.
- type: counting criterion plus exact algorithm in a model class
- used: used to design glass compositions
- mark: in source
- source: S7

### R: Critical size for thermal runaway (Frank-Kamenetskii theory): for a self-heating body with Arrhenius heat release and conduction-limited cooling, a steady temperature profile exists if and only if the dimensionless parameter delta (heat release rate times size squared over conductivity, scaled) is below a critical value delta_c: 0.8785 for a slab, 2 for an infinite cylinder, 3.322 for a sphere (numerical for the sphere; closed form for slab and cylinder). Above delta_c the body explodes; near critical the time to explosion diverges. The only controlling parameter is the Damkohler number.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: S5. The model assumes a homogeneous body with uniform properties and fixed boundary temperature; it applies to bulk self-heating materials (stored fuels, cathode powders) and is a starting point for cells and packs. Missing: guarantees for layered cells with anisotropic conduction, temperature-dependent conductivity and gas release, which are the practical case.
- type: exact criterion for existence of steady state
- used: used for spontaneous ignition risk of stored materials
- mark: in source
- source: S5

### R: Onset of dendrites: in a binary electrolyte between electrodes at a current above the diffusion limit, the anion concentration at the cathode falls to zero at Sand's time (proportional to pi D times the square of the product of bulk concentration, charge number and Faraday constant over the square of the current density times the transference number), after which ramified growth starts (Chazalviel 1990); and linear stability of deposition against a separator of shear modulus G shows suppression of instability only if G is about twice the shear modulus of lithium (Monroe and Newman 2005).
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: From memory, not read. The modulus criterion is necessary in the model and not sufficient for real solid electrolytes, where cracks and grain boundaries matter. Missing: a guarantee (design rule with proof) that a given interface layer keeps contact and prevents filament growth over cycling at low pressure.
- type: onset criterion in a model
- used: used to rank electrolytes
- mark: own
- source: prior

### R: Observers for lithium-ion cells: for the single-particle model (diffusion in spherical particles with measured terminal voltage) a PDE backstepping observer estimates the internal lithium distribution with proved convergence; reference-governor and constraint-based charging protocols keep predicted internal variables within bounds.
- topic: CHEM.materials.battery-and-energy-materials
- status: partial
- detail: Moura, Krstic and coauthors (from memory, not read). Missing: a guarantee that survives model error from degradation (a changing cell), so fast charging with a lifetime guarantee needs a certificate under bounded parameter drift.
- type: estimator with proof in a reduced model
- used: used in research prototypes
- mark: own
- source: prior

### R: Kohn-Sham gap is not the fundamental gap: even for the exact density functional, the fundamental band gap (ionisation energy minus electron affinity) equals the Kohn-Sham gap plus the derivative discontinuity of the exchange-correlation functional, which is generally nonzero (Perdew and Levy 1983; Sham and Schluter 1983). So a gap computed from Kohn-Sham eigenvalues with any functional that is smooth in the electron number is not a prediction of the fundamental gap.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: From memory. Missing: functionals or corrections with a bounded gap error across materials, which hybrid and many-body (GW) methods address only empirically.
- type: structural limit
- used: understood in the field; shapes choice of methods
- mark: own
- source: prior

### R: Shockley-Queisser detailed-balance limit: the maximum efficiency of a single-junction solar cell where only radiative recombination is allowed is 33.7 percent (33.16 percent in one standard calculation) at band gap about 1.34 eV; silicon at 1.1 eV gives about 32 percent. For an infinite stack of junctions the limit is 68.7 percent under ordinary sunlight and 86.8 percent under full concentration.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: S4 (Shockley and Queisser 1961). The page also reports a 33.9 percent silicon/perovskite tandem cell (2023) exceeding the single-junction limit, and an estimated 77.2 percent limit for intermediate-band cells. Missing: limits that include non-radiative loss and material-dependent absorption.
- type: thermodynamic upper bound
- used: yes, as a benchmark
- mark: in source
- source: S4

### R: Migdal-Eliashberg theory of phonon-mediated superconductivity: vertex corrections are small by the ratio of phonon to electronic energy scale (square root of the mass ratio), so the critical temperature is determined by the electron-phonon spectral function from first principles; Allen and Dynes showed Tc approaches about 0.18 times the square root of lambda times the mean squared phonon frequency at strong coupling. No theory of comparable control exists for unconventional (cuprate-type) superconductors.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: partial
- detail: Migdal 1958, Eliashberg 1960, Allen and Dynes 1975 (from memory, not read). The theory plus electronic structure predicted high transition temperatures in hydrides before they were measured (from memory). Missing: a recipe valid for materials where correlation is strong, and a rigorous error bound for the Eliashberg step in real materials.
- type: controlled approximation with a regime of validity
- used: yes, in conventional superconductor prediction
- mark: own
- source: prior

### R: Daniels fibre bundle theorem: for a bundle of n parallel fibres with independent random strengths and equal load sharing, the bundle strength is asymptotically normal with mean n times the maximum over x of x times (1 minus F(x)), where F is the fibre strength distribution; for local load sharing there is no closed form, but chain-of-bundles models give approximate weakest-link results.
- topic: CHEM.materials.composites-and-structural-materials
- status: proven
- detail: Daniels 1945; Harlow and Phoenix 1978 (from memory, not read). Missing: a proved lower bound on strength of a layup with defects of stated size and number (V-023) that goes beyond equal load sharing.
- type: limit theorem
- used: yes, as the basis of composite strength statistics
- mark: own
- source: prior

### R: Free material optimisation: the problem of choosing the full stiffness tensor at each point of a structure (subject to a cost on trace) to minimise compliance can be written as a convex semidefinite programme with a global optimum; with manufacturing constraints (discrete ply angles, thickness steps, continuous fibre paths) the problem becomes non-convex and no global optimality certificate is known.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: Ben-Tal, Kocvara, Nemirovski, Zowe 1999 (from memory, not read). Missing: a rounding from the free optimum to a buildable layup with a proved bound on the loss; the target of V-025.
- type: convex relaxation with a missing rounding bound
- used: used as an upper bound in structural design research
- mark: own
- source: prior

### R: Lamination parameters: the in-plane and bending stiffness of a laminate depends on the stack only through a few integral parameters (lamination parameters), whose feasible region is convex-like and known in closed form in simple cases (for two in-plane parameters a parabolic boundary); designing in lamination-parameter space is convex, but recovering a stacking sequence with discrete ply angles from a target point in that space is a combinatorial problem for which only heuristics are known.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: Tsai and Pagano; Miki and Sugiyama; Fukunaga and Vanderplaats; Grenestedt and Gudmundson (from memory, not read). Missing: an exact or approximation-guaranteed stacking recovery with manufacturing rules (balance, contiguity, symmetry).
- type: convex design space with discrete recovery gap
- used: used in laminate optimisation
- mark: own
- source: prior

### R: Stress singularities: near a re-entrant corner, a bi-material interface edge or a crack tip, stress grows like r to the power minus s, where s is the smallest solution of a characteristic equation depending on geometry and material contrast (Williams 1952; Dundurs parameters for bi-material corners); at free edges of laminates the same mechanism drives delamination. For specified geometries there are material and angle combinations with s = 0 (no singularity).
- topic: CHEM.materials.composites-and-structural-materials
- status: proven
- detail: From memory, not read. Missing: design with a proof that no singularity occurs at free edges of a layup of given plies, and bounds on the interlaminar stress for a stated mesh-independent measure.
- type: exact exponent formula
- used: used in finite element practice
- mark: own
- source: prior

### R: Pointwise distance distribution (PDD): for a periodic set of points (a crystal), the table of sorted distances from each point of the unit-cell motif to its k nearest neighbours, with identical rows merged and weights, is an isometry invariant that is Lipschitz continuous under perturbation of atom positions, computable in near-linear time, and complete for periodic sets in general position. It identifies near-duplicate crystals: nearly 2 million crystals from the five largest databases were compared within 2 hours.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: partial
- detail: Widdowson and Kurlin (S2). Completeness is proved for sets in general position, not for all sets; exceptional (non-general) sets may share a distribution. Missing: a complete continuous invariant for all periodic sets, and use of such invariants in a learning model with approximation guarantees.
- type: generically complete continuous invariant
- used: used to detect duplicates in databases
- mark: in source
- source: S2

### R: Niggli and Selling-Delone reduction give a canonical choice of unit cell for each lattice, but the reduced form is discontinuous as a function of the lattice (arbitrarily close lattices can have far-apart reduced forms), so lattice-basis coordinates are not a valid continuous descriptor of crystals; continuous and complete descriptors of lattices (via Delone-based invariants) have been constructed recently.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: partial
- detail: Niggli 1928; Andrews and Bernstein 2014 on discontinuity; Kurlin 2022 on continuous invariants (from memory, not read; the motivation for continuity is stated on S2). Missing: for crystals with motifs, a fully complete and continuous invariant.
- type: invariant with continuity obstruction
- used: Niggli reduction used in crystallography software
- mark: own
- source: S2

### R: Out-of-distribution guarantees for learned material properties: no statement bounds the error of a learned model of a material property on a material class absent from training (new chemistry, new structure type). Standard learning theory bounds the error only under a shared distribution of training and test data, and the combined structure and composition space of materials is far from i.i.d.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: open
- detail: From memory; connected to the transfer bound in CHEM.synthesis. Missing: a measurable notion of distance between material classes, with a theorem that bounds extrapolation error as a function of it, for a stated model class.
- type: missing guarantee
- used: not used outside machine learning
- mark: own
- source: prior

### R: Permeability-selectivity trade-off: for polymer gas-separation membranes the best observed selectivity falls as permeability rises along an empirical upper bound (Robeson); Freeman's solution-diffusion argument gives its slope in terms of the squared ratio of the two penetrant diameters minus one, so the bound's shape is set by molecular size and chain-packing; it is not a proved limit, and membranes with rigid porous fillers or framework materials sit above the 1991 bound.
- topic: CHEM.materials.porous-materials-and-membranes
- status: open
- detail: Robeson 1991 and 2008; Freeman 1999 (from memory, not read). Missing: a derivation with hypotheses that gives a proved upper bound for a stated class of membranes (for example pore-network models with size-sieving), and a design that proves surpassing it.
- type: empirical bound with partial theory
- used: yes, as the standard benchmark
- mark: own
- source: prior

### R: Classification of periodic nets: three-dimensional framework structures (nets) can be put in a canonical form by barycentric placement and compared exactly; the edge-transitive nets are classified, with five regular nets in three dimensions (srs, nbo, pcu, dia, bcu); zeolite frameworks (four-connected nets) are infinite in number, with millions of hypothetical ones enumerated. Inverse design (given a target pore shape and gas, produce a framework that is stable and synthesisable) has no existence or uniqueness theory.
- topic: CHEM.materials.porous-materials-and-membranes
- status: partial
- detail: Delgado-Friedrichs, O'Keeffe, Treacy and others (from memory, not read). Missing: any theorem connecting pore geometry specification to topology, and a stability guarantee.
- type: classification with open inverse problem
- used: yes, the basis of reticular chemistry
- mark: own
- source: prior

## Link hints
- Crystallization conjecture status and NP-hardness with V-005: a certificate that no more stable form was missed is beyond what current theory supports, even for model potentials.
- Space-group classification with V-005 and V-199: search spaces for crystal forms of a molecule can be enumerated by symmetry type with a stated count.
- Pointwise distance distribution with V-028: checking whether a predicted material is really new before asking if it can be made.
- Missing convex-hull stability certificate with V-028: a rule on which computed materials can be made.
- Ball-James cofactor conditions with V-078 and V-357: shape-changing alloys that survive fatigue, designed from a compatibility condition.
- Kolmogorov and Cahn additivity with V-029: heat treatment schedules with a guarantee hold only for isokinetic transformations.
- Coarsening bound with V-029 and V-039: how fast precipitates or nanoparticles can coarsen at most.
- Weibull and proof test with V-030: ceramic and glass parts with strength guaranteed by design.
- Variational fracture gap with V-030 and V-143: printed or brittle parts qualified by computation need a model that predicts nucleation as well as growth.
- Rigidity of glass networks with V-020, V-359 and V-030: structured materials and glass design by constraint counting with an exact algorithm in 3D.
- Frank-Kamenetskii criterion with V-154: battery pack temperature limit guaranteed.
- Sand's time and Monroe-Newman with V-026 and V-160: interface design for solid-state batteries and fast charging with guaranteed lifetime.
- Eliashberg theory with V-326: predicting Tc from structure works for phonon superconductors and has no control for the hard cases.
- Kohn-Sham gap discontinuity with V-202: a functional that gives gaps for band-gap design.
- Daniels theorem, free material optimisation and lamination parameters with V-023, V-024, V-025 and V-401: strength lower bound, certification by analysis, certified global optimum for layups.
- Williams singularity exponents with V-023: free-edge delamination of composites designed to have no singularity.
- Wulff theorem with V-039 and V-204: nanoparticle shape and exposed facets from surface energies with error propagation.
- Permeability-selectivity bound with V-027: porous membranes designed from a specification.
- Net classification with V-027: pore network from topology.

## Impressions
The materials leaves split in two: finished classical theorems that have not been used to support machine design (Bieberbach, Wulff, Ball-James, Daniels, Weibull, Frank-Kamenetskii) and open or partial items that are about guarantees (crystallization, certificate of stability, rounding from convex relaxation to buildable layup, out-of-distribution error). The Ball-James compatibility story is the best case study of a mathematical condition turned into a designed property, and it suggests looking for analogues (phase compatibility conditions for batteries or ceramics). The crystallization review is candid that even basic questions are open; I would treat it as a map of what not to assume. Because I could not search, recent breakthroughs (the last five years) are under-represented.

## Not covered
Phase-field modelling numerics; molecular dynamics of materials; polymer physics and block copolymers (CHEM.soft); semiconductor device physics (ENG.electronics); topological band theory classification (held under MATH.pure and PHYS.condensed); magnetic materials; additive manufacturing process models; corrosion theory; high-entropy alloy design rules; superlubricity.
