# COMP.theory: Algorithms and theory of computation (result pass)

## Before reading
This subfield produces proved guarantees about procedures: an algorithm with a worst-case running time or a worst-case distance from the best possible answer; a lower bound showing no procedure can do better; a protocol that stays correct when some participants fail; a classification of which problems are easy or hard in a given model of computation. Its results are mostly statements of the form "for every input, this procedure does at least this well", which is the form a machine can check. The results that travel least are the ones about distributed and local rules (what a node can decide from its neighbourhood), about computing with unreliable parts, about molecular self-assembly seen as a computing model, and about energy-free (reversible) computing. Unaided, I list leaves topic by topic below. Note: the web search budget of the session was exhausted before any search could run, so every leaf is from memory (mark: own) and no page was read. Dates and attributions should be checked before use.

## Sources
- S1 | none (web search budget exhausted; no search ran) | read in full: no | nothing read | new leaves: 0

## Result leaves

### R: Single-source shortest paths with negative edge weights can be computed in near-linear time (about m times a polylogarithmic factor, m = number of edges)
- topic: COMP.theory.approximation-and-online-algorithms
- status: proven
- detail: Bernstein, Nanongkai and Wulff-Nilsen (2022) gave a randomized algorithm with m log^8 n time; Bringmann, Cassis and Fischer improved the logarithmic factors. Max-flow in almost-linear time (Chen, Kyng, Liu, Peng, Probst Gutenberg, Sachdeva, 2022) is a companion.
- type: fast exact algorithm for a core optimisation problem
- used: not used outside the field; practical constants are poor
- mark: own
- source: prior

### R: Almost-linear-time algorithm for maximum flow and minimum-cost flow on directed graphs with integer capacities
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: proven
- detail: Chen, Kyng, Liu, Peng, Probst Gutenberg and Sachdeva, 2022, m^(1+o(1)) time; later made deterministic and extended to dynamic settings. Open: a practical version and a parallel version with matching work.
- type: fast exact algorithm
- used: not used outside the field in practice
- mark: own
- source: prior

### R: Dijkstra's algorithm is universally optimal for ordering vertices by distance, on every graph, when the weights are the only freedom
- topic: COMP.theory.data-structures
- status: proven
- detail: Haeupler, Hladik, Rozhon, Tarjan and Tetek (2024) proved a heap with a working-set property makes Dijkstra's running time the best possible on each individual graph. A separate 2025 result of Duan and coauthors broke the sorting barrier for single-source shortest paths on directed graphs with real weights (time m log^(2/3) n).
- type: instance-optimal algorithm
- used: not used outside the field
- mark: own
- source: prior

### R: Randomized rounding and iterative rounding give approximation guarantees for covering, scheduling and network design; the best ratio for the metric travelling salesman problem is slightly below 3/2
- topic: COMP.theory.approximation-and-online-algorithms
- status: proven
- detail: Christofides (1976) gave 3/2; Karlin, Klein and Oveis Gharan (2021) gave 3/2 minus a tiny constant. Whether 4/3 is achievable is open; the best known hardness is about 123/122.
- type: approximation ratio with a gap to hardness
- used: routing heuristics use it only as a baseline
- mark: own
- source: prior

### R: Unique Games Conjecture: for a family of constraint problems, deciding between "almost all satisfiable" and "almost none satisfiable" is hard; if true, a single simple semidefinite-programming rounding is the best possible approximation for a wide class of problems
- topic: COMP.theory.computational-complexity
- status: open
- detail: Khot (2002) stated it; Raghavendra (2008) showed it implies optimal approximation for every constraint satisfaction problem. The 2-to-2 games theorem (Khot, Minzer, Safra, 2018) proves a weaker version. The full statement has a long record of failed attacks.
- type: conditional optimality of one algorithm
- used: not used outside the field
- mark: own
- source: prior

### R: The k-server conjecture: a deterministic online algorithm with competitive ratio k exists in every metric space; the randomized version asks for ratio about log k
- topic: COMP.theory.approximation-and-online-algorithms
- status: partial
- detail: Work function algorithm gives 2k-1 (Koutsoupias and Papadimitriou, 1995). The randomized conjecture was refuted in its strongest form by Bubeck, Coester and Rabani (2022/2023), who showed a polylogarithmic lower bound is needed for some spaces; Bubeck, Cohen, Lee, Lee and Madry gave polylog for hierarchically separated trees. Deterministic k remains open for general metrics.
- type: online decision rule with worst-case ratio
- used: caching and server placement heuristics motivated by it
- mark: own
- source: prior

