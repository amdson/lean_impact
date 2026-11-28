# MATH.discrete: Discrete mathematics, combinatorics and discrete geometry (result pass)

## Before reading
Discrete mathematics produces four kinds of result. (1) Exact extremal statements: the largest or smallest size of a structure obeying a rule (cap sets, kissing numbers, Ramsey numbers), usually with a gap between a construction and a bound. (2) Existence-plus-algorithm statements: a design, decomposition, colouring or expander exists, and often a randomized or polynomial-time procedure builds it (Steiner systems, local-lemma colourings, Ramanujan graphs). (3) Characterisations that turn a global property into a local test (Laman counts for rigidity, vertex conditions for flat folding, perfect-graph recognition). (4) Hardness and complexity statements that say which design problems cannot be solved exactly (flat folding, art gallery, polygon packing). Recently, computer search (SAT solvers, language-model-guided program search, reinforcement learning) has moved many lower bounds. Most of this field's results are used inside coding theory, algorithms and mechanism design, but few have crossed to materials, self-assembly or hardware, which is where the value list is. Aside from the unaided list, five reference pages were read; the web search tool was out of budget, so no searches ran.

## Sources
- S1 | https://en.wikipedia.org/wiki/Kissing_number | read in full: yes | table of kissing-number bounds by dimension with 2024 to 2026 improvements | new leaves: 1
- S2 | https://en.wikipedia.org/wiki/Ramsey%27s_theorem | read in full: no (first 100000 characters) | diagonal Ramsey upper bound and small Ramsey numbers | new leaves: 2
- S3 | https://en.wikipedia.org/wiki/Cap_set | read in full: yes | cap set upper and lower bounds including computer-found constructions | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/Hadwiger%E2%80%93Nelson_problem | read in full: yes | chromatic number of the plane, 2018 computer-assisted lower bound of 5 | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Packing_problems | read in full: yes | solved and open packing results (spheres, squares, polyhedra, polygons) | new leaves: 2

## Result leaves
### R: In every dimension up to 24 the best known kissing configurations (how many equal spheres can touch one central sphere) and upper bounds differ, except in dimensions 1, 2, 3, 4, 8 and 24 where the number is exactly known (2, 6, 12, 24, 240, 196560). Lower bounds in dimensions 10 to 21 were improved in 2024 to 2026 using symmetric-line constructions and computer search.
- topic: MATH.discrete.tilings-packings-and-coverings
- status: partial
- detail: Musin 2003 for dimension 4; Cohn and Li 2024 (dimensions 17 to 21); Ganzhinov 2025 (dimensions 10 and 14); further 2026 improvements for dimensions 11 and 12. Upper bounds come from linear and semidefinite programming.
- type: bounds that are also constructions (point sets with minimum angle)
- used: spherical codes and signal constellations; not used outside the field otherwise
- mark: in source
- source: S1

### R: The Leech lattice (dimension 24) and the E8 lattice (dimension 8) give the densest sphere packings in their dimensions, and are universally optimal: they minimise energy for every completely monotonic potential function.
- topic: MATH.discrete.tilings-packings-and-coverings
- status: proven
- detail: Viazovska 2016 (dimension 8), Cohn, Kumar, Miller, Radchenko and Viazovska 2017 (dimension 24), universal optimality 2022. Proofs use modular forms and have been partly formalised.
- type: certificate of optimality for a designed point set
- used: lattice codes and quantisation; not used outside the field
- mark: own
- source: prior

### R: Diagonal Ramsey numbers grow at most like (4 minus a small constant) to the power s: any graph on that many vertices contains either s mutually adjacent or s mutually non-adjacent vertices.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: proven
- detail: Campos, Griffiths, Morris and Sahasrabudhe 2023, first exponential improvement on the 1935 bound; base reduced to about 3.80 by Gupta, Ndiaye, Norin and Wei 2024. The lower bound 2 to the power s over 2 (Erdős 1947) is unimproved in exponent.
- type: unavoidable-pattern threshold
- used: not used outside the field
- mark: in source
- source: S2

