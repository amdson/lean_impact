# Leads: MSC:65Fxx, Numerical linear algebra

Leads pass output (specs.md section 6, "Leads pass"). Leads are pointers only and are not statement entries (rule R8). Outcomes are blank for the search agent to fill. Where a lead was taken from a summarising fetch, the `from` field says so. Quotes in the source's words are from the fetched text as summarised by the fetch tool, so each quote should be checked against the primary text before any statement uses it (rule R3).

## 1. Lead records

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-65F-001 | MSC:65Fxx | term | "Randomized Numerical Linear Algebra" (RNLA); also "RandNLA" | Dereziński & Mahoney, "Recent and Upcoming Developments in Randomized Numerical Linear Algebra for Machine Learning", arXiv:2406.11151 (2024), Introduction; summarising fetch of arxiv.org/html/2406.11151v1 | 2026-11-25 | |
| L-65F-002 | MSC:65Fxx | term | "sketching" (RandBLAS as "sketching for randomized numerical linear algebra") | Murray, Demmel, Mahoney et al., "Randomized Numerical Linear Algebra: A Perspective on the Field With an Eye to Software", Berkeley EECS-2023-19 (2023), abstract; summarising fetch of www2.eecs.berkeley.edu/Pubs/TechRpts/2023/EECS-2023-19.html | 2026-11-25 | |
| L-65F-003 | MSC:65Fxx | term | "structure-aware" RNLA algorithms; "structure-preserving guarantees" (e.g. non-negativity) | Pritchard, Rao, Rebrova, Sankararaman et al., "Scientific Applications Leveraging Randomized Linear Algebra", arXiv:2506.16457 (2025), Section 3 (Conclusion); summarising fetch of arxiv.org/html/2506.16457v2 | 2026-11-25 | |
| L-65F-004 | MSC:65Fxx | term | "data movement costs" / "heterogeneous hardware" co-design of RNLA with "mixed-precision considerations" | Pritchard et al. 2025, Section 3, items 3-4 (summarising fetch) | 2026-11-25 | |
| L-65F-005 | MSC:65Fxx | term | "Randomized Block Krylov Iteration" (RBKI); "randomized interpolative decomposition" | Pritchard et al. 2025, Sections 2.5 and 2.6 (summarising fetch) | 2026-11-25 | |
| L-65F-006 | MSC:65Fxx | term | "trace estimation" (probing vectors) for lattice QCD | Pritchard et al. 2025, Section 2.9 (summarising fetch) | 2026-11-25 | |
| L-65F-007 | MSC:65Fxx | term | "Uncovered topics": "data-driven sketching, tensor decompositions, streaming, and probabilistic numerics" | Dereziński & Mahoney 2024, Section 7 "Concluding thoughts" (summarising fetch, offset 100000) | 2026-11-25 | |
| L-65F-008 | MSC:65Fxx | named problem | "how can we use the solution of one Ridge Regression problem with one choice of penalty parameter to inform" the solution for another penalty | Pritchard et al. 2025, Section 2.3 (GWAS I) (summarising fetch; quote is the fetch's wording of the source) | 2026-11-25 | |
| L-65F-009 | MSC:65Fxx | named problem | "adaptive selection of the number of random vectors" (cost O(nms); empirical sample counts about 10 to 100) | Pritchard et al. 2025, Section 2.4 (GWAS II) (summarising fetch) | 2026-11-25 | |
| L-65F-010 | MSC:65Fxx | named problem | "the lack of reliable and cheaply computable stopping criteria" for randomized Krylov methods; theory for functions with singularities such as the sign function is also lacking | Pritchard et al. 2025, Section 2.8 (Lattice QCD I) (summarising fetch) | 2026-11-25 | |
| L-65F-011 | MSC:65Fxx | named problem | "how to best quantify the trace estimation error in order to decide how many samples to use" | Pritchard et al. 2025, Section 2.9 (Lattice QCD II) (summarising fetch) | 2026-11-25 | |
| L-65F-012 | MSC:65Fxx | named problem | Effect of mixed precision on RNLA is "poorly understood" | Pritchard et al. 2025, Section 3, item 4 (summarising fetch) | 2026-11-25 | |
| L-65F-013 | MSC:65Fxx | named problem | "methods are needed to automatically identify exploitable structure and adapt randomization strategies accordingly"; structure-preserving guarantees for non-negativity | Pritchard et al. 2025, Section 3, items 1-2 (summarising fetch) | 2026-11-25 | |
| L-65F-014 | MSC:65Fxx | named problem | Handling Hessians with slowly decaying spectra; multi-fidelity models in data assimilation | Pritchard et al. 2025, Section 2.7 (summarising fetch) | 2026-11-25 | |
| L-65F-015 | MSC:65Fxx | named problem | Randomized interpolative decompositions and rank-adaptive versions for operator inference | Pritchard et al. 2025, Section 2.6 (summarising fetch) | 2026-11-25 | |
| L-65F-016 | MSC:65Fxx | named problem | SNP analysis: "a version of this method has yet to be implemented as part of high-performance linear algebraic software" (Randomized Block Krylov Iteration) | Pritchard et al. 2025, Section 2.5 (summarising fetch) | 2026-11-25 | |
| L-65F-017 | MSC:65Fxx | named problem | Adaptive sampling strategies "could potentially accelerate convergence" (computed tomography) | Pritchard et al. 2025, Section 2.1 (summarising fetch) | 2026-11-25 | |
| L-65F-018 | MSC:65Fxx | named problem | "Sketches that respect sparsity"; RNLA for hierarchical or sparse settings, extended to tensor data | Pritchard et al. 2025, Sections 2.3 and 2.2 (summarising fetch) | 2026-11-25 | |
| L-65F-019 | MSC:65Fxx | named problem | Whether "suitably defined RandBLAS and RandLAPACK" serve as standard libraries for RandNLA (framed as a proposal, not a problem) | Murray et al., EECS-2023-19, abstract (summarising fetch) | 2026-11-25 | |
| L-65F-020 | MSC:65Fxx | named problem | "Integration into core numerical libraries" of RandNLA, named as a new theoretical and practical challenge (seen in search-result snippet only, not in full text) | Dereziński & Mahoney 2024, abstract as shown in web search result (not fetched in full) | 2026-11-25 | |
| L-65F-021 | MSC:65Fxx | source | Murray et al. 2023 monograph, Sections 6 (statistical leverage scores) and 7 (tensor computations), which the authors say are "still maturing" | Murray et al., EECS-2023-19 (summarising fetch of section roadmap) | 2026-11-25 | |
| L-65F-022 | MSC:65Fxx | source | Dereziński & Mahoney 2024, Section 7 "Concluding thoughts" and its reference list | arXiv:2406.11151, Section 7 (summarising fetch, offset 100000) | 2026-11-25 | |
| L-65F-023 | MSC:65Fxx | source | Pritchard et al. 2025, reference list (applications report with per-application open problems in Section 2) | arXiv:2506.16457, Section 2 and bibliography (summarising fetch) | 2026-11-25 | |
| L-65F-024 | MSC:65Fxx | source | ECP report "Towards Use of Mixed Precision in ECP Math Libraries" (2020), covering Ginkgo, heFFTe, hypre, MAGMA, PETSc/TAO, SLATE, SuperLU, Trilinos, KokkosKernels | OSTI 1762902, https://www.osti.gov/biblio/1762902 (seen in search result; full text not readable, see Documents found but not read) | 2026-11-25 | |
| L-65F-025 | MSC:65Fxx | source | Higham et al., "Mixed precision algorithms in numerical linear algebra", Acta Numerica (2022) | Cambridge Core link from web search; PDF not readable (see Documents found but not read) | 2026-11-25 | |
| L-65F-026 | MSC:65Fxx | source | SLATE roadmap, "Roadmap for the Development of a Linear Algebra Library for Exascale Computing" (UTK), mixed-precision section | UTK / search-result table of contents only (not read) | 2026-11-25 | |
| L-65F-027 | MSC:65Fxx | source | RandLAPACK and RandBLAS GitHub issue tracker (candidate place to find open issues) | github.com/BallisticLA (URL only, from search result) | 2026-11-25 | |
| L-65F-028 | MSC:65Fxx | people | Derezinski, Mahoney (RNLA for ML review); Pritchard, Rao, Rebrova, Sankararaman et al. (applications report); Murray, Demmel, Mahoney, Erichson, Melnichenko, Malik, Grigori, Luszczek, Derezinski, Lopes, Liang, Luo, Dongarra (monograph) | the three sources above | 2026-11-25 | |
| L-65F-029 | MSC:65Fxx | people | BALLISTIC project (introducing RNLA into BLAS, LAPACK and ScaLAPACK) | Dereziński & Mahoney 2024, Section 6, citing [41] (summarising fetch) | 2026-11-25 | |
| L-65F-030 | MSC:65Fxx | citation | Blendenpik (Avron, Maymounkov, Toledo; cited as [9] in Dereziński & Mahoney 2024): "random-projection algorithms should be incorporated into future versions of LAPACK" | Dereziński & Mahoney 2024, Section 6 (summarising fetch) | 2026-11-25 | |
| L-65F-031 | MSC:65Fxx | citation | RandNLA libraries RandBLAS and RandLAPACK, cited as [138] | Dereziński & Mahoney 2024, Section 6 (summarising fetch) | 2026-11-25 | |
| L-65F-032 | MSC:65Fxx | citation | Mixed-precision survey by Abdelfattah, Anzt, Dongarra et al., 2021 (IJSA) | netlib.org/utk/people/JackDongarra/PAPERS/survey-mixed-ijsa-2021.pdf (search result only) | 2026-11-25 | |
| L-65F-033 | MSC:65Fxx | category | (randomized Krylov block methods, reliable stopping criteria) | Pritchard et al. 2025, Sections 2.5 and 2.8 | 2026-11-25 | |
| L-65F-034 | MSC:65Fxx | category | (randomized trace estimation, sample-count rule) | Pritchard et al. 2025, Section 2.9 | 2026-11-25 | |
| L-65F-035 | MSC:65Fxx | category | (ridge regression with varying penalty, sketching) | Pritchard et al. 2025, Section 2.3 | 2026-11-25 | |
| L-65F-036 | MSC:65Fxx | category | (randomized low-rank approximation, structure-preserving non-negativity) | Pritchard et al. 2025, Section 3 | 2026-11-25 | |
| L-65F-037 | MSC:65Fxx | category | (randomized solvers, floating-point / mixed-precision error behaviour) | Pritchard et al. 2025, Section 3 item 4 ("poorly understood") | 2026-11-25 | |
| L-65F-038 | MSC:65Fxx | adopter | MATLAB, the NAG Library and NVIDIA cuSOLVER have incorporated certain RandNLA methods | Murray et al., EECS-2023-19, abstract (summarising fetch) | 2026-11-25 | |
| L-65F-039 | MSC:65Fxx | adopter | Lattice QCD production frameworks Chroma, Grid and QUDA, which embed trace estimators | Pritchard et al. 2025, Section 2.9 (summarising fetch) | 2026-11-25 | |
| L-65F-040 | MSC:65Fxx | adopter | Genome-wide association studies (ridge regression, SNP analysis) and computed tomography users | Pritchard et al. 2025, Sections 2.1-2.5 (summarising fetch) | 2026-11-25 | |
| L-65F-041 | MSC:65Fxx | adopter | Library authors of LAPACK/ScaLAPACK, and RandLAPACK (BALLISTIC project), which the source says should absorb randomized methods | Dereziński & Mahoney 2024, Section 6 (summarising fetch) | 2026-11-25 | |
| L-65F-042 | MSC:65Fxx | scale | Matrix dimensions about 10^6 x 10^6 (imaging), 10^6 x 10^8 (genomics), 10^8 x 10^9 (dynamical systems) | Pritchard et al. 2025, Section 1, Table 1 (summarising fetch) | 2026-11-25 | |
| L-65F-043 | MSC:65Fxx | scale | GWAS: predictors roughly 10^5 to 10^8; individuals roughly 10^3 to 10^6; datasets with millions of individuals and SNPs | Pritchard et al. 2025, Sections 2.3 and 2.5 (summarising fetch) | 2026-11-25 | |
| L-65F-044 | MSC:65Fxx | scale | Lattice QCD system dimension 25,165,824 (N_t = 64, N_s = 32) | Pritchard et al. 2025, Section 2.8 (summarising fetch) | 2026-11-25 | |
| L-65F-045 | MSC:65Fxx | scale | Data assimilation state size in the billions; observation counts in the tens to hundreds of millions | Pritchard et al. 2025, Section 2.7 (summarising fetch) | 2026-11-25 | |
| L-65F-046 | MSC:65Fxx | scale | Randomized SVD gives a "thirty to fifty fold" speed-up for low-rank approximation in operator inference | Pritchard et al. 2025, Section 2.6 (summarising fetch) | 2026-11-25 | |
| L-65F-047 | MSC:65Fxx | scale | Imaging: 1024 x 1024 reconstruction gives 10^6 unknowns, with millions of measurements | Pritchard et al. 2025, Section 2.1 (summarising fetch) | 2026-11-25 | |

Lead counts by kind (47 rows, as in the table): term 7 (L-001 to L-007), named problem 13 (L-008 to L-020), source 7 (L-021 to L-027), people 2 (L-028, L-029), citation 3 (L-030 to L-032), category 5 (L-033 to L-037), adopter 4 (L-038 to L-041), scale 6 (L-042 to L-047). Total 47.

## 2. Documents read

1. arXiv:2406.11151, Dereziński & Mahoney, "Recent and Upcoming Developments in Randomized Numerical Linear Algebra for Machine Learning" (2024). URL: https://arxiv.org/html/2406.11151v1. Sections read: Introduction, Section 6, Section 7 (concluding thoughts, read in the second fetch from character offset 100000). Full text not returned in one call; read via a summarising fetch in two parts. The fetch covered roughly 140,000 characters in total. Type: academic review.
2. arXiv:2506.16457, Pritchard, Rao, Rebrova, Sankararaman et al., "Scientific Applications Leveraging Randomized Linear Algebra" (2025). URL: https://arxiv.org/html/2506.16457v2. Sections read: 1 (Table 1), 2.1 to 2.9, 3 (Conclusion). Read via a summarising fetch, not the primary text. Type: academic applications report (closest available to a practitioner source; it is written by researchers, not a library or agency).
3. Berkeley EECS-2023-19, Murray, Demmel, Mahoney et al., "Randomized Numerical Linear Algebra: A Perspective on the Field With an Eye to Software" (2023). URL: https://www2.eecs.berkeley.edu/Pubs/TechRpts/2023/EECS-2023-19.html. Read only the abstract page and section roadmap via a summarising fetch; the PDF body was not read. Type: academic survey with a software focus.
4. RandBLAS documentation, "Installation" page. URL: https://randblas.readthedocs.io/en/latest/installation/index.html. Read via a summarising fetch. This is the only practitioner source read in full-page form. It states the purpose and scope of RandBLAS and gives no roadmap. Type: library documentation.

Summary: 4 documents fetched successfully (3 academic, 1 library docs). All fetches were summarising fetches; none of the text was verified against primary text (rule R3 applies). Two further documents failed (see below). No document was read as primary text in this run.

## 3. Documents found but not read

- OSTI 1762902, "Towards Use of Mixed Precision in ECP Math Libraries" (ECP, 2020). https://www.osti.gov/servlets/purl/1762902/ : fetch returned only PDF binary. Also at https://www.osti.gov/biblio/1762902 (not attempted). Would be the main practitioner source for mixed-precision adoption across math libraries.
- Higham et al., "Mixed precision algorithms in numerical linear algebra", Acta Numerica (2022). Cambridge Core PDF: fetch returned only PDF binary (blocked as a compressed stream). Outline headings seen: "Adaptive precision algorithms", "Miscellany".
- "Roadmap for the Development of a Linear Algebra Library for Exascale Computing" (SLATE, UTK). Seen in search result table of contents only.
- Martinsson & Tropp, "Randomized Numerical Linear Algebra: Foundations & Algorithms", arXiv:2002.01387 (2020). Seen in search result only; not fetched.
- Dongarra et al., "Survey of mixed precision" (IJSA 2021). netlib.org/utk/people/JackDongarra/PAPERS/survey-mixed-ijsa-2021.pdf. Seen in search result only.
- Draft BLAS interface proposal supporting mixed precision (one overloaded gemm). Seen in search result only; no URL checked.
- RandLAPACK repository and GitHub issue tracker (github.com/BallisticLA). Seen in search result; not fetched.
- Berkeley monograph body text (PDF), full version. Not fetched.

## 4. Not reached

- Read the full text of Dereziński & Mahoney 2024 Section 6 and the reference list directly, rather than through summarising fetches, and checked the open-problems wording against primary text.
- Read the ECP mixed-precision report (OSTI 1762902) and the Higham Acta Numerica survey in readable form. These are the most likely practitioner sources for adopters and for stated gaps in mixed-precision theory. Would need a text-layer version or a different mirror.
- Read the SLATE roadmap mixed-precision section.
- Read the RandLAPACK and BALLISTIC project pages and the GitHub issue tracker for open issues phrased as problems.
- Read the Murray et al. monograph PDF body (Sections 6 and 7) for open questions on leverage scores and tensor computations.
- Mined the Pritchard et al. 2025 reference list for citing papers that state bounds.
- Ran the template queries (`<node name> open problems`, `<node name> survey <year>`, and the others) and the COLT or Dagstuhl open-problem lists. None were run in this pass; the budget went to reading.
- Checked the Dereziński & Mahoney 2024 Section 7 open-problem wording in its own text, because the fetch returned only the summary of that section.

## 5. Yield signal

Little here that fits the terms as stated. The field's own open problems are mostly phrased as algorithmic or methodological questions, such as how to choose a sample count, how to set a stopping criterion, or how to identify structure. Few are closed-form mathematical statements that a proof assistant could take as they stand. The clearest candidates are: a stopping-criterion question for randomized Krylov methods (L-010); the sample-count question for trace estimation with an error bound (L-011); and the "poorly understood" effect of mixed precision on randomized methods (L-012). Each of these would need a precise statement drawn from a primary source, and none has been seen in that form yet. The adopters named are real (MATLAB, NAG, cuSOLVER, Chroma, Grid, QUDA, the GWAS and lattice QCD communities), and the scale pointers are quantified in the sources (for example, a Table 1 of matrix sizes and the GWAS predictor counts), so T1 and value evidence could be sourced. Candidate categories seen: 5 (L-033 to L-037). This node looks partly open and partly thin: there are real practice-facing gaps, but the sources read here do not state them as theorems, and the most relevant practitioner sources (ECP mixed precision, the Acta Numerica survey) could not be read in this run. Treat the yield as unconfirmed.

## 6. Run stats

- Start time: 12:33:42
- End time: not recorded (run `date '+%H:%M:%S'` at the end of the run)
- Web searches: 3 (the initial two, plus one for RandLAPACK / RandBLAS open problems)
- Fetches: 7 (Dereziński & Mahoney part 1; ECP OSTI PDF; Dereziński & Mahoney part 2 from offset 100000; Pritchard et al.; Higham Cambridge PDF; Murray et al. Berkeley page; RandBLAS docs). Note: the Dereziński & Mahoney source was fetched in two parts, so it counts as two fetches.
- Fetches that failed or were blocked: 2 (OSTI 1762902 PDF and Higham Cambridge PDF returned binary PDF data, not readable text).
- Tool calls total: about 16 (including date, file reads of specs, directory creation, ToolSearch, and the write).