### R: Online matching and online resource allocation: the optimal competitive ratio is 1-1/e for bipartite vertex arrival, and better ratios hold under random arrival or with prediction
- topic: COMP.theory.approximation-and-online-algorithms
- status: proven
- detail: Karp, Vazirani and Vazirani (1990); Mehta, Saberi, Vazirani and Vazirani (2007) for ad allocation (AdWords); ranking-algorithm analyses simplified by Devanur, Jain and Kleinberg. Known: best ratio for edge-weighted and fully online variants has narrow gaps.
- type: tight worst-case ratio
- used: ad allocation and ride dispatch designs cite it
- mark: own
- source: prior

### R: Learning-augmented (prediction-aided) online algorithms can be near-optimal when the prediction is right and keep a worst-case ratio when it is wrong, with a smooth curve in between, for caching, scheduling, ski rental and matching
- topic: COMP.theory.algorithms-with-predictions
- status: proven
- detail: Lykouris and Vassilvitskii (2018) for caching; Purohit, Svitkina and Kumar (2018) for ski rental and scheduling. Known: tradeoffs are tight for ski rental. Missing: guarantees under correlated or adversarially drifting prediction error for general metric problems.
- type: consistency and robustness tradeoff
- used: some cache and cloud-scheduler designs
- mark: own
- source: prior

### R: Online scheduling with uncertain job sizes: shortest-remaining-processing-time is optimal for mean response time on one machine and within a factor of 2 or better on many machines; with size estimates, competitive guarantees degrade gracefully with the estimate error
- topic: COMP.theory.approximation-and-online-algorithms
- status: partial
- detail: Schrage (1968) one machine; Leonardi and Raz (1997) for several machines (logarithmic ratio, tight). Known: nearly tight for estimates with bounded multiplicative error. Missing: tight bounds for clusters with mixed job classes and preemption costs.
- type: tight worst-case ratio under uncertainty
- used: web and cluster schedulers use SRPT variants
- mark: own
- source: prior

### R: Locally checkable problems on a network (colouring, independent set, matching) have a complete classification of their round complexity in the LOCAL model for paths, cycles and rooted trees, with only a few complexity classes
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: partial
- detail: Chang and Pettie (2019) and Brandt et al. (2016): there is a gap between constant and logarithmic-star, and between log-star and polynomial rounds. Fully decidable classification is known for paths and cycles; for general trees and grids it is undecidable or open.
- type: classification, local rule that guarantees a global property
- used: not used outside the field
- mark: own
- source: prior

### R: Deterministic distributed (Delta+1)-colouring and maximal independent set in a polylogarithmic number of rounds
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: proven
- detail: Rozhon and Ghaffari (2020) gave deterministic network decomposition in polylogarithmic rounds, derandomising a large class of local problems. Known: the lower bound is about log n over log log n rounds (Balliu et al., 2019); the gap is open.
- type: local rule with proved round count
- used: wireless-network and swarm protocols draw on it
- mark: own
- source: prior

### R: Asynchronous agreement among n processes with up to f crashes is impossible for deterministic protocols (FLP), and is solvable with randomisation in expected constant rounds when f < n/3 Byzantine
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: proven
- detail: Fischer, Lynch and Paterson (1985); Ben-Or (1983); Dwork, Lynch and Stockmeyer (1988) for partial synchrony; recent: HotStuff-style linear-communication protocols and their proofs (Yin et al., 2019). Known: n >= 3f+1 is tight. Open: optimal communication complexity for asynchronous Byzantine agreement without cryptography is quadratic and a lower bound is only known for some classes.
- type: impossibility plus matching protocol
- used: data-centre replication, blockchains, coordination services
- mark: own
- source: prior

### R: Whole-cluster correlated-failure guarantee: a replication or erasure-coding layout survives all failure sets of a stated shape (a rack, a power domain, a software update batch) exactly when a combinatorial design condition holds
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: open
- detail: Known for independent failures (quorum systems, Naor and Wool 1998, load and availability tradeoffs). For failure sets with shared structure, tight availability bounds exist only for special structures. Missing: a general design rule with proof.
- type: design rule for dependent failures
- used: informal practice in cloud design
- mark: own
- source: prior

