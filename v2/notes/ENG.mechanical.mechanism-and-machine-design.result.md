# ENG.mechanical.mechanism-and-machine-design: Mechanism and machine design (result pass)

## Before reading
Mechanism design is the geometry and algebra of linkages, gears, cams, parallel machines and cable machines: given a motion wanted, find a mechanism that makes it, and know what it can and cannot do. The theory yields six kinds of result. (1) Universality: any curve or function of a given kind can be traced by some linkage, with embedded (non-crossing) versions the recent frontier. (2) Complexity and decidability: whether a given linkage can reach a configuration (hard in general), whether a design has a simple solution. (3) Decomposition and classification (Assur groups, cognates, overconstrained linkages) that break a machine into analysable parts. (4) Counting and mobility theory, where the classical formula fails for special geometry. (5) Synthesis constructions (factorisation of motion polynomials to build linkages, ruler-and-compass-constructible families). (6) Open design questions: a one-degree-of-freedom limb that never collides with itself, a combinatorial test for 3D decomposition. The parent note ENG.mechanical.result.md already holds: Kempe universality, number of Gough-Stewart positions, singularity-free workspace certificates, overconstrained Bennett classification, nine-point four-bar synthesis, chatter stability, milling paths, castability, assembly partitioning, Dubins-type shortest car paths, tuned mass dampers. Related held leaves: RP-305 (no combinatorial rigidity count in 3D), RP-167 (Laman). I do not repeat them. From memory before reading: Roberts-Chebyshev cognates, Willis' law of gearing, Saxe's hardness, Hopcroft-Joseph-Whitesides, factorisation of motion polynomials, cable robot cable counts.

## Sources
- S1 | https://arxiv.org/pdf/2502.16855v1 (Miranda, "Universality of polyhedral linkages", 2025) | read in full: no | read the abstract, the introduction (setup, main results Theorem 1.1 and Corollary 1.2, outline of the construction, definition of polyhedral linkages); skipped the constructions in sections 3 to 6 | new leaves: 2
- S2 | https://arxiv.org/pdf/1112.6008 (Sitharam, Wang, Sims and Gao, "Cayley configuration spaces of a common class of mechanisms in two dimensions", version 9, November 2025) | read in full: no | read the abstract, introduction (state of the art and the five listed gaps), the organisation paragraph, the discussion of why the algorithm fails without a fixed realization type with its conjecture, and the opening of section 8; skipped proofs | new leaves: 4
- S3 | https://arxiv.org/pdf/1010.5552v2 (Shai, Sljoka and Whiteley, "Directed graphs, decompositions and spatial linkages", 2012) | read in full: no | read the abstract, introduction, the discussion of strongly Assur versus Assur graphs with the open problem, and the concluding remarks; skipped the proofs and the pebble game section | new leaves: 2
- S4 | https://en.wikipedia.org/wiki/Overconstrained_mechanism | read in full: yes (body text except the first few lines) | Bennett linkage geometry (axes on a hyperboloid), failure of the Chebyshev-Grubler-Kutzbach mobility count, cognate assemblies | new leaves: 1
- S5 | https://arxiv.org/abs/2602.20125 (Abeje-Stine and Weisbart, "A compositional framework for open classical kinematic systems", 2026) | read in full: yes (abstract page only) | category of kinematic systems; nonconstructibility of sliding hinges and universal joints | new leaves: 1
- S6 | https://arxiv.org/abs/2310.09824, https://arxiv.org/abs/2509.22002 and https://arxiv.org/abs/1702.00019 (overconstrained robotic limbs 2023; one-degree-of-freedom overconstrained limbs 2025; synthesis of overconstrained 6R linkages from factorised rational curves 2017) | read in full: yes (abstract pages only) | design examples and a computational synthesis | new leaves: 2

