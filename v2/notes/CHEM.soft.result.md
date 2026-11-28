# CHEM.soft: Soft matter and polymers (result pass)

## Before reading
Soft-matter theory yields mathematical results in these families. (1) Exact statistical models of chain growth (copolymerisation as a Markov process, Flory-Schulz chain-length laws, gelation thresholds, random chain scission). (2) Energy-minimisation theory for pattern formers: the Ohta-Kawasaki and self-consistent field energies for block copolymers, Oseen-Frank and Landau-de Gennes energies for liquid crystals, with existence, regularity and defect theorems. (3) Geometry of foams and packings: Plateau's laws, honeycomb theorem, jamming certificates. (4) Flow of complex fluids: dilute-suspension viscosity (Einstein), Stokes-flow theorems (scallop theorem), and the well-posedness and numerical stability of polymer-fluid models (Oldroyd-B, bead-spring chains). (5) Thermodynamic design rules: Flory-Huggins miscibility, ceiling temperature for polymerisation, Pickering detachment energy, erosion kinetics. (6) Molecular theories that are still not derived (reptation, equilibrium of long rods). Existing leaves already cover: Weaire-Phelan and the Kelvin problem (RP-316), homotopy classification of liquid crystal defects (RP-324), Kepler and sphere packing (RP-315, RP-151), Laman rigidity count (RP-304), Stokes-flow shapes of least drag (RP-144). I do not repeat them.

## Sources
Direct page reads became possible partway through. Pages read in part (not whole) are marked.
- S1 | https://ar5iv.org/html/1405.5124 (Gaspard and Andrieux, Markov chain copolymerisation) | read in full: no, abstract, introduction and the kinetic-equation and steady-state sections (about the first 15 percent) | exact first-order Markov description of living copolymerisation with detachment | new leaves: 2
- S2 | https://arxiv.org/abs/1412.6234 (Shu, Song, Ou-Yang, Li) | read in full: abstract only | any-order terminal models with depropagation solved by truncation | new leaves: 1
- S3 | https://ar5iv.org/html/1912.00059 (van den Berg and Williams, Ohta-Kawasaki) | read in full: no, abstract, introduction and statement of caveats | computer-verified periodic minimisers in symmetry classes; phase diagram differs from self-consistent field theory | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/Weaire%E2%80%93Phelan_structure | read in full: no, history section | honeycomb theorem (Hales 1999), Plateau laws, Kelvin structure | new leaves: 1
- S5 | search: Landau-de Gennes minimisers | read in full: no (summary only) | Henao, Majumdar, Pisante; Majumdar and Zarnescu; Canevari, Majumdar, Stroffolini | new leaves: 1
- S6 | search: entangled melt constitutive equations | read in full: no (summary only) | thermodynamically consistent tube models (Kröger, Öttinger, Dolata and Olmsted); no well-posedness results found | new leaves: 1
- S7 | search: Einstein viscosity | read in full: no (summary only) | Gérard-Varet and Höfer; Gérard-Varet and Mecherbet | new leaves: 1
- S8 | search: Oldroyd-B and log-conformation | read in full: no (summary only) | Boyaval, Lelièvre, Mangoubi; Barrett and Boyaval; Constantin, Wu, Zhao, Zhu | new leaves: 1
- S9 | search: SCFT and Ohta-Kawasaki gyroid | read in full: no (summary only) | double gyroid minimality not proven; rigorous-numerics paper | new leaves: 0

## Result leaves
### R: Living copolymerisation with attachment and detachment rates depending on the last unit at the chain tip: in the steady regime the growing chain is exactly a first-order Markov chain, its growth velocity is attachment minus detachment flux, its entropy production equals the free-energy drive plus the Shannon disorder per monomer of the sequence, the Mayo-Lewis equation is recovered when detachment is negligible, and chain-length dispersity tends to one.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Gaspard and Andrieux (2014), exact solution of the infinite hierarchy of kinetic equations. Covers one-pot living growth in a constant monomer pool. Does not cover changing monomer concentrations (composition drift) or termination.
- type: exact solution giving sequence statistics
- used: not used outside the field
- mark: in source
- source: S1

### R: Any-order terminal models with depropagation (reversible growth where rates depend on the last k units) can be solved exactly by a closing truncation of the steady-state equations; the first-order factorisation conjecture is equivalent to the first-order Markov property, and zero-order (Bernoullian) factorisation fails in the terminal model.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Shu, Song, Ou-Yang, Li (2015). Only the abstract was read.
- type: closure of a hierarchy
- used: not used outside the field
- mark: in source
- source: S2

