# ENG.control.multi-robot-systems-and-swarms: Multi-robot systems and swarms (result pass)

## Before reading
The theory of teams of robots splits into four families. (1) Computability results for very weak robots: robots with no memory and no shared compass, moving in rounds chosen by an adversary, and a precise answer to which patterns they can form or whether they can meet. (2) Planning on graphs and in the plane: moving many tokens without collision, with completeness proofs for practical solvers. (3) Decentralised control laws with a convergence proof: consensus, coverage by Voronoi cells, flocking, connectivity preservation. (4) Allocation and resilience: who does which task, with approximation factors, and what survives when robots fail. The parent note (ENG.control.result.md) already holds consensus, distributed optimisation, safe collision avoidance by velocity obstacles, and the NP-hardness of multi-agent path finding; the mathematics notes hold token motion on graphs (RP-166) and the fleet allocation leaf RP-724. I try not to repeat them. From memory, before any reading: the Suzuki-Yamashita pattern formation characterisation, gathering impossibility for two oblivious robots, Cortes-Martinez-Karatas-Bullo coverage, Cucker-Smale flocking, the consensus-based bundle algorithm, TERMES construction, collective tree exploration, cops and robbers.

## Sources
- S1 | https://arxiv.org/pdf/2109.12343v1.pdf (Prorok, Malencia, Carlone, Sukhatme, Sadler, Kumar, "Beyond robustness: a taxonomy of approaches towards resilient multi-robot systems", 2021) | read in full: no | read the abstract, introduction, problem statement, and the text of Open Problems 1, 7, 8, 11 and 12 and the neighbouring text on learning-based methods; did not read the perception sections or the reference list | new leaves: 3
- S2 | https://arxiv.org/html/2605.21686 (Guitouni and Becker, "Distributed multi-coverage for robot swarms", May 2026) | read in full: yes (abstract to conclusion; skimmed the experiment tables) | a distributed heuristic for covering assets with redundancy, with a 46 to 69 percent optimality gap against the exact integer program and no proof | new leaves: 1
- S3 | https://arxiv.org/html/2505.19219v1 ("Where paths collide", survey of classic and learning-based multi-agent path finding, 2025) | read in full: no | read the introduction and motivation, the passages on priority inheritance (PIBT) and LaCAM-star completeness, the lifelong challenges subsection (6.10.3) and Future Work 9.1 to 9.4 on mixed-motive, generative and collision-informed planning; skipped the algorithm-by-algorithm sections | new leaves: 3
- S4 | https://en.wikipedia.org/wiki/Multi-agent_pathfinding | read in full: yes (body text; not the reference list) | problem definition, five collision types, prioritised planning is sound but neither complete nor optimal | new leaves: 0

What a page contradicted: I expected recent swarm papers to carry guarantees. S2, a 2026 paper on distributed coverage, states in its own conclusion that "theoretical analysis of optimality bounds" is future work and fails outright when the communication range is under 15 m or the sensing range under 20 m on its test instances. The decentralised end of the field is still mostly heuristics with measured gaps.

## Result leaves
### R: Priority inheritance with backtracking (PIBT) for one-step-at-a-time planning on a graph: if the graph is biconnected (every vertex stays connected after removing any one vertex) and agents are given priorities that grow while they have not reached their goal, every agent reaches its goal within a number of steps bounded by the graph size times the number of agents, with only local rule evaluation each step.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Okumura, Machida, Defago and Tamura, 2019 and the Artificial Intelligence journal version 2022. A blocked high-priority agent hands its priority to the agent in its way, which must move first. The proof needs biconnectivity (or a cycle-rich graph); on trees and corridors it fails. The cost of the resulting plan has no optimality bound.
- type: local rule that guarantees a global property (every agent finishes)
- used: warehouse planners that replan every step; baseline in lifelong path finding benchmarks
- mark: in source
- source: S3

### R: LaCAM-star (lazy constraint addition search with anytime improvement) for multi-agent path finding is complete and, run long enough, returns a sum-of-costs-optimal plan, while its first plan is found with a search that is among the fastest known on thousands of agents.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Okumura 2023 (Theorem 1 of that paper, as cited in S3). Completeness plus eventual optimality is a clean combination; what is missing is a bound on how fast the cost falls, as a function of agent count, before the optimum is reached.
- type: algorithm with proved completeness and anytime optimality
- used: warehouse and game path planning, research benchmarks
- mark: in source
- source: S3

