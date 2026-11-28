# Partial work to date

25 November 2026. Companion to `SEARCH_SPEC.md`.

This file records what an earlier pass produced and how it screens under the version 1 terms. Nothing here satisfies the specification yet. It is a set of seeds and lessons, not a draft of the list.

## 1. What exists

| Item | What it is | Standing under the spec |
|---|---|---|
| `High value provable statements.md` | Report of 24 to 25 November 2026: 67 entries in nine areas, with inline source links | Written under looser terms. Entries are referenced below by number. Put it in `prior/`. |
| 18 raw research-note files | Notes from 9 first-round search agents, 8 gap-fill agents, and 1 verification agent | Source of the report. Uneven: each agent reported partial coverage. |
| Entry 4.7 of the report | Randomized numerical linear algebra, added after the main pass from direct searches | The entry closest to what the spec asks for. |
| Stage 1A backbone | Drafted 25 November 2026: `stage1/nodes.csv`, 1,001 rows from MSC2020, ACM CCS 2012, arXiv, and the Berkeley dwarfs. IEEE societies and SIAM activity groups were not retrieved (`taxonomies/README.md`). | Dispositions are the coordinating model's and await user review. Later progress (leads run 1, the first consolidation, the demand lists) is recorded in `STATUS.md`, not here. |

## 2. Why the earlier report does not meet the spec

1. **Agent-formulated statements.** About 65 statements carry an `[inference]` tag, meaning an agent wrote the formal statement. Rule R2 forbids these as entries.
2. **Memory-sourced material.** Items tagged `[memory]` have no retrieved source (rule R1).
3. **Summarised fetches.** Most pages were read through a tool that summarises, so formulas and figures were not checked against primary text (rule R3).
4. **No adoption-path evidence.** The report recorded stakes as loss or spend figures. It did not collect the artifact-and-adopter evidence that test T1 requires.
5. **Scope.** Much of the old top tier is security, verification of systems in use, or single-artifact certificates, all now excluded.

## 3. Screening of the 67 entries

This is a preliminary screening by the coordinating model, done from the report text without new searches. It needs re-checking in stage 1.

Dispositions:

- **IN**: the category passes T1, T2 and T3 on the evidence already in the report.
- **CASE 2**: boundary case B2; in only if the bottleneck test is met.
- **T1?**: passes T2 and T3; whether anything would be done differently is unverified.
- **OUT**: fails a named term.

"Missing" says what the spec still requires. "Statement" means a source-stated open statement; "adoption" means T1 evidence.

### Area 1. Software and hardware verification

| Entry | Subject | Disposition | Reason or missing |
|---|---|---|---|
| 1.1 | Absence of undefined behaviour in systems code | OUT | T3, and systems in use |
| 1.2 | Crash-freedom of kernel-mode interpreters | OUT | T3, and systems in use |
| 1.3 | Soundness of the eBPF verifier | OUT | T3; security |
| 1.4 | Hypervisor isolation | OUT | T2 |
| 1.5 | Processor RTL refines its instruction-set model | OUT | T3 (ruling B5) |
| 1.6 | Distributed-protocol implementations | OUT | T3 |
| 1.7 | Production code refines an executable specification | OUT | T3 |

### Area 2. Simulation and numerical analysis

| Entry | Subject | Disposition | Category (object, property) or reason | Missing |
|---|---|---|---|---|
| 2.1 | Constant-free a posteriori error bounds | IN (B1) | (discretisations of nonlinear PDEs, guaranteed computable error bounds with bounded effectivity) | Statement; adoption |
| 2.2 | Schemes for multi-dimensional compressible Euler | IN | (numerical schemes for hyperbolic systems, convergence to a selected solution) | Adoption. Open problems are source-stated (Feireisl survey). |
| 2.3 | Neural surrogates of PDE solutions | IN (B1) | (learned PDE solvers, certified error bounds) | Statement; adoption |
| 2.4 | Validated existence of specific Navier–Stokes solutions | OUT | T1. The method (validated numerics) is a tool for 2.1 and 2.3. | |
| 2.5 | Machine-checked floating-point linear algebra | OUT | T1: verifies routines already in use. Error analysis of new algorithms falls under 4.7. | |
| 2.6 | Growth factor of complete pivoting | T1? | | Adoption |
| 2.7 | Mixing bounds outside the log-concave case | IN | (MCMC and molecular-dynamics samplers, mixing-time bounds for multimodal targets) | Statement; adoption |
| 2.8 | Navier–Stokes and Euler blow-up | OUT | T1 | |

### Area 3. Codes and information theory

