# CHEM.soft.colloids-and-suspensions: Colloids and suspensions (result pass)

## Before reading
Colloid theory produces four kinds of result. (1) Exact statements in the Stokes (very slow, viscous) flow limit: resistance and mobility operators are symmetric and positive, reciprocal theorems, effective viscosity of dilute suspensions, settling speed and its fluctuations. (2) Exact reductions of the interaction: depletion as a pair potential, mean-field electrostatics, DLVO (the standard sum of van der Waals attraction and screened charge repulsion). (3) Finite assemblies: counting rigid clusters of spheres and the probability of each at equilibrium in the short-range sticky limit. (4) Kinetics: aggregation equations and gelation. The existing note for the parent subfield holds Einstein's dilute viscosity, jamming certificates, the scallop theorem, Onsager rods, particle-laden interfaces, and the crystallisation leaves (RP-758, RP-759, RP-379) are held elsewhere, so I skip those. I wrote leaves from memory first, then read four pages. Two things changed. I believed the divergence of velocity fluctuations in sedimenting suspensions (Caflisch and Luke) was a formal calculation open for mathematical confirmation only for dilute cases; the 2021 paper S1 proves it for non-dilute random suspensions without any minimal-distance assumption and also shows the screening by hyperuniformity (suppressed large-scale density fluctuations), but states that experiments do not clearly support hyperuniformity as the cause. I also assumed a rigid cluster of spheres needs at least 3n minus 6 contacts (Maxwell counting); S3 shows rigid clusters with fewer contacts exist and are common.

## Sources
- S1 | https://arxiv.org/pdf/2004.03240 | read in full: no (abstract, introduction including the review of the physics literature, model, informal statement of results, relation to previous works, about 330 lines of 7300; the proofs in sections 3 to 5 not read) | Duerinckx and Gloria 2021, rigorous theory of mean settling speed and velocity fluctuations of random suspensions | new leaves: 4
- S2 | https://arxiv.org/pdf/1508.01591 | read in full: no (abstract, introduction, interaction section headers and the conclusion read) | brief review of colloidal interactions; contains no theorems | new leaves: 0
- S3 | https://arxiv.org/pdf/1407.3285 | read in full: no (abstract, introduction, problem statement, discussion on completeness, bottleneck and weaker rigidity tests, conclusion; data sections skimmed) | Holmes-Cerfon 2016, enumeration of rigid clusters of hard spheres to 14 and maximal-contact clusters to 19 | new leaves: 3
- S4 | https://arxiv.org/html/1807.10796 | read in full: no (abstract, introduction and conclusion read; the group-theory and algorithm sections not read) | Zappa and Holmes-Cerfon 2019, symmetry number of flexible sticky-sphere clusters and partition functions | new leaves: 2

## Result leaves
### R: Mean settling speed is well-defined: for a random mixing suspension of rigid spheres sedimenting in a Stokes fluid in a periodic tank of size L, the mean settling speed of a particle converges to a constant as L grows to infinity in dimension greater than two (it diverges as log L in two dimensions and as L squared in one), which proves Batchelor's 1970s renormalisation (a macroscopic backflow cancels the divergent naive sum) with full hydrodynamic interactions and no requirement that particles be far apart.
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Duerinckx and Gloria 2021, using sensitivity calculus (Malliavin type), annealed regularity of the Stokes equation with random particles and mixing assumptions as multiscale functional inequalities. Dilute-only results existed (reflection method, Hofer, Mecherbet). Missing: the value of the coefficient beyond the dilute formula for non-dilute suspensions, and non-spherical or Brownian cases.
- type: well-posedness of a bulk property
- used: not used outside the field
- mark: in source
- source: S1

