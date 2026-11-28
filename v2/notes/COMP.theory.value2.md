# COMP.theory: Algorithms and theory of computation (value pass)

## Before reading
This subfield designs and analyses algorithms and data structures and proves what is possible and impossible: computational complexity (which problems are hard), approximation and online algorithms (good-enough answers, and decisions made before the whole input is known), data structures, parallel and distributed algorithms, streaming and sublinear algorithms (answers from a small sample or a single pass), and the newer algorithms with predictions (use a learned guess, but stay safe if it is wrong). Its direct money is hard to isolate, since its results become the routines inside every other field's software: matrix multiplication inside machine learning and scientific computing, shortest paths inside navigation and logistics, caches and indexes inside databases. Complexity theory proper has little that fits this project's test, because its open problems (P versus NP, lower bounds) are not capabilities of a built system. Before searching, this is what I thought was promised and stalled. Matrix multiplication: the asymptotically fastest methods are "galactic" (faster only for matrices too large to exist), so there is no practical method much beyond a 1969 algorithm. Parallel algorithms: single-source shortest paths with both low total work and low depth. Online algorithms: guarantees that actually separate good from bad cache and scheduling policies (worst-case guarantees do not). Predictions: algorithms that use machine-learned advice with a proven safety net, and learned data structures with guarantees. Dynamic data structures and sublinear algorithms: I had no concrete stalled item. A caution about this note: I ran out of search allowance partway through (three of the planned searches did not run), so the pages are thinner than for the other units. The note rests on five pages, two of them opened only partly (S1 to S5) and two search summaries (S6, S7).

## Sources
- S1 | https://arxiv.org/pdf/1806.09817 (Roughgarden, "Beyond Worst-Case Analysis", 2018) | read in full: introduction, the section on models of typical instances, the smoothed-analysis and local-search passage, conclusions; the sections on semi-random models and clustering skimmed | author says worst-case analysis gives misleading advice for the simplex method (exponential worst case, polynomial in practice), for clustering (NP-hard, easy in practice) and for caches (every deterministic policy has a sequence with a 100 percent fault rate, so LRU and FIFO look alike); smoothed analysis shows the simplex method is polynomial under random perturbation but the proof needs dense perturbations and "extending this result to sparsity-preserving perturbations is an important open question"; for local max-cut the polynomial smoothed bound is proved only for low-degree and complete graphs, with a quasi-polynomial bound in general; "many unexplained gaps between the theoretical and empirical performance of widely-used algorithms" remain. Mathematical | new leaves: 2
- S2 | https://arxiv.org/pdf/2006.09123 (Mitzenmacher and Vassilvitskii, "Algorithms with Predictions", 2020 survey chapter) | read in full: abstract, introduction, closing historical notes and references; the worked examples (ski rental, caching, scheduling, learned Bloom filters) skimmed, not read in detail | authors say the aim is near-optimal performance when predictions are good and the prediction-less worst case when they are bad; challenges are the right quantity to predict, formal guarantees as a function of predictor quality, and robustness to large surprising errors; they cite a learned index structure (Kraska and others, 2018) as showing this is not purely theoretical. Mathematical and design | new leaves: 1
- S3 | https://en.wikipedia.org/wiki/Computational_complexity_of_matrix_multiplication | read in full: introduction, the exponent and laser-method sections, small-matrix multiplication-count section, and the notes on practicality; the group-theory and rectangular sections skimmed | the page says algorithms beating Strassen are not used in practice because of hidden constants; Strassen's own method is not fastest below several hundred; the 3 by 3 case needs between 19 (proved lower bound) and 23 multiplications; in 2025 an AI search agent (AlphaEvolve) found a 48-multiplication scheme for 4 by 4 matrices (first below 49 in characteristic 0), giving exponent about 2.7925 against 2.8074 for Strassen. The page also reports that in late 2026 OpenAI claimed a Lean-checked proof that the exponent is exactly 9/4, with "no review by leading mathematicians yet". That contradicts my belief that most experts think the exponent is 2; I treat the claim as unverified and rely on none of it. Wikipedia is a secondary source | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/Parallel_single-source_shortest_path_algorithm | read in full: introduction and the delta-stepping and radius-stepping sections in part; the rest skimmed | page gives work and depth bounds for two parallel shortest-path algorithms, for example radius stepping with near-linear work but depth growing roughly like n over p; it does not state an open problem; I take the open question of low-work, low-depth shortest paths from my own knowledge | new leaves: 1
- S5 | https://arxiv.org/html/2609.21889 (Hebbar, Kumar, Levin, Naor, Panigrahi, "Online Algorithms with a Sample", 2026) | read in full: abstract, introduction (parts), conclusion; proofs not read | authors say it asks whether an online algorithm given a random sample of its input can beat worst-case bounds; they give tight bounds for set cover and facility location (answering two open questions) and first robust variants where an adversary corrupts k sample elements. Pure theory, no experiments | new leaves: 1
- S6 | search summaries only (fine-grained complexity: arXiv 2205.07709, 2504.04416, 2311.00798) | read in full: no (search summary) | summaries say conditional hardness rests on hypotheses (SETH, 3SUM, all-pairs shortest paths) and that no superlinear circuit-size lower bound is known for NP | new leaves: 0
- S7 | search summaries only (Byzantine agreement: arXiv 1305.4675, 1907.10308, 2311.08060) | read in full: no (search summary) | summaries say no practical Byzantine agreement exists for large networks; this is a security-style setting (an adversary), which the project excludes, so I made no leaf | new leaves: 0

