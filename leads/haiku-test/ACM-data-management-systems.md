# Leads: ACM:10002951.10002952 (Data management systems)

Scope of this pass: leads only, from 4 documents read in full or in summarised fetch plus several search-result snippets. Leads are not entries (R8). Figures and formulas were not checked against primary text (R3): all text here is from summarising fetches unless marked "snippet".

## 1. Lead records

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-DMS-001 | ACM:10002951.10002952 | named problem | "Is QO a 'Solved' Problem?" (section heading); "Yet, despite decades of brilliant work, query optimization is far from a solved problem." | Tian, "Query Optimization in the Wild: Realities and Trends", arXiv:2510.20082 (2025), Sec. 1 and Sec. 3 (summarising fetch) | 2026-11-25 | |
| L-DMS-002 | ACM:10002951.10002952 | named problem | "Handle large queries. All methods proposed to handle large queries are DP-based methods in the bottom-up manner." | Lan, Bao, Peng, "A Survey on Advancing the DBMS Query Optimizer: Cardinality Estimation, Cost Model, and Plan Enumeration", arXiv:2101.01507 (2021, year inferred from ID), Sec. 5.3.2 (summarising fetch) | 2026-11-25 | |
| L-DMS-003 | ACM:10002951.10002952 | named problem | "the estimation errors can propagate and amplify from the leaves to root of the plan" (error propagation in multi-join plans) | Lan, Bao, Peng, arXiv:2101.01507, Sec. 2.1 item 2 (summarising fetch) | 2026-11-25 | |
| L-DMS-004 | ACM:10002951.10002952 | named problem | Cardinality estimation: "Experimental Study. Although many methods have been proposed, it lacks of experimental studies to verify these methods." | Lan, Bao, Peng, arXiv:2101.01507, Sec. 3.4.2 item 3 (summarising fetch) | 2026-11-25 | |
| L-DMS-005 | ACM:10002951.10002952 | named problem | Cost model: "Cloud database systems. The users of the cloud database systems need to meet their latency or throughput at the lowest price." | Lan, Bao, Peng, arXiv:2101.01507, Sec. 4.4.2 item 1 (summarising fetch) | 2026-11-25 | |
| L-DMS-006 | ACM:10002951.10002952 | named problem | "whether an instance-optimal join algorithm exists for cyclic queries remains an open problem" | Zhao, Su, Yang, Yu, Koutris, Zhang, "Debunking the Myth of Join Ordering: Toward Robust SQL Analytics", SIGMOD 2025 (arXiv:2502.15181), Sec. 1 (summarising fetch) | 2026-11-25 | |
| L-DMS-007 | ACM:10002951.10002952 | named problem | "RPT does not provide robustness guarantees for cyclic queries." (Sec. 5.1.3); proposed direction: a robust engine "should adopt a hybrid approach to handle joins." | Zhao et al., arXiv:2502.15181, Sec. 5.1.3 (summarising fetch) | 2026-11-25 | |
| L-DMS-008 | ACM:10002951.10002952 | named problem | "Integrating bitvector filters into a cost-based optimizer is essential" | Koutris, Vansummeren, Wang, Wang, Yu, "Database Theory in Action: Yannakakis' Algorithm", ICDT 2026 (arXiv:2601.00098), Sec. 2 (summarising fetch) | 2026-11-25 | |
| L-DMS-009 | ACM:10002951.10002952 | named problem | "fully leveraging all available indexes remains an interesting problem" | Koutris et al., arXiv:2601.00098, Sec. 5 "Conclusion and Open Problems" (summarising fetch) | 2026-11-25 | |
| L-DMS-010 | ACM:10002951.10002952 | named problem | "Query optimization for acyclic joins also requires different methods of plan enumeration and cost estimation." | Koutris et al., arXiv:2601.00098, Sec. 5 (summarising fetch) | 2026-11-25 | |
| L-DMS-011 | ACM:10002951.10002952 | named problem | "it motivates the need for native support of YA-style strategies within the optimizer and execution engine." | Koutris et al., arXiv:2601.00098, Sec. 3 (summarising fetch) | 2026-11-25 | |
| L-DMS-012 | ACM:10002951.10002952 | named problem | "There is also ongoing debate on the role of query optimization in the context of optimal algorithms" | Koutris et al., arXiv:2601.00098, Sec. 5 (summarising fetch) | 2026-11-25 | |
| L-DMS-013 | ACM:10002951.10002952 | term | "robust query processing"; "join-order robustness"; "provably robust against arbitrary join orders of an acyclic query" | Zhao et al., arXiv:2502.15181, abstract (summarising fetch). The term "robust query processing" also appears in the Sarawagi & Yang and Microsoft open-problems lists (snippet only, see L-DMS-018 and L-DMS-019) | 2026-11-25 | |
| L-DMS-014 | ACM:10002951.10002952 | term | "bitvector filters"; "semijoin reduction"; "Yannakakis-style (YA) strategies"; "predicate transfer", "Robust Predicate Transfer (RPT)", "LargestRoot" | Koutris et al., arXiv:2601.00098 (summarising fetch); Zhao et al., arXiv:2502.15181 (summarising fetch) | 2026-11-25 | |
| L-DMS-015 | ACM:10002951.10002952 | term | "learning-based methods" / "learned cardinality and cost estimation", "end-to-end learned optimizers", "learned join ordering" | Lan et al., arXiv:2101.01507, Sec. 3.4.2 item 1 and Sec. 4.4.2 (summarising fetch). "Learning-based optimization" also in Qiao et al., Frontiers of Computer Science 2025 (snippet only) | 2026-11-25 | |
| L-DMS-016 | ACM:10002951.10002952 | citation | Leis et al. cited in Tian as finding: "all tested database systems routinely produce large errors in their cardinality estimates." | Tian, arXiv:2510.20082, Sec. 3 (summarising fetch); cited work not fetched | 2026-11-25 | |
| L-DMS-017 | ACM:10002951.10002952 | citation | Zhu et al. cited in Tian for the gap between academia and industry on learned QO | Tian, arXiv:2510.20082, Sec. 4.2.1 (summarising fetch); cited work not fetched | 2026-11-25 | |
| L-DMS-018 | ACM:10002951.10002952 | source | Sarawagi and Yang, "Extensible optimizers" monograph, Foundations and Trends in Databases, DBS 077 (nowpublishers.com/article/DownloadSummary/DBS-077): table of contents includes an open-problems section listing "robust query processing, query result caching, feedback-driven statistics, and machine learning for query optimization" | Search-result snippet only (WebSearch, 2026-11-25); not fetched | 2026-11-25 | |
| L-DMS-019 | ACM:10002951.10002952 | source | Microsoft Research, "Extensible Query Optimizers in Practice" (PDF, 2024): an "Open Problems" chapter with the same four items as L-DMS-018 | microsoft.com/en-us/research/wp-content/uploads/2024/12/Extensible-Query-Optimizers-in-Practice.pdf, seen via search snippet only; the direct fetch exceeded the size limit | 2026-11-25 | |
| L-DMS-020 | ACM:10002951.10002952 | source | Survey with future-direction sections for cardinality estimation (3.4.2), cost model (4.4.2) and plan enumeration (5.3.2): arXiv:2101.01507 itself | Lan, Bao, Peng, arXiv:2101.01507 (read) | 2026-11-25 | |
| L-DMS-021 | ACM:10002951.10002952 | source | Qiao et al., "learning-based optimization" survey, Frontiers of Computer Science 2025 (s11704-025-41116-7) | Search-result snippet only; not fetched | 2026-11-25 | |
| L-DMS-022 | ACM:10002951.10002952 | source | Hasan, parallel query optimization, HP Labs 2012: lists problems it considers open (dated) | Search-result snippet only; not fetched (cs.brown.edu archive copy listed) | 2026-11-25 | |
| L-DMS-023 | ACM:10002951.10002952 | adopter | Industry adoption of runtime adaptation: SQL Server and Oracle adaptive joins; Google BigQuery shuffle-to-broadcast switching; Databricks adaptive query execution; SQL Server Query Store and Automatic Plan Correction; Oracle SQL Plan Management; Microsoft SCOPE QOAdvisor | Tian, arXiv:2510.20082, Sec. 4 (summarising fetch) | 2026-11-25 | |
| L-DMS-024 | ACM:10002951.10002952 | adopter | "the industry remains hesitant to deploy learned QO techniques in real-world production systems" (barriers: explainability, regression risk, training/inference cost) | Tian, arXiv:2510.20082, Sec. 4.2.1 (summarising fetch) | 2026-11-25 | |
| L-DMS-025 | ACM:10002951.10002952 | adopter | DuckDB integrated Robust Predicate Transfer: "We integrated Robust Predicate Transfer with DuckDB, a state-of-the-art analytical database." Community extension "robust" (JP-Reddy) also implements predicate transfer | Zhao et al., arXiv:2502.15181, abstract (summarising fetch); DuckDB library page duckdb.org/library/robust-predicate-transfer/ (summarising fetch); DuckDB community extension page (snippet) | 2026-11-25 | |
| L-DMS-026 | ACM:10002951.10002952 | adopter | "none of today's mainstream database systems implement the algorithm" (Yannakakis), attributed to high constant overhead of semijoin passes | Koutris et al., arXiv:2601.00098, Sec. 1 (summarising fetch) | 2026-11-25 | |
| L-DMS-027 | ACM:10002951.10002952 | people | Guy Lohman (cited by Tian as concluding that QO is not solved); Paraschos Koutris and Huanchen Zhang (authors across the RPT and Yannakakis papers); Yuanyuan Tian (Gray Systems Lab, Microsoft) | arXiv:2510.20082 (summarising fetch); arXiv:2502.15181 and arXiv:2601.00098 author lists | 2026-11-25 | |
| L-DMS-028 | ACM:10002951.10002952 | scale | None retrieved. No source read gave a count of queries, workloads, or installs affected. Tian reports practitioner systems, not counts | n/a | 2026-11-25 | |
| L-DMS-029 | ACM:10002951.10002952 | category | (cyclic join queries, instance-optimal join algorithm): existence open, per Zhao et al. | Zhao et al., arXiv:2502.15181, Sec. 1 and 5.1.3 | 2026-11-25 | |
| L-DMS-030 | ACM:10002951.10002952 | category | (acyclic join queries, join-order robustness under RPT): guarantee proved for acyclic, runtime ratio reported empirically at most 1.6x | Zhao et al., arXiv:2502.15181, abstract and Sec. 6.3 | 2026-11-25 | |
| L-DMS-031 | ACM:10002951.10002952 | category | (semijoin-based / Yannakakis-style execution, cost-based integration): integration into cost-based optimizers called essential, not done | Koutris et al., arXiv:2601.00098, Sec. 2 and Sec. 5 | 2026-11-25 | |
| L-DMS-032 | ACM:10002951.10002952 | category | (multi-join plans, cardinality error propagation): leaves-to-root amplification | Lan et al., arXiv:2101.01507, Sec. 2.1 | 2026-11-25 | |
| L-DMS-033 | ACM:10002951.10002952 | category | (large queries, plan enumeration): bottom-up DP methods only | Lan et al., arXiv:2101.01507, Sec. 5.3.2 | 2026-11-25 | |
| L-DMS-034 | ACM:10002951.10002952 | category | (cloud DBMS, cost model under concurrent queries and cloud pricing): Tian's Table 1 lists "Queries run simultaneously" as a failed cost-model assumption | Tian, arXiv:2510.20082, Sec. 3 Table 1; Lan et al. Sec. 4.4.2 | 2026-11-25 | |