### R: Batch composition drift and its cure: in the terminal model with fixed reactivity ratios the monomer feed composition drifts during a batch according to the Skeist equation; an azeotropic composition (no drift) exists when both reactivity ratios are below one; a monomer feed schedule that keeps the instantaneous copolymer composition constant exists for any target composition, but a schedule that keeps the sequence statistics, not just composition, fixed with a stated error bound is not known.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: partial
- detail: Skeist (1946), Mayo and Lewis (1944): classical. The sequence-level control statement is my own formulation from the value list (V-047). A proof that a feed program bounds sequence drift is open.
- type: control with a guaranteed bound
- used: semi-batch copolymer reactors
- mark: own
- source: prior

### R: Chain-length laws: independent step-wise growth gives the most probable (Flory-Schulz) distribution with dispersity near two, and living growth with equal rates gives the Poisson distribution with dispersity one plus one over the mean chain length; a narrower distribution than Poisson from independent growth events is impossible, so narrower distributions need feedback or templating.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Flory (1936, 1940), Schulz (1939); the last claim is a statement about the Poisson model and does not exclude designed coupling between growth steps. Whether a chemistry-compatible feedback scheme can beat Poisson dispersity at bulk scale is open.
- type: lower bound for a model class
- used: polymer dispersity benchmarks
- mark: own
- source: prior

### R: Polymerisation thermodynamics and ceiling temperature: at temperature T the equilibrium monomer concentration is exp(enthalpy over R T minus entropy over R); above the ceiling temperature (enthalpy over entropy plus R log of monomer concentration) the polymer is unstable to depolymerisation; designs for clean depolymerisation therefore need a low enthalpy of polymerisation, and retention of material properties over repeated cycles is a separate, unproven design question.
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Dainton and Ivin (1948); standard thermodynamics. The cycle-retention claim is the open part (V-056).
- type: thermodynamic design rule
- used: chemically recyclable polymer design
- mark: own
- source: prior

### R: Random scission and recombination: a population of linear chains undergoing random scission has an exactly solvable chain-length distribution that tends to the most probable distribution, with number-average length falling as one over (one over the starting length plus rate times time); coupled with recombination, moments obey closed equations.
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Montroll and Simha (1940), Ziff and McGrady (1985) for exact solutions with rate laws; from memory. Branched chains and rates depending on position in the chain are not covered.
- type: exact distribution evolution
- used: tracking molecular weight in pyrolysis and mechanical recycling
- mark: own
- source: prior

### R: Erosion kinetics: for a slab, long cylinder or sphere that erodes at its surface at a constant rate the remaining mass fraction is (one minus rate times time over initial half-size) raised to the power one, two or three; whether degradation is surface or bulk is set by a dimensionless number comparing reaction and diffusion times (erosion number).
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: proven
- detail: Hopfenberg (1976) and Göpferich (1996), model results; real materials with autocatalysis deviate. Designing a polymer to a specified degradation curve is open.
- type: closed-form lifetime curve
- used: drug-release and compostable film design
- mark: own
- source: prior

### R: Flory-Huggins miscibility: two long-chain polymers of lengths N_A and N_B mix only if the interaction parameter chi is below (one half times (one over root N_A plus one over root N_B) squared), which tends to zero for long chains, so almost all mixtures of different polymers phase-separate.
- topic: CHEM.soft.polymer-physics-and-rheology
- status: proven
- detail: Flory (1942), Huggins (1941); mean-field theory (not rigorous in the lattice sense). Consequence: mixed plastic waste separates unless a compatibilizer is added.
- type: miscibility criterion
- used: blend design
- mark: own
- source: prior

### R: Compatibilizer design: for a mixture of k immiscible polymers there should be a copolymer (graft or block) composition whose addition makes the mixture stable at small domain size; a theorem that gives such a composition and a bound on domain size from the chain model alone is missing.
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: For two components, block copolymers lower interfacial tension and suppress coalescence (Leibler 1980s, self-consistent field theory); for contaminated mixed streams no guarantee exists. My own formulation (V-057).
- type: design with a guarantee, none yet
- used: not used outside the field
- mark: own
- source: prior

