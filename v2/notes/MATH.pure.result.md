# MATH.pure: Algebra, number theory, geometry, topology and logic (result pass)

## Before reading
Pure mathematics here gives structure theorems, classifications, universality results and certificates. The parts that connect to designed systems: rigidity and folding (when a built mechanism is stiff, unique or can jam), tilings and self-assembly (what local rules force globally), knots and topology (defects, persistent homology, quantum braiding), and computational algebra (Groebner bases, positivity certificates, certified roots, codes from fields and expanders). Recurring types: a local rule forces a global property; a certificate of uniqueness or positivity; a universality theorem showing a design problem is as hard as a general one.

## Sources
- S1 | https://arxiv.org/abs/2303.10798 | read in full: no (abstract only, summarised) | aperiodic monotile | new leaves: 1
- S2 | https://en.wikipedia.org/wiki/Persistent_homology | read in full: no (summarised by fetch) | stability and speed results | new leaves: 1
- S3 | https://en.wikipedia.org/wiki/Rigidity_(mathematics) | read in full: no | page did not cover framework rigidity | new leaves: 0
- Note: the web search budget ran out after one search, so steps 5 and 6 were only partly done. Most leaves are from memory and need a check on dates.

## Result leaves
### R: In the plane, a generic bar-and-joint framework with n joints is rigid exactly when it has 2n-3 bars and every subset of k>=2 joints spans at most 2k-3 bars (Laman's count); a quadratic-time pebble-game algorithm tests this.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Laman 1970; pebble game Jacobs-Hendrickson 1997.
- type: exact combinatorial test for a geometric property
- used: geometric constraint solvers in CAD, protein flexibility software
- mark: own
- source: prior

### R: In three or more dimensions no combinatorial characterisation of generic rigidity is known; the simple bar-count is necessary but not sufficient (the double banana is a counterexample).
- topic: MATH.pure.differential-geometry-and-topology
- status: open
- detail: Decades of attempts; only special classes (body-bar, body-hinge, panel-hinge) are settled.
- type: open problem, characterisation
- used: structure design, molecular flexibility
- mark: own
- source: prior

### R: A generic framework in dimension d is globally rigid (one realisation for the given bar lengths) exactly when it has a stress matrix of rank n-d-1, and global rigidity is a generic property; in the plane it holds iff the graph is 3-connected and redundantly rigid.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Connelly 2005 (sufficiency), Gortler-Healy-Thurston 2010 (necessity), Jackson-Jordan 2005 (plane).
- type: certificate of uniqueness
- used: sensor-network localisation, distance-geometry in molecule structure
- mark: own
- source: prior

### R: Universality of linkages: every compact real algebraic set is, up to a diffeomorphism, a connected component of the configuration space of a planar linkage (bars and pivots); a related universality holds for point configurations (Mnev).
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Kapovich-Millson 2002; Mnev 1988.
- type: universality theorem
- used: not used outside the field; shows design problems for mechanisms are as hard as general algebraic problems
- mark: own
- source: prior

### R: There exist closed flexible polyhedra (Connelly 1977), and every flexible polyhedron keeps constant volume (bellows theorem); convex polyhedra are infinitesimally rigid (Dehn 1916, Cauchy 1813).
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Connelly 1977; Connelly-Sabitov-Walz 1997.
- type: local rule giving global rigidity
- used: paper and sheet folding, deployable structures
- mark: own
- source: prior

### R: Tensegrity stress certificates: a framework with a proper equilibrium stress that is positive definite on the flex space (super-stable) is rigid, and this is checkable by a semidefinite computation.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Connelly 1982; Connelly-Whiteley 1996.
- type: certificate of rigidity
- used: tensegrity and cable structure design
- mark: own
- source: prior

### R: Deciding whether a crease pattern folds flat is NP-hard, and deciding whether it folds by rigid panels is NP-hard; local flat-foldability at one vertex is exactly characterised (Kawasaki, Maekawa).
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Bern-Hayes 1996; Akitaya et al. 2020.
- type: complexity classification
- used: origami engineering design tools
- mark: own
- source: prior

### R: For a degree-four fold vertex the full set of rigid folding branches is classified, but a theorem that a whole crease pattern cannot branch (jam) at its flat state is known only for special families (Miura-ori type) and open in general.
- topic: MATH.pure.differential-geometry-and-topology
- status: partial
- detail: Tachi, Waitukaitis-Menaut-Chen-van Hecke ~2020 classify vertices; general no-branching guarantee missing.
- type: design guarantee
- used: not used outside the field
- mark: own
- source: prior

