# COMP.data: Data, databases and information retrieval (value pass)

## Before reading
This subfield builds the software that stores, joins, searches and recommends over data: database engines and their query planners, stream processors that keep answers current as data arrives, tools that merge records from many sources, knowledge graphs, search and recommendation engines, and the compression and indexing that make them fast. The money is in cloud data warehouses (tens of billions of dollars a year in spending, much of it wasted on poor plans and recomputation), in the large human labour of preparing data (the commonly quoted figure is that data preparation and integration take most of an analyst's time), and in recommendation and search, which drive the revenue of the largest advertising companies. Stalled or laboratory-only capabilities I can think of, topic by topic. Database engines: a query planner that never picks a catastrophic plan when its size estimates are wrong; learned indexes (indexes that are small models of the data) that cope with inserts, many threads and disks; join algorithms that are optimal in the worst case yet not slower on ordinary queries. Streams and views: a database view that updates itself cheaply for any query written in ordinary SQL, with well-defined behaviour under concurrent transactions. Integration and cleaning: connecting hundreds of sources without a person drawing the mapping for each; deciding which records refer to the same real-world thing at a stated error rate. Knowledge graphs: building one from text with a consistent set of categories that stays consistent as the world changes (the Semantic Web promise). Search and recommendation: systems whose long-run behaviour (not just next-click accuracy) is understood. Time series and space: one index that serves both. Compression: choosing an encoding per column by a rule. What the field has given up on: exact cardinality estimation (guessing how many rows a step will produce), a general-purpose replacement for the cost-based optimizer written in the 1970s, and fully automatic integration. What it would build if a design could be guaranteed correct beforehand: planners and views with proved cost bounds. What only works when an expert tunes it: choice of indexes, join order, attribute order for the new join algorithms, and the matching rules in entity resolution.

IMPORTANT NOTE ON METHOD: in this run every web page fetch was blocked (the network allows only searches, not downloads; arxiv.org, vldb.org, springer, pmc and others all failed). No page was opened. All source claims below come from search result summaries and from my own knowledge. This is weaker than the brief asks for.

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

## Value leaves
### V: A query planner that never chooses a catastrophic plan, even when its guesses about intermediate result sizes are badly wrong
- topic: INF-01
- wants: operators and users of cloud data warehouses and database vendors
- state: stalled
- worth: speculative: cloud analytics spending is tens of billions of dollars a year and a few catastrophic plans cause most of the timeouts and wasted compute; Alibaba reports up to 30 percent CPU saving from steering alone (S2, self-reported)
- model: designed
- obstacles: size estimates are wrong by orders of magnitude on multi-way joins and no planner knows how wrong (design question); learned replacements regress on some queries and cannot be shown safe before running (Microsoft and Alibaba, S2, attribute to design and operational maturity); replacing the whole optimizer is impractical (S2)
- practice: hand-written hints, plan steering with a safety fallback to the old plan, query re-optimization mid-run, DBA tuning
- math: a plan choice rule with a proved worst-case ratio to the best plan given only bounds (not point estimates) on sizes, computable in practice
- mark: in source
- source: S2

### V: A learned or model-based index that is a drop-in replacement for the B-tree: handles inserts, many threads, disk storage and shifting data, with no worse tail latency
- topic: INF-01
- wants: database and key-value store vendors; storage-heavy cloud services
- state: stalled
- worth: speculative: indexes take a large share of memory and cache in database servers; the promise was several times smaller and faster; the only deployed case I know of is the Google Bigtable variant for read-heavy disk data
- model: designed
- obstacles: no design yet matches the B+-tree on concurrent updates and persistence (S1, design question); poor tail latency and workload sensitivity; fitting the model costs time under writes
- practice: B-trees and log-structured trees, tuned by hand
- math: an index structure whose size, lookup time and update time are bounded for any data distribution in terms of a measurable property of the data (for example how well it is approximated by a piecewise-linear curve), under concurrent access
- mark: in source
- source: S1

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
- obstacles: today a person must rewrite the query into incremental form by hand, or the system supports only a restricted fragment of SQL (Snowflake Dynamic Tables paper via S5, design); SQL dialects differ in meaning; transaction isolation with views is underspecified (S5, design question); streaming engines are tuned for sub-second latency and fit relaxed-latency use poorly
- practice: hand-written incremental pipelines, scheduled full recomputation, partial support in a few engines (Materialize, Snowflake, Feldera-style engines)
- math: a compositional update rule (a derivative of a query) that covers all of SQL including aggregates, outer joins and nulls, with a proved cost bound relative to the size of the change
- mark: in source
- source: S5

### V: Updating the answer to any join query as the data changes, in the best possible time per change, with the best possible time known
- topic: INF-16
- wants: stream processing and graph systems; fraud and monitoring teams (non-adversarial uses: logistics, telemetry)
- state: works at toy scale
- worth: speculative: if matching upper and lower bounds were found for all conjunctive queries, engines could pick maintenance strategies by a formula instead of experiment
- model: designed
- obstacles: optimality for the whole class of conjunctive queries is open and is linked to fine-grained complexity conjectures (Olteanu survey, S5; theory question, not physics)
- practice: DBToaster, F-IVM and Dynamic Yannakakis prototypes, each best on a subclass
- math: matching upper and lower bounds on update time for every conjunctive query, with a practical algorithm reaching them
- mark: in source
- source: S5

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
- obstacles: matching rules and thresholds are tuned by experts per dataset; error rates are measured on labelled samples, not guaranteed (S6, only summary seen); cost grows with blocking (candidate generation) quality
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
- practice: hand-curated ontologies with expert editors; language models used for extraction with human review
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
- math: stability conditions for the feedback loop between recommendation and user preference (a dynamical system), giving a rule that keeps the loop away from degenerate fixed points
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

## Impressions
The strongest pattern is that the unmet capabilities are not missing mathematics for one narrow task but missing rules for choices that experts make by hand: the join order, the attribute order, the index, the encoding, the matching threshold. In each case the reported failure is a design problem (no rule with a guarantee), not physics, which fits the owner's taste. The most promising for a mathematical result are the planner that is safe under wrong estimates, the attribute-order rule for worst-case optimal joins, and a complete incremental view maintenance theory for SQL. The weakest are the recommender and knowledge-graph leaves, where the model is fitted and the target is vague. A caution: several leaves (views, planner safety) have working industrial partial answers (steering, restricted incremental views), so the target must be the general guarantee, not the feature.

## Not covered
No web page was opened (all downloads blocked), so none of the four required full reads happened. I ran 8 searches (4 on failed technologies, 4 on open problems). Not searched: time-series and spatial indexes specifically (the search for them returned only worst-case-optimal join material), compression, search engine indexing, and column stores. The first-round note did not exist for this subfield.
