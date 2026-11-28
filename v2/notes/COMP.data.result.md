# COMP.data: Databases, data management and information retrieval (result pass)

## Before reading
This subfield produces results of five kinds. (1) Output-size bounds and join algorithms whose running time matches the worst case over all databases with stated statistics (the AGM bound, worst-case optimal joins, PANDA), plus instance-optimal algorithms for acyclic queries (Yannakakis). (2) Dichotomies: sharp lines between queries that can be kept up to date in constant time per change and queries that cannot, usually conditional on a hardness conjecture (online matrix-vector multiplication, orthogonal vectors, the strong exponential time hypothesis). (3) Space-time lower bounds and upper bounds for data structures: succinct indexes, sketches, nearest-neighbour search, and now learned indexes. (4) Classifications for data integration and cleaning: data exchange, consistent query answering, record linkage. (5) Open problems of the "make the theory practical" kind: optimizers that never choose a catastrophic plan, learned components with no-regression guarantees. From memory before searching: AGM bound (Atserias, Grohe, Marx 2008); generic join and Leapfrog Triejoin; PANDA; Yannakakis 1981; q-hierarchical dichotomy (Berkholz, Keppeler, Schweikardt 2017); triangle counting under updates in square-root time; consistent query answering trichotomy (Koutris, Wijsen); data exchange chase (Fagin, Kolaitis, Miller, Popa); Fellegi-Sunter rule; locality-sensitive hashing exponents; succinct rank/select; HyperLogLog-type optimal distinct counting; conditional hardness of dynamic time warping and Frechet distance; equivalence of ontology-mediated querying and constraint satisfaction.

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/1803.09930 | read in full: no (read abstract, introduction, history of bounds up to the triangle query, and the whole open-problems section 6; skipped the proofs of sections 2 to 5) | Ngo, worst-case optimal join algorithms: techniques, results and open problems | new leaves: 8
- S2 | https://arxiv.org/html/2601.00098v2 | read in full: yes | Koutris, Vansummeren, Wang, Wang, Yu, Yannakakis' algorithm made practical (ICDT 2026), with open problems | new leaves: 3
- S3 | https://arxiv.org/html/2601.06629 | read in full: no (abstract, introduction, related work, statement of results, discussion and conclusions; not the proofs in the appendices) | Croquevielle, Sokolovskii, Heinis, lower bounds on query time of learned indexes | new leaves: 3
- S4 | https://ar5iv.labs.arxiv.org/html/1709.10039 | read in full: no (abstract, introduction, related work, outline, the closing section on integrity constraints and one proof in the appendix; not sections 3 and 4 in detail) | Berkholz, Keppeler, Schweikardt, answering unions of conjunctive queries under updates | new leaves: 2
- S5 | https://ar5iv.labs.arxiv.org/html/1703.04955 | read in full: no (abstract, introduction, preliminaries and the information-theoretic bound; not the later sections) | Johndrow, Lum, Dunson, theoretical limits of record linkage | new leaves: 1
- S6 | search summaries of arXiv 2411.06243 / 2411.06241 (Zeighami and Shahabi), arXiv 2312.09331, arXiv 1702.01208, arXiv 1907.01988 | read in full: no (search summary) | learned database operations with guaranteed error; insert-only versus insert-delete; crowdsourced entity resolution; hierarchical query trade-offs | new leaves: 4
- Note: the search summary for Zeighami and Shahabi calls the 2411 papers "2024 submissions"; the learned-index paper S3 itself says expected O(1) query time is known for static data (Croquevielle et al.), which is stronger than the O(log log n) I had in mind from memory.

