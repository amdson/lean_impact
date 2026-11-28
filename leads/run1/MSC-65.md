# Leads: MSC-65 Numerical analysis (65Fxx excluded)

Retrieved 2026-11-25. Output of the leads pass; leads are not entries (R8).

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-65-001 | 65Mxx | scale | Amortization law on parametric Darcy flow: surrogates trained on solver-generated data "break even only after many queries, beyond thirty thousand for errors below one percent" (value-proxy scale figure for operator learning vs classical solves) | https://arxiv.org/pdf/2610.32911 (Huang et al., Oct 2026), abstract and Sec. 4.6 | 2026-11-25 | |
| L-65-002 | 65Mxx | named problem | "Conjecture 1 (accuracy, not resolution)": operator learning gains from tighter tolerances exactly where the surrogate error exponent alpha exceeds p/d; test is a matched-accuracy protocol on a 3-D problem | https://arxiv.org/pdf/2610.32911, Sec. 7 (Oct 2026) | 2026-11-25 | |
| L-65-003 | 65Mxx | named problem | "Hybrid convergence guarantees": learned iterative solvers, neural preconditioners, learned multigrid can cause "false fixed points, stagnation, or convergence failure outside training regimes"; proposed fix is residual-monitored updates with classical fallback | https://arxiv.org/pdf/2610.32911, Table S26 (Oct 2026) | 2026-11-25 | |
| L-65-004 | 65Mxx | named problem | "Out of distribution trustworthiness" for operator learning and autoregressive emulators; also "Long horizon reliability", "Shock and discontinuity preservation", "Geometry generalization" as listed decision barriers | https://arxiv.org/pdf/2610.32911, Sec. 7 and Table S26 (Oct 2026) | 2026-11-25 | |
| L-65-005 | 65Cxx | named problem | Calibrating neural uncertainty estimates against classical baselines, "generalized polynomial chaos with spectral convergence in the stochastic dimension and multilevel Monte Carlo with near-optimal" cost, at matched cost | https://arxiv.org/pdf/2610.32911, Sec. 7 (Oct 2026) | 2026-11-25 | |
| L-65-006 | 65Mxx | term | "proxy gap" and "evidence ladder": commonly reported metric vs the quantity a solver decision depends on; "Conjecture 2 (proxy gap)" says rankings by the two disagree | https://arxiv.org/pdf/2610.32911, Sec. 4.8, 7 (Oct 2026) | 2026-11-25 | |
| L-65-007 | 65Mxx | scale | Independent re-runs of a published learned solver (GON) gave RMSE 1.4 to 6.3 times the reported error (reproducibility evidence for benchmark claims) | https://arxiv.org/pdf/2610.32911, Sec. 4 (Supplement S4 cited) (Oct 2026) | 2026-11-25 | |
| L-65-008 | 65Nxx | citation | Rigorous Error Certification for Neural PDE Solvers (residual bounds certified with autoLiRPA converted to L2/uniform solution-space error); states "generalization error in the solution space remains an open problem" and lists open: compactness mechanisms, "sharper stability constants for specific equation classes", extension to operator learning and stochastic PDEs | https://arxiv.org/pdf/2603.19165 (2026), abstract, Sec. 7.5, conclusion | 2026-11-25 | |
| L-65-009 | 65Nxx | citation | Prior PINN bounds that treat residual, boundary and initial errors in isolation: Zhang et al. 2018; Xu et al. 2020; Eiras et al. 2024 | https://arxiv.org/pdf/2603.19165, Introduction and reference list (2026) | 2026-11-25 | |
| L-65-010 | 65Lxx | named problem | near-formal: validated bounds for neural-network IVP solutions; Gronwall bound with uniform Lipschitz constant gives e^{10} for L=5, T=2, "practically useless"; source proposes Lipschitz-constant matrix on a priori enclosures over short subintervals "a potential area of future investigation" | https://arxiv.org/pdf/2603.19165, App. F Remark 4 (2026); cites Li and Liu 2022 ch. 4.3 for validated IVP computation | 2026-11-25 | |
| L-65-011 | 65Mxx | citation | DeepFDM: forward-Euler finite-difference embedded in a CNN with CFL-compliant coefficient parametrisation enforcing stability and first-order convergence; beats FNO, U-Net, ResNet by 1-2 orders in NMSE; says neural operators have "not, until now, been carefully compared to established numerical PDE methods" | https://arxiv.org/pdf/2507.21269 (Chatain et al., Jul 2025), abstract, Sec. 1 | 2026-11-25 | |
| L-65-012 | 65Mxx | citation | PDEBench benchmark dataset/interface for scientific ML (TPL+22 in source reference list) and FNO (LKA+20a) as the standard neural-solver benchmark | https://arxiv.org/pdf/2507.21269, Sec. 1, refs (Jul 2025) | 2026-11-25 | |
| L-65-013 | 65Jxx | named problem | Operator learning: "mesh-independent approximation and stability guarantees should extend to random forcings", with conditions for strong solutions, pathwise stability, geometric ergodicity, posterior contraction | https://arxiv.org/pdf/2508.11004 (Aug 2025), Sec. 6 | 2026-11-25 | |
| L-65-014 | 65Cxx | named problem | "Identifiability (neural SDE)": disentangle drift vs diffusion under partial observation and irregular sampling; need "verifiable identifiability and finite-sample rates" | https://arxiv.org/pdf/2508.11004, Sec. 6, Table 2 (Aug 2025) | 2026-11-25 | |
| L-65-015 | 65Cxx | named problem | "Tail risk & rare events": "couple multi-index MLMC with rare-event biasing to obtain predictable variance-cost behavior"; metrics relative error at fixed cost, variance-decay exponent | https://arxiv.org/pdf/2508.11004, Sec. 6, Table 2 (Aug 2025) | 2026-11-25 | |
| L-65-016 | 65Cxx | named problem | "Structure-preserving SPDE integrators" keeping mass/positivity and spectra over long horizons; "Adaptive error control (in-loop)" separating discretization from statistical error | https://arxiv.org/pdf/2508.11004, Table 2 (Aug 2025) | 2026-11-25 | |
| L-65-017 | 65Cxx | term | "tamed and balanced" integrators; "tamed/balanced Milstein, linearly implicit IMEX, positivity-preserving updates"; "multi-index MLMC" (MIMC) | https://arxiv.org/pdf/2508.11004, Sec. 1, 6 (Aug 2025) | 2026-11-25 | |
| L-65-018 | 65Hxx | named problem | Smale's 17th problem: find a complex zero of n complex polynomial equations in n+1 homogeneous unknowns in average polynomial time; Beltran-Pardo (2009) give a randomized algorithm, deterministic version stated only via cited work (status needs checking: source is Jan 2022) | https://arxiv.org/pdf/2102.11727 (Cucker, Ergur, Tonelli-Cueto, v2 Jan 2022), Sec. 5 | 2026-11-25 | |
| L-65-019 | 65Hxx | citation | Beltran and Pardo, "On Smale's 17 problem: a probabilistic positive solution", Found. Comput. Math.; and "Smale's 17th problem: average polynomial time to compute affine and projective solutions", JAMS 2009 | https://arxiv.org/pdf/2102.11727, refs [7],[8] (2022) | 2026-11-25 | |
| L-65-020 | 65Hxx | citation | Burgisser and Cucker, "On a problem posed by Steve Smale", Annals of Mathematics (near-polynomial deterministic algorithm); Shub and Smale, "Complexity of Bezout's theorem I" | https://arxiv.org/pdf/2102.11727, refs [13],[53] (2022) | 2026-11-25 | |
| L-65-021 | 65Hxx | term | "linear homotopy" (ALH), "condition number", "KSS distribution" (Kostlan-Shub-Smale), "solution variety", Weyl norm vs L-infinity norm; cost for complex quadratic systems drops from n^7 to n^6.875 with L-infinity condition numbers | https://arxiv.org/pdf/2102.11727, Sec. 1, 5 (2022) | 2026-11-25 | |
| L-65-022 | 65Dxx | named problem | near-formal: Plantinga-Vegter meshing algorithm for curves/surfaces and subdivision homology of semialgebraic sets: iteration bounds improve under L-infinity norm but "reduction in the number of steps does not immediately translate into a reduction in total computational cost"; need efficient approximation of the L-infinity norm | https://arxiv.org/pdf/2102.11727, Sec. 1, 4.2, Remark 4.35 (2022) | 2026-11-25 | |
| L-65-023 | 65Gxx | scale | Interval-arithmetic code "will typically take about 8 times as long as the same procedure coded without" intervals (cost factor for rigorous computation) | https://arxiv.org/pdf/1809.08062 (ICM 2018 panel on machine-assisted proofs), p. near line 273 of text (2018, status needs checking) | 2026-11-25 | |
| L-65-024 | 65Gxx | source | Gomez-Serrano, "Computer-assisted proofs in PDE: a survey" (Muskat problem, SQG singularities, eigenvalue/spectral-gap verification); examples are mostly prestige PDE regularity questions so likely fail the deployment term, mine for method vocabulary only | https://arxiv.org/pdf/1810.00745 (2018, status needs checking) | 2026-11-25 | |
| L-65-025 | 65Pxx | named problem | Explicit discretisation of stiff systems (Heun) yields spurious attractors absent in the continuous flow; source proves capture by a period-4 sink with complex interval arithmetic and calls for "formal safety certifications in learned dynamical models" | https://arxiv.org/pdf/2603.15073 (Rychlik, Mar 2026), abstract | 2026-11-25 | |
| L-65-026 | 65Yxx | category | Low-precision arithmetic: "Lower precision arithmetic is particularly beneficial, which calls for new error analyses for many algorithms"; future heterogeneous nodes with "different kinds of accelerators on a single node" are not what current math libraries are designed for | https://www.osti.gov/servlets/purl/2530262 (Heroux et al., ECP Libraries and Tools overview, 2024), Math Libraries: Lessons Learned and Future Challenges | 2026-11-25 | |
| L-65-027 | 65Yxx | category | Mixed-precision gap: mixed-precision eigensolvers (review sec. 3.9) not in cross-platform libraries such as SLATE and SLEPc; quantum chemistry codes have not adopted mixed-precision dense solvers | https://arxiv.org/pdf/2412.19322 (Kashi et al., ORNL, Dec 2024), Sec. 6 | 2026-11-25 | |
| L-65-028 | 65Yxx | named problem | Ozaki-type splitting schemes for high-accuracy matrix multiplication on low-precision units: "there remain technical challenges to be overcome"; vision of precision "dynamically adjusted to optimize performance and energy efficiency" (Dongarra et al. [9]) | https://arxiv.org/pdf/2412.19322, Sec. 7 (Dec 2024) | 2026-11-25 | |
| L-65-029 | 65Yxx | term | "identifiable compute motifs", "iterative refinement with low-precision inner solvers", "emulate high-precision arithmetic using low-precision hardware", tools RAPTOR and SherLogs.jl for analysing effect of low precision | https://arxiv.org/pdf/2412.19322, Sec. 1, 7 (Dec 2024) | 2026-11-25 | |
| L-65-030 | 65Lxx | scale | GPU-batched cell-level ODE solves in reacting flow: explicit GPU solver nearly 60x faster than implicit CPU schemes for moderately stiff cases but speedup drops with stiffness because of thread divergence; effort per block set by the stiffest cell in lockstep | https://arxiv.org/pdf/2405.01713 (Balos et al., SUNDIALS, 2024), Sec. 1, 2 | 2026-11-25 | |
| L-65-031 | 65Lxx | category | Batched stiff ODE integration with heterogeneous stiffness: guarantee on cost or accuracy of lockstep batching, tolerance choice for adaptive integrators | https://arxiv.org/pdf/2405.01713 (2024), Sec. 2, conclusions | 2026-11-25 | |
| L-65-032 | 65Lxx | category | Mixed-precision explicit ODE methods: partially reduced precision gives up to about 2x speedup, source offers theoretical analysis of effect; explicit methods have small stability regions so high cost | https://arxiv.org/pdf/2607.07080 (Al Sayed Ali et al., Jul 2026), abstract only read | 2026-11-25 | |
| L-65-033 | 65Kxx | source | Benchmarking Optimizers for LLM Pretraining: claims of faster convergence or removed hyperparameter reliance rest on "diverse experimental protocols"; standardised sweeps over model size, batch size, duration; source read abstract and grep only | https://arxiv.org/pdf/2509.01440 (Semenov, Pagliardini, Jaggi, Sep 2025), abstract | 2026-11-25 | |
| L-65-034 | 65Kxx | citation | Convex optimization theory vs learning-rate scheduling at large-model scale ("Surprising Agreement") | https://arxiv.org/pdf/2501.18965 (2025) [snippet] | 2026-11-25 | |
| L-65-035 | 65Kxx | citation | Learning-rate warmup provably accelerates GD but earlier theory covers SGD, not momentum or Adam | https://arxiv.org/pdf/2509.07972 (2025) [snippet] | 2026-11-25 | |
| L-65-036 | 65Kxx | citation | Benchmark finding that beta2 treated as unimportant by theory matters in practice for tuned AdamW; WSD scheduler wins | https://arxiv.org/pdf/2509.01440 (2025) [snippet] | 2026-11-25 | |
| L-65-037 | 65Yxx | adopter | ECP math libraries that shipped mixed-precision: direct solvers in MAGMA, SLATE, SuperLU; iterative solvers in Ginkgo, Kokkos-Kernels; integrators in SUNDIALS; FFTs in heFFTe (would adopt a verified error analysis) | https://www.osti.gov/servlets/purl/2530262 (2024), Math Libraries | 2026-11-25 | |
| L-65-038 | 65Yxx | adopter | GPU vendors AMD, NVIDIA, Intel were invited to adopt standard APIs for batched banded, sparse iterative and sparse direct solvers; only NVIDIA cuSolverSP offers batched QR without pivoting | https://www.osti.gov/servlets/purl/2530262 (2024), Math Libraries | 2026-11-25 | |
| L-65-039 | 65Lxx | adopter | PeleC/Pele (reacting flow) and Nyx (cosmology) use SUNDIALS batched integrators for per-cell ODEs | https://arxiv.org/pdf/2405.01713 (2024), Sec. 2 | 2026-11-25 | |
| L-65-040 | 65Zxx | adopter | DFT-FE (quantum chemistry, distributed dense linear algebra, Frontier) and computational genomics codes already use mixed-precision kernels; OpenFOAM, FUN3D, Cholla, Lattice Boltzmann codes cited as mixed-precision CFD cases | https://arxiv.org/pdf/2412.19322 (2024), Sec. 2, 6 | 2026-11-25 | |
| L-65-041 | 65Txx | category | heFFTe: mixed-precision FFTs and ZFP compression to cut communication in distributed 2-D/3-D FFTs | https://www.osti.gov/servlets/purl/2530262 (2024), Math Libraries | 2026-11-25 | |
| L-65-042 | 65Mxx | people | Oberman group (DeepFDM) and Jaggi group (optimizer benchmark) as authors of baseline-comparison papers; Heroux, McInnes as ECP software leads (names as printed in sources) | https://arxiv.org/pdf/2507.21269; https://arxiv.org/pdf/2509.01440; https://www.osti.gov/servlets/purl/2530262 | 2026-11-25 | |
| L-65-043 | 65Yxx | source | ECP software overview lists math libraries and URLs: ForTrilinos, heFFTe, hypre, MFEM, PETSc/TAO, SLATE, SUNDIALS, SuperLU, Trilinos, xSDK; mine each project's release notes and design documents for stated gaps | https://www.osti.gov/servlets/purl/2530262 (2024), Table of libraries | 2026-11-25 | |
| L-65-044 | 65Yxx | scale | ECP: about 250 staff, 70 libraries and tools; frontier-class exascale systems; GPU memory-bandwidth-limited sparse kernels as first technical challenge ("low arithmetic intensity", global synchronisations) | https://www.osti.gov/servlets/purl/2530262 (2024); search snippet for staff figures [snippet] at arxiv 2311.06995 | 2026-11-25 | |

