# COMP.networks: Networking (result pass)

## Before reading
Network theory produces results of these kinds. (1) Convergence and safety theorems for distributed routing: when a protocol run independently at every router settles on one answer. (2) Capacity and stability theorems for scheduling and congestion control: the set of demands a network can serve, and a policy that serves all of them (Max-Weight, utility maximisation). (3) Topology theorems for data-centre and optical networks: bounds on throughput per cost, and designs reaching them (Clos networks, expanders, rotating optical schedules). (4) Impossibility results: no end-to-end rule can avoid starvation, bound delay and bound throughput ratios at once under jitter. (5) Verification results: complexity and algorithms for checking forwarding rules and configurations. (6) Routing in time-varying graphs (satellites, space). Leaves already in the tree and not repeated: RP-051 (oblivious routing), RP-052 (dispute wheels and path-vector convergence), RP-053 (additive-increase multiplicative-decrease and utility maximisation), RP-048, RP-250, R3-NRT-104, R3-NRT-051, R2-NET-012, R2-DAT-110, D-E2, D-E3, RP-300, RP-350.

## Sources
- S1 | search result summary on dispute wheels, stable paths, Gao-Rexford (Griffin, Shepherd and Wilfong 2002; Infocom 2009 and Princeton technical reports) | read in full: no | no dispute wheel implies unique solution and convergence; deciding solvability is NP-complete; condition is sufficient, not necessary | new leaves: 2
- S2 | search result summary on starvation in congestion control (Arun, Alizadeh and Balakrishnan, SIGCOMM 2022; FRCC, NSDI 2026; 2510.22773) | read in full: no | delay-bounding algorithms can starve flows under jitter; the formal trade-off; a design claimed provably fair | new leaves: 2
- S3 | search result summary on expander data-centre topologies (Yu and Govindan, SIGCOMM 2021; Singla et al.; Xpander) | read in full: no | full-bisection expanders may lack full throughput; beyond a size none exists | new leaves: 1
- S4 | search summary plus abstract pages https://arxiv.org/abs/2111.08780 (Amir, Wilson, Shrivastav, Weatherspoon, Kleinberg, Agarwal) and https://arxiv.org/abs/2405.20869 (Addanki, Avin, Schmid) | read in full: abstracts yes, papers no | for every constant throughput the minimum latency of an oblivious reconfigurable network is characterised up to a constant factor, with a scalloped trade-off curve; Valiant load balancing is the most efficient oblivious scheme (LP duality); demand-aware networks give at least 16 percent more throughput for uniform-residual demand | new leaves: 2
- S5 | search summary plus abstract page https://arxiv.org/abs/1909.09923 (Backpressure Flow Control, Goyal et al.; a congestion control architecture with bounded switch state, implemented on Tofino2; its deadlock-freedom argument was only seen in a search summary) | read in full: abstract yes, papers no | cyclic buffer dependency analysis; three lossless queues for a 2000-switch Jellyfish; optimal for Clos | new leaves: 1
- S6 | search result summary on network verification (header space analysis, VeriFlow, NetPlumber, Minesweeper) | read in full: no | no complexity bounds found | new leaves: 1
- S7 | search result summary on Max-Weight backpressure (Tassiulas and Ephremides; 2504.21721) | read in full: no | throughput optimal scheduling for any constrained queueing system | new leaves: 1
- S8 | search summary plus abstract page https://arxiv.org/abs/2410.15546 (Alhajj and Corlay: contact graph routing relies on simplified volume models and reactive capacity management; the paper adds contact splitting and pruning) | read in full: abstract yes, paper no | contact graph routing optimal among valid solutions after fixes; hop-optimal routes in Walker constellations; no coverage theorem found | new leaves: 2
- Note: arXiv was first blocked; the first draft came from eight searches (summaries). In revision, four arXiv abstract pages were read via curl; no full paper was read. Leaves marked "own" come from memory and were not checked.

## Result leaves
### R: Stable paths problem: a routing instance (each router ranks its allowed paths to a destination) with no dispute wheel (a cycle of routers each preferring a path through the next over its own best path) has exactly one stable solution, and the simple path-vector protocol converges to it under every message timing; having a dispute wheel does not imply divergence, so the condition is sufficient but not necessary.
- topic: COMP.networks.internet-routing-and-measurement
- status: proven
- detail: Griffin, Shepherd and Wilfong 2002. Deciding whether an instance has any stable solution is NP-complete. The gap between sufficient and necessary conditions is recorded as open in the 2009 literature.
- type: local-rule-to-global-property theorem
- used: reasoning behind the Gao-Rexford guidelines; not used for configuration checking
- mark: in source
- source: S1