### R: Velocity fluctuations in sedimentation: for a random mixing suspension without long-range order the variance of a particle's settling velocity stays bounded only in dimension greater than four (it grows like log L in dimension four, and linearly with the tank size L in dimension three, matching Caflisch and Luke 1985; the exact exponent in lower dimensions was not read from the garbled display); if the suspension is hyperuniform (large-scale density fluctuations suppressed, structure factor vanishing at zero wave number) the critical dimension drops by two, so fluctuations are bounded in three dimensions.
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Duerinckx and Gloria 2021, Theorems 1 and 2. Justifies the blob-model scaling of Hinch and the pair-correlation condition of Koch and Shaqfeh. Missing: which mechanism actually removes the divergence in experiments (S1 says recent experiments do not clearly support hyperuniformity; stratification, inertia and wall effects are proposed in the physics literature).
- type: critical dimension and screening
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: determine what screens velocity fluctuations in real sedimenting suspensions, either by showing the experimentally observed steady state is hyperuniform to the needed degree, or by adding the missing effect (inertia, stratification, walls) to the model with a theorem.
- topic: CHEM.soft.colloids-and-suspensions
- status: open
- detail: S1 states the conclusion that either long-range order exists in experiments or additional effects must enter the model. Missing: a model with the extra mechanism and a proof of boundedness.
- type: unexplained mechanism
- used: not used outside the field
- mark: in source
- source: S1

### R: Homogenisation of sedimentation: for a dense suspension of small particles in a finite tank with rescaled gravity, the fluid velocity converges weakly to that of an effective Stokes fluid whose effective viscosity does not depend on gravity (same as for the non-sedimenting suspension), with a corrector describing the local flow.
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Theorem 3 of S1, on assumptions that the settling speed is bounded (dimension greater than two). The identity of the effective viscosity coefficient beyond the dilute Einstein value (second-order Batchelor-Green coefficient, about 5.2 in the physics literature) is not proved in the pages read; I believe it is still open as a value but did not find a statement either way.
- type: effective model
- used: not used outside the field
- mark: in source
- source: S1

### R: Rigid clusters of spheres are not constrained by Maxwell counting: there exist rigid clusters of identical hard spheres with fewer than 3n minus 6 contacts (hypostatic), clusters that are infinitesimally floppy yet nonlinearly rigid (about 2.5 percent of the rigid clusters found, called singular), clusters with circular deformation paths, and an 11-sphere cluster reachable from no other rigid cluster by breaking one contact.
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Holmes-Cerfon 2016 by numerical algebraic computation; each exhibited cluster is an exact solution of the contact equations, but the counts (rigid clusters for up to 14 spheres, maximal contacts up to 19) are not proved complete. Missing: a complete enumeration with proof, and the thermodynamic weight of hypostatic clusters (their importance is stated as unknown).
- type: counterexamples to a counting rule
- used: used as a catalogue for designing colloidal clusters
- mark: in source
- source: S3

### R: Open: a provably complete enumeration of rigid clusters of n identical spheres; in particular a proof that all non-singular rigid clusters are connected to each other by one-dimensional transition paths (break one contact, deform, form a new contact), which would make the fast path-following algorithm complete; and a test for weaker than pre-stress stability rigidity.
- topic: CHEM.soft.colloids-and-suspensions
- status: open
- detail: S3 gives the conjecture and notes the algorithm cannot reach the 11-sphere cluster with no one-dimensional path to it. Computational bottleneck: factorial growth of the number of clusters and growth of contact subsets to break (about 109 equivalent regular clusters per ground state at n = 19). Missing: proof, plus algorithms avoiding the subset search.
- type: completeness of a search
- used: not used outside the field
- mark: in source
- source: S3

### R: Equilibrium probability of a sticky-sphere cluster: in the limit of short-range attraction, the probability of a cluster is proportional to its partition function divided by its symmetry number, where the symmetry number is the size of the sticky symmetry group (permutations and reflections of the spheres that preserve contacts and can be reached by a continuous deformation that keeps all contacts and causes no overlap); an algorithm computes it and the partition functions of all connected clusters of six identical spheres were produced.
- topic: CHEM.soft.colloids-and-suspensions
- status: partial
- detail: Zappa and Holmes-Cerfon 2019. The algorithm alternates steepest descent with random sampling and has no guarantee; false negatives are caught by the group property, and the question of what false negative rate allows recovery of the whole group with high probability is posed as open. Larger clusters (the automorphism group alone can exceed 10^35 elements for 33 particles) are out of reach.
- type: equilibrium weight of an assembly
- used: used to design interactions for cluster self-assembly in research
- mark: in source
- source: S4

