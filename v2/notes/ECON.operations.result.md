# ECON.operations: Operations and logistics (result pass)

## Before reading
Operations theory produces these kinds of result. (1) Approximation algorithms with a proved worst-case ratio for routing, location and scheduling problems that are hard to solve exactly, with matching hardness bounds. (2) Optimal or near-optimal policies for stochastic systems: inventory (base-stock, capped base-stock), queues (priority rules, square-root staffing), dispatch. (3) Complexity classifications: which timetabling, routing and path-planning problems are hard and for which graph shapes they become easy. (4) Exact methods with certificates: integer-programming formulations with proved strength, cutting planes. (5) Guarantees for multi-robot motion in warehouses: when a set of robots can always be routed without deadlock and in how many steps. Most of these are about designed systems (policies, schedules, algorithms), which suits the project. Leaves already in the tree and not repeated: RP-287 (Christofides improvement), RP-288 (travelling salesman certificates), RP-177, RP-178, RP-037, RP-038, RP-039 (packing and scheduling bounds), RP-061, RP-299, RP-300, RP-301, RP-349, RP-350, RP-351, RP-292, RP-279.

## Sources
- S1 | search summary plus abstract page https://arxiv.org/abs/2210.16534 (Zhao and Xiao, fixed-capacity routing) | read in full: abstract yes, paper no | metric travelling salesman ratio 3/2 minus 10 to the minus 36; capacitated vehicle routing about 2.5 minus a tiny amount; fixed capacity bounds | new leaves: 2
- S2 | search summary plus abstract page https://arxiv.org/abs/2504.10132 (Moradi, Arts, Drent 2025: projected inventory level policies asymptotically optimal as lead time grows when the lost-sale cost is large enough and demand has finite support; proof through the Wiener-Hopf equation for the constant-order policy) | read in full: abstract yes, paper no | asymptotic optimality of base-stock and capped base-stock policies; 1.79 worst-case guarantee; dual balancing gap | new leaves: 2
- S3 | search result summary on scheduling open problems (Lawler, Lenstra and Rinnooy Kan; Mnich and van Bevern, 15 open problems; Utwente listing) | read in full: no | classification counts for scheduling problems (82 percent NP-hard of 4536 in an old survey), open problems | new leaves: 1
- S4 | search result summary on multi-agent path finding (arXiv 2603.23503, 1706.07255, 2312.10887; AAAI 2025 inapproximability; Yu et al.) | read in full: no | optimal makespan and flow-time are NP-hard; pebble motion on trees settled; constant-factor guarantees on well-connected grids | new leaves: 2
- S5 | search summary plus abstract pages https://arxiv.org/abs/2503.10972 ((2 plus epsilon)-approximation for metric k-median, Cohen-Addad, Grandoni, Lee, Schwiegelshohn, Svensson, March 2025, revised May 2026) and https://arxiv.org/abs/2207.05150 (LMP ratio below 2 for facility location by dual fitting with local search, 2022) | read in full: abstracts yes, papers no | best ratio 1.488 against hardness 1.463; k-median (2 plus epsilon) preprint against hardness 1.73 | new leaves: 2
- S6 | search result summary on railway timetabling (Serafini and Ukovich; Lindner and Reisch; Liebchen and Moehring; Caprara et al.) | read in full: no | periodic timetabling NP-hard even at treewidth 2; maximisation variant hard to approximate | new leaves: 2
- S7 | search result summary on square-root staffing (Halfin and Whitt 1981; Janssen, van Leeuwaarden and Zwart; arXiv 1210.2706, 2311.11279) | read in full: no | delay probability limit; optimality of the rule for linear cost; undercounting under over-dispersed arrivals | new leaves: 2
- Note: arXiv was first blocked; the first draft came from seven searches (summaries). In revision, four arXiv abstract pages were read via curl; no full paper was read. Leaves marked "own" come from memory and were not checked.

## Result leaves
### R: Metric travelling salesman problem: a randomised polynomial algorithm returns a tour of expected length at most 3/2 minus a constant (about 10 to the minus 36) times the optimum, the first improvement over Christofides after 45 years; the conjectured true ratio is 4/3.
- topic: ECON.operations.vehicle-routing
- status: partial
- detail: Karlin, Klein and Oveis Gharan 2021 (random spanning tree sampling); deterministic version later. Duplicates RP-287 in content, recorded here only as the base of the capacitated results below.
- type: approximation algorithm
- used: the improvement is too small to matter in practice
- mark: in source
- source: S1

