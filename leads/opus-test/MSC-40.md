# Leads: MSC:40 Sequences, series, summability

Leads agent run, 2026-11-25. Leads only (rule R8): nothing here is a statement record. All documents marked "full text" were downloaded and read in their own text (arXiv HTML/PDF via curl + pdftotext), not through a summarising fetch.

Scope note: the practically used part of this area (convergence acceleration / extrapolation, Anderson acceleration) sits on the boundary between MSC 40A/40C/40G and MSC 65B (numerical acceleration of convergence) and 65H (nonlinear systems). Leads tagged MSC:40 here may be routed by the coordinator to 65B/65H.

## 1. Lead records

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-40-001 | MSC:40 | term | "sequence transformations", "convergence acceleration techniques", "extrapolation to the limit" (synonyms for scalar extrapolation methods) | https://arxiv.org/html/2602.01301v1, K. Jbilou, "A survey of scalar and vector extrapolation", 2026, Sec. 1 intro (full text) | 2026-11-25 | |
| L-40-002 | MSC:40 | term | "vector extrapolation methods": "MPE", "RRE", "MMPE", "vector ε-algorithm (VEA)", "topological ε-algorithm (TEA)", "block extrapolation", "tensor extrapolation" | Jbilou 2026, Sec. 4 contents and Sec. 4.5, 6 (full text) | 2026-11-25 | |
| L-40-003 | MSC:40 | term | "Richardson extrapolation", "Romberg integration", "Aitken's Δ² process", "Shanks transformation", "Wynn's ε-algorithm", "ρ-algorithm", "E-algorithm", "Henrici's transformation / H-algorithm" | Jbilou 2026, Secs. 2–3 (full text) | 2026-11-25 | |
| L-40-004 | MSC:40 | category | (Minimal polynomial extrapolation, stability/robustness on nonlinear iterations): source says MPE "may display less predictable behavior for nonlinear iterations ... may result in stagnation or even divergence", while "RRE is generally regarded as the most robust in nonlinear settings" — stated empirically, no theorem cited | Jbilou 2026, Sec. 4.1.6 (full text) | 2026-11-25 | |
| L-40-005 | MSC:40 | category | (RRE applied to linear discrete ill-posed problems, regularisation / filter-factor property): RRE "acts as a filtering mechanism for the truncated singular value decomposition (TSVD)" | Jbilou 2026, Sec. 4.1.5 (full text) | 2026-11-25 | |
| L-40-006 | MSC:40 | adopter | PageRank-type large sparse graph computations (example on amazon-0302, N=262,111) and "multi google pagerank" via tensor extrapolation [refs 10, 11]; also colour image / video / hyperspectral completion and restoration [refs 7–9] | Jbilou 2026, Secs. 5.2 and 6 (full text) | 2026-11-25 | |
| L-40-007 | MSC:40 | citation | D. A. Smith, W. F. Ford, A. Sidi, "Extrapolation methods for vector sequences", SIAM Review 29 (1987) 199–233 (survey to mine) | Jbilou 2026, ref [60] (full text) | 2026-11-25 | |
| L-40-008 | MSC:40 | citation | C. Brezinski, S. Cipolla, M. Redivo-Zaglia, Y. Saad, "Shanks and Anderson-type acceleration techniques for systems of nonlinear equations", IMA J. Numer. Anal. 42(4) (2022) 3058–3093 — stabilised AA, local convergence "proved under some assumptions" | Jbilou 2026 ref [22]; Saad 2025 Sec. 6 p. ~870 (full text) | 2026-11-25 | |
| L-40-009 | MSC:40 | source | C. Brezinski, M. Redivo-Zaglia, "Extrapolation and Rational Approximation: The Works of the Main Contributors", Springer 2020; Brezinski & Redivo-Zaglia, "Extrapolation Methods: Theory and Practice", North-Holland 1991; Brezinski, "Convergence acceleration during the 20th century", J. Comput. Appl. Math. 122 (2000) 1–21 | Saad 2025 reference list (full text) | 2026-11-25 | |
| L-40-010 | MSC:40 | source | Y. Saad, "Acceleration methods for fixed-point iterations", Acta Numerica 34 (2025) 805–890 — the most comprehensive recent review; theory of AA in Sec. 6, SCF in Sec. 4, ML in Sec. 8 | https://www.cambridge.org/core/journals/acta-numerica/article/acceleration-methods-for-fixedpoint-iterations/2FABE7BD50568960C8CD86A6F4D77D72 (full text PDF) | 2026-11-25 | |
| L-40-011 | MSC:40 | term | "Anderson acceleration (AA)", "Anderson mixing", "Pulay mixing", "DIIS (direct inversion in the iterative subspace)", "Anderson–Pulay mixing", "FP-accelerators", "AA-TGS", "nlTGCR" | Saad 2025, abstract, Secs. 4.4, 6, 8 (full text) | 2026-11-25 | |
| L-40-012 | MSC:40 | named problem | Whether AA is faster than the underlying fixed-point iteration: "The theory in the Toth–Kelley article does not prove that the convergence of an AA accelerated sequence will be faster than that of the original fixed-point iteration"; Evans et al. (2020) show improvement near the fixed point for contractive maps but slowdown when the base iteration converges quadratically | Saad 2025, Sec. 6, pp. ~869–870 (full text) | 2026-11-25 | |
| L-40-013 | MSC:40 | named problem | Global convergence of AA: "without any modifications, it is not possible to guarantee that the method will converge. A few papers address this 'global convergence' issue" (safeguarding, Zhang–O'Donoghue–Boyd 2020) | Saad 2025, Sec. 6, p. ~870 (full text) | 2026-11-25 | |
| L-40-014 | MSC:40 | named problem | Asymptotic convergence factor of windowed AA(m): De Sterck, He, Krzysik (2024) "note in their conclusion that bounding the asymptotic convergence factors remains an open and difficult question"; Garner–Lerman–Zhang answer it for linear symmetric (and symmetric-Jacobian nonlinear, adapted method) case and state future work: "generalize our results to non-symmetric linear operators and refine the estimations of the r-linear convergence factor" | https://arxiv.org/html/2311.02490v3, C. Garner, G. Lerman, T. Zhang, "Improved Convergence Factor of Windowed Anderson Acceleration for Symmetric Fixed-Point Iterations", v3 2025, Sec. 1 and Sec. 6 (full text) | 2026-11-25 | |
| L-40-015 | MSC:40 | citation | H. De Sterck, Y. He, O. A. Krzysik (2024), residual convergence bounds for windowed AA / Krylov relation — source of the "open and difficult question" statement (L-40-014); also De Sterck & He (2022): "it is not clear how [the gain factor] may be evaluated or bounded in practice" | Garner–Lerman–Zhang 2025, Sec. 1 (full text) | 2026-11-25 | |
| L-40-016 | MSC:40 | citation | A. Toth, C. T. Kelley, "Convergence analysis for Anderson acceleration", SIAM J. Numer. Anal. (2015) (local r-linear convergence); C. Evans, S. Pollock, L. G. Rebholz, M. Xiao (2020) "A proof that Anderson acceleration improves the convergence rate..."; S. Pollock, L. G. Rebholz, IMA J. Numer. Anal. 41 (2021) 2841–2872; Rebholz & Xiao (2023) superlinear/sublinear case | Saad 2025 Sec. 6 and refs; Garner et al. 2025 Sec. 1 (full text) | 2026-11-25 | |
| L-40-017 | MSC:40 | people | Y. Saad (Minnesota); C. Brezinski, M. Redivo-Zaglia; H. De Sterck group (Waterloo); L. Rebholz, S. Pollock; C. T. Kelley; A. Sidi; K. Jbilou; G. Lerman | Saad 2025; Garner et al. 2025; Jbilou 2026 (full text) | 2026-11-25 | |
| L-40-018 | MSC:40 | adopter | Electronic-structure / DFT codes: self-consistent field (SCF) iteration for Kohn–Sham equations accelerated by Anderson/Pulay (DIIS) mixing, "widely used in computational chemistry" | Saad 2025, Sec. 4 (4.1, 4.4) (full text) | 2026-11-25 | |
| L-40-019 | MSC:40 | adopter | Deep-learning training: AA/RRE/AA-TGS wrapped around SGD/Adam in PyTorch; "acceleration methods ... have the potential to emerge as powerful tools for training AI models. While adapting them to the stochastic framework poses challenges, it also offers a promising opportunity for future research"; memory forces window size m very small | Saad 2025, Sec. 8, pp. 883–885 (full text) | 2026-11-25 | |
| L-40-020 | MSC:40 | category | (Anderson acceleration with stochastic / mini-batch fixed-point maps, convergence guarantee) — candidate category flagged as future research by source | Saad 2025, Sec. 8 (full text) | 2026-11-25 | |
| L-40-021 | MSC:40 | category | (Windowed Anderson acceleration AA(m), asymptotic r-linear convergence factor vs. base iteration, non-symmetric operators) | Garner et al. 2025 Sec. 6; Saad 2025 Sec. 6 (full text) | 2026-11-25 | |
| L-40-022 | MSC:40 | adopter | PETSc nonlinear solver SNESANDERSON ("Anderson Mixing nonlinear solver"), options -snes_anderson_m, -snes_anderson_beta, restart types; refs Anderson 1965 and Brune–Knepley–Smith–Tu 2015 | https://petsc.org/release/manualpages/SNES/SNESANDERSON/ (PETSc 3.26.1 docs, full text) | 2026-11-25 | |
| L-40-023 | MSC:40 | citation | P. R. Brune, M. G. Knepley, B. F. Smith, X. Tu, "Composing scalable nonlinear algebraic solvers", SIAM Review 57(4) (2015) 535–565 (practitioner-side reference for AA/NGMRES composition) | PETSc SNESANDERSON page, References (full text) | 2026-11-25 | |
| L-40-024 | MSC:40 | adopter | SUNDIALS KINSOL: Picard and fixed-point solvers with Anderson acceleration, QR-updated least squares, optional column removal, damping β_n "By default the damping is disabled", AA-specific stopping criteria | https://sundials.readthedocs.io/en/latest/kinsol/Mathematics_link.html, Secs. 7.2.12–7.2.15 (full text) | 2026-11-25 | |
| L-40-025 | MSC:40 | term | Levin-type transformations; "d-transformation", "D-transformation" (Levin & Sidi 1981); remainder-asymptotics classes for series and infinite integrals | https://arxiv.org/html/2508.01406v2, D. Levin, "Accelerating Convergence in Series and Infinite Integrals: Revisiting Levin and Sidi's Contributions", 2025, abstract, Secs. 3–4 (full text) | 2026-11-25 | |
| L-40-026 | MSC:40Hxx | named problem | "Is the hypothesis of regularity necessary in Theorem 2.2?"; "Is it possible to obtain a version of Orlicz-Pettis Theorem for the matrix summability induced by A?" (A not necessarily regular) | https://arxiv.org/pdf/2307.02237, F. León-Saavedra, M. C. Listán-García, M. P. Romero de la Rosa, "Classical theorems through convergence methods", 2023, Sec. 5 (full text) | 2026-11-25 | |
| L-40-027 | MSC:40Hxx | named problem | "Let A be a matrix defining a non-necessarily regular summability method. Is it possible a Korovkin-type result incorporating the A-summability? In general, for which matrices A is a Korovkin-type result possible?" | León-Saavedra et al. 2023, Sec. 5 (full text) | 2026-11-25 | |
| L-40-028 | MSC:40Hxx | named problem | "Is it possible to find an example of an ℓ∞-Grothendieck subspace which is not a Grothendieck space?" | León-Saavedra et al. 2023, Sec. 5 (full text) | 2026-11-25 | |
| L-40-029 | MSC:40Axx | term | "statistical convergence", "lacunary convergence / lacunary equistatistical convergence", "convergence through ideals", "αβ-statistical convergence", "almost summability", "Banach limits", "weakly unconditionally Cauchy series", "inequality preserving / order-inequalities preserving" methods | León-Saavedra et al. 2023, keywords and refs [1]–[10] (full text) | 2026-11-25 | |
| L-40-030 | MSC:40Hxx | source | arXiv:2307.02515, "Korovkin-type approximation results through summability methods in the Applied Science" — said to "provide further directions and a preparation for questions which remain open" | web search result snippet only (not read) | 2026-11-25 | |
| L-40-031 | MSC:40 | source | MDPI Mathematics special issue "Summability and Convergence Methods" (deadline 30 April 2026); topics listed include statistical convergence, Cesàro summability, lacunary convergence, Tauberian theorems | https://mdpi.com/journal/mathematics/special_issues/XDLYU506MX — seen only via search-result summary | 2026-11-25 | |
| L-40-032 | MSC:40 | source | E. J. Weniger, "Nonlinear sequence transformations for the acceleration of convergence and the summation of divergent series", arXiv:math/0306302 — search summary says it notes ε-algorithm "cannot accelerate logarithmically convergent sequences" (term: "logarithmic convergence") | web search result summary only (not read) | 2026-11-25 | |
| L-40-033 | MSC:40 | scale | Scale for SCF/DFT activity (L-40-018) and for nonlinear PDE solves using PETSc/KINSOL (L-40-022, L-40-024): no figure found in what was read; look for HPC allocation shares of DFT codes (e.g. national computing centre usage reports) and for AA iteration-count savings reported in Saad 2025 Sec. 4 experiments | inferred pointer from Saad 2025 Sec. 4; no figure retrieved | 2026-11-25 | |

## 2. Documents

### Documents read
1. https://arxiv.org/html/2602.01301v1 — K. Jbilou, "A survey of scalar and vector extrapolation" (2026). Read: abstract, Sec. 1, Sec. 4.1.5–4.1.6, 4.4, 5.2 header, Sec. 6 conclusion, reference list. Full text. No explicit open-problems section.
2. https://arxiv.org/pdf/2307.02237 — León-Saavedra, Listán-García, Romero de la Rosa, "Classical theorems through convergence methods" (2023). Read: abstract, Sec. 1, Sec. 5 "Concluding remarks and some questions", start of references. Full text.
3. https://arxiv.org/html/2508.01406v2 — D. Levin, "Accelerating Convergence in Series and Infinite Integrals: Revisiting Levin and Sidi's Contributions" (2025). Read: abstract, section headings, Secs. 2–4 skim, conclusion area. Full text. No open problems found.
4. Cambridge PDF of Y. Saad, "Acceleration methods for fixed-point iterations", Acta Numerica 2025 (doi:10.1017/S0962492924000096). Read: abstract, contents, Sec. 6 AA theory pages, Sec. 8 ML, references (partial). Full text.
5. https://arxiv.org/html/2311.02490v3 — Garner, Lerman, Zhang, windowed AA convergence factor (v3 2025). Read: Sec. 1 related work, Sec. 6 conclusion. Full text.
6. https://petsc.org/release/manualpages/SNES/SNESANDERSON/ — PETSc manual page (practitioner). Full text.
7. https://sundials.readthedocs.io/en/latest/kinsol/Mathematics_link.html — SUNDIALS KINSOL mathematical considerations, Secs. 7.2.12–7.2.15 (practitioner). Full text.

(7 documents; two of them, 6–7, are short practitioner docs.)

### Documents found but not read
- arXiv:2307.02515, Korovkin-type approximation through summability methods.
- arXiv:math/0306302, Weniger, nonlinear sequence transformations (long report).
- arXiv:1105.2787, "On a new general method of summation" (2011).
- Chagas, Tenreiro Machado, Lopes, divergent series overview, Mathematics 2021 (DOAJ).
- MDPI special issue page "Summability and Convergence Methods".
- arXiv:2203.14627 (Chen & Vuik, non-stationary AA open question, per search summary).
- arXiv:2512.21269 (dynamical-systems view of AA).
- arXiv:2312.04776 (De Sterck, Krzysik, Smith? restarted AA for symmetric linear systems, per search summary).
- Brezinski 2000 "Convergence acceleration during the 20th century".

## 3. Not reached
- Classical summability (40C–40G: Tauberian theorems, Cesàro/Abel/Borel, absolute summability) has no practitioner side in what I saw; with more budget I would read one Tauberian-theory survey and Weniger's report on divergent-series summation (Borel/Padé resummation in physics) to see whether resummation in quantum field theory / perturbation series gives adopters.
- Saad 2025 Sec. 4 (SCF) experiments and Sec. 6 in full, for iteration-count figures; HPC usage reports for DFT share (scale).
- Chen–Vuik non-stationary AA open question; De Sterck–He–Krzysik 2024 conclusion (primary source for L-40-014).
- 40Bxx (multiple series) and 40Jxx (abstract structures) not touched at all.
- No search for convergence-acceleration libraries (mpmath nsum, SciPy) release notes.

## 4. Yield signal
Classical MSC 40 (summability theory proper) looks nearly empty for this project: the only explicit open questions found (León-Saavedra et al. 2023: Orlicz–Pettis and Korovkin-type results for non-regular matrix methods, ℓ∞-Grothendieck subspaces) are pure functional analysis with no deployment path (fail T1). The live material is at the 40/65B boundary in convergence acceleration, specifically Anderson acceleration: source-stated open questions on whether and by how much windowed AA beats the base fixed-point iteration (asymptotic factor, non-symmetric case), global convergence, and stochastic/ML settings. Its adopters are concrete (PETSc, SUNDIALS KINSOL, DFT/SCF codes via Pulay/DIIS, possibly ML training). A guarantee could plausibly change default solver settings, but practitioners already use AA without one, so T1 is uncertain. I saw about 4 distinct candidate categories (AA convergence factor; AA global convergence; AA under stochastic maps; MPE/RRE robustness on nonlinear iterations), and all are better filed under MSC 65B/65H. No scale figure was found.

## 5. Run stats
- Start: 14:08:11
- End: 14:14:36
- Web searches: 3
- Fetches: 7 document downloads via curl (no WebFetch used); 0 failed or blocked
