# Leads for MSC-34 (Ordinary differential equations)

Retrieved 2026-11-25. Obstacle: arXiv PDF and HTML downloads returned a short HTML page instead of the document (several papers). I did not work around this; I used other copies where they existed. Papers I only know from search snippets are marked [snippet]. Note: 5 documents were read in own text, but the practitioner source (SciML benchmarks page) is a web page summary table, and only two documents are academic surveys of the field.

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-34-001 | 34C | named problem | near-formal: rigorous (validated) integration of ODEs without exponential blow-up of enclosures ("exponential explosion of bounds", wrapping effect); Gronwall-based enclosures blow up even for x'=-1000x. Class: ODEs with Lipschitz field; measure: enclosure width after time T | https://www.andrew.cmu.edu/user/avigad/meetings/foma_workshop/cyranka.pdf, Cyranka 2018, slides 7-9; status 2018, needs checking | 2026-11-25 | |
| L-34-002 | 34C | category | (validated ODE integrators in CAPD / Taylor models, enclosure tightness and cost) used for computer-assisted existence proofs of periodic and heteroclinic orbits | Cyranka 2018 slides 5-33; Arai-Kokubu-Pilarczyk (Kokubu preprint) sec. 2-3; Gomez-Serrano 2019 sec. 1 | 2026-11-25 | |
| L-34-003 | 34C | term | "rigorous numerics", "rigorous (validated) integration", "computer assisted proof", "interval arithmetic", "Taylor models", "isolating block", "cone condition", "covering relations / h-sets", "Conley index" | Cyranka slides; Kokubu preprint abstract and sec. 2-3; Gomez-Serrano sec. 1 | 2026-11-25 | |
| L-34-004 | 34C | named problem | "cusp-transverse heteroclinic chain" in the Michelson system: question "remained open until very recently [23]"; resolved by rigorous computation (cocoon bifurcation) | https://www.math.kyoto-u.ac.jp/~kokubu/preprints/rigdynam.pdf, Arai, Kokubu, Pilarczyk, sec. 2, circa 2008; closed, before cutoff | 2026-11-25 | |
| L-34-005 | 34C | named problem | Smale's 14th Problem: proof of the dynamics of the Lorenz attractor by computer-assisted proof [Tucker, ref 131 there]; the survey says dynamics proofs were limited almost always to low-dimensional ODEs until recently | https://par.nsf.gov/servlets/purl/10166677 (Gomez-Serrano, SeMA J. 2019), sec. 1.3; closed, pre-2023 | 2026-11-25 | |
| L-34-006 | 34C | citation | Lanford III, "A computer-assisted proof of the Feigenbaum conjectures", Bull. AMS (ref 102) | Gomez-Serrano 2019 reference list | 2026-11-25 | |
| L-34-007 | 34C | citation | Hales, "A proof of the Kepler conjecture", Ann. Math. 162 (2005) (ref 82) cited as the model computer-assisted proof; Cordoba, "Nonexistence of simple hyperbolic blow-up for the quasi-geostrophic equation", Ann. Math. (ref 34) | Gomez-Serrano 2019 reference list | 2026-11-25 | |
| L-34-008 | 34C | source | Gomez-Serrano, "Computer-assisted proofs in PDE: a survey", SeMA J. 2019, https://doi.org/10.1007/s40324-019-00186-x; reference list mines the computer-assisted proof literature (CAPD, C-XSC, MPFR/MPFI, Arb libraries named) | https://par.nsf.gov/servlets/purl/10166677 | 2026-11-25 | |
| L-34-009 | 34C | adopter | CAPD (Computer Assisted Proofs in Dynamics) package; C-XSC, MPFR/MPFI, Arb as the interval libraries users of computer-assisted proofs would change if enclosures improved | Gomez-Serrano 2019 sec. 1.1; Kokubu preprint (CAPD group refs 7, 41, 42) | 2026-11-25 | |
| L-34-010 | 34C | category | (computer-assisted proofs, correctness of the verification program itself): proposed formal-methods tasks: (1) check the long numerical program's bounds a posteriori, (2) formalise that outputted bounds contain an approximate solution to any precision, (3) formalise that the bounds contain the true (nonconstructive) solution. Specification is concrete | Cyranka 2018, slide 33 "Possible applications of formal methods" | 2026-11-25 | |
| L-34-011 | 34C | people | Jacek Cyranka (rigorous numerics, formal-methods interface); Arai, Kokubu, Pilarczyk (topological rigorous methods); Gomez-Serrano; workshop "Applications of Formal Methods to Control Theory and Dynamical Systems" (2018) | Cyranka slides title page; Kokubu preprint; Gomez-Serrano | 2026-11-25 | |
| L-34-012 | 34D | named problem | near-formal: scalable verification of neural Lyapunov / barrier / contraction certificates: "there has yet to be an effective solution to the certificate verification problem that scales to networks involving >100 neurons"; MILP/SMT methods exponential in neurons (the MILP method of ref 64 demonstrated on 16 neurons) | https://ar5iv.labs.arxiv.org/html/2202.11762 (Dawson, Gao, Fan, IEEE T-RO survey), sec. V-E and VII-A.2; source dated 2022, status needs checking | 2026-11-25 | |
| L-34-013 | 34D | named problem | near-formal: data requirement and generalization error of learned certificates: "no firm theoretical footing to predict the data required"; Boffi et al. [44] prove asymptotic consistency only for systems known a priori to be stable; extending to general nonlinear systems or jointly learned controller "remains" | Dawson et al. 2022, sec. VII-A.1; needs checking (2022) | 2026-11-25 | |
| L-34-014 | 34D | named problem | "almost-Lyapunov theory" [82] applied to certificate learning "remains to formalize" the connection | Dawson et al. 2022, sec. VII-A.1; needs checking | 2026-11-25 | |
| L-34-015 | 34H | named problem | Which conditions must the reward satisfy so that the value function implies a Lyapunov function? "Is it always possible to construct such a reward, even when non-stability objectives are included?" (certificate learning vs RL) | Dawson et al. 2022, sec. VII-B.1; needs checking (2022). Formal statement, stated as questions | 2026-11-25 | |
| L-34-016 | 34H | category | (learned CLF/CBF/contraction-metric controllers, certified stability or safety with probabilistic or exhaustive verification); also measurement-robust barrier functions, which are "strictly more difficult to synthesize" | Dawson et al. 2022, sec. V-A, VII | 2026-11-25 | |
| L-34-017 | 34D | term | "neural Lyapunov functions", "control barrier function (CBF)", "control Lyapunov function (CLF)", "contraction metric", "certificate learning", "sub-level sets forward invariant" | Dawson et al. 2022, sec. II | 2026-11-25 | |
| L-34-018 | 34D | citation | Boffi et al. [44]: asymptotic consistency of certificate learning (ref in Dawson survey); Giesl and Hafstein 2015 review of Lyapunov function synthesis (traditional methods) cited there | Dawson et al. 2022, sec. I and VII; the Giesl-Hafstein note is also in [snippet] search results | 2026-11-25 | |
| L-34-019 | 34D | source | Dawson, Gao, Fan, "Safe Control with Learned Certificates: A Survey of Neural Lyapunov, Barrier, and Contraction methods", arXiv:2202.11762 (IEEE T-RO); mine reference list | https://ar5iv.labs.arxiv.org/html/2202.11762 | 2026-11-25 | |
| L-34-020 | 34D | adopter | robotics and autonomous-systems controller designers (hardware deployment with state-estimation error, control frequency and delay, disturbances, unmodeled aerodynamics) are the stated users of certified learned controllers; no regulator or quantified deployment figure in the source | Dawson et al. 2022, sec. V, VI | 2026-11-25 | |
| L-34-021 | 34K | term | state-estimation error, "control frequency and delay" named as hardware effects that break simulation-trained certificates (delay systems not treated in the survey; functional-differential theory not otherwise reached) | Dawson et al. 2022, sec. V | 2026-11-25 | |
| L-34-022 | 34A | named problem | near-formal: choice of stiff ODE method is "much more problem dependent"; best methods vary with tolerance (Rosenbrock23, lsoda, TRBDF2 at high tolerance; Rodas4/5 at low; QNDF and FBDF for large problems; radau at 1e-13). No guarantee predicts which wins. Class: stiff problems; measure: work-precision | https://docs.sciml.ai/SciMLBenchmarksOutput/dev/ ("Current Summary"), SciMLBenchmarks.jl, undated (current at retrieval) | 2026-11-25 | |
| L-34-023 | 34A | named problem | near-formal: fixed-step implicit methods "diverge on every tested problem because the high stiffness results in divergence of the Newton solvers"; ARKODE "very inconsistent and requires a lot of tweaking" (convergence guarantee for the nonlinear solve inside stiff integrators) | SciMLBenchmarks.jl summary, same URL | 2026-11-25 | |
| L-34-024 | 34A | scale | work-precision diagrams across stiff, non-stiff, dynamical (symplectic >= order 6), SDE and DAE benchmark suites give relative cost per solver, source for a cost factor | https://docs.sciml.ai/SciMLBenchmarksOutput/dev/ and /MultiLanguage/special_benchmarks/ | 2026-11-25 | |
| L-34-025 | 34A | adopter | OrdinaryDiffEq.jl / DifferentialEquations.jl, SUNDIALS (CVODE, ARKODE), Hairer dopri5/dop853, lsoda, SciPy, MATLAB ODE suite, ODE.jl, GeometricIntegrators.jl are the incumbents compared; products listed built with SciML: Pumas, Dyad, Cedar EDA, Neuroblox | SciMLBenchmarks.jl pages | 2026-11-25 | |
| L-34-026 | 34A | citation | Rackauckas and Nie, "DifferentialEquations.jl - A Performant and Feature-Rich Ecosystem for Solving Differential Equations in Julia", J. Open Research Software 5(1), 2017, doi 10.5334/jors.151; and "Confederated modular differential equation APIs for accelerated algorithm development and benchmarking", Advances in Engineering Software 132 (2019) 1-6 | SciMLBenchmarks.jl citing section | 2026-11-25 | |
| L-34-027 | 34A | citation | "A Fully Adaptive Radau Method for the Efficient Solution of Stiff Ordinary Differential Equations at Low Tolerances", arXiv:2412.14362 [snippet] | WebSearch result snippet, 2024; not read (arXiv download refused) | 2026-11-25 | |
| L-34-028 | 34C | citation | "Recent advances in rigorous computation of Poincare maps", arXiv:2104.08046 [snippet]; Fourier-Taylor parameterization of unstable manifolds, arXiv:1601.00307 [snippet]; "Polynomial interpolation and a priori bootstrap for computer-assisted proofs in nonlinear ODEs", arXiv:1704.03128 [snippet]; Analytic continuation of local (un)stable manifolds with rigorous computer assisted error bounds, arXiv:1706.10107 [snippet] | WebSearch results; not read | 2026-11-25 | |
| L-34-029 | 34C | citation | Nedialkov, Jackson, Corliss, "Validated solutions of initial value problems for ODEs" (Taylor-series survey with future research areas) [snippet] | WebSearch summary; not retrieved | 2026-11-25 | |
| L-34-030 | 34C | named problem | near-formal: rigorous enclosure of stable and unstable sets/manifolds is the hard step in rigorous dynamics [snippet] | search summary of Kokubu preprint; my own read of that text covers the Conley-index method but did not confirm this sentence | 2026-11-25 | |
| L-34-031 | 34D | category | (verified Lyapunov function for nonlinear ODE, synthesis with verification: SMT, MILP, or interval/rigorous check) | Dawson et al. 2022, sec. V-E | 2026-11-25 | |

