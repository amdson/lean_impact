# Leads: MSC-60 (Probability theory and stochastic processes)

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-60-001 | 60J | named problem | near-formal: minimum number of first-order oracle queries to output a sample with TV <= eps, uniformly over twice-differentiable V with 0 < I <= Hess V <= kappa I, grad V(0)=0 ("a fundamental open question about the complexity of log-concave sampling"; few lower bounds exist) | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Preface p. xi | 2026-11-25 | |
| L-60-002 | 60J | named problem | polynomial dimension dependence of high-accuracy log-concave sampling "is currently open"; would follow from improving Theorem 11.4.4 lower bound | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Sec. 11.4 | 2026-11-25 | |
| L-60-003 | 60J | named problem | near-formal: conjecture that optimal Fisher-information complexity in high dimension is Theta(beta d_p K0 / eps^2), d_p the (unknown) optimal dimension complexity of high-accuracy log-concave sampling | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Sec. 11.4 | 2026-11-25 | |
| L-60-004 | 60J | named problem | KLS conjecture (Kannan-Lovasz-Simonovits): isotropic log-concave measures satisfy Poincare inequality with dimension-free C_PI <~ 1; best stated: C_PI <~ log d (Theorem 2.2.26) | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Ch. 2 | 2026-11-25 | |
| L-60-005 | 60J | citation | Klartag (2023) (C_PI <~ log d) and Klartag-Lehec (2022) on KLS; chain Guedon-Milman 2011, Eldan 2013, Lee-Vempala 2017, Chen 2021 | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Ch. 2 and Ch. 8 notes | 2026-11-25 | |
| L-60-006 | 60J | named problem | shifted ODE algorithm achieves O~(kappa d^(1/3)/eps^(2/3)) idealised, but "it is currently not known how to preserve the rate when fully discretized" | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Ch. 5 Bibliographical Notes | 2026-11-25 | |
| L-60-007 | 60J | category | (MCMC convergence diagnostics such as split R-hat and ESS, guaranteed detection of non-convergence): sources give numerical targets (R-hat < 1.01, ESS) from simulation, not guarantees; ESS can be drastically overestimated for multimodal targets | https://arxiv.org/pdf/1903.08008 Vehtari-Gelman-Simpson-Carpenter-Bürkner 2019/2021, Sec. 2 and App. A | 2026-11-25 | |
| L-60-008 | 60J | term | rank-normalized split-R-hat, folded R-hat, bulk-ESS, tail-ESS, localized ESS | https://arxiv.org/pdf/1903.08008 Vehtari-Gelman-Simpson-Carpenter-Bürkner 2019/2021; https://mc-stan.org/docs/reference-manual/analysis.html (current) | 2026-11-25 | |
| L-60-009 | 60J | citation | Vehtari et al., Rank-normalization, folding, and localization, Bayesian Analysis 16:667-718 (2021): the diagnostic now default in Stan | https://arxiv.org/pdf/1903.08008 Vehtari-Gelman-Simpson-Carpenter-Bürkner 2019/2021 | 2026-11-25 | |
| L-60-010 | 60J | adopter | Stan (CmdStan/reference manual) uses rank-normalized split-R-hat with threshold 1.01 and bulk/tail-ESS; would change diagnostics if a guaranteed diagnostic existed | https://mc-stan.org/docs/reference-manual/analysis.html, MCMC convergence section (current) | 2026-11-25 | |
| L-60-011 | 60J | scale | R-hat is "recommended as the primary convergence diagnostic in widely applied software" (Stan and others); source for usage scale | https://arxiv.org/pdf/1903.08008 Vehtari-Gelman-Simpson-Carpenter-Bürkner 2019/2021, Sec. 1 intro | 2026-11-25 | |
| L-60-012 | 60J | source | Chewi book: bibliographical notes of each chapter list HMC/NUTS (Hoffman-Gelman 2014), underdamped Langevin, proximal sampler, non-log-concave and diffusion-model sampling analyses | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Ch. 2,5,8,11,12 notes | 2026-11-25 | |
| L-60-013 | 60H | named problem | near-formal: refined iteration bounds for diffusion-model samplers O~(k(pi)/eps) (k = intrinsic dimension): "there is currently no proof of the refined rates" via martingale denoiser argument; fundamental questions on sampling complexity remain open | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Ch. 12 (end of section before Bibliographical Notes) | 2026-11-25 | |
| L-60-014 | 60H | citation | Li-Wei-Chen-Chi, Towards Faster Non-Asymptotic Convergence for Diffusion-Based Generative Models (arXiv 2306.09251, 2023): dimension dependence "remains sub-optimal"; Wasserstein guarantees; acceleration with score only | https://arxiv.org/pdf/2306.09251 Li-Wei-Chen-Chi 2023, Sec. 6 Discussion | 2026-11-25 | |
| L-60-015 | 60H | citation | Xun-Price (2026) lower bound Omega~(sqrt d) queries for diffusion sampling | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Ch. 12 | 2026-11-25 | |
| L-60-016 | 60H | citation | Chen et al. (2026b) high-accuracy O(k(pi) log^3(.)) via approximate rejection sampling; Gatmiry et al. (2026) Gaussian mixtures; Li et al. 2024b, Li-Yan 2025, Liang et al. 2025 for O~(sqrt d/eps) | Chewi, Log-Concave Sampling (book draft), https://chewisinho.github.io/main.pdf, 2026 (cites 2026 papers), Ch. 12 | 2026-11-25 | |
| L-60-017 | 60H | adopter | diffusion generative-model samplers (DDPM-type stochastic sampler, probability-flow ODE sampler): guarantees on iteration count would set the number of denoising steps users run | https://arxiv.org/pdf/2306.09251 Li-Wei-Chen-Chi 2023, Sec. 1 and 6 | 2026-11-25 | |
| L-60-018 | 60H | named problem | end-to-end performance guarantees combining score learning and sampling phase (stated as of "paramount interest") | https://arxiv.org/pdf/2306.09251 Li-Wei-Chen-Chi 2023, Sec. 6 | 2026-11-25 | |
| L-60-019 | 60H | named problem | characterise strong/weak convergence rates of numerical schemes for the Heston model in terms of model parameters (Jentzen open problems; source 2017, status needs checking) | Oberwolfach Report 9/2017 https://ems.press/content/serial-article-files/46671 (2017), Introduction by the Organisers | 2026-11-25 | |
| L-60-020 | 60H | named problem | optimal weak convergence rates for nonlinear SPDEs (e.g. nonlinear heat equation) (source 2017, status needs checking) | Oberwolfach Report 9/2017 https://ems.press/content/serial-article-files/46671 (2017), Introduction | 2026-11-25 | |
| L-60-021 | 60H | named problem | optimal strong convergence rates for temporal discretisations of the Cahn-Hilliard-Cook equation (Larsson) (source 2017, status needs checking) | Oberwolfach Report 9/2017 https://ems.press/content/serial-article-files/46671 (2017), Introduction | 2026-11-25 | |
| L-60-022 | 60H | named problem | McKean-Vlasov particle systems with singular kernels: convergence and blow-up (Talay) (source 2017, status needs checking) | Oberwolfach Report 9/2017 https://ems.press/content/serial-article-files/46671 (2017), Introduction | 2026-11-25 | |
| L-60-023 | 60H | term | "non-standard SDEs": coefficients without global Lipschitz or monotonicity conditions | Oberwolfach Report 9/2017 https://ems.press/content/serial-article-files/46671 (2017), Introduction | 2026-11-25 | |
| L-60-024 | 60H | citation | Gerencser-Jentzen-Salimova, SDEs with arbitrarily slow convergence rates for strong approximation in two space dimensions (arXiv 1702.03229, 2017): no method using finitely many Brownian observations beats any prescribed rate for some smooth bounded-coefficient SDEs, d>=2 | https://arxiv.org/pdf/1702.03229, Thm 1.1 and abstract | 2026-11-25 | |
| L-60-025 | 60H | citation | Jentzen-Muller-Gronbach-Yaroslavtseva, Commun. Math. Sci. 14(6), 1477-1500 (2016), the d>=4 case of arbitrarily slow strong convergence | https://arxiv.org/pdf/1702.03229, Sec. 1 | 2026-11-25 | |
| L-60-026 | 60H | source | Oberwolfach Report 9/2017 mini-workshop: Jentzen posed "a great number of open problems" (slides/papers by Jentzen to be mined) | Oberwolfach Report 9/2017 https://ems.press/content/serial-article-files/46671 (2017) | 2026-11-25 | |
| L-60-027 | 60C | named problem | Conjecture 2.1: self-avoiding walks sigma_n ~ A n^(gamma-1) kappa^n with gamma = 43/32 (d=2), 1 (d>=4; log correction d=4) | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 2.2 | 2026-11-25 | |
| L-60-028 | 60C | named problem | Question 2.2: does uniform n-step SAW on the hexagonal lattice converge to SLE_{8/3}? | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 2.2 | 2026-11-25 | |
| L-60-029 | 60C | named problem | Question 2.3: SAW growth rate limit mu(v) on supercritical percolation cluster of Z^2 exists a.s. and is constant? | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 2.3 | 2026-11-25 | |
| L-60-030 | 60C | citation | Duminil-Copin and Smirnov: connective constant of the hexagonal lattice (ref [8] in Grimmett); Hara-Slade (refs [19,20]) gamma = 1 for Z^d, d>=5 | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 2.2 | 2026-11-25 | |
| L-60-031 | 60K | named problem | Question 3.1 Ehrenfest wind-tree: for which p is the light ray unbounded with positive probability; "very little more is known rigorously" | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 3.2 | 2026-11-25 | |
| L-60-032 | 60D | named problem | Poisson mirrors (Questions 3.2-3.4) and Manhattan pinball (Question 3.5: can theta(q)=0 for all q>0): boundedness and diffusivity of light in random continuum scatterers | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 3.3-3.4 | 2026-11-25 | |
| L-60-033 | 60K | named problem | Conjecture 4.1 bunkbed conjecture (Kasteleyn c.1985); source 2022, status needs checking | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 4.1 | 2026-11-25 | |
| L-60-034 | 60K | named problem | Conjecture 4.2: uniform spanning forest is edge-negatively associated (source 2022, status needs checking) | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 4.2 | 2026-11-25 | |
| L-60-035 | 60K | named problem | identification of criticality for the randomly oriented square lattice (Section 5 of Grimmett; seen from introduction only) | https://arxiv.org/pdf/2205.07318 Grimmett 2022, Sec. 1 summary | 2026-11-25 | |
| L-60-036 | 60K | named problem | open question whether the Schrenk et al. rational expressions for critical exponents of correlated percolation as function of Hurst exponent H can be derived by scaling or field theory (2014, status needs checking) | https://arxiv.org/pdf/1404.5325 Araújo-Grassberger-Kahng-Schrenk-Ziff 2014, Sec. on correlated percolation | 2026-11-25 | |
| L-60-037 | 60K | citation | Araujo et al., Recent advances and open challenges in percolation (EPJ ST, arXiv 1404.5325, 2014) | https://arxiv.org/pdf/1404.5325 Araújo-Grassberger-Kahng-Schrenk-Ziff 2014 | 2026-11-25 | |
| L-60-038 | 60K | source | Grimmett, Selected problems in probability theory (2022): problem list with references | https://arxiv.org/pdf/2205.07318 Grimmett 2022 | 2026-11-25 | |
| L-60-039 | 60L | named problem | moment problem for signatures: whether the expected signature determines the law for e.g. Brownian motion stopped on exiting a domain "remains open"; also sufficient and necessary conditions akin to sharp Carleman (2016 notes, status needs checking) | https://arxiv.org/pdf/1603.03788 Chevyrev-Kormilitzin (v. after 2016), Sec. 1.5.4 near Remark 1.32 | 2026-11-25 | |
| L-60-040 | 60L | citation | Chevyrev-Lyons, Characteristic functions of measures on geometric rough paths (ref [20] of primer): signature moment problem under super-geometric decay of expected signature | https://arxiv.org/pdf/1603.03788 Chevyrev-Kormilitzin (v. after 2016), ref [20] | 2026-11-25 | |
| L-60-041 | 60L | citation | Boedihardjo-Diehl-Mezzarobba-Ni, expected signature of Brownian motion (ref [6]); Li-Ni, expected signature of stopped Brownian motion on C^{2,alpha} domains (ref [50]) | https://arxiv.org/pdf/1603.03788 Chevyrev-Kormilitzin (v. after 2016), refs [6],[50] | 2026-11-25 | |
| L-60-042 | 60L | adopter | machine-learning users of the signature transform (path/time-series feature maps for classification and regression; finance applications mentioned) | https://arxiv.org/pdf/1603.03788 Chevyrev-Kormilitzin (v. after 2016), Part 2 Practical Applications | 2026-11-25 | |
| L-60-043 | 60L | source | Chevyrev-Kormilitzin primer on the signature method (lecture notes; later versions add applications) | https://arxiv.org/pdf/1603.03788 Chevyrev-Kormilitzin (v. after 2016) | 2026-11-25 | |