### R: Open: for any target cluster of N spheres of several species (partially distinguishable), a provable choice of pair interaction strengths whose equilibrium yield of the target exceeds a stated fraction, given the partition functions and symmetry numbers of all competing clusters; with the cost of computing these as N grows.
- topic: CHEM.soft.colloids-and-suspensions
- status: open
- detail: S4 says its data may be used to design interactions so spheres self-assemble into a desired structure and that the partially distinguishable case is obtained cheaply from the identical-sphere group; the design theorem itself is not stated. Related to the patchy-particle satisfiability result RP-378 held in another note.
- type: yield guarantee for finite assemblies
- used: not used outside the field
- mark: own
- source: S4

### R: Stokes mobility is symmetric and positive: for any collection of rigid particles in Stokes flow, the matrix mapping forces and torques to velocities (mobility matrix) is symmetric and positive definite (by the Lorentz reciprocal theorem and positivity of dissipation); the Rotne-Prager-Yamakawa approximation to it stays positive definite for all separations of equal spheres, whereas the simpler Oseen approximation fails at close range, which is what makes Brownian dynamics with hydrodynamic interactions well defined (noise with covariance equal to the mobility times two thermal energy).
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Recalled from memory (Rotne and Prager 1969; Yamakawa 1970). Fast methods for sampling the correlated noise at linear cost (positively split Ewald summation, Fiore, Balboa Usabiaga, Donev, Swan 2017) are constructions with proved convergence rates for the splitting; nothing in the four pages checked this. Missing: accurate positive-definite models of near-contact lubrication in dense suspensions.
- type: structure that enables sampling
- used: used in all Brownian and Stokesian dynamics codes
- mark: own
- source: prior

### R: Depletion as an exact pair potential: for hard spheres of diameter sigma in a bath of ideal polymer depletants of relative size q below about 0.1547 (so no three big spheres can share one depletant overlap), integrating out the depletant gives an effective Hamiltonian that is exactly pairwise additive (Asakura-Oosawa potential: minus the depletant pressure times the overlap volume); above that size it includes three-body and higher terms.
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Asakura and Oosawa 1954; exactness range from Dijkstra, van Roij and Evans (recalled, not checked). Missing: exact effective potentials for non-ideal depletants and for size ratios giving higher-body terms.
- type: exact effective interaction
- used: used to design depletion-driven assembly and gels
- mark: own
- source: prior

### R: No like-charge attraction in mean field: in Poisson-Boltzmann theory (mean-field electrostatics of ions around charged colloids), the force between two like-charged bodies in an electrolyte is always repulsive, even with boundary conditions fixing either charge or potential (Neu 1999; Sader and Chan 1999), so the observed attractions between like-charged colloids require ion correlations beyond mean field.
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Recalled from memory. What is missing: a controlled theory of when correlation-induced attraction appears (strong coupling) with proved bounds on the range of parameters.
- type: impossibility within a model
- used: used to qualify DLVO predictions
- mark: own
- source: prior

### R: Orbits of particles in shear: a rigid ellipsoid in simple shear flow in Stokes flow rotates along closed orbits (Jeffery 1922) with period depending on aspect ratio, and any axisymmetric body in Stokes flow behaves as an ellipsoid with an effective aspect ratio (Bretherton 1962), so shape-induced alignment and rheology of dilute rod and plate suspensions follow from a single number per particle.
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Recalled from memory. Missing: the same for non-axisymmetric shapes (orbit families are chaotic or drifting for some shapes), for Brownian rotation and for confinement.
- type: reduction to a single parameter
- used: used in fibre suspension rheology
- mark: own
- source: prior

### R: Smoluchowski aggregation and gelation: the coagulation equation for cluster sizes with kernel homogeneous of degree gamma has solutions with a finite-time loss of mass into infinite clusters (gelation) when gamma is greater than one (instantaneous when kernels grow fast enough, finite-time for the multiplicative kernel xy), and none when kernels grow at most linearly; the long-time shape of the size distribution (self-similar profile) is proved to exist for some kernels and its uniqueness is partly open.
- topic: CHEM.soft.colloids-and-suspensions
- status: partial
- detail: Recalled from memory (van Dongen and Ernst, Escobedo, Mischler, Perthame; Menon and Pego for scaling). Missing: complete characterisation of self-similar profiles for general kernels and a theorem linking physical (diffusion- or reaction-limited) kernels to measured gelation.
- type: threshold behaviour of a rate equation
- used: used in aerosol, colloid and polymer aggregation models
- mark: own
- source: prior

