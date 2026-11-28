# Leads: ACM:10002951.10002952 — Information systems → Data management systems

Leads pass, stage 1B. Retrieved 2026-11-25. Leads are pointers, not entries (rule R8).

**Caveat on all rows.** The fetch tool summarised every page; no document was read in its own raw text. Quoted strings are quotes as relayed by the summarising fetch and must be re-checked against the source before any use (rule R3). Rows marked "search snippet only" come from a web-search result summary, not from a fetched document.

Short names used in `from`:

- **CAMB** = Ailamaki, Madden et al., "The Cambridge Report on Database Research", 2025, https://arxiv.org/html/2504.11259v1
- **LAN** = Lan, Bao et al., "A Survey on Advancing the DBMS Query Optimizer: Cardinality Estimation, Cost Model, and Plan Enumeration", 2021, https://ar5iv.labs.arxiv.org/html/2101.01507
- **NGO** = Ngo, "Worst-Case Optimal Join Algorithms: Techniques, Results, and Open Problems", 2018, https://ar5iv.labs.arxiv.org/html/1803.09930
- **TUT** = Abo Khamis, Ngo, Suciu, "Query Optimization and Evaluation via Information Theory: A Tutorial", 2026, https://arxiv.org/html/2604.04893
- **LSM** = Lv, Li, Xu, Gao, Yang, Wang, Xue, "Rethinking LSM-tree based Key-Value Stores: A Survey", 2025, https://arxiv.org/html/2507.09642v1
- **REG** = Lindsay Clark, "The spaghettified DBMS chart that shows Oracle's crown is slowly slipping", The Register, 21 April 2026, https://www.theregister.com/2026/04/21/gartner_bamboozling_dbms_chart_shows/