### R: Capacitated vehicle routing (vehicles of limited load, one depot): a polynomial algorithm has ratio about 2.5 minus 10 to the minus 36 minus 1/3000 in general metrics; for fixed capacity k the best ratio is 5/2 minus a term of order one over the square root of k, and 2.125 for unit demands with k equal to 4; the best lower bound on possible ratio is close to one, so the real gap is wide.
- topic: ECON.operations.vehicle-routing
- status: partial
- detail: Blauth, Traub and Vygen 2021 (1 plus alpha minus epsilon with epsilon at least 1/3000); Zhao and Xiao 2022 to 2025 (fixed capacity). All three versions (unit-demand, splittable, unsplittable) are APX-hard for every fixed capacity k at least 3 (abstract of arXiv 2210.16534, which also gives 5/2 plus ln 2 minus a term of order one over the square root of k for the unsplittable case). An approximation ratio below 2 or a hardness bound near 2 for general capacity would settle the type of the problem.
- type: approximation with gap
- used: the algorithms are not used in routing software, which uses local search
- mark: in source
- source: S1

### R: Euclidean vehicle routing and travelling salesman have a polynomial-time approximation scheme: for any epsilon there is a polynomial algorithm with tour length at most one plus epsilon times the optimum for points in the plane (and fixed dimension); capacitated Euclidean routing has a quasi-polynomial scheme for any capacity and a polynomial scheme when capacity is small.
- topic: ECON.operations.vehicle-routing
- status: proven
- detail: Arora 1998 and Mitchell 1999 (travelling salesman); Das and Mathieu 2010 (quasi-polynomial for capacitated); Adamaszek, Czumaj and Lingas 2010. A polynomial scheme for general capacity in the plane is open.
- type: approximation scheme
- used: theory only; practical solvers use heuristics with no guarantee
- mark: own
- source: prior

### R: Vehicle routing with time windows and other side constraints admits no constant-factor approximation unless some complexity classes collapse, and even finding a feasible route set is NP-hard; the strongest known exact methods are branch-and-price with bounds from route-based formulations, with no polynomial worst-case guarantee.
- topic: ECON.operations.vehicle-routing
- status: proven
- detail: Savelsbergh 1985 (feasibility hardness for time windows); Desrochers et al. 1992 and Pecin et al. 2017 (branch-cut-and-price at hundreds of customers). The gap between hardness and practice is a target statement.
- type: hardness with practical exact methods
- used: commercial routing software
- mark: own
- source: prior

### R: Lost-sales inventory with lead time: base-stock (order up to a level) policies are asymptotically optimal as the lost-sale penalty grows with lead time fixed, and capped base-stock policies (a base-stock level together with a cap on the order size) are asymptotically optimal as lead time grows with the penalty fixed and also as the penalty grows; the projected inventory level policy is asymptotically optimal in both regimes; the best worst-case guarantee for the capped base-stock policy is 1.79.
- topic: ECON.operations.inventory-and-supply-chain-planning
- status: partial
- detail: Huh, Janakiraman, Muckstadt and Rusmevichientong 2009; Bijvank et al. 2014; Xin 2021 and 2022; Moradi, Arts and Drent 2025 (arXiv 2504.10132, abstract read: projected inventory level policies asymptotically optimal as lead time grows with large enough lost-sale cost and finite-support demand). The optimal policy for finite lead time is not known in closed form; a policy with a ratio near one for every parameter value is open.
- type: asymptotic optimality
- used: base-stock policies in retail replenishment
- mark: in source
- source: S2

### R: Multi-echelon inventory: for a serial system (each stage supplies the next) with fixed order costs absent, an echelon base-stock policy is optimal (Clark and Scarf 1960), and the optimal levels are found by solving one-dimensional problems stage by stage; for assembly systems the same holds under a balance condition; for distribution systems (one source, many stores) the optimal policy is unknown, but dual-balancing and similar policies have proved worst-case ratios of about 1.8 or better.
- topic: ECON.operations.inventory-and-supply-chain-planning
- status: partial
- detail: Clark and Scarf 1960; Rosling 1989 (assembly); Levi, Roundy, Shmoys and Sviridenko 2008 (dual balancing); Levi, Janakiraman and Nagarajan 2008 (ratio 2 for lost sales, later improved). Optimality for distribution systems remains open.
- type: structure theorem with optimal policy for special topology
- used: textbooks; software for large retailers
- mark: own
- source: prior