## 2. Coverage by child area

| child area | documents bearing on it | leads | status |
|---|---|---|---|
| 65Axx | none | 0 | not reached |
| 65Bxx | none | 0 | not reached |
| 65Cxx | 2508.11004; 2610.32911 Sec. 7 | 5 | covered |
| 65Dxx | 2102.11727 | 1 | touched |
| 65Exx | none | 0 | not reached |
| 65Gxx | 1809.08062; 1810.00745; 2603.19165 App. F | 2 | touched |
| 65Hxx | 2102.11727 | 4 | touched |
| 65Jxx | 2508.11004; 2610.32911 | 1 | touched |
| 65Kxx | 2509.01440 (abstract only) | 4 | touched |
| 65Lxx | 2405.01713; 2607.07080; 2603.19165 | 5 | covered |
| 65Mxx | 2610.32911; 2507.21269; 2603.19165 | 9 | covered |
| 65Nxx | 2603.19165; 2610.32911 | 2 | touched |
| 65Pxx | 2603.15073 (abstract) | 1 | touched |
| 65Qxx | none | 0 | not reached |
| 65Rxx | none | 0 | not reached |
| 65Sxx | none | 0 | not reached |
| 65Txx | ECP overview | 1 | touched |
| 65Yxx | ECP overview; 2412.19322; 2405.01713 | 8 | covered |
| 65Zxx | 2412.19322 | 1 | touched |

