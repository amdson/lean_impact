# Leads: ACM:10002951.10002952 — Information systems → Data management systems

Leads agent run, retrieved 2026-11-25. Leads steer the search only (rule R8). None of them is a statement record. Full text was read with curl and pdftotext for documents D1–D4. D5 was seen only through a summarising fetch, and the `from` field says so.

Short names for documents (full details under "Documents read"):
- **D1**: Abiteboul et al., "Research Directions for Principles of Data Management" (Dagstuhl Perspectives Workshop 16151), arXiv 1701.09007 / Dagstuhl Manifestos 7(1), 2018.
- **D2**: Lan, Bao, Peng, "A Survey on Advancing the DBMS Query Optimizer: Cardinality Estimation, Cost Model, and Plan Enumeration", arXiv 2101.01507, 2021.
- **D3**: Freitag, Bandle, Schmidt, Kemper, Neumann, "Adopting Worst-Case Optimal Joins in Relational Database Systems", PVLDB 13(11):1891–1904, 2020.
- **D4**: Wang, Trummer, Kara, Olteanu, "ADOPT: Adaptively Optimizing Attribute Orders for Worst-Case Optimal Join Algorithms via Reinforcement Learning", arXiv 2307.16540, 2023.
- **D5**: Merv Adrian, "DBMS Market 2023 – More Momentum Shifts", IT Market Strategy blog, 31 May 2024.