## Value leaves
### V: A matrix-multiplication method that is genuinely faster than Strassen's 1969 algorithm at the matrix sizes used in practice
- topic: COMP.theory.computational-complexity
- wants: makers of machine-learning hardware and libraries; scientific computing groups
- state: works at toy scale
- worth: speculative: matrix multiplication is the core operation of neural-network training and many solvers, so a constant-factor gain in the exponent at practical sizes would apply to a very large compute bill; S3 gives no figure
- model: designed
- obstacles: S3: every method asymptotically faster than Strassen is "galactic" (worthwhile only for sizes beyond present computers); at practical sizes the work is in small fixed schemes: for 3 by 3 the best is 23 multiplications against a proved lower bound of 19; for 4 by 4 an AI search found 48 (2025), giving exponent about 2.7925 against 2.8074. The gap is a mathematical design question (finding small schemes that also have good numerical stability and speed on hardware). Hardware performance (memory traffic) matters as much as multiplication count; that part is engineering and I did not read about it.
- practice: libraries use blocked classical multiplication, with Strassen only for large sizes
- math: a small bilinear scheme (for example 3 by 3 with fewer than 23 multiplications, or 4 by 4 with fewer than 48) with numerical stability bounds, or a proof that the known counts cannot be improved for small sizes
- mark: in source
- source: S3

### V: Algorithms with machine-learned predictions that are used inside real systems (caches, indexes, schedulers) with a proved guarantee that bad predictions cannot make them much worse than the standard method
- topic: COMP.theory.algorithms-with-predictions
- wants: database, operating-system and network-systems teams; any service with a cache, index or queue
- state: works at toy scale
- worth: speculative: S2 cites a learned index structure as a practical proof of concept; no figure
- model: designed
- obstacles: S2: it is not obvious what quantity to predict, the guarantee must scale with predictor quality (consistency when right, robustness when wrong), and machine-learning errors are "large and surprising". The theory covers ski rental, caching, scheduling and learned Bloom filters in S2; whether systems teams use the guarantees I did not check. Design and mathematical question.
- practice: learned indexes and learned Bloom filters exist without worst-case guarantees; caches use LRU-type rules
- math: consistency-robustness trade-off theorems for scheduling, indexing and caching that hold under distribution shift, not only with identically distributed predictions
- mark: in source
- source: S2

### V: Online placement and covering decisions (where to put servers, which sets to buy) that exploit past data with a guarantee, even when part of that data is wrong
- topic: COMP.theory.approximation-and-online-algorithms
- wants: operators who place facilities, caches or capacity before demand is known: cloud providers, logistics networks
- state: works at toy scale
- worth: speculative: no figure; S5 is pure theory
- model: designed
- obstacles: S5 proves tight competitive ratios when the algorithm sees a random sample, and first robust results when an adversary corrupts k sample points; everything is theoretical and no experiment was reported in what I read. The step from competitive ratios to savings in a real deployment is unexamined. Mathematical question mostly solved at the model level.
- practice: operators size by historical forecasts and slack
- math: already given in S5; the open step is models of data corruption that match real forecasting error (drift, bias) rather than adversarial replacement
- mark: in source
- source: S5