### R: Fault-tolerant circuits: a Boolean circuit of size s can be simulated by a circuit of size O(s log s) built from gates that each fail independently with a small constant probability
- topic: COMP.theory.computational-complexity
- status: proven
- detail: von Neumann (1956) with redundancy; Dobrushin and Ortyukov (1977) upper bound; Pippenger, Stamoulis and Tsitsiklis (1990) and Gács and Gál (1994) lower bounds for some function classes. Evans and Pippenger (1998): the exact failure threshold for formulas with 2-input gates is 0.0886 (formula) and the threshold for fanin-k gates is known. Open: constant-overhead for circuits of all functions (known for some, e.g. parity-like, and for quantum codes by Gottesman, Yamasaki and Koashi).
- type: threshold below which random defects can be tolerated
- used: motivates built-in redundancy in low-voltage and nano designs
- mark: own
- source: prior

### R: One-dimensional cellular automata can compute reliably for unboundedly long time despite random local errors in every cell and step
- topic: COMP.theory.computational-complexity
- status: proven
- detail: Gács (1986 and 2001) built a fault-tolerant 1D automaton using hierarchical simulation; Toom (1974) gave a simple two-dimensional rule with an error threshold. Known: construction is hierarchical and uses huge constants; a simple 1D rule with a threshold is open.
- type: error-correcting local rule
- used: not used outside the field
- mark: own
- source: prior

### R: Constant space overhead fault-tolerant quantum computation with a threshold
- topic: COMP.theory.computational-complexity
- status: proven
- detail: Gottesman (2014) with quantum low-density parity-check codes; Yamasaki and Koashi (2024) showed constant overhead with polylogarithmic time overhead using concatenated quantum Hamming codes. Open: constant overhead with only constant time slowdown, and numbers small enough for hardware.
- type: threshold plus overhead bound
- used: informs layouts of quantum error-correcting architectures
- mark: own
- source: prior

### R: Reversible computation: any computation taking time T and space S can be simulated reversibly in time T^(1+epsilon) and space O(S log T); with Bennett's pebbling the tradeoff between space and time is tight for line pebbling
- topic: COMP.theory.computational-complexity
- status: partial
- detail: Bennett (1973, 1989); Lange, McKenzie and Tapp (2000) gave reversible simulation in linear time overhead with quadratic space and later reversible space-efficient simulation; Chan (2012) and Li, Tromp and Vitanyi tradeoffs. Known: tight for the pebble game on a line; for general graphs the tradeoff is open. Energy is bounded below by the Landauer limit per erased bit.
- type: time-space tradeoff
- used: reversible-logic adiabatic circuit research and quantum uncomputation
- mark: own
- source: prior

### R: Simulating time t computation in about the square root of t space
- topic: COMP.theory.computational-complexity
- status: proven
- detail: Williams (2025) showed any multitape machine running t steps can be simulated in O(sqrt(t log t)) space, improving on Hopcroft, Paul and Valiant (1975); built on the tree evaluation algorithm of Cook and Mertz (2024). Open: whether the bound can improve to space t^epsilon and implications for time-space separations.
- type: simulation with proved resource tradeoff
- used: not used outside the field
- mark: own
- source: prior

### R: Tile self-assembly: in the abstract tile assembly model, a shape of n tiles needs about n over log n tile types in general (Kolmogorov complexity bound), and an n by n square can be built with O(log n / log log n) tile types
- topic: COMP.theory.computational-complexity
- status: proven
- detail: Rothemund and Winfree (2000); Adleman, Cheng, Goel and Huang (2001) for squares; Soloveichik and Winfree (2007) for the general shape tile-complexity bound. Open: whether temperature-1 assembly (no cooperation) can be intrinsically universal; best known is the negative result by Meunier, Woods and Doty (2014) for some classes.
- type: construction with matching lower bound
- used: not used outside the field; informs DNA tile experiments
- mark: own
- source: prior

### R: Intrinsic universality of the abstract tile assembly model: one fixed tile set can simulate any other tile system, with rescaling
- topic: COMP.theory.computational-complexity
- status: proven
- detail: Doty, Lutz, Patitz, Schweller, Summers and Woods (2012). Known: universal at temperature 2; temperature 1 (no cooperation) is not universal for the directed model in general (Meunier, Woods, 2017), non-directed case open. Also: error-resistant tile systems with polylogarithmic scaling against random mismatches (proofreading, Winfree and Bekbolatov 2004; Soloveichik, Cook and Winfree 2008).
- type: universality and error-tolerance constructions
- used: not used outside the field
- mark: own
- source: prior