Total leads: 44.

Covered 4 (65C, 65L, 65M, 65Y), touched 9 (65D, 65G, 65H, 65J, 65K, 65N, 65P, 65T, 65Z), not reached 6 (65A, 65B, 65E, 65Q, 65R, 65S).

## 3. Documents read

Read in own text (downloaded, pdftotext, grep plus reading the relevant sections):

| URL | title | year | sections read |
|---|---|---|---|
| https://arxiv.org/pdf/2610.32911 | Classical, ML and Hybrid Solvers for PDEs: Evidence-Weighted Review | 2026 | abstract, Sec. 7 open problems, Table S26, conjectures |
| https://arxiv.org/pdf/2603.19165 | Rigorous Error Certification for Neural PDE Solvers | 2026 | abstract, intro, Sec. 7.5, conclusion, App. F Remark 4 |
| https://arxiv.org/pdf/2507.21269 | Numerical PDE solvers outperform neural PDE solvers | 2025 | abstract, Sec. 1, conclusion |
| https://arxiv.org/pdf/2102.11727 | Functional norms, condition numbers and numerical algorithms in algebraic geometry | 2022 | abstract, Sec. 1, Sec. 5 |
| https://arxiv.org/pdf/2508.11004 | Selective Review of Modern Stochastic Modeling | 2025 | Sec. 6 and Table 2 in full |
| https://www.osti.gov/servlets/purl/2530262 | ECP Libraries and Tools: An Overview | 2024 | Math Libraries section, Lessons Learned and Future Challenges |
| https://arxiv.org/pdf/2412.19322 | Mixed-precision numerics in scientific applications: survey and perspectives | 2024 | summary, Sec. 6 and 7 |
| https://arxiv.org/pdf/2405.01713 | SUNDIALS Time Integrators for Exascale Applications with Many Independent Systems | 2024 | intro, Sec. 2 (partial) |
| https://arxiv.org/pdf/1809.08062 | Machine-Assisted Proofs, ICM 2018 panel | 2018 | grep for cost, open items (partial) |
| https://arxiv.org/pdf/1810.00745 | Computer-assisted proofs in PDE: a survey | 2018 | grep for open items (partial) |
| https://arxiv.org/pdf/2509.01440 | Benchmarking Optimizers for LLM Pretraining | 2025 | abstract and grep only |
| https://arxiv.org/pdf/2607.07080 | Mixed precision explicit numerical methods for ODEs | 2026 | abstract only |
| https://arxiv.org/pdf/2603.15073 | The Evolution of Computer-Assisted Proof in Analysis | 2026 | abstract only |