Total: 43 leads. By kind: named problem 21 (including 3 near-formal), citation 11, source 4, adopter 3, term 2, category 1, scale 1, people 0.

## 2. Coverage by child area

| Child area | Documents read bearing on it | Leads | Status |
|---|---|---|---|
| 60Axx | none | 0 | not reached |
| 60Bxx | none (KLS in Chewi touches high-dimensional convex geometry only) | 0 | not reached |
| 60Cxx | Grimmett 2022 (self-avoiding walks) | 4 | touched |
| 60Dxx | Grimmett 2022 (Poisson mirrors) | 1 | touched |
| 60Exx | none | 0 | not reached |
| 60Fxx | none directly | 0 | not reached |
| 60Gxx | none | 0 | not reached |
| 60Hxx | Chewi ch. 12, Li et al. 2023, Oberwolfach 2017, Gerencser et al. 2017 | 14 | covered |
| 60Jxx | Chewi, Vehtari et al., Stan manual | 12 | covered |
| 60Kxx | Grimmett 2022, Araujo et al. 2014, Oberwolfach (McKean-Vlasov) | 7 | touched |
| 60Lxx | Chevyrev-Kormilitzin primer | 5 | touched |

Totals: 2 covered, 4 touched, 5 not reached (sum of rows 43).