### R: The Gao-Rexford conditions (customers preferred over peers over providers; routes learned from providers or peers exported only to customers; the customer-provider graph has no cycle) imply no dispute wheel, hence guaranteed convergence of Internet routing, even under link failures.
- topic: COMP.networks.internet-routing-and-measurement
- status: proven
- detail: Gao and Rexford 2001; written in the dispute wheel framework by Griffin et al. Real policies violate the conditions in places, which is why unsafe configurations occur.
- type: design rule that guarantees a global property
- used: informal policy practice of network operators
- mark: in source
- source: S1

### R: Algebraic routing (Sobrinho 2005; metarouting by Griffin and Sobrinho): a path-ranking algebra that is strictly monotone (extending a path always makes it strictly worse) guarantees convergence of path-vector routing to a globally consistent optimum; a monotone but not strictly monotone algebra converges to a local optimum with a possibly unintended result. Compositions of algebras (lexicographic products) preserve monotonicity under stated conditions, giving a checkable recipe for building policies.
- topic: COMP.networks.internet-routing-and-measurement
- status: proven
- detail: Sobrinho 2005 (algebraic routing); Griffin and Sobrinho 2005 (metarouting language). Requires every router to use the same algebra.
- type: compositional design rule with convergence theorem
- used: not used outside the field
- mark: own
- source: S1

### R: Every congestion control algorithm that keeps the queueing delay inside a small range at equilibrium, in a network where non-congestion delay (jitter) can exceed that range, can starve some flow: no end-to-end rule can at once avoid starvation, bound the ratio of throughputs, and keep delay bounded. The theorem is checked against BBR, Copa, Vegas, FAST and PCC Vivace.
- topic: COMP.networks.internet-routing-and-measurement
- status: proven
- detail: Arun, Alizadeh and Balakrishnan, SIGCOMM 2022 (starvation theorem, with experiments). The assumed network model (a jitter box) is the contested part.
- type: impossibility (three-way trade-off)
- used: shapes new congestion control design
- mark: in source
- source: S2

### R: A congestion control rule with a proof of fairness and robustness to jitter: FRCC argues that starvation arises because fair rates are encoded in congestion signals, so noise corrupts coordination, and gives a design whose measured behaviour matches the theoretical bounds.
- topic: COMP.networks.internet-routing-and-measurement
- status: partial
- detail: Agarwal and co-authors, NSDI 2026 (summary only; theorem statement not read). Relation to the starvation theorem is as a workaround that gives up one of the three properties.
- type: construction with proved bound
- used: not yet deployed
- mark: in source
- source: S2

### R: Network utility maximisation with fluid models: for any concave utility, a price-based distributed rate control (dual decomposition) converges to the globally optimal allocation under a static demand model; for queueing at the packet level, Max-Weight style rules stabilise whenever stability is possible.
- topic: COMP.networks.internet-routing-and-measurement
- status: proven
- detail: Kelly, Maulloo and Tan 1998; Low and Lapsley 1999; Srikant and Ying. Static model; dynamic arrivals and multipath fairness with the TCP congestion window variation are partial.
- type: decomposition with convergence proof
- used: justification of TCP-like rules
- mark: own
- source: prior

### R: Max-Weight scheduling (choose the set of simultaneously served links maximising the sum of queue length times rate) is throughput-optimal: it keeps all queues stable for every arrival rate vector strictly inside the capacity region of any network with constrained simultaneous service, including wireless networks with interference; delay at light load can be poor, and the policy needs a global maximisation each step.
- topic: COMP.networks.wireless-and-mobile-networking
- status: proven
- detail: Tassiulas and Ephremides 1992; delay refinements (Ji, Joo, Shroff). Distributed versions with a constant fraction of capacity (greedy maximal matching) are known; full distributed optimality with low complexity is open.
- type: stability theorem
- used: basis of cellular and switch schedulers; also quantum switches (see PHYS.quantum.result.md)
- mark: in source
- source: S7

### R: Wireless interference networks: for the K-user interference channel with time-varying coefficients, interference alignment achieves K over 2 degrees of freedom (sum rate growing with K log SNR over 2), a result that shows interference does not shrink the per-user share to zero as users are added.
- topic: COMP.networks.wireless-and-mobile-networking
- status: proven
- detail: Cadambe and Jafar 2008. Needs very long coding blocks and exact channel knowledge, so practical use is limited.
- type: capacity scaling with a construction
- used: not used in deployed networks
- mark: own
- source: prior