### R: An aperiodic monotile exists: the 'hat' (13-sided polygon from eight kites) tiles the plane, but only non-periodically; the 'spectre' does so even allowing mirror images.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Smith-Myers-Kaplan-Goodman-Strauss 2023; computer-assisted combinatorial proof plus an incommensurability proof.
- type: construction
- used: not used outside the field
- mark: in source
- source: S1

### R: Wang tiles: whether a finite set of coloured square tiles tiles the plane is undecidable, because some sets tile only aperiodically and tilings can simulate Turing machines.
- topic: MATH.pure.logic-and-foundations
- status: proven
- detail: Berger 1966; Robinson 1971; smaller sets since.
- type: undecidability, simulating computation
- used: basis for programmable DNA tile assembly
- mark: own
- source: prior

### R: Self-assembly with a finite tile set can build an n-by-n square using Theta(log n / log log n) tile types, and this count is optimal; proofreading tile sets cut the error rate by building redundancy into each tile.
- topic: MATH.pure.differential-geometry-and-topology
- status: partial
- detail: Rothemund-Winfree 2000; Adleman et al. 2001; Winfree-Bekbolatov 2003. Provable error rates under growth kinetics are only partly known.
- type: construction with optimality bound
- used: DNA tile experiments
- mark: own
- source: prior

### R: In dimensions 8 and 24 the densest lattice sphere packings (E8 and Leech) are the densest of any packing; for three dimensions the Kepler packing is optimal with a computer proof checked formally.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Viazovska 2016; Cohn-Kumar-Miller-Radchenko-Viazovska 2017; Hales et al. 2014-17 (Flyspeck).
- type: optimality certificate
- used: good lattice codes for channels
- mark: own
- source: prior

### R: The densest or lowest-surface-area foam of equal-volume cells is conjectured to be the Weaire-Phelan structure; Kelvin's conjecture was disproved by it, and optimality is unproved.
- topic: MATH.pure.differential-geometry-and-topology
- status: open
- detail: Weaire-Phelan 1994; no proof of optimality in 3D.
- type: open optimisation
- used: foams, cellular materials
- mark: own
- source: prior

### R: Triply periodic minimal surfaces such as Schwarz P and the gyroid exist as embedded surfaces and form families with prescribed symmetry.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Schwarz 1865; Grosse-Brauckmann-Wohlgemuth 1996 (gyroid).
- type: family of constructions
- used: gyroid lattices in additive manufacturing
- mark: own
- source: prior

### R: Unknot recognition is in NP and co-NP, and can be done in quasi-polynomial time (n to the power of a polylogarithm); whether polynomial time is possible is open.
- topic: MATH.pure.differential-geometry-and-topology
- status: partial
- detail: Hass-Lagarias-Pippenger 1999; Lackenby 2021.
- type: algorithm with proved bound
- used: DNA and polymer entanglement analysis
- mark: own
- source: prior

### R: Exactly computing the Jones polynomial of a knot is #P-hard, yet approximating it at certain roots of unity is complete for efficient quantum computation.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Jaeger-Vertigan-Welsh 1990; Aharonov-Jones-Landau 2006.
- type: hardness and completeness
- used: topological quantum computing
- mark: own
- source: prior

### R: Braiding of Fibonacci anyons is universal for quantum computation, with approximation by Solovay-Kitaev compilation.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Freedman-Larsen-Wang 2002.
- type: universality
- used: topological quantum hardware
- mark: own
- source: prior

### R: Persistent homology is stable: perturbing a function by epsilon moves its persistence diagram by at most epsilon in bottleneck distance; computation takes matrix-multiplication time.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Cohen-Steiner-Edelsbrunner-Harer 2006; Morozov-Skraba 2024 (reported).
- type: stability guarantee
- used: shape analysis of porous materials and data
- mark: in source
- source: S2

### R: Discrete uniformisation: every triangulated surface has a circle-packing and a conformal metric of prescribed curvature (computable by convex optimisation); Tutte embedding gives a guaranteed one-to-one flat map for a disc with convex boundary.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Koebe-Andreev-Thurston; Gu-Luo-Sun-Wu 2018; Tutte 1963; Floater 2003.
- type: local rule gives global injectivity
- used: surface parametrisation, mesh-free simulation
- mark: own
- source: prior

### R: Delaunay refinement produces a 2D mesh of any planar region with all angles at least 20.7 degrees and size within a constant of optimal; the 3D analogue guarantees bounded radius-edge ratio but not freedom from flat slivers.
- topic: MATH.pure.differential-geometry-and-topology
- status: partial
- detail: Chew 1993; Ruppert 1995; Shewchuk 1998; sliver removal Cheng-Dey-Edelsbrunner-Facello-Teng 2000.
- type: algorithm with guarantee
- used: mesh generation
- mark: own
- source: prior