## Result leaves
### R: For a full join query, the number of output rows is at most the product over input tables of (table size)^(weight), for any fractional edge cover (the AGM bound; for the triangle query it is the square root of the product of the three table sizes); this bound is tight for some databases, and there are algorithms (generic join, Leapfrog Triejoin, NPRR) running in time proportional to the input plus this bound, up to one log factor.
- topic: INF-01
- status: proven
- detail: Grohe-Marx and Atserias-Grohe-Marx 2008 for the bound; Ngo-Porat-Re-Rudra 2012 for the first algorithm; Veldhuizen 2014 for Leapfrog Triejoin. S1 reviews it. Beats any plan that joins two tables at a time, which can be slower by a polynomial factor on triangle-like queries.
- type: tight output bound with a matching algorithm
- used: LogicBlox and RelationalAI engines, several research engines, graph pattern matching
- mark: in source
- source: S1
### R: With degree constraints (at most d rows per key value; functional dependencies are the case d = 1), any join query can be evaluated in time within a polylogarithmic factor of the polymatroid bound (a linear program over entropy-like functions), by the PANDA algorithm, which turns a proof of an information inequality into a program.
- topic: INF-01
- status: proven
- detail: Abo Khamis, Ngo, Suciu, PODS 2017. The polymatroid bound is an upper bound on the true worst-case output size, tight only for some constraint sets (see the open leaf below).
- type: proof turned into an algorithm
- used: not used outside the field; no mainstream engine implements it
- mark: in source
- source: S1
### R: Decide whether the entropic bound on join output size (the exact worst case under degree constraints, defined by all entropy functions of random variables) is computable, that is, whether one can decide if the bound is below a given threshold.
- topic: INF-01
- status: open
- detail: Ngo's Open Problem 1. The bound is known to be tight. It is linked to deciding whether a linear inequality holds for all entropic functions; the set of such inequalities is known to be infinite and not captured by Shannon-type inequalities. What is missing: a decision procedure or a proof of undecidability.
- type: computability of a tight bound
- used: not used
- mark: in source
- source: S1
### R: Determine the complexity of computing the polymatroid bound for a query with degree constraints (a linear program with exponentially many variables), and characterise the queries and constraint sets for which the polymatroid bound equals the true worst-case output size.
- topic: INF-01
- status: open
- detail: Ngo's Open Problems 2 to 4. Polynomial-time cases are known for some query classes; the general case may be NP-hard. What is missing: a hardness proof or an algorithm, and a classification of constraint sets for which the bound is tight.
- type: complexity classification
- used: not used
- mark: in source
- source: S1
### R: Evaluate any join query within the polymatroid bound without the extra polylogarithmic factor that PANDA pays, or show that the factor is necessary.
- topic: INF-01
- status: open
- detail: Ngo's Open Problem 5. For cardinality constraints alone the factor is a single log; PANDA solves the more general problem of disjunctive rules, so a conjunctive-query-only algorithm may be faster.
- type: removing a log factor
- used: not used
- mark: in source
- source: S1
### R: A theory of average-case output size of joins, and algorithms whose running time is bounded by the expected output size rather than the worst-case one.
- topic: INF-01
- status: open
- detail: Ngo's Open Problem 6. Atserias, Grohe, Marx proved a concentration result that the database community has not built on. What is missing: a bound on expected output size under a stated random-database model, tied to an algorithm.
- type: beyond-worst-case analysis
- used: not used
- mark: in source
- source: S1
### R: Instance-optimal join evaluation: an algorithm for general (cyclic) join queries whose running time is within a constant or polylogarithmic factor of the best any algorithm could do on that particular input, with a formal definition of what optimal means.
- topic: INF-01
- status: open
- detail: Ngo's Open Problem 7. Yannakakis' algorithm is instance-optimal for acyclic queries (S2). For cyclic queries only partial results exist (Joins via geometric resolutions, Abo Khamis, Ngo, Re, Rudra 2016, gives certificate-based bounds). What is missing: a definition and an algorithm that works beyond acyclic queries.
- type: instance optimality
- used: not used for cyclic queries
- mark: in source
- source: S1
### R: A cost-based optimizer for the multiway join operator, based on information-theoretic size bounds and sampling, that decides when to use a worst-case optimal join and how to order variables, with a guarantee relative to the best plan.
- topic: INF-01
- status: open
- detail: Ngo's Open Problem 8. Existing optimizers choose one pairwise join at a time. What is missing: a model of cost and a proof of any approximation guarantee.
- type: optimizer with a guarantee
- used: ad hoc heuristics in research engines only
- mark: in source
- source: S1
### R: Yannakakis' algorithm (two passes of semijoins that delete rows that cannot join, then a final join) evaluates any acyclic join in time linear in input plus output, which is instance-optimal; the newer TreeTracker Join and nested-semijoin algorithms achieve the same guarantee while being no slower than an ordinary binary hash join for left-deep (respectively right-deep) plans.
- topic: INF-01
- status: proven
- detail: Bernstein-Goodman and Yannakakis 1981; Hu, Wang, Miranker (TreeTracker Join) and Birler-Kemper-Neumann and Bekkers et al. (nested semijoin), recent. S2 states the zero-overhead guarantees hold for the plan classes named, not for all plans.
- type: instance-optimal algorithm with a no-regression guarantee
- used: research prototypes; DuckDB uses a robust predicate transfer variant; no mainstream engine uses the full algorithm
- mark: in source
- source: S2
### R: A zero-overhead instance-optimal join algorithm for every query plan (not only left-deep or right-deep ones), that also works with existing indexes, carries aggregates and payloads without the false-positive problem of Bloom filters, and comes with a plan enumeration and cost model.
- topic: INF-01
- status: open
- detail: S2's closing open problems: using all available indexes, optimization for acyclic joins needing new plan enumeration and cost estimation, and Bloom filters that carry payloads (a false positive then breaks correctness). What is missing: algorithms and proofs for these three settings.
- type: no-regression guarantee extended to full systems
- used: not used
- mark: in source
- source: S2
### R: Robust predicate transfer (a Bloom-filter pre-filtering pass before joining) restores the Yannakakis guarantee for acyclic queries by choosing a root relation that maximises downstream reduction and requiring the join order to be monotone; for gamma-acyclic queries every join order is monotone.
- topic: INF-01
- status: partial
- detail: Described in S2 (Wang et al.). Guarantee holds for acyclic queries with monotone orders; with false positives the guarantee is up to the filter error. What is missing: a guarantee for cyclic queries and for unselective queries where the filter pass is not worth its cost.
- type: join-order robustness
- used: implemented in DuckDB's engine in research form
- mark: in source
- source: S2
### R: Dichotomy for queries kept up to date under inserts and deletes: a conjunctive query (and, with the three classes t-, q- and exhaustively q-hierarchical, a union of conjunctive queries) can be maintained with linear preprocessing, constant update time and constant testing time, delay or counting time exactly when it is t-hierarchical, q-hierarchical or exhaustively q-hierarchical (up to equivalence); otherwise no algorithm has sublinear update and answer time, assuming the online matrix-vector multiplication conjecture (and the orthogonal vectors conjecture for counting; the enumeration lower bound is for queries without self-joins).
- topic: INF-16
- status: proven
- detail: Berkholz, Keppeler, Schweikardt, PODS 2017 for conjunctive queries and ICDT 2018 for unions (S4 read in part). Conditional on algorithmic conjectures, not unconditional. What is missing: the enumeration lower bound for queries with self-joins.
- type: tractability dichotomy
- used: informs which views incremental engines can maintain in constant time; not used to choose plans automatically
- mark: in source
- source: S4
### R: Classify which queries are tractable under updates when the database is promised to satisfy functional dependencies or other integrity constraints (beyond small-domain constraints, which are classified).
- topic: INF-16
- status: open
- detail: S4 shows a query that is hard in general but maintainable in constant time under one functional dependency, with no equivalent q-hierarchical query that explains it, and states that new algorithmic approaches beyond the hierarchical ones are needed. What is missing: both a general algorithm and a matching hardness proof.
- type: dichotomy under constraints
- used: not used
- mark: in source
- source: S4
### R: Counting triangles in a graph that changes by one edge at a time can be maintained with update time proportional to the square root of the number of edges (amortised), and no algorithm achieves polynomially smaller update time unless the online matrix-vector multiplication conjecture fails.
- topic: INF-16
- status: proven
- detail: Kara, Ngo, Nikolic, Olteanu, Zhang, ICDT 2019 (from memory, own). Generalised to other cyclic queries in later work by the same group; the exponent for general cyclic queries is not settled.
- type: tight conditional bound for a cyclic query
- used: not used in production engines
- mark: own
- source: prior
### R: For hierarchical queries the cost of preprocessing, update and answer delay trades off along a curve controlled by one parameter; and in the insert-only setting acyclic queries can be maintained with constant amortised update time, while insert-and-delete maintenance can be provably more expensive.
- topic: INF-16
- status: partial
- detail: Kara, Nikolic, Olteanu, Zhang (arXiv 1907.01988) and the insert-only versus insert-delete paper (arXiv 2312.09331), seen only in search summaries; the exact exponents were not read.
- type: tradeoff curves, separation between update models
- used: not used
- mark: in source
- source: S6
### R: For learned indexes (a sorted attribute indexed by piecewise models of its distribution function), any index in a broad structured class with K model pieces needs worst-case query time of order log(n/K); so if K is a power of n smaller than n, no asymptotic gain over the B-tree's log n is possible, and learned indexes can only win when space is nearly linear.
- topic: INF-01
- status: proven
- detail: Croquevielle, Sokolovskii, Heinis, ICDT 2026 (S3). Uses a Kolmogorov-width argument; assumes independent keys from one distribution; piecewise constant models also cover the average case. Contradicts the impression that learned indexes beat trees by being small; only the linear-space regime can help.
- type: space-time lower bound
- used: not used; explains why learned indexes need near-linear space
- mark: in source
- source: S3
### R: Learned indexes on static data achieve expected search time O(1) (earlier O(log log n)) with linear space under distributional assumptions; with insertions and distribution shift, expected O(log log n) per operation when there is no shift and a cost that grows with the shift, so that large shift leaves no asymptotic advantage over B-trees.
- topic: INF-01
- status: proven
- detail: Zeighami and Shahabi; Croquevielle et al. (stated in S3's related work; the dynamic result seen also in the search summary of 2411.06241). What is missing: tight bounds under updates without independence assumptions.
- type: expected-time upper bounds under assumptions
- used: not used
- mark: in source
- source: S3
### R: A drop-in learned index (or learned cardinality estimator) that keeps a stated worst-case error guarantee for lookups, range counts and cardinality estimates, with a proved lower bound on the model size needed for a given error guarantee.
- topic: INF-01
- status: partial
- detail: Zeighami and Shahabi (arXiv 2411.06243), search summary only: necessary conditions on model size for worst-case error guarantees, and information-theoretic lower bounds. S3 notes that the two frameworks disagree on scaling (log(1/eta) bits versus 1/eta). What is missing: matching upper bounds and handling of dynamic workloads.
- type: guaranteed error, model-size bound
- used: not used
- mark: in source
- source: S6
### R: Accurate record linkage (grouping records that refer to the same entity when no unique identifier exists) is information-theoretically impossible in simple models: when the number of entities is small relative to the number of records, or entities are not far apart relative to noise, the achievable fraction of correctly resolved records stays bounded away from one; and when several entities have identical recorded features, a stated information-theoretic bound limits the best possible accuracy.
- topic: COMP.data.data-integration-and-cleaning
- status: proven
- detail: Johndrow, Lum, Dunson (S5), for Gaussian mixture models with known parameters; conditions under which accuracy stays bounded away from zero as records grow. They add that population-size estimation can still be accurate when fine matching is not. Overturned my assumption that the difficulty of linkage is only computational: even the idealised statistical problem is hard.
- type: impossibility with minimal conditions
- used: informs caution in human-rights and census record linkage
- mark: in source
- source: S5
### R: The Fellegi-Sunter rule is the optimal way to decide, from a similarity pattern between two records, among match, non-match and possible match: it minimises the number of possible matches at fixed error rates, by thresholding the likelihood ratio.
- topic: COMP.data.data-integration-and-cleaning
- status: proven
- detail: Fellegi and Sunter 1969 (referred to in S5's introduction as the basic framework). Assumes pairwise independence of decisions; transitive consistency across a whole clustering is not covered.
- type: optimal decision rule
- used: standard in census and health record linkage
- mark: in source
- source: S5
### R: Query evaluation with a guarantee on the number of oracle questions when records are clustered by asking people or a model whether two records match: tight bounds on the number of questions needed to recover all clusters, as a function of cluster sizes and how well a similarity measure separates matching from non-matching pairs.
- topic: COMP.data.data-integration-and-cleaning
- status: partial
- detail: Mazumdar and Saha (arXiv 1702.01208), search summary only. What is missing: bounds for noisy answers combined with a similarity prior in realistic generative models.
- type: query complexity
- used: crowdsourced deduplication heuristics
- mark: in source
- source: S6
### R: Data exchange: given schema mappings expressed as tuple-generating dependencies that are weakly acyclic, a canonical universal solution can be computed in polynomial time by the chase, and the certain answers of any union of conjunctive queries are computed on it.
- topic: COMP.data.data-integration-and-cleaning
- status: proven
- detail: Fagin, Kolaitis, Miller, Popa 2005 (from memory, own). Does not cover mappings that need arbitrary recursion, and gives no help for choosing the mapping itself.
- type: guarantee for compiled integration
- used: schema-mapping tools
- mark: own
- source: prior
### R: Consistent query answering (answering a query over a database that violates its keys, with the answer true in every repair): for conjunctive queries without self-joins and with one primary key per table, the problem is either expressible in first-order logic, or in polynomial time but not first-order, or coNP-complete, and which case holds is decidable from the query.
- topic: COMP.data.data-integration-and-cleaning
- status: partial
- detail: Koutris and Wijsen 2015 and later (own, from memory). Open: queries with self-joins, other constraints, and aggregate queries.
- type: complexity trichotomy
- used: a few research systems
- mark: own
- source: prior
### R: Ontology-mediated queries (queries over data plus description-logic rules) have a dichotomy between first-order-rewritable or polynomial-time and coNP-hard behaviour exactly when the constraint satisfaction dichotomy holds; the latter was proved by Bulatov and Zhuk in 2017.
- topic: COMP.data.graph-data-and-knowledge-bases
- status: proven
- detail: Bienvenu, ten Cate, Lutz, Wolter 2014 for the equivalence; Bulatov, Zhuk 2017 for the constraint satisfaction dichotomy (own, from memory). What is missing: effective decision of which side an ontology falls on in the most expressive logics.
- type: dichotomy transferred between fields
- used: not used outside the field
- mark: own
- source: prior
### R: Locality-sensitive hashing for c-approximate nearest neighbours in Euclidean space achieves query time n^(1/c^2) in the data-independent case, which is optimal for data-independent hashing, and data-dependent hashing improves the exponent to 1/(2c^2 - 1).
- topic: ACM-information-retrieval
- status: proven
- detail: Indyk-Motwani, Andoni-Indyk; lower bound for data-independent hashing by O'Donnell, Wu, Zhou; data-dependent exponent by Andoni and Razenshteyn 2015 (from memory, own). Says nothing on the graph-based indexes used in practice.
- type: matching upper and lower bounds
- used: vector search at the exponent level; graph indexes dominate in practice
- mark: own
- source: prior
### R: Graph-based nearest-neighbour search indexes (as used in vector databases) have worst-case search guarantees only for specially constructed graphs; popular implementations can be forced into poor behaviour, and no checkable data condition under which the common indexes give guaranteed recall at stated size is known.
- topic: ACM-information-retrieval
- status: open
- detail: Indyk and Xu 2023 give worst-case analyses of DiskANN-style search (own, from memory, not verified here); a related held leaf is D-C6. What is missing: a testable condition on a dataset giving a recall guarantee for the actual graphs built.
- type: guarantee for a deployed structure
- used: not used
- mark: own
- source: prior
### R: Space-optimal approximate distinct counting: an estimate within a (1 plus or minus eps) factor needs and can be done with a number of bits of order 1/eps^2 plus log n, matching the lower bounds, by a sketch of the HyperLogLog type with a smarter estimator.
- topic: INF-16
- status: proven
- detail: Kane, Nelson, Woodruff 2010 (own, from memory). The constants in the best practical sketches are above the optimum.
- type: matching bounds
- used: HyperLogLog is in every large analytic engine
- mark: own
- source: prior
### R: Rank and select over a bit-string of length n take constant time within n plus a lower-order term of bits; compressed full-text indexes (FM-index, r-index) answer pattern queries in space close to the compressed text size.
- topic: COMP.data.data-compression-for-databases
- status: proven
- detail: Jacobson, Clark-Munro, Patrascu for rank and select; Ferragina-Manzini for the FM-index; Gagie, Navarro, Prezza for space proportional to the number of runs in the transform (own, from memory). Compressed structures cost more per operation than plain arrays in practice.
- type: succinct data structures
- used: genomics search, compressed column stores
- mark: own
- source: prior
### R: Elias-Fano coding stores a monotone sequence of n values from a universe of size u in about n log(u/n) plus 2n bits with constant-time access, within about half a bit per element of the information-theoretic minimum; the best partition of a sorted list of document identifiers into blocks with different codes can be found optimally in near-linear time.
- topic: COMP.data.data-compression-for-databases
- status: proven
- detail: Elias 1974, Fano 1971; Ottaviano and Venturini 2014 for partitioned Elias-Fano (own, from memory). No rule is known with a proven gap to the optimum for choosing among all column encodings in a column store.
- type: near-optimal code with optimal parameter choice
- used: search engine posting lists
- mark: own
- source: prior
### R: Dynamic time warping distance and the discrete Frechet distance between two time series of length n cannot be computed in time O(n^(2-eps)) for any eps > 0 unless the strong exponential time hypothesis fails; so all fast similarity search in time series relies on lower-bound filters or approximation.
- topic: COMP.data.time-series-and-spatial-data
- status: proven
- detail: Bringmann 2014 for Frechet; Bringmann and Kunnemann 2015 and Abboud, Backurs, Williams 2015 for dynamic time warping (own, from memory). Conditional on the hypothesis.
- type: conditional lower bound
- used: justifies lower-bound pruning such as LB_Keogh in time-series databases
- mark: own
- source: prior
### R: A theorem bounding the long-run effect of a recommender on what users are shown: for a stated user model and ranking policy, how far the distribution of exposure can drift from its initial state, as a function of the policy's parameters, with a certificate checkable from logs.
- topic: COMP.data.search-engines-and-recommender-systems
- status: open
- detail: Known results are for specific toy dynamical models (feedback loops that concentrate exposure) and simulations; no theorem is model-free. What is missing: a model class general enough to be tested on real data and a bound within it.
- type: dynamics bound for a deployed system
- used: not used
- mark: own
- source: prior
### R: Incremental view maintenance for a whole query language: a formal calculus (DBSP) in which any query built from the operators of relational algebra, aggregation, and recursion has an incremental version that is provably equal to recomputation on the cumulative stream, with cost proportional to the change for linear operators.
- topic: INF-16
- status: proven
- detail: Budiu et al., VLDB 2023, with machine-checked proofs of the core theorems (own, from memory; check before use). Cost guarantees for non-linear operators (outer joins, top-k, windows) are not proportional to the change; these are held as open leaves R3-SYS-021 to R3-SYS-024.
- type: correctness of incrementalisation for a language
- used: Feldera engine
- mark: own
- source: prior

## Link hints
- AGM bound and worst-case optimal joins with V-375: the target of one engine fast on ordinary queries and optimal on cyclic ones.
- Yannakakis zero-overhead algorithms with V-375: instance-optimal on acyclic joins without regression against hash joins.
- Robust predicate transfer with V-373: makes plan choice insensitive to size-estimate errors on acyclic queries.
- Robust predicate transfer with V-383: same, for stale statistics in shared warehouses.
- q-hierarchical dichotomy with V-376: says exactly which views are constant-time maintainable.
- q-hierarchical dichotomy with V-377: the conditional lower bound the best-possible-time target would have to meet.
- Dynamic evaluation under functional dependencies with V-386: the open classification is exactly "queries that look hard but are easy given keys".
- Triangle counting under updates with V-377: a worked tight case for cyclic queries.
- Learned-index lower bound with V-374: states the regime where a learned B-tree replacement cannot win.
- Guaranteed-error learned operations with V-384: no-worse-than guarantee for learned components.
- Record-linkage impossibility with V-379: states what error rates are unreachable at any cost.
- Fellegi-Sunter rule with V-379: optimal pairwise rule; the open step is cluster-level guarantees.
- Data exchange chase with V-378: compiled merging of sources under mapping constraints.
- Ontology-mediated query dichotomy with V-380: consistent categories under rules.
- Elias-Fano and partitioned codes with V-382: a model for a rule with known gap to best.
- DBSP incrementalisation with V-376: ordinary SQL views kept current with a proved meaning.

## Impressions
The most transferable results are the dichotomy and no-regression types: a sharp class boundary plus an algorithm that never loses to the incumbent. The join-optimality results (S1, S2) look closest to ready for machine checking because the open problems are stated as exact inequalities over entropy functions. Learned-index and learned-optimizer theory is young and mostly lower bounds. Dynamic query evaluation lower bounds all rest on a conjecture; a proof without it would be a major result. The recommender area has almost no theorems of the kind wanted.

## Not covered
Spatial indexing, geometric range searching, graph database query languages and regular path queries, transaction and concurrency theory (partly in COMP.systems), top-k and rank aggregation theory, differential-privacy-based data release (excluded), and string similarity joins.
