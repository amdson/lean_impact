# COMP.systems.computer-architecture-and-memory-hierarc: Computer architecture and memory hierarchies (result pass)

## Before reading
Theory about processors and memory hierarchies has a few recurring shapes. (1) Algorithms analysed in an idealised memory (external-memory and cache-oblivious models) with matching lower bounds: they say how many block transfers a computation must cost. (2) Replacement, prefetching and partitioning policies with competitive ratios or optimality proofs. (3) Specifications of what a multiprocessor memory may do (memory consistency models), with equivalence theorems between operational and axiomatic definitions and open problems about what a compiler or an architecture may reorder. (4) Correctness conditions and lower bounds for persistent (non-volatile) memory: how many flush and fence instructions an update must pay. (5) Predictability results for real-time hardware: which cache policies and pipelines allow a tight worst-case timing bound. (6) Interconnect results, such as when a routing function is free of deadlock. Already held and not repeated: the red-blue pebble game bound for matrix multiplication; competitive ratios of paging (least-recently-used is k-competitive, randomised marking is H_k) and caching with predictions; parameterised verification cutoffs for cache coherence; verifiability of weak memory models; Robson fragmentation bounds; wait-free hierarchy; area-time bounds for chips. From memory before reading: tall-cache assumption for cache-oblivious sorting; cache-adaptivity; durable linearizability costs; the out-of-thin-air problem in memory models; deadlock freedom in routing (Dally-Seitz, Duato); cache replacement predictability metrics; timing anomalies and compositional timing; the Blelloch-Gibbons shared-cache theorem; verified multicore processors (Kami).

## Sources
- S1 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol244-esa2022/LIPIcs.ESA.2022.16/LIPIcs.ESA.2022.16.pdf (Bhattacharya et al., "When Are Cache-Oblivious Algorithms Cache Adaptive?", ESA 2022) | read in full: no (abstract, whole introduction, the results overview with the table, the conclusion; the experimental sections 4 to 6 skimmed) | cache-adaptive analysis: which cache-oblivious algorithms stay optimal when memory size changes | new leaves: 3
- S2 | https://arxiv.org/pdf/2407.14801 (Koucky and Matejka, "SquareSort: a cache-oblivious sorting algorithm", 2024) | read in full: no (abstract, introduction and the start of section 1.1; the analysis not read) | new randomised cache-oblivious sorting algorithm | new leaves: 1
- S3 | https://arxiv.org/pdf/2309.05230 (Coccimiglio, Brown, Ravi, "The Fence Complexity of Persistent Sets", 2023) | read in full: no (abstract, introduction, model section, related work, theorem statements and figure captions; algorithm listings and the experimental section skimmed) | lower bounds on flush-and-fence instructions for non-volatile memory sets | new leaves: 2
- S4 | https://arxiv.org/pdf/1707.05923 (Zhang, Vijayaraghavan, Arvind, "Weak Memory Models: Balancing Definitional Simplicity and Implementation Flexibility", PACT 2017) | read in full: no (abstract, introduction, comparison table, the performance evaluation set-up and the conclusion, the three theorem statements; the proofs and the implementation sections not read) | simple weak memory models for RISC-V and the out-of-thin-air problem | new leaves: 2
- S5 | https://en.wikipedia.org/wiki/Cache-oblivious_algorithm | read in full: yes (main text; references not followed) | cache-oblivious model, assumptions and practicality | new leaves: 1
- (own recollection, no page read: leaves marked prior)

## Result leaves
### R: A divide-and-conquer algorithm that sorts n items with an expected number of block transfers of order (n over B) times the logarithm to base (M over B) of n, without knowing the cache size M or block size B, exists when the cache is tall (M at least of order B squared); SquareSort (Koucky and Matejka 2024) is a randomised algorithm that views the array as a square matrix, sorts columns, transposes with a new "skew transpose" in linear time and O(1 + n/B) transfers, and sorts columns again; the recursion is shallow (log log n deep) but very wide, which makes the analysis nontrivial.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Until 2024 only two cache-oblivious sorting algorithms were known (funnel sort and multiway distribution sort) according to the authors. SquareSort is about twice as slow as the standard library sort and twice as fast as a reference funnel sort in their tests. Missing: a deterministic algorithm of this simple form, and an algorithm that is also optimal for the cache-adaptive setting (next leaves).
- type: optimal algorithm in an idealised memory model
- used: not used outside the field; the cache-oblivious model assumes a fully associative cache with optimal replacement
- mark: in source
- source: S2

