# Leads: MSC:65Fxx — Numerical linear algebra

Leads agent, test run. Retrieved 2026-11-25. Every lead below comes from a document retrieved in this run. All four documents were read as full text, using PDFs downloaded with curl and converted with pdftotext. No summarising fetch was used. Per R8, these are pointers only; none is a statement entry.

Abbreviations for `from`:
- **SIM** = Amsel, Baumann, …, Solomonik, Srivastava, Townsend et al., "Linear Systems and Eigenvalue Problems: Open Questions from a Simons Workshop", arXiv:2602.05394v2, 2 Apr 2026, https://arxiv.org/pdf/2602.05394v2
- **RLA** = Murray, Demmel, Mahoney, Erichson, Melnichenko, Malik et al., "Randomized Numerical Linear Algebra: A Perspective on the Field With an Eye to Software", arXiv:2302.11474v2, 12 Apr 2023, https://arxiv.org/pdf/2302.11474
- **DM** = Dereziński & Mahoney, "Recent and Upcoming Developments in Randomized Numerical Linear Algebra for Machine Learning", arXiv:2406.11151v2, 2024, https://arxiv.org/pdf/2406.11151
- **MXP** = Abdelfattah, Anzt, Boman, Carson, Cojean, Dongarra, …, Higham, …, Yang, "A survey of numerical linear algebra methods utilizing mixed-precision arithmetic", IJHPCA 2021, DOI 10.1177/10943420211003313, https://netlib.org/utk/people/JackDongarra/PAPERS/survey-mixed-ijsa-2021.pdf