What a page contradicted or added: I believed Kempe's theorem in its modern form gave only crossing linkages in the plane. S1 reports that an embedded (non-crossing) planar construction was found (settling a question of Shimamoto from 2004) and S1 now extends it to polyhedral linkages in three dimensions and above, starting from the Sarrus linkage of 1853, which is older than any planar straight-line linkage. I also believed the equivalence between solvability by square roots and tree decomposition was a theorem; S2 says it is proved generically for planar graphs and only strongly conjectured otherwise.

## Result leaves
### R: Embedded Kempe universality in three dimensions and above. For any bounded open set U in three-dimensional space and any polynomial function F from U to n-dimensional space, there is a polyhedral linkage (rigid faces joined along hinged edges, with a non-self-intersecting realisation throughout the motion) that defines F on U, with an input vertex that can move in U and an output vertex forced to F of the input; a closed version traces any algebraic set intersected with U. The construction extends to all higher dimensions.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Miranda 2025 (S1). The construction uses "extender" linkages built on the Sarrus linkage (straight-line motion in space, 1853) arranged as registers; elementary operations are done by attaching extenders to elementary linkages. Multiple inputs and outputs are handled by giving each its own reference frame, since otherwise physical inputs would have to pass through one another. Limits: values are stored in a continuous range (a, b) only, and the number of links is not bounded in terms of the polynomial degree in the abstract. Missing: a bound on the size of the linkage in terms of the polynomial, and a version with joint limits and thickness.
- type: universality of a mechanism class
- used: not used outside the field; background for origami-like mechanisms
- mark: in source
- source: S1

### R: Embedded planar Kempe universality. Kempe's theorem (any bounded piece of an algebraic curve is traced by a planar linkage) holds with an embedded linkage, whose bars never cross and joints never coincide, over its whole motion.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Reported in S1 as proved in a cited 2016 paper (Abbott and coauthors), settling a 2004 question of Shimamoto; Kempe's original construction needed crossing bars. Kapovich and Millson 2002 (modern proof; also that every compact smooth manifold is a component of the configuration space of some planar linkage, from memory, not stated in S1). Missing: the size of the linkage as a function of the curve (Kempe's construction is very large, which makes it of no use as a design recipe).
- type: universality with a physical-realisability condition
- used: not used outside the field
- mark: in source
- source: S1

### R: Low Cayley complexity mechanisms. For one-degree-of-freedom linkages obtained by dropping a bar from a tree-decomposable graph (the class containing the four-bar, strandbeest, cardioid and limacon mechanisms), the property "the allowed lengths of the dropped bar form intervals whose endpoints are solvable by nested square roots" depends only on the graph (not on which bar is dropped), has an efficient recognition algorithm (a four-cycle characterisation), is equivalent to planarity for a natural subclass, and has no finite forbidden-minor characterisation for larger subclasses; for generic such linkages a continuous motion between two realisations (if one exists) is found in time linear in a discrete measure of the path length.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Sitharam, Wang, Sims and Gao, preprint 2011, version 9 in November 2025 (S2). Also a testable definition of genericity of such linkages in terms of edge lengths, and a quadratic-time algorithm for the interval endpoints when a minimal set of local orientations is fixed; specifying fewer orientations leaves exponentially many intervals, and even deciding whether the oriented set is non-empty is not polynomial unless P equals NP (a cited result). Missing: the same for non-LCC tree-decomposable linkages (listed as nontrivial generalisations in the abstract).
- type: complexity classification with algorithm
- used: geometric constraint solvers in computer-aided design (this is the stated motivation); not shown to be used
- mark: in source
- source: S2

### R: Quadratic solvability implies tree decomposition (generic planar). For a generic planar graph, if the realisations of the corresponding rigid linkage are all given by nested square roots (solvable by ruler and compass), then the graph is tree-decomposable (can be built by repeatedly adding a vertex joined to two existing vertices, up to the 3-way decomposition of the general definition); the converse direction (tree-decomposable implies solvable) is easy.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: partial
- detail: Proved for planar graphs by a cited reference (Owen and Power, 2007, from memory, not named in S2); S2 states that the implication is "strongly conjectured for all graphs". Open: the statement for non-planar graphs. It would say that the only linkages a ruler-and-compass constructor can ever solve are those the classical decomposition solvers handle.
- type: conjecture linking algebra and graph structure
- used: justification for decomposition-based solvers in computer-aided design
- mark: in source
- source: S2