### R: Scaling laws of wireless networks: with n nodes randomly placed and random source-destination pairs, the per-node throughput of multi-hop routing is of order one over the square root of n log n (Gupta-Kumar), and with node mobility or cooperative transmission can be held constant at the price of delay or of coordination (Grossglauser-Tse; Ozgur, Leveque and Tse).
- topic: COMP.networks.wireless-and-mobile-networking
- status: proven
- detail: Gupta and Kumar 2000; Grossglauser and Tse 2002; Ozgur, Leveque and Tse 2007.
- type: scaling law with matching construction
- used: planning of mesh networks
- mark: own
- source: prior

### R: Cell-free massive multiple-input multiple-output: with many distributed antennas serving all users jointly, uplink and downlink rates with simple linear processing are given by closed-form expressions, and a max-min fair power control problem is a quasi-concave program solvable by a bisection of convex programs; the whole-system processing and fronthaul cost per user does not scale with the number of users if serving sets are limited to nearby antennas.
- topic: COMP.networks.wireless-and-mobile-networking
- status: partial
- detail: Ngo, Ashikhmin, Yang, Larsson and Marzetta 2017 (rate analysis and power control); scalable versions by Bjornson and Sanguinetti 2020. The scalability claim rests on analysis with simplifying channel assumptions, not on a theorem for arbitrary channels.
- type: closed-form rates and tractable power control
- used: prototypes and standardisation studies
- mark: own
- source: prior

### R: Clos networks: a three-stage network with m middle switches is rearrangeably non-blocking (any permutation of inputs to outputs can be routed, with rerouting of existing calls) when m is at least n, and strictly non-blocking (a new call can always be added without disturbing others) when m is at least 2n minus 1.
- topic: COMP.networks.data-centre-networks
- status: proven
- detail: Clos 1953; Benes 1962; the fat-tree data-centre network is the folded form. Rearrangeable routing needs an edge-colouring of a bipartite graph, solved in polynomial time.
- type: topology with non-blocking guarantee
- used: all large data centre fabrics
- mark: own
- source: prior

### R: Expander-based data-centre topologies (Jellyfish, Xpander, FatClique): a full-bisection-bandwidth expander does not necessarily have full throughput for all traffic matrices, and beyond a certain network size no expander has full throughput; Clos-type designs can have full throughput. Random regular graphs nevertheless come within a constant factor of the throughput upper bound for uniform traffic.
- topic: COMP.networks.data-centre-networks
- status: proven
- detail: Yu and Govindan, SIGCOMM 2021 (upper bound and size threshold); Singla, Hong, Popa and Godfrey 2012 and Kassing et al. on random-graph performance. The size threshold depends on the switch radix; the exact tight throughput of the best topology for the worst traffic matrix is open.
- type: bound on achievable throughput of a topology family
- used: topology decisions by cloud builders
- mark: in source
- source: S3

### R: Oblivious reconfigurable networks (rotating optical switches whose schedule does not depend on demand): the minimum worst-case latency for a guaranteed throughput is determined up to a constant factor for d-regular reconfigurable networks, and Valiant load balancing (route through a random intermediate node) is the most efficient oblivious routing scheme on an optimally designed rotating network; the trade-off curve is scalloped (load balancing is harder when the average path length is not an integer); the designs Shoal, Sirius and RotorNet reach throughput one half with latency growing linearly in the number of nodes, and a tunable family (Shale) is Pareto optimal (those last three claims from search summaries).
- topic: COMP.networks.data-centre-networks
- status: proven
- detail: Amir, Wilson, Shrivastav, Weatherspoon, Kleinberg and Agarwal (arXiv 2111.08780, abstract read); Shale. Exact optimum for demand-aware designs open.
- type: tight tradeoff with constructions
- used: designs for optical data-centre switching (prototype)
- mark: in source
- source: S4

### R: For uniform-residual demand matrices (typical of machine learning and collective communication), demand-aware reconfigurable networks can provide at least 16 percent higher throughput than any demand-oblivious reconfigurable network; periodic fixed-duration reconfigurations are suggested as a way to get the gain with oblivious-style simplicity. The authors state several open questions; the exact optimum is open.
- topic: COMP.networks.data-centre-networks
- status: partial
- detail: Addanki, Avin and Schmid 2024 (arXiv 2405.20869, abstract read). A search summary also said a worst-case figure of two thirds; the abstract does not state it, so treat that as unverified.
- type: bound with gap
- used: not used outside the field
- mark: in source
- source: S4

