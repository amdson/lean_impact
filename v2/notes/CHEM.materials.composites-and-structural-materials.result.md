# CHEM.materials.composites-and-structural-materials: Composites and structural materials (result pass)

## Before reading
Results about composites and structural lattices fall into five kinds. (1) Exact laws of simple load-transfer models: shear lag along a fibre, the Aveston-Cooper-Kelly cracking stress, the kink-band compressive strength, the tension-shear chain of staggered platelets, the Hart-Smith joint plateau. (2) Statistical limit theorems for strength: the fibre bundle model and its avalanche statistics. (3) Counting and bound results for designed architectures: the Maxwell-Calladine count for trusses and the Hashin-Shtrikman stiffness limit that plate lattices reach. (4) Computational design problems with a known convex part and a hard discrete part: lamination parameters and stacking-sequence retrieval. (5) Open problems with no accepted law: multiaxial failure criteria, composite fatigue, cure-induced deformation, certified strength with defects. Already held in the tree for this topic: the Daniels theorem (RP-776), free material optimisation (RP-777), lamination parameters (RP-778), stress singularities (RP-779); nearby, the Hashin-Shtrikman bounds, the set of attainable elasticity tensors, quantitative homogenisation and constant-spacing toolpaths (RP-141, RP-220, RP-221, RP-139, RP-1507). I do not repeat those. Unaided list before reading: local load sharing; avalanche exponent; shear lag; staggered platelets; multiple matrix cracking; kink band; Maxwell-Calladine; isotropic stiffness limits of lattices; laminate feasible region and stacking retrieval; failure criteria; cure deformation; permeability of fibre beds; joint strength plateau; percolation thresholds; fatigue; defect-tolerant lattices; steered-fibre gap and overlap.

## Sources
- S1 | https://arxiv.org/pdf/0808.1375 (Pradhan, Hansen, Chakrabarti, failure processes in elastic fibre bundles, Reviews of Modern Physics) | read in full: no (introduction, section IV opening on local load sharing, section VI summary; the global load sharing derivations and the other models not read) | what the bundle models prove and what is left | new leaves: 2
- S2 | https://arxiv.org/pdf/1304.7226 (Gubarev, Kunin, Pospelov, lay-up optimisation with exact feasibility bounds on lamination parameters) | read in full: no (abstract, introduction and problem formulation; the remainder not read) | bi-level laminate design | new leaves: 1
- S3 | https://arxiv.org/pdf/2402.06455 (Wulff and others, quantum computing and tensor networks for stacking sequence retrieval) | read in full: no (abstract and introduction) | statement of the retrieval problem and the methods used so far | new leaves: 0 (feeds the leaf from S2)
- S4 | https://arxiv.org/pdf/2611.02622 (Singh and others, isotropic metamaterials at the Hashin-Shtrikman stiffness limit, November 2026) | read in full: no (abstract, introduction, conclusions; the equations and experiments not read) | stiffness limits of isotropic lattices | new leaves: 1
- S5 | https://arxiv.org/pdf/2512.13746 (Kiyani and others, probabilistic prediction of process-induced deformation in carbon/epoxy composites, revised May 2026) | read in full: no (abstract, introduction, conclusions and the limitation paragraph) | cure-induced deformation and cure-cycle optimisation | new leaves: 1
- Search summary only: one web search on the World-Wide Failure Exercises (WWFE-I, WWFE-II; lack of consensus among 19 criteria even for simple laminates; layup-dependent strength inputs hard to obtain without tests) | read in full: no (search summary) | | new leaves: 1
- Contradicted belief: I expected the isotropic beam lattice to approach the Hashin-Shtrikman limit with a good choice of strut layout; S4 says beam-based isotropic lattices reach at most about 0.17 of the (about 0.5) bound at low density, and only plate lattices approach it.

## Result leaves
### R: Avalanches in the equal-load-sharing fibre bundle: when n parallel fibres with independent strengths share load equally, the number of fibres that break together in one avalanche when the load is raised slowly follows, for large sizes, a power law with exponent -5/2 in the avalanche size, independent of the fibre strength distribution within a broad class (Hemmer and Hansen 1992), and the bundle is critical at its failure load, where the avalanche size diverges.
- topic: CHEM.materials.composites-and-structural-materials
- status: proven
- detail: Review S1 collects this with the avalanche statistics for several strength distributions (Weibull index 5 shown); the exponent is from memory of the original and the review (figure showing the avalanche size distribution was seen, the derivation not read). The result is for equal load sharing; the exponent changes for local load sharing.
- type: universal exponent at a failure threshold
- used: used to read acoustic emission from composites
- mark: in source
- source: S1