## Lead records

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-DMS-001 | ACM:10002951.10002952 | named problem | "The communication complexity of multi-round computation remains largely open." Existing bounds for parallel join queries are "tight only for one-round algorithms". | D1, https://arxiv.org/pdf/1701.09007, §2 "The Communication Complexity of Parallel Query Processing", p.5 | 2026-11-25 | |
| L-DMS-002 | ACM:10002951.10002952 | named problem | Communication cost bounds cover only "full conjunctive queries", while "many other types of queries remain unaddressed". The communication complexity of "classical machine learning tasks" under these models is also open. | D1, §2, p.5 | 2026-11-25 | |
| L-DMS-003 | ACM:10002951.10002952 | named problem | "The Relationship Among Various Big Data Computation Models": deep connections between streaming, parallel (BSP/MPC) and external-memory models "for relational algebra". | D1, §2, p.5 | 2026-11-25 | |
| L-DMS-004 | ACM:10002951.10002952 | named problem | "recent frameworks for parallel query optimization need to be extended to the multi-round case", citing "Parallel-correctness and transferability for conjunctive queries". | D1, §2, p.5, ref [11] | 2026-11-25 | |
| L-DMS-005 | ACM:10002951.10002952 | category | (multi-way join algorithms vs. binary join plans, worst-case runtime optimality): "even the best binary plan is suboptimal by a large polynomial factor". | D1, §2 "New Paradigms for Multi-way Join Processing", p.4 | 2026-11-25 | |
| L-DMS-006 | ACM:10002951.10002952 | category | (approximate query processing / online aggregation, statistical accuracy guarantees). D1 suggests MCMC sampling and streaming summaries in place of simple random sampling or random walks. | D1, §2 "Approximate query processing", p.4 | 2026-11-25 | |
| L-DMS-007 | ACM:10002951.10002952 | category | (certain answers over incomplete databases with nulls, tractability or approximation with correctness guarantees): "we need new approximation schemes", and "devise approximation algorithms for classes of queries known to be intractable". | D1, §4 "Uncertain Information", pp.7–10 | 2026-11-25 | |
| L-DMS-008 | ACM:10002951.10002952 | category | (consistent query answering, practical tractability): the theory so far is "tractability boundaries and various complexity dichotomies for subclasses of conjunctive queries". | D1, §4 "Handling inconsistent data", p.9 | 2026-11-25 | |
| L-DMS-009 | ACM:10002951.10002952 | category | (probabilistic databases, approximate answer probabilities with guarantees on expressive query languages). | D1, §4 "Handling probabilistic data", p.9 | 2026-11-25 | |
| L-DMS-010 | ACM:10002951.10002952 | named problem | "Even query optimization in this case is hardly a solved problem; in fact commercial optimizers often do not perform well in the presence of nulls." | D1, §4, p.8 | 2026-11-25 | |
| L-DMS-011 | ACM:10002951.10002952 | category | (multi-model schema languages and query languages, expressiveness/complexity trade-off). Mostly design questions, likely outside 3.1. | D1, §3, pp.6–7 | 2026-11-25 | |
| L-DMS-012 | ACM:10002951.10002952 | category | (factorized databases / in-database ML, training complexity relative to query complexity): "connecting DM querying complexity and ML training complexity". | D1, §6 "Large-Scale Machine Learning", "Complexity Analysis", p.14 | 2026-11-25 | |
| L-DMS-013 | ACM:10002951.10002952 | term | "worst-case optimal join", "leapfrog triejoin", "AGM bound", "Generic Join", "Free Join", "hash trie", "growing joins", "exploding intermediate results", "attribute order" (as opposed to join order) | D1 §2; D3 §1–2, §4; D4 §1 | 2026-11-25 | |
| L-DMS-014 | ACM:10002951.10002952 | term | "certain answers", "marked nulls", "consistent query answering", "repairs", "data complexity", "dichotomies/trichotomies", "parallel-correctness", "BSP / MPC model", "online aggregation", "wander join" | D1 §§2,4,6 | 2026-11-25 | |
| L-DMS-015 | ACM:10002951.10002952 | term | "cardinality estimation", "independence assumption", "inclusion principle", "pessimistic cardinality estimation", "cost model", "plan enumeration", "bushy join trees without cross products", "top-down partition search", "regret-bounded query evaluation" | D2 §§2–5 | 2026-11-25 | |
| L-DMS-016 | ACM:10002951.10002952 | named problem | Estimation errors "can propagate and amplify from the leaves to root of the plan". Optimizers "still struggle in cardinality estimation for mult-join queries". | D2, §2.1, citing Leis et al. [56] | 2026-11-25 | |
| L-DMS-017 | ACM:10002951.10002952 | named problem | Large-query plan enumeration: "how to make the top-down search strategy support the large queries". The state-of-the-art method for large queries "cannot support the general join cases". | D2, §5.3.2 | 2026-11-25 | |
| L-DMS-018 | ACM:10002951.10002952 | named problem | Robustness of learned estimators: "How to make the models robust to workload shifts and data changes or to update models quickly is still an open question." Also: "Traditional methods with theoretical guarantees are widely adopted in real systems." | D2, §6 Conclusion | 2026-11-25 | |
| L-DMS-019 | ACM:10002951.10002952 | category | (join cardinality upper bounds from degree statistics, tightness): pessimistic estimation as an alternative to independence-based estimation. | D2 ref [6] | 2026-11-25 | |
| L-DMS-020 | ACM:10002951.10002952 | category | (attribute-order selection for WCOJ, instance optimality). Worst-case analysis treats all orders as equivalent, but a gap of more than 16x is observed. "it is therefore important to aim for the instance-optimal order". | D4, §1, Fig.1 | 2026-11-25 | |
| L-DMS-021 | ACM:10002951.10002952 | category | (hybrid binary/multi-way join plans, optimality of the hybrid plan). D3's refinement heuristic is "not necessarily globally optimal". | D3, §4 | 2026-11-25 | |
| L-DMS-022 | ACM:10002951.10002952 | category | (join order / plan enumeration algorithms, complexity of DP enumeration and optimal nesting order). | D2 §5, refs [42],[69],[74] | 2026-11-25 | |
| L-DMS-023 | ACM:10002951.10002952 | citation | Atserias, Grohe, Marx, "Size bounds and query plans for relational joins", SIAM J. Comput. 42(4), 2013 (the AGM bound) | D1 ref [19] | 2026-11-25 | |
| L-DMS-024 | ACM:10002951.10002952 | citation | Ngo, Porat, Ré, Rudra, "Worst-case optimal join algorithms", PODS 2012 / J. ACM 65(3) 2018 | D1 ref [112]; D4 ref [29] | 2026-11-25 | |
| L-DMS-025 | ACM:10002951.10002952 | citation | Ngo, Ré, Rudra, "Skew strikes back: new developments in the theory of join algorithms", SIGMOD Rec. 42(4), 2013. A survey, also a source to mine. | D4 ref [30] | 2026-11-25 | |
| L-DMS-026 | ACM:10002951.10002952 | citation | Beame, Koutris, Suciu, "Communication steps for parallel query processing", PODS 2013; Koutris, Beame, Suciu, "Worst-case optimal algorithms for parallel query processing", ICDT 2016 | D1 refs [25],[94] | 2026-11-25 | |
| L-DMS-027 | ACM:10002951.10002952 | citation | Hu, Yi, "Towards a worst-case I/O-optimal algorithm for acyclic joins", PODS 2016 (external memory) | D1 ref [81] | 2026-11-25 | |
| L-DMS-028 | ACM:10002951.10002952 | citation | Libkin, "Incomplete information: what went wrong and how to fix it", PODS 2014; Libkin, "SQL's three-valued logic and certain answers", TODS 41(1), 2016 | D1 refs [102],[104] | 2026-11-25 | |
| L-DMS-029 | ACM:10002951.10002952 | citation | Cai, Balazinska, Suciu, "Pessimistic Cardinality Estimation: Tighter Upper Bounds for Intermediate Join Cardinalities", SIGMOD 2019 | D2 ref [6] | 2026-11-25 | |
| L-DMS-030 | ACM:10002951.10002952 | citation | Trummer et al., "SkinnerDB: Regret-Bounded Query Evaluation via Reinforcement Learning", SIGMOD 2019 / TODS 2021 | D2 ref [90]; D4 refs [41],[42] | 2026-11-25 | |
| L-DMS-031 | ACM:10002951.10002952 | citation | Lohman, "Is Query Optimization a 'Solved' Problem?", SIGMOD Blog 2014. Practitioner source; D2 cites it for "cost model can introduce errors of at most 30%" while CE errors reach "many orders of magnitude". | D2 §2.1 ref [62]; D4 ref [23] | 2026-11-25 | |
| L-DMS-032 | ACM:10002951.10002952 | citation | Li, Wu, Yi, Zhao, "Wander join: Online aggregation via random walks", SIGMOD 2016 | D1 ref [101] | 2026-11-25 | |
| L-DMS-033 | ACM:10002951.10002952 | source | Learned query optimizers survey (Ding, Zhu, Zhou, Foundations and Trends in Databases, 2024), which has an "open research challenges" section. Found in search, not read: https://bolinding.github.io/papers/fnt24learnedqo-draft.pdf | search result | 2026-11-25 | |
| L-DMS-034 | ACM:10002951.10002952 | source | The Seattle Report on Database Research, CACM 65(8), 2022, doi:10.1145/3524284. Has sections on database engines and cloud services. The PDF was downloaded but gave no extractable text. | search result; http://www.cs.umd.edu/~abadi/papers/seattle-report.pdf | 2026-11-25 | |
| L-DMS-035 | ACM:10002951.10002952 | people | PODS / ICDT community (D1 is from the PODS executive committee and ICDT council). Suciu, Koutris, Beame (parallel query complexity); Ngo, Rudra, Ré (WCOJ); Libkin (incomplete information); Olteanu, Kara (factorized DBs); Neumann, Kemper, Leis (TUM, Umbra); Trummer (adaptive processing); Yi (external memory / online aggregation) | D1, D3, D4 author lists and references | 2026-11-25 | |
| L-DMS-036 | ACM:10002951.10002952 | adopter | General-purpose RDBMS optimizer and engine builders, who would decide whether to replace binary join plans with multi-way joins. Named systems: Umbra and HyPer (TUM), LogicBlox, RelationalAI, EmptyHeaded and LevelHeaded. "existing implementations ... have several shortcomings which have impeded their adoption within such general-purpose systems". | D3 §1; D4 §1 | 2026-11-25 | |
| L-DMS-037 | ACM:10002951.10002952 | adopter | Builders of parallel/cloud analytics engines (Spark and MapReduce named), for whom "the communication cost is usually the bottleneck". | D1 §2, p.5 | 2026-11-25 | |
| L-DMS-038 | ACM:10002951.10002952 | adopter | Cloud DBMS operators: "Integrating the economic cost of running queries into the cost model". | D2 §4.4.2 | 2026-11-25 | |
| L-DMS-039 | ACM:10002951.10002952 | scale | DBMS market revenue "crossed a major milestone – it is now a $100B market" (2023), with "total revenue grew 13.3%", per Gartner client-only estimates. Seen only through a summarising fetch; R3 check still needed. The search snippet also gave Gartner abstracts at $103.2B (2023) and $119.7B (2024), but the Gartner page returned 403, so those figures are unverified. | D5, https://itmarketstrategy.com/2024/05/31/dbms-market-2023-more-momentum-shifts (summarising fetch); https://www.gartner.com/en/documents/6494271 (blocked) | 2026-11-25 | |
| L-DMS-040 | ACM:10002951.10002952 | scale | Data wrangling is "50% to 80% of the labor costs in an analytics investigation". D1 states it without a visible citation in the extracted text; trace it to its origin. | D1, §1 Introduction, p.2 | 2026-11-25 | |
| L-DMS-041 | ACM:10002951.10002952 | scale | Size of the fractional-improvement factor: WCOJ in Umbra gives "up to two orders of magnitude" on complex analytical and graph workloads, with no loss on TPC-H/JOB. ADOPT reports a ">16x" spread between attribute orders on five-clique. | D3 Abstract/§1; D4 §1 | 2026-11-25 | |

