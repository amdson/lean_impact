# Draft top 20 for the deep dive (second draft)

Redrafted 26 November 2026 by the coordinating model after the user's objection to the first draft (`top20_draft_v1.md`): many of its picks were work left undone, not work blocked by a missing mathematical or algorithmic idea. Nothing here is verified. Every entry is a judgment from leads, and the deep dive is what checks it.

## How these were picked

Each of the 253 passing categories of kinds 1 and 2 was given a `bottleneck` label (`stage1/classify_bottleneck.py`; the label is in `categories.csv` and shown in `categories.md`):

| Label | Rows | Meaning |
|---|---|---|
| idea | 48 | An idea is missing, and the row shows a record of attempts: a gap between bounds, a stated conjecture, or partial results that each fall short. |
| idea (thin) | 69 | A real mathematical question, but little record of sustained attempts. It may be hard or simply not tried. |
| proof effort | 34 | The method is known; a laborious proof or proof-producing version is missing. |
| measured | 43 | Hard in the worst case or empirical by nature. Progress is by heuristics and compute. |
| engineering | 57 | Known techniques would do it. |
| closed | 2 | The row itself says it was resolved. |

The 20 below come only from the `idea` rows. Within them the weights are as before: a named party asking, a benefit that can be explained, an exact check, and spread across domains.

The labels were made from the category rows alone, without re-reading sources. Two risks follow. A row marked `idea` on the strength of an old open-problem list may have been solved since. A row marked `idea (thin)` may have a long record that the leads did not capture.

## The 20

| # | Target | Category ids | Record of attempts | Who is asking, and the benefit |
|---|---|---|---|---|
| 1 | Wide-stripe storage codes: maximally recoverable codes with locality over a small field at high rate | R2-DAT-023, COD-004, R3-NRT-106 | Numbered open problems; known constructions need much larger fields; the authors say the regime is not constructible by known methods. | Google, Azure, Backblaze. "Every 1% of storage overhead is worth millions." |
| 2 | Join algorithms robust on cyclic queries | ALG-024, R2-DAT-001 | The acyclic case was proved and adopted. The cyclic case is a formal open problem (the known algorithm carries a polylog factor and an impractical constant). | DuckDB, Umbra, RelationalAI. Up to two orders of magnitude on complex queries. |
| 3 | Mesh Booleans and 3D snap rounding in floating point with topology guarantees | ALG-043, ALG-044, R2-CTL-103, R2-CTL-104 | The best guaranteed 3D method is O(n^19). Exact kernels stay 10 to 100 times slower. | OpenSCAD, CGAL, Blender. Called the main missing component of robust geometry kernels. |
| 4 | Hardest-to-round cases for two-argument functions, binary128 and large-argument trigonometry | NUM-039, R2-CTL-074, R2-CTL-075 | Known search algorithms are about 10^6 short of feasible for binary128. | The IEEE 754 revision. The proposed text requires correct rounding only where worst cases are known. |
| 5 | Tight formulations for storage in electricity unit commitment | R2-OPS-054 (and R2-OPS-055, thin) | Tightness is proved only under assumptions, across a line of papers. | Grid operators under the US storage-participation rule. One operator estimates $34M a year from a 30% cut in solve time. |
| 6 | A step-size rule for first-order linear programming that is both fast and has a worst-case complexity bound | R2-OPS-012 | Two regimes exist and do not meet: constant steps (provable, slow) and the adaptive heuristic (fast, unproved). | Google, NVIDIA, Gurobi, COPT, HiGHS all ship this solver family. |
| 7 | Embedded control solvers with a worst-case iteration count that depends only on dimension | R2-CTL-012, OPT-021 | Dimension-only bounds exist for box-constrained problems only; the general case has data-dependent bounds. | Embedded control users. The bound is what admits a solver into a hard real-time loop. |
| 8 | Static failover routing: ideal resilience for k-connected networks | R3-NRT-104 | A conjecture proved for k up to 5 and open from 6. | Designers of fast reroute in routers and switches. Either answer changes what they build. |
| 9 | Online virtual-machine allocation with predictions | R2-DAT-096 | A gap between competitive-ratio bounds (about 1.542 against 1.69), and open error models. | Azure, Huawei Cloud, Alibaba Cloud. The source says a 1% packing gain is substantial. |
| 10 | Safe memory reclamation with bounded garbage and no restrictive assumptions | R2-DAT-066 | A line of schemes, each missing one property. | Lock-free libraries and language runtimes with around a billion downloads. |
| 11 | Hex meshing: a test for whether a frame field can be meshed, and injective low-distortion maps | R2-CTL-105, R2-CTL-106 | Necessary conditions are known, sufficient ones are not. No method guarantees injectivity. | ANSYS, CUBIT, Coreform. Hex meshes are still fixed by hand. |
| 12 | Exactness conditions for convex relaxations of power flow on unbalanced distribution networks | R3-ETO-016 | A line of partial sufficient conditions; none covers delta connections. | Distribution operators and vendors of control software for rooftop solar and batteries. |
| 13 | Stopping and tuning rules for Markov chain Monte Carlo with a guaranteed error bound | R3-FMR-095, R3-FMR-096 | Long-standing; practice rests on diagnostics without guarantees. | Stan, PyMC, NumPyro. |
| 14 | Sketching conjectures that set default sizes in randomised linear algebra | NUM-001, NUM-002 | Stated conjectures on a maintained problem list; two were reported closed in 2026. | RandLAPACK, scikit-learn. An unblocking proof: the answer sets library defaults. |
| 15 | Seismic waveform inversion that converges from a crude starting model | R2-ENG-056 | Spurious minima have resisted decades of reformulations. | Seismic imaging contractors. Checked through a model (the wave equation). |
| 16 | Sensitivities of long-time averages in chaotic flow | R2-ENG-030, PDE-040 | The standard adjoint diverges. Shadowing methods are a line of partial fixes. | Aero-engine makers; it gates design optimisation on high-fidelity simulation. Checked through a model. |
| 17 | Optimal parallel-prefix adders | R3-HW-051 | A record table that still moves, with no optimality proofs. | Datapath generators. One recent design reports 7.7% better area-delay. |
| 18 | A C and C++ concurrency model that forbids out-of-thin-air values and permits current optimisations | R3-SYS-088 | Open for over a decade; proposed models are judged too complex. | The standards committee and compiler writers. |
| 19 | Conjugate gradients and Lanczos in finite precision: how many bits are enough | NUM-009 | An extension of a classical analysis, open for decades. | Gates low-precision hardware for the main solvers in simulation. An unblocking proof. |
| 20 | Regenerating codes with small sub-packetisation | COD-001, R3-NRT-107 | Numbered open problems; lower bound against constructions. | Ceph and Hadoop. Demand is weaker: Ceph has deprecated its code of this type. |