## 3. Documents read (own text unless noted)

1. https://chewisinho.github.io/main.pdf, Chewi, Log-Concave Sampling (book draft, cites 2026 papers): preface, KLS section, Ch. 5 notes, Ch. 11.4, Ch. 12 end, bibliographical notes (greps plus targeted reads).
2. https://arxiv.org/pdf/1903.08008, Vehtari et al., Rank-normalization, folding, localization (2019/2021): Sec. 1-2, appendix by grep.
3. https://mc-stan.org/docs/reference-manual/analysis.html, Stan Reference Manual, Posterior Analysis (current): convergence, R-hat, ESS (own text via downloaded HTML).
4. https://arxiv.org/pdf/2306.09251, Li et al., diffusion model convergence (2023): Discussion section only.
5. https://arxiv.org/pdf/2205.07318, Grimmett, Selected problems in probability theory (2022): Sec. 1-4, abstract of rest.
6. https://arxiv.org/pdf/1404.5325, Araujo et al., open challenges in percolation (2014): grep for open questions, one passage.
7. https://ems.press/content/serial-article-files/46671, Oberwolfach Report 9/2017, SDE mini-workshop: organisers' introduction.
8. https://arxiv.org/pdf/1702.03229, Gerencser-Jentzen-Salimova (2017): abstract and introduction.
9. https://arxiv.org/pdf/1603.03788, Chevyrev-Kormilitzin, signature method primer: Sec. 1.5.4, practical applications intro, references.