### R: Chemical reaction networks can compute any computable function, and stochastic networks with a bounded number of molecules can be compiled to DNA strand displacement networks that follow them with proved error
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: partial
- detail: Soloveichik, Cook, Winfree and Bruck (2008) for Turing universality with arbitrarily small error; Soloveichik, Seelig and Winfree (2010) for compilation to strand displacement. Known: speed is polynomial in the molecular count for stable computation; missing: compilation with bounded leak and spurious firing for large networks.
- type: compiler with an exactness claim
- used: programmed DNA circuits in the laboratory only
- mark: own
- source: prior

### R: Population protocols (molecules or agents meeting at random) compute exactly the semilinear predicates, and leader election and majority run in polylogarithmic parallel time with polylogarithmic states
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: proven
- detail: Angluin, Aspnes, Diamadi, Fischer and Peralta (2006); Alistarh and Gelashvili (2018); Doty and Soloveichik (2018) for the lower bound of linear time without a leader. Open: sublinear-time leader election with constant states.
- type: local rule that guarantees a global property
- used: models of chemical and robot swarm computation
- mark: own
- source: prior

### R: Sublinear and streaming algorithms: any graph property testable with a number of queries independent of graph size is characterised for dense graphs by a regularity-lemma condition, and the heavy-hitters and frequency-moment problems have tight space bounds
- topic: COMP.theory.streaming-and-sublinear-algorithms
- status: proven
- detail: Alon, Fischer, Newman and Shapira (2006) for testability; Alon, Matias and Szegedy (1996) and Indyk and Woodruff (2005) for frequency moments. Open: tight bounds for dynamic graph streams on dense subgraph and matching.
- type: tight resource bound
- used: network monitoring sketches
- mark: own
- source: prior

### R: Erasure codes with optimal repair bandwidth and with locality: for storage of k blocks with n total, a failed block can be repaired from fewer blocks or less data than a full file, with a matching information-theoretic lower bound
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: proven
- detail: Dimakis, Godfrey, Wu, Wainwright and Ramchandran (2010) for cut-set repair bandwidth bound with regenerating codes; Gopalan, Huang, Simitci and Yekhanin (2012) for locality. Clay codes (Vajha et al., 2018) are explicit. Known: tradeoff curve for functional repair; missing: constructions with small field size at all parameter points.
- type: code with matching lower bound
- used: data-centre storage systems
- mark: own
- source: prior

### R: Cache replacement and paging: least recently used is k-competitive and no deterministic policy does better, while randomised marking gets about 2 times the harmonic number of k
- topic: COMP.theory.approximation-and-online-algorithms
- status: proven
- detail: Sleator and Tarjan (1985); Fiat, Karp, Luby, McGeoch, Sleator and Young (1991). Missing: guarantees on real request streams with locality and skew (access-graph and working-set models are only partial).
- type: tight ratio; theory-versus-practice gap
- used: every cache design cites it; real policies are tuned by trace
- mark: own
- source: prior

### R: Worst-case optimal sorting-based and data-structure bounds: a dynamic dictionary, predecessor search and priority queue have matching upper and lower bounds in the word-RAM model
- topic: COMP.theory.data-structures
- status: proven
- detail: Pătraşcu and Thorup (2006) tight predecessor bounds; Larsen, Nielsen, Nelson and others for lower bounds on dynamic structures (2012 onward). Missing: matching bounds for many dynamic graph problems, and non-cell-probe machine models.
- type: tight bounds
- used: routing tables, databases
- mark: own
- source: prior

### R: Local-to-global rule for coordinating many mobile robots: simple rules guarantee gathering, coverage or formation in time proportional to the distance, even without a leader or common coordinates
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: partial
- detail: Suzuki and Yamashita (1999), Cohen and Peleg for gathering; Flocchini et al. surveys. Known: possible for oblivious robots in the semi-synchronous model with some assumptions, impossible in some others; missing: tight completion time for grids with obstacles and with communication failures.
- type: local rule with proved completion time
- used: not used outside the field
- mark: own
- source: prior

### R: Combinatorial auctions with proved approximation: for bidders with complement-free valuations there is a truthful mechanism achieving constant approximation, and the best-possible price-based welfare guarantees are known
- topic: COMP.theory.approximation-and-online-algorithms
- status: partial
- detail: Feldman, Fu, Gravin and Lucier (2013) for prices with 2-approximation by posted prices for subadditive valuations (Dobzinski; Feige); Dobzinski and Vondrak for communication lower bounds. Open: whether a deterministic polynomial-time truthful constant-factor mechanism exists for general submodular bidders.
- type: mechanism with proved approximation
- used: spectrum and ad auctions use simplified versions
- mark: own
- source: prior