## Lead records

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-65F-001 | MSC:65Fxx | source | Simons workshop open-question list: 5 sections (linear systems, eigenvalue problems, low-rank approximation and index selection, sketching, tensor/quantum/other), with numbered Problems 2.1–6.5. It was distilled from "a set of 55 open questions proposed by participants". The original 55 are a further source if they can be obtained. | SIM, abstract, §1 Introduction | 2026-11-25 | |
| L-65F-002 | MSC:65Fxx | named problem | "Algebraic Multigrid Analysis for Theoretical Computer Scientists" (Problem 2.3): AMG in Õ(nnz(M)) time for "polynomially bounded SWCDDM matrices", giving Z with Ω(1)M⁻¹ ⪯ Z ⪯ O(1)M⁻¹; variants include "only for planar matrices" | SIM §2.2, p.8 | 2026-11-25 | |
| L-65F-003 | MSC:65Fxx | named problem | "Scalable iterative solvers for a set of parameterized benchmark problems" (Problems 2.1–2.2): parameterized PDE discretizations (diffusion etc.) "within reach for algorithms with linear or nearly linear convergence guarantees"; extend TCS Laplacian solvers beyond "SDDM" / "SDD" matrices | SIM §2.1, pp.4–8 | 2026-11-25 | |
| L-65F-004 | MSC:65Fxx | named problem | "Conjugate gradient versus sketch-and-project"; Problem 2.4 "Polynomially decaying eigenvalues": asymptotics of T_CG vs T_RCD | SIM §2.3, p.10 | 2026-11-25 | |
| L-65F-005 | MSC:65Fxx | named problem | "The effect of outlying singular values (or eigenvalues)": Problems 2.5–2.10, i.e. complexity of (n,k,l,κ) systems in Õ(k^ω + nnz(A)κ), "p-averaged condition number" κ̄_p (Problem 2.6, best known p>1/2 general, p>1/4 psd, per [DS25]), and "bit complexity" of solving sparse systems (2.9, 2.10) | SIM §2.4, pp.11–14 | 2026-11-25 | |
| L-65F-006 | MSC:65Fxx | named problem | "Develop a descriptive convergence bound for GMRES applied to nonnormal linear algebraic systems" (2.12); find a model problem where "eigenvalue clusters" of M⁻¹A really predict GMRES steps (2.13); explain GMRES acceleration after the transient (2.14) | SIM §2.5, pp.14–17 | 2026-11-25 | |
| L-65F-007 | MSC:65Fxx | named problem | "How many bits of precision are necessary to guarantee that CG ... obtains an approximate solution with normwise backward error at most ϵ in n (or fewer) steps?" (2.17); Lanczos under inexact mat-vecs (2.18); extend Paige's analysis to block Lanczos (2.19) | SIM §2.6, pp.17–19 | 2026-11-25 | |
| L-65F-008 | MSC:65Fxx | named problem | "Forsythe conjecture" (Problem 2.20): limit vectors of the even and odd subsequences of restarted/s-step iterations | SIM §2.7, p.19 | 2026-11-25 | |
| L-65F-009 | MSC:65Fxx | named problem | "Deterministic Pseudospectral Shattering" (3.1) and "Deterministic Minami Perturbation" (3.2). Context: the randomized "provably convergent variant of QR iteration for general matrices, a long standing open problem", was recently solved | SIM §1, §3.1, pp.21–22 | 2026-11-25 | |
| L-65F-010 | MSC:65Fxx | named problem | "Accuracy vs. precision in efficient diagonalization algorithms": Problem 3.3, backward-error diagonalization/Schur form in O(n³ log^c(n/δ)) with only O(log(n/δ)) bits | SIM §3.2, p.22 | 2026-11-25 | |
| L-65F-011 | MSC:65Fxx | named problem | "Revisiting MR3": "TCS-style analysis of MR3 which proves its correctness" (3.7); O(kn) bidiagonal SVD with the stated residual/orthogonality guarantees (3.8, "as yet unsuccessful") | SIM §3.4, p.25 | 2026-11-25 | |
| L-65F-012 | MSC:65Fxx | named problem | "Ritz values and approximate invariant subspaces" (3.4–3.6, local convergence theory for restarted Arnoldi); "Largest / rightmost eigenvalue" of nonnormal A (3.9) | SIM §3.3, §3.5, pp.23–26 | 2026-11-25 | |
| L-65F-013 | MSC:65Fxx | named problem | "When do greedy/randomized column selection algorithms work?" (4.1), "the CSSP bound" and "the RRQR bounds"; GECP bounds (4.2); "Does the QRCP algorithm typically used in practice satisfy..." (4.3); "submodularity of the nuclear Nyström error" (4.6); volume sampling vs optimal subset selection (4.2 section) | SIM §4, pp.27–34 | 2026-11-25 | |
| L-65F-014 | MSC:65Fxx | named problem | "Block-column subset selection for rank-structured matrices": "For what classes of linear PDEs (e.g., hyperbolic, elliptic, parabolic) does..." (4.5) | SIM §4.1.4, p.31 | 2026-11-25 | |
| L-65F-015 | MSC:65Fxx | named problem | "Sketch-and-solve" (5.1) and "Randomized SVD" (5.2) under an "oblivious subspace injection" (OSI): prove or disprove the (1+O(ε)) guarantee; ℓp-regression analogue (5.3) | SIM §5.1, pp.35–37 | 2026-11-25 | |
| L-65F-016 | MSC:65Fxx | named problem | "Nelson–Nguyen conjecture: Subspace embedding properties of sparse random matrices" (5.4), stated as "painfully close to resolving it"; best bounds in [Coh16], [CDD25a], [CDD25b] | SIM §5.2, p.37 | 2026-11-25 | |
| L-65F-017 | MSC:65Fxx | named problem | "Rerandomized subsampled trigonometric transforms" (5.6): is the rerandomized SRHT with k=O(r/ε²) an OSE? | SIM §5.3, p.38 | 2026-11-25 | |
| L-65F-018 | MSC:65Fxx | named problem | "Optimal bounds for Tensor Train decomposition" (6.1): poly-time (m−1)-approximation for tree tensor networks; "Matrix sign function" polynomial approximation error (6.3–6.5); Hamiltonian eigenvalue systems (6.2) | SIM §6, pp.39–43 | 2026-11-25 | |
| L-65F-019 | MSC:65Fxx | citation | [BGVKS23] (randomized pseudospectral shattering / diagonalization in nearly matrix-multiplication time); [BGVS22]; [ABB+18] (bit-precision baselines for 3.1–3.3) | SIM §3.1–3.2 | 2026-11-25 | |
| L-65F-020 | MSC:65Fxx | citation | [Coh16], [CDD25a], [CDD25b] (current best sparse-OSE bounds); [NN13], [KN14], [BDN15] (SASO/OSE analysis); [CW13], [MM13] (CountSketch) | SIM §5.2; RLA App. A.2 | 2026-11-25 | |
| L-65F-021 | MSC:65Fxx | citation | [DS25] (averaged condition numbers; Schatten p-norm estimation link); [LS13a]; [MNS+18] | SIM §2.4 | 2026-11-25 | |
| L-65F-022 | MSC:65Fxx | citation | Paige [Pai76, Pai80]; Greenbaum [Gre89]; Knizhnerman [Kni96]; Musco, Musco, Sidford [MMA18] (finite-precision Lanczos/CG baselines) | SIM §2.6 | 2026-11-25 | |
| L-65F-023 | MSC:65Fxx | term | Field vocabulary: "matrix computations", "RandNLA", "sketching operator", "oblivious subspace embedding (OSE)", "oblivious subspace injection (OSI)", "SASO" (short-axis sparse sketching operator), "SRFT"/"SRHT", "CountSketch", "sketch-and-solve", "sketch-and-precondition", "leverage scores", "column subset selection (CSSP)", "RRQR", "QRCP", "GECP", "Nyström", "backward error", "unit roundoff", "bit complexity" | SIM §§4–5; RLA §§2, 6; MXP §2 | 2026-11-25 | |
| L-65F-024 | MSC:65Fxx | term | Mixed precision vocabulary: "mixed-precision iterative refinement", "GMRES-IR", "low-precision error correction solver", "decoupling memory precision from arithmetic precision", "format decoupling", "probabilistic rounding error analysis" (bounds with √n in place of n), "block fused multiply–add", "FP16", "BFloat16", "Tensor Cores" | MXP §§2–5, pp.3–22 | 2026-11-25 | |
| L-65F-025 | MSC:65Fxx | named problem | Precision vs dimension: "an error bound with a constant nu ... provides no information if nu > 1, such as when n = 10^4 and u is the unit roundoff for half precision". Probabilistic bounds [Higham & Mary 2019] are only a partial answer. Search for sharp low-precision bounds that gate adoption | MXP §3.1, p.5–6 | 2026-11-25 | |
| L-65F-026 | MSC:65Fxx | named problem | RLA conjecture: the rank requirement of a "valid preconditioner" "holds with exponentially-high probability for suitable SASOs ... and for SRFTs" (sketch-and-precondition least squares) | RLA §3 (around text line 2845 of pdftotext output; section on preconditioner validity) | 2026-11-25 | |
| L-65F-027 | MSC:65Fxx | named problem | RLA open items: analysis of Kronecker/tensor-structured sketching operators "for the case when L > 2 open for future work"; "We do not know how seriously the poor conditioning affects ALS approaches to CP decomposition" | RLA §7 (tensor computations), Remark 7.3.1 | 2026-11-25 | |
| L-65F-028 | MSC:65Fxx | named problem | Mixed precision for sparse eigenproblems: "Little work appears to have been done on exploiting mixed-precision arithmetic in algorithms for sparse eigenvalue problems" (ESSEX-II) | MXP §4.6, p.21 | 2026-11-25 | |
| L-65F-029 | MSC:65Fxx | category | (algebraic multigrid on SDD / diagonally dominant PDE matrices, near-linear-time convergence guarantee) | SIM §2.1–2.2 | 2026-11-25 | |
| L-65F-030 | MSC:65Fxx | category | (CG / Lanczos / GMRES in finite precision, convergence and required bits of precision) | SIM §2.5–2.6; MXP §3.4 | 2026-11-25 | |
| L-65F-031 | MSC:65Fxx | category | (mixed-precision iterative refinement and low-precision factorizations, error/convergence bounds that let FP16/BF16 hardware be used) | MXP §§3–5 | 2026-11-25 | |
| L-65F-032 | MSC:65Fxx | category | (sparse / structured sketching operators, OSE/OSI embedding dimension and sparsity) | SIM §5; RLA §2, App. A | 2026-11-25 | |
| L-65F-033 | MSC:65Fxx | category | (sketch-and-solve / randomized SVD, (1+ε) quasi-optimality guarantees) | SIM §5.1 | 2026-11-25 | |
| L-65F-034 | MSC:65Fxx | category | (nonsymmetric eigensolvers / QR iteration / diagonalization, provable convergence at low bit precision; deterministic variants) | SIM §3.1–3.2 | 2026-11-25 | |
| L-65F-035 | MSC:65Fxx | category | (tridiagonal eigen / bidiagonal SVD algorithms such as MR3, provable correctness and O(kn) cost) | SIM §3.4 | 2026-11-25 | |
| L-65F-036 | MSC:65Fxx | category | (column subset selection / pivoted QR / GECP, quasi-optimal low-rank bounds) | SIM §4 | 2026-11-25 | |
| L-65F-037 | MSC:65Fxx | category | (tensor network / tensor-train approximation, approximation-ratio guarantees) | SIM §6.1; RLA §7 | 2026-11-25 | |
| L-65F-038 | MSC:65Fxx | adopter | "certain RandNLA methods" incorporated into "MATLAB, the NAG Library, NVIDIA's cuSOLVER, and SciKit-Learn"; SciKit-Learn's pca "defaults to a randomized algorithm" | RLA Preface; §4 (around SciKit-Learn pca remark) | 2026-11-25 | |
| L-65F-039 | MSC:65Fxx | adopter | BLAS/LAPACK/ScaLAPACK maintainers via the "BALLISTIC" project, introducing RandBLAS / RandLAPACK. RandBLAS is described as a "contract between algorithm developers and hardware developers". A guarantee could decide which sketch is standardised | DM §6; RLA Preface | 2026-11-25 | |
| L-65F-040 | MSC:65Fxx | adopter | GPU / dense-library builders: MAGMA (batch HGEMM on Tensor Cores), cuBLAS, PLASMA, SLATE. Mixed-precision IR "remains the first-choice algorithm" for dense solvers | MXP §3.1.3, §5; RLA §1 | 2026-11-25 | |
| L-65F-041 | MSC:65Fxx | adopter | PDE simulation codes using iterative solvers: "Iterative linear solvers are the most widely used numerical tools in solution of large-scale simulation problems such as ... fluid flow". Multigrid users (hypre-type AMG; Falgout and Yang are among the authors) | SIM §1; MXP §4.5 | 2026-11-25 | |
| L-65F-042 | MSC:65Fxx | adopter | ML users of second-order optimization, kernel ridge regression, Gaussian processes, and Nyström (DM §§4–5). A RandNLA guarantee would change solver choice there | DM §§4–5 | 2026-11-25 | |
| L-65F-043 | MSC:65Fxx | scale | HPL-AI mixed-precision benchmark ("based on GMRES-IR"), https://icl.bitbucket.io/hpl-ai/. Possible source of the speed-up factor for the low-precision vs FP64 solve | MXP §3.4, note 2 | 2026-11-25 | |
| L-65F-044 | MSC:65Fxx | scale | US Exascale Computing Project (17-SC-20-SC) funded the mixed-precision effort. Possible spend/scale figure for DOE linear solver use | MXP Funding statement | 2026-11-25 | |
| L-65F-045 | MSC:65Fxx | scale | Blendenpik claim: "beats LAPACK's direct dense least-squares solver by a large margin on essentially any dense tall matrix". Source for the fractional-improvement factor | DM §6 quoting Avron–Maymounkov–Toledo 2010 [9] | 2026-11-25 | |
| L-65F-046 | MSC:65Fxx | people | Simons Institute program "Complexity and Linear Algebra" (Fall 2025); working-group leads Embree, Liesen, Meyer, Nakatsukasa, Solomonik; editors Kyng, Liesen, Solomonik, Srivastava; organizer Kressner | SIM title page | 2026-11-25 | |
| L-65F-047 | MSC:65Fxx | people | Demmel, Mahoney, Murray (RandLAPACK/BALLISTIC); Dongarra, Higham, Carson, Anzt (mixed precision); Dereziński (RandNLA for ML) | RLA, MXP, DM author lists | 2026-11-25 | |
| L-65F-048 | MSC:65Fxx | source | SuiteSparse matrix collection [DH11], cited as lacking "a pipeline that defines parametrized discretizations". Use it to ground benchmark-class statements | SIM §2.1, p.5 | 2026-11-25 | |
| L-65F-049 | MSC:65Fxx | source | Higham & Mary, "Mixed precision algorithms in numerical linear algebra", Acta Numerica 2022 (found via search, not read). Probably the fullest list of open mixed-precision analysis questions | search result, cambridge.org / eprints.maths.manchester.ac.uk/2841 | 2026-11-25 | |

