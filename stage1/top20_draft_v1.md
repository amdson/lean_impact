# Draft top 20 for the deep dive

Drafted 26 November 2026 by the coordinating model, for the user to adjust. Nothing here is verified: every entry is a judgment from leads, and the deep dive is what checks it. Figures are as the lead files report them.

## How these were picked

From the 253 passing categories of kinds 1 and 2 in `stage1/categories.csv` (243 new objects, 10 unblocking proofs), in this order of weight:

1. **The object is the product.** A new algorithm, protocol, code, circuit or formulation with an exact check.
2. **Someone is asking for it.** A named maintainer, operator or standards body.
3. **The benefit can be explained directly**, ideally with a sourced figure.
4. **Reached more than once.** Several targets were found independently by two or three scopes, which is the best signal available before verification.
5. **Spread.** No more than two picks from one domain.

## The 20

| # | Target | Category ids | Who is asking | Why it is here |
|---|---|---|---|---|
| 1 | Tight integer-programming formulations for storage and combined-cycle units in electricity unit commitment | R2-OPS-054, R2-OPS-055 | MISO, PJM, other grid operators | A formulation with a tightness proof is a purely mathematical object. One operator estimates $34M a year from a 30% cut in solve time. |
| 2 | Payment-ordering and liquidity-saving algorithms for interbank settlement, with an approximation ratio and a delay bound | R2-OPS-091, R3-FMR-001, R3-FMR-002 | Bank of Canada, Payments Canada, Monetary Authority of Singapore | Found by two scopes. One study reports Can$240M average daily liquidity saved. |
| 3 | Wide-stripe storage codes: maximally recoverable locally recoverable codes over a small field at high rate | R2-DAT-023 to 025, R3-NRT-106, R3-NRT-110, COD-004 | Google, Backblaze, Azure, Alibaba Cloud, VAST Data | Found by three scopes. Verified by algebra, deployable as is; "every 1% of storage overhead is worth millions". |
| 4 | Correctly rounded mathematical functions fast enough to be the default library, with proved worst cases | NUM-039, NUM-040, R2-CTL-073 to 076, R3-TLL-028 | glibc, LLVM libc, the IEEE 754 revision | Found by three scopes. A proof changes proposed standard text; every numerical program inherits the result. |
| 5 | Certificates for exact integer programming that cover presolve | OPT-008, R2-OPS-006, R3-TLL-058 | SCIP developers | Found by three scopes. Closes the gap that solvers currently certify only the presolved problem. |
| 6 | Wide-area traffic engineering with a certified optimality gap inside the five-minute control loop | R2-NET-011, R2-DAT-110, R3-NRT-007 | Microsoft, Google, other cloud backbone operators | Found by three scopes. Links are reportedly provisioned at 30 to 40% utilisation, so a guaranteed allocation bears on capital spend. |
| 7 | Synthesis of collective-communication schedules for GPU clusters: correct, deadlock-free, optimal under a link-cost model | R2-CHP-082, R3-SYS-076, R3-SYS-077 | NVIDIA NCCL, Microsoft Azure | Found by two scopes. One source puts 30% of training time in these collectives. |
| 8 | Mesh Booleans and snap rounding in floating point with topology guarantees | ALG-043, ALG-044, R2-CTL-103, R2-CTL-104 | OpenSCAD, CGAL, Blender, libigl | Found by two runs. The sources call it the main missing component of robust geometry kernels. |
| 9 | Sequential equivalence checking for retiming and register merging at industrial size | R3-HW-022, R3-HW-004 | Synopsys; open-source synthesis flows | The lead says verification is what gates a 2% area and 1.9% power gain on synthesised logic. |
| 10 | Compiler rewrite rules with proofs: generalising peephole optimisations under undefined behaviour, and e-graph extraction with shared costs | R2-CHP-051, R2-CHP-063 | LLVM maintainers, Microsoft Visual C++, Cranelift | About 2,000 open missed-optimisation issues in LLVM; every compiled program benefits. |
| 11 | Deterministic numerical kernels: batch-invariant and bitwise-reproducible GPU operations with bounded slowdown | R3-SYS-013, R3-SYS-099, OPT-069, R2-NET-052 | vLLM, NVIDIA, codec developers | The same need appears in LLM serving and in neural codecs. The current deterministic mode reportedly costs 1.6 times. |
| 12 | Type I error control over a family of adaptive clinical trial designs | STA-016 | Regulators and trial designers | The only unblocking proof on the list, and the clearest quality-of-life case: it replaces per-design simulation studies. |
| 13 | Incremental view maintenance operators with correctness and update-cost bounds (inequality joins, ordering, outer joins) | R3-SYS-021, R3-SYS-022, R3-SYS-024 | Feldera, Snowflake, Databricks | New operators that engines currently lack; the check is equality with the non-incremental query. |
| 14 | Deadlock-free planning and reservation protocols for warehouse robot fleets | R3-ETO-033, R3-ETO-042 | Amazon Robotics, Symbotic, Open-RMF deployments | A protocol with a progress proof; a deadlock stops a warehouse. |
| 15 | Embedded predictive-control solvers with a certified worst-case iteration count | OPT-021, R2-CTL-012, R2-CTL-013 | Embedded control tool maintainers and users | Found by two runs. The certificate is what allows a solver into a hard real-time loop. |
| 16 | Schedule synthesis for time-sensitive in-vehicle networks, and optimal assignment of communication semantics | R3-NRT-079, R3-NRT-093 | Automotive manufacturers and suppliers | Exact combinatorial objects checked against the standard's timing model. |
| 17 | Join algorithms robust on cyclic queries, within the known output-size bound | ALG-024, R2-DAT-001 | DuckDB, Umbra, cloud analytic engines | Found by two runs. The acyclic case was proved and adopted; the cyclic case is stated as open. |
| 18 | Preemption rules for cluster schedulers: no cascades, guaranteed termination, all-or-nothing admission | R2-DAT-099, R3-SYS-055, R3-SYS-093 | Kubernetes scheduler and Kueue maintainers | Small, precise wants from issue trackers, with exact checks and waiting maintainers. |
| 19 | Proof production for automated reasoning tools: certifying model counters, SMT theories without proofs, constraint-programming global constraints | R3-TLL-001, R2-OPS-022, R3-TLL-010 | cvc5, Lean and Isabelle users, solver developers | Self-reinforcing: better proof output from solvers makes every other target cheaper to check. |
| 20 | Container and ferry stowage planning with guaranteed stability feasibility | R3-ETO-052, 053, 054, 056 | Liner carriers; DFDS | An industry no academic taxonomy pointed to; stability constraints are exactly computable. |