### R: Sparse graphs and cut approximation: any graph can be sparsified to near-linear size while preserving all cuts or all spectral quantities within a factor 1+epsilon, and Laplacian systems can be solved in near-linear time
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- status: proven
- detail: Benczur and Karger (1996); Batson, Spielman and Srivastava (2009, linear-size spectral sparsifiers); Spielman and Teng (2004) solvers; Kyng and Sachdeva simplifications. Known: used inside max-flow results above; missing: practical solvers with proved constants.
- type: preprocessing with guaranteed fidelity
- used: partially used in graph partitioning and power-grid solvers
- mark: own
- source: prior

## Link hints
- Fault-tolerant circuits (von Neumann, Evans-Pippenger thresholds) with V-010: the exact failure threshold and redundancy overhead are the guarantee that unreliable parts can compute correctly.
- Fault-tolerant circuits with V-185: compiling circuit around random defective switches uses the same redundancy construction and threshold arguments.
- Constant overhead fault-tolerant quantum computation with V-001: constant space overhead is exactly the claimed bound on physical bits per reliable bit.
- Constant overhead fault-tolerant quantum computation with V-184: proof of fault tolerance and loss budget is the threshold statement.
- Tile assembly complexity and error-resistant proofreading with V-009: the tile-complexity bounds and proofreading give programmed pattern assembly with provable error rate.
- Tile assembly with V-051: programmable multi-step assembly of finite structures with provable yield uses tile-complexity and universality constructions.
- Chemical reaction network compilation with V-034: the strand displacement compiler is the compile-any-network claim.
- Chemical reaction network compilation with V-011: leak and spurious firing limit is the open gap.
- Population protocols with V-041: molecular robots sorting cargo by rule need exactly the local-rule computability classification.
- Population protocols with V-124: decentralised teams of simple agents with proved completion time.
- Robot gathering and formation rules with V-124: decentralised rules with proved completion time.
- Erasure codes with optimal repair with V-067: the cut-set bound and regenerating codes are the claimed repair-bandwidth tradeoff.
- Online scheduling under size uncertainty with V-064: guaranteed near-optimal cluster utilisation with unknown job sizes.
- Paging and learning-augmented caching with V-068: proved performance on non-uniform request streams.
- Quorum and failure-set availability with V-072: correlated failure guarantee is the missing design rule leaf above.
- Correlated failure guarantee with V-010: both ask for tolerance structure under dependent defects.
- Combinatorial auctions with proved approximation with V-017: bidding on combinations with a public price per good.
- Distributed colouring and local classification with V-102: scheduling and power control in dense wireless networks with provable processing locality.
- Distributed approximate scheduling with V-103: guaranteed fraction of the optimum for power control.
- Almost-linear max flow with V-070: congestion-avoiding schedules and placement by construction can use flow and routing algorithms.
- Reversible computation with V-001: uncomputation space cost tradeoffs bear on logical-operation overhead.
- Negative-weight shortest paths and flow with V-159: market clearing on networks reduces to flow subproblems.
- Reaction network tiles with V-192: self-repair and addressing without reading every part relates to fault-tolerant cellular automata.
- Fault-tolerant cellular automata with V-192: memory and logic that self-repair under local errors.

## Impressions
The most transferable results are the threshold and redundancy results (fault-tolerant circuits, cellular automata, quantum constant overhead) because they give a number below which defects are harmless, which a hardware or nanostructure designer can use directly; the tile-assembly and reaction-network compilers are the most under-used, since they live in a small community yet match several molecular capabilities. Online and learning-augmented guarantees map to caches, schedulers and dispatch. Local-rule classification results could back robot swarm and wireless claims, but their models are far from hardware. The near-linear flow and shortest-path algorithms have large constants and are not yet usable.

## Not covered
No web sources were read (search budget exhausted). Not covered: parameterised complexity, proof complexity, distributed quantum algorithms, matrix multiplication exponents, sum-of-squares algorithms, cache-oblivious algorithms, algorithmic game theory beyond auctions, and probabilistically checkable proofs. Cryptography and security excluded by the brief. Dates and constants above are from memory and need checking before any use.