### R: The Ramsey number R(5,5) is at least 43 and at most 46: no known graph on 43 vertices avoids both 5 mutually adjacent and 5 mutually non-adjacent vertices, and none on 46 can.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: open
- detail: Lower bound Exoo 1989; upper bound Angeltveit and McKay 2024 (computer-assisted). Check of a claimed bound is a finite computation, so it suits machine checking.
- type: finite extremal number with a long record of failed attempts
- used: not used outside the field
- mark: in source
- source: S2

### R: The largest subset of the n-fold product of three-element sets with no three elements in a line (cap set) has size at most 2.756 to the n (polynomial method) and at least about 2.2203 to the n.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: open
- detail: Upper bound Ellenberg and Gijswijt 2016; lower bounds Edel 2004, Tyrrell 2022, DeepMind program search 2023, Zhai et al 2025; a 2026 preprint reports a first step beyond product constructions. The gap between the two bases is open.
- type: extremal bound with a computer-found construction
- used: not used outside the field
- mark: in source
- source: S3

### R: The chromatic number of the plane (fewest colours so that no two points at distance exactly 1 share a colour) is 5, 6 or 7.
- topic: MATH.discrete.graph-theory
- status: partial
- detail: Lower bound 5 from de Grey 2018 by a 1581-point graph checked with a satisfiability solver, later shrunk to 509 points; upper bound 7 from a hexagon tiling (Isbell). The value may depend on set theory axioms.
- type: finite certificate for a lower bound
- used: frequency reuse is the motivating picture
- mark: in source
- source: S4

### R: Any local rule of a Lovász-local-lemma type (each constraint depends on few variables and each variable lies in few constraints, with probability times degree below a threshold) yields an assignment satisfying all constraints, and one can be found by a simple random resampling procedure in expected linear time.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: proven
- detail: Lovász and Erdős 1975 (existence); Moser and Tardos 2010 (algorithm); distributed versions by Chung, Pettie and Su 2014 and Fischer and Ghaffari 2017.
- type: local rule guarantees a global property
- used: routing, scheduling, colouring in algorithms; little in hardware or materials
- mark: own
- source: prior

### R: A random subset of a structure with threshold-type constraints satisfies the property once its density exceeds the "expectation threshold" up to a logarithmic factor: the threshold of any monotone property is at most a logarithmic factor above the largest first-moment obstruction.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: proven
- detail: Park and Pham 2022, proof of the Kahn-Kalai conjecture (posed 2006). Gives sharp-up-to-log thresholds for Hamilton cycles, perfect matchings, spanning trees in random subgraphs.
- type: threshold below which random defects can be tolerated
- used: percolation-style reliability arguments; not used widely outside the field
- mark: own
- source: prior

### R: For all large enough admissible parameters, designs exist: a collection of k-subsets of an n-set covering each t-subset exactly lambda times, whenever the obvious divisibility conditions hold. Randomized algorithms build them, and one can require high girth (no small repeating configuration).
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: proven
- detail: Keevash 2014 (existence), Glock, Kühn, Lo and Osthus 2016 (alternative proof), Kwan, Sah, Sawhney and Simkin 2022 (Steiner triple systems of high girth). Explicit constructions with fixed t at least 6 are still limited to small cases.
- type: existence plus randomized construction
- used: experiment design, covering arrays for software testing, erasure codes
- mark: own
- source: prior

### R: The complete graph on 2n+1 vertices can be split into edge-disjoint copies of any tree with n edges (Ringel's conjecture), for all large n; the stronger graceful tree conjecture (every tree can be labelled so edge differences are all distinct) is open.
- topic: MATH.discrete.graph-theory
- status: partial
- detail: Montgomery, Pokrovskiy and Sudakov 2021 and Keevash and Staden 2020 proved Ringel for large n; graceful labelling conjecture dates from 1967 with no counterexample up to about 35 vertices.
- type: decomposition into prescribed pieces
- used: radio-labelling and measurement design; not used elsewhere
- mark: own
- source: prior

### R: Every planar graph can be coloured with four colours so adjacent vertices differ, and such a colouring can be found in quadratic time; the stronger Hadwiger conjecture (graphs with no clique minor on t vertices are (t-1)-colourable) is open beyond t = 6.
- topic: MATH.discrete.graph-theory
- status: partial
- detail: Appel and Haken 1976, Robertson, Sanders, Seymour and Thomas 1997 (quadratic algorithm); Hadwiger case 6 by Robertson, Seymour and Thomas 1993; recent bound O(t log log t) by Delcourt and Postle 2021.
- type: machine-checked finite case analysis (the four colour theorem is formalised in Coq)
- used: map and register-allocation style colouring
- mark: own
- source: prior

