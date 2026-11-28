# ENG.control.motion-planning: Motion planning (result pass)

## Before reading
Motion planning asks for a path or a schedule that takes one or several robots from a start to a goal without touching obstacles or each other, possibly obeying dynamics. Its theory yields four kinds of result. (1) Complexity maps: which versions are in P, NP-hard, PSPACE-complete, and where the boundary lies; recently these come with a general gadget calculus that can be checked by program. (2) Approximation and parameterised algorithms with proved factors for the hard versions (several robots, minimum total length). (3) Guarantees for randomised planners: probabilistic completeness, asymptotic optimality, convergence rate. (4) Certificates: proofs that a particular found path or a whole region is collision free, which the randomised planners do not give by themselves. The parent note already holds: asymptotic optimality of RRT-star and PRM-star, shortest paths through graphs of convex sets, multi-agent path finding (NP-hardness and decentralised rules), the pebble motion decision (RP-166), chain unlocking (RP-168), minimum-time Dubins shortest paths (in the mechanical note). I try not to repeat them. From memory before reading: the PSPACE-hardness of the warehouseman's problem, Canny's single-exponential roadmap algorithm, the NP-hardness of shortest paths among polyhedra in three dimensions, the sum-of-square-roots problem, Farber's topological complexity, online navigation lower bounds, the moving sofa.

## Sources
- S1 | https://arxiv.org/pdf/2009.10484 (Gammell and Strub, "Asymptotically optimal sampling-based motion planning methods", Annual Review 2021) | read in full: no | read sections 2.3 (path cost assumptions, kinodynamic), 3.1 (formal analysis: analytic bounds, near optimality, convergence rate), the conclusion, and the summary points and future issues; skipped sections 3.2 to 3.4 (practical performance, constraints, applications) | new leaves: 2
- S2 | https://arxiv.org/pdf/2508.17602v2 (Liang and DeStefano, "Push-1 is PSPACE-complete, and the automated verification of motion planning gadgets", 2025) | read in full: no | read the abstract, introduction, section 2 (the gadget framework and its extension with an agent state) and the conclusion; skipped the long gadget-by-gadget constructions in sections 3 and 4 | new leaves: 2
- S3 | https://arxiv.org/pdf/1812.03592 (Demaine, Hendrickson and Lynch, "Toward a general theory of motion planning complexity", 2018 to 2020) | read in full: no | read the introduction, the statement of results and Table 1, and the final Open Problems section; skipped the proofs | new leaves: 2
- S4 | https://arxiv.org/abs/2510.21639 (Agarwal, Holmgren and Steiger, "Near-optimal min-sum motion planning in a planar polygonal environment", 2025) | read in full: yes (abstract page only, no body) | the bicriteria approximation for k square or disc robots | new leaves: 1
- S5 | https://arxiv.org/abs/2310.20615 (Agarwal, Halperin, Sharir and Steiger, "Near-optimal min-sum motion planning for two square robots in a polygonal environment", 2023) | read in full: yes (abstract page only) | the two-robot approximation and the stated open question | new leaves: 1
- S6 | https://arxiv.org/abs/2605.07570 (Deligkas, Eiben, Ganian and Kanj, "Coordinated motion planning is FPT on discretized simple polygons", May 2026) | read in full: yes (abstract page only) | parameterised algorithm in the number of robots | new leaves: 1
- S7 | https://arxiv.org/abs/2302.12219 and https://arxiv.org/abs/2310.16603 (Dai, Amice, Werner, Zhang and Tedrake 2023; Amice, Werner and Tedrake 2023/24, certified C-IRIS and certification of bimanual plans) | read in full: yes (both abstract pages only) | sum-of-squares and semidefinite certificates of collision freedom | new leaves: 2
- S8 | https://arxiv.org/abs/2411.19826 and https://arxiv.org/abs/1312.1038 (Baek 2024 on the moving sofa; Adler, de Berg, Halperin and Solovey on unlabeled discs) | read in full: yes (abstract pages only) | an optimality proof of Gerver's sofa; polynomial planning for unlabeled discs | new leaves: 2
- S9 | https://en.wikipedia.org/wiki/Motion_planning | read in full: no | skimmed the sections on configuration space, algorithms, completeness definitions (resolution, probabilistic) | new leaves: 0

What a page contradicted or added: I believed multi-robot motion planning with an approximation guarantee existed only for two robots. S4 (2025) gives the first polynomial-time bicriteria approximation for any constant number k of robots above two, which overturns that belief, but the running time is of order n to the power of order k, and an exact polynomial algorithm for two squares is still not known (S5: it is not known whether even this problem is NP-hard). I also believed Push-1 was settled earlier; S2 says it was open for about 25 years until 2025.