### R: Inventory with fixed ordering cost and convex holding and backorder costs: an (s, S) policy (when stock falls below s order up to S) is optimal, because the cost function is K-convex, for finite and infinite horizons.
- topic: ECON.operations.inventory-and-supply-chain-planning
- status: proven
- detail: Scarf 1960 (K-convexity); Veinott and Wagner 1965 (computation of optimal parameters); Zheng and Federgruen 1991 (efficient algorithm). Not extended to lost sales with positive lead time.
- type: structure theorem for optimal policy
- used: widely in practice
- mark: own
- source: prior

### R: Bullwhip effect: for a serial supply chain with order-up-to policies and a moving-average demand forecast, the variance of orders is larger than the variance of demand at every stage, and the amplification grows multiplicatively along the chain with explicit lower bounds in lead time and forecast window; the amplification is avoided if orders follow a policy that smooths (the optimal policy of a cost-minimising firm with fixed capacity in some models).
- topic: ECON.operations.inventory-and-supply-chain-planning
- status: proven
- detail: Lee, Padmanabhan and Whang 1997; Chen, Drezner, Ryan and Simchi-Levi 2000. The result is for a specific forecasting and ordering rule, not for all policies.
- type: variance amplification theorem
- used: reasoning behind information-sharing contracts
- mark: own
- source: prior

### R: Scheduling on parallel machines to minimise the total weighted completion time: Smith's rule is optimal on one machine; for unrelated machines there is a polynomial algorithm with ratio 1.5 and for identical machines a polynomial approximation scheme; for minimising makespan on unrelated machines a 2-approximation exists and no ratio below 1.5 is possible unless P equals NP; closing the gap between 1.5 and 2 is a famous open problem.
- topic: ECON.operations.production-scheduling
- status: partial
- detail: Smith 1956; Skutella 2001 and Li 2020 (completion time); Lenstra, Shmoys and Tardos 1990 (2-approximation and hardness 1.5). The old classification found 82 percent of scheduling problems NP-hard and 9 percent open; Mnich and van Bevern list 15 open fixed-parameter problems. See RP-178 for the makespan statement already in the tree.
- type: approximation with gap
- used: textbook; not used by industrial schedulers
- mark: in source
- source: S3

### R: Job shop scheduling (each job has a fixed route through machines): makespan minimisation is NP-hard even for three machines and three operations per job; the best polynomial algorithm has ratio of order log squared of the problem size over log log, and no constant ratio below 5/4 is possible unless P equals NP; exact methods solve instances of a few hundred operations but with no polynomial guarantee; whether a constant-factor polynomial algorithm exists is open.
- topic: ECON.operations.production-scheduling
- status: open
- detail: Shmoys, Stein and Wein 1994 (polylogarithmic ratio); Mastrolilli and Svensson 2011 (hardness of 5/4); Garey, Johnson and Sethi 1976 (NP-hardness). Written from memory; ratio expressions may be inexact.
- type: approximation with a polylogarithmic-to-constant gap
- used: not used; heuristics (shifting bottleneck, tabu search) dominate
- mark: own
- source: prior

### R: Re-entrant flow lines (semiconductor fabs): a network of machine stations with re-entrant routes under a work-conserving policy is stable whenever the nominal load at each station is below one, for last-buffer-first-served and first-buffer-first-served policies in some cases; for other priority rules instability can occur although every station load is below one (Rybko-Stolyar and Lu-Kumar examples).
- topic: ECON.operations.production-scheduling
- status: proven
- detail: Lu and Kumar 1991; Rybko and Stolyar 1992; Kumar and Seidman 1990 (examples); Dai 1995 (stability via the fluid model, see RP-350). Cycle time bounds with proof for general re-entrant lines are open (links to V-140).
- type: stability and instability examples
- used: reasoning about dispatch rules in wafer fabs
- mark: own
- source: prior

### R: Multi-agent path finding on a graph with n vertices and many robots: finding a plan with minimum makespan or minimum total moves is NP-hard (also on planar graphs and on trees with unbounded structure); pebble motion on trees has been classified; in well-connected grid-like environments random-instance solvers give constant-factor optimal time and distance in expectation, and pebble motion may need a cubic number of moves in the worst case.
- topic: ECON.operations.warehousing-and-fulfilment
- status: partial
- detail: Surynek 2010; Yu and LaValle 2013 (NP-hardness); Yu 2017 constant-factor results (arXiv 1706.07255); a 2026 paper settles pebble motion on trees (2603.23503). A solver for warehouse maps with proved bounded suboptimality and deadlock freedom for continuous lifelong operation is open.
- type: complexity and constant-factor results
- used: warehouse robot fleets use heuristics (prioritised planning, conflict-based search)
- mark: in source
- source: S4