## 2. Coverage by child area

Totals counted from the table: 31 leads. By kind: named problem 12 (L-004, 005, 012, 013, 014, 015, 022, 023, 001, 030 and 2 more as listed: none further), see recount below.

Recount by kind: named problem: 001, 004, 005, 012, 013, 014, 015, 022, 023, 030 = 10. term: 003, 017, 021 = 3. citation: 006, 007, 018, 026, 027, 028, 029 = 7. source: 008, 019 = 2. people: 011 = 1. category: 002, 010, 016, 031 = 4. adopter: 009, 020, 025 = 3. scale: 024 = 1. Total 31.

| child | documents bearing | leads | status |
|---|---|---|---|
| 34A | SciML benchmarks pages | 5 (022-027 minus 027 counted in 34A: 022, 023, 024, 025, 026, 027 = 6) | touched |
| 34B | none | 0 | not reached |
| 34C | Cyranka slides, Kokubu preprint, Gomez-Serrano survey | 17 (001-011, 028-030, and 002; exact: 001-011 = 11, 028, 029, 030 = 3, total 14) | covered |
| 34D | Dawson et al. | 7 (012, 013, 014, 017, 018, 019, 020, 031 = 8) | touched |
| 34E | none | 0 | not reached |
| 34F | none (SciML SDE benchmark mention only) | 0 | not reached |
| 34G | none | 0 | not reached |
| 34H | Dawson et al. | 2 (015, 016) | touched |
| 34K | Dawson et al. (delay as a hardware effect only) | 1 (021) | touched |
| 34L | none | 0 | not reached |
| 34M | none | 0 | not reached |
| 34N | none | 0 | not reached |

