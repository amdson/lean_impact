# Leads: MSC:65Fxx Numerical linear algebra

Leads pass, timed test run, 2026-11-25. Leads are pointers only (rule R8); no row is a statement record. Formulas quoted below were read in the source's own text unless the `from` field says otherwise, but must be re-checked by the search agent (R3).

Source keys used in `from`:
- [SU26] https://arxiv.org/html/2608.19189v4 , Shah and Urschel, "Entry growth in Gaussian elimination", arXiv v4 dated 31 Aug 2026 (own text)
- [GEPP] https://arxiv.org/html/2206.01726 , "Average-case analysis of the Gaussian Elimination with Partial Pivoting" (own text; author names not captured in this run)
- [EMN24] https://arxiv.org/html/2406.03468v3 , Epperly, Meier, Nakatsukasa, "Fast randomized least-squares solvers can be just as accurate and stable as classical direct solvers" (own text; title and author names seen only in search results)
- [RNLA23] https://arxiv.org/html/2302.11474v2 , Murray, Demmel, Mahoney, et al., 2023, "Randomized Numerical Linear Algebra: A Perspective on the Field With an Eye to Software" (own text, selected passages)
- [Tref12] https://people.maths.ox.ac.uk/trefethen/nov12.pdf , Trefethen, "The Smart Money's on Numerical Analysts", SIAM News 45(9), Nov 2012 (own text)
- [RLPK] https://github.com/BallisticLA/RandLAPACK , README (summarising fetch only)
- [HM22] https://eprints.maths.manchester.ac.uk/2841/1/paper_eprint.pdf , Higham and Mary, "Mixed Precision Algorithms in Numerical Linear Algebra", MIMS preprint 2021 / Acta Numerica 2022 (table of contents only, own text; abstract via summarising fetch)
- [WS1], [WS2], [WS3]: web-search result summaries (not the documents themselves)