## 2. Documents read

| URL | Title | Sections used | Full text or summary |
|---|---|---|---|
| https://arxiv.org/html/2510.20082v1 | Query Optimization in the Wild: Realities and Trends (Tian, 2025) | Sec. 1, 3, 4.2.1, 4 (adopter list), 5 | Summarising fetch |
| https://ar5iv.labs.arxiv.org/html/2101.01507 | A Survey on Advancing the DBMS Query Optimizer (Lan, Bao, Peng) | 2.1, 3.4.2, 4.4.2, 5.3.2 | Summarising fetch (ar5iv HTML; year not stated on page) |
| https://arxiv.org/html/2601.00098v2 | Database Theory in Action: Yannakakis' Algorithm (Koutris et al., 2026) | Sec. 1, 2, 3, 5 | Summarising fetch |
| https://arxiv.org/html/2502.15181v2 | Debunking the Myth of Join Ordering (Zhao et al., SIGMOD 2025) | Sec. 1, 3.1, 5.1.1, 5.1.3, 6.3, abstract | Summarising fetch; first 100,000 of ~116,000 characters only |
| https://duckdb.org/library/robust-predicate-transfer/ | DuckDB library page for the RPT paper | Whole page | Summarising fetch (practitioner-side, vendor page) |

Failed fetches (not read): https://arxiv.org/pdf/2101.01507 (returned binary PDF, no text); https://www.microsoft.com/en-us/research/wp-content/uploads/2024/12/Extensible-Query-Optimizers-in-Practice.pdf (size limit exceeded).