Row counts above: 34A 6 + 34C 14 + 34D 8 + 34H 2 + 34K 1 = 31, matching the table (the per-row prose counts in the table cells are the final ones: 34A 6, 34C 14, 34D 8, 34H 2, 34K 1).

Covered 1, touched 4, not reached 7.

## 3. Documents read

Read in own text:
1. https://www.andrew.cmu.edu/user/avigad/meetings/foma_workshop/cyranka.pdf, "Rigorous Numerics and Computer Assisted Proofs for Dynamical Systems", Cyranka, 2018 slides; whole deck.
2. https://www.math.kyoto-u.ac.jp/~kokubu/preprints/rigdynam.pdf, "Recent development in rigorous computational methods in dynamical systems", Arai, Kokubu, Pilarczyk, about 2008; abstract, intro, sec. 2-3 grep-read.
3. https://par.nsf.gov/servlets/purl/10166677, "Computer-assisted proofs in PDE: a survey", Gomez-Serrano, 2019; sec. 1 and reference list, remainder grepped.
4. https://ar5iv.labs.arxiv.org/html/2202.11762, "Safe Control with Learned Certificates", Dawson, Gao, Fan, 2022; sec. V-E, VII in full, rest grepped (HTML text, not PDF).
5. https://docs.sciml.ai/SciMLBenchmarksOutput/dev/ and /MultiLanguage/special_benchmarks/, SciMLBenchmarks.jl, current; summary section (web page text I downloaded, not a summarising fetch).