### R: A quadratic-time algorithm for the length intervals of any low Cayley complexity linkage without a fixed realisation type. Open (conjecture): the interval-endpoint algorithm for oriented Cayley configuration spaces, adapted by tracking, for each construction step, the subset of lengths of the base bar that correspond to realisations where the next extreme bar attains its allowed range, works for all low Cayley complexity linkages and runs in time linear in the number of vertices when the minimal realisation type is fixed.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: open
- detail: A conjecture in S2: intersecting intervals fails because realisations with different realisation types can give the same length, so a nonempty intersection does not guarantee a single consistent realisation. Missing: correctness proof of the adapted algorithm or a counterexample.
- type: algorithm correctness conjecture
- used: not used
- mark: in source
- source: S2

### R: Assur decomposition. Every pinned minimally rigid framework in d dimensions (a grounded linkage that is isostatic) has a unique decomposition into minimal strongly connected components of an associated directed graph, equivalently into minimal pinned isostatic frameworks called d-Assur graphs, with a block lower-triangular form of the pinned rigidity matrix that lets the motion caused by one driver in a bottom component be extended to the whole linkage module by module.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Shai, Sljoka and Whiteley 2012 (S3), extending the planar decomposition used in kinematics since Assur's work of 1952. The stronger class of strongly d-Assur graphs (every inner vertex moves when any one edge is removed) are the building blocks of kinematic linkages in 3-space. Missing: see the next leaf.
- type: unique decomposition theorem for linkages
- used: planar Assur groups are used in textbook mechanism analysis and synthesis
- mark: in source
- source: S3

### R: Open: a purely combinatorial test of when a three-dimensional Assur graph is strongly Assur. Given a d-Assur graph with d at least 3, find a method using only the graph (not coordinates) that decides whether it is strongly d-Assur; in the plane every Assur graph is strongly Assur, so the problem exists only from dimension three.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: open
- detail: Posed in S3 as a difficult open problem, tied to the absence of a necessary and sufficient counting characterisation of generic rigidity in dimension three and above (the held leaf RP-305). Body-bar frameworks have efficient pebble-game algorithms and in them the two classes coincide. Missing: either a combinatorial criterion or a proof that none exists in the bar-and-joint model.
- type: combinatorial criterion for a design property
- used: not used
- mark: in source
- source: S3

### R: Roberts-Chebyshev theorem. Every coupler curve of a planar four-bar linkage is also generated by exactly two other four-bar linkages (its cognates), so each curve has three four-bar generators; the three have related link lengths and can be assembled into a single overconstrained mechanism with negative formal mobility that still moves.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Roberts 1875 and Chebyshev (from memory; the assembly into an overconstrained mechanism is stated for cognates in S4 using Watt-type function cognates). Missing: the analogue for coupler curves of six-bar linkages and for spatial linkages.
- type: three-fold generation of a curve
- used: choosing the linkage with the best transmission angles among cognates (textbook practice)
- mark: in source
- source: S4

### R: Mobility is not given by the counting formula for special geometry. The Chebyshev-Grubler-Kutzbach mobility count can predict negative or zero degrees of freedom for a closed chain that nevertheless moves, because special geometry (for instance four axes lying on one family of rulings of a hyperboloid of one sheet, as in the Bennett linkage) makes the joint constraints dependent; and no general algebraic criterion that decides mobility from the geometry alone for all closed chains is given.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: partial
- detail: S4 (Bennett linkage and its geometry, the aligned folded configuration avoiding lock). The classification of the simplest overconstrained cases is held; the missing statement is an algorithm that decides the finite mobility of a given closed linkage from its parameters (true mobility is semialgebraic, so decidable in principle, but not practical).
- type: counting formula and its counterexamples
- used: design of deployable and overconstrained mechanisms
- mark: in source
- source: S4