## 1. Lead records

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-65F-001 | MSC:65Fxx | term | "growth factor" (of Gaussian elimination); "entry growth" | [SU26] abstract, sec. 1 | 2026-11-25 | |
| L-65F-002 | MSC:65Fxx | term | pivoting strategies: "partial pivoting" (GEPP), "complete pivoting", "rook pivoting", "randomized partial pivoting" (RandPP_p), "randomized complete pivoting" | [SU26] sec. 1.1, sec. 5 | 2026-11-25 | |
| L-65F-003 | MSC:65Fxx | term | "backward stable" / "backward error"; "forward stable"; "drop-in replacement" (for QR-based solvers) | [EMN24] abstract, sec. 1, Def. 1.1 | 2026-11-25 | |
| L-65F-004 | MSC:65Fxx | term | "sketch-and-precondition", "iterative sketching", "sketch-and-solve", "sketch-and-apply", "SPIR", "FOSSILS" | [EMN24] abstract, sec. 1; "sketch-and-solve"/"sketch-and-apply" only via [WS3] | 2026-11-25 | |
| L-65F-005 | MSC:65Fxx | term | "randomized numerical linear algebra" abbreviated both "RandNLA" and "RNLA"; "sketching", "sketching operator", "SASO", "SRFT (subsampled randomized fast trig transform)", "sparse Johnson-Lindenstrauss transforms", "CountSketch", "OSNAP", "leverage scores" | [RNLA23] abstract, sec. 2; [EMN24] sec. 1 | 2026-11-25 | |
| L-65F-006 | MSC:65Fxx | term | "smoothed analysis" (of Gaussian elimination); "average-case analysis"; "bits of precision" needed for GEPP | [GEPP] abstract, final section; [Tref12] | 2026-11-25 | |
| L-65F-007 | MSC:65Fxx | term | "mixed precision" vs "multiprecision"; "iterative refinement"; "block fused multiply-add (block FMA)"; "multiword" arithmetic; "probabilistic (rounding error) analyses"; "HPL-AI Mixed Precision Benchmark" | [HM22] table of contents secs. 1.1, 1.2.4, 2.4, 4.3, 4.4, 6 | 2026-11-25 | |
| L-65F-008 | MSC:65Fxx | term | "Cholesky QR" preconditioned by randomization; "QR with randomized column pivoting" (BQRRP, CQRRPT, HQRRP) | [RNLA23] sec. 5.1.1 pointer; [RLPK] README (summarising fetch) | 2026-11-25 | |
| L-65F-009 | MSC:65Fxx | named problem | "fast matrix inverse": "can an n x n linear system of equations Ax = b be solved in O(n^{2+eps}) operations, where eps is arbitrarily small?" Described as one that "if solved affirmatively, would change the world". Note: likely owned by complexity nodes (matrix multiplication exponent); route to coordinator. | [Tref12] | 2026-11-25 | |
| L-65F-010 | MSC:65Fxx | named problem | "Why is Gaussian elimination numerically stable in practice, even though it's unstable in the worst case?" Precise form offered: for random matrices with independent normally distributed entries, how fast does the probability of a growth factor > rho decrease as a function of rho (claimed experimentally exponential; $1000 prize). Trefethen himself says it "would have little practical effect" (T1 risk). | [Tref12] | 2026-11-25 | |
| L-65F-011 | MSC:65Fxx | named problem | "complete pivoting conjecture" (folklore: growth factor under complete pivoting at most n), "one of the most famous open problems in numerical analysis" (quoting Higham 2002 p. 181). False (Gould 1991, Edelman 1992; all n >= 11 by Edelman-Urschel 2024). Asymptotics claimed settled in 2026 by [SU26]: lower bound n^{(1/16 - o(1)) log_2 n} against upper bound approx n^{0.207 log n}. Candidate "closed 2026" item; the constant in the exponent remains a gap. | [SU26] sec. 1, Thm 1.7 | 2026-11-25 | |
| L-65F-012 | MSC:65Fxx | named problem | Growth factor of rook pivoting: Foster upper bound (3/2) n^{3 log(n)/4}; previous largest known growth of order n^{1.669}; [SU26] Thm 1.6 lower bound n^{(1/4 - o(1)) log_2 n}. Closed-2026 candidate; exponent constant gap remains. | [SU26] sec. 1, Thm 1.6 | 2026-11-25 | |
| L-65F-013 | MSC:65Fxx | named problem | Randomized partial pivoting: "folklore expectation" of polynomial growth with high probability, disproved by [SU26] Thm 1.5 (growth >= e^{Omega_p(n/log n)} w.h.p. for some matrix). Authors say they are "not aware of a formal statement of this conjecture in the published literature". Also in [SU26]: every nonsingular matrix has a row permutation with polynomial growth; finding the optimal one is NP-hard; exponential growth of partial pivoting persists for sparse matrices. | [SU26] abstract, sec. 5 | 2026-11-25 | |
| L-65F-014 | MSC:65Fxx | named problem | Open questions on average-case GEPP: (i) "Sharp estimate of the growth factor": main result gives g_GEPP(A) <= n^C w.h.p. with C unspecified; simulations suggest O(n^{1/2+o(1)}); (ii) probability that GEPP succeeds in floating point: proved 1 - u^{1/8} n^C, expected 1 - u^{1-o(1)} n^C, "leave this as an open problem"; (iii) "Smoothed analysis of the growth factor"; (iv) conjecture that m + Omega(log n) bits of precision are necessary (m + O(log n) proved sufficient, improving Sankar's m + O(log^2 n)). | [GEPP] abstract, intro, final "open questions" section | 2026-11-25 | |
| L-65F-015 | MSC:65Fxx | named problem | Backward stability of randomized least-squares solvers: "none of the existing algorithms is backward stable, preventing them from being deployed as drop-in replacements for existing QR-based solvers"; SPIR and FOSSILS claimed provably backward stable (2024, closed-after-2023 candidate). Residual open item in the source's words: "the backward stability of CG- and LSQR-based implementations of SPIR is only conjectural" (proof exists only for a Lanczos-based implementation). | [EMN24] abstract; passage headed "Benefits of FOSSILS over SPIR" | 2026-11-25 | |
| L-65F-016 | MSC:65Fxx | named problem | Column subset selection: "it is not known if the columns can be chosen to minimize Frobenius- or spectral-norm error ||A_hat - A|| in time less than O(n^k)". | [RNLA23] sec. 4 (low-rank approximation; exact subsection not captured) | 2026-11-25 | |
| L-65F-017 | MSC:65Fxx | named problem | Higham's conjecture that the growth factor is at most 2 for "Higham matrices" (complex symmetric class); 2 sqrt(2) reportedly proved, sharp bound 2 reported open as of that paper. Not read; status unknown. | [WS2] search summary of https://arxiv.org/pdf/1305.5211 | 2026-11-25 | |
| L-65F-018 | MSC:65Fxx | named problem | Tensor-structured sketching: guarantees given for L = 2 factors with sub-Gaussian entries, "leaving analysis for the case when L>2 open for future work". Weak lead (may belong to 15A69/65Fxx tensor node). | [RNLA23] sec. 7 | 2026-11-25 | |
| L-65F-019 | MSC:65Fxx | source | [RNLA23] monograph (approx. 200 pp.), secs. 3 (least squares and optimization), 4 (low-rank approximation), 5 (further decompositions), 6 (leverage scores), 7 (tensors); authors say secs. 6-7 cover literature that "is still maturing". Mine for stated gaps and its reference list. | [RNLA23] abstract | 2026-11-25 | |
| L-65F-020 | MSC:65Fxx | source | [HM22] Acta Numerica survey of mixed precision NLA; abstract (via summarising fetch) says it discusses "what is known about numerical stability". Mine secs. 4.3 "Probabilistic analyses", 6 "Iterative refinement", and conclusions for unanalysed algorithms. Newer version at https://eprints.maths.manchester.ac.uk/2849/ | [HM22] ToC; eprints landing page (summarising fetch) | 2026-11-25 | |
| L-65F-021 | MSC:65Fxx | source | Abdelfattah et al., "A survey of numerical linear algebra methods utilizing mixed-precision arithmetic", IJHPCA 2021 (https://netlib.org/utk/people/JackDongarra/PAPERS/survey-mixed-ijsa-2021.pdf ; arXiv:2007.06674), with an outlook section on future architectures. Not read. | [WS1] search summary | 2026-11-25 | |
| L-65F-022 | MSC:65Fxx | source | Higham, "Accuracy and Stability of Numerical Algorithms" (2002), cited as [Hig02, pg. 181] for the complete pivoting conjecture and as [32, Ch. 20] for Householder QR backward stability; the standard place where stability open problems are stated. Also Urschel survey cited as [Urs25] and Trefethen-Bau text [TB22] "for more details". | [SU26] sec. 1; [EMN24] sec. 1 | 2026-11-25 | |
| L-65F-023 | MSC:65Fxx | source | Epperly, "Make the most of what you have: Resource-efficient randomized algorithms for matrix computations" (https://arxiv.org/pdf/2512.15929), reported to discuss whether any randomized least-squares solver is numerically stable. Not read (no HTML version retrieved). | [WS3] search summary | 2026-11-25 | |
| L-65F-024 | MSC:65Fxx | source | RandLAPACK docs/ARCHITECTURE.md and algorithm papers arXiv:2507.00976 (BQRRP), arXiv:2311.08316 (CQRRPT), arXiv:2111.11148 (CQRRT): check each for stated stability assumptions or unproved guarantees. | [RLPK] README (summarising fetch) | 2026-11-25 | |
| L-65F-025 | MSC:65Fxx | people | John Urschel, Rikhav Shah, Alan Edelman (MIT): growth factor. Search with "open problem", "survey". | [SU26] | 2026-11-25 | |
| L-65F-026 | MSC:65Fxx | people | Ethan Epperly, Maike Meier, Yuji Nakatsukasa (also Townsend, Webb): numerical stability of randomized least squares. | [EMN24]; names via [WS3] | 2026-11-25 | |
| L-65F-027 | MSC:65Fxx | people | Riley Murray, James Demmel, Michael Mahoney, Jack Dongarra, Laura Grigori and the BALLISTIC project (ICSI, UTK ICL, UC Berkeley, CU Denver; NSF grants 2004235, 2004541, 2004763, 2004850): RandBLAS/RandLAPACK. | [RNLA23] abstract page (summarising fetch) and acknowledgements | 2026-11-25 | |
| L-65F-028 | MSC:65Fxx | people | Nicholas J. Higham, Theo Mary: mixed precision, probabilistic rounding error analysis. Nick Trefethen: lists of unsolved problems. Spielman, Teng, Sankar: smoothed analysis of GE. | [HM22]; [Tref12] | 2026-11-25 | |
| L-65F-029 | MSC:65Fxx | citation | Bisain, Edelman, Urschel, "A New Upper Bound For the Growth Factor in Gaussian Elimination with Complete Pivoting" (arXiv:2312.00994; cited [BEU25]): best upper bound. R4 note: [SU26] writes it as approx n^{0.207 log n}; search summary [WS2] writes n^{0.2079 ln n + 0.91}. Check primary. | [SU26] sec. 1; [WS2] | 2026-11-25 | |
| L-65F-030 | MSC:65Fxx | citation | Edelman and Urschel [EU24] (complete pivoting conjecture false for n >= 11; rook growth n^{1.669}); Fedorovskii [Fed25] (growth of order n^{log_{7/2} 4}); Gould [Gou91]; Edelman [Ede92]; Foster [Fos97] (rook upper bound); Wilkinson [Wil61]; Higham and Higham [HH89]. | [SU26] sec. 1 | 2026-11-25 | |
| L-65F-031 | MSC:65Fxx | citation | Debate on whether large GEPP growth occurs in practice: cited as [TS90, DM07, Tre12, HT24]; smoothed analysis [San04], Sankar-Spielman-Teng SIMAX 2006. Full references are in [SU26] reference list (not transcribed). | [SU26] sec. 1; [Tref12] | 2026-11-25 | |
| L-65F-032 | MSC:65Fxx | citation | Meier, Nakatsukasa, Townsend, Webb: sketch-and-precondition with zero initialization is numerically unstable (the instability result that opened the question). Title not captured. | [WS3] search summary of [EMN24] | 2026-11-25 | |
| L-65F-033 | MSC:65Fxx | citation | "Supercharging LAPACK's Least-Squares Solver" (Blendenpik; SIAM journal), cited in [EMN24] as the sketch-and-precondition origin. | [EMN24] reference list, line cited as ref. [1] | 2026-11-25 | |
| L-65F-034 | MSC:65Fxx | category | (randomized least-squares solvers: sketch-and-precondition, iterative sketching; backward stability in floating point) | [EMN24] | 2026-11-25 | |
| L-65F-035 | MSC:65Fxx | category | (Gaussian elimination with partial pivoting on random or perturbed matrices; growth factor tail bound / bits of precision sufficient) | [GEPP]; [Tref12] | 2026-11-25 | |
| L-65F-036 | MSC:65Fxx | category | (Gaussian elimination with complete or rook pivoting; worst-case growth factor, upper vs lower bound) | [SU26] | 2026-11-25 | |
| L-65F-037 | MSC:65Fxx | category | (alternative pivoting rules incl. randomized pivoting and optimal row permutation; growth guarantee and cost of finding it) | [SU26] secs. 3-5 | 2026-11-25 | |
| L-65F-038 | MSC:65Fxx | category | (dense linear system solve; arithmetic complexity exponent, O(n^{2+eps}) with a practical algorithm) | [Tref12] | 2026-11-25 | |
| L-65F-039 | MSC:65Fxx | category | (mixed-precision factorization and iterative refinement; rounding-error / convergence guarantee). Candidate only: no stated open problem was read. | [HM22] ToC | 2026-11-25 | |
| L-65F-040 | MSC:65Fxx | category | (randomized low-rank approximation, column subset selection, randomized pivoted QR; error guarantee and complexity of optimal selection) | [RNLA23] sec. 4; [RLPK] | 2026-11-25 | |
| L-65F-041 | MSC:65Fxx | category | (structured sketching operators: SRFT with non-Hadamard transforms, sparse and tensor-product sketches; subspace-embedding guarantee). Basis: "Theoretical guarantees for SRFTs are usually established assuming F is the Walsh-Hadamard transform". | [RNLA23] sec. 2.5, sec. 7 | 2026-11-25 | |
| L-65F-042 | MSC:65Fxx | adopter | MATLAB (mldivide), numpy, scipy maintainers: these "still use classical QR-based methods" for least squares "even for problems with m >> n >> 1"; "Motivating question: Could a randomized solver be the default in a programming environment (e.g., MATLAB)..."; replacement "should only be done with assurances that the new solver is just as accurate and reliable". Direct B1 statement (a stability proof gates the method change). | [EMN24] sec. 1 | 2026-11-25 | |
| L-65F-043 | MSC:65Fxx | adopter | LAPACK / RandLAPACK / RandBLAS developers; vendors already shipping some RandNLA: "MATLAB, the NAG Library, NVIDIA's cuSOLVER, and SciKit-Learn" (e.g. cusolverDnXgesvdr). | [RNLA23] abstract, sec. 4; [EMN24] sec. 1 | 2026-11-25 | |
| L-65F-044 | MSC:65Fxx | adopter | Every built-in dense solver: GEPP "is the algorithm utilized by the built-in linear system solver in nearly every programming language"; a growth-factor result would bear on whether alternatives (rook, randomized pivoting) are adopted or abandoned. | [SU26] sec. 1 | 2026-11-25 | |
| L-65F-045 | MSC:65Fxx | adopter | Mixed-precision users named by the survey's own section titles: "Simulations", "Climate modelling and weather forecasting", "Machine learning", and the HPL-AI benchmark community. | [HM22] ToC sec. 1.2 | 2026-11-25 | |
| L-65F-046 | MSC:65Fxx | scale | "MATLAB or numpy, each of which have millions of users" (user-base statement; no citation given in the passage). Fractional-improvement factor: O(mn^2) QR vs roughly O(mn + n^3); runtime tables vs mldivide in the experiments section (Fig. 5, Table 3, SuiteSparse problems). | [EMN24] sec. 1 and numerical experiments | 2026-11-25 | |
| L-65F-047 | MSC:65Fxx | scale | "In sixty years, computer speeds have increased by 15 orders of magnitude"; with a fast inverse the tractable dimension would be n = 10^{8.5} (superscript placement read from PDF text layer; verify). Framing figure only, not an activity size. | [Tref12] | 2026-11-25 | |
| L-65F-048 | MSC:65Fxx | scale | HPL-AI Mixed Precision Benchmark results and [HM22] sec. 1.2 for quantified speedups from lower precision; NSF BALLISTIC award records for programme size. Pointers only, no figure read. | [HM22] ToC; [RNLA23] acknowledgements | 2026-11-25 | |

## 2. Documents

### Documents read

| URL | Title | Sections | Text obtained |
|---|---|---|---|
| https://arxiv.org/html/2608.19189v4 | Shah, Urschel, "Entry growth in Gaussian elimination" (2026) | Abstract, sec. 1 incl. 1.1-1.2 theorem statements, part of sec. 5, reference keys | Full own text (arXiv HTML downloaded and converted locally) |
| https://arxiv.org/html/2206.01726 | "Average-case analysis of the Gaussian Elimination with Partial Pivoting" | Abstract, intro conjecture, final open-questions section | Full own text (same route) |
| https://arxiv.org/html/2406.03468v3 | Epperly, Meier, Nakatsukasa, randomized least-squares stability paper (2024) | Abstract, sec. 1 (motivation, Def. 1.1), SPIR vs FOSSILS passage, experiment captions | Full own text (same route) |
| https://arxiv.org/html/2302.11474v2 | Murray et al., RandNLA monograph (2023) | Abstract, parts of secs. 1, 2.5, and keyword-located sentences in secs. 4, 7 | Own text, but only keyword-located passages of a very long document |
| https://people.maths.ox.ac.uk/trefethen/nov12.pdf | Trefethen, "The Smart Money's on Numerical Analysts", SIAM News 2012 | Whole (1 page) | Full own text (PDF text layer) |
| https://github.com/BallisticLA/RandLAPACK | RandLAPACK README (practitioner) | Whole README | Summary only (summarising fetch) |
| https://eprints.maths.manchester.ac.uk/2841/1/paper_eprint.pdf | Higham, Mary, "Mixed Precision Algorithms in Numerical Linear Algebra" | Table of contents only | Text extraction largely failed (encoding); effectively NOT read beyond ToC |

### Documents found but not read

- https://arxiv.org/pdf/2312.00994 Bisain, Edelman, Urschel, new upper bound for complete-pivoting growth factor
- https://arxiv.org/pdf/1305.5211 "A note on the growth factor in Gaussian elimination for Higham matrices"
- https://arxiv.org/html/2303.04892v4 (2023 paper on growth factor lower bounds; title not captured)
- https://math.mit.edu/~urschel/preprints/entrygrowth.pdf (preprint copy of [SU26])
- https://people.maths.ox.ac.uk/trefethen/publication/PDF/1985_27.pdf Trefethen, "Three mysteries of Gaussian elimination" (1985)
- https://netlib.org/utk/people/JackDongarra/PAPERS/survey-mixed-ijsa-2021.pdf Abdelfattah et al. mixed-precision survey (also arXiv:2007.06674, https://www.osti.gov/biblio/1825849)
- https://arxiv.org/pdf/2512.15929 Epperly, "Make the most of what you have: Resource-efficient randomized algorithms for matrix computations"
- https://arxiv.org/html/2311.04362v2 (title not captured; returned by the least-squares stability search)
- https://eprints.maths.manchester.ac.uk/2849/ newer version of Higham-Mary

## 3. Not reached

- 65Fxx subareas with no document read at all: iterative methods and Krylov solvers (65F10), preconditioning (65F08), eigenvalue and SVD algorithms (65F15), sparse direct methods and fill-in/ordering (65F50), matrix functions (65F60), ill-posed/regularization (65F22), structured and tensor methods. Leads here reflect only direct dense solvers, least squares, RandNLA, and (thinly) mixed precision. These subareas are "not searched", not empty.
- The Higham-Mary survey body (stability gaps for mixed-precision algorithms) and the Abdelfattah et al. outlook section. A working PDF text extractor would fix this.
- Reference lists were not transcribed; cited keys ([TS90], [DM07], [HT24], [San04], [Urs25], [Fos97]) need resolving from [SU26]'s bibliography.
- No standards-body or agency roadmap (e.g. an exascale or DOE applied-math report) and no vendor release notes were read; the only practitioner source was a README through a summarising fetch. Scale leads are therefore weak: no figure for the size of dense/least-squares solve activity was found.
- Independent confirmation of the 2026 Shah-Urschel claims (R5): only the originators' preprint was read.
- Known convergence questions for Krylov methods in finite precision (e.g. CG/Lanczos/GMRES) would be the first target with more budget; nothing on them was retrieved here beyond the SPIR remark in L-65F-015.

## 4. Yield signal

Based only on what was read, this node is not empty: it contains source-stated, mathematically precise open or recently closed statements, and at least one source ties a proof directly to a change in practice (Epperly et al. state that the lack of a backward-stability proof is what keeps randomized least-squares solvers out of MATLAB/numpy/scipy/LAPACK, a clean B1 case, with one residual conjecture stated in the source). I saw 8 candidate categories (L-65F-034 to 041), of which about 3 look solid for this project (randomized least-squares stability; average-case/smoothed GEPP growth and precision; structured-sketch guarantees), 2 are precise but weak on T1 (complete/rook pivoting worst-case growth, largely claimed closed in 2026, and Trefethen says of the GE stability mystery that it "would have little practical effect"), 1 belongs mostly to another node (fast matrix inverse / matrix multiplication exponent), and 2 are unconfirmed candidates (mixed precision, column subset selection). Scale evidence is thin: adopters are named clearly, but no quantified activity size was found.

## 5. Run stats

- Start time: 12:18:32
- End time: 12:24:10 (system clock; file written at this time)
- Web searches: 3
- Fetches: 5 via the summarising fetch tool, plus 7 direct downloads read locally as text (12 total)
- Fetches failed or blocked: 0 blocked; 4 unusable or degraded: 2 summarising fetches of arXiv PDFs returned undecoded binary (both papers then read via arXiv HTML), 1 direct download returned no HTML version (arXiv 2512.15929), 1 PDF (Higham-Mary) downloaded but its text extraction was unusable beyond the table of contents. The summarising fetch also refused to quote abstracts verbatim.