### R: Cache-oblivious algorithms need the tall-cache assumption: without M of order B squared, no cache-oblivious algorithm can match the external-memory sorting bound (Brodal and Fagerberg 2003), and the same assumption underlies optimal cache-oblivious matrix transposition and multiplication.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Own recollection of the Brodal-Fagerberg impossibility; S5 states the tall-cache assumption as part of the model. Missing: a precise tradeoff between how short the cache may be and the loss for other problems (permuting, searching in a different layout).
- type: impossibility result
- used: it explains why real caches (tall) are good for oblivious code and short caches are not
- mark: own
- source: prior

### R: Cache-adaptive analysis: for algorithms with a recursive structure of "a subproblems of size n over b plus scan work of size n to the power c" ((a, b, c)-regular), the algorithm remains optimal when available memory changes over time if c is below 1, and can be a logarithmic factor from optimal when c equals 1; so out-of-place matrix multiplication (a=8, b=4, c=1, called MM-SCAN) is not optimally cache-adaptive while in-place matrix multiplication (c below 1, MM-INPLACE) is, and lazy funnel sort is optimally cache-adaptive, though all have equal cost when memory is fixed.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Bender, Ebrahimi, Fineman, Ghasemiesfeh, Johnson, McCauley (2014, SODA) and the follow-up on regular algorithms, as stated in S1. The worst case needs a highly structured adversarial memory profile. Measured on real disks: under adversarial profiles the in-place version wins by 1.6 to 3.8 times and the gap grows with size, under non-adversarial profiles it stays at about 2 times and does not grow; a cache-aware external merge sort loses up to 6 times against the oblivious adaptive sort.
- type: classification of algorithms by adaptivity
- used: the experimental study is the first test of the worst-case gap
- mark: in source
- source: S1

### R: Whether the worst-case gap between cache-oblivious and cache-adaptive algorithms matters on realistic memory profiles is open as theory: randomly shuffling the timing of events of any memory profile makes the profile optimal for cache-oblivious algorithms in expectation (Bender et al. 2020, smoothed analysis), but it is not known whether the gap persists across a larger space of profiles, whether randomised algorithms overcome worst-case profiles, or whether one can give engineers a toolkit to write cache-oblivious algorithms and quantify their adaptivity.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: open
- detail: S1 introduction and conclusion; the authors conjecture, from experiments on matrix multiplication and sorting, that cache-obliviousness generally gives adaptivity in practice. Missing: a theorem for a class of non-adversarial profiles (for instance profiles generated by competing processes at random), and a measure that predicts the experiments.
- type: open question on beyond-worst-case analysis
- used: not applicable
- mark: in source
- source: S1

### R: Optimal cache-adaptive algorithms are known for sorting, matrix multiplication, the fast Fourier transform, LU decomposition and permutation (Barve and Vitter 1999), but for Gaussian elimination, triangle counting, minimum-weight cycle, negative-triangle detection and counting, and replacement paths no cache-adaptive algorithm is known, though cache-oblivious ones are.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: open
- detail: S1 introduction. Missing: for each listed problem an algorithm whose number of block transfers is optimal under every memory profile (or a proof that no such algorithm exists).
- type: list of open problems
- used: not applicable
- mark: in source
- source: S1

### R: Cache-oblivious algorithms are optimal only in an idealised model (fully associative cache, optimal replacement, two levels, tall cache), and on real machines a cache-aware tuned version often wins: in a published comparison of priority queues the cache-aware one was best at all sizes, and hash tables beat the cache-oblivious "Bender set" and B-trees in speed and memory.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: partial
- detail: S5 "Practicality" section; the cited studies are older and I did not read them. Missing: a model where the constant factors, associativity and prefetching are captured and for which the oblivious design is provably competitive.
- type: gap between model and machine
- used: tuned hybrids use loop tiling at the bottom and oblivious recursion above
- mark: in source
- source: S5

### R: Persistent-memory lower bound on fences: any durably linearizable lock-free set must have an execution in which some process performs a redundant persist-sync (a flush plus a persistence fence that changes nothing in non-volatile memory) during an update; with n processes inserting the same key concurrently, n minus 1 of them must do so; this adds to the earlier bound of Cohen, Guerraoui and Zablotchi (2018) that each update needs at least one persist-sync.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Coccimiglio, Brown, Ravi 2023, Theorem 1 for list-based sets with lock-free progress. Matched by new algorithms ("extended link-and-persist"). Missing: the same bounds for other objects (queues, trees, hash tables), for wait-free progress, and for models where only part of the system crashes.
- type: lower bound with matching algorithm
- used: used to design persistent lists
- mark: in source
- source: S3