Documents found but not read: arXiv:2412.14362 (adaptive Radau), arXiv:2104.08046, arXiv:1601.00307, arXiv:1704.03128, arXiv:1706.10107 (arXiv downloads refused); Nedialkov-Jackson-Corliss; Springer chapter 10.1007/978-981-13-7669-6_11; Giesl and Hafstein 2015; Certified Neural Network Control Architectures (MDPI 2025); FractionalDiffEq.jl arXiv:2506.07926.

## 4. Not reached

Seven of twelve children are untouched: 34B, 34E, 34F, 34G, 34L, 34M, 34N. With more budget: a survey of Hilbert's 16th problem and limit-cycle counting (34C), delay-equation stability surveys and the Buchanan-Lillo conjecture paper (arXiv:2308.06295, seen as a search hit; 34K), stochastic ODE solver surveys and stiff SDE benchmarks (34F), spectral/eigenvalue-problem solvers for Sturm-Liouville (34B/34L), Stan/HMC or neural-ODE practitioner material (34G/34F), and a time-scales review (34N). Also a tolerance-proportionality/global-error-control source for 34A, and a standards or regulator source for 34H.

## 5. Yield signal

Moderate in two places only. Strongest candidate (object, property) categories: (a) formally verified validated-integration enclosures for ODE computer-assisted proofs (a concrete specification is stated, Cyranka slide 33, but its adopters are a small research community, so T1 value is weak); (b) scalable verified neural Lyapunov/barrier certificates (the survey states the >100-neuron verification gap, but source is 2022 and no regulator or deployment scale was found); (c) convergence/selection guarantees for stiff implicit solvers (benchmarks show failures, but state no guarantee target). I saw about four candidate categories. Confidence is low to moderate: I covered only 5 of 12 children, and 34B/E/F/G/K/L/M/N have essentially no reading.

## 6. Run stats

Start 15:40:30, end about 15:43 (second check 15:42:28 before writing). Web searches: 3. Downloads (successful): 8 files (cyranka, kokubu, nsf, dawson html, sciml, special html, plus failed ones). Summarising fetches: 0. Failed or refused requests: 4 arXiv PDF/HTML downloads returned an error page (arXiv, plus one HTML attempt) and one further attempt was blocked by the permission system, which I did not retry; arXiv API listing queries mostly returned empty (about 11 calls). Documents read in own text: 5.