| Entry | Subject | Disposition | Category or reason | Missing |
|---|---|---|---|---|
| 3.1 | Quantum LDPC codes with decoders and thresholds | IN | (quantum LDPC code families with efficient decoders, proven thresholds under circuit noise) | Statement |
| 3.2 | Magic-state overhead | IN | (magic-state preparation protocols, overhead at practical code sizes) | Statement |
| 3.3 | Storage codes: sub-packetisation and field size | IN | (MSR and locally recoverable codes, sub-packetisation and field-size bounds) | Adoption (no cost figure found) |
| 3.4 | Short codes at finite blocklength | IN | (explicit short block codes, gap to the normal approximation) | Statement (was from memory); adoption |
| 3.5 | Deletion-channel capacity | T1? | | Adoption |
| 3.6 | Trace reconstruction | T1? | | Adoption |
| 3.7 | Gilbert–Varshamov versus MRRW | T1? | | Adoption |
| 3.8 | Reed–Muller strong capacity; 3-query locally decodable codes | T1? | | Adoption |

### Area 4. Algorithms and optimisation

| Entry | Subject | Disposition | Category or reason | Missing |
|---|---|---|---|---|
| 4.1 | AC optimal power flow | IN, recast (B4) | (convex relaxations of AC power flow, exactness for network classes). Per-solve certificates are out. | Statement |
| 4.2 | Unit commitment and convex hull pricing | IN, recast (B4) | (unit-commitment formulations and pricing, exact or polynomial algorithms). Per-solve certificates are out. | Statement |
| 4.3 | Strongly polynomial linear programming | T1? | | Adoption |
| 4.4 | Matrix multiplication | T1? for small explicit schemes; OUT for the exponent ω | ω: T1 (the source calls the algorithms unused in practice) | Adoption |
| 4.5 | Stepsize schedules for gradient descent | T1? | | Adoption |
| 4.6 | Metric TSP, R(5,5), three-machine scheduling | T1? for TSP and scheduling; OUT for R(5,5) | R(5,5): T1 | Adoption |
| 4.7 | Randomized numerical linear algebra | IN | (randomized solvers and factorisations, sharp constants and floating-point stability) | Adoption, quantified |

### Area 5. Control and safety-critical systems

| Entry | Subject | Disposition | Category or reason | Missing |
|---|---|---|---|---|
| 5.1 | Barrier and Lyapunov certificates at scale | CASE 2 | (certificate synthesis for nonlinear and hybrid systems, scalability guarantees). Certificates for one plant are out (T3). | Bottleneck evidence |
| 5.2 | Stability of converter-heavy grids | CASE 2 | (interconnections of plants meeting an interface specification, compositional stability) | Bottleneck evidence; statement |
| 5.3 | Avionics and rail code proofs | OUT | T3, and systems in use | |
| 5.4 | Neural-controller verification | CASE 2 | (neural-network verification algorithms, completeness and checkable proofs). Robustness to adversarial inputs is out (T2). | Bottleneck evidence |
| 5.5 | Safe-distance rules for driving | CASE 2 | (kinematic safety models, proved safe-distance rules). Largely closed. | Bottleneck evidence |
| 5.6 | Joint spectral radius, static output feedback, Witsenhausen | T1? | | Adoption |

### Area 6. Machine learning theory