### R: Well-formed instances: if every start and goal location of a multi-agent pick-up-and-delivery system is a vertex that every other agent can route around (a non-blocking endpoint that has a simple path between any two endpoints avoiding all other endpoints), then a simple decentralised token-passing rule completes every task in finite time and never deadlocks, for any number of agents up to the number of endpoints.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Cap, Vokrinek and Kleiner 2015 (from memory; the definition of well-formed is theirs). It is a design rule for the floor plan, not for the robots. Missing: the weakest necessary condition on the layout, since well-formedness is sufficient only, and a tight characterisation of layouts with high packing density that still pass.
- type: design rule on the environment that gives a deadlock-freedom certificate
- used: pick-up and delivery planning in warehouses, mostly as a justification for layout rules
- mark: own
- source: prior

### R: Stable throughput of a lifelong multi-robot system. For tasks arriving at rate lambda on a given warehouse graph with n robots, find the largest lambda for which the number of waiting tasks stays bounded, and a decentralised policy that is stable for every lambda below a fixed fraction of that maximum.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: S3 notes that for repeated assignment sum-of-costs and makespan are the wrong measures and that throughput or time-averaged productivity, "akin to those used in queueing theory", is needed, and lists scheduling coupling at high density as unresolved. No stability region (queueing-style) is known for graph-constrained robots with collisions; the missing object is a capacity theorem for a graph with a given robot density, as exists for packet networks (maximum-weight scheduling is throughput optimal).
- type: capacity region for a physical network
- used: not used outside the field
- mark: own
- source: S3

### R: Mixed-motive path finding. Open: a conflict-resolution rule for agents owned by different parties with private costs, for which truthful reporting of detour costs is the best strategy for every owner and the resulting plan is collision free and within a stated factor of the best total cost, computed in polynomial time.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: S3 (section 9.1) proposes embedding the Vickrey-Clarke-Groves payment rule into conflict-based or priority-based search, and says that running an auction at each conflict "may grow quickly". Vickrey-Clarke-Groves is exact only if the underlying plan is optimal, which is NP-hard; the known price of making truthfulness hold with approximate planning is the missing piece. Not a security question: owners may only want fair sharing of a corridor.
- type: truthful mechanism for a physical coordination problem
- used: not used
- mark: in source
- source: S3

### R: Characterisation of what anonymous oblivious robots can form. A set of robots with no memory, no names, no common compass, acting in rounds chosen by a fair adversary where all active robots move together, can form a target pattern F starting from configuration P if and only if the symmetricity of P (the order of its rotation symmetry group, counting robots at the centre) divides the symmetricity of F.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Suzuki and Yamashita 1999 for the synchronous case with the condition above; extended to the asynchronous model with chirality (shared handedness) by Fujinaga, Yamauchi, Ono, Kijima and Yamashita 2015 and to three dimensions by Yamauchi, Uehara and Yamashita 2017 (all from memory). Open and active: the asynchronous case when robots can only see within a limited range and the case with faulty robots.
- type: exact characterisation of computability by weak robots
- used: not used outside the field
- mark: own
- source: prior

### R: Gathering of oblivious robots. Two oblivious robots with no common direction cannot be made to meet by any deterministic algorithm when the adversary may let only one move per round (semi-synchronous), yet meeting becomes possible with a shared direction, and convergence (arbitrarily close, never exactly equal) of any number of robots to a point holds with the centre-of-gravity rule even asynchronously.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Suzuki and Yamashita 1999 (two-robot impossibility); Cohen and Peleg 2004 (centre-of-gravity convergence in asynchronous rounds); Cieliebak, Flocchini, Prencipe and Santoro 2012 (gathering of three or more asynchronously, with detection of multiple robots at a point). Open: exact gathering with limited visibility and bounded time; time bounds are known for few settings only. This is a clean impossibility-plus-possibility pair on a designed system.
- type: impossibility and matching construction
- used: not used outside the field
- mark: own
- source: prior