### R: Defects in ordered media (liquid crystals) are classified by homotopy groups of the order-parameter space, and total defect charge on a closed surface is fixed by the Euler characteristic.
- topic: MATH.pure.differential-geometry-and-topology
- status: proven
- detail: Mermin 1979; Poenaru-Toulouse 1977.
- type: classification, topological conservation
- used: liquid crystal devices
- mark: own
- source: prior

### R: In the chiral model of twisted bilayer graphene, magic angles (flat bands) exist at a discrete sequence of twist angles, proved via spectral theory of a non-self-adjoint operator.
- topic: MATH.pure.differential-geometry-and-topology
- status: partial
- detail: Becker-Embree-Wittsten-Zworski 2022; Becker-Zworski 2023; the first magic angle value is not proved.
- type: existence with discrete set
- used: moire materials
- mark: own
- source: prior

### R: Ideal membership and Groebner bases need doubly exponential degree in the worst case, but for generic polynomial systems with n equations in n variables solving costs time polynomial in the Bezout number; bounds by degree of regularity.
- topic: MATH.pure.algebraic-geometry
- status: proven
- detail: Mayr-Meyer 1982; Faugere F5 2002; Bardet-Faugere-Salvy 2004.
- type: complexity bound
- used: computer algebra, kinematics, robotics
- mark: own
- source: prior

### R: Positivity certificates: a polynomial strictly positive on a compact semialgebraic set has a sums-of-squares certificate (Putinar), found by semidefinite programming; real quantifier elimination costs doubly exponential time for cylindrical decomposition and single exponential in the number of variables by other methods.
- topic: MATH.pure.algebraic-geometry
- status: proven
- detail: Tarski 1951; Collins 1975; Putinar 1993; Basu-Pollack-Roy 1996.
- type: certificate type
- used: global optimisation, stability proofs for control
- mark: own
- source: prior

### R: Solutions of a polynomial system can be certified: from an approximate point, Smale's alpha-test or interval Krawczyk test proves that a unique true solution lies nearby, and the Bernstein-Kushnirenko theorem counts complex roots by mixed volume.
- topic: MATH.pure.algebraic-geometry
- status: proven
- detail: Smale 1986; Hauenstein-Sottile 2012; Bernstein 1975.
- type: certificate of existence and uniqueness
- used: kinematics, chemical equilibria
- mark: own
- source: prior

### R: The exponent of matrix multiplication is below 2.3714; small explicit schemes (4 by 4 with 48 multiplications over the complex numbers, found by search) beat Strassen.
- topic: MATH.pure.algebra-and-representation-theory
- status: proven
- detail: Alman-Duan-Vassilevska Williams-Xu-Xu-Zhou 2024; AlphaTensor 2022; AlphaEvolve 2025 (reported).
- type: algorithm with proved count
- used: dense linear algebra libraries
- mark: own
- source: prior

### R: Integer programming in fixed dimension runs in polynomial time, and the dependence on dimension n is n to the power of n times polylog after the 2023 subspace-flatness improvement.
- topic: MATH.pure.algebra-and-representation-theory
- status: proven
- detail: Lenstra 1983; Reis-Rothvoss 2023.
- type: algorithm with proved bound
- used: discrete design optimisation
- mark: own
- source: prior

### R: Explicit expander graphs with optimal spectral gap (Ramanujan graphs) exist for all degrees (bipartite case), and expander-based codes and good quantum low-density codes follow.
- topic: MATH.pure.number-theory
- status: proven
- detail: Lubotzky-Phillips-Sarnak 1988; Marcus-Spielman-Srivastava 2015; Panteleev-Kalachev 2021.
- type: construction
- used: error-tolerant circuits, storage codes, quantum error correction
- mark: own
- source: prior

### R: Quasi-Monte-Carlo: low-discrepancy point sets of N points in d dimensions have error O((log N)^d / N), and the best possible rate in high dimension is open.
- topic: MATH.pure.number-theory
- status: partial
- detail: Roth 1954; Halton, Sobol, Niederreiter; Dick-Pillichshammer.
- type: construction with error bound
- used: rendering, finance, simulator sampling
- mark: own
- source: prior