### R: Entangled polymer dynamics from first principles: the tube (reptation) theory predicts a plateau modulus and viscosity growing as the cube of chain length (observed exponent about 3.4); a derivation of the tube picture, with its parameters, from the microscopic chain model of Rouse chains with non-crossing constraints is open, and thermodynamically admissible tube-type equations (GENERIC form) exist but without existence and uniqueness theorems found.
- topic: CHEM.soft.polymer-physics-and-rheology
- status: open
- detail: Doi and Edwards (1978); Kröger, Fang, Öttinger (thermodynamically admissible reptation model); Dolata and Olmsted (2022). Rouse model (no constraints) is exact.
- type: derivation of an effective model
- used: moulding and fibre-spinning models
- mark: in source
- source: S6

### R: Free-energy-stable schemes for polymer fluids: for the Oldroyd-B model, discretisations of the log-conformation reformulation (Fattal-Kupferman) satisfy a free-energy bound with no positive-definiteness constraint on the conformation tensor and no time-step condition (backward Euler), and give global weak solutions for a regularised model; the same stability at strong stretching (high Weissenberg number) for the original model is not proven.
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: Boyaval, Lelièvre, Mangoubi (2009); Barrett and Boyaval. Global-in-time smooth solutions of Oldroyd-B for large data are open (small data and stress-diffusion versions are known: Constantin, Wu, Zhao, Zhu 2021). Global weak solutions for bead-spring (finitely extensible) chains coupled to Navier-Stokes: Barrett and Süli (from memory).
- type: structure-preserving numerics
- used: polymer flow simulation
- mark: in source
- source: S8

### R: Self-avoiding walks as a model of a single chain: in dimensions five and above the end-to-end distance scales as the square root of length (Hara and Slade); in two dimensions the connective constant of the honeycomb lattice is the square root of (2 plus the square root of 2) (Duminil-Copin and Smirnov 2012); the three-dimensional exponent (about 0.588) is not proven.
- topic: CHEM.soft.polymer-physics-and-rheology
- status: partial
- detail: Hara and Slade (1992); Duminil-Copin and Smirnov (2012); two-dimensional exponent 3/4 conjectured, tied to SLE8/3. Probably also in MATH discrete notes; kept for the polymer link.
- type: scaling exponent theorem
- used: polymer size scaling
- mark: own
- source: prior

### R: Ohta-Kawasaki energy for block copolymers: periodic minimisers in prescribed space-group symmetry classes can be computed with rigorous error bounds (a unique true critical point lies within a stated distance of the numerical one, with its stability index), but nothing proves that these are global minimisers, and the resulting phase diagram differs from self-consistent field theory away from weak segregation.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: partial
- detail: van den Berg and Williams (2019). Observed global minimisers in large domains: lamellae, hexagonal cylinders, double gyroid, body-centred cubic spheres, close-packed spheres. A proof that the double gyroid is a global minimiser anywhere is open.
- type: computer-assisted existence with open minimality
- used: phase-diagram design of copolymers
- mark: in source
- source: S3

### R: Ohta-Kawasaki minimisers in limits: in one dimension minimisers are periodic lamellae and the period is determined; in the strong-segregation limit in two dimensions a hexagonal lattice of small droplets is the conjectured optimum and proven in some regimes; in three dimensions no analogue is known for body-centred cubic spheres or gyroid.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: partial
- detail: Müller (1993) and Ren and Wei for one dimension; two-dimensional droplet results (Alama, Bronsard, Lamy and others) from memory, unchecked.
- type: ground-state classification
- used: not used outside the field
- mark: own
- source: prior

### R: Directed self-assembly with a guarantee: for a lamellar-forming system on a striped chemical guide pattern whose period matches the natural period, the global free-energy minimiser has no dislocations or bridges for guide-line width errors up to a stated tolerance, and thermal defect density is bounded by the nucleation barrier of a defect pair; neither statement is proved.
- topic: CHEM.soft.block-copolymers-and-directed-self-assem
- status: open
- detail: My own formulation for V-032 and V-048. Computer-assisted tools (S3) could verify minimiser properties for given parameters; the barrier bound needs a rigorous transition-path argument.
- type: tolerance theorem with defect-rate bound
- used: not used outside the field
- mark: own
- source: prior

### R: Dilute suspensions: the effective viscosity of a dilute suspension of non-overlapping rigid balls in Stokes flow is the fluid viscosity times one plus five-halves of the volume fraction (Einstein's formula), now proved under only a no-overlap and bounded-neighbour condition; the second-order correction exists as soon as a mean-field limit does (covering periodic and random stationary configurations).
- topic: CHEM.soft.colloids-and-suspensions
- status: partial
- detail: Gérard-Varet and Höfer (2020); Gérard-Varet and Mecherbet (2022), with Hillairet earlier. The value of the second coefficient (Batchelor) and the behaviour as volume fraction approaches jamming are not covered.
- type: effective-property derivation
- used: suspension rheology
- mark: in source
- source: S7