### R: A stronger crash-safety condition, "strict limited effect linearizability" (a crashed operation takes effect before the crash or not at all, and never after a crash), forces every search operation of a lock-free persistent set to flush or fence something; with the weaker durable linearizability or plain strict linearizability, searches can be completely free of persistence instructions.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Theorem 2 of S3. It shows that the correctness condition chosen changes the cost of reads, not just of updates. Missing: a classification of the common crash-safety conditions (durable, buffered durable, strict, detectable) by minimum persistence cost for all object types.
- type: separation between correctness conditions
- used: used in the design of persistent sets and databases on non-volatile memory
- mark: in source
- source: S3

### R: A weak memory model for processors (WMM, Zhang, Vijayaraghavan, Arvind 2017) that allows every instruction reordering except a load overtaking a store later in program order has a simple operational definition (a machine with atomic processors, atomic memory and per-processor buffers) and a simple axiomatic definition, and the two definitions are proved equivalent (soundness, completeness, equivalence theorems), with store atomicity of the multi-copy kind; forbidding the load-store reordering removes the out-of-thin-air behaviours and, in simulation of an 8-core machine on parallel benchmarks (SPLASH-2x), had no discernible performance effect compared to Alpha, which allows it.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Equivalence is proved; the performance claim is empirical and for one simulator, and the models were proposed for the RISC-V instruction set (the paper's conclusion recommends WMM over ARM or POWER-like models because of definitional simplicity). A variant, WMM-S, allows non-atomic stores like ARM and POWER and has an operational but no axiomatic definition. Missing: an axiomatic definition for WMM-S, and evidence for larger systems.
- type: equivalence of two definitions of a memory model
- used: the RISC-V weak memory model was later fixed in the same spirit (my recollection, not checked)
- mark: in source
- source: S4

### R: The out-of-thin-air problem for programming-language memory models: no definition of the allowed behaviours of racy (unsynchronised) concurrent programs in C, C++ or Java is known that both forbids a load returning a value that no execution wrote (values out of thin air, a circular justification) and allows every compiler and hardware optimisation used in practice, while remaining simple enough to reason about.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: open
- detail: S4 states that out-of-thin-air behaviours are impossible in real hardware and must be forbidden in a definition, and that they complicate axiomatic models, and rules them out at the hardware level by banning load-store reordering. That does not solve the language level, where compilers do reorder. I did not read the programming-language literature on this in this pass (promising semantics, event structures, pomsets are my recollection and unchecked); I believed the problem was open at the language level and the page does not contradict that, but shows the hardware-level problem can be avoided by design.
- type: open specification problem
- used: affects the C++ standard text and Java
- mark: own
- source: S4

### R: Deadlock freedom in interconnects: a deterministic routing function on a network of channels is deadlock-free exactly when its channel dependency graph (an edge from channel a to channel b if the route can use b right after a) has no cycle (Dally and Seitz 1987); for adaptive routing, a routing function is deadlock-free if some connected subset of channels with an acyclic extended dependency graph can always be used to reach the destination (Duato 1993), and this condition is also necessary under stated assumptions; the turn model (Glass and Ni) removes few turns to break all cycles and gives deadlock-free adaptive routing on meshes.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Own recollection; not read in this pass. Missing: for an arbitrary or irregular topology (such as a chip with failed links), a method that finds routing with provably minimal virtual channels and bounded latency; the complexity of minimising virtual channels is not known to me.
- type: local rule guaranteeing a global property
- used: used in network-on-chip and supercomputer interconnect design
- mark: own
- source: prior

### R: Timing predictability of caches: among common replacement policies (least recently used, first in first out, most recently used, tree-based pseudo-LRU), least recently used is the most predictable for static timing analysis, in that the number of accesses needed to learn the cache contents ("fill") and to know a given block is gone ("evict") equals the associativity k, while the others need roughly twice that or more; analyses that bound hits and misses for LRU (must and may analysis by abstract interpretation) are exact in a precise sense.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Own recollection of Reineke, Grund, Berg, Wilhelm (2007); I did not check the numbers for the other policies. Missing: a policy that is as predictable as least recently used with the hit rate and hardware cost of pseudo-LRU, with a proof.
- type: predictability metric and classification
- used: used in worst-case execution time tools; the one design rule for real-time cache choice
- mark: own
- source: prior

### R: Timing anomalies: on some processors a locally faster step (a cache hit) leads to a globally slower execution, so the worst case cannot be found by taking the local worst case at each step; processors without anomalies and without domino effects (strictly in-order pipelines with simple memory) are "timing compositional" and permit sound analysis that adds component bounds; for general out-of-order cores no compositional analysis with a small error is known.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: partial
- detail: Own recollection (Lundqvist and Stenstrom 1999; Wenzel et al. 2005; Hahn, Reineke, Wilhelm 2015). Missing: an architecture of competitive performance for which a compositional timing proof exists, and a definition that applies to multicore with shared caches and buses.
- type: design rule for analysability
- used: used in selecting cores for safety-critical controllers
- mark: own
- source: prior

