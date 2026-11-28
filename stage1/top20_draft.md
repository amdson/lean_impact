# Shortlist for the deep dive (third draft)

Re-ranked 26 November 2026 by the coordinating model after 22 short web searches, one per target. Each search was a single query read from the result summary, not from the papers, so every status below is provisional. Earlier drafts: `top20_draft_v1.md` (before the bottleneck label), `top20_draft_v2.md` (before the searches).

The list has 17 entries, not 20. Six of the second draft's picks fell out on the searches and I did not pad the list from weaker rows.

## Checked and kept, in my order of preference

| # | Target | Category ids | What the search found | Who is asking, and the benefit |
|---|---|---|---|---|
| 1 | Wide-stripe storage codes: maximally recoverable codes with locality over a small field | R2-DAT-023, COD-004, R3-NRT-106 | Nothing newer than 2023 found. Field-size lower bounds and constructions still apart. | Google, Azure, Backblaze. "Every 1% of storage overhead is worth millions." |
| 2 | Hardest-to-round cases for the power function in double precision, and for quad precision | NUM-039, R2-CTL-074 | Narrowed: one-argument double-precision functions were reported fully solved in November 2025. The power function and quad precision are still open. | The IEEE 754 revision; glibc and LLVM maths libraries. |
| 3 | Tight formulations for storage in electricity unit commitment | R2-OPS-054 | An active line of convex-hull results from 2024 to 2026, each partial (single period, then facets for several periods). Humans are moving fast here. | Grid operators. One operator estimates $34M a year from a 30% cut in solve time. |
| 4 | A step-size rule for first-order linear programming with a worst-case guarantee | R2-OPS-012 | Two 2026 papers say no convergence guarantee exists for the adaptive rule the solvers use. | Google, NVIDIA, Gurobi, COPT, HiGHS all ship it. |
| 5 | Join algorithms that are robust on cyclic queries | ALG-024 | A 2025 paper by the group that solved the acyclic case states the cyclic case is open. The related theory problem (R2-DAT-001) is claimed solved in a December 2025 preprint, so it is dropped. | DuckDB, Umbra, RelationalAI. |
| 6 | Static failover routing: resilience to k-1 failures in k-connected networks | R3-NRT-104 | Still described as open for k of 6 and above in 2025 and 2026 papers. | Designers of fast reroute. The cleanest statement on the list; the money case is indirect. |
| 7 | Mesh Booleans and 3D snap rounding with topology guarantees | ALG-043, ALG-044, R2-CTL-103, R2-CTL-104 | A practical iterative method shipped in CGAL in 2025. Whether it carries a full guarantee was not established; the guaranteed method is still impractical. | OpenSCAD, CGAL, Blender. |
| 8 | Hex meshing: when a frame field can be meshed, and maps guaranteed injective | R2-CTL-105, R2-CTL-106 | A 2023 result gives local conditions, stated as necessary and not sufficient. Open. | ANSYS, CUBIT, Coreform. Hex meshes are still repaired by hand. |
| 9 | Type I error certificates for adaptive clinical trials | STA-016 | Promoted. One method exists (2022 to 2024) and I found no successor. The open part is scaling beyond a few parameters. | Regulators and trial designers. Replaces per-design simulation studies. |
| 10 | Safe memory reclamation with bounded garbage and no restrictive assumptions | R2-DAT-066 | A 2025 thesis adds schemes that still need signals or hardware support. The answer may be an impossibility result. | Lock-free libraries and language runtimes. |
| 11 | Exactness of power-flow relaxations on unbalanced distribution networks | R3-ETO-016 | Partial: a 2021 paper recovers exact solutions for delta connections by modified relaxations. A general sufficient condition was not found. | Distribution operators and vendors of control software. |
| 12 | Payment ordering for interbank settlement, with an approximation guarantee | R2-OPS-091, R3-FMR-001 | Promoted with a caveat. A December 2025 central-bank paper restates it as NP-hard, and I found no approximation result. That reads as little tried, not as tried and failed. | Central banks and payment operators. Can$240M average daily liquidity saved in one study. |
| 13 | Conjugate gradients and Lanczos in finite precision: how many bits are enough | NUM-009 | Partial results continue in 2025 and 2026. Open. | Gates low-precision hardware for standard solvers. |
| 14 | Optimal parallel-prefix adders | R3-HW-051 | Classical bounds from 2005 to 2014 and nothing newer found. Open in general. | Datapath generators. The smallest value case here. |

## Kept but not checked

