# Leads: ACM:10002951.10002952 Information systems / Data management systems

All fetches went through a summarising fetch tool (WebFetch answers a prompt against the page), so every quote below is as relayed by that tool, not read raw.

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-DMS-001 | ACM:10002951.10002952 | term | "worst-case optimal join" algorithms; also "Leapfrog Triejoin (LFTJ)", "NPRR algorithm", "PANDA" | Ngo, arXiv 1803.09930 (2018), ar5iv, intro and Sec 5 (summarising fetch) | 2026-11-25 | |
| L-DMS-002 | ACM:10002951.10002952 | named problem | "Is the entropic bound computable?" (Open Problem 1) | Ngo 2018, Sec 6 (summarising fetch, quoted) | 2026-11-25 | |
| L-DMS-003 | ACM:10002951.10002952 | named problem | "What is the computational (query) complexity of computing the polymatroid bound?" (OP 2) | Ngo 2018, Sec 6 (summarising fetch) | 2026-11-25 | |
| L-DMS-004 | ACM:10002951.10002952 | named problem | "Characterize the class of degree constraints DC for which the polymatroid bound is tight." (OP 4); related OP 3 on "best constraint modification" | Ngo 2018, Sec 6 | 2026-11-25 | |
| L-DMS-005 | ACM:10002951.10002952 | named problem | "Find an algorithm running within the polymatroid bound that does not impose the poly-log (data) factor as in PANDA." (OP 5) | Ngo 2018, Sec 6 | 2026-11-25 | |
| L-DMS-006 | ACM:10002951.10002952 | named problem | "Develop a theory and practical algorithms for instance-optimal query evaluation." (OP 7); "average-case output size bound" (OP 6); "an optimizer for the multiway join operator" (OP 8) | Ngo 2018, Sec 6 | 2026-11-25 | |
| L-DMS-007 | ACM:10002951.10002952 | citation | Abo Khamis et al., "Joins via geometric resolutions: Worst case and beyond"; Ngo et al., "Beyond worst-case analysis for joins with minesweeper"; Nguyen et al., "Join processing for graph patterns: An old dog with new tricks"; Fagin, Lotem, Naor, "Optimal aggregation algorithms for middleware" (instance optimality) | Ngo 2018, Sec 6 (OP 7) | 2026-11-25 | |
| L-DMS-008 | ACM:10002951.10002952 | citation | Atserias, Grohe, Marx, "Size bounds and query plans for relational joins" (FOCS 2008): AGM bound, and a concentration result for average case not explored by DB community | Ngo 2018, Sec 6 (OP 6) | 2026-11-25 | |
| L-DMS-009 | ACM:10002951.10002952 | adopter | LogicBlox datalog engine (Leapfrog Triejoin, since about 2009) and RelationalAI use worst-case optimal joins as work-horse join; several academic systems also (refs 1,10,19,41,56 not named in fetch) | Ngo 2018, intro (summarising fetch) | 2026-11-25 | |
| L-DMS-010 | ACM:10002951.10002952 | source | Ngo, Re, Rudra, "Skew Strikes Back: New Developments in the Theory of Join Algorithms" (arXiv 1310.3314, 2013), closes with two open questions; not read | search result snippet only | 2026-11-25 | |
| L-DMS-011 | ACM:10002951.10002952 | term | "cardinality estimation"; Lohman: "The root of all evil, the Achilles Heel of query optimization"; errors "many orders of magnitude" vs cost model errors about 30% | Lan, Bao, arXiv 2101.01507 (2021), Sec 3-5 (summarising fetch) | 2026-11-25 | |
| L-DMS-012 | ACM:10002951.10002952 | named problem | Join order is NP-hard (Ibaraki and Kameda); "none of them meet the lower bound in [74]" (Ono, Lohman, join enumeration complexity) for DP enumeration methods | Lan, Bao 2021, Sec 5 | 2026-11-25 | |
| L-DMS-013 | ACM:10002951.10002952 | named problem | "All methods proposed to handle large queries are DP-based methods in the bottom-up manner"; how to make "the top-down search strategy support the large queries" | Lan, Bao 2021, Sec 5.3.2 | 2026-11-25 | |
| L-DMS-014 | ACM:10002951.10002952 | named problem | "How to make the models robust to workload shifts and data changes or to update models quickly is still an open question." (learned optimizers) | Lan, Bao 2021, Conclusion | 2026-11-25 | |
| L-DMS-015 | ACM:10002951.10002952 | category | (join-order / plan enumeration algorithm for large queries, optimality-gap vs. lower bound of enumeration complexity) | Lan, Bao 2021, Sec 5.3 | 2026-11-25 | |
| L-DMS-016 | ACM:10002951.10002952 | category | (cardinality estimator, provable error or worst-case guarantee; propagation of errors "from the leaves to root of the plan") | Lan, Bao 2021, Sec 3-5 | 2026-11-25 | |
| L-DMS-017 | ACM:10002951.10002952 | category | (worst-case optimal multiway join, output-size bound tightness under degree constraints) | Ngo 2018, Sec 6 | 2026-11-25 | |
| L-DMS-018 | ACM:10002951.10002952 | category | (cost model including "economic cost of running queries" in cloud, accuracy) | Lan, Bao 2021, Sec 4.4.2 | 2026-11-25 | |
| L-DMS-019 | ACM:10002951.10002952 | adopter | Cloud DBMS operators, SCOPE (Microsoft), PostgreSQL, DB2, DuckDB would change optimizer if a cardinality or join-order method came with a guarantee (T1 candidate; PostgreSQL is "used as a baseline in many publications") | Lan, Bao 2021 Sec 5; Leis et al. VLDB 2015 via search snippet | 2026-11-25 | |
| L-DMS-020 | ACM:10002951.10002952 | scale | PostgreSQL join-intermediate cardinality errors up to 10^8 under- and 10^4 over-estimation; plans "orders of magnitude slower" than best | Leis et al., "How good are query optimizers, really?" VLDB 2015, via search snippet only | 2026-11-25 | |
| L-DMS-021 | ACM:10002951.10002952 | citation | Leis et al., "How good are query optimizers, really?" PVLDB 2015 (JOB benchmark); also arXiv 2111.00163 (join ordering without cardinality estimates, 2021) | search snippets | 2026-11-25 | |
| L-DMS-022 | ACM:10002951.10002952 | term | "Join Order Benchmark"; "Join order optimization" in DuckDB: "it comes down to having good cardinality estimation"; non-reorderable operators (left/outer joins, aggregates, window functions) | Ebergen (DuckDB), tmonster.github.io/drafts/2023-07-27-stuck-in-joo (summarising fetch) | 2026-11-25 | |
| L-DMS-023 | ACM:10002951.10002952 | named problem | Join reordering across outer joins and non-inner operators; DuckDB defers "hypergraph enumeration" to an external paper | Ebergen 2023 draft | 2026-11-25 | |
| L-DMS-024 | ACM:10002951.10002952 | term | Querying Parquet/CSV files with almost no statistics makes cardinality estimation and join ordering hard (Ebergen MSc thesis, CWI 2022) | search snippet, homepages.cwi.nl/~boncz/msc/2022-TomEbergen.pdf | 2026-11-25 | |
| L-DMS-025 | ACM:10002951.10002952 | named problem | "(i) control the cost of learned methods and (ii) make learned methods trustworthy"; only one learned estimator matches existing DBMSs, others need ~1000x training/inference time | Wang et al., "Are We Ready For Learned Cardinality Estimation?" PVLDB 2021, Sec 1 (summarising fetch of PDF) | 2026-11-25 | |
| L-DMS-026 | ACM:10002951.10002952 | term | learned estimators: Naru, NeuroCard, DeepDB, MSCN, QuickSel; learned optimizers: Neo, ReJoin, SkinnerDB | Lan, Bao 2021 | 2026-11-25 | |
| L-DMS-027 | ACM:10002951.10002952 | source | Ding, Zhu, Zhou, "Learned Query Optimizers", Foundations and Trends in Databases (DBS-082), has open challenges section; not read | search snippet | 2026-11-25 | |
| L-DMS-028 | ACM:10002951.10002952 | people | Hung Ngo (RelationalAI), Dan Suciu, Mahmoud Abo Khamis, Atserias/Grohe/Marx, Viktor Leis, Guy Lohman; venues PODS, ICDT, PVLDB, SIGMOD | Ngo 2018; Lan, Bao 2021; Leis 2015 | 2026-11-25 | |