## Documents read

| # | URL | Title | Sections | Text |
|---|---|---|---|---|
| D1 | https://arxiv.org/pdf/1701.09007 | Research Directions for Principles of Data Management (Dagstuhl 16151) | Abstract, §1 intro, §2 Managing Data at Scale, §3 Multi-model Data, §4 Uncertain Information, §6 DM and ML (part), selected references | Full text (pdftotext) |
| D2 | https://arxiv.org/pdf/2101.01507 | A Survey on Advancing the DBMS Query Optimizer (Lan, Bao, Peng) | §2 limitations, §3.4.2, §4.4.2, §5.3.2 future directions, §6 conclusion, selected references | Full text (pdftotext) |
| D3 | https://www.vldb.org/pvldb/vol13/p1891-freitag.pdf | Adopting Worst-Case Optimal Joins in Relational Database Systems (Freitag et al.); engine-design source from the Umbra builders | Abstract, §1 intro, start of §2, grep of §4 | Full text (pdftotext) |
| D4 | https://arxiv.org/pdf/2307.16540 | ADOPT (Wang, Trummer, Kara, Olteanu) | Abstract, §1 intro, conclusion, list of theorems, selected references | Full text (pdftotext) |
| D5 | https://itmarketstrategy.com/2024/05/31/dbms-market-2023-more-momentum-shifts | DBMS Market 2023 – More Momentum Shifts (Merv Adrian) | Market totals only | Summarising fetch only |