I ran no search on these three. They rest on my own knowledge that each is long open.

| # | Target | Category ids |
|---|---|---|
| 15 | Sketching conjectures that set defaults in randomised linear algebra (two reported closed in 2026) | NUM-001, NUM-002 |
| 16 | Seismic waveform inversion that converges from a crude starting model (checked through a model) | R2-ENG-056 |
| 17 | Sensitivities of long-time averages in chaotic flow (checked through a model) | R2-ENG-030, PDE-040 |

## Dropped after the searches

| Target | Why |
|---|---|
| Regenerating codes with small sub-packetisation | Lower bounds are near tight with matching constructions for the main cases. |
| C and C++ model without out-of-thin-air values | A pragmatic fix was reportedly voted into C++29 in June 2026 (one blog post). The formal model remains research, but the committee's need is mostly met. |
| Control solvers with dimension-only iteration bounds | A 2025 solver claims this for general problems. What remains is speed, which is measured. |
| Online virtual-machine allocation with predictions | Tight bounds were published in December 2024 for one prediction model. The gap in the row dates from 2020. |
| Stopping rules for Markov chain Monte Carlo | A long record of partial results under assumptions. A general guarantee looks ill-posed. Moved to reserves. |
| Optimal collective-communication schedules | A 2026 conference paper gives throughput-optimal schedules for any topology in polynomial time. |
| Differentiating outer joins | Older maintenance methods exist without the blow-up. Looks like engineering. |

## Not checked from the thin-record list

Combined-cycle unit models (a tight formulation exists from 2015 and nothing newer was found; left out), garbage-collector pacing under a memory limit, retiming with asynchronous resets.

## Reserves and the proof-effort list

Unchanged from `top20_draft_v2.md`.

## What the deep dive should establish for each

1. Whether the source says what the lead claims, in its own text.
2. Whether the target is still open, read from the papers and not from search summaries.
3. The record of attempts: who tried what, and where each attempt stops.
4. A near-formal statement, with each choice tied to the source.
5. The adopter, the metric and the value figure, each checked against primary text.
6. How hard it looks for current AI provers (the four tractability tags of spec section 8).

## Sources for the status checks

- https://arxiv.org/pdf/2212.12123 and https://usenix.org/conference/fast23/presentation/kadekodi (storage codes)
- https://members.loria.fr/PZimmermann/talks/raim2025.pdf (hardest-to-round cases)
- https://arxiv.org/html/2411.17484v2 and https://arxiv.org/html/2506.21470v1 (storage formulations)
- https://arxiv.org/pdf/2606.08638 and https://arxiv.org/html/2501.07018v2 (linear programming step rule)
- https://arxiv.org/html/2502.15181v2 and https://arxiv.org/html/2512.10217v2 (joins)
- https://dl.ifip.org/db/conf/networking/networking2025/1571127170.pdf and https://arxiv.org/html/2601.03934v1 (failover routing)
- https://www.cgal.org/2025/06/13/autorefine-and-snap/ (snap rounding)
- https://cgg.unibe.ch/publication/011283 and https://arxiv.org/pdf/2202.12670 (hex meshing)
- https://arxiv.org/pdf/2212.10042v3 (adaptive trials)
- https://arxiv.org/html/2509.02457v1 (memory reclamation)
- https://authors.library.caltech.edu/108691 (power-flow relaxations)
- https://www.bis.org/publ/work1318.pdf (payment ordering)
- https://arxiv.org/html/2510.11379v2 (conjugate gradients)
- https://www.cerc.utexas.edu/utda/publications/J48.pdf (prefix adders)
- https://arxiv.org/pdf/1901.05112 and https://arxiv.org/pdf/1710.05876 (regenerating codes)
- https://people.kernel.org/paulmck/c-pointer-zap-and-oota-progress (C++ memory model)
- https://arxiv.org/html/2502.07738v2 (control solvers)
- https://api.crossref.org/works/10.1145%2F3700437 (virtual-machine allocation)
- https://arxiv.org/pdf/2510.22690 (Monte Carlo stopping rules)
- https://www.usenix.org/conference/nsdi26/presentation/zhao-liangyu (collective schedules)

## Rows the user has asked to keep

- **PHY-018** Exchange-correlation functional forms built from exact constraints: proof that a form (including a learned one) satisfies the stated constraints. Marked uncertain by the checker; kept at the user's request on 26 November 2026. Related lead: numerically ill-behaved functionals, `leads/run4/QMS-01.md`.