### R: Priority-based flow control (the mechanism of lossless Ethernet) deadlocks only if a cyclic buffer dependency exists among the lossless queues; given an operator-supplied list of paths that must be lossless, a tagging of packets by switch-local rules removes every cyclic buffer dependency along those paths, using three lossless queues even for a 2000-switch Jellyfish and the optimal number for Clos networks. Cyclic buffer dependency is necessary but not sufficient for deadlock.
- topic: COMP.networks.data-centre-networks
- status: proven
- detail: Tagger (Hu, Guo, Huang, Chen et al., CoNEXT 2017; ToN 2019); Microsoft HotNets 2016 on why deadlocks form. A rule that handles failures and rerouting (unplanned paths) without extra queues is open.
- type: local rule guaranteeing a global property
- used: deployed in production data centres
- mark: in source
- source: S5

### R: Optimal collective communication: for allreduce of n bytes among p nodes with bandwidth b per link, the lower bound is about 2 times (p minus 1) over p times n over b, reached by ring and recursive halving-doubling schedules on fully connected or ring topologies; for arbitrary topologies the best schedule is a hard synthesis problem and tight bounds are known only for special topologies (torus, tree, hypercube).
- topic: COMP.networks.data-centre-networks
- status: partial
- detail: Patarasuk and Yuan 2009 (bandwidth-optimal allreduce); Thakur, Rabenseifner and Gropp 2005; Blink and TACCL show synthesised schedules without proved optimality. See R3-SYS-077 in the tree for the open synthesis question.
- type: matching bounds for special topologies
- used: GPU training libraries
- mark: own
- source: prior

### R: Data-plane verification: whether any packet header reaches a destination, or loops, through a network of forwarding rules with wildcards, is decidable in polynomial time in the size of the rules for stateless forwarding (header space analysis, Veriflow, NetPlumber, Datalog-based checks), and incremental versions check an update in time proportional to the affected equivalence classes; verification with stateful middleboxes is PSPACE-hard or undecidable in general.
- topic: COMP.networks.network-verification
- status: proven
- detail: Kazemian, Varghese and McKeown 2012; Khurshid et al. 2013; Kazemian et al. 2013; Lopes et al. 2015 (Datalog); Panda et al. 2017 (stateful middlebox verification). I did not verify the exact hardness class for stateful verification.
- type: decidability and algorithm
- used: production verification tools
- mark: own
- source: S6

### R: Control-plane verification: the set of converged data planes that a set of BGP router configurations can produce can be checked by encoding the routing protocol and policies as constraints solved by a solver (Minesweeper); whether the configuration meets a property for all possible environments (neighbour announcements, failures up to k) is handled, but for all k-failure scenarios cost grows exponentially in k in the worst case.
- topic: COMP.networks.network-verification
- status: partial
- detail: Beckett, Gupta, Mahajan and Walker 2017 (Minesweeper); Batfish, ARC, Tiramisu, Plankton for specific problems. A verifier with a proved polynomial bound for all-k-failures on the policy classes that operators use is open; a verification of a performance property (latency, load) rather than reachability is also open (see V-238).
- type: verification algorithm with limits
- used: Batfish and cloud provider verification services
- mark: own
- source: S6

### R: Fast reroute with local rules: for any k-edge-connected graph there is a static forwarding table (matching only the incoming link and the set of failed adjacent links) delivering packets despite any k minus 1 failures only for some graph classes; in general, perfect resilience (delivery whenever the destination remains connected) is impossible, and the topologies with perfect resilience are characterised in terms of excluded minors.
- topic: COMP.networks.network-verification
- status: partial
- detail: Feigenbaum et al. 2012 (impossibility); Foerster, Schmid et al. 2019 to 2021 (outerplanar graphs, minors). Deeper bounds depend on header modification; compare R3-NRT-104 already in the tree.
- type: impossibility and construction
- used: fast failover in router software
- mark: own
- source: prior

### R: Contact graph routing in delay-tolerant networks: a network whose links appear in known time windows can be modelled as a time-expanded graph in which shortest-path algorithms give the earliest-delivery route; after correcting for volume limits (contact splitting and pruning), the output is optimal among valid solutions; the multi-commodity problem with storage and link capacity limits is a quickest transshipment problem.
- topic: COMP.networks.satellite-and-space-networking
- status: proven
- detail: Hay and Giaccone 2009 (time-expanded model); Jain, Fall and Patra 2004; arXiv 2410.15546 (capacity and buffer constrained improvement).
- type: optimal routing algorithm for scheduled contacts
- used: NASA contact graph routing; ESA studies
- mark: in source
- source: S8