## Reserves

If you drop any of the 20, these are next, in no fixed order:

- Decoders for quantum error correction with bounded worst-case latency (COD-033).
- Operating envelopes for unbalanced distribution grids with robust feasibility (R3-ETO-020).
- New 6G code base matrices and short-blocklength codes (R2-NET-024, R2-NET-026); time-sensitive because of the standardisation window.
- Semantic-version break detection for typed packages (R3-TLL-143).
- Garbage-collector pacing under a hard memory limit (R3-SYS-065).
- Lithography mask synthesis with consistency across parallel templates (R2-CHP-001).
- Error bounds for special functions in tensor libraries (R3-FMR-110).
- Exact standard-cell layout beyond 48 transistors (R3-HW-031).

## What I left out on purpose

- **Guarantees for existing methods** (kind 3), per the agreed priority, including the simulation error-bound categories from run 1.
- **Learned-controller safety.** No row meets the bar: no regulator, operator or vendor is on record saying a missing guarantee blocks deployment.
- **Targets checked through a model of the physical world**, except where noted. They rank below exact checks.
- **Drug discovery and protein design.** Their lead files were not consolidated (stopped by safeguards), so they could not be considered.

## What the deep dive should establish for each

1. Whether the source says what the lead claims, in its own text.
2. Whether the target is still open, including against 2026 preprints and tracker status.
3. Whether known mathematics already solves it.
4. A near-formal statement, with each choice tied to the source.
5. The adopter, the metric and the value figure, each checked against primary text.
6. How hard it looks for current AI provers (the four tractability tags of spec section 8).