### R: Local load sharing bundles: when a fibre fails its load goes to the nearest surviving neighbours (in one dimension one on each side, which then carry F divided by N times (1 + half the number of failed neighbours) per fibre), the strength of the bundle is known in closed form only in special cases (for example when fibre strengths take two values), and its size dependence is weakest-link-like: the critical failure is a cluster of adjacent broken fibres whose size grows only slowly with the bundle size, so strength decreases with size much more than for equal load sharing.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: Harlow and Phoenix (1978, 1981, 1991), Duxbury and Leath (1994), Phoenix and Smith 1983 (page cites them; the closed form for general strength distributions is not given in S1 and is not known to me). Missing: a proven bound on the strength distribution of a real two- or three-dimensional laminate with stated load transfer, which is what a strength guarantee with defects (V-023) needs.
- type: limit theorem with open general case
- used: used in models of composite strength size effect
- mark: in source
- source: S1

### R: Shear lag along a fibre: for an elastic fibre embedded in an elastic matrix, with load transferred by interface shear, the fibre stress away from a break or end rises as E_f times strain times (1 - cosh(beta (L/2 - x)) / cosh(beta L / 2)) over a fibre of length L (Cox 1952), where beta depends on the shear modulus of the matrix and fibre spacing, so a fibre carries its full stress only beyond an ineffective length of order a few over beta, and the fraction of fibre strength used in a short fibre of length L is 1 - tanh(beta L / 2) / (beta L / 2); with a constant interface shear strength tau, the critical length is sigma_f d / (2 tau).
- topic: CHEM.materials.composites-and-structural-materials
- status: proven
- detail: Exact within the shear-lag model (from memory, not read). Missing: a version for fibres of finite length with random orientation and waviness that carries a proved strength bound; for nanotube fibres (V-1263) the load transfer is by weak bundle contacts and the model is not validated.
- type: exact load-transfer law
- used: yes, in short-fibre composite design
- mark: own
- source: prior

### R: Tension-shear chain of staggered platelets: in a composite of stiff platelets of aspect ratio rho staggered in a soft matrix that carries shear tau, the stiffness is controlled by the product of aspect ratio and the square root of the stiffness ratio of platelet to matrix, strength is set by the matrix shear yield for small aspect ratio and by platelet strength for large, and the best strength-toughness combination arises at a critical aspect ratio of order sigma_platelet / (2 tau_matrix); platelets thinner than a flaw-insensitive size do not break from flaws (Jaeger and Fratzl 2000; Gao 2003, from memory, not read).
- topic: CHEM.materials.composites-and-structural-materials
- status: proven
- detail: Derived in a tension-shear chain model with two-dimensional overlap geometry. Missing: a proved optimality statement over all architectures (not only brick-and-mortar) and for three-dimensional plate arrangement at part scale with self-repair (V-1270); no theorem for hierarchical architectures beyond scaling arguments.
- type: scaling and optimal aspect ratio
- used: used as a design principle for nacre-like materials
- mark: own
- source: prior

### R: Multiple matrix cracking in ceramic matrix composites: for a brittle matrix reinforced by aligned fibres with a weak interface (sliding with constant friction tau), the stress at which the matrix first cracks and cracks continue across the whole specimen at constant stress is the cube root of an expression proportional to tau, matrix fracture energy, fibre volume fraction squared and modulus ratios (Aveston, Cooper and Kelly 1971; steady-state version by Budiansky, Hutchinson and Evans 1986), and the final crack spacing lies between one and two times a characteristic length, so a composite tolerates damage before fibres break.
- topic: CHEM.materials.composites-and-structural-materials
- status: proven
- detail: Closed form within the stated model (from memory, not read). Missing: the same law with a statistical distribution of matrix flaws and interface properties that depend on temperature and oxidation (which is why ceramic composites fail at high temperature in service).
- type: exact law inside model
- used: yes, to design ceramic matrix composites for hot engine parts
- mark: own
- source: prior

### R: Kink-band compressive strength: a unidirectional composite with fibres misaligned by an initial angle phi fails in compression by kinking at a stress of about tau_y / (gamma_y + phi), with tau_y the matrix shear yield stress and gamma_y its shear yield strain (Argon 1972; Budiansky 1983), which is far below the fibre microbuckling upper bound G_m / (1 - V_f) (Rosen 1965); a misalignment of about 1 to 2 degrees therefore explains why compressive strength of carbon fibre composites is only a fraction of tensile strength.
- topic: CHEM.materials.composites-and-structural-materials
- status: proven
- detail: Derived in a rigid-plastic kinking model (from memory, not read). Missing: a compressive strength distribution computed from measured fibre waviness statistics (not one angle) with a proved bound, and the same for mixed loads.
- type: strength from imperfection
- used: yes, in compression design allowables
- mark: own
- source: prior