## Documents read
1. https://ar5iv.labs.arxiv.org/html/1803.09930 Ngo, "Worst-Case Optimal Join Algorithms: Techniques, Results, and Open Problems" (2018). Intro, Sec 5 (first 100k chars) and Sec 6 open problems. Summary via fetch tool, not full text.
2. https://ar5iv.labs.arxiv.org/html/2101.01507 Lan and Bao, "A Survey on Advancing the DBMS Query Optimizer" (2021). Future-directions passages and hardness statements. Summary via fetch tool.
3. https://tmonster.github.io/drafts/2023-07-27-stuck-in-joo Ebergen, DuckDB join-order draft blog post (practitioner). Summary; the post is an unfinished draft.
4. https://arxiv.org/pdf/2012.06743 Wang et al. "Are We Ready For Learned Cardinality Estimation?" Sec 1 only (Sec 10 truncated). Summary, PDF text partial.
Two PDF fetches (arxiv.org/pdf/2101.01507, arxiv.org/pdf/1803.09930) returned binary and were not usable.

## Documents found but not read
- Ngo, Re, Rudra, arXiv 1310.3314 (Skew Strikes Back)
- Leis et al. VLDB 2015, https://courses.cs.washington.edu/cse544/20wi/papers/how-good-vldb-2015.pdf
- Ding, Zhu, Zhou, Learned Query Optimizers (nowpublishers DBS-082)
- Qiao et al. 2025, Frontiers of Computer Science, learned query optimization review
- arXiv 2311.17293, 2111.00163, 2403.04026 (unidentified optimizer papers)
- Ebergen MSc thesis (CWI 2022)

