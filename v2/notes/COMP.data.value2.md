# COMP.data: Data, databases and information retrieval (value pass)

## Before reading
This subfield builds the software that stores, joins, searches and recommends over data: database engines and their query planners, stream processors that keep answers current as data arrives, tools that merge records from many sources, knowledge graphs, search and recommendation engines, and the compression and indexing that make them fast. The money is in cloud data warehouses (tens of billions of dollars a year in spending, much of it wasted on poor plans and recomputation), in the large human labour of preparing data (the commonly quoted figure is that data preparation and integration take most of an analyst's time), and in recommendation and search, which drive the revenue of the largest advertising companies. Stalled or laboratory-only capabilities I can think of, topic by topic. Database engines: a query planner that never picks a catastrophic plan when its size estimates are wrong; learned indexes (indexes that are small models of the data) that cope with inserts, many threads and disks; join algorithms that are optimal in the worst case yet not slower on ordinary queries. Streams and views: a database view that updates itself cheaply for any query written in ordinary SQL, with well-defined behaviour under concurrent transactions. Integration and cleaning: connecting hundreds of sources without a person drawing the mapping for each; deciding which records refer to the same real-world thing at a stated error rate. Knowledge graphs: building one from text with a consistent set of categories that stays consistent as the world changes (the Semantic Web promise). Search and recommendation: systems whose long-run behaviour (not just next-click accuracy) is understood. Time series and space: one index that serves both. Compression: choosing an encoding per column by a rule. What the field has given up on: exact cardinality estimation (guessing how many rows a step will produce), a general-purpose replacement for the cost-based optimizer written in the 1970s, and fully automatic integration. What it would build if a design could be guaranteed correct beforehand: planners and views with proved cost bounds. What only works when an expert tunes it: choice of indexes, join order, attribute order for the new join algorithms, and the matching rules in entity resolution.

NOTE ON METHOD: the first version of this note was written when page downloads were blocked (search summaries only). In a second step, arxiv pages were opened with curl and read (S1b, S2b, S3b, S5b, S6b, S8b below, with the part read stated); the leaves were revised. vldb.org and the Snowflake paper stayed blocked.

## Sources
- S1 | https://arxiv.org/abs/2605.23815 and https://www.vldb.org/pvldb/vol15/p3004-wongkham.pdf (learned indexes in RocksDB; VLDB 2022 study of learned indexes) | read in full: no (search summary only) | no learned index yet handles concurrent updates and persistence as well as the B+-tree; some designs regress under many threads; only 3.2 times smaller once leaf layers are counted; choosing an index for an unknown workload is itself hard; these are design questions | new leaves: 1
- S2 | https://arxiv.org/html/2602.07336v1 (Alibaba MaxCompute learned query optimizer) and https://arxiv.org/pdf/2210.13625 (Microsoft steered optimizer) | read in full: no (search summary only) | learned optimizers assume idealised settings, dynamic multi-tenant environments cause large plan-cost variance, regressions are hard to catch beforehand, replacing the whole optimizer is impractical so systems only steer the old one; both firms report working steering deployments (Alibaba up to 30 percent CPU cost saving, self-reported); design questions | new leaves: 1
- S3 | https://arxiv.org/pdf/2510.20082 (Query Optimization in the Wild) | read in full: no (search summary only) | industry hesitant on learned optimizers because production systems are complex and need explainability and debuggability | new leaves: 0
- S4 | https://www.vldb.org/pvldb/vol13/p1891-freitag.pdf and https://arxiv.org/pdf/1803.09930 (worst-case optimal joins) | read in full: no (search summary only) | need indexes on all attribute orders, rarely beneficial on standard benchmarks, best versus worst attribute order differs more than 16 times, index build is slow; design questions | new leaves: 1
- S5 | https://arxiv.org/html/2404.17679v1 (Olteanu, dynamic query evaluation survey) and https://www.vldb.org/pvldb/vol18/p5153-zhou.pdf (Alibaba) and Snowflake Dynamic Tables paper (via summary) | read in full: no (search summary only) | optimality of incremental view maintenance for all conjunctive queries is open and tied to fine-grained complexity; Snowflake lists manual incrementalisation, differing SQL semantics, underspecified transaction isolation with views; design/theory questions | new leaves: 2
- S6 | https://arxiv.org/pdf/1905.06397 (end-to-end entity resolution survey) | read in full: no (search summary only) | summary names open directions only; nothing on which steps stay manual | new leaves: 1
- S7 | https://arxiv.org/pdf/2512.00590, https://arxiv.org/pdf/2309.17255, https://arxiv.org/pdf/2511.05991 (knowledge graph construction) | read in full: no (search summary only) | automatic pipelines struggle to type and disambiguate entities under an ontology; class-level ontology alignment performs poorly on benchmarks; ontology-based approaches costly to maintain and brittle as terminology changes | new leaves: 1
- S8 | https://arxiv.org/pdf/1902.10730, https://arxiv.org/html/2307.01221v1, https://arxiv.org/pdf/2602.16315 (recommender feedback loops) | read in full: no (search summary only) | evidence on filter bubbles mixed; static evaluation misses long-run dynamics; models rely on simplifying assumptions | new leaves: 1
- S9 | search summaries on schema matching (Stonebraker/Tamr paper, Microsoft Research) | read in full: no | manual schema mapping stops scaling beyond tens of sources; one secondhand claim that over 70 percent of integration time goes to mapping and validation (unverified) | new leaves: 1

- S1b | https://arxiv.org/html/2605.23815 (Vashisth et al. 2026, learned indexing in RocksDB) | read in full: abstract and introduction in full, rest of paper not read | no learned index matches the B-tree on concurrent updates and persistence; write buffers replaced often defeat model warm-up; the authors blame design, and propose splitting by level | new leaves: 0
- S2b | https://arxiv.org/html/2602.07336v1 (Alibaba MaxCompute, SIGMOD industrial 2026; read abstract, introduction and conclusion in full, experiments not read) and https://arxiv.org/pdf/2510.20082 (Query Optimization in the Wild, 6 pages, read most of it) | read in full: partly | four obstacles for deployable learned optimizers: plan cost varies with cluster load (5,000+ machines), statistics are often stale or missing, trial-and-refine is too expensive or dangerous in a shared system, benefit differs by workload (100,000+ projects); the second paper adds the cost model's outdated assumptions and the industry shift to avoiding bad plans; mostly design | new leaves: 3
- S5b | https://arxiv.org/html/2404.17679v1 (Olteanu, Recent Increments in Incremental View Maintenance) | read in full: partly (abstract, introduction, section 4.4 and conclusion; the rest skimmed) | optimal maintenance known for q-hierarchical and some extensions; otherwise open; theory question | new leaves: 1
- S6b | https://ar5iv.labs.arxiv.org/html/1905.06397 (end-to-end entity resolution survey) | read in full: conclusion only | volume, variety, velocity, veracity; engineering view | new leaves: 0
- S8b | https://arxiv.org/html/2309.17255 (knowledge graphs for the life sciences) | read in full: conclusion and overall challenges only | evolution and quality assurance, heterogeneity, human oversight | new leaves: 0
- S9b | https://ar5iv.labs.arxiv.org/html/1902.10730 (Degenerate feedback loops in recommender systems) | read in full: abstract and conclusion | theory exists for the simple case | new leaves: 0

## Value leaves
### V: A query planner that never chooses a catastrophic plan, even when its guesses about intermediate result sizes are badly wrong
- topic: INF-01
- wants: operators and users of cloud data warehouses and database vendors
- state: stalled
- worth: speculative: cloud analytics spending is tens of billions of dollars a year and a few catastrophic plans cause most of the timeouts and wasted compute; Alibaba reports up to 30 percent CPU saving from steering alone (S2, self-reported)
- model: designed
- obstacles: size estimates are wrong by orders of magnitude on multi-way joins; the standard cost model assumes one query at a time, independent predicates and key-to-key joins, and more detail adds more assumptions (S2b, Table 1, read: the authors blame these design assumptions); learned replacements regress on some queries and cannot be shown safe before running (S2); replacing the whole optimizer is impractical (S2, S2b: 'pacemaker, not heart transplant'). PARTLY ALREADY DONE: S2b reports the industry goal has already shifted from the best plan to avoiding really bad plans, using robust execution (Bloom and bitmap filters; adaptive re-planning at run time), and cites a proof that SQL Server's bitmap filters with its optimizer give instance-optimal plans for acyclic joins. What is still missing is the same guarantee for cyclic joins and for queries whose sizes are unknown
- practice: hand-written hints, plan steering with a safety fallback to the old plan (Microsoft SCOPE, Alibaba), query re-optimization mid-run (SQL Server, Oracle, BigQuery, Databricks), Bloom filters to tolerate bad join orders, DBA tuning
- math: a plan choice rule with a proved worst-case ratio to the best plan given only bounds (not point estimates) on sizes, extending the acyclic-join result to cyclic queries, computable in practice
- mark: in source
- source: S2b

### V: A learned or model-based index that is a drop-in replacement for the B-tree: handles inserts, many threads, disk storage and shifting data, with no worse tail latency
- topic: INF-01
- wants: database and key-value store vendors; storage-heavy cloud services
- state: stalled
- worth: speculative: indexes take a large share of memory and cache in database servers; the promise was several times smaller and faster; the only deployed case I know of is the Google Bigtable variant for read-heavy disk data
- model: designed
- obstacles: no design yet matches the B+-tree on concurrent updates and persistence (S1, design question); poor tail latency and workload sensitivity; fitting the model costs time under writes
- practice: B-trees and log-structured trees, tuned by hand. Partial answer (S1b, read abstract and introduction in full): a 2026 McGill system splits the job in a log-structured store, using a different learned index for the in-memory write buffer and for the read-only files on disk; the authors say 'nearly a decade later, learned indexes are not yet used in production systems' and that a single index matching the B-tree both in memory and on disk 'might not yet exist'. Write buffers that are replaced often defeat the model's warm-up (S1b)
- math: an index structure whose size, lookup time and update time are bounded for any data distribution in terms of a measurable property of the data (for example how well it is approximated by a piecewise-linear curve), under concurrent access
- mark: in source
- source: S1b

### V: One join engine that is as fast as today's hash joins on ordinary queries and asymptotically optimal on hard cyclic ones (triangles, patterns in graphs), with no hand tuning
- topic: INF-01
- wants: graph and relational database vendors; analysts running pattern queries
- state: works at toy scale
- worth: speculative: relational and graph engines run triangle and pattern queries orders of magnitude slower than the worst-case optimal algorithms on skewed data; unification would remove the need for separate graph databases
- model: designed
- obstacles: needs indexes on every attribute order; attribute order changes speed by more than 16 times and nobody has a rule to pick it (S4, design question); index build is slow; no benefit on common benchmarks (S4)
- practice: used in niche read-only graph systems with heavy precomputation; relational engines use binary joins
- math: an attribute-order choice rule with a proved ratio to the best order, and index structures that can be built lazily in time proportional to what the query touches
- mark: in source
- source: S4

### V: Database views that stay current for any query written in ordinary SQL, at a cost far below recomputation, with a clear meaning under concurrent transactions
- topic: INF-16
- wants: data warehouse users, dashboards, feature stores for machine learning, anyone running recurring reports
- state: stalled
- worth: speculative: recurring queries over large tables are a large part of warehouse spend; compute saving scales with how much of each query result is unchanged between runs
- model: designed
- obstacles: today a person must rewrite the query into incremental form by hand, or the system supports only a restricted fragment of SQL (Snowflake Dynamic Tables paper via S5, design); SQL dialects differ in meaning; transaction isolation with views is underspecified (S5, design question); streaming engines are tuned for sub-second latency and fit relaxed-latency use poorly. CORRECTION from S5b (Olteanu survey, read: abstract, introduction, section 4.4 and conclusion): automatic incremental maintenance for rich query languages already exists as a published method (DBSP, VLDB 2023, cited there), so the target is its practical coverage and cost, not existence
- practice: hand-written incremental pipelines, scheduled full recomputation, partial support in a few engines (Materialize, Snowflake, Feldera-style engines)
- math: a compositional update rule (a derivative of a query) that covers all of SQL including aggregates, outer joins and nulls, with a proved cost bound relative to the size of the change
- mark: in source
- source: S5, S5b

### V: Updating the answer to any join query as the data changes, in the best possible time per change, with the best possible time known
- topic: INF-16
- wants: stream processing and graph systems; fraud and monitoring teams (non-adversarial uses: logistics, telemetry)
- state: works at toy scale
- worth: speculative: if matching upper and lower bounds were found for all conjunctive queries, engines could pick maintenance strategies by a formula instead of experiment
- model: designed
- obstacles: optimality for the whole class of conjunctive queries is open and is linked to fine-grained complexity conjectures (Olteanu survey, S5b, read in part; theory question, not physics). The survey shows constant-time updates and constant-delay output are known for a precisely described class (queries called q-hierarchical) and extended by using keys, insert-only workloads and static tables; the authors say each advance is 'a small increment' and the problem 'remains rich of challenges'
- practice: DBToaster, F-IVM and Dynamic Yannakakis prototypes, each best on a subclass
- math: matching upper and lower bounds on update time for every conjunctive query, with a practical algorithm reaching them
- mark: in source
- source: S5b

### V: Merging records from hundreds of sources into one consistent table without a person mapping each source by hand
- topic: COMP.data.data-integration-and-cleaning
- wants: hospitals, manufacturers, retailers, governments, researchers combining data
- state: works at cost
- worth: speculative: integration and preparation commonly take most of an analyst's time; one unverified figure says over 70 percent of integration time goes to mapping and validation (S9)
- model: fitted
- obstacles: schema matching depends on names and units, not a formal meaning (design question); matched mappings go stale when sources change (S9); human experts remain the check
- practice: manual mapping with expert review, machine matching suggestions, learned matchers reducing labelling by up to 81 percent (S9, Microsoft Research)
- math: a formal notion of correct mapping that composes, so mappings between many sources are derived from pairs and checked for consistency (cycles of mappings must agree)
- mark: in source
- source: S9

### V: Deciding which records refer to the same person, product or place at a stated error rate and fixed cost on billions of records
- topic: COMP.data.data-integration-and-cleaning
- wants: statistical offices, health registries, retailers, libraries
- state: works at cost
- worth: speculative: official statistics and health research use linked records for population-level studies that otherwise need costly surveys
- model: fitted
- obstacles: matching rules and thresholds are tuned by experts per dataset; error rates are measured on labelled samples, not guaranteed (S6b, conclusion read: the survey names volume, variety, velocity and veracity of data as the four challenges and views the task as engineering, wanting plug-and-play systems; it gives no guarantee-style open problem); cost grows with blocking (candidate generation) quality
- practice: blocking plus similarity rules plus manual review; machine-learned matchers with labelled samples
- math: a matching procedure whose false-merge and false-split rates can be bounded from a small audit sample, with sub-quadratic candidate generation
- mark: own
- source: S6

### V: Building a knowledge graph from documents with one consistent set of categories that stays consistent as the world and the wording change
- topic: COMP.data.graph-data-and-knowledge-bases
- wants: scientists (biomedicine, materials), enterprises, public bodies
- state: stalled
- worth: speculative: much of science's literature is unusable by machine; large corporate efforts built knowledge graphs by hand at high cost
- model: fitted
- obstacles: typing and disambiguating entities under an ontology (S7, mix of design and learning); class-level ontology alignment performs poorly (S7, life-science review); ontology approaches are costly to maintain and brittle as terminology changes (S7); the original Semantic Web promise (global machine-readable web) stalled for similar reasons (my knowledge, not in the search results)
- practice: hand-curated ontologies with expert editors; language models used for extraction with human review. S8b (life-science knowledge graph review, conclusion read) lists evolution and quality assurance as the first open problem (graphs go out of date; error detection and correction; need for schema and constraint languages to verify quality), then heterogeneity across domains, and human oversight
- math: a notion of consistency of an evolving ontology and an update procedure that preserves it, with a bound on how much must be revised when one category changes
- mark: in source
- source: S7

### V: Recommendation and search systems whose long-run effect on what people see is understood and bounded, not only their next-click accuracy
- topic: COMP.data.search-engines-and-recommender-systems
- wants: platforms, regulators, and users who want diverse results
- state: works at cost
- worth: speculative: recommenders steer a large share of media time worldwide; a design that provably avoids runaway narrowing would matter, though the harm itself is disputed (S8: evidence for filter bubbles is mixed)
- model: fitted
- obstacles: the model of user interest is fitted and simplified (S8); static offline evaluation misses long-term dynamics (S8, design question); no agreed definition of the harm
- practice: A/B tests over weeks, diversity re-ranking by hand-set rules
- math: PARTLY DONE: Jiang et al. 2019 (S9b, abstract and conclusion read) give sufficient conditions for degeneration and find that continuous random exploration and a candidate pool growing at least linearly slow it, while an oracle model speeds it up; their limits are that user interests are hidden and items and users are assumed independent. What remains is the same for dependent users and items and a rule usable on a live system
- mark: in source
- source: S8

### V: Choosing the compression scheme for each column of a database by a rule with a known gap to the best, instead of by trial
- topic: COMP.data.data-compression-for-databases
- wants: warehouse and time-series database vendors
- state: works at cost
- worth: speculative: storage and scan costs scale with compressed size; a few percent matter at petabyte scale
- model: designed
- obstacles: none from sources (no search was run on this topic); I believe choice among encodings is by sampling and heuristics
- practice: sample-based selection, per-vendor defaults
- math: a bound on how far a sampled choice can be from the best encoding for the whole column
- mark: own
- source: prior

### V: Choosing the cheapest plan in a shared cloud warehouse when machine load changes and table statistics are stale or missing
- topic: INF-01
- wants: cloud data warehouse operators (Alibaba MaxCompute serves over 40 million queries a day) and their tenants
- state: stalled
- worth: speculative: Alibaba reports up to 30 percent CPU cost saving in its steering approach (S2b, self-reported); on warehouse scale that is a very large compute bill
- model: designed
- obstacles: plan cost depends on the load of a pool of over 5,000 machines, so the same plan has widely varying cost (S2b, design: existing cost models assume a fixed environment); statistics are not maintained by default and are stale or missing (S2b); trial-and-refine is impractical because candidate plans can cost enormous CPU (S2b)
- practice: steering the native optimizer with knobs; the authors' own framework (LOAM) encodes the environment in the cost model and gives a bound on achievable performance for unseen environments
- math: a cost model with a proved error bound that is explicit about load variance, and a plan choice rule that works when statistics are absent
- mark: in source
- source: S2b

### V: Adding a learned component to a database with a guarantee that it never does worse than the old component
- topic: INF-01
- wants: database vendors and cloud operators
- state: stalled
- worth: speculative: every learned optimizer, index or tuner runs into the same fear of a regression in production, which is why 'pacemaker' (assist) designs win over replacement (S2b)
- model: designed
- obstacles: regressions are hard to catch upfront and online learning can produce disastrous plans in a shared system (S2, S2b); production systems need explainability and debuggability (S2b); learned parts have uncertain benefit across workloads (S2b)
- practice: fall back to the last known good plan (SQL Server automatic plan correction), validation models, steering with a bounded set of changes
- math: a safe-learning wrapper with a proved no-regression bound, relative to the baseline, that holds under shifts in workload
- mark: own
- source: S2b

### V: Predicting before deployment whether a learned optimizer will help a given customer workload
- topic: INF-01
- wants: cloud data warehouse operators with many tenants
- state: works at toy scale
- worth: speculative: S2b says universal deployment is neither efficient nor sustainable across over 100,000 user projects with different workloads; a reliable predictor avoids wasted effort and regressions
- model: fitted
- obstacles: benefit differs by project in ways not explained by simple features (S2b); the authors use a lightweight ranker, not a guarantee
- practice: a project selector built from filter rules and a learned ranker (S2b)
- math: none seen
- mark: in source
- source: S2b

### V: A streaming engine that exploits keys and constraints in the data to get constant-time updates automatically for queries that look hard
- topic: INF-16
- wants: stream processing and view maintenance engines; data warehouse users
- state: works at toy scale
- worth: speculative: higher maintenance throughput than earlier methods in the reported academic and industrial settings (S5b), with no estimate of money
- model: designed
- obstacles: gains depend on query shape, primary and foreign key constraints, update type (insert-only versus insert-delete) and update frequencies, and no engine picks the strategy automatically for general SQL (S5b, design question); intermediate inconsistent states during out-of-order updates must be allowed while the committed state stays consistent (S5b)
- practice: hand-chosen strategies in research engines (F-IVM and others)
- math: a classification of queries with constraints by their best update time and an optimiser that selects the matching maintenance plan
- mark: in source
- source: S5b

## Impressions
The strongest pattern is that the unmet capabilities are not missing mathematics for one narrow task but missing rules for choices that experts make by hand: the join order, the attribute order, the index, the encoding, the matching threshold. In each case the reported failure is a design problem (no rule with a guarantee), not physics, which fits the owner's taste. The most promising for a mathematical result are the planner that is safe under wrong estimates, the attribute-order rule for worst-case optimal joins, and a complete incremental view maintenance theory for SQL. The weakest are the recommender and knowledge-graph leaves, where the model is fitted and the target is vague. A caution: several leaves (views, planner safety) have working industrial partial answers (steering, restricted incremental views), so the target must be the general guarantee, not the feature.

## Not covered
In the first step no page was opened. In the second step six arxiv pages were opened but several only in part (see Sources S1b to S9b); none of the four required full reads was of a whole paper, though the Alibaba and industry papers were read mostly in full except experiments. The vldb.org learned-index study, the Snowflake Dynamic Tables paper and DBSP itself were not read. I ran 8 searches (4 on failed technologies, 4 on open problems). Not searched: time-series and spatial indexes specifically (the search for them returned only worst-case-optimal join material), compression, search engine indexing, and column stores. The first-round note did not exist for this subfield.