### R: Perfect graphs (every induced subgraph has chromatic number equal to its largest clique) are exactly those with no odd hole or odd anti-hole, and they can be recognised, coloured optimally and have maximum independent sets found, all in polynomial time.
- topic: MATH.discrete.graph-theory
- status: proven
- detail: Chudnovsky, Robertson, Seymour and Thomas 2006 (characterisation); Chudnovsky, Cornuéjols, Liu, Seymour and Vušković 2005 (recognition); Grötschel, Lovász and Schrijver 1981 (optimisation).
- type: structure theorem giving efficient exact algorithm
- used: interval and comparability graphs in scheduling and register allocation
- mark: own
- source: prior

### R: Ramanujan graphs (regular graphs whose second eigenvalue is as small as possible, about twice the square root of degree minus one) exist for every degree and size parameters; polynomial-time construction of bipartite versions is known.
- topic: MATH.discrete.graph-theory
- status: partial
- detail: Lubotzky-Phillips-Sarnak and Margulis 1988 (explicit, special degrees); Marcus, Spielman and Srivastava 2015 (all degrees, interlacing polynomials); Cohen 2016 (polynomial time). Non-bipartite explicit constructions for all degrees and sizes remain open.
- type: designed sparse network with optimal mixing
- used: network design, derandomisation, error-correcting codes
- mark: own
- source: prior

### R: Explicit constant-degree graphs with lossless vertex expansion (small sets expand by nearly the full degree) are now constructed, which gives explicit quantum and classical low-density parity-check codes with strong distance and decoding guarantees.
- topic: MATH.discrete.graph-theory
- status: partial
- detail: recent work (about 2024 to 2025; exact attribution to be checked); earlier explicit constructions achieved only half of the degree. Related: good quantum LDPC codes by Panteleev and Kalachev 2021.
- type: construction of a designed graph with an extremal property
- used: coding theory
- mark: own
- source: prior

### R: A maximum flow and minimum-cost flow in a graph with m edges can be computed in almost-linear time, m to the power 1 plus o(1).
- topic: MATH.discrete.graph-theory
- status: proven
- detail: Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva 2022; deterministic version by van den Brand et al 2023. Practical implementations do not yet exist.
- type: algorithm with proved guarantee
- used: not yet used; theory-only
- mark: own
- source: prior

### R: Deterministic distributed algorithms exist in which each node uses only a polylogarithmic neighbourhood to compute network decompositions, hence colourings, maximal independent sets and matchings.
- topic: MATH.discrete.graph-theory
- status: proven
- detail: Rozhoň and Ghaffari 2020; builds on Linial 1992 lower bounds. Optimal complexity for many local problems remains open.
- type: local rule guarantees a global property
- used: distributed computing theory
- mark: own
- source: prior

### R: Moving labelled or unlabelled tokens (robots) on a graph: whether a target arrangement can be reached is decidable in polynomial time, and for unlabelled tokens a plan with makespan within an additive n of the best exists; optimal makespan for labelled robots is NP-hard.
- topic: MATH.discrete.graph-theory
- status: proven
- detail: Kornhauser, Miller and Spirakis 1984; Yu and LaValle 2013; hardness by Surynek and by Yu and Rus. Guarantees for continuous space are weaker.
- type: feasibility test plus bounded-suboptimality planner
- used: warehouse robot planning, with heuristic methods
- mark: own
- source: prior

### R: A planar framework with generic joint positions is rigid if and only if its bars satisfy Laman's count (2n minus 3 bars in total and at most 2k minus 3 among any k joints); the corresponding characterisation in three dimensions is open.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: partial
- detail: Laman 1970; global rigidity in the plane characterised by Jackson and Jordán 2005 (necessity by Hendrickson 1992); sufficiency in all dimensions for generic frameworks by Connelly 2005 and Gortler, Healy and Thurston 2010. The three-dimensional bar-count characterisation is a long-standing open problem.
- type: local counting rule guarantees global rigidity
- used: structural design software, molecular flexibility analysis
- mark: own
- source: prior