## Documents found but not read

- The Seattle Report on Database Research (CACM 2022). The PDF at http://www.cs.umd.edu/~abadi/papers/seattle-report.pdf downloaded but gave no text, so it is probably image-only. Try https://cacm.acm.org/research/the-seattle-report-on-database-research.
- Ding, Zhu, Zhou, "Learned Query Optimizers", FnT Databases 2024: https://bolinding.github.io/papers/fnt24learnedqo-draft.pdf
- Qiao et al., learning-database survey, Frontiers of Computer Science 2025: https://link.springer.com/article/10.1007/s11704-025-41116-7
- CWI paper on optimizer quality and cardinality errors: https://ir.cwi.nl/pub/35880/35880.pdf
- "A Unified Architecture for Efficient Binary and Worst-Case Optimal Join Processing", arXiv 2505.19918 (2025)
- Veldhuizen, Leapfrog Triejoin, arXiv 1210.0481
- Gartner DBMS market share abstracts: https://www.gartner.com/en/documents/6494271 (403), plus 5441963, 5525595 and others
- Gartner Magic Quadrant for Cloud DBMS 2024, hosted by a vendor: https://databricks.com/sites/default/files/2024-09/magic-quadrant-for-c-784704-ndx.pdf

## Not reached

- **Recent theory-side open problems.** I did not read a recent (2023+) open-problems source such as PODS keynotes, Gems of PODS, or the Simons/Dagstuhl join and query-evaluation workshops. Examples are degree-constraint bounds (PANDA, polymatroid bounds) and the tightness of entropic bounds. D1 is from 2016–2018, so its open questions may have been closed since.
- **The Seattle report and the learned-QO FnT survey.** These are the main recent practitioner/community sources, and neither was read.
- **Children of this node not covered.**
  - Transactions and concurrency control (serializability checking, isolation-level theory).
  - Data structures and indexes (learned indexes, LSM-tree cost bounds, filters).
  - Query languages (SPARQL/GQL/Cypher, Datalog evaluation).
  - Information integration (schema mappings, entity resolution).
  - Database administration (physical design / index selection).
  - Middleware.
- **Engine release notes and blogs.** None were read: DuckDB, Postgres, Kùzu (WCOJ in production), Neo4j/GQL standard docs.
- **Scale checks.**
  - R3 check of the Gartner figures against primary text.
  - Cloud data-warehouse spend.
  - Share of query time lost to bad plans.

## Yield signal

Moderate yield, concentrated in one area. The reading gives several open questions that are stated in mathematical form and connect to what engines are built to do. They sit in join processing:
- communication complexity of multi-round parallel joins;
- worst-case and instance-optimal multi-way joins, and attribute-order selection;
- upper bounds on join cardinality;
- complexity of plan enumeration.

Production engine builders (Umbra, LogicBlox, RelationalAI) state that adoption depends on these. A second area is incomplete and inconsistent data (certain answers, consistent query answering, probabilistic databases). There the sources say the theory is mostly intractability and dichotomy results already, and the stated need is practical approximation schemes, so T1 is weaker. Much of the rest of the node, as it appears in these sources, is design work or empirical/learned-system work with no mathematical statement: multi-model schemas, learned estimators, cost models. I count about 8–10 distinct candidate categories (L-DMS-005 to 012 and 019 to 022). Most stated problems are direction-level ("remains largely open"), not crisp conjectures. The search stage will need to follow the citations to find precise statements, and several items may have been closed after 2018.

## Run stats

- Start: 14:08:11
- End: 14:14:42
- Web searches: 5
- Fetches: 7. That is 5 PDF downloads by curl (D1–D4 plus the Seattle report) and 2 WebFetch calls (Gartner, D5).
- Failed or blocked: 2. The Gartner abstract returned HTTP 403, and the Seattle report PDF gave no extractable text.
- Tool calls: about 22 in total.