## Documents read

| URL | Title | Sections | Text |
|---|---|---|---|
| https://arxiv.org/pdf/2602.05394v2 | Linear Systems and Eigenvalue Problems: Open Questions from a Simons Workshop (2026) | Abstract, contents, §1, and the statement of every numbered problem with nearby context (§§2–6) | Full text (pdftotext) |
| https://arxiv.org/pdf/2302.11474 | Randomized Numerical Linear Algebra: A Perspective on the Field With an Eye to Software (RandLAPACK design monograph, 2023) | Preface, authors, keyword scan for open/conjecture/adopter passages, Remark 7.3.1, App. A.2 | Full text (pdftotext); targeted reading only |
| https://arxiv.org/pdf/2406.11151 | Recent and Upcoming Developments in RandNLA for Machine Learning (2024) | Abstract, keyword scan, §6 "Putting Randomness into Next-generation Software" | Full text (pdftotext); targeted reading only |
| https://netlib.org/utk/people/JackDongarra/PAPERS/survey-mixed-ijsa-2021.pdf | A survey of numerical linear algebra methods utilizing mixed-precision arithmetic (IJHPCA 2021) | Abstract, §3.1 error-bound passage, §3.4 (HPL-AI), §4.5–4.6, §5 outlook, funding | Full text (pdftotext) |

