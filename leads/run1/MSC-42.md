# Leads: MSC-42 (Harmonic analysis on Euclidean spaces)

Retrieved 2026-11-25. All leads are from documents downloaded and read in their own text unless marked.

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-42-001 | 42Axx | term | "sparse FFT" / "sublinear Sparse FFT"; guarantee "l2/l2 sparse recovery" (||x-x'||_2 <= C min_k-sparse y ||x-y||_2); "Fourier sparsity" | arXiv 1604.00845 (Kapralov 2016), Sec 1 and Fig 1 | 2026-11-25 | |
| L-42-002 | 42Axx | named problem | near-formal: "Design an O(k log n)-time algorithm for general signals. Alternatively, prove that no such algorithm exists, under 'reasonable' assumptions" (sparse FFT; class = general signals, measure = l2/l2 guarantee). Status needs checking (source 2012). | arXiv 1201.2501 (Hassanieh, Indyk, Katabi, Price 2012), Sec 8 "Open questions" | 2026-11-25 | |
| L-42-003 | 42Axx | named problem | near-formal: "Reduce the sample complexity of the algorithms" of sparse FFT; footnote 10: running time = sample complexity times ~log n is "a natural barrier"; lower bound Omega(k log(n/k)/log log n). Status needs checking (2012). | arXiv 1201.2501, Sec 8 and footnote 10 | 2026-11-25 | |
| L-42-004 | 42Axx | named problem | "finding a faster algorithm for DFT [than O(N log N)] is a major open problem in theoretical computer science" (FFT complexity) | arXiv 1604.00845, Sec 1 (2016; status needs checking) | 2026-11-25 | |
| L-42-005 | 42Axx | citation | Kapralov: O_d(k log N log log N) samples, time O_d(k log^{d+3} N), any constant dimension, within log log N of Omega(k log(N/k)) lower bound [DIPW10] | arXiv 1604.00845 (Kapralov 2016), abstract and Sec 1 | 2026-11-25 | |
| L-42-006 | 42Axx | citation | Hassanieh, Indyk, Katabi, Price "Nearly Optimal Sparse Fourier Transform" (STOC 2012): O(k log n log(n/k)) time general algorithm | arXiv 1201.2501, Sec 1 and 8 | 2026-11-25 | |
| L-42-007 | 42Axx | citation | [DIPW10] Do Ba, Indyk, Price, Woodruff, lower bound Omega(k log(N/k)) for sparse recovery samples (as cited in Fig 1; to fetch) | arXiv 1604.00845 Fig 1 (citation only) | 2026-11-25 | |
| L-42-008 | 42Axx | citation | [IK14] Indyk-Kapralov, sample-optimal Fourier sampling in any constant dimension (O(k log N) samples, time N polylog N) | arXiv 1604.00845 Fig 1 (citation only) | 2026-11-25 | |
| L-42-009 | 42Axx | category | (NUFFT, rigorous error and efficiency of type 3 for clustered data): "a butterfly-type algorithm which hierarchically exploits (3.24) could be designed; we leave this for future work"; type 3 can be "arbitrarily inefficient" for badly centred input | arXiv 1808.06736 (Barnett, Magland, af Klinteberg 2019), Remarks 4-5, Sec 3 | 2026-11-25 | |
| L-42-010 | 42Axx | term | "NUFFT", "type 1, 2, 3", "spreading, FFT, deconvolution", "exponential of semicircle (ES) kernel", "aliasing error", "prolate spheroidal wavefunction (PSWF) kernel", "upsampling factor", "requested relative tolerance" | arXiv 1808.06736 Sec 1-4; finufft.readthedocs.io (v2.6.0-rc1) | 2026-11-25 | |
| L-42-011 | 42Axx | category | (NUFFT kernels, proven error versus empirical error): paper "explained the gap between [rigorous] estimates and empirical relative errors"; kernel Fourier transform has "no known analytic formula" so quadrature is used; rigorous rate "arbitrarily close to that of the best known" | arXiv 1808.06736 Sec 4 and 7 (2019) | 2026-11-25 | |
| L-42-012 | 42Axx | category | (inverse NUFFT / off-grid k-space fit, conditioning): "you may need to invert the NUFFT, which actually means solving a large linear system... Poor coverage by the nonuniform point set will cause ill-conditioning and a heavy reliance on regularization" | finufft.readthedocs.io index, "Do I even need a NUFFT?" (current docs) | 2026-11-25 | |
| L-42-013 | 42Axx | scale | NUFFT throughput: "10^6 to 10^8 points per second on a CPU, up to 10^9 on a GPU"; applications named: cryo-EM, CT, MRI, SAR, coherent diffraction, VLBI, Ewald methods, finance | finufft.readthedocs.io index; arXiv 1808.06736 Sec 1 | 2026-11-25 | |
| L-42-014 | 42Axx | adopter | FINUFFT / cuFINUFFT (Flatiron Institute CCM; cuFINUFFT now with NVIDIA link); competitors NFFT3, gpuNUFFT, MIRT: users in imaging (MRI, cryo-EM) would change library on accuracy and speed | finufft.readthedocs.io index; arXiv 1808.06736 Sec 6-7 | 2026-11-25 | |
| L-42-015 | 42Axx | adopter | FFTW (Frigo and Johnson): adaptive DFT library used as backend by FINUFFT; DCT/DST and real-input DFT codelets | arXiv 1808.06736 Sec 1; Proc. IEEE 93(2) 2005 (fftw.org/fftw-paper-ieee.pdf), Sec on trig transforms | 2026-11-25 | |
| L-42-016 | 42Axx | named problem | near-formal: FFTW authors' own open problems, "we do not know how to express twiddle factors properly"; "smallest collection of simple algorithmic fragments whose composition spans the optimal algorithm on as many computer architectures as possible" (target for FFTW "version 2 pi"). Status needs checking (2005). | FFTW paper (Frigo, Johnson, Proc. IEEE 2005), Sec "Conclusions"/SIMD section, p.14 | 2026-11-25 | |
| L-42-017 | 42Axx | named problem | near-formal: accuracy of fast DCT/DST: type-I DCT/DST "we could not find any accurate algorithm to re-express the transform in terms of an equal-length real-input DFT"; embedding in length-2n DFT used instead; error growth O(sqrt(log n)) matches Cooley-Tukey; "We have not performed a detailed error analysis" (2005, status needs checking) | FFTW paper, trigonometric-transform section; cites Schatzman [59] on DFT accuracy | 2026-11-25 | |
| L-42-018 | 42Axx | citation | Schatzman, "Accuracy of the discrete Fourier transform and the fast Fourier transform" (SIAM J. Sci. Comput.), cited for O(sqrt(log n)) FFT error | FFTW paper ref [59] (citation only) | 2026-11-25 | |
| L-42-019 | 42Cxx | source | "Phasebook: A Survey of Selected Open Problems in Phase Retrieval" from PRiMA workshop (Lorentz Center, Leiden, 5-9 Aug 2024); sections 3-8 each a "Problem:" with numbered Questions; read Sec 1, 3.1, 8 | arXiv 2505.15351 (2025) | 2026-11-25 | |
| L-42-020 | 42Cxx | named problem | near-formal: "complexity measures" for phase retrieval from measurements alone, e.g. overdetermination ratio Omega = |S_f - S_f| / (2|S_f|) (>= 2^{D-1}) and radius-of-gyration B; Questions 3.1 incl. pixel-wise confidence intervals and impact on convergence rate | arXiv 2505.15351 Sec 3 (2025) | 2026-11-25 | |
| L-42-021 | 42Cxx | named problem | "Question 8.1": how many zero coefficients F[w o S_xi w]_x are allowed in Wigner Distribution Deconvolution (WDD) so that f is uniquely recovered? Discrete WDD recovers in O(n delta log n) operations if no zeros; symmetric windows have zeros | arXiv 2505.15351 Sec 8.1 (2025) | 2026-11-25 | |
| L-42-022 | 42Cxx | named problem | "Question 8.6/8.7": which windows w in L2(R) and which sampling sets Omega (lattices, spiral-like) allow recovery up to global phase from sampled STFT magnitude |V_w f|^2 on Omega | arXiv 2505.15351 Sec 8.3 (2025) | 2026-11-25 | |
| L-42-023 | 42Cxx | named problem | "Question 8.8": is there a dense set of functions (other than Gaussian-related) recoverable up to global phase from Gabor magnitudes on aZ x bZ; first or second category? (cites [3]; not recoverable on lattices for all f in L2: [7],[46]) | arXiv 2505.15351 Sec 8.3 (2025) | 2026-11-25 | |
| L-42-024 | 42Cxx | named problem | "(4d-4)-Conjecture" for complex phase retrieval frames: N >= 4d-4 generic injective (Conca et al.); necessity fails (Vinzant frame with 11 = 4d-5 elements in C^4). Status needs checking (2019/2020). | arXiv 1901.07911 (Grohs, Koppensteiner, Rathmair 2019/2020), Sec 2, Thm 2.5 | 2026-11-25 | |
| L-42-025 | 42Cxx | named problem | "Conjecture 1" Hermite-function ambiguity: (i) Hermite functions have only trivial ambiguity partners (Bueckner); (ii) f = P(x)e^{-x^2/2}, P entire of order < 1 (Jaming). Status needs checking (2019/2020). | arXiv 1901.07911 Sec 4, Conjecture 1 | 2026-11-25 | |
| L-42-026 | 42Cxx | citation | Grohs, Koppensteiner, Rathmair "Phase retrieval: uniqueness and stability" (SIAM Review): sigma-strong complement property necessary for stability; stability in finite dimensions always; infinite-dimensional Banach frames cannot be stable | arXiv 1901.07911 Sec 2 | 2026-11-25 | |
| L-42-027 | 42Cxx | citation | Bandeira, Cahill, Mixon, Nelson conjecture (4d-4) and complex strong complement property; proved by Conca et al. and [5] | arXiv 1901.07911 Sec 2 (citation only) | 2026-11-25 | |
| L-42-028 | 42Cxx | scale | ptychography / coherent diffraction imaging (CDI), X-ray crystallography, electron microscopy, 4D STEM (event-driven acquisition): PRiMA survey says "a considerable gap remains between the theoretical understanding of the phase retrieval methods and their practical implementation"; find dose / acquisition-time figures in Sec 7 (not read) | arXiv 2505.15351 Sec 1.1, Sec 7 heading | 2026-11-25 | |
| L-42-029 | 42Cxx | adopter | CDI and ptychography practitioners (PRiMA participants include synchrotron / microscopy authors) would change reconstruction algorithm and scan pattern if WDD / sampling-set guarantees existed | arXiv 2505.15351 Sec 3, 8 (authors lists) | 2026-11-25 | |
| L-42-030 | 42Cxx | adopter | sparse-FFT use cases named: MRI scan time ("time the patient spends in the MRI machine"), CT, spectrum sensing, wireless (OFDM) | arXiv 1604.00845 Sec 1; arXiv 1201.2501 refs [HT01],[LVS11] | 2026-11-25 | |
| L-42-031 | 42Bxx | named problem | "Kakeya set conjecture" in R^n, n >= 4 still open; proved in R^2 (Davies) and R^3 (Wang-Zahl 2025). Prestige-type, likely excluded (spec section 4); recorded for the exclusion log. | arXiv 2502.17655 (Wang, Zahl 2025), Sec 1 | 2026-11-25 | |
| L-42-032 | 42Bxx | named problem | "Kakeya maximal function conjecture" (Inequality (1.1) with K = 3) open in R^3 and above; Cordoba in R^2 | arXiv 2502.17655 Sec 1 (2025) | 2026-11-25 | |
| L-42-033 | 42Bxx | named problem | "Tube Doubling Conjecture" (Conjecture 1.11), closed in R^3 by Wang-Zahl (closed 2025); open for n >= 4; linked to Fefferman's ball multiplier unboundedness on L^p, p != 2, and "Keleti's Line Segment Extension Conjecture" | arXiv 2502.17655 Sec 1.? around Conj 1.11 and Thm 1.12 | 2026-11-25 | |
| L-42-034 | 42Bxx | citation | Bennett-Carbery-Tao, "multilinear restriction and Kakeya conjectures"; Guth, "restriction estimate using polynomial partitioning" I and II; Katz-Zahl on Besicovitch sets in R^3 (references, to fetch for restriction-conjecture status) | arXiv 2502.17655 reference list [1],[11],[12],[20] | 2026-11-25 | |
| L-42-035 | 42Bxx | people | Hong Wang, Joshua Zahl (Kakeya); Larry Guth (polynomial partitioning, restriction) | arXiv 2502.17655 | 2026-11-25 | |
| L-42-036 | 42Axx | people | Alex Barnett (FINUFFT, Flatiron CCM); Matteo Frigo and Steven G. Johnson (FFTW); Piotr Indyk, Michael Kapralov, Eric Price (sparse FFT) | sources above | 2026-11-25 | |
| L-42-037 | 42Cxx | people | Mark Iwen, Felix Krahmer, Matthias Wellershoff, Oleh Melnyk (WDD and sampled-STFT questions); Philipp Grohs, Martin Rathmair | arXiv 2505.15351 Sec 8; arXiv 1901.07911 | 2026-11-25 | |
| L-42-038 | 42Axx | source | arXiv 2205.00658 "Sparse Fourier Transform over Lattices" (Fourier-sparse signals in any dimension); only title and opening lines read; mine for open questions | arXiv 2205.00658 first page [mostly unread] | 2026-11-25 | |
| L-42-039 | 42Axx | source | [snippet] arXiv 2005.06156 super-resolution and robust sparse continuous Fourier transform; arXiv 1909.11123 "(Nearly) sample-optimal sparse Fourier transform in any dimension; RIPless and filterless" | web search result titles only, [snippet] | 2026-11-25 | |
| L-42-040 | 42Cxx | citation | [snippet] Alaifari-Wellershoff, L2-stability for Gabor phase retrieval (arXiv 2108.06154); Alaifari-Bartolucci-Steinerberger-Wellershoff, uniqueness from samples versus stability (arXiv 2205.07013) | web search snippet [snippet] | 2026-11-25 | |

Row count: 40 (term 2, named problem 14, source 3, people 3, citation 9, category 3, adopter 4, scale 2).

## 2. Coverage by child area

| child | documents read bearing on it | leads | status |
|---|---|---|---|
| 42Axx Harmonic analysis in one variable (FFT, NUFFT, sparse FFT, trig transforms) | 1201.2501, 1604.00845, 1808.06736, FINUFFT docs, FFTW paper | 21 | covered |
| 42Bxx Harmonic analysis in several variables (Kakeya, restriction, multipliers) | 2502.17655 (intro and statements only) | 5 | touched |
| 42Cxx Nontrigonometric harmonic analysis (frames, STFT/Gabor, phase retrieval; wavelets) | 2505.15351, 1901.07911; wavelets (42C40) not reached | 14 | touched |

(Row counts by scope: 42Axx 21, 42Bxx 5, 42Cxx 14; total 40.)

## 3. Documents read

Own text (8):
1. https://arxiv.org/abs/2505.15351, Phasebook survey of open problems in phase retrieval, 2025: Sec 1, 3.1, 8 (all of 8.1-8.3 questions).
2. https://arxiv.org/abs/1201.2501, Nearly Optimal Sparse Fourier Transform, 2012: intro, Sec 8 open questions, footnote 10, references.
3. https://arxiv.org/abs/1604.00845, Kapralov, Sparse FFT in any constant dimension, 2016: Sec 1, Fig 1.
4. https://arxiv.org/abs/1808.06736, FINUFFT paper, 2019: Sec 1, 3 (Remarks 4-5), 4, 7 (conclusion).
5. https://finufft.readthedocs.io/en/latest/index.html, FINUFFT documentation (v2.6.0-rc1), current: front page.
6. https://www.fftw.org/fftw-paper-ieee.pdf, Design and Implementation of FFTW3, 2005: trig-transform and conclusions sections (partial).
7. https://arxiv.org/abs/1901.07911, Phase retrieval: uniqueness and stability, 2019/2020: Sec 2 and ambiguity section (grep-located passages).
8. https://arxiv.org/abs/2502.17655, Wang-Zahl, Kakeya set conjecture in three dimensions, 2025: Sec 1 only.

Summary only: none. Snippet only: web search results (L-42-039, 040).

Found but not read: arXiv 2205.00658 (downloaded, not read past first page), 2005.06156, 1909.11123, 1403.5804, 2209.11127, 2109.02494, 2108.06154, 2205.07013, 1303.1209.

## 4. Not reached

42C40 wavelets and their practical standards (JPEG 2000, compression), Gabor frame theory proper (Balian-Low, frame bounds), 42B restriction, Bochner-Riesz, multiplier problems and any practitioner use, singular integral / Calderon-Zygmund computations (42B20), Fourier multipliers; GPU FFT vendor docs (cuFFT, MKL) and FFT error-analysis literature; MRI/NUFFT benchmark reports; Phasebook Sec 4-7 (modeling, generative priors, structured random measurements, 4D STEM); problem lists for the Fourier uncertainty principles and Littlewood-type problems in 42A.

## 5. Yield signal

Moderate. The strongest candidate (object, property) categories are: (sparse FFT algorithms, optimal time/sample complexity or lower bound); (NUFFT type 3 for clustered points, algorithm with proven efficiency/accuracy); (fast DCT/DST, accuracy guarantee); (ptychographic phase retrieval via WDD or STFT sampling, uniqueness/stability conditions on window and sampling set); (phase retrieval, a computable complexity measure of difficulty, near-formal). Kakeya-type items (42B) look like prestige problems failing T1, and the phase-retrieval items risk failing checker part 3 where the obstacle is noise and model fidelity (Phasebook says a theory-practice gap exists). Confidence: medium-low for 42A and 42C, low for 42B, since I read one practitioner document set (FINUFFT, FFTW) and no 42B practitioner source; wavelets untouched.

## 6. Run stats

Start 15:42:58; end 15:44:54. Web searches: 2. Downloads: 11 attempted, 9 relevant, 4 wrong-ID papers discarded unread. Summarising fetches: 0. Failed or refused requests: 0 (4 downloads were irrelevant papers from guessed IDs). Documents read in own text: 8.