### R: Collective tree exploration. For k robots that start together at the root of an unknown tree and must visit every vertex and return, with only local knowledge, the best known online algorithm finishes in time at most (competitive ratio times) the optimal offline time, with ratio upper bound of about 2 to the power of order sqrt(log k times log log k) and a lower bound of order log k divided by log log k. The gap between these two bounds is open.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: Fraigniaud, Gasieniec, Kowalski and Pelc 2006 gave ratio of order k over log k; Higashikawa et al. 2014 the lower bound; Cosson and Massoulie 2024 the improved upper bound (the last from memory, the exponent should be checked). Open: whether a constant ratio (independent of k) is possible, and the case of a general graph. A precise statement with decades of attempts.
- type: competitive ratio gap for an online team algorithm
- used: not used outside the field
- mark: own
- source: prior

### R: Pursuit by robot searchers on graphs (cops and robbers). A planar graph needs at most three searchers to catch an evader who sees them and moves at the same speed; the Meyniel conjecture, that n vertices never need more than a constant times the square root of n searchers, is open (best proven bound n divided by 2 to the power of order sqrt(log n)).
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: Aigner and Fromme 1984 (planar bound of three), Frankl 1987 and Lu and Peng 2012 and Scott and Sudakov 2011 and Frieze, Krivelevich and Loh 2012 (the sublinear bounds). Missing: any bound of order n to a power below one for general graphs. Perfect for search and rescue and perimeter guarding when the team size must be stated in advance.
- type: team size needed for guaranteed capture
- used: not used outside the field
- mark: own
- source: prior

### R: Coverage control by centroidal Voronoi cells. Robots that repeatedly move toward the centre of mass of the region nearest to them (Lloyd descent, needing only neighbour positions) make the coverage cost decrease monotonically and converge to a critical point, a set of positions where each robot sits at its own cell's centre of mass.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: partial
- detail: Cortes, Martinez, Karatas and Bullo 2004 (from memory; S2 cites it as the foundation of distributed coverage). The limit may be a local minimum with no bound against the best placement; the optimal placement problem (continuous k-median type) is NP-hard. Missing: a bound on the ratio of the Lloyd limit to the optimum for convex regions with sensing cost increasing in distance, and any version with redundancy (S2).
- type: local rule with convergence to a critical point and no optimality bound
- used: sensor network deployment, mobile sensor research
- mark: in source
- source: S2