### R: A closed or open planar chain of rigid bars can always be moved continuously into a straight line (or convex polygon) without crossing itself; in three dimensions a chain can be locked (a knotted open chain cannot be straightened), and unfolding results there are partial.
- topic: MATH.discrete.computational-geometry
- status: proven
- detail: Connelly, Demaine and Rote 2000 (planar, carpenter's rule theorem); Streinu 2000 gave a pseudo-triangulation motion. Kempe's 1876 universality claim was repaired by Kapovich and Millson 2002 and Abbott 2008: linkages can trace any algebraic curve.
- type: reconfiguration guarantee
- used: robot arm path planning, protein-folding models
- mark: own
- source: prior

### R: Deciding whether a crease pattern folds flat is NP-hard, but a single vertex folds flat if and only if its angles satisfy Kawasaki's alternating-sum rule together with the Maekawa mountain/valley count; any polygonal shape can be cut out of folded paper with one straight cut; and any polyhedral surface can be folded from a sufficiently large sheet with a constructive crease pattern.
- topic: MATH.discrete.computational-geometry
- status: proven
- detail: Bern and Hayes 1996 (hardness); Hull and Justin 1990s (single vertex); Demaine, Demaine and Lubiw 1998 (fold-and-cut); Demaine and Tachi 2017 (Origamizer, universal folding).
- type: characterisation of a designed mechanism; constructive universality
- used: deployable space structures and packaging, with design by hand
- mark: own
- source: prior

### R: Rigidly foldable origami with degree-four vertices: the flat-state motion of a quadrilateral crease mesh can branch, and a full classification of which meshes fold along a single path is known only for restricted families (Kokotsakis polyhedra, Miura-type patterns).
- topic: MATH.discrete.computational-geometry
- status: partial
- detail: Izmestiev 2016 classified flexible Kokotsakis quadrangles; Tachi and others (2009 onward) gave design methods for rigid-foldable quad meshes; no general guarantee against branching at the flat state is known.
- type: classification, with open case
- used: engineering of fold-out structures by trial
- mark: own
- source: prior

### R: Any simple polygon can be cut into triangles in linear time, but finding the fewest guards that see the whole polygon is complete for the existential theory of the reals (not even known to be in the class NP).
- topic: MATH.discrete.computational-geometry
- status: proven
- detail: Chazelle 1991 (triangulation); Abrahamsen, Adamaszek and Miltzow 2018 (guarding hardness, with irrational coordinates required in some optimal solutions).
- type: algorithm plus hardness; locates the boundary of exact design
- used: sensor and camera placement
- mark: own
- source: prior

### R: Every solid with an all-quadrilateral boundary mesh with an even number of faces that is topologically a ball admits a mesh of cubes (hexahedra) matching that boundary; with straight edges and positive volumes for every cube in an arbitrary polyhedron, a guaranteed algorithm is open.
- topic: MATH.discrete.computational-geometry
- status: partial
- detail: Mitchell 1996 and Thurston 1993 (topological existence); Eppstein 1999 (linear-size count of cells); Gao, Shen, Panozzo and others 2019 onward give heuristic methods without proof of validity.
- type: existence without construction
- used: finite element analysis, with manual or heuristic meshing
- mark: own
- source: prior

### R: A square of side n can be tiled by self-assembling tiles in a programmed way using only on the order of log n divided by log log n distinct tile types, and this count is optimal up to constants.
- topic: MATH.discrete.tilings-packings-and-coverings
- status: proven
- detail: Rothemund and Winfree 2000 (upper bound); Adleman, Cheng, Goel and Huang 2001 (matching bound); Soloveichik and Winfree 2007 (shape complexity); error-correcting proofreading schemes by Winfree and Bekbolatov 2004 and Reif et al.
- type: program size of designed assembly
- used: DNA tile design (experimental); not used outside the field
- mark: own
- source: prior

### R: There is a single shape (hat, and the strictly aperiodic spectre) that tiles the plane but never periodically, and whether tilings by a given finite set of shapes exist is undecidable in general.
- topic: MATH.discrete.tilings-packings-and-coverings
- status: proven
- detail: Smith, Myers, Kaplan and Goodman-Strauss 2023 (hat and spectre); Berger 1966 (undecidability of Wang tiles).
- type: construction plus impossibility
- used: not used outside the field
- mark: own
- source: prior

### R: The densest packing of congruent tetrahedra is not known; the best known density is at least 85.6 percent and the conjectured optimum is slightly above; for icosahedra, dodecahedra and octahedra the best lattice packings are known but optimality over all packings is not proved.
- topic: MATH.discrete.tilings-packings-and-coverings
- status: open
- detail: Chen, Engel and Glotzer 2010 for tetrahedra; Betke and Henk 2000 for lattice packings of the other solids; Torquato and Jiao 2009 simulations. Upper bounds (Gravel, Elser and Kallus 2011) are close to 1.
- type: optimal packing with a record of failed attempts
- used: colloidal crystal design uses the dense packings as targets
- mark: in source
- source: S5

### R: Packing squares into a square with the least wasted area: the waste for a square of side a is at most of order a to the power 3/5, and exactly optimal packings are known only for some counts; deciding whether given polygons fit in a square is complete for the existential theory of the reals.
- topic: MATH.discrete.tilings-packings-and-coverings
- status: partial
- detail: Erdős and Graham 1975 (waste bound improved by Chung and Graham 2020 to a to the 3/5 with a log factor removed in later work); Abrahamsen, Miltzow and Seiferth 2020 (hardness).
- type: bound plus hardness
- used: cutting and layout, by heuristics
- mark: in source
- source: S5

### R: Bin packing with items of total optimum OPT bins can be solved within OPT plus O(log OPT times log log OPT) bins; the conjecture that OPT plus a constant is achievable in polynomial time is open.
- topic: MATH.discrete.tilings-packings-and-coverings
- status: open
- detail: Hoberg and Rothvoss 2017 (additive logarithmic bound); Karmarkar and Karp 1982 (earlier bound); fractional bin packing integrality-gap conjecture (modified, at most 1 extra bin) is unresolved.
- type: approximation guarantee with an additive gap
- used: cloud job and virtual-machine placement uses first-fit style rules with weaker guarantees
- mark: own
- source: prior

### R: Scheduling jobs on unrelated machines to minimise completion time has a polynomial algorithm within factor 2 of optimal and no algorithm within 3/2 unless P equals NP; closing the gap between 3/2 and 2 is open, as is the integrality gap of the standard relaxation.
- topic: MATH.discrete.tilings-packings-and-coverings
- status: open
- detail: Lenstra, Shmoys and Tardos 1990 (both bounds); Svensson 2012 (estimating the optimum within 1.94 for the restricted case, non-constructive); Graham 1969 (list scheduling for identical machines, factor 2 minus 1/m).
- type: approximation guarantee with a long-standing gap
- used: schedulers use heuristics without such guarantees
- mark: own
- source: prior

### R: Binary sequences with perfect or near-perfect aperiodic autocorrelation: no Barker sequence (all off-peak autocorrelations at most 1 in magnitude) of length above 13 is known, none exists for odd length above 13, and none for even length unless a rigid number condition holds and checked up to enormous length; the best known asymptotic merit factor of long binary sequences is about 6.34.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: open
- detail: Turyn and Storer 1961 (odd lengths); Eliahou, Kervaire and Saffari 1990 (even length condition); Jedwab, Katz and Schmidt 2013 (merit factor 6.34). Golay complementary pairs give perfect sums over two sequences, lengths 2 to the a times 10 to the b times 26 to the c.
- type: sequence design with a record of failed attempts
- used: radar and synchronisation waveform design uses best-known short sequences
- mark: own
- source: prior

### R: Costas arrays (permutation matrices whose displacement vectors are all distinct) exist for infinitely many sizes through algebraic constructions, but none is known for sizes 32 and 33, and whether they exist for all sizes is open.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: open
- detail: Welch and Lempel-Golomb constructions 1960s to 1980s; exhaustive search completed up to size 29 by Drakakis et al 2011.
- type: finite design with exhaustive search record
- used: sonar and frequency-hopping radar
- mark: own
- source: prior

### R: The sunflower conjecture: a family of more than c to the power k times k factorial sets of size k contains three sets forming a sunflower (pairwise intersections identical) remains open, with the best bound of the form (log k) to the power k times a constant.
- topic: MATH.discrete.combinatorial-designs-and-extremal-probl
- status: open
- detail: Erdős and Rado 1960 (original), Alweiss, Lovett, Wu and Zhang 2019 and Rao 2020 (current best), Bell, Chueluecha and Warnke 2021.
- type: extremal bound with long record
- used: used in circuit lower bounds and in algorithm analysis
- mark: own
- source: prior

## Link hints
- Barker sequences and best known low-autocorrelation sequences with V-111: radar waveform sets with low mutual interference need sequences with small cross-correlation.
- Rigidity counts (Laman, global rigidity) with V-157: motion range of linkages and robot arms free of singular points.
- Rigid foldability classification with V-019: fold-out structures that cannot jam need a no-branching guarantee at the flat state.
- Origami universality (Origamizer) with V-233: flat or printed pieces that fold into a specified target.
- Origami and linkage universality with V-191: matter that changes shape on command made of many identical units.
- Optimal tile program size and proofreading with V-009: molecular tiles that assemble a programmed pattern with controlled errors.
- Optimal tile program size with V-189: large crystals built from many different self-assembling parts.
- Tetrahedron packing and lattice packings with V-050: interaction rules that assemble a single target crystal such as diamond.
- Tetrahedron packing with V-012: patchy particles that assemble into one chosen crystal.
- Kissing configurations with V-104: spherical codes for terabit links.
- Lossless expanders and quantum low-density parity-check codes with V-001: fewer physical bits per reliable bit.
- Lossless expanders with V-010: circuits that compute correctly from unreliable parts.
- Ramanujan graphs with V-102 and V-245: cell-free network layouts need well-mixing sparse graphs.
- Unrelated machine scheduling gap and bin packing additive gap with V-064: cluster scheduling with proved near-optimal utilisation.
- Bin packing additive bound with V-065: memory allocators with proved fragmentation bounds.
- Scheduling and flow results with V-140: semiconductor factory scheduling with cycle-time bounds.
- Pebble motion on graphs with V-124: decentralised robot teams in warehouses.
- Pebble motion with V-150: factory layouts and robot cells without deadlock.
- Local Lovász lemma resampling with V-103: dense network power control and colouring-style channel assignment.
- Hexahedral meshing existence with V-229: all-hexahedral meshes for any solid.
- Designs with high girth and covering arrays with V-248: statistical tests that a ported code matches a reference.
- Chromatic number of the plane with V-107: spectrum sharing among many networks (frequency reuse picture).
- Four colour algorithm and perfect graphs with V-085: collision-free slot allocation at congested airports (interval graph colouring).
- Sphere packing optimality in 8 and 24 dimensions with V-109: transmission schemes in fibre use lattice constellations.
- Polygon guarding hardness with V-149: assembly sequences guaranteed to exist and be found.

## Impressions
The most transferable results are those that turn a global guarantee into a local rule that can be built or run: Laman counts for frameworks, the local lemma with its resampling algorithm, tile-program-size bounds for self-assembly, and lossless expanders for codes. Self-assembly and mechanism links look strongest because the hardware demand (V-009, V-019, V-157, V-189) has no competing source of guarantees. Extremal bounds on spheres, caps and Ramsey numbers are mostly finite and checkable by machine but have thin demand-side payoff apart from coding. Scheduling approximation gaps map directly onto cluster and factory scheduling in the value list but the real systems are not constrained by the worst-case ratio, so the pairing is weak unless the question is changed to certificate of optimality.

## Not covered
No web searches were possible (shared search budget exhausted), so recent announcements after 2024 beyond the kissing number page are thin. Not covered: matroids and submodular optimisation, matching theory and stable matchings, Turán-type hypergraph problems, additive combinatorics (Szemerédi-type bounds), polyhedral combinatorics and the polynomial Hirsch conjecture, discrepancy theory, Voronoi and Delaunay mesh quality, graph drawing, tensegrity stability, covering arrays proper, network reliability, and Hadwiger-type convex geometry. Some attributions marked "to be checked" (lossless expanders) and a few details in the bin packing and Erdős-Graham leaves rest on memory and should be verified.
