# COMP.systems: Operating systems, distributed systems and storage (result pass)

## Before reading
This subfield produces three kinds of result. (1) Impossibility results paired with matching protocols: what no protocol can do under failures and asynchrony, and the protocol that reaches the boundary (consensus, registers, quorums, clocks). (2) Guarantees for resource allocation: online and offline algorithms for scheduling, packing, caching, paging and memory allocation with proved ratios to the best possible. (3) Local-rule-to-global-property results: self-stabilisation, coordination-free (monotone) computation, replicated data types that merge without coordination, and routing/switching theory (throughput-optimal scheduling, oblivious routing, convergence of path-vector routing). Unaided I recalled the leaves below; most are old and clean but have not travelled into the engineered systems that still use heuristics (cluster schedulers, WAN traffic engineering, caches).

## Sources
- S1 | https://arxiv.org/abs/2505.03627 | read in full: no | search snippet: tight process-count bounds for two-step consensus (PODC 2025); also channel-failure quorum bounds (2505.02646) | new leaves: 2
- S2 | https://en.wikipedia.org/wiki/Bin_packing_problem | read in full: yes | table of online and offline bin-packing bounds | new leaves: 2
- S3 | https://en.wikipedia.org/wiki/Self-stabilization | read in full: yes | Dijkstra token ring, local checking, composition, superstabilisation | new leaves: 2
- Note: the web search budget ran out after one search and one CALM page returned 404, so fewer than the planned searches were done. Most leaves are own.