Documents read in own text: 9 (some only in the sections noted). Summaries used: none for leads (web search snippets only guided choice).

Documents found but not read: Kesten, Some highlights of percolation (https://arxiv.org/pdf/math/0212398); Percolation since Saint-Flour (arXiv 1207.0373); dynamical percolation survey (arXiv 0901.4760); Jentzen slides (math.umd.edu 2017); Hutzenthaler-Jentzen 1203.5809. Two arXiv ids guessed at random (2407.01237, 1908.01040, 2008.08329, 1212.2619) turned out irrelevant and were discarded.

## 4. Not reached

With more budget: 60Gxx and 60Fxx (large deviations and Gaussian-process or random-matrix practice, e.g. quasi-Monte Carlo and extreme-value tail estimation), 60Exx (heavy-tailed distribution families), 60Axx/60Bxx (random matrices, free probability), spectral-gap and mixing-time lists (Levin-Peres-Wilmer open problems), Stan/PyMC release notes and NUTS design documents, SDE solver libraries (DifferentialEquations.jl, torchsde), rough-path libraries (iisignature, signatory) for practitioner leads on 60L, the Kesten and Duminil-Copin percolation surveys, and checking whether Grimmett's 2022 problems (bunkbed, USF) are still open.

## 5. Yield signal

Moderate. Strongest candidate categories: (log-concave and diffusion-model samplers, query or iteration complexity lower bounds and sharp rates), whose statements are precise and tied to expensive sampling workloads; (MCMC convergence diagnostics with a guarantee), which is near-formal and has a named adopter (Stan) but no formal target yet; (SDE and SPDE numerical schemes, optimal strong and weak rates), stated as open in a 2017 report; (signature moment problem) is checkable but its deployment link is weak. Grimmett's problems (SAW exponents, wind-tree, bunkbed) are checkable statements but mostly pure-mathematics prestige problems that likely fail T1. About 5 distinct (object, property) categories seen. Confidence is low to moderate: only 2 of 11 children covered, and no solver or library design document beyond Stan was read.

## 6. Run stats

Start 15:44:29, end 15:47 (approximate). Web searches: 3. Downloads: 12 (7 relevant arXiv/PDF, 4 irrelevant guessed ids, plus Stan HTML and Oberwolfach and Chewi). Summarising fetches: 0. Failed or refused requests: 0 (four downloads were wrong documents). Documents read in own text: 9.