| Entry | Subject | Disposition | Category or reason | Missing |
|---|---|---|---|---|
| 6.1 | Data selection under redundancy | IN | (data selection and reweighting rules, excess-risk guarantees in terms of effective sample size) | Statement (the report's was agent-formulated); adoption |
| 6.2 | LoRA rank thresholds | IN | (low-rank adaptation, rank and landscape guarantees beyond the NTK regime) | Statement; adoption |
| 6.3 | Conformal coverage under dependence and shift | IN (B1) | (conformal predictors, coverage under non-exchangeable data) | Statement (was from memory); adoption |
| 6.4 | Privacy accounting for DP-SGD | OUT | T2 (ruling B3) | |
| 6.5 | Diffusion sampling complexity | IN | (diffusion samplers, iteration and sample complexity) | Statement; adoption |
| 6.6 | Low-degree conjecture | T1? | | Adoption |
| 6.7 | Hallucination bound; transformer circuit limits | T1? | | Adoption |
| 6.8 | Non-vacuous generalisation bounds; compact proofs | T1? | Proofs about one trained model fail T3. | Adoption |
| 6.9 | Optimiser guarantees for deep networks | IN | (SGD and Adam on nonlinear networks, convergence and schedule guarantees) | Everything; the entry was unsourced |

### Area 7. Economics, markets and law as code

| Entry | Subject | Disposition | Reason or missing |
|---|---|---|---|
| 7.1 | Benefit and tax engines equal their statutes | OUT | T3, and systems in use |
| 7.2 | Trading-system invariants | OUT | T3; trust |
| 7.3 | Clearing networks with credit default swaps | T1? | Adoption |
| 7.4 | Truthful and optimal multi-item auctions | OUT | T2 (ruling B3) |
| 7.5 | EFX allocations | T1? | Adoption |
| 7.6 | Approximate Nash, stable-matching counts, Aiyagari uniqueness | T1? | Adoption |

### Area 8. Physical sciences

| Entry | Subject | Disposition | Category or reason | Missing |
|---|---|---|---|---|
| 8.1 | Quantum advantage for ground-state chemistry | IN | (quantum versus classical algorithms for ground-state energy, provable separation or classical tractability) | Statement |
| 8.2 | Hardness of the exact density functional | OUT | Status: closed in 2009, before the cutoff; no open form sourced | |
| 8.3 | Quantum speedups for optimisation | T1? | | Adoption |
| 8.4 | Magnetohydrostatic equilibria with nested surfaces | T1? | The report found no design claim in the source. | Adoption |
| 8.5 | Hilbert's sixth problem | OUT | T1 | |
| 8.6 | Global Attractor Conjecture | T1? | | Adoption |
| 8.7 | Background-only items (Yang–Mills gap and others) | OUT | T1; all from memory | |

### Area 9. Biology

| Entry | Subject | Disposition | Category or reason | Missing |
|---|---|---|---|---|
| 9.1 | Fitness identifiability under phylogenetic correlation | IN | (fitness models fitted to evolutionary sequence data, identifiability and effective sample size) | Quantitative statement (the report's was agent-formulated) |
| 9.2 | Gauge freedom in sequence–function models | IN, closed 2025 | (sequence–function models, parameter identifiability up to gauge) | Open form |
| 9.3 | Sample complexity of sparse epistasis | IN | (sparse fitness landscapes, recovery from passively sampled or noisy data) | Statement |
| 9.4 | Coupling recovery; what protein language models learn | IN | (Potts and masked language models on correlated sequences, sample complexity of coupling recovery) | Statement |
| 9.5 | Calibration of pathogenicity evidence | OUT for now | Not well-defined (3.1). Log in `gaps/unformulated.md`. | |
| 9.6 | Limits of phylogenetic and demographic inference | T1? | Main results closed before the cutoff; open forms were from memory. | Statement |
| 9.7 | Bounds for sequence algorithms | IN | (sequence alignment and indexing, average-case and conditional complexity bounds) | Adoption |
| 9.8 | Continuum limits of agent-based biofilm models | IN, seed only | (individual-based growth models with mechanical exclusion, convergence to a continuum PDE) | Statement. The report found no source; its statement was agent-formulated. |
| 9.9 | Fixation-probability complexity; interventional identifiability | T1? | | Adoption |

### Tally

IN: 23. CASE 2: 4. T1?: 21. OUT: 19. Total 67.

## 4. Candidate areas not yet searched

These came from the coordinating model's memory after the randomized-linear-algebra omission was noticed. They are not findings. Stage 1A should reach them, or not, through the taxonomies.

- Sparse recovery and nonconvex estimation: compressed sensing, matrix completion, phase retrieval.
- Structured solvers: Laplacian solvers, multigrid convergence, hierarchical-matrix rank bounds.
- Tensor methods: decomposition hardness, tensor-train rank guarantees.
- Numerical integration: quasi-Monte Carlo discrepancy, high-dimensional tractability.
- Database theory: join-size bounds, worst-case optimal joins, sketch data structures.
- Queueing and scheduling for data centres.
- Network protocols: congestion-control stability, routing convergence.
- Mesh generation: termination and quality guarantees.

## 5. Process lessons from the first pass

1. **Decomposition by application domain hid cross-cutting methods.** Nine domain agents left randomized linear algebra as one clause in one brief. The spec's taxonomy backbone exists to prevent this.
2. **Agents were overloaded.** Each had seven to nine topics and used roughly 20 to 55 tool calls. All 17 research agents reported partial coverage. The spec caps an agent at three related categories.
3. **Unsourced topics vanished.** The report writer was told to assert only sourced claims, so whatever the agents did not reach dropped out of view. Rule R7 keeps it visible.
4. **Ranking leaned on headline loss figures.** That favoured outages and blackouts over methods embedded in everything. Rule R6 replaces this with the value proxy.
5. **A shared cap of 200 web searches per turn was hit** in the chat environment, across all agents. Check what limit applies in the new environment and size batches to it.
6. **Fetch summaries were not checked against primary text.** One formula in the report (the a posteriori bound in entry 2.1) had to be corrected by hand.

## 6. Calibration of the premise

The report's calibration section checked eleven 2026 claims of AI-produced proofs. Two were independently confirmed, seven rested only on the originating organisation, and two were disputed. The full table, with sources, is in the report. The four conditions under which current systems do well are restated in `SEARCH_SPEC.md`, section 8.