### R: Reachability and recognition of linkages are hard. Deciding whether a planar linkage confined to a bounded region can reach a given configuration is PSPACE-hard (Hopcroft, Joseph and Whitesides 1984); deciding whether a weighted graph has any realisation on the line, or whether a framework is globally rigid with given lengths, is strongly NP-hard (Saxe 1979); every planar linkage universality construction is therefore possible only with high complexity.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: From memory; S2 mentions the history ("describing and analysing realization spaces of one-degree-of-freedom linkages is a difficult problem even in 2D") and that the number of realisations of a rigid linkage can be exponential in the number of vertices. Missing: the complexity of reachability for the tree-decomposable class of S2 (the LCC result suggests polynomial for generic cases).
- type: hardness boundary
- used: justifies heuristic solvers
- mark: own
- source: S2

### R: Factorisation of motion polynomials builds linkages. A generic rational motion of the Euclidean group given by a polynomial of degree n in dual quaternions (a rational curve on Study's quadric) factors into n linear factors, each a rotation about an axis, in n factorial ways, and the chain of revolute joints formed gives a closed overconstrained linkage with the prescribed coupler motion; degree two gives the Bennett linkage and degree three overconstrained 6R linkages.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Hegedus, Schicho and Schroecker 2013 (from memory); S6 (Rad and Schroecker 2017, abstract read) uses it to fit a one-parameter motion to a set of target poses by evolving a curve on Study's quadric. Missing: a bound on how well a given set of target poses can be fitted by a given degree (existence of a motion polynomial through given poses is a nonlinear problem), and the case where factorisation fails (non-generic).
- type: algebraic synthesis construction
- used: research on overconstrained linkage synthesis
- mark: own
- source: S6

### R: One-degree-of-freedom spatial limb with guaranteed self-collision-free full-cycle motion. Open: for a desired spatial foot trajectory, a procedure that outputs a one-degree-of-freedom closed-loop linkage (for example overconstrained, Bennett-based) achieving the trajectory with full-cycle rotation and provably no collision between its own links, with a stated energy optimality gap.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: open
- detail: S6 (Gu et al. 2025) presents a computational approach to designing such limbs by optimisation with self-collision avoidance, and Sun et al. 2023 shows energy efficiency of a Bennett-based limb against planar ones in simulation; neither proves global optimality or completeness. Missing: a certificate of non-collision over the whole cycle (compare the held certified collision-free regions in the motion planning note) and an optimality bound.
- type: design with a certificate over a full cycle
- used: robot limbs (research prototypes)
- mark: in source
- source: S6

### R: Joints cannot be built from simpler ones. In a compositional model of kinematic systems, a sliding hinge and a universal joint cannot be constructed from two rigid bodies attached through a surface constraint that is compatible with rigid-motion symmetries; the model composes open systems like morphisms of a category and says when locally specified subsystems are compatible.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Abeje-Stine and Weisbart, February 2026 (S5, abstract page only). It is a formal nonconstructibility result about the primitive joint set. Missing: a compositional calculus on which a whole mechanism's mobility can be computed from interface data of its parts (the abstract says only that the framework supports a precise treatment of geometric constraints).
- type: impossibility of constructing joints; compositional framework
- used: not used
- mark: in source
- source: S5