### R: Jamming certificates: a packing of hard frictionless spheres is jammed (locally rigid) exactly when a linear program has only the trivial solution, which gives a computer-checkable certificate; generic jammed packings need at least (dimension times number of spheres) plus one contacts (isostatic).
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Donev, Torquato, Stillinger, Connelly (2004); Connelly's rigidity theory. The density of the maximally random jammed state has no definition or proof of value (about 0.64 numerically).
- type: certificate by linear programming
- used: packing and granular design
- mark: own
- source: prior

### R: Scallop theorem: a swimmer whose shape changes by a reciprocal motion (the same sequence forward and backward) makes no net displacement in Stokes flow, so microscopic swimmers need two or more degrees of freedom that trace a loop.
- topic: CHEM.soft.colloids-and-suspensions
- status: proven
- detail: Purcell (1977); consequence of time-reversal symmetry of Stokes flow. Optimal strokes for three-sphere swimmers are known in model limits (Najafi and Golestanian).
- type: no-go from symmetry
- used: design of microswimmers
- mark: own
- source: prior

### R: Onsager and rod nematics: for long thin hard rods the second-virial theory shows an isotropic-to-nematic transition at a concentration of the order of one over (length times diameter squared), exact in the limit of infinite aspect ratio in the theory's own terms; a rigorous nematic phase has been proven for a lattice rod model in two dimensions, and is open for continuum rods in three dimensions.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: Onsager (1949); Disertori and Giuliani (2013) for the lattice model; bifurcation analysis by Carlen, Laurent, Lieb and others. Attributions from memory.
- type: ordering transition
- used: liquid crystal phase prediction
- mark: own
- source: prior

### R: Oseen-Frank minimisers: energy-minimising director fields exist and have a singular set (point defects) that is discrete in three dimensions (Schoen and Uhlenbeck for equal elastic constants; Hardt, Kinderlehrer, Lin for general constants).
- topic: CHEM.soft.liquid-crystals
- status: proven
- detail: attributions from memory. In two dimensions boundary conditions force total winding (topological), but placing defects at prescribed positions is a design problem not covered.
- type: regularity with count of defects
- used: defect location in cells
- mark: own
- source: prior

### R: Landau-de Gennes theory: as the elastic constant tends to zero minimisers of the Q-tensor energy converge to the Oseen-Frank minimiser away from its singular points; global minimisers at low temperature in three dimensions must be biaxial near defects, and uniaxial-restricted minimisers cannot be stable critical points; biaxial torus-like cores seen in simulation are not rigorously established.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: Majumdar and Zarnescu (2010); Henao, Majumdar, Pisante (2017); Canevari, Majumdar, Stroffolini for a variant. Abstracts only.
- type: limit theorem linking two energy models
- used: defect core modelling
- mark: in source
- source: S5

### R: Liquid crystal elastomer sheets: a thin sheet with a prescribed director pattern, on activation, tends to the non-Euclidean elasticity problem whose target metric is fixed by the director field and the stretch ratio; shapes that can be reached are the surfaces isometrically embedding that metric, but an exact inverse (given a surface, find the director pattern) exists only for the subclass of metrics of the allowed form.
- topic: CHEM.soft.liquid-crystals
- status: partial
- detail: Aharoni, Sharon, Kupferman (2014); Gamma-convergence of Kupferman and Maor; from memory. A complete characterisation of reachable shapes is open (V-053).
- type: forward theorem with partial inverse
- used: design of shape-changing materials
- mark: own
- source: prior

### R: Plateau's laws and the honeycomb theorem: area-minimising soap films meet only in the allowed ways (three films at 120 degrees along edges, four edges at the tetrahedral angle at vertices; Taylor 1976); in the plane, the least-perimeter partition into equal areas is the hexagonal honeycomb (Hales 1999).
- topic: CHEM.soft.gels-foams-and-emulsions
- status: proven
- detail: Taylor (1976); Hales (1999, honeycomb conjecture). The three-dimensional version is the Kelvin problem (existing leaf RP-316).
- type: local-structure classification and planar optimum
- used: foam geometry
- mark: in source
- source: S4