### R: Golay complementary sequences, built from Reed-Muller cosets, keep the peak-to-mean power ratio of a multicarrier signal at most 2 while giving code rate and distance.
- topic: MATH.pure.number-theory
- status: proven
- detail: Golay 1961; Davis-Jedwab 1999.
- type: code construction
- used: wireless transmitters
- mark: own
- source: prior

### R: Maximum-distance-separable codes of length q+1 exist over fields of size q; the MDS conjecture that no longer ones exist is proved for prime q and open otherwise.
- topic: MATH.pure.number-theory
- status: partial
- detail: Ball 2012 for prime q.
- type: code limit
- used: storage and erasure codes
- mark: own
- source: prior

### R: Chemical reaction networks of deficiency zero have at most one steady state per conserved-quantity class, whatever the rate constants; the global attractor conjecture (it is reached from all starts) is proven only for restricted classes.
- topic: MATH.pure.algebra-and-representation-theory
- status: partial
- detail: Feinberg 1972; Horn-Jackson; Anderson 2011; Craciun 2015 (claimed in general).
- type: structure gives behaviour regardless of numbers
- used: chemical and DNA circuit analysis
- mark: own
- source: prior

### R: Reachability in vector addition systems (Petri nets, chemical counts) is decidable and Ackermann-complete.
- topic: MATH.pure.logic-and-foundations
- status: proven
- detail: Mayr 1981; Leroux-Schmitz 2019; Czerwinski-Orlikowski 2021, Leroux 2021.
- type: decision procedure with bound
- used: verification of molecular programs and protocols
- mark: own
- source: prior

### R: Finite combinatorial questions can be settled by SAT solvers producing proof certificates checked by verified checkers (Schur number five is 160; empty hexagon needs 30 points).
- topic: MATH.pure.logic-and-foundations
- status: proven
- detail: Heule 2017; Heule-Scheucher 2024.
- type: machine-checked certificate
- used: chip verification
- mark: own
- source: prior

## Link hints
- Universality of linkages with V-122: shows plug-and-play mechanism design is as hard as general algebraic problems, a limit to know
- Tensegrity stress certificates with V-019: certificate of stiffness that could be adapted to a no-jam proof for fold-out structures
- Degree-four fold vertex classification with V-019: branching analysis at the flat state
- Periodic and rigid framework theory (Laman, global rigidity) with V-020: guaranteed stiffness of lattices under defects, as removal of bars
- Wang tiles and tile assembly with V-009: error-reducing tile sets and optimal tile counts for programmed patterns
- Tile assembly proofreading with V-033: fewer distinct strands for large DNA structures
- Sphere packing optimality with V-050: single target crystal assembly, packing bounds guide which crystals can be targeted
- Gyroid and minimal surfaces with V-037: bicontinuous structures as photonic crystals
- Gyroid and minimal surfaces with V-027: pore networks designed from a specification
- Liquid crystal defect classification with V-054: topological layouts to trap and route particles
- Magic angle theory with V-042: twisted sheets designed to a target property
- Jones polynomial and Fibonacci anyon universality with V-324: certification of topological quantum devices
- Expander codes and good quantum low-density codes with V-001: fewer physical bits per reliable bit
- Expander constructions with V-010: circuits that compute from defective parts
- Reaction-network deficiency theorems with V-034: compiling a network to molecules with provable steady states
- Vector addition system reachability with V-034: verification of molecular programs
- Positivity certificates with V-074: flutter-free certificate from sums of squares
- Positivity certificates with V-003: global optimality for non-convex plant design
- Positivity certificates and certified roots with V-254: algebra system with machine-checked answers
- Persistent homology stability with V-212: reading powder patterns? weaker; persistence of porous structure for V-027
- Discrete uniformisation and Tutte embedding with V-014: valid map of solid interior for mesh-free analysis
- Delaunay refinement with V-142: guaranteed mesh quality for separated flow
- Low-discrepancy sequences with V-236: low-variance rendering gradients
- Golay sequences with V-110: waveform with bounded power peaks
- MDS codes with V-136: drift-tolerant dense memory
- SAT certificates with V-006: proof for chip subsystems
- Lenstra integer programming with V-003: discrete design choices with a bound
- Matrix multiplication schemes with V-252: choosing numeric formats and fast kernels

## Impressions
Most transferable: certificates (rigidity stress, positivity, certified roots, SAT proof), expander constructions, and local-to-global rules in tiling and assembly. The rigidity-with-defects and no-jam questions look like the clearest open items with a record of attempts.

## Not covered
No searches beyond one; omitted: Hadamard conjecture, periodic frameworks, local rules for quasicrystals, tenfold classification, homology from samples; arithmetic geometry, representation theory of finite groups, descriptive set theory.