### R: Feasibility of multi-agent path finding on a graph: a set of robots with distinct targets on a connected graph (at least two empty vertices on a cycle-containing biconnected graph) can always be routed to any target arrangement, with a polynomial-time test and a plan of at most cubic length; on a 2-connected graph one empty vertex suffices except for one exceptional graph.
- topic: ECON.operations.warehousing-and-fulfilment
- status: proven
- detail: Wilson 1974 (permutation group of the 15-puzzle on graphs); Kornhauser, Miller and Spirakis 1984 (cubic plan length, polynomial algorithm); Yu and Rus 2015 (polynomial feasibility variants). The cubic bound is tight in the worst case.
- type: completeness theorem with construction
- used: reasoning about warehouse layouts and shuttle systems
- mark: own
- source: prior

### R: Storage assignment and order batching in warehouses: for the problem of picking a set of items in a warehouse with parallel aisles, the shortest picker route is found in time linear in the number of aisles by dynamic programming (Ratliff-Rosenthal); order batching into trips of bounded capacity is NP-hard and has constant-factor approximations for fixed capacity only through the vehicle routing results.
- topic: ECON.operations.warehousing-and-fulfilment
- status: proven
- detail: Ratliff and Rosenthal 1983 (aisle dynamic program); Gademann and van de Velde 2005 (batching hardness). Written from memory.
- type: dynamic program for a layout; hardness for batching
- used: warehouse management software
- mark: own
- source: prior

### R: Uncapacitated facility location: the best polynomial algorithm has ratio 1.488 and no algorithm achieves a ratio below about 1.463 unless P equals NP; the 25-year gap between 1.463 and 1.488 is open.
- topic: ECON.operations.facility-location-and-network-design
- status: partial
- detail: Li 2013 (1.488, by randomised rounding with a perturbed greedy); Guha and Khuller 1999 (1.463 hardness); Byrka and Aardal (1.5).
- type: approximation with a small gap
- used: not used; local search and integer programming are used
- mark: in source
- source: S5

### R: k-median (open k facilities to minimise total service distance): a (2 plus epsilon)-approximation was reported in a 2025 preprint, improving 2.613; hardness of 1 plus 2 over e (about 1.73) has stood for over 20 years; the factor 2 had been a barrier for the Lagrangian multiplier preserving (LMP) framework; a 2022 paper gets an LMP ratio slightly below 2 for facility location by combining dual fitting with local search.
- topic: ECON.operations.facility-location-and-network-design
- status: partial
- detail: Cohen-Addad, Grandoni, Lee, Schwiegelshohn and Svensson (arXiv 2503.10972, March 2025, revised May 2026; abstract read; publication status not confirmed); LMP below 2: arXiv 2207.05150; Jain and Vazirani 2001; Byrka et al. 2017 (2.675 then 2.613). Hardness: Jain, Mahdian and Saberi.
- type: approximation with a gap
- used: not used; clustering heuristics
- mark: in source
- source: S5

### R: Network design with fixed costs: Steiner tree has a polynomial approximation of ratio about 1.39 (via a randomised rounding of a hypergraph relaxation), and survivable network design (any pair connected by k edge-disjoint paths) has a 2-approximation by iterative rounding; whether the true ratio for Steiner tree can reach 4/3 or the integrality gap of the directed component relaxation is below the known value is open.
- topic: ECON.operations.facility-location-and-network-design
- status: partial
- detail: Byrka, Grandoni, Rothvoss and Sanita 2010 (1.39); Jain 2001 (2-approximation); Goemans et al. (relaxation gap). Written from memory.
- type: approximation with rounding
- used: algorithm theory only
- mark: own
- source: prior

### R: Periodic timetabling: deciding whether a periodic event scheduling problem (timetable that repeats every period with minimum and maximum time differences) is feasible is NP-hard even for graphs of treewidth 2, and the maximisation of satisfied constraints is MAXSNP-hard (no polynomial approximation scheme unless P equals NP); the problem generalises graph colouring, but integer programming on a cycle basis solves real instances.
- topic: ECON.operations.rail-operations
- status: proven
- detail: Serafini and Ukovich 1989; Odijk 1996; Liebchen and Moehring; Lindner and Reisch 2022. The first optimised national timetable (Dutch railways) was solved heuristically and with integer programming; exact solutions for a national network with proof of optimality are not known.
- type: hardness and tractable special cases
- used: timetable design in Switzerland, the Netherlands, Germany
- mark: in source
- source: S6