### R: Stacking-sequence design is bi-level and its second level is open: in classical laminate theory the in-plane stiffness of a symmetric laminate with ply angles from a finite set is linear in the fractions of plies at each angle through four lamination parameters (so the feasible set is the convex hull of the points (cos 2 theta, cos 4 theta, sin 2 theta, sin 4 theta) for the allowed angles and the map from ply counts to the in-plane parameters is invertible only when four angles are used), while the bending stiffness and buckling load depend on the order of the plies through four more parameters; designs are found by optimising ply counts and lamination parameters first (outer level) and then recovering a stacking sequence that meets blending and manufacturing rules (inner level), for which only heuristics (layer-wise, branch and bound, beam search, genetic algorithms, quantum and tensor-network variants) are used.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: The structure is proved by the page S2; the exact feasible region of bending parameters for a given number of plies is given there by an exact description in terms of ply counts (read in outline). What is missing and not stated in either S2 or S3: a complexity classification of stacking-sequence retrieval (polynomial algorithm, NP-hardness, or approximation ratio) with the usual manufacturing rules (symmetry, balance, contiguity, ply drop-off blending), and a certificate of global optimality (V-025). This extends the held RP-778 and RP-777.
- type: bi-level design with open discrete level
- used: yes, in aerospace laminate sizing
- mark: in source
- source: S2, S3

### R: No accepted multiaxial failure criterion for laminates: the first World-Wide Failure Exercise compared nineteen criteria for the strength of laminates under combined loading and found significant differences between their predictions even for simple, well-studied laminates; the second exercise (three-dimensional stress states) found only some criteria satisfactory in most cases and noted that layup-dependent strength inputs are hard to obtain without tests; no criterion comes with a proved or calibrated error bound that would allow certification by analysis.
- topic: CHEM.materials.composites-and-structural-materials
- status: open
- detail: From search summaries (Hinton, Kaddour and Soden compile WWFE-I as a book); not read in full. What is missing: a criterion derived from constituent properties and microstructure (fibre, matrix, interface) with a stated validity domain and error bound for every load path; V-024 and V-401 require it.
- type: missing predictive law
- used: criteria such as Tsai-Wu, Puck and LaRC are used in practice
- mark: in source
- source: search summary

### R: Cure-induced deformation: during curing a thermoset composite develops residual stress from the mismatch of fibre and matrix thermal expansion and from matrix shrinkage, partial release of which on demoulding gives process-induced deformation (spring-in of curved parts, warpage of asymmetric laminates); a two-mechanism model (thermal expansion/shrinkage and cure shrinkage) validated against manufacturing trials for a carbon/epoxy prepreg predicts final deformation, cure-cycle optimisation reduces residual stresses by about 25 to 30 percent in the cited work, and an operator-learning surrogate with ensemble Kalman inversion quantifies uncertainty; intermediate histories of degree of cure, viscosity and deformation remain unvalidated by time-resolved experiments.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: From S5 (limitation paragraph read). The simple closed-form spring-in estimate of Radford and Rennick (change of angle proportional to the angle times the difference of in-plane and through-thickness thermal and chemical strain, from memory) is the classical baseline. Missing: a cure schedule with a computed bound on residual stress and distortion that holds for scatter in resin and fibre properties; a proof of which cure cycles give zero locked-in stress (V-1267) is not available.
- type: process model with unvalidated parts
- used: yes, in tooling compensation
- mark: in source
- source: S5

### R: Maxwell-Calladine count for trusses: for a pin-jointed frame with b bars and j joints in three dimensions, the number of mechanisms m minus the number of independent states of self-stress s equals 3j - b - 6 (2j - b - 3 in two dimensions), so b - 3j + 6 greater than or equal to zero is necessary for a rigid, stretch-dominated frame, and lattices that are stretch-dominated have stiffness proportional to relative density while bending-dominated lattices (foams) have stiffness proportional to its square.
- topic: CHEM.materials.composites-and-structural-materials
- status: proven
- detail: Maxwell 1864 and Calladine 1978 (count); the scaling of stiffness with density is by Deshpande, Ashby and Fleck 2001 (from memory, not read). The count is necessary not sufficient and says nothing about robustness; redundancy (states of self-stress) means removal of a bar does not release a mechanism, which is the starting point for defect tolerance (V-020).
- type: exact counting identity
- used: yes, in lattice design
- mark: own
- source: prior

