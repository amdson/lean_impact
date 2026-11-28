# Leads: MSC-68 (Computer science), run1

Retrieved 2026-11-25. All leads come from documents downloaded and read as text in this run, unless marked.

## 1. Leads

D1 = arXiv 1803.09930 (Ngo 2018); D2 = arXiv 2604.04893 (information-theory query tutorial, 2026); D3 = arXiv 2502.15181 (Zhao et al., 2025); D4 = arXiv 2610.30114 (Burgelin et al., Oct 2026); D5 = arXiv 2607.02574 (Li, Wang, Chen, 2026); D6 = SAT Competition 2024 slides + tracks page; D7 = arXiv 2607.00815 (Szeider, Sep 2026); D8 = arXiv 2608.16884 (Dupont et al., Aug 2026); D9 = arXiv 2609.14393 (Yang, Oct 2026); D10 = arXiv 2506.13131 (AlphaEvolve, 2025); D11 = arXiv 2501.16496 (Sharkey et al., Jan 2025).

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-68-001 | 68P | named problem | near-formal: "Is the entropic bound computable?" (Open Problem 1: decidability of whether the worst-case join output bound is below a threshold; tied to which linear inequalities hold for all entropic functions). Class, threshold already defined by source. | D1 https://arxiv.org/pdf/1803.09930, Ngo 2018, Sec. 6. Source is 2018: status needs checking | 2026-11-25 | |
| L-68-002 | 68P | named problem | "What is the computational (query) complexity of computing the polymatroid bound? Design an efficient algorithm computing it" (Open Problem 2). D2 adds: not known whether it is in NP; poly-time for simple degree constraints and full CQs; length of shortest proof sequence for a Shannon-flow inequality matters because PANDA runtime is exponential in it. | D1 Sec. 6 (2018); D2 https://arxiv.org/pdf/2604.04893 Sec. 10 (2026) | 2026-11-25 | |
| L-68-003 | 68P | named problem | "Find an algorithm running within the polymatroid bound that does not impose the poly-log (data) factor as in PANDA" (Open Problem 5); also "Characterize the class of degree constraints DC for which the polymatroid bound is tight" (OP 4) and OP 3. Status needs checking against PANDA (TheoretiCS 2025). | D1 Sec. 6 (2018, status needs checking) | 2026-11-25 | |
| L-68-004 | 68P | named problem | near-formal: "Develop a theory and practical algorithms for an optimizer for the multiway join operator" (OP 8), replacing "one join at a time" optimizers using information-theoretic analysis plus sampling; and "instance-optimal query evaluation" (OP 7); "average-case output size bound" (OP 6). Needs a measure chosen. | D1 Sec. 6 (2018, status needs checking) | 2026-11-25 | |
| L-68-005 | 68P | named problem | "whether we can solve #CQ queries in submodular width time"; right width measure for counting CQs ("sharp-submodular width" shown not best possible). | D2 Sec. 10 (2026) | 2026-11-25 | |
| L-68-006 | 68P | named problem | near-formal: "Can we really solve CQs in entropic width time?" and computing the entropic width (blocked by non-Shannon inequalities); CI-polymatroid bound / CI-submodular width: is it ever strictly better, and can PANDA be extended to it. | D2 Sec. 10 (2026) | 2026-11-25 | |
| L-68-007 | 68P | named problem | Lower bound for conjunctive queries "based on existing complexity conjectures, or do we need to make a new conjecture"; needs a definition of "combinatorial algorithms"; omega-submodular width lower bounds. | D2 Sec. 10 (2026) | 2026-11-25 | |
| L-68-008 | 68P | category | near-formal: (join-order robustness of query optimizers, provable bound on worst-case-vs-best join order slowdown). Source proves linear-time robustness for acyclic queries (RPT in DuckDB); open: "whether an instance-optimal join algorithm exists for cyclic queries"; optimizers "generate plans orders of magnitude slower than optimal" with cardinality estimation errors. | D3 https://arxiv.org/pdf/2502.15181, Zhao et al. 2025, Secs. 1, 2.1, ~line 115 of text | 2026-11-25 | |
| L-68-009 | 68P | term | "worst-case optimal join (WCOJ)", "polymatroid bound", "submodular width", "Shannon-flow inequality", "PANDA", "degree constraints", "disjunctive datalog rule", "Predicate Transfer", "robust query processing". Use instead of node name. | D1, D2, D3 | 2026-11-25 | |
| L-68-010 | 68P | adopter | "two variations of such algorithms are the work-horse join algorithms of commercial database and data analytics engines"; RelationalAI (Ngo's employer). Robust Predicate Transfer integrated into DuckDB. Optimizer vendors would change join planning. | D1 abstract (2018); D3 abstract (2025) | 2026-11-25 | |
| L-68-011 | 68P | citation | Abo Khamis, Ngo, Suciu, "PANDA: Query Evaluation in Submodular Width", TheoretiCS 4 (2025); "What do Shannon-type inequalities, submodular width, and disjunctive datalog have to do with one another?" PODS 2017 (arXiv 1612.02503). Hold best known upper bounds. | D2 reference list [7], [8] | 2026-11-25 | |
| L-68-012 | 68P | citation | Abo Khamis, Nakos, Olteanu, Suciu, "Join size bounds using lp-norms on degree sequences", PACMMOD 2 (2024); Abo Khamis, Chen, "Jaguar: a primal algorithm for conjunctive query evaluation in submodular-width time", PACMMOD 2026. | D2 reference list [2], [4] | 2026-11-25 | |
| L-68-013 | 68P | citation | Atserias et al. concentration result on output size, flagged by Ngo as "not exploited further by the database community" (basis for average-case output bound). Leis et al. (ref [52] in D3), showing no optimizer is reliable beyond ~5 joins. | D1 Sec. 6 ref [12]; D3 Sec. 2.1 ref [52] | 2026-11-25 | |
| L-68-014 | 68M | named problem | near-formal: consensus protocol for geo-replicated SMR where "read-only commands complete at a nearby replica and commands with updates take one round trip to a majority of replicas. This would essentially be optimal"; "discovering practical low-latency solutions to the problem is still open". Needs class (network model, failure model) chosen. | D4 https://arxiv.org/pdf/2610.30114, Oct 2026, Abstract, Sec. 1 | 2026-11-25 | |
| L-68-015 | 68M | category | (consensus/SMR protocols, safety proof of optimized variants in Lean). AI-Greement Lean framework "uncovered four vulnerabilities in existing consensus protocols": two in EPaxos Revisited optimizations (conflicting commands executed in opposite orders), two in Bodega (early-accept; client retry executes a write twice). Corrected version "EPaxos*" cited. Note: protocols in active use may be out under T1. | D4 Sec. 8, App. E | 2026-11-25 | |
| L-68-016 | 68M | named problem | KV-cache design gaps DG1 to DG7: fault tolerance of distributed KV state; eviction across replicated tiers ("a principled policy would price each tier's fetch latency against the probability of near-future reuse"); speculative decoding x KV; MoE x KV; ownership semantics for shared prefix caches ("rarely state a consistency contract"); per-session retention contract. Near-formal only after a policy class and cost model are chosen. DG2 (timing channel) is out (T2). | D5 https://arxiv.org/abs/2607.02574, Li, Wang, Chen 2026, Sec. 6.1 | 2026-11-25 | |
| L-68-017 | 68M | scale | Measurement gaps MG1 to MG7 (no public reuse-distance traces; "most systems still rely on synthetic or private workloads"; Mooncake production trace is the exception). Survey states 1 TiB aggregate KV state at 128K context for large models. Source for the value-proxy scale of LLM serving memory. | D5 Secs. 2, 6.2 | 2026-11-25 | |
| L-68-018 | 68M | citation | Mooncake production trace and system (cited in D5 as the one public KV-aware trace); EPaxos Revisited (Tollman, Park, Ousterhout, NSDI 2021, ref [75] of D4); Bodega [29 of D4]. | D5 Sec. 6.2 MG7; D4 refs [75], [29] | 2026-11-25 | |
| L-68-019 | 68R | category | (SAT solvers, certified UNSAT answers via proof logging). Competition requires certificates in LRAT/DRAT/VeriPB form; "instance is not solved if proof checker times out"; GRAT, DPR-trim, VeriPB timed out on some instances (VeriPB most, 25). Candidate (checker throughput, proof size) specification. | D6 https://satcompetition.github.io/2024/downloads/satcomp24slides.pdf, Heule et al. Aug 2024, slides 3 and checker slides; https://satcompetition.github.io/2024/tracks.html | 2026-11-25 | |
| L-68-020 | 68R | scale | SAT Competition 2024: 300 new main-track instances, 33 solvers; cloud-track winner MallobSat (356 solved); main-track leader Kissat. Empty-hexagon computation: certificates of "hundreds of terabytes", 174 TB imported into Lean by streaming. Giving the scale of combinatorial computation. | D6 slides 4 to 5; D7 https://arxiv.org/pdf/2607.00815 abstract, Sec. 7.2 | 2026-11-25 | |
| L-68-021 | 68V | category | (certificate-to-theorem pipelines: SAT LRAT certificate checked as stream into a Lean theorem). Source states certificates are often "not distributed or made publicly available" (empty-hexagon certificates not stored; a link to a 68 GB cube archive dead in Aug 2026). Memory depends only on live clause set with compaction. Part of formal-math tooling, may fail T3 as single-result certificates. | D7 Sec. 1, Sec. 7, Table 4 | 2026-11-25 | |
| L-68-022 | 68V | adopter | Lean core's verified LRAT checker (extended by lrat-catcher); Heule and Scheucher empty-hexagon work; Subercaseaux et al. 2024 (re-solving instead of storing). Group using certified SAT for combinatorial numbers (Ramsey-type bounds, van der Waerden numbers). | D7 Secs. 1, 7 | 2026-11-25 | |
| L-68-023 | 68Q | named problem | Matrix multiplication exponent omega: "determining it is a major open question"; current bound omega < 2.371177 (Aug 2026) vs previous 2.371339 via combination loss analysis (non-convex optimization inside a computer-assisted proof); verification by exact rational arithmetic after rounding. Fails checker test part 3 as an exponent with impractical constants; included as method lead (optimization-in-proof loop). | D8 https://arxiv.org/pdf/2608.16884, Dupont et al. 2026, Secs. 1, 4 | 2026-11-25 | |
| L-68-024 | 68Q | named problem | Tensor rank of <n,2,m> matrix multiplication: new lower bounds rank >= ceil((24m+2)/5) for n=3 and (n+2)m+n-3 for n>=4, matching Hopcroft-Kerr upper bound for n=3, m<=6; Hopcroft-Kerr upper bound ceil((3nm+max(n,m))/2) for general case, gap remains. Closed 2026 for stated cases; gaps remain. Small-case ranks matter for practical fast kernels. | D9 https://arxiv.org/pdf/2609.14393, Yang, Sep 2026, Intro, Thms 1-2 | 2026-11-25 | |
| L-68-025 | 68W | citation | AlphaEvolve, "a coding agent for scientific and algorithmic discovery": rank-48 algorithm for 4x4 complex matrix multiplication (first such), improved 14 matrix multiplication targets, kissing number in dimension 11 raised to 593; each result paired with an automated evaluator and public verification code. | D10 https://arxiv.org/pdf/2506.13131, Novikov et al. 2025, Secs. 3.1, 3.2, App. B.11 | 2026-11-25 | |
| L-68-026 | 68W | adopter | Google: AlphaEvolve scheduling heuristic for Borg "continuously recovers on average 0.7% of Google's fleet-wide compute resources"; Gemini kernel tiling heuristic gives "23% kernel speedup" and "1% reduction in Gemini's overall training time", deployed. Shows the object-with-evaluator pattern is already adopted. | D10 Secs. 3.3.1 to 3.3.2 | 2026-11-25 | |
| L-68-027 | 68T | source | AlphaEvolve limitation: "handles problems for which it is possible to devise an automated evaluator"; suggests linking LLM verbal reasoning with evaluator search. A spec checkable by machine is the precondition for this loop, so any target here must come with an evaluator. | D10 Sec. on limitations (2025) | 2026-11-25 | |
| L-68-028 | 68T | named problem | "Formal verification of AI systems remains an unresolved issue"; toy-model compact proofs of model accuracy ("Compact proofs of model performance via mechanistic interpretability", ICML 2024; Gross et al. 2024) "albeit with great difficulty"; program synthesis by mechanistic analysis (Michaud et al. 2024). Likely fails B2/T3 (single model) and spec is missing, flagged as weak. | D11 https://arxiv.org/pdf/2501.16496, Sharkey et al. Jan 2025, section on predictions and formal verification | 2026-11-25 | |
| L-68-029 | 68T | citation | Compact proofs of model performance via mechanistic interpretability (Gross et al., 2024); Dalrymple et al. 2024 "Towards guaranteed safe AI"; Seshia et al. 2022 on formal specification limits. | D11 reference list | 2026-11-25 | |
| L-68-030 | 68N | category | near-formal: (agent-assisted protocol design with a Lean verification harness: specs, reference proofs) for new, not yet deployed protocols. Source: Lean framework with "reusable safety definitions, reference specifications, and proofs", iterated with fault-injection feedback. Note B5 puts verification of not-yet-used artifacts out unless the class-level property is the target. | D4 Sec. 3.3, Abstract | 2026-11-25 | |
| L-68-031 | 68Q | people | Hung Q. Ngo, Dan Suciu, Mahmoud Abo Khamis (PANDA, polymatroid bound); Josh Alman, Virginia Vassilevska Williams (omega); Marijn Heule (SAT competitions, empty hexagon); Stefan Szeider (lrat-catcher). Search each with "open problem" and "survey". | D1, D2, D8, D6, D7 author lists | 2026-11-25 | |
| L-68-032 | 68P | source | PODS and PACMMOD database-theory venues cited by D2; Foundations of Databases (Abiteboul, Hull, Vianu 1995) as textbook; SAT Competition proceedings B-2024-1 (Univ. of Helsinki), solver and proof checker descriptions [found in search, not read: snippet]. | D2 refs; search result [snippet] | 2026-11-25 | |

## 2. Coverage by child area

Rows counted above: 32 leads. By child area: 68P 14 (L-68-001 to 013 and 032), 68M 5 (014-018), 68R 2 (019, 020), 68V 2 (021, 022), 68Q 3 (023, 024, 031), 68W 2 (025, 026), 68T 3 (027-029), 68N 1 (030). Total 32.

| Child area | Documents read bearing on it | Leads | Status |
|---|---|---|---|
| 68Mxx Computer system organization | D4, D5 | 5 | covered |
| 68Nxx Theory of software | D4 (Lean harness for protocol design), D7 | 1 | touched |
| 68Pxx Theory of data | D1, D2, D3 | 14 | covered |
| 68Qxx Theory of computing | D8, D9, D2 | 3 | touched |
| 68Rxx Discrete math in CS | D6, D7 | 2 | touched |
| 68Txx Artificial intelligence | D10, D11 (D dl survey skimmed, nothing taken) | 3 | touched |
| 68Uxx Computing methodologies and applications | none | 0 | not reached |
| 68Vxx CS support for math research | D7, D10 | 2 | touched |
| 68Wxx Algorithms in CS | D10, D8, D1 | 2 | touched |

Covered 2, touched 6, not reached 1.

## 3. Documents read

All read from downloaded text (pdftotext) unless stated.

1. https://arxiv.org/pdf/1803.09930, Ngo, "Worst-Case Optimal Join Algorithms: Techniques, Results, and Open Problems", 2018. Abstract, intro, Sec. 6 (open problems) in full. Own text.
2. https://arxiv.org/pdf/2604.04893, "Query Optimization and Evaluation via Information Theory: A Tutorial", 2026. Sec. 10 (open problems) in full, intro and grep of the rest. Own text.
3. https://arxiv.org/pdf/2502.15181, Zhao et al., "Debunking the Myth of Join Ordering: Toward Robust SQL Analytics", 2025. Abstract, intro, Sec. 2. Own text. (practitioner-leaning: DuckDB, TPC-H/JOB/TPC-DS)
4. https://arxiv.org/pdf/2610.30114, Burgelin et al., "The End of Consensus Research?", Oct 2026. Abstract, Secs. 1, 3.3, 8. Own text.
5. https://arxiv.org/pdf/2607.02574, Li, Wang, Chen, "A Survey of KV Cache Management for LLM Serving", 2026. Secs. 2, 6 (research agenda) in full, grep of the rest. Own text.
6. https://satcompetition.github.io/2024/downloads/satcomp24slides.pdf and https://satcompetition.github.io/2024/tracks.html, SAT Competition 2024 results, Aug 2024. Slides in full. Own text. (practitioner source)
7. https://arxiv.org/pdf/2607.00815, Szeider, "Streaming LRAT Certificates into Lean Theorems", Sep 2026. Abstract, Sec. 1, Sec. 7. Own text.
8. https://arxiv.org/pdf/2608.16884, Dupont et al., "Improving the matrix multiplication exponent with modern optimization and AlphaEvolve", Aug 2026. Whole note. Own text.
9. https://arxiv.org/pdf/2609.14393, Yang, "New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6", 2026. Intro and theorems. Own text.
10. https://arxiv.org/pdf/2506.13131, Novikov et al., "AlphaEvolve", 2025. Intro, Secs. 3.1 to 3.3, limitations. Own text. (practitioner-leaning: Google deployments)
11. https://arxiv.org/pdf/2501.16496, Sharkey et al., "Open Problems in Mechanistic Interpretability", Jan 2025. Sections on formal foundations and verification; grep of the rest. Own text.

Skimmed with grep only, nothing taken: https://arxiv.org/pdf/2501.14458 (survey of optimization methods for DL training; no open-problems section found by grep).

Documents found but not read: https://arxiv.org/pdf/2504.02770 (cardinality estimation with degree constraints); https://arxiv.org/pdf/2409.14094 (simple WCOJ and sampling); https://arxiv.org/pdf/2501.04190 (partition constraints); Proceedings of SAT Competition 2024 (Univ. Helsinki B-2024-1); https://arxiv.org/pdf/2611.09716 (tensor value and 9/4 bound); https://arxiv.org/pdf/2611.04175 (semidirect sums of tensors); https://arxiv.org/pdf/2305.06507 (space complexity of consensus from swap); https://arxiv.org/pdf/2505.15221 (RustSAT); https://arxiv.org/pdf/2607.27498 (certified sequential sweep). Search snippets only.

Practitioner sources: SAT Competition 2024 slides, DuckDB-integrated work (D3), Google deployments in D10. No vendor roadmap or release notes were retrieved; searches for them were not run.

## 4. Not reached

- 68Uxx entirely (computing methodologies and applications: scientific computing software, computer graphics, bioinformatics-style tools). Would search for a solver or library design document.
- 68Txx beyond two sources: scaling-law theory, training-optimization theory (the survey skimmed had no open-problems section), planning and knowledge-representation reasoners, learned index structures.
- 68Qxx: fine-grained complexity problem lists, Hopcroft-Kerr style small-case rank tables, sorting/hashing lower bounds, distributed-computing complexity surveys.
- 68Mxx beyond consensus and KV caches: compiler/autotuning and hardware design loops; classical cache replacement (Belady-gap) results.
- 68Wxx: online algorithms, ANN search, streaming algorithms surveys; 68Nxx: type systems and program synthesis reviews.
- Follow the cited D1/D2 references (PANDA, lp-norm bounds, Jaguar) and the later items in the not-read list.

## 5. Yield signal

Yes, there are targets here that could pass the checker test. The strongest are in database theory: join and conjunctive-query evaluation, where Ngo's Open Problems 1 to 8 and the 2026 tutorial's Sec. 10 give machine-checkable statements (computability and complexity of the polymatroid bound, PANDA without the polylog factor, tightness classes, CI and entropic widths) and the engines (DuckDB, commercial systems) would change join planning; the join-order robustness result for cyclic queries is a second candidate. I saw about six distinct (object, property) categories: (WCOJ/CQ algorithms, runtime vs polymatroid bound), (join-order robustness, bounded slowdown), (geo-replicated consensus, 1-RTT writes and local reads, with Lean-checked safety), (tiered KV-cache eviction, a priced policy with a contract), (SAT certificate checking, throughput at 100+ TB), (small-case matrix multiplication tensor rank, closing Hopcroft-Kerr gaps). The matrix exponent, mechanistic-interpretability verification, and most KV-cache gaps are weak: impractical constants, a single model, or the source says traces and measurements are missing, not a proof. Confidence is moderate for 68P, low for other children, since only 11 documents were read across a very broad scope and 68U was not reached; the 2018 Ngo list needs status checks against newer work.

## 6. Run stats

- Start time: 15:46:17
- End time: 15:49:02
- Web searches: 6
- Downloads: 14 (13 PDFs and the tracks page)
- Summarising fetches: 0
- Failed or refused requests: 0 (pdftotext printed syntax warnings on two PDFs; text was still extracted)
- Documents read in own text: 11 (plus one skimmed by grep)