## Result leaves
### R: Push-1 is PSPACE-complete (2025). Given a grid with movable blocks, a goal square and an agent that can push one block at a time, deciding whether the agent can reach the goal is PSPACE-complete; the constructions were checked by a program, and the complexity of Push-star (pushing any number of blocks) is the only remaining open case.
- topic: ENG.control.motion-planning
- status: proven
- detail: Liang and DeStefano 2025 (S2), after Demaine, Hendrickson, Lynch and others proved Push-1F and Push-k for k at least 2 PSPACE-complete; Push-1 was a roughly 25-year open question; hardness known via Hoffmann for Push-star (NP-hard), conjectured NP-complete. The proof needs agent state carried between gadgets and builds a self-closing door whose planar networks are PSPACE-complete to traverse. The correctness of the low-level constructions is verified by a system called Gadgeteer. Missing: the Push-star complexity (S2 says it remains the final open problem in the family).
- type: complexity with machine-verified reduction
- used: not used outside the field
- mark: in source
- source: S2

### R: Automated verification of motion-planning gadget constructions. A procedure that, given a low-level construction (for example blocks on a grid) and a high-level description as a finite-state gadget, mechanically verifies that they correspond, and can synthesise a gadget from the construction.
- topic: ENG.control.motion-planning
- status: proven
- detail: Gadgeteer, S2: the first tool of its kind for complexity proofs of motion planning, agnostic to the underlying problem. It was used on Push-1. Missing: use of it on continuous (non-grid) problems, and a proof assistant checkable output (the verification is by the tool's own code).
- type: verified hardness-proof tooling
- used: Push-1 proof
- mark: in source
- source: S2

### R: Gadget dichotomies for motion planning. For a robot moving through a graph of gadgets (small state machines whose traversals change their state), complexity is fully characterised by checkable conditions on the gadget set: for one player with bounded moves, NL (log-space) or NP-complete; unbounded one player, NL or PSPACE-complete; bounded two-player, P or PSPACE-complete; and partially for unbounded two-player (P or EXPTIME-complete), bounded teams (P or NEXPTIME-complete) and unbounded teams (P or undecidable).
- topic: ENG.control.motion-planning
- status: proven
- detail: Demaine, Hendrickson and Lynch (S3): hardness follows whenever interacting tunnels exist for unbounded cases; for the two-player and team bounded cases any nontrivial single-use edge suffices. Acts as a general-purpose tool to say whether a designed planning problem with local state is easy.
- type: classification of easy versus hard by local rule
- used: hardness proofs of games and puzzles
- mark: in source
- source: S3

### R: Open parts of the gadget theory. Open: (1) whether two-player motion planning with one-toggle gadgets is EXPTIME-complete (or at least PSPACE-hard); (2) extending the characterisations to non-tunnel, non-reversible and nondeterministic gadgets; (3) which problems remain hard when the system of gadgets is planar, and whether any gadget has different complexity in the planar case.
- topic: ENG.control.motion-planning
- status: open
- detail: Stated in the Open Problems section of S3. Each is a precise statement of a classification that can be checked by reduction.
- type: open classification
- used: not used
- mark: in source
- source: S3

### R: Warehouseman's problem and the hardness of several robots. Moving several rectangular robots (or a rectangular box among rectangular obstacles, or a robot made of many linked parts) to a goal in a bounded workspace is PSPACE-hard; for a general system with d degrees of freedom the generalised mover's problem is PSPACE-hard in d and solvable in time polynomial in the description size for fixed d.
- topic: ENG.control.motion-planning
- status: proven
- detail: Reif 1979 (generalised mover's problem), Hopcroft, Schwartz and Sharir 1984 (warehouseman's problem), Canny 1988 (a roadmap algorithm: single exponential in d); all from memory. S4 repeats the PSPACE-hardness for k unit squares in a polygon. Missing: finer exponents (whether time n to the power of order d is necessary, in the sense of the exponential time hypothesis).
- type: complexity bounds in terms of degrees of freedom
- used: justification for sampling methods
- mark: own
- source: S4

### R: Bicriteria approximation of minimum total path length for k robots. For k unit-square or unit-disc robots in a planar polygonal environment with n vertices, there is an algorithm that for any epsilon outputs a collision-free coordinated plan of total length at most (1 plus epsilon) times the optimum for robots slightly larger (radius 1 plus epsilon), plus epsilon, in time f(k, epsilon) times n to the power of order k, with f of order (k over epsilon) to the power of order k squared.
- topic: ENG.control.motion-planning
- status: partial
- detail: Agarwal, Holmgren and Steiger 2025 (S4): the first polynomial-time bicriteria approximation for any constant k above two. Missing: running time with k not in the exponent of n (probably impossible given PSPACE-hardness, but no approximation hardness result is stated), and a version without the radius enlargement.
- type: approximation with resource augmentation
- used: not used
- mark: in source
- source: S4

### R: Two square robots. For two axis-aligned unit-square robots in a planar polygon with holes, a (1 plus epsilon)-approximation of the minimum total path length is computable in time of order n squared times epsilon to a negative constant power times log n; it is not known whether any polynomial exact algorithm exists, nor whether the problem is NP-hard.
- topic: ENG.control.motion-planning
- status: open
- detail: Agarwal, Halperin, Sharir and Steiger 2023 (S5), who state that they know of no polynomial-time algorithm and do not know whether the problem is NP-hard. A precise question about the smallest case of coordinated motion.
- type: gap between approximation and exact complexity
- used: not used
- mark: in source
- source: S5

### R: Coordinated motion planning is fixed-parameter tractable in the number of robots on discretised polygons. For robots moving on a graph from discretising a simple polygon, minimising total travel length is solvable in time f(k) times a polynomial in the graph size, extending fixed-parameter results for full grids (2023) and bounded-treewidth graphs (2024); the problem is NP-hard in general.
- topic: ENG.control.motion-planning
- status: partial
- detail: Deligkas, Eiben, Ganian and Kanj, May 2026 (S6). Missing: the parameterised complexity for arbitrary planar graphs, stated by the authors as the goal (this is "a significant step toward resolving" it); and a dependence f(k) that is small enough to use.
- type: parameterised algorithm
- used: not used
- mark: in source
- source: S6

### R: Unlabeled discs. For m unit discs in a simple polygon with n vertices, moving to any m target positions (not a fixed assignment), a plan exists and is found in time of order n log n plus m n plus m squared whenever start and target positions are separated by a minimum distance; for fixed assignment (labeled) the same problem is PSPACE-hard.
- topic: ENG.control.motion-planning
- status: proven
- detail: Adler, de Berg, Halperin and Solovey 2015 (S8; abstract read). Turpin, Mohta, Michael and Kumar 2014 gave the matching result in free space: assigning robots to goals by minimising the longest distance, then moving along straight lines with timing, is collision free under a separation condition (from memory). Missing: relaxation of the separation condition, and a bound on the makespan relative to the optimum in a polygon.
- type: polynomial-time special case with a separation assumption
- used: robot swarm reconfiguration research
- mark: in source
- source: S8

### R: Naive RRT-star converges slowly; informed variants can converge linearly. For minimising path length, the basic RRT-star converges sublinearly in every problem and planner configuration, while focused variants such as Informed RRT-star can converge linearly in some situations; probabilistic bounds on solution length as a function of the number of samples are known for PRM-star and Fast Marching Tree with random and deterministic sampling.
- topic: ENG.control.motion-planning
- status: partial
- detail: Surveyed in S1 (section 3.1.3). The statement that no guarantee on the rate exists in general is made there: "have no guarantees on their rate of convergence". Missing: a rate theorem as a function of dimension and clearance valid for kinodynamic problems and a lower bound for any algorithm. This differs from the held asymptotic optimality leaf, which is about convergence without rate.
- type: convergence rates for randomised planners
- used: tuning of planners
- mark: in source
- source: S1

### R: Conditions for asymptotic optimality with dynamics. Open: tight necessary and sufficient conditions on the dynamics, cost and steering function under which a sampling-based planner converges to the optimum for kinodynamic systems; present results require controllability, a particular cost form and the existence of a steering function (an exact two-point solver).
- topic: ENG.control.motion-planning
- status: open
- detail: S1 section 2.3.4 says the formal analysis "requires additional assumptions that are not summarized here" and its future issues list refining the necessary conditions. Missing: a result that does not assume a steering function, which does not exist for most real vehicles.
- type: sufficient versus necessary conditions
- used: not used
- mark: in source
- source: S1

### R: Expansiveness gives exponentially fast probabilistic roadmaps. In a free space where every reachable subset sees a fixed fraction of the space (an expansive space), the probability that a probabilistic roadmap with N samples fails to connect two connected configurations falls exponentially in N, at a rate set by the visibility fractions.
- topic: ENG.control.motion-planning
- status: proven
- detail: Hsu, Latombe and Motwani 1999 (cited in S1 as reference 3; the statement is from memory and S9 states the exponential approach to one). Open: a way to compute or certify the expansiveness constants of a given robot and environment, so that a user can state how many samples are enough; narrow passages make the constants tiny and the guarantee vacuous.
- type: failure probability bound with an uncomputable constant
- used: not used outside the field
- mark: own
- source: S9

### R: Certified polyhedral regions of collision-free configuration space. Given a rational parametrisation of the configuration space of a manipulator and convex obstacles, a semidefinite-programming procedure (C-IRIS) outputs convex polytopes in that parametrisation that are rigorously certified to contain no collisions, in arbitrary dimension.
- topic: ENG.control.motion-planning
- status: proven
- detail: Dai, Amice, Werner, Zhang and Tedrake 2023 (S7), the first rigorous method of its kind per the authors. Missing: speed and coverage for arms with many joints (the fraction of free space certified), and a completeness statement (every free configuration within a region).
- type: certified free-space decomposition
- used: research code
- mark: in source
- source: S7

### R: Exact certificates of non-collision for a given motion plan. For a piecewise-polynomial plan in an algebraic parametrisation of the configuration space, sum-of-squares optimisation yields a certificate that never falsely declares a colliding plan safe; a twelve-joint bimanual plan is certified in a little over a second, and plans differing by millimetres are told apart.
- topic: ENG.control.motion-planning
- status: proven
- detail: Amice, Werner and Tedrake 2023/24 (S7). Missing: certification that includes dynamics, uncertainty in the model of the robot, and moving obstacles. Covers plans from RRT, PRM and trajectory optimisation.
- type: soundness certificate for a plan
- used: research code
- mark: in source
- source: S7

### R: Shortest paths among polyhedra. The Euclidean shortest path between two points among polyhedral obstacles in the plane is computable in O(n log n) time, but in three dimensions the problem is NP-hard, though a polynomial-time algorithm exists that approximates the length within a factor of one plus epsilon.
- topic: ENG.control.motion-planning
- status: proven
- detail: Hershberger and Suri 1999 (plane), Canny and Reif 1987 (three-dimensional hardness), Clarkson 1987 and Choi, Sellen and Yap 1997 (approximation); from memory. Missing: nothing for the statement; a connection to the next leaf is the reason exact planning is hard to certify.
- type: complexity jump from two to three dimensions
- used: path planning for drones in urban models; approximation used
- mark: own
- source: prior

### R: The sum of square roots problem. Whether one can decide, in time polynomial in the number of bits, if a sum of n square roots of integers is smaller than a given integer is open; the best known algorithms use space polynomial and time exponential-ish (it lies in the counting hierarchy), and the known gap between two such sums can be as small as exponentially tiny, with only an exponential lower bound on how small it can be.
- topic: ENG.control.motion-planning
- status: open
- detail: Garey, Graham and Johnson 1976 (posing the question for shortest path comparison); Allender, Burgisser, Kjeldgaard-Pedersen and Miltersen 2009 (counting hierarchy upper bound); from memory. The reason: exact comparison of two path lengths made of segments in the plane reduces to it, so even exact shortest-path comparison is not known to be in NP. A precise open problem with decades of attempts.
- type: arithmetic problem blocking exact geometric planning
- used: not used outside the field
- mark: own
- source: prior

### R: Topological obstruction to continuous planning. A planner that outputs a path depending continuously on the start and goal configurations exists only if the configuration space can be contracted to a point; in general the minimum number of pieces into which the set of start-goal pairs must be cut so that a continuous planner exists on each piece (the topological complexity, Farber 2003) is a topological invariant, equal to 2 for odd-dimensional spheres, 3 for even-dimensional spheres and n plus 1 for the n-torus (normalising so that a point has value 1).
- topic: ENG.control.motion-planning
- status: proven
- detail: Farber 2003 (from memory; the values for spheres and tori are from memory and not checked). Related to the held attitude control obstruction (no continuous global feedback on the rotation group). Missing: the invariant for configuration spaces of robot arms and mobile robots in cluttered spaces, which are mostly open.
- type: invariant lower-bounding the number of planner modes
- used: not used outside the field
- mark: own
- source: prior

### R: Shortest paths for a car that can reverse (Reeds-Shepp). The shortest path between two poses for a car that can drive forward and backward with bounded turning curvature is a concatenation of at most five pieces, arcs of the minimum radius or straight segments, with a finite catalogue of word types (Reeds and Shepp listed 48, of which 46 are needed).
- topic: ENG.control.motion-planning
- status: proven
- detail: Reeds and Shepp 1990; Sussmann and Tang 1991 and Soueres and Laumond 1996 for the proof and catalogue (from memory; the counts 46 and 48 are not checked). The held Dubins leaf covers the forward-only car. Missing: shortest paths among obstacles for such cars (exact complexity unknown to me) and with bounded steering rate.
- type: closed-form optimal path family
- used: parking planners
- mark: own
- source: prior

### R: Navigating without a map. A robot that must reach a target at distance n through unknown obstacles (rectangles or walls) with local sensing can be guided by a deterministic strategy whose path is at most of order the square root of n times larger than the shortest path (a competitive ratio of order square root of n), and no deterministic strategy can do better than order square root of n; randomisation gives order n to the one third or similar bounds in known models.
- topic: ENG.control.motion-planning
- status: proven
- detail: Papadimitriou and Yannakakis 1991 and Blum, Raghavan and Schieber 1997 (from memory; the randomised exponent should be checked). Missing: tight bounds for general (non-rectangular) obstacles and for sensing with noise.
- type: competitive ratio for online navigation
- used: bug-type algorithms for robots
- mark: own
- source: prior

### R: The moving sofa problem. The largest-area shape that can be moved around a right-angled corner in a hallway of width one is Gerver's sofa, with 18 curve sections and area 2.2195 and more digits.
- topic: ENG.control.motion-planning
- status: partial
- detail: Baek, arXiv November 2024 (S8, abstract page: "we resolve the moving sofa problem"; 119 pages). Not verified by me; as far as I know it has not been through full refereeing, and it is a candidate for a machine check as it is built from a finite family of explicit comparison inequalities. Not an engineering result by itself; the design relevance is moving objects through tight corridors.
- type: global optimality proof of an explicit construction
- used: not used
- mark: in source
- source: S8

### R: Collision-free planning with a certified solve time on a cheap chip. Open: a motion planner for a manipulator that, for every problem in a stated class (arm, bounded environment), returns a collision-free plan or reports infeasible within a stated worst-case time, instead of probabilistic completeness.
- topic: ENG.control.motion-planning
- status: open
- detail: Not a stated problem in my sources; follows from S1 (completeness only in the limit of infinite samples, no rate) and S7 (certificates exist only after the plan is found). Missing: any algorithm with both a deterministic time bound and completeness at fixed resolution for six or more degrees of freedom, apart from combinatorial methods with exponent in the degrees of freedom.
- type: worst-case time bound for planning
- used: not used
- mark: own
- source: S1

## Link hints
- Certificate of non-collision for a plan (S7) with V-118: robots working beside people need provable separation; this is a checkable proof per plan.
- Certified polyhedral free-space regions with V-126: manipulation of new objects with a known failure rate; certified regions bound the planning failure part.
- Certificate of non-collision with V-117: a safety case where the monitor checks a proof for each planned motion.
- Bicriteria approximation and FPT results with V-124: teams of robots with a proved completion time; planning cost with a known factor.
- Unlabeled-disc planning with V-124: warehouses where robots are interchangeable; polynomial planning with a separation rule.
- Gadget dichotomies (easy versus hard) with V-124: classification of which warehouse layouts and rules keep planning easy.
- Gadgeteer verified reductions with V-061: a machine-checked chain from low-level construction to high-level specification.
- Sum of square roots (open) with V-085: collision-free slot allocation needs exact comparisons of path lengths.
- Topological complexity of planning with V-082: control that recovers from actuator failure; continuous planner obstruction on the attitude space.
- Convergence rate of RRT-star with V-119: certified solve time on a cheap chip, from iteration counts of randomised planners.
- Navigating without a map competitive ratio with V-015: drones without central control among unknown obstacles.
- Reeds-Shepp closed form with V-015: vehicles with bounded turning in dense traffic.

## Impressions
The most transferable clean results here are the certificates (S7): they turn a randomised planner's output into a proof, which is exactly what a safety case needs, and they are built from semidefinite programs. The most interesting "new object" targets are (a) a planner with a deterministic time bound and completeness at fixed resolution, (b) the rate of convergence of randomised planners as a function of clearance and dimension, and (c) a proof that sum of square roots comparison is easy (or an obstruction). The complexity side is moving fast: Push-1 (2025), k-robot approximation (2025) and fixed-parameter results (2026) were all recent, and the gadget framework is amenable to machine verification, which has just begun (Gadgeteer).

## Not covered
Task and motion planning (symbolic plus geometric), motion planning under uncertainty (partially observed systems), planning for soft or deformable robots, learned planners (diffusion), and trajectory optimisation convergence theory (partly in ENG.control and ENG.aerospace notes). I read only abstract pages for several recent papers (S4 to S8) and so cannot say what is proved in their bodies beyond the abstracts. The survey 2310.08599 (A Survey of Multi-Robot Motion Planning) and arXiv 2410.19414 were seen only as titles or search summaries and not read.