## 1. Lead records

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-DMS-001 | ACM:10002951.10002952 | term | "cardinality estimation"; synonyms "selectivity estimation", "intermediate result size"; "cardinality" sometimes means distinct count | LAN §1, §2.3, §3 (summarising fetch) | 2026-11-25 | |
| L-DMS-002 | ACM:10002951.10002952 | term | "plan enumeration" / "join order selection" / "join enumeration"; tree shapes "left-deep", "right-deep", "zig-zag", "bushy"; "cross-product free" | LAN §1, §2.3, §5 (summarising fetch) | 2026-11-25 | |
| L-DMS-003 | ACM:10002951.10002952 | term | "cost model" / "cost estimation"; "performance prediction", "latency prediction", "resource estimation" | LAN §4 (summarising fetch) | 2026-11-25 | |
| L-DMS-004 | ACM:10002951.10002952 | term | "synopsis" (histogram, sketch), "query feedback", "query-driven" vs "data-driven" learned estimators, "workload shift" vs "data change" | LAN §3 (summarising fetch) | 2026-11-25 | |
| L-DMS-005 | ACM:10002951.10002952 | term | "AGM-bound", "fractional edge cover number", "degree constraints", "entropic bound", "polymatroid bound", "worst-case output size", "worst-case optimal join (WCOJ)" | NGO §1.1–1.2 (summarising fetch) | 2026-11-25 | |
| L-DMS-006 | ACM:10002951.10002952 | term | "submodular width", "entropic width", "sharp-submodular width", "#CQ" (counting conjunctive queries), "FAQ", "PANDA", "proof sequences", "clique-embedding power", "CI-polymatroid bound", "FMM-version of the submodular width" | TUT §2.2, §9.1, §10 (summarising fetch) | 2026-11-25 | |
| L-DMS-007 | ACM:10002951.10002952 | term | LSM-tree vocabulary: "compaction", "write amplification", "space amplification", "compaction granularity", Bloom-filter memory allocation, "auto-tuning" | LSM abstract, §2.1.1, §3.1.1 (summarising fetch) | 2026-11-25 | |
| L-DMS-008 | ACM:10002951.10002952 | named problem | Open Problem 1: "Is the entropic bound computable?" | NGO, open problems section (§6) (summarising fetch) | 2026-11-25 | |
| L-DMS-009 | ACM:10002951.10002952 | named problem | Open Problem 2: "What is the computational (query) complexity of computing the polymatroid bound?" "Design an efficient algorithm computing it." Restated 2026: "It is not known whether computing the polymatroid bound…" (sentence truncated in fetch) | NGO §6; TUT §10 "Tractability of computing the polymatroid bound", citing its ref [42] (summarising fetch) | 2026-11-25 | |
| L-DMS-010 | ACM:10002951.10002952 | named problem | Open Problem 4: "Characterize the class of degree constraints DC for which the polymatroid bound is tight." (Also Open Problem 3 on constraint modification "as dictated by Proposition 5.2".) | NGO §6 (summarising fetch) | 2026-11-25 | |
| L-DMS-011 | ACM:10002951.10002952 | named problem | Open Problem 5: "Find an algorithm running within the polymatroid bound that does not impose the poly-log (data) factor as in PANDA." | NGO §6 (summarising fetch) | 2026-11-25 | |
| L-DMS-012 | ACM:10002951.10002952 | named problem | Open Problems 6–8 (programmes, not single statements): "Develop a theory and algorithms for average-case output size bound"; "…instance-optimal query evaluation"; "…an optimizer for the multiway join operator" | NGO §6 (summarising fetch) | 2026-11-25 | |
| L-DMS-013 | ACM:10002951.10002952 | named problem | "it remains open whether we can solve #CQ queries (i.e., the counting version of CQs) in submodular width time"; "What is the right measure to capture the complexity of #CQs?" | TUT §9.1 and §10 "Count queries (#CQ)", citing its refs [3], [15] (summarising fetch) | 2026-11-25 | |
| L-DMS-014 | ACM:10002951.10002952 | named problem | "Can we really solve CQs in entropic width time?" | TUT §10 "Entropic version of the submodular width", citing its refs [7], [63], [64], [29] (summarising fetch) | 2026-11-25 | |
| L-DMS-015 | ACM:10002951.10002952 | named problem | "Are there example queries and statistics where the CI-polymatroid bound … is strictly better than the polymatroid bound (submodular width)?" and whether PANDA extends to it | TUT §10 "Conditional independence constraints" (summarising fetch) | 2026-11-25 | |
| L-DMS-016 | ACM:10002951.10002952 | named problem | Lower-bound gap: clique-embedding power vs submodular width. "The authors left open the question of whether this gap is due to the non-tightness of their lower bound"; "Is there a concrete lower bound we can prove here based on existing complexity conjectures … or do we need to make a new conjecture about this?" | TUT §2.2 and §10 "Lower bounds", citing Fan, Koutris, Zhao (its ref [28]) and refs [15], [44] (summarising fetch) | 2026-11-25 | |
| L-DMS-017 | ACM:10002951.10002952 | named problem | "It would be very valuable to identify broader conditions under which short proof sequences are guaranteed to exist." | TUT §10 (summarising fetch) | 2026-11-25 | |
| L-DMS-018 | ACM:10002951.10002952 | named problem | Join enumeration: DP algorithms of Selinger et al. and Vance and Maier — "none of them meet the lower bound in" Ono and Lohman (1990); "how to make the top-down search strategy support the large queries" | LAN §5.1.1, §5.3.2 (summarising fetch; bound itself not stated in survey) | 2026-11-25 | |
| L-DMS-019 | ACM:10002951.10002952 | named problem | Output-sensitive CQ evaluation: "it is also open whether the upper bound obtained is optimal" (2024 paper, probably arXiv 2406.07847) | search snippet only; https://arxiv.org/html/2406.07847v3 not fetched | 2026-11-25 | |
| L-DMS-020 | ACM:10002951.10002952 | source | NGO §6 "Open problems": eight numbered open problems on output-size bounds and join algorithms | https://ar5iv.labs.arxiv.org/html/1803.09930 | 2026-11-25 | |
| L-DMS-021 | ACM:10002951.10002952 | source | TUT §10 "Open Problems" (2026): the most recent list for the same area; subsections on #CQ, conditional independence constraints, entropic width, tractability of the polymatroid bound, lower bounds | https://arxiv.org/html/2604.04893 | 2026-11-25 | |
| L-DMS-022 | ACM:10002951.10002952 | source | Ding, Narasayya, Chaudhuri, "Extensible Query Optimizers in Practice" (Foundations and Trends in Databases, 2024): open-problems chapter listing "robust query processing, query result caching, feedback-driven statistics, machine learning for query optimization". Practitioner-authored (Microsoft). PDF exceeds fetch size limit. | search snippet only; https://www.microsoft.com/en-us/research/wp-content/uploads/2024/12/Extensible-Query-Optimizers-in-Practice.pdf ; summary page https://nowpublishers.com/article/DownloadSummary/DBS-082 | 2026-11-25 | |
| L-DMS-023 | ACM:10002951.10002952 | source | Join Order Benchmark retrospective (PVLDB 2025, DOI 10.14778/3750601.3760521): names "robustness, adaptive execution, and realistic workloads as open challenges" | search snippet only; https://ir.cwi.nl/pub/35880/35880.pdf fetched but unreadable | 2026-11-25 | |
| L-DMS-024 | ACM:10002951.10002952 | source | The five-yearly database self-assessment series: Cambridge Report (2025), Seattle Report (CACM), Beckman Report (SIGMOD Record 43(3), 2014) | CAMB; search result for Seattle/Beckman | 2026-11-25 | |
| L-DMS-025 | ACM:10002951.10002952 | source | LSM-tree literature: LSM §6 "Research Directions and Future Trends" (not reached); Sarkar et al., "Constructing and Analyzing the LSM Compaction Design Space" (PVLDB 2021, arXiv 2202.04522); Luo and Carey 2020 LSM survey | LSM (summarising fetch); Sarkar and Luo–Carey from search snippet only | 2026-11-25 | |
| L-DMS-026 | ACM:10002951.10002952 | people | Hung Q. Ngo, Mahmoud Abo Khamis, Dan Suciu (information-theoretic bounds, PANDA); Paraschos Koutris, Fan, Zhao (lower bounds); Dániel Marx (submodular width); Atserias et al. (AGM) | NGO, TUT (summarising fetch) | 2026-11-25 | |
| L-DMS-027 | ACM:10002951.10002952 | people | Guy Lohman (cardinality estimation as "Achilles Heel"); Viktor Leis et al. (Join Order Benchmark, "How good are query optimizers, really?"); Bailu Ding, Vivek Narasayya, Surajit Chaudhuri (optimizers in practice); Niv Dayan (Monkey); Subhadeep Sarkar / BU DiSC lab (LSM design space) | LAN §2.1; TUT refs [26], [49]; LSM §3.2.1; search snippets | 2026-11-25 | |
| L-DMS-028 | ACM:10002951.10002952 | people | Venues: PODS / ICDT (theory), SIGMOD, PVLDB, Foundations and Trends in Databases, SIGMOD Record | inferred from citations in LAN, NGO, CAMB §4.1 (summarising fetch) | 2026-11-25 | |
| L-DMS-029 | ACM:10002951.10002952 | citation | Atserias, Grohe, Marx, "Size bounds and query plans for relational joins" (2008): the AGM bound | NGO §1.2, ref [12] (summarising fetch) | 2026-11-25 | |
| L-DMS-030 | ACM:10002951.10002952 | citation | Fan, Koutris, Zhao (TUT ref [28]): clique-embedding power lower bound, "coincides with submodular width for some classes of queries but deviates for others" | TUT §2.2 (summarising fetch) | 2026-11-25 | |
| L-DMS-031 | ACM:10002951.10002952 | citation | Abo Khamis, Ngo, Suciu, "PANDA: Query Evaluation in Submodular Width" (arXiv 2402.02001); "Efficient algorithms for cardinality estimation and conjunctive query evaluation with simple degree constraints" (TUT ref [42]) | TUT refs; search result (summarising fetch) | 2026-11-25 | |
| L-DMS-032 | ACM:10002951.10002952 | citation | Ibaraki and Kameda (1984): join ordering NP-hard; Ono and Lohman (1990): enumeration lower bound; Lohman (2014): cost-model error "at most 30%" vs cardinality errors of "many orders of magnitude" | LAN §2.1, §2.3, §5.1.1 (summarising fetch; numbers unchecked) | 2026-11-25 | |
| L-DMS-033 | ACM:10002951.10002952 | citation | Histogram construction complexity: Jagadish et al. (1998) VODP; Guha et al. (2006); Indyk et al. (2012) sampling-based; Acharya et al. (2015) | LAN §3.1.1 (summarising fetch; formulas unchecked) | 2026-11-25 | |
| L-DMS-034 | ACM:10002951.10002952 | citation | Dayan et al. (2017) Monkey: "allocated main memory among Bloom filters to minimize worst-case lookup I/O cost"; Huynh et al. (2022) Endure: "maximizing worst-case throughput across a range of possible workloads" | LSM §3.1.1, §3.2.1 (summarising fetch) | 2026-11-25 | |
| L-DMS-035 | ACM:10002951.10002952 | citation | Instance-optimality line: "Joins via geometric resolutions: Worst case and beyond"; "Beyond worst-case analysis for joins with minesweeper"; "Optimal aggregation algorithms for middleware" | NGO §6, refs [4, 24, 49, 53] (summarising fetch) | 2026-11-25 | |
| L-DMS-036 | ACM:10002951.10002952 | category | (join / conjunctive query output size, tightness and computability of the entropic and polymatroid bounds under degree constraints) | NGO §6 OP1–4; TUT §4.2, §10 | 2026-11-25 | |
| L-DMS-037 | ACM:10002951.10002952 | category | (conjunctive query evaluation algorithms, runtime matching polymatroid bound / submodular width / entropic width, removal of polylog factors) | NGO §6 OP5; TUT §10 | 2026-11-25 | |
| L-DMS-038 | ACM:10002951.10002952 | category | (counting and aggregate queries #CQ / FAQ, width measure that characterises complexity) | TUT §9.1, §10 | 2026-11-25 | |
| L-DMS-039 | ACM:10002951.10002952 | category | (conjunctive query evaluation, conditional lower bounds from fine-grained complexity matching submodular width) | TUT §2.2, §10 | 2026-11-25 | |
| L-DMS-040 | ACM:10002951.10002952 | category | (cardinality estimators, guaranteed upper bounds / error propagation through join plans) | LAN §2.1; TUT §1 | 2026-11-25 | |
| L-DMS-041 | ACM:10002951.10002952 | category | (join-order enumeration algorithms, complexity relative to the Ono–Lohman lower bound; large-query top-down search) | LAN §5.1.1, §5.3.2 | 2026-11-25 | |
| L-DMS-042 | ACM:10002951.10002952 | category | (LSM-tree compaction and filter-memory allocation, optimal trade-off between write amplification, space amplification, lookup cost) | LSM §3.1.1, §3.2.1 — weak: source gives trade-offs, no stated open theorem in the part read | 2026-11-25 | |
| L-DMS-043 | ACM:10002951.10002952 | category | (histogram / synopsis construction, time and sample complexity for a given error) | LAN §3.1.1 | 2026-11-25 | |
| L-DMS-044 | ACM:10002951.10002952 | adopter | WCOJ: "two commercial data analytic engines at LogicBlox [11] and RelationalAI"; "two variations of such algorithms are the work-horse join algorithms of commercial database and data analytics engines" | NGO abstract, §1.1 (summarising fetch) | 2026-11-25 | |
| L-DMS-045 | ACM:10002951.10002952 | adopter | Cloud analytic engines: "Amazon Redshift, Google BigQuery, Databricks, Microsoft Fabric, and Snowflake"; open source: PostgreSQL, Apache Spark, Apache Flink; composable components "Velox, DataFusion, Calcite" | CAMB §2.2, §3.1.1 (summarising fetch) | 2026-11-25 | |
| L-DMS-046 | ACM:10002951.10002952 | adopter | LSM-tree storage engines: "Facebook RocksDB", "Alibaba OceanBase", LevelDB, BigTable, Dynamo, Cassandra, HBase, TiKV; RocksDB "with over 100 parameters" to tune | LSM §1, §3.1.1 (summarising fetch) | 2026-11-25 | |
| L-DMS-047 | ACM:10002951.10002952 | adopter | Counter-signal for T1: "AI/ML techniques have seen less uptake in practical settings where conventional algorithms and data structures work well"; "it seems unlikely … that it will make sense to use LLMs to solve query optimization problems" | CAMB §3.1.4, §3.2 (summarising fetch) | 2026-11-25 | |
| L-DMS-048 | ACM:10002951.10002952 | scale | Gartner DBMS market share reports: 2024 market "grew 13.4% to reach over $119.7 billion"; forecast "to grow by 18.4% in 2026 to $161 billion"; revenue-based so open-source DBMS excluded | search snippet only (Gartner abstracts, e.g. https://www.gartner.com/en/documents/6588602); figures unchecked, third-party sites differ | 2026-11-25 | |
| L-DMS-049 | ACM:10002951.10002952 | scale | Gartner "DBMS Market Share Ranks: 2011-2025" (analyst Adam Ronthal): top five by revenue "AWS, Microsoft, Oracle, Google Cloud Platform, and IBM"; no dollar figures in article | REG (summarising fetch) | 2026-11-25 | |
| L-DMS-050 | ACM:10002951.10002952 | scale | "the majority of database system revenue now coming from cloud computing" — so cloud warehouse compute spend (Snowflake, BigQuery, Redshift, Databricks filings) is where a per-query cost figure may be found | CAMB §3.1.2 (summarising fetch); the filings suggestion is a search direction, not a sourced fact | 2026-11-25 | |
| L-DMS-051 | ACM:10002951.10002952 | scale | Leis et al., "How good are query optimizers, really?" (Join Order Benchmark) and its 2025 retrospective: runtime cost of cardinality misestimation; "the influence of cost model errors is dwarfed by cardinality estimation errors" | search snippet only; TUT ref [49] | 2026-11-25 | |

## 2. Documents

### Documents read

All through a summarising fetch; none in raw text.

| URL | Title | Sections covered | Text obtained |
|---|---|---|---|
| https://arxiv.org/html/2504.11259v1 | The Cambridge Report on Database Research (2025) | §2.2, §3.1–3.4, §4.1 | Summary with quotes; whole page within fetch window |
| https://ar5iv.labs.arxiv.org/html/2101.01507 | A Survey on Advancing the DBMS Query Optimizer (Lan et al., 2021) | §1–2, §3.4.2, §4.4.2, §5.3.2, §6 | Summary with quotes |
| https://ar5iv.labs.arxiv.org/html/1803.09930 | Worst-Case Optimal Join Algorithms: Techniques, Results, and Open Problems (Ngo, 2018) | §1.1–1.2 and open problems section (two fetches) | Summary with quotes |
| https://arxiv.org/html/2604.04893 | Query Optimization and Evaluation via Information Theory: A Tutorial (Abo Khamis, Ngo, Suciu, 2026) | §1, §2, §4.2, §9.1, §10 (two fetches) | Summary with quotes; quotes capped at about 125 characters, some truncated |
| https://arxiv.org/html/2507.09642v1 | Rethinking LSM-tree based Key-Value Stores: A Survey (Lv et al., 2025) | §1–§3 only; §6 future directions not reached | Summary with quotes, first 100,000 of 195,865 characters |
| https://www.theregister.com/2026/04/21/gartner_bamboozling_dbms_chart_shows/ | The spaghettified DBMS chart that shows Oracle's crown is slowly slipping (trade press) | Whole article | Summary with quotes; no market-size figures in it |

### Documents found but not read

- https://www.microsoft.com/en-us/research/wp-content/uploads/2024/12/Extensible-Query-Optimizers-in-Practice.pdf — fetch failed (over 10 MB limit). Best practitioner source found; has an open-problems chapter.
- https://ir.cwi.nl/pub/35880/35880.pdf — Join Order Benchmark retrospective; PDF fetched but text not extractable (no PDF tools installed locally).
- https://arxiv.org/pdf/2604.04893 — PDF of the tutorial; unreadable, replaced by the HTML version.
- https://arxiv.org/html/2406.07847v3 — output-sensitive conjunctive query evaluation (2024).
- https://arxiv.org/html/2402.02001v4 — PANDA: Query Evaluation in Submodular Width.
- https://arxiv.org/pdf/2509.11920v3 and https://par.nsf.gov/servlets/purl/10627049 — unidentified, surfaced by the database-theory search.
- https://link.springer.com/article/10.1007/s41019-020-00149-7 — journal version of the Lan survey.
- https://nowpublishers.com/article/DownloadSummary/DBS-082 — Foundations and Trends summary (Extensible Query Optimizers in Practice).
- https://ir.cwi.nl/pub/27562/27562.pdf — unidentified CWI paper from the query-optimisation search.
- https://arxiv.org/pdf/2202.04522 — Constructing and Analyzing the LSM Compaction Design Space (Sarkar et al.).
- https://disc-projects.bu.edu/documents/DiSC-TR-LSM-Compaction-Analysis.pdf — BU technical report on LSM compaction.
- https://cacm.acm.org/research/the-seattle-report-on-database-research — Seattle Report.
- Gartner abstracts, e.g. https://www.gartner.com/en/documents/6588602 — DBMS market share (likely paywalled).
- https://www.red-gate.com/simple-talk/databases/what-are-the-top-database-platforms-in-2026-a-look-at-the-latest-data/ — platform popularity data.

## 3. Not reached

- **Transactions and concurrency control** (isolation-level anomalies, serializability checking complexity, deterministic databases, consensus/replication bounds): no document read. Cambridge Report had no open problems on transactions.
- **Data structures child node** beyond LSM-trees: learned indexes, filters (Bloom / range filter space lower bounds), B-tree variants, external-memory and cache-oblivious bounds, the "RUM conjecture" (not seen in any retrieved text, so not a lead).
- **Database design and models, query languages, information integration, middleware, administration**: nothing read. Candidates would be schema-mapping / data-exchange theory, query containment and equivalence decidability, entity-resolution guarantees, incremental view maintenance complexity, index and knob tuning.
- **A real practitioner engine source**: PostgreSQL / DuckDB / CockroachDB planner documentation or engineering blogs on join ordering and statistics; the Microsoft optimiser monograph's open-problems chapter; the JOB retrospective. The practitioner side of this run is thin: one trade-press article and the community report.
- **Raw-text verification** of every quoted problem (needs a non-summarising fetch or PDF tools), and the remaining halves of the LSM survey (§6) and the Ngo survey body.
- **Scale**: a primary Gartner or vendor-filing figure for DBMS revenue and for cloud analytic compute spend; any measured figure for how much runtime is lost to cardinality misestimation.
- PODS/ICDT invited talks and Dagstuhl seminar reports on database theory open problems; Simons "Logic and Algorithms in Database Theory" programme material.

## 4. Yield signal

The node is not empty. One sub-area — output-size bounds and evaluation complexity for joins and conjunctive queries (information-theoretic bounds, worst-case optimal joins, submodular width) — has source-stated, mathematically precise open problems in two dedicated lists (Ngo 2018 §6, eight problems; Abo Khamis–Ngo–Suciu 2026 §10, about six), and the 2018 source names commercial engines that already run these algorithms, which gives a deployment path. I saw eight candidate categories, of which five (L-DMS-036 to 040) look well-defined and three (join enumeration, LSM trade-offs, histogram complexity) are weaker. The T1 link is the uncertain part: most of the precise open problems are about polylog factors, tightness for special constraint classes, or counting queries, and nothing I read says an engine would be built differently on their resolution; the Cambridge Report's stated priorities are almost entirely systems and engineering problems with no mathematical statement attached. The rest of the node (learned optimisers, cloud architecture, integration, administration) looked empirical in everything read. Transactions and most data structures were not reached, so this signal covers query processing only.

## 5. Run stats

- Start time: 12:18:32
- End time: 12:21:20 (system clock; the interval looks shorter than the work done, so treat elapsed time as unreliable)
- Web searches: 4
- Fetches: 11 (plus 1 local PDF read attempt)
- Fetches failed or blocked: 3 (one over the size limit; two PDFs returned as unreadable binary). The local PDF read also failed: no pdftotext / pdftoppm / Python PDF library installed.
- Tool calls in total: 24