### R: Open: a definition of random close packing of hard spheres for which a theorem gives its density (about 0.64 observed) and shows it is sharp, rather than a protocol-dependent number; currently only protocol-dependent estimates, an upper bound by densest packing (pi over sqrt 18) and the jamming certificate exist.
- topic: CHEM.soft.colloids-and-suspensions
- status: open
- detail: "Maximally random jammed" (Torquato, Truskett, Debenedetti 2000) was itself found to need an order metric and a protocol; no mathematical result fixes the density. Missing: a limit theorem for a stated algorithm (such as random sequential addition with compression) with a proved density.
- type: undetermined constant
- used: used as an empirical number in granular and colloidal engineering
- mark: own
- source: prior

### R: Open: an exact (or rigorously bounded) value of the second-order coefficient of the effective viscosity of a suspension of hard spheres (Batchelor and Green's 5.2 times the volume fraction squared in the physics literature), including how it depends on the random arrangement; and the divergence of viscosity as volume fraction approaches random close packing.
- topic: CHEM.soft.colloids-and-suspensions
- status: open
- detail: The parent note's Einstein leaf states that the second-order correction exists whenever a mean-field limit does, without its value. I did not find a rigorous derivation of the value in the pages read. The divergence exponent near jamming is argued from lubrication scaling in the physics literature, not proved.
- type: effective coefficient
- used: used empirically (Krieger-Dougherty fits)
- mark: own
- source: S1

### R: Open: universality of the reversible-to-irreversible transition in periodically sheared suspensions (random organisation): above a critical strain amplitude particles no longer return to their starting positions after each cycle; its classification as an absorbing-state phase transition and the hyperuniform scaling of the structure it self-organises into have only numerical evidence.
- topic: CHEM.soft.colloids-and-suspensions
- status: open
- detail: Recalled from memory (Corte and Pine 2008, Hexner and Levine 2015). This links to hyperuniformity as in S1. Missing: any model with a proved transition and proved density fluctuation exponent.
- type: self-organisation into a hyperuniform state
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- Sticky-sphere cluster probabilities with V-051: provable yield of finite prescribed structures from DNA-coated or sticky particles.
- Open design leaf for partially distinguishable spheres with V-051: states the missing guarantee.
- Rigid cluster enumeration with V-050: lists competing polymorphs at small size, though not crystals.
- Rigid cluster enumeration and hypostatic clusters with V-189: designing pathways rather than bonds needs knowing metastable intermediates.
- Sticky-sphere probabilities with V-360: one stock mixture growing any of many stored structures needs hybrid-state weights.
- Sticky-sphere probabilities with V-522: protein-subunit assemblies with proved low error rate use the same weights of mis-assembled states.
- Settling and hyperuniformity leaves with V-089: multiscale models of separation with controlled error need bulk-velocity theory.
- Settling speed theorem with V-045: effective-viscosity homogenisation is the dense-suspension counterpart of flow laws for melts.
- Hyperuniform self-organisation leaf with V-037: self-assembled photonic crystals need controlled density fluctuations.
- Depletion exactness with V-050: exact pair potentials from depletion make polymorph-selection design a pair-interaction problem.
- Stokes mobility positivity with V-266: microfluidic circuits compiled from an assay rely on well-posed particle transport simulation.
- Jeffery and Bretherton orbits with V-054: shape-aware routing and sorting of particles in flows.
- Smoluchowski gelation leaf with V-051: aggregation threshold knowledge bounds yield of finite assemblies.

## Impressions
The most under-used results are the sticky-sphere partition functions and symmetry numbers: they convert a design question for finite assemblies into a computation that has an exact answer for small N, and the missing piece (a design theorem and a guaranteed symmetry algorithm) is crisp. The sedimentation theorems are surprising in that a 60-year-old formal calculation was made rigorous only in 2021 and they leave the experimentally relevant question (what screens the divergence) open. The review S2 added nothing precise. Everything marked prior was recalled from memory and not checked on a page.

## Not covered
Active and driven colloids, electrokinetics beyond the Poisson-Boltzmann leaf, rheology of dense frictional suspensions (shear thickening), Brownian dynamics numerics beyond the mobility leaf, colloidal crystal inverse design with isotropic potentials (partly held under the crystallisation leaves), and the contact-number theory for sphere packings (a 2016 paper found by search only, not opened).