### R: Foam coarsening laws: in an ideal two-dimensional foam a bubble with n sides changes area at a rate proportional to n minus 6 (von Neumann-Mullins), and in three dimensions the growth rate of a bubble is given by a formula in its edge lengths and face angles (MacPherson and Srolovitz 2007).
- topic: CHEM.soft.gels-foams-and-emulsions
- status: proven
- detail: von Neumann (1952), Mullins (1956), MacPherson and Srolovitz (2007). No known law fixes the distribution of sizes at long time with a stability guarantee.
- type: exact rate law
- used: foam ageing models
- mark: own
- source: prior

### R: Gelation threshold by branching theory: for monomers of functionality f joined at random without loops, a gel (infinite network) forms when the fraction of reacted groups exceeds one over (f minus 1); real gels gel later because of closed loops; a rigorous threshold including loop corrections for finite-size networks is not available.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: partial
- detail: Flory (1941), Stockmayer (1943), exact on trees; percolation theory gives bounds on lattices. Stiffness from structure by affine and phantom network theory (Gaussian chains) is not rigorous.
- type: threshold for a global property
- used: gel recipe design
- mark: own
- source: prior

### R: Particle-laden interfaces: the energy to detach a spherical particle of radius r and contact angle theta from a fluid interface of tension gamma is pi r squared gamma times (one minus or plus cosine theta) squared, which is huge compared with thermal energy for particles above a few nanometres, so such particles stabilise emulsions (Pickering) nearly irreversibly.
- topic: CHEM.soft.gels-foams-and-emulsions
- status: proven
- detail: Pieranski (1980); Binks (2002), geometric result for flat interface. Coalescence arrest by dense particle layers is a collective problem not covered by the formula.
- type: closed-form energy
- used: emulsion formulation
- mark: own
- source: prior

### R: Cascades of imperfect separators: any target purity can be reached by a cascade of identical two-way separators with limited per-stage purity, with total flow bounded by a constant times the product flow (ideal cascade theory); the extension to mixed streams of several polymers with a stated product specification is open.
- topic: CHEM.soft.polymer-recycling-and-degradation
- status: partial
- detail: Cohen (1951), isotope separation; used here as a method, from memory. My own formulation for V-058.
- type: staged separation with flow bound
- used: sorting plants
- mark: own
- source: prior

## Link hints
- Markov chain copolymerisation with V-047: bound on sequence drift in one-pot copolymerisation.
- Truncation closure with V-046: sequence-exact polymers with a sequence-to-property map.
- Batch drift leaf with V-047: feed schedule with proved sequence control.
- Ohta-Kawasaki computer-assisted minimisers with V-049: block copolymer architecture design without trial.
- Ohta-Kawasaki and defect-free tolerance leaf with V-032 and V-048: directed self-assembly with provable defect rate.
- Landau-de Gennes limits with V-054: defect layouts in liquid crystals that trap or route particles.
- Elastomer sheet theorem with V-053: exact inverse design of liquid crystal elastomer shape change.
- Jamming certificate with V-050 and V-012: packings and assembly with proved structure (loosely).
- Plateau, honeycomb and coarsening laws with V-055: foam stability and stiffness from structure.
- Pickering detachment energy with V-055: emulsion stability.
- Ceiling temperature with V-056: clean depolymerisation to monomer.
- Random scission distribution with V-058: recycling planning tracking chain-length distribution.
- Flory-Huggins and compatibilizer leaf with V-057: mixed plastic waste made uniform.
- Erosion kinetics with V-059: degradation lifetime to a specified curve.
- Free-energy-stable schemes with V-045: stable flow law for entangled melts in strong stretching.
- Einstein viscosity with V-095: polymer processing with guaranteed properties (loosely).
- Cascades with V-058 and V-057: staged purification of mixed waste.

## Impressions
Most transferable: the exact Markov-chain solution of copolymerisation (sequence statistics from kinetics, with entropy production) looks like a seed for a theorem on sequence control; computer-assisted verified minimisers (rigorous numerics) applied to block copolymer energies is a way to turn phase-diagram design into checked statements, if a proof of global minimality can be added; free-energy-stable discretisations are an example of "guarantee by structure" that suits flow of complex fluids. The weakest area is entangled-melt theory, where the effective model is not derived from the chain model. Most leaves here concern models (Ohta-Kawasaki, Oseen-Frank) rather than designed systems, so only some will translate into guarantees about real materials.

## Not covered
Not read in full: nine sources, of which four were read in part (first sections only) and the rest by search summary. Searches: six topic searches (limit was eight). Not searched: gel and foam rheology, emulsion coalescence theory, polymer crystallisation, liquid crystal elastic theory beyond minimisers, glass transition theory (mode coupling), active matter. Many attributions marked "from memory" are unchecked.