## Documents found but not read

- Martinsson & Tropp, "Randomized Numerical Linear Algebra: Foundations & Algorithms", Acta Numerica 2020, https://arxiv.org/pdf/2002.01387
- Higham & Mary, "Mixed precision algorithms in numerical linear algebra", Acta Numerica 2022, https://eprints.maths.manchester.ac.uk/2841/ (see L-65F-049)
- Abdelfattah et al. 2020 arXiv landscape report (precursor to MXP), https://arxiv.org/abs/2007.06674v1
- par.nsf.gov item from the RandNLA search (unidentified), https://par.nsf.gov/servlets/purl/10582035

## Not reached

- A practitioner source outside academic co-authorship, such as LAPACK/cuSOLVER/MKL release notes, an NVIDIA or AMD engineering blog on FP64 emulation or low-precision solvers, or a DOE/ECP report. RLA and MXP are written by library builders, but they are still academic papers. No scale figures were obtained; only places to look for them (L-65F-043 to 045).
- Higham & Mary 2022 (open problems in mixed-precision analysis) and Martinsson & Tropp 2020.
- The reference lists of SIM, which would give the primary sources for each Problem (R8: the statement must be retrieved from the paper that states it).
- Sparse direct solvers, structured (H-matrix) solvers, and matrix functions beyond the sign function. Not covered by any document read.
- Checking which SIM problems (if any) were closed after April 2026.