## Not reached
- Other children of the node: transactions/concurrency control, storage engines and indexing (data structures, learned indexes), schema/data integration, query languages (containment, equivalence, Datalog), stream processing. Only the query optimizer / join slice was covered.
- Practitioner sources besides one blog: PostgreSQL, CockroachDB, Snowflake, Spark release notes and design docs; vendor optimizer white papers; SIGMOD/VLDB keynotes.
- Seattle Report on Database Research and Dagstuhl database-theory problem lists; PODS open-problem sessions (Alice Mendelzon/Gems of PODS).
- Scale: market size for DBMS (Gartner, DB-Engines), cloud spend on query processing.
- Raw-text reads of the PDFs (fetch only summarised).

## Yield signal
Some, concentrated in one corner. Ngo's survey lists eight explicit mathematical open problems (entropic/polymatroid bound computability, tightness under degree constraints, removing the polylog factor in PANDA, instance-optimal joins), and Lan and Bao state NP-hardness and an unmet enumeration lower bound. Whether resolving them changes what engines do is plausible for T1 (join algorithms and optimizers already in LogicBlox, RelationalAI, PostgreSQL, DuckDB) but is not shown by anything I read; several are theoretical bounds with a possible practice gap (T3 and checker part 3 risk). Learned-optimizer problems are mostly empirical (robustness, training cost), not statements. I saw about 4 distinct candidate categories, all in query processing and optimisation; the rest of the node was not sampled.

## Run stats
- Start: 14:32:31
- End: see below
- Web searches: 3
- Fetches: 7 (2 returned unusable binary PDF, 1 partial/truncated PDF; 2 ar5iv pages truncated at ~100k chars, second part fetched)
- Failed or blocked fetches: 2 (plus 1 partial)