Summary-only: none through the fetch tool. Search-result snippets: 2501.18965, 2509.07972 (marked [snippet]).

Documents found but not read: https://arxiv.org/pdf/2311.06995 (downloaded, ECP software delivery; staff figure from snippet only), 2504.19192, 2311.14201, 2307.05039 (SDE convergence papers), 2512.05084, 2608.28557 (optimizer survey blog), 2011.12984 (SUNDIALS GPU), 2205.03922, 2608.13067 (CAP audit), personales.unican.es Beltran-Pardo JAMS PDF, Lairez FoCM paper (deterministic Smale 17 algorithm, name from snippet).

## 4. Not reached

Child areas 65A, 65B, 65E, 65Q, 65R, 65S untouched. With more budget: boundary integral and fast multipole practice (65R, 65E); extrapolation and Anderson acceleration in solvers (65B); function approximation and quadrature at scale (65D beyond meshing); finite element exascale library design documents (MFEM, deal.II, hypre) for 65N; NUFFT and sparse FFT sources for 65T; IEEE 1788 interval standard and Rump's Acta Numerica survey for 65G; full reads of the optimizer benchmark and optimization theory papers for 65K; Lairez deterministic Smale paper to settle the status of that problem.

## 5. Yield signal

Candidate checker-test targets exist but are concentrated in guarantees for new or accelerated methods, not in classical theorems. I saw about eight distinct (object, property) categories: learned or hybrid PDE solvers with convergence or error certificates (residual-to-solution error, hybrid convergence guarantees); low and mixed-precision error analyses for libraries (eigensolvers, ODE integrators, GEMM emulation); batched stiff ODE integration cost guarantees; neural SDE identifiability and MLMC rare-event variance; condition-based cost for homotopy and meshing algorithms; spurious attractors in explicit discretisation of stiff systems; validated bounds for neural IVP solutions; optimizer and learning-rate-schedule theory for large models. Strongest: mixed-precision error analysis (named by DOE ECP as needed, with adopters and scale), certified error for neural PDE solvers (gates replacing classical solvers, B1), and hybrid convergence guarantees. Weak: computer-assisted PDE singularity proofs (prestige, no deployment path). Several sources say the obstacle is evidence and benchmarking rather than a missing theorem (2610.32911), which fails part 3 of the checker test for those items. Confidence is moderate for 65M, 65L, 65Y, 65C, and low elsewhere, since 6 of 19 children were not reached and 4 were touched through abstracts only; several sources are 2026 arXiv items I could not cross-check.

## 6. Run stats

Start 15:45:17, end 15:48:23. Web searches 7. Downloads 14. Summarising fetches 0. Failed or refused requests 0. Documents read in own text 13 (7 substantively, 6 partially or abstract only).