### R: Routing in a Walker-delta constellation with inter-satellite links: because the geometry repeats, routes with the minimum number of hops can be computed on demand from the satellite positions alone, and one heuristic is provably hop-optimal in the base case of the parameters; latency-optimal routing under dynamic link outages with a proved stability property is not known.
- topic: COMP.networks.satellite-and-space-networking
- status: partial
- detail: Distributed on-demand routing for Starlink-like constellations (arXiv 2208.02128). The search found no coverage theorem for general Walker constellations beyond closed-form results by Walker and by Ballard (from memory) and a stochastic-geometry coverage probability formula (2004.13378).
- type: routing with structure-based guarantee
- used: simulation and design studies
- mark: in source
- source: S8

### R: Coverage of the Earth by a constellation: the minimum number of satellites needed to cover the globe with continuous single, double or triple coverage at a given elevation angle is known for circular orbits only from computed optimal constellations and a few analytical results (Walker's patterns, streets of coverage by Luders and Rider); a general closed-form lower bound that is tight is open.
- topic: COMP.networks.satellite-and-space-networking
- status: open
- detail: Luders 1961; Rider 1986 (streets of coverage); Ballard 1980 (rosette constellations); Walker 1970s to 1980s. Written from memory; I did not verify the tightness of the known lower bounds.
- type: covering problem on the sphere with orbits
- used: constellation design
- mark: own
- source: prior

## Link hints
- dispute wheel and Gao-Rexford results with V-240: the safety theorems are the base of "routing policy that settles on the intended outcome"; the gap between sufficient and necessary conditions is the open piece.
- algebraic routing with V-240: a compositional design rule with convergence proof for policy construction.
- starvation theorem with V-241: multipath rate rules are subject to the same three-way trade-off.
- starvation theorem and FRCC with V-241 and V-70: fair-by-construction rate rules would apply to AI training traffic.
- Tagger deadlock freedom with V-242: gives the cyclic-dependency condition and a three-queue construction; the open piece is failures and rerouting.
- oblivious reconfigurable networks with V-334 and V-243: the latency-throughput bound is the theory behind nanosecond optical switch fabrics scheduled to avoid congestion.
- Clos non-blocking theorem with V-334: the optical analogue needs non-blocking schedule conditions.
- expander throughput bound with V-70: topologies for AI clusters are chosen by exactly this throughput bound.
- collective communication bounds with V-070: the lower bounds say when a schedule is already optimal.
- Max-Weight stability with V-103: throughput-optimal scheduling and its constant-fraction distributed variants are the target for dense network power control.
- cell-free rates with V-102: closed-form rates and a tractable power control problem are the base for scalable cell-free networks.
- interference alignment with V-107: bounds on shared spectrum among constellations come from the degrees-of-freedom framework.
- control-plane verification with V-237: the encoding and the failure-count limit describe what a pre-deployment checker can prove today.
- data-plane verification complexity with V-238: stateless reachability is polynomial but latency and congestion for all demands are not covered.
- contact graph routing with V-246: time-expanded optimal routing is the base of Moon and deep-space delivery with guarantees.
- Walker-constellation routing with V-244: hop-optimal routing results exist but not a stable low-latency scheme under link outages.
- fast reroute with minors with V-237: impossibility results bound what automatic repair can promise.

## Impressions
Most transferable: (a) the pattern "local rule guarantees global property" (dispute-wheel-free policies, Gao-Rexford, Tagger tagging, non-blocking Clos) is the same kind as in other fields and may feed multi-vendor design rules; (b) capacity-region and Max-Weight theory is general queueing theory that travels (quantum switches, warehouse robots, grid devices); (c) the latency-throughput bound for rotating optical networks is one of the few tight, recent, constructive results here and sits next to an unresolved gap (demand-aware two thirds). The starvation theorem is an impossibility whose workaround (FRCC) may be machine-checkable.

## Not covered
Four arXiv abstract pages were read in revision; no full paper was. Not covered: error-correcting codes for networks (network coding and its capacity theorem, which is covered in an information-theory note, not here), network calculus (worst-case delay bounds), TCP throughput formulas, DNS and content-delivery caching bounds (competitive ratios for caching), 5G scheduling heuristics, mobile-network handover theory, video streaming adaptive bitrate control (a topic in the subfield tree), wireless MAC protocols (slotted ALOHA stability, capture), Software-defined networking consistency (consistent updates, per-packet consistency).