### R: Delay propagation in a railway timetable can be analysed with max-plus linear algebra: for a periodic timetable with no overtaking the cycle time (the minimum period at which the timetable can run without growing delay) equals the maximum cycle mean of a precedence graph, computable in polynomial time, and a timetable is stable exactly when its cycle time is at most its period.
- topic: ECON.operations.rail-operations
- status: proven
- detail: Baccelli, Cohen, Olsder and Quadrat (max-plus theory); Goverde 2007 (railway timetable stability). Written from memory; the search found no max-plus content.
- type: exact criterion with algorithm
- used: Dutch and Belgian timetable stability tools
- mark: own
- source: prior

### R: Train routing and scheduling on a single track with meets and passes: finding conflict-free schedules with minimum weighted delay is NP-hard even on a single line with identical trains, and polynomial for special cases such as two train classes on a line with identical lengths; for a network, a branch-and-cut formulation with bounds is the exact method.
- topic: ECON.operations.rail-operations
- status: proven
- detail: Brannlund et al. 1998; Caprara, Fischetti and Toth 2002; Caprara et al. 2006 (timetabling hardness cited in search). Details of the polynomial special cases are from memory.
- type: hardness with tractable cases
- used: dispatching decision support
- mark: own
- source: prior

### R: Square-root staffing: for a service system of s servers with Poisson arrivals at rate lambda and service rate mu, the choice s = lambda over mu plus beta times the square root of lambda over mu makes the probability of waiting converge to a nonzero limit as the system grows (Halfin-Whitt regime), and the rule is optimal for linear staffing plus delay cost up to an additive constant; refinements correct by about two servers at small delay probabilities; arrival rates with extra variance require larger safety terms.
- topic: ECON.operations.queueing-and-service-operations
- status: proven
- detail: Halfin and Whitt 1981; Janssen, van Leeuwaarden and Zwart 2011 (refinement); Hong et al. (Taylor's law, 2023: over-dispersed arrivals need more staff). Whether a staffing rule with a proved error bound for time-varying arrival with uncertain rates exists is partly open.
- type: asymptotic design rule
- used: call-centre staffing
- mark: in source
- source: S7

### R: Dispatch to parallel servers: join-the-shortest-queue minimises the number of customers at all times for identical exponential servers (Winston 1977, Weber 1978) and is delay-optimal in the heavy-traffic limit for large systems; power of two choices (query two random servers and join the shorter queue) reduces the maximum queue length from logarithmic to doubly logarithmic in the number of servers.
- topic: ECON.operations.queueing-and-service-operations
- status: proven
- detail: Winston 1977; Weber 1978; Azar, Broder, Karlin and Upfal 1994 and Mitzenmacher 1996 (two choices); Eschenauer and others for heavy traffic. Optimal dispatch for non-exponential service and heterogeneous servers is open.
- type: optimal policy and light-communication surrogate
- used: load balancers in cloud services
- mark: own
- source: prior

### R: The c-mu rule: for a single server with several job classes, cost rate c_i per unit time and service rate mu_i, serving the class with the largest c_i times mu_i first (non-preemptively or preemptively) minimises the long-run holding cost; Klimov's model gives the optimal priority order (Gittins index) when jobs return to other classes after service; with many servers the rule is asymptotically optimal in heavy traffic.
- topic: ECON.operations.queueing-and-service-operations
- status: proven
- detail: Cox and Smith 1961 (c-mu); Klimov 1974 (feedback); Atar, Mandelbaum and Reiman 2004 (many servers). Overlaps RP-300 and RP-349 in part; the many-server heavy-traffic statement is the new element.
- type: optimal priority rule
- used: call-centre and hospital prioritisation
- mark: own
- source: prior

### R: Crew and shift scheduling: set-partitioning formulations solved by column generation give lower bounds that are very close to the integer optimum for airline crew pairing and public-transport duty scheduling, but no polynomial worst-case bound is known; the nurse and shift rostering problem is NP-hard even with a single skill, but polynomial when the demand pattern has the consecutive-ones property (network flow).
- topic: ECON.operations.workforce-scheduling
- status: partial
- detail: Barnhart et al. 1998 (branch-and-price for crew scheduling); Bartholdi, Orlin and Ratliff 1980 (cyclic staffing with consecutive ones is polynomial); Brucker, Qu and Burke 2011 (rostering survey). From memory.
- type: tractable special case with a tight relaxation
- used: airlines and rail operators
- mark: own
- source: prior

### R: Public transport line planning and network design: the line planning problem (choose lines and frequencies to meet passenger demand within a budget) is NP-hard, and for a path network or tree has polynomial algorithms; transfers in a periodic timetable are optimised in the integer-programming formulation of PESP with bound strengthened by cycle bases (see timetabling above).
- topic: ECON.operations.public-transport-planning
- status: partial
- detail: Schobel 2012 (survey); Goerigk et al. 2013 (line planning with transfers). Written from memory; statements about tree networks not verified.
- type: hardness with tractable special cases
- used: planning tools
- mark: own
- source: prior

### R: Dynamic dispatch of on-demand vehicles (ride hailing): the batched matching policy (match at fixed intervals using minimum-cost bipartite matching) has a competitive ratio of order one against the optimal offline matching under stochastic demand in simple models, and a best-possible greedy ratio of one half for adversarial arrivals (online bipartite matching, Karp-Vazirani-Vazirani); the true gain of batching versus greedy is a function of the window length with an optimal finite window.
- topic: ECON.operations.vehicle-routing
- status: partial
- detail: Karp, Vazirani and Vazirani 1990 (ranking algorithm 1 minus 1/e); Ozkan and Ward 2020 (batched matching in ride hailing); not checked against the search sources.
- type: competitive ratio
- used: dispatch design in ride hailing
- mark: own
- source: prior

## Link hints
- multi-agent path finding hardness with V-124: the results give hardness and special-case guarantees for robot teams and the open piece is deadlock-free bounded suboptimality.
- feasibility of multi-agent path finding with V-124: the cubic-length completeness theorem is the base of a proved completion time.
- multi-agent path finding with V-225: learning fleets that obey constraints need these deadlock-free routing results as the safe layer.
- re-entrant line stability with V-140: stability and instability examples are the starting point for a proved cycle time bound for semiconductor factories.
- job shop and parallel machine scheduling with V-093: certified optimality gaps need approximation and hardness results for scheduling with discrete decisions.
- job shop scheduling with V-064: scheduling jobs on a cluster with near-optimal utilisation uses the same theory (completion time rules, speed augmentation).
- dual balancing and capped base-stock results with V-093: gaps in the policy structure for plant-wide planning.
- periodic timetabling hardness with V-244 and V-271: signal timing and timetable theory share the cycle-basis integer-programming methods.
- max-plus stability criterion with V-271: stability of a periodic traffic-signal plan has the same linear criterion.
- facility location and network design approximations with V-305: choosing positions and power levels of road chargers is a facility-location problem with network constraints.
- capacitated routing approximation with V-124: team routing of simple robots with a completion time guarantee has this type of ratio.
- c-mu rule and join-shortest-queue with V-064: dispatch to cluster nodes and job priorities.
- square-root staffing with V-161: sizing flexible resources under uncertain demand follows the same safety-margin law.
- power of two choices with V-070: load balancing of communication and compute with light information.

## Impressions
Most transferable: (a) the many-agent path-finding completeness and hardness theorems, which look like a missing piece for robot-fleet guarantees; (b) the structure theorems for optimal policies (K-convexity, Clark-Scarf, c-mu rule), because they show when a simple rule is exactly optimal, which could be reused in energy storage and cluster scheduling; (c) the approximation gaps (job shop constant factor, facility location 1.463 to 1.488, capacitated routing) are precise statements that a prover could in principle settle, but most are long-standing and may be undone-work type problems rather than missing ideas. The practical weakness: much of the field's practice (local search, branch-and-price) has no guarantee and the theory lives on narrower models.

## Not covered
Four arXiv abstract pages were read in revision; no full paper was. Seven searches only. Not covered: airline revenue management and pricing theory (a separate topic), port and berth allocation, stochastic vehicle routing, robust optimisation for supply chains, game-theoretic supply contracts, stochastic programming bounds, dynamic pricing regret bounds, assortment optimisation, lot-sizing (Wagner-Whitin) results, cutting stock and bin-packing (held in the COMP.systems note), job rostering with fairness. Several details marked "own" or "from memory" (constants in job-shop and Steiner tree ratios) could be wrong.