## 3. Documents found but not read

- Sarawagi and Yang, extensible optimizers monograph, Foundations and Trends in Databases, DBS 077 (https://nowpublishers.com/article/DownloadSummary/DBS-077). Open-problems list seen in snippet only.
- Microsoft Research, "Extensible Query Optimizers in Practice" (https://www.microsoft.com/en-us/research/wp-content/uploads/2024/12/Extensible-Query-Optimizers-in-Practice.pdf). Fetch failed on size.
- Qiao et al., learning-based query optimization survey, Frontiers of Computer Science 2025 (https://link.springer.com/article/10.1007/s11704-025-41116-7). Snippet only.
- Survey of query-optimizer learning, Data Science and Engineering 2020 (https://link.springer.com/article/10.1007/s41019-020-00149-7). Snippet only.
- Hasan, parallel query optimization, HP Labs 2012 (https://cs.brown.edu/courses/csci2270/archives/2012/papers/planning/P028.pdf). Snippet only, dated.
- Robust query processing tutorial (https://dsl.cds.iisc.ac.in:443/publications/conference/RQP_tutorial.pdf) and plan diagrams tutorial (https://dsl.cds.iisc.ac.in:443/publications/conference/PD_tutorial.pdf). Snippet only.
- VLDB tutorial on Yannakakis-based processing (https://www.vldb.org/pvldb/vol19/p4884-wang.pdf). Snippet only.
- DuckDB community extension "robust" (https://duckdb.org/community_extensions/extensions/robust.html). Snippet only.
- Leis et al. cardinality-estimation study and Zhu et al. (both cited in Tian). Not located or fetched.

## 4. Not reached

- Practitioner documentation (engine design docs, release notes, engineering blogs) for PostgreSQL, Snowflake, BigQuery, Databricks, SQL Server. One search returned no DuckDB or other engineering blog on the topic. The practitioner side is only Tian's survey of production features and the DuckDB library page.
- Scale pointers (L-DMS-028): no figure for number of queries, deployments, or spend. Needed for value proxy.
- Other ACM children: database design and models, data structures, query languages, database administration, information integration, middleware. None searched. Only query optimisation and join processing were covered.
- Primary-text check (R3) of every number and formula, including the 1.6x ratio and the Table 1 entries.
- Open-problem chapters of the Sarawagi & Yang and Microsoft monographs (the best candidates for a problem-list source).
- Given more budget: fetch the Microsoft PDF in pieces, read the DBS 077 TOC, and fetch Leis et al. (2015 cardinality study) for the "large errors" claim.

## 5. Yield signal

From what I read, this node contains a handful of open, source-stated problems, but very few are mathematical statements that could be proved or refuted in the project's sense. Most are engineering or empirical gaps ("integrate bitvector filters into a cost-based optimizer", "lack of experimental studies", "industry remains hesitant"). The clearest candidate is the cyclic-query instance-optimal join question (L-DMS-006), with DuckDB and Yannakakis-style engines as possible adopters, but T1 and T3 are only sketched. I count 6 distinct candidate categories (L-DMS-029 to L-DMS-034), and only one (cyclic joins) has a stated theoretical open question. The sources are also mostly old or thin (2021 survey, 2025-26 papers), and the open-problem lists I could only see in snippets. Scale evidence is absent from everything I read. This node looks thin for this project's purposes, but the one theory open problem found is worth a targeted search.

## 6. Run stats

- Start time: 12:33:42
- End time: 12:35:35
- Web searches: 4
- Fetches: 7 (5 succeeded, 2 failed: arXiv PDF of 2101.01507 returned binary; Microsoft PDF exceeded size limit)
- Fetches failed or blocked: 2
- Tool calls total (approx.): 15