## Yield signal

This node is not empty. SIM alone gives about 40 numbered open problems, stated in mathematical form by the field. Most are proper well-defined statements: complexity bounds, prove-or-disprove embedding conjectures, required bits of precision. In the documents read, they fall into about 9 distinct candidate (object, property) categories (L-65F-029 to 037). The T1 case is weaker and uneven. Some problems plausibly change what gets built: AMG guarantees for SDD/PDE classes, sketch-and-solve/OSE parameter conjectures that would set default sketch sizes in RandBLAS/RandLAPACK, and bits-of-precision bounds for CG/IR that gate the use of FP16/BF16 hardware (boundary B1). Other problems are explicitly framed as TCS-style analyses of methods practice already trusts: MR3 correctness, the Forsythe conjecture, QRCP bounds. These likely fail T1, because practice already relies on the methods. The sources give no quantified scale for any of these. Expect a moderate yield of in-scope statements, concentrated in randomized sketching and mixed precision.

## Run stats

- Start: 14:08:11
- End: 14:14:44 (about 6.5 minutes; about 23 tool calls)
- Web searches: 2
- Fetches: 4 PDF downloads via curl (no WebFetch calls)
- Failed/blocked fetches: 0. One shell-quoting error in a download loop was retried successfully; it was not a site block.