### R: Willis' law of gearing and noncircular gears. Two profiles in contact transmit a constant speed ratio exactly if the common normal at the contact point always passes through one fixed point on the line of centres (Willis 1841), which the involute curve satisfies for any centre distance; for a prescribed periodic speed ratio function the pitch curves of noncircular gears are determined by solving for the radii, and the pair closes into rotating bodies only if the speed ratio function satisfies a closure integral condition.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Willis 1841 for the law (classical); the noncircular gear statement is from memory (pitch curves obey r1 plus r2 equals centre distance and r1 over r2 equals the inverse speed ratio, so closure needs the integral of the angle ratio to match a full turn). Missing: tooth profile generation with guaranteed contact ratio above one and no undercut for arbitrary noncircular pitch curves, as a theorem.
- type: closed-form design law
- used: all gear design
- mark: own
- source: prior

### R: Cable-driven parallel robots need at least n plus one cables. A cable machine with n degrees of freedom that must resist wrenches in every direction with cables that can only pull needs at least n plus one cables, and the feasible workspace (poses where all cable tensions can be made positive for a required wrench set) is described by a polytope condition on the structure matrix; a tension distribution with positive tensions is found by a linear or convex program per pose.
- topic: ENG.mechanical.mechanism-and-machine-design
- status: proven
- detail: Classical (Ming and Higuchi; Verhoeven; from memory). A 2026 paper in the arXiv listing proposes an analytic-centre tension distribution algorithm (title only, not read). Missing: workspace certificates under cable sag, pulley geometry and elasticity, which are the realistic effects, and interference-free workspace certification (an arXiv paper on ray-based interference-free workspace analysis exists: title only).
- type: feasibility condition and convex test
- used: cable robots in practice (stadium cameras, telescopes)
- mark: own
- source: prior

## Link hints
- Embedded polyhedral universality with V-357: a strand of hinged segments that folds into any 3D shape; embedded linkage constructions give the needed realisations in principle.
- Embedded polyhedral universality with V-233: folding to a target shape with a guaranteed reachable target; the guarantee of non-crossing throughout the motion.
- Assur decomposition with V-122: plug-and-play machine modules; unique decomposition into minimal grounded components is a modular structure.
- Compositional kinematic framework with V-122: composability of modules and a formal statement of what interfaces can be built from simpler ones.
- Combinatorial test for strong Assur in 3D (open) with V-122: needed for composing spatial linkages with known motion.
- Low Cayley complexity linkages with V-128: stability and implementation co-design; efficient motion path computation for linkage mechanisms in controllers.
- One-degree-of-freedom limb certificate (open) with V-118: robots near people need guaranteed no self-collision and no snapping; a certified full-cycle motion.
- Cable robot workspace certification with V-118: speed and separation guarantee over certified cable workspace.
- Factorisation of motion polynomials with V-019: fold-out and deployable linkages from prescribed motion, with overconstrained linkages that fold without jamming.
- Reachability hardness of linkages with V-125: hybrid verification limits; a hard problem exists inside mechanical design.
- Roberts-Chebyshev cognates with V-120: choose the best of three generators of one motion; a design choice with a guarantee of equal motion.
- QRS implies tree decomposition (conjecture) with V-016: design models moving between tools without breaking; same issue of constraint solvers and constructible solutions.

## Impressions
The most transferable results are the decomposition and universality theorems for linkages (Assur decomposition, embedded universality) and the algebraic synthesis by factorisation, which are constructions: they take a specification (a curve or set of poses) and produce a mechanism. The cleanest open problems are exact and small: the 3D strongly-Assur test, the conjecture that square-root solvability implies tree decomposition, correctness of the interval algorithm without a fixed realisation type. Results on joint nonconstructibility (S5) are new and unusual: an impossibility statement about primitive joints in a formal composition language, which suits a proof assistant. The classical counting and gearing laws are old, closed and widely used, so they do not offer new targets.

## Not covered
Cams, flexure and compliant mechanisms (no theorems read; topology optimisation of compliant mechanisms is nonconvex with no global optimality certificate, from memory only), mechanism dynamics (balancing, vibration), friction and wear, tolerance analysis and kinematic coupling theory, robot calibration, and gear tooth strength. I read only abstract pages for S5 and S6; several statements marked "from memory" were not checked against sources.