### R: Distributed coverage with redundancy: for assets that each need kappa(p) observing robots and robots that sense with a disk of chosen radius at cost proportional to the radius squared, find a rule using only local sensing and neighbour communication that reaches a total cost within a stated factor of the optimum found by the centralised integer program (which exploits that an optimal disk touches 1, 2 or 3 assets, giving order n cubed candidate disks).
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: S2 gives a three-phase heuristic (grid exploration with Lloyd's algorithm, marginal-cost bidding, refinement) with a measured gap of 45.78 to 69.41 percent, growing with swarm size, with failure when communication range is below sensing range. No bound exists, nor is it known if a decentralised rule can have a bounded gap at all. The centralised exact solution is the benchmark.
- type: bound on the price of decentralisation
- used: not used
- mark: in source
- source: S2

### R: Connectivity-preserving rendezvous with limited visibility. Robots that each move toward the centre of the smallest circle enclosing their visible neighbours, with each step limited so that no existing visible pair can lose sight of each other, keep the visibility graph connected forever and converge to a single point.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Ando, Oasa, Suzuki and Yamashita 1999 (from memory, synchronous rounds); the guarantee depends on the limited-movement rule. Missing: a time bound better than order n squared rounds for n robots on a line or in the plane with the same limited-visibility rule (known results are for restricted rules), and asynchronous versions with compass error.
- type: local rule preserving a global invariant (connectedness)
- used: not used outside the field
- mark: own
- source: prior

### R: Cucker-Smale flocking. For agents whose velocity is pulled toward neighbours with a weight decaying as one over (1 plus distance squared) to the power beta, all velocities converge to a common one and the flock stays bounded with no extra conditions if beta is at most one half; for beta above one half the same holds if the initial spread and velocity differences satisfy an explicit inequality.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Cucker and Smale 2007 and Ha and Liu 2009 (from memory). Missing: a version with collision avoidance proved to hold with weights that stay bounded, and the corresponding conditions with delays and leaders that give an unconditional result for beta above one half. Compare the held leaf on consensus, which is the case of fixed weights.
- type: unconditional convergence threshold in an interaction exponent
- used: not used outside the field
- mark: own
- source: prior

### R: Consensus-based bundle algorithm for task allocation. With robots building ordered bundles of tasks by greedy bidding and agreeing on winners by neighbour-to-neighbour consensus, the allocation is conflict free in finite time on a connected network, and when the score of a task is submodular the result gets at least half of the best possible total score.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Choi, Brunet and How 2009 (the conflict-free convergence claim) with the one-half greedy bound from Fisher, Nemhauser and Wolsey 1978 for submodular maximisation under matroid constraints. Missing: the factor for time-windowed tasks and for networks that lose links during the auction (convergence time under delay is known for few settings only).
- type: decentralised allocation with a constant-factor guarantee
- used: unmanned vehicle research
- mark: own
- source: prior

### R: Allocation of tasks that need several robots (coalitions) is hard even for a central planner: assigning robots to tasks so that each task gets the exact set of robots it needs (multi-robot tasks, single-task robots) is NP-hard, as is scheduling robots over time; the single-robot-per-task, single-task-per-robot case is the assignment problem solved exactly in cubic time, and decentralised auctions reach within n times epsilon of its optimum.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Gerkey and Mataric 2004 (classification and complexity), Bertsekas 1988 (auction algorithm). Missing: constant-factor decentralised algorithms for coalition tasks using only local communication (known factors depend on problem size or need global state).
- type: complexity map with matching decentralised algorithms for the easy case
- used: auction allocation in warehouses
- mark: own
- source: prior

### R: Density control with no communication. Given a target fraction of N robots to be in each of several regions, a transition probability matrix with that distribution as its stationary one (found by a semidefinite program for fastest mixing) that each robot follows independently makes the expected fraction converge to the target, with fluctuations of order 1 over square root of N.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Hsieh, Halasz, Berman and Kumar 2008 and Berman, Halasz, Hsieh and Kumar 2009 (from memory). Missing: a guarantee for finite N at a given confidence that the realised fraction stays within a stated band for all time, and with limited capacity per region and travel time.
- type: stochastic rule with a mean-field guarantee
- used: not used outside the field
- mark: own
- source: prior

### R: Provably correct decentralised construction (TERMES). For a target three-dimensional structure made of unit blocks, if the structure is climbable (can be built so that every block is reachable from the ground by single-block steps) then a simple local rule, followed by identical robots that only sense the heights of adjacent cells and carry one block, builds it with no deadlock and no communication, from a precomputed table of climbing directions.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: proven
- detail: Werfel, Petersen and Nagpal 2014 (Science) and Petersen, Nagpal and Werfel 2011. Missing: completion time bounds as a function of the team size and structure, and structures with overhangs or arches that need temporary supports.
- type: local rule that guarantees a global structure
- used: laboratory prototype
- mark: own
- source: prior

### R: Reconfiguration of modular robots. Any connected arrangement of n square modules on a grid that move by sliding along neighbours (sliding squares) can be reconfigured into any other with the same count in order n squared moves, and some pairs need order n squared moves; whether parallel moves with connectivity kept can reduce the total time to order n in the worst case is open for the sliding model.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: partial
- detail: Dumitrescu and Pach 2006 and Akitaya, Demaine, Gonczi, Kleitman and others 2021 on pivoting cubes (all from memory; I did not check the latter's claimed move bounds). Fekete, Kramer, Rieck, Scheffer and Schmidt on constant-stretch coordinated motion with connectivity kept (from memory). A construction here is the algorithm that gives a worst-case bound for the physical model including connectivity.
- type: move-count bounds for a reconfigurable machine
- used: not used
- mark: own
- source: prior

### R: Fault-tolerant sensing or assignment choices under worst-case robot loss. When a team of size k picks items to maximise a submodular score and an adversary removes up to m of them afterwards, a polynomial algorithm guarantees a constant fraction (about 0.39) of the best achievable survivors' score when m is of order below the square root of k; no constant factor is known for larger m.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: partial
- detail: Orlin, Schulz and Udwani 2018 (from memory for the number and the root-k limit); Tzoumas, Jadbabaie and Pappas 2018 for resilient sensor scheduling and robot assignment. Missing: any constant-factor algorithm when the removed number is a constant fraction of k, or a proof none exists (hardness is partial).
- type: approximation factor for worst-case failures
- used: not used outside the field
- mark: own
- source: S1

### R: No local decentralised collision avoidance rule is known that, for any number of agents in the plane, any start and goal positions, guarantees at once no collision, no deadlock and arrival in bounded time, with no communication beyond sensing neighbours' positions.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: Reciprocal velocity obstacle rules and barrier-function filters (held in the parent note) give collision freedom but are known to deadlock in symmetric head-on situations (agents stop in a line); fixes use priorities or communication. Missing: either a rule with all three properties or a proof that none exists for reactive rules, as opposed to the graph case where PIBT works on biconnected graphs.
- type: possibility versus impossibility for reactive control
- used: not used
- mark: own
- source: S3

### R: Resilient multi-robot design lacks a measure. Open: a quantity defined on a multi-robot system and a set of unmodelled disruptions that (a) is computable, (b) rises when robots can reorganise their roles, and (c) has a theorem linking it to retained function after a failure not in the design model.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: Open Problem 1 of S1, which asks for multidimensional measures that account for whole-system reconfiguration; Open Problems 7 and 8 ask for planning that uses dormant capacity. The statement is loose and would need a definition first; the part that can be checked by machine is a proved bound for one concrete class (for example a team that survives any m failures out of k robots for a coverage task).
- type: missing definition
- used: not used
- mark: in source
- source: S1

### R: Heterogeneous teams designed by theory rather than by hand. Open: given a task and a library of robot types, an algorithm that outputs the team composition and roles with a guarantee on task completion under a stated failure model, instead of hand-designed teams.
- topic: ENG.control.multi-robot-systems-and-swarms
- status: open
- detail: Open Problem 11 of S1: complementary signals (for example an "eye in the sky" robot) are hand placed and "optimal control policies are hard to come by". Missing: a formal model in which composition has a provable optimum, for even one task such as persistent monitoring.
- type: design problem without a theorem
- used: not used
- mark: in source
- source: S1

## Link hints
- Priority inheritance (PIBT) and well-formed layouts with V-124: large teams with decentralised rules, proved completion and no deadlock; the layout rule is the missing half.
- Stable throughput region (open leaf) with V-124: a capacity theorem would give the proved completion time in the lifelong case.
- Collective tree exploration gap with V-124: search teams with a competitive guarantee.
- Gathering and pattern formation characterisation with V-009: molecular tiles or robots with no memory building a pattern; the symmetry-divides rule gives a possibility condition.
- Pattern formation by weak robots with V-051: programmable assembly into prescribed finite structures with yield; same local-rule type.
- TERMES construction rule with V-124: construction robots with a proved no-deadlock rule; with V-038 as a thought experiment for build sequences.
- No-deadlock reactive avoidance (open) with V-015: drones without central control and a collision probability a regulator accepts.
- Mixed-motive path finding with V-017: combinatorial markets with prices; the truthful-conflict-resolution problem has the same shape.
- Density control with fluctuation bound with V-124 and V-041: molecular robots sorting cargo by a rule, with a stated error rate.
- Resilient submodular selection with V-117: a safety case for a team of robots under failure.
- Distributed coverage with redundancy with V-015: surveillance drones that must keep coverage after failures.
- Modular robot reconfiguration with V-019: fold-out or self-reconfiguring structures; same move-count style bounds.

## Impressions
The most transferable results are the local-rule-to-global-guarantee type (PIBT on biconnected graphs, well-formed layouts, TERMES, connectivity-preserving rendezvous) because they come with a condition on the environment that could be stated as a design rule. The strongest open items are the ones where a theory already exists for the idealised half and nothing for the physical half: stable throughput of a lifelong fleet (queueing theory exists, with graphs and collisions it does not), truthful conflict resolution, and a decentralised rule with a proved coverage gap. The 2026 distributed coverage paper shows the typical state: a working heuristic, a measured gap, no theorem.

## Not covered
Multi-robot mapping and localisation (perception side), formation control by rigidity theory (the rigidity facts are in the mathematics notes), human-swarm interaction, learning-based coordination (S1 and S3 discuss it but without theorems), and network connectivity under packet loss. I did not read the Frontiers 2025 perspective on applied swarm robotics (blocked host; seen only as a search summary: it says no commercial swarm deployment exists and that unverified swarm properties are a barrier).