### R: Stiffness limits of isotropic lattices: isotropic beam lattices (combinations of simple, body-centred and face-centred cubic trusses) have relative specific modulus at most about 0.17 as density goes to zero, whereas the Hashin-Shtrikman upper bound is about 0.5; closed-cell plate lattices combining simple, body-centred and face-centred cubic plates in volume ratios x : (0.4 to 0.25 x) : (0.6 to 0.75 x) are predicted to reach the bound (Berger and others; Tancogne-Dejean and others), a procedure fitting plate orientations by solving the isotropy conditions finds that at least six plates are needed for an ultrastiff isotropic lattice (six plates give a dodecahedron-type cell, seven the plate cubic octet), and a 3D-printed six-plate lattice reached 90 percent of the bound at relative density 0.4.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: From S4 (abstract, introduction, conclusion). Missing: open-cell (manufacturable without trapped powder) isotropic lattices at the bound, shown by theorem or counterexample; the best strength, buckling and fracture properties at the same stiffness (a Pareto set); and a size-independent homogenisation guarantee for finite parts (V-021). The attainable-tensor question (RP-221) is the general form.
- type: bound attained by construction
- used: not used outside the field
- mark: in source
- source: S4

### R: Boundary layers in periodic homogenisation: for a periodic structure of period epsilon in a bounded domain, the error of the homogenised solution in energy norm is of order the square root of epsilon in general because of boundary layers, improved to order epsilon only for special (flat, aligned) boundaries or with boundary corrector terms (Allaire and coworkers, Moskow and Vogelius, from memory); for a lattice of only a few cells the asymptotic argument gives no error bound, so a part that is only tens of cells wide may deviate from the unit-cell prediction by amounts that are not bounded.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: From memory, not read. Missing: explicit, computable error bounds that apply to a specific finite lattice with free boundaries and defects, which V-021 asks for; the held quantitative homogenisation leaf RP-139 is for random media.
- type: asymptotic error order
- used: yes, as a rule of thumb for representative volume elements
- mark: own
- source: prior

### R: Steered-fibre coverage: for a surface with a prescribed direction field (stress directions) and tows of fixed width w with maximum curvature 1/r_min and angle deviation at most delta from the field, the minimum total area of gaps and overlaps that any placement must leave is not known; the exact-field case is obstructed unless the curves orthogonal to the field are geodesics (held RP-1507), but the best attainable trade of angle deviation against gap and overlap area, and an algorithm that achieves it, has no theorem.
- topic: CHEM.materials.composites-and-structural-materials
- status: open
- detail: Posed by me from RP-1507 and V-1023; the cases of flat panels with constant curvature of the field are probably solvable in closed form (not checked). Missing: a lower bound on gap-plus-overlap area in terms of the geodesic curvature of the field and the deviation allowed, and a placement scheme meeting it up to a constant.
- type: covering problem with a geometric obstruction
- used: not used outside the field
- mark: own
- source: prior

### R: Permeability of fibre beds: for Stokes flow across a square array of parallel cylinders of volume fraction c below the touching limit, the permeability near close packing follows the lubrication scaling K proportional to ((c_max / c)^(1/2) - 1)^(5/2) (Gebart 1992; Keller 1964), and the dilute limit has a logarithm (Hasimoto 1959); for dual-scale preforms (tows and gaps) flow ahead in the gaps traps voids, and the void fraction is minimised near a capillary number of about 0.01 (an empirical optimum, not a theorem).
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: From memory, not read. Missing: a computed bound on final void content for a stated resin, preform and vacuum or pressure schedule, with gas transport included, which is what out-of-autoclave aerospace-grade laminates (V-1271) need.
- type: asymptotic permeability plus empirical void rule
- used: yes, in infusion process simulation
- mark: own
- source: prior