## Result leaves
### R: In an asynchronous system where even one process may crash, no deterministic protocol solves consensus (agreement, validity, termination) in all executions (Fischer, Lynch, Paterson); with partial synchrony or failure detectors it is solvable when fewer than half the processes fail.
- topic: ACM-distributed-concurrent-computing
- status: proven
- detail: FLP 1985; Dwork-Lynch-Stockmeyer 1988; Chandra-Toueg 1996 (weakest failure detector for consensus).
- type: impossibility with matching protocol
- used: Paxos, Raft, and all replicated databases are designed around it
- mark: own
- source: prior
### R: Tight process-count bounds for consensus that decides in two message delays (fast paths): the minimum number of processes needed as a function of failures tolerated, for arbitrary protocols.
- topic: INF-03
- status: proven
- detail: Ryabinin, Gotsman, Sutra, 2025, sharpening the Fast Paxos bound (Lamport 2006).
- type: tight bound
- used: informs fast-path design in geo-replicated stores
- mark: in source
- source: S1
### R: Quorum systems for atomic registers, snapshots and consensus under channel failures (not only process crashes): tight conditions on the generalised quorum structure.
- topic: INF-03
- status: proven
- detail: Naser-Pastoriza, Chockler, Gotsman, Ryabinin, 2025.
- type: tight bound
- used: not used outside the field
- mark: in source
- source: S1
### R: Byzantine agreement needs a quadratic number of messages in the worst case, for every non-trivial agreement problem (Dolev-Reischuk bound, extended to all validity properties).
- topic: INF-03
- status: proven
- detail: Dolev-Reischuk 1985; generalised 2023 (Civit et al.). Matching quadratic protocols exist; subquadratic is possible only with randomness or cryptography.
- type: lower bound
- used: sets cost expectations for blockchain-style agreement
- mark: own
- source: prior
### R: Consistency, availability and partition tolerance cannot all hold together (CAP, Gilbert-Lynch 2002), and the exact latency-versus-consistency tradeoff for replicated registers (every linearizable read or write pays at least about a network delay).
- topic: INF-03
- status: proven
- detail: Gilbert-Lynch 2002; Attiya-Welch 1994 latency bounds for linearizable objects.
- type: impossibility with matching protocol
- used: guides database design; the latency bound is little used quantitatively
- mark: own
- source: prior
### R: CALM theorem: a distributed program has a coordination-free, consistent implementation exactly when it is monotone (output only grows as input arrives); the logical-monotonicity characterisation for declarative programs.
- topic: INF-03
- status: proven
- detail: Hellerstein 2010 conjecture; Ameloot-Neven-Van den Bussche 2013 proof for relational transducers; extensions 2019-2023.
- type: characterisation of what needs coordination
- used: language design (Bloom), partially in CRDT practice
- mark: own
- source: prior
### R: Conflict-free replicated data types: any state-based type whose states form a join-semilattice with monotone updates converges without coordination; space-optimal designs (metadata bounds) for sets, counters and sequences.
- topic: INF-03
- status: partial
- detail: Shapiro et al. 2011; Burckhardt et al. 2014 metadata lower bounds; tight metadata for sequence CRDTs is open.
- type: local rule gives global convergence
- used: collaborative editors, some databases
- mark: own
- source: prior
### R: Erasure codes with optimal repair: regenerating codes reach the cut-set tradeoff between storage per node and repair bandwidth when a failed node is rebuilt from d surviving nodes; locally repairable codes have an optimal distance versus locality tradeoff.
- topic: ACM-information-storage-systems
- status: proven
- detail: Dimakis et al. 2010 (regenerating); Gopalan et al. 2012 (locality bound); Clay codes 2018 achieve the tradeoff at minimum sub-packetisation for one parameter point.
- type: tradeoff curve with matching codes
- used: Azure, Facebook, Ceph partly; full regenerating codes rarely
- mark: own
- source: prior
### R: Minimum sub-packetisation (stripe length) for codes with optimal repair bandwidth: exact lower bounds and constructions closing the gap.
- topic: ACM-information-storage-systems
- status: partial
- detail: Tamo-Wang-Bruck 2013; Goparaju-Tamo-Calderbank 2014; Balaji-Kumar bounds. Gap between bounds and known codes remains for many parameter sets.
- type: open gap
- used: not used outside the field
- mark: own
- source: prior
### R: Online bin packing: Harmonic++ has asymptotic ratio at most 1.58889, and no online algorithm beats 1.54037.
- topic: IND-15
- status: partial
- detail: Seiden 2002 upper; Balogh, Békési, Galambos 2012 lower. Gap of about 0.05 is open.
- type: bounds with a gap
- used: heuristics (First-Fit, Best-Fit) used in practice; sharper algorithms are not
- mark: in source
- source: S2
### R: Offline bin packing: First-Fit-Decreasing uses at most 11/9 of optimal plus 6/9 bins, and a randomised algorithm uses optimal plus O(log optimal) bins; whether optimal plus a constant is achievable is open.
- topic: IND-15
- status: partial
- detail: Dósa 2007; Hoberg-Rothvoss 2017.
- type: near-matching bounds
- used: VM and container consolidation uses First-Fit variants
- mark: in source
- source: S2
### R: Vector bin packing (multiple resources per job, as in cluster scheduling): the best approximation ratio is about ln d plus a constant for d resource dimensions, and no better than a polynomial-in-d bound holds for arbitrary online sequences.
- topic: COMP.systems.virtualisation-and-cloud-resource-manage
- status: partial
- detail: Bansal-Caprara-Sviridenko 2009 offline; online bounds Azar et al. 2013. Tight constants and results for real (correlated) demands are open.
- type: approximation guarantee
- used: cluster schedulers use dominant-resource heuristics without these guarantees
- mark: own
- source: prior
### R: Shortest remaining processing time first minimises mean response time on one machine when job sizes are known; with unknown sizes the Gittins index policy is optimal in the M/G/1 queue; on many machines, SRPT is O(log of size ratio)-competitive and this is tight for deterministic algorithms.
- topic: COMP.systems.virtualisation-and-cloud-resource-manage
- status: proven
- detail: Schrage 1968; Aalto-Ayesta and Scully-Harchol-Balter 2018 (Gittins); Leonardi-Raz 2007 (multiple machines).
- type: optimal policy
- used: partially (SRPT variants in web servers); Gittins rarely
- mark: own
- source: prior
### R: Competitive-ratio bounds for paging: least-recently-used is k-competitive, no deterministic algorithm beats k, and randomised marking gets H_k (about ln k), also tight.
- topic: INF-12
- status: proven
- detail: Sleator-Tarjan 1985; Fiat et al. 1991; McGeoch-Sleator 1991.
- type: tight competitive bound
- used: all caches use LRU-like rules; the guarantees are worst case and not predictive on real traffic
- mark: own
- source: prior
### R: Caching with predictions: algorithms that are near-optimal when a machine-learned predictor is accurate and degrade to the classical worst-case bound when it is not (consistency and robustness).
- topic: INF-12
- status: partial
- detail: Lykouris-Vassilvitskii 2018; Rohatgi 2020; Wei 2020. Matching bounds known for paging; richer cost models open.
- type: learning-augmented guarantee
- used: not used outside the field
- mark: own
- source: prior
### R: Memory allocation fragmentation: any allocator can be forced to use a factor of about log of the largest-to-smallest block size more memory than needed (Robson), and compacting allocators can limit this with a bounded amount of copying.
- topic: INF-07
- status: proven
- detail: Robson 1971/1974; Bendersky-Petrank 2011 for compaction budgets.
- type: tight bound
- used: real allocators are designed around it informally
- mark: own
- source: prior
### R: Real-time garbage collection: with bounded allocation rate, collectors exist with proved pause-time and space overhead bounds (Metronome, Schism), but a bound that is both small and holds on weak memory hardware is not proven in a machine-checked form.
- topic: INF-18
- status: partial
- detail: Bacon-Cheng-Rajan 2003; Pizlo et al. 2010.
- type: bounded pause guarantee
- used: Java real-time systems
- mark: own
- source: prior
### R: Wait-free and lock-free objects: the consensus-number hierarchy (registers have number 1, compare-and-swap is universal) and universal constructions of any object from compare-and-swap; the lower bound that wait-free implementations need linear time or steps in contention.
- topic: INF-14
- status: proven
- detail: Herlihy 1991; Fich-Hendler-Shavit 2005 (cost of memory fences); Attiya et al. 2011 (laws of order).
- type: hierarchy and universality
- used: concurrent libraries
- mark: own
- source: prior
### R: Linearizability, sequential consistency and release-acquire memory models: decidability and verifiability results for concurrent programs on weak memory (model checking is undecidable for some models, decidable for others).
- topic: INF-14
- status: partial
- detail: Alglave, Maranget; Abdulla et al. 2017; Lahav-Vafeiadis. Practical full verification of lock-free structures on weak memory remains labour intensive.
- type: decidability map
- used: C++ and Linux memory-model definitions
- mark: own
- source: prior
### R: Self-stabilising token circulation and mutual exclusion: from any state, a ring of processes converges to exactly one token, with K at least n states per process (Dijkstra); time-adaptive and local-checking transformers make any protocol self-stabilising at constant overhead per link for fault-free runs.
- topic: ACM-dependable-fault-tolerant
- status: proven
- detail: Dijkstra 1974; Awerbuch-Patt-Shamir-Varghese 1991; Afek-Kutten-Yung 1997.
- type: local rule gives global property
- used: rarely (network protocols have ad-hoc recovery)
- mark: in source
- source: S3
### R: Self-stabilising spanning trees, leader election and clock synchronisation: lower bounds on memory per node (logarithmic) and on stabilisation time, with matching algorithms; Byzantine-tolerant clock synchronisation in constant memory.
- topic: ACM-dependable-fault-tolerant
- status: partial
- detail: Dolev 2000 textbook; Lenzen-Rybicki 2019 (self-stabilising Byzantine pulse sync); Blin-Tixeuil et al. on memory bounds.
- type: tight bounds
- used: hardware clock distribution research; little use in industry
- mark: own
- source: prior
### R: Clock synchronisation: any algorithm leaves a skew of about log n times the uncertainty between neighbours in a network, and gradient algorithms achieve it.
- topic: ACM-dependable-fault-tolerant
- status: proven
- detail: Fan-Lynch 2004 lower bound; Lenzen-Locher-Wattenhofer 2010 upper bound.
- type: tight bound
- used: not used outside the field
- mark: own
- source: prior
### R: Maximum-weight scheduling in an input-queued switch is throughput-optimal (stable for any admissible traffic), and simple parallel schemes (iSLIP, randomised matching) with a small speedup also give stability or bounded delay.
- topic: ACM-parallel-computing
- status: proven
- detail: Tassiulas-Ephremides 1992; McKeown et al. 1999; Dai-Prabhakar 2000 (maximal matching with speedup 2).
- type: optimal scheduling policy
- used: backpressure ideas in switches; maximum-weight not built
- mark: own
- source: prior
### R: Oblivious routing in networks: for any graph there is a fixed routing scheme (independent of demand) with congestion within O(log n) of optimal, and this is tight on some graphs; for hypercubes and meshes, Valiant's random-intermediate-node scheme achieves near-optimal permutation routing.
- topic: ACM-parallel-computing
- status: proven
- detail: Valiant 1981; Räcke 2008 (tree-based, log n); Harrelson et al. 2003 lower bounds.
- type: demand-oblivious guarantee
- used: Valiant load balancing in some data centres; Räcke trees not used
- mark: own
- source: prior
### R: Path-vector routing (as in the Internet's border gateway protocol): convergence is guaranteed when route preferences have no dispute wheel; deciding convergence for general policies is hard; algebraic (semiring) conditions give safe policy composition.
- topic: ACM-dependable-fault-tolerant
- status: partial
- detail: Griffin-Shepherd-Wilfong 2002; Sobrinho 2005 (algebra); Feamster et al. 2005. No scalable verifier for real multi-vendor policy sets.
- type: local rule gives convergence
- used: guidelines for network operators (Gao-Rexford rules)
- mark: own
- source: prior
### R: Congestion control: the additive-increase multiplicative-decrease rule converges to a fair, efficient allocation (Chiu-Jain); network utility maximisation shows TCP-like rules solve a fairness optimisation, and delay-based and BBR-like rules have proved stability only in restricted settings.
- topic: ACM-dependable-fault-tolerant
- status: partial
- detail: Chiu-Jain 1989; Kelly et al. 1998; Low 2003. Global stability proofs for deployed rules with delays are largely open.
- type: local rule gives global fairness
- used: TCP, with proofs only for simplified models
- mark: own
- source: prior
### R: Multi-resource fair sharing: dominant resource fairness is strategy-proof, envy-free and Pareto optimal for multi-resource demands, and extensions (with weights, dynamics) have axiomatic characterisations.
- topic: COMP.systems.virtualisation-and-cloud-resource-manage
- status: proven
- detail: Ghodsi et al. 2011; Parkes-Procaccia-Shah 2015.
- type: mechanism with proved properties
- used: Mesos, YARN, Kubernetes variants
- mark: own
- source: prior
### R: Distributed load balancing: the power of two random choices cuts the maximum load from log n over log log n to log log n over log 2; matching bounds for the heavily loaded case and for stale information.
- topic: COMP.systems.virtualisation-and-cloud-resource-manage
- status: proven
- detail: Azar-Broder-Karlin-Upfal 1994; Mitzenmacher 2001; Berenbrink et al. 2006 (heavily loaded).
- type: simple rule with strong guarantee
- used: load balancers widely
- mark: own
- source: prior
### R: Verified operating-system kernel functional correctness: a microkernel proved to implement its specification down to machine code, and recent work on proofs for time-protection against interference.
- topic: COMP.systems.operating-system-kernels
- status: proven
- detail: Klein et al. seL4 2009; Sewell et al. 2013 binary; extending to multicore, large features remains open.
- type: verified artefact
- used: seL4 in defence and automotive
- mark: own
- source: prior
### R: Whether a geo-replicated transaction protocol can reach strict serializability with latency of one wide-area round trip for all conflict patterns and fault tolerance of a minority of sites.
- topic: INF-02
- status: open
- detail: Known protocols (Spanner, Calvin, TAPIR, Janus) reach it for restricted workloads; general lower-bound versus protocol gap is not closed.
- type: open gap
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- Two-step consensus bounds with V-062: fast-path bounds say what latency a strongly consistent geo-replicated store can reach.
- Latency lower bounds for linearizable objects with V-062: shows the floor on cross-continent strong consistency.
- Self-stabilising token ring and local checking with V-072: recovery from arbitrary corrupted state without operator action.
- Vector bin packing with V-064: cluster scheduling with proved utilisation.
- Gittins index and SRPT with V-064: scheduling with unknown job sizes.
- Caching with predictions with V-068: policy with proved worst-case floor on real request streams.
- Regenerating and locally repairable codes with V-067: repair-bandwidth tradeoff curve is the exact target.
- Robson bound and compaction budgets with V-065: fragmentation bound for allocators.
- Consensus-number hierarchy and weak-memory decidability with V-066: lock-free structures proved correct.
- verified microkernel with V-061: seL4 as the starting point for a Linux-compatible verified kernel.
- No-dispute-wheel routing convergence with V-240: policy with provably no oscillation.
- Path-vector algebra with V-237: checking a configuration change before it goes live.
- Oblivious routing with V-244: demand-independent routing for satellite constellations.
- Maximum-weight switch scheduling with V-243: scheduling for optical packet switching.
- Network utility maximisation with V-241: multipath transport with fairness proofs.
- Dominant resource fairness and two random choices with V-070: placement for AI training clusters (only loosely).
- CALM theorem with V-062: which parts of a storage system can skip coordination.
- Clock synchronisation bounds with V-141: skew bounds for on-chip clock distribution.

## Impressions
Most transferable: the competitive-ratio and tight-bound toolkit (online scheduling, packing, paging), which no production scheduler uses as a guarantee; the CALM characterisation and CRDT convergence as a tool for deciding where coordination is needed; and the no-dispute-wheel and algebraic routing conditions, which apply to any distributed policy composition (grid devices, satellite networks). Self-stabilisation is a rarely used proven source of recovery guarantees for cyber-physical and datacentre control.

## Not covered
Cryptographic and Byzantine-with-signatures protocols (excluded), blockchains, transactional memory theory, parallel algorithm cost models (work-span), real-time scheduling theory (rate-monotonic, mixed-criticality), queueing network product forms, distributed graph algorithms (LOCAL model), and energy-efficient computing theory.