### R: Shared-cache scheduling of parallel programs: for a fork-join computation with sequential execution order and depth d, scheduling by parallel depth-first order on p processors with a shared cache of size M1 plus p times d incurs no more cache misses than the sequential execution with a cache of size M1 (Blelloch and Gibbons 2004); work stealing keeps extra misses within a bound proportional to the number of steals times cache size (Acar, Blelloch, Blumofe 2002).
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Own recollection, not read here. Missing: a scheduler with a proved bound when the cache is shared with other jobs that change over time (links to cache-adaptivity above) and for caches with limited associativity.
- type: locality guarantee for scheduling
- used: parallel depth-first schedulers are used in runtime systems
- mark: own
- source: prior

### R: Universal prediction applied to branch prediction: a predictor based on a universal data compression algorithm (Lempel-Ziv) achieves, for any stationary ergodic branch-outcome source, an asymptotic miss rate equal to the best achievable by any predictor with unbounded memory (Feder, Merhav, Gutman 1992; applied to branches by Federovsky, Feder, Weiss 1998), whereas finite-state predictors such as two-bit counters have a nonzero gap for sources that need longer memory.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: proven
- detail: Own recollection. Missing: finite-size hardware bound: the best miss rate achievable with a given number of bits of state as a function of the source's memory, and a predictor with a proof of near-optimality at hardware budget.
- type: universal prediction guarantee
- used: not used in hardware; practical predictors use tagged geometric history tables
- mark: own
- source: prior

### R: Out-of-order and speculative processors with caches and cache-coherence can be proved to implement the instruction-set specification by refinement: term-rewriting proofs (Arvind and Shen 1999) and machine-checked proofs in Coq for processors with speculation and a multicore system with an MSI coherence protocol (Kami, Choi, Vijayaraghavan, Sherman, Chlipala, Arvind 2017) for a number of cores treated as a parameter.
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- status: partial
- detail: Own recollection; I did not verify whether the Kami proof is for an arbitrary number of cores as I recall. Missing: a verified processor with the performance features of a commercial core (branch prediction with many tables, prefetchers, weak memory with caches of limited associativity) and a weak memory model proof for it.
- type: refinement proof of a processor
- used: used to build verified RISC-V research processors
- mark: own
- source: prior

## Link hints
- Cache-adaptive classification with V-064: scheduling jobs on a cluster with proved utilisation, when memory shares fluctuate.
- Cache-adaptive open list with V-247: climate models that run the same on any machine need cache-adaptive linear algebra kernels.
- Fence lower bounds on persistent sets with V-073: storage and memory for persistent memory with crash consistency proved.
- Durable linearizability separation with V-329: racetrack and other non-volatile memories need fence-minimal persistence protocols.
- WMM equivalence theorems with V-066: lock-free structures proved on weak memory depend on simple models with a proved axiomatic form.
- WMM equivalence with V-071: cache coherence verified for all core counts needs a model whose two definitions agree.
- Cache predictability metrics with V-127: hard real-time embedded software on multicore chips.
- Timing compositionality with V-127: proved timing on multicore with no worst-case slack.
- Verified out-of-order processors (Kami) with V-006: whole chip subsystems proved rather than simulated.
- Deadlock freedom of routing with V-242: lossless Ethernet at data-centre scale that never deadlocks (the same dependency-graph argument).
- Deadlock-freedom theorems with V-070: network-aware placement that avoids congestion by construction.
- Parallel depth-first shared-cache theorem with V-069: processor power and frequency control with deadline guarantees under shared cache.
- Universal prediction for branches with V-007: chips without stacked margins, by replacing heuristic predictors with ones of provable regret.

## Impressions
The most transferable results are the structural ones: the dependency-graph characterisation of deadlock, the classification of algorithms by whether they remain optimal when memory fluctuates, and the lower bounds on persistence instructions. Each one tells a designer what a system must pay, not just that a design works. The gap between idealised models and real caches is itself a target: no proved statement connects the cache-oblivious guarantees to a cache with limited associativity, prefetching and several levels with real replacement. A page contradicted a belief only mildly: I expected to find that out-of-thin-air is simply open everywhere; S4 shows that at the hardware level it can be designed away at no measured cost.

## Not covered
Prefetching theory (integrated prefetching and caching with parallel disks); DRAM controller scheduling and refresh; compression of caches and memory; coherence protocol design beyond the held parameterised-verification leaf; virtual memory and TLB theory; branch-target and instruction-fetch theory; vector and GPU memory models; disaggregated and tiered memory (page placement, migration competitive ratios); the programming-language memory model literature itself, which I did not open.