### V: A way of saying in advance which algorithm will be fast on a given workload, replacing worst-case guarantees that cannot tell good policies from bad
- topic: COMP.theory.approximation-and-online-algorithms
- wants: designers of caches, schedulers and solvers choosing between methods
- state: works at toy scale
- worth: speculative: S1 gives no figure; caching and scheduling decisions run at huge scale
- model: designed
- obstacles: S1: worst-case analysis says every deterministic cache policy has a 100 percent fault rate and cannot tell LRU from FIFO; parameterised analyses exist for caching (by locality of reference) but "many unexplained gaps between theoretical and empirical performance" remain. Mathematical question.
- practice: engineers benchmark candidate policies on real traces
- math: input models with parameterised guarantees, one per application class, with proofs that match observed rankings
- mark: in source
- source: S1

### V: Linear-programming and local-search algorithms with proofs of fast running time that cover sparse real inputs, matching how they behave in practice
- topic: COMP.theory.computational-complexity
- wants: users of optimisation solvers (logistics, energy, scheduling); solver developers
- state: works at cost
- worth: speculative: weak leaf; S1 itself says the algorithms already run well in practice (the simplex method routinely solves problems with millions of variables), so the benefit of a proof is explanation and guidance, not new capability
- model: designed
- obstacles: S1: the smoothed-analysis proof that the simplex method is polynomial needs dense random perturbations, the sparse case is "an important open question"; for local max-cut the polynomial bound is known only for degree O(log n) and complete graphs, with quasi-polynomial bounds in general. Mathematical question.
- practice: testing and tuning already deliver the benefit; the leaf adds a guarantee only
- math: smoothed analysis under perturbations that preserve sparsity; polynomial smoothed running time for local search on general graphs
- mark: in source
- source: S1

### V: Parallel shortest-path computation with both near-linear total work and small depth, so that road-network and graph queries scale with the number of processors
- topic: COMP.theory.theory-of-parallel-and-distributed-algor
- wants: navigation, logistics and graph-analytics providers; GPU graph libraries
- state: stalled
- worth: speculative: no figure; shortest paths underlie routing and many graph analyses
- model: designed
- obstacles: S4 gives work and depth bounds for delta stepping and radius stepping (near-linear work, depth that grows with graph size roughly like n over p); that no algorithm combines near-linear work with polylogarithmic depth is my own knowledge, not stated on the page, and recent partial progress (to my memory) means the exact status needs checking. Mathematical question.
- practice: delta stepping and sequential Dijkstra are used; delta stepping needs the step width tuned per graph (S4 describes the parameter)
- math: a parallel algorithm with near-linear work and polylogarithmic depth, or a conditional proof that none exists
- mark: own
- source: S4

## Impressions
- This is the thinnest unit in the pass and I would not lean on it. The two pages I read in most detail (S1, S2) are surveys of beyond-worst-case ideas and say what is proved, not what is stuck, so the leaves are weak on "stalled" and strong only on "a theorem is the missing piece".
- The page that contradicted my belief (S3) reports a 2026 unreviewed claim that the matrix-multiplication exponent equals 9/4. If true it would overturn the widely held conjecture that the exponent is 2; I did not verify it and no leaf depends on it. Worth a check before anyone cites it.
- The only leaf with a clear economic hook is practical matrix multiplication, because the compute bill it touches is enormous. Even there, hardware speed and numerical stability decide, and a smaller multiplication count alone does not.
- Most of the other leaves would be "explanations" or "guarantees on something that already works" (the weak kind the brief warns against); I flagged them as such.

## Not covered
Complexity-theoretic hardness (S6 summary; no capability), dynamic data structures, streaming and sublinear algorithms, distributed consensus without an adversary (the search returned only Byzantine, which is excluded), approximation algorithms for the travelling salesman and related problems, and the derandomisation questions. Three planned searches did not run because the search allowance was used up; I did not work around the limit. Proofs in S5 and the worked examples in S2 were not read.