### R: Bonded joint load plateau and the invisible weak bond: in a single-lap or double-lap adhesive joint the shear stress concentrates at the overlap ends (Volkersen 1938; Goland and Reissner 1944 for peel), so beyond a certain overlap length the load capacity per width stops growing (for an elastic-plastic adhesive of Hart-Smith, the plateau is of order 2 times the square root of 2 times adherend modulus times thickness times adhesive shear strength times the strain energy density to failure, from memory), the middle of the overlap carries nearly no load; and a kissing bond (surfaces in contact with no strength) reflects ultrasound almost like a good bond, so nondestructive testing cannot tell a weak bond from a good one.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: Closed forms are exact in the stated models (from memory, not read). The inverse statement about kissing bonds is a physical fact reported in the field, not a theorem; missing is a proof or counterexample that no linear ultrasonic measurement identifies bond strength, and an alternative measurement that does (V-1264); also the joint geometry with built-in crack arrest and a proof that a weak bond cannot cause failure (V-1265).
- type: exact closed form plus an unsolved inverse problem
- used: yes, in joint sizing
- mark: own
- source: prior

### R: Percolation thresholds for conductive composites: bond percolation on the square lattice has critical probability exactly 1/2 (Kesten 1980), site percolation on the triangular lattice also exactly 1/2, and for random networks of thin rods (fillers such as carbon nanotubes) the critical volume fraction scales inversely with aspect ratio with a constant that has no exact value (numerical constants only); thus the fraction of conducting filler needed for a conducting path in a composite is known only by simulation for rod networks, and exact values exist only for a few lattices.
- topic: CHEM.materials.composites-and-structural-materials
- status: partial
- detail: Exact values from memory (Kesten; Sykes and Essam). Missing: an exact or rigorously bounded critical density for three-dimensional random rods of given aspect ratio, and conduction exponents; useful for conducting and sensing composites and for nanotube fibres (V-1263).
- type: exact thresholds on lattices, numerical in continuum
- used: yes, to choose filler loading
- mark: own
- source: prior

### R: No first-principles fatigue life for composites: the number of cycles to failure of a laminate under a load history is described by empirical S-N curves, strain-life or fatigue-life diagrams (Hashin and Rotem; Talreja), not by a model that derives life from fibre, matrix, interface and layup; damage in composites accumulates by many interacting modes (matrix cracking, delamination, fibre breaks), none of which gives a Paris-law-type exponent with proved range.
- topic: CHEM.materials.composites-and-structural-materials
- status: open
- detail: From memory, not read. Missing: a damage-evolution model with measurable constituent parameters that predicts S-N curves of a new layup with stated error (V-1272) and a safe design rule with proved lower bound on life.
- type: missing predictive law
- used: used as empirical design curves
- mark: own
- source: prior

## Link hints
- Local load sharing bundles with V-023: a proved strength lower bound with defects needs a limit theorem beyond equal load sharing.
- Avalanches in the equal-load-sharing bundle with V-024: acoustic emission and damage progression as a certification measurement.
- Stacking-sequence design is bi-level and its second level is open with V-025: a certificate of global optimality for ply design.
- No accepted multiaxial failure criterion with V-024 and V-401: certification by analysis needs a validated failure law.
- No first-principles fatigue life with V-1272: the leaf is the capability.
- Cure-induced deformation with V-1267 and V-1268: locked-in stress and first-cure tolerance.
- Permeability of fibre beds with V-1271: void-bounded cure schedules from flow and gas transport.
- Bonded joint load plateau and the invisible weak bond with V-1264 and V-1265: the nondestructive identification question and the crack-arrest geometry.
- Stiffness limits of isotropic lattices with V-021 and V-031: lattices at the bound and the finite-size guarantee.
- Maxwell-Calladine count for trusses with V-020: defect-robust lattices from states of self-stress.
- Steered-fibre coverage with V-1023: the leaf is the capability.
- Tension-shear chain of staggered platelets with V-1270: nacre-like structural material at part scale.
- Shear lag along a fibre with V-1263: load transfer between nanotubes in a fibre.
- Percolation thresholds for conductive composites with V-1263: filler network design.
- Kink-band compressive strength with V-023: knockdown from fibre waviness is the missing statistical piece.
- Multiple matrix cracking in ceramic matrix composites with V-1259: damage-tolerant ceramic hot structure.

## Impressions
The most transferable are the counting and bound results for architected materials (Maxwell-Calladine, Hashin-Shtrikman, the plate-lattice construction) and the open discrete level in laminate design, which is a clean combinatorial question (complexity of stacking-sequence retrieval) that could be settled by a proof. The weakest area is the lack of any predictive law for failure under general loading and for fatigue, where only comparisons exist. The exercises here are mostly model-level statements; items marked "from memory" were not verified.

## Not covered
Natural fibre composites, thermoplastic welding, impact and damage tolerance, Poisson-ratio and negative-stiffness metamaterials, thermal and electrical properties of composites, textile composites and braids, concrete and wood.