## What this draft gives up

- **Stated money figures.** Only items 1, 5 and 9 carry one. The first draft's strongest dollar cases were mostly `idea (thin)` or `measured`.
- **Two picks are checked through a model** (15, 16), which the spec ranks below exact checks.
- **Several rest on older sources** (8, 14, 19, 20 and the open-problem lists behind 1), so "still open" is the first thing the deep dive must check.

## Thin-record rows worth a look before the list is fixed

These have clear demand and a real mathematical question, but the row shows little record of attempts. A short search for prior attempts would settle each.

- Payment-ordering algorithms for interbank settlement (R2-OPS-091, R3-FMR-001): Can$240M average daily liquidity saved in one study.
- Type I error control for adaptive clinical trials (STA-016): a certificate exists for 4 parameters.
- Combined-cycle unit models (R2-OPS-055).
- Optimal collective-communication schedules for a given topology (R3-SYS-076).
- Garbage-collector pacing under a hard memory limit, as a trade-off theorem (R3-SYS-065).
- Differentiating outer joins without exponential blow-up (R3-SYS-024).
- Retiming across registers with asynchronous resets (R3-HW-004): "missing because difficult".

## Reserves from the `idea` rows

Symmetry-breaking proofs in SAT (R3-TLL-007, a stated conjecture); fair scheduling for LLM serving (R3-SYS-002, a factor-2 gap); the pooling problem (R2-ENG-014); nested simulation for insurance capital (R3-FMR-014); solvers and samplers for lattice field theory (PHY-011, PHY-012); multiprocessor scheduling above the 50% bound (R3-NRT-067); bounds for photonic design (PHY-071); partial-order reduction for timed automata (R3-TLL-116); sampler complexity for diffusion models (STA-003); fully discrete entropy stability (PDE-016); floating-point convex hulls (OPT-046).

## Proof-effort short list, kept apart

The method is known and the proof is the labour. This is the case a prover changes most directly.

- Correctly rounded maths functions, proved function by function (NUM-040, R2-CTL-073, R2-CTL-076, R3-TLL-028).
- Certificates for exact integer programming that cover presolve (OPT-008, R2-OPS-006, R3-TLL-058).
- Proof production in SMT solvers (R2-OPS-022, R2-OPS-023), model counters (R3-TLL-001, 002, 004), constraint-programming solvers (R3-TLL-010) and hardware model checkers (R3-TLL-097).
- Proof decomposition for floating-point datapath hardware (R3-HW-021): 4 to 6 engineer-weeks each today.
- Error bounds for special functions in tensor libraries (R3-FMR-110).

## Dropped from the first draft, and why

- **Measured:** wide-area traffic engineering, sequential equivalence checking, in-vehicle network schedules, e-graph extraction, container stowage.
- **Engineering:** scheduler preemption rules, incremental view operators (except outer joins, above), deterministic GPU kernels, warehouse deadlock protocols.

## What the deep dive should establish for each

1. Whether the source says what the lead claims, in its own text.
2. Whether the target is still open, including against 2026 preprints.
3. The record of attempts: who tried what, and where each attempt stops. This is the check on the `idea` label.
4. A near-formal statement, with each choice tied to the source.
5. The adopter, the metric and the value figure, each checked against primary text.
6. How hard it looks for current AI provers (the four tractability tags of spec section 8).
