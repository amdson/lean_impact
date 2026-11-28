# MATH.stat: Probability and statistics (result pass)

## Before reading
This subfield produces four kinds of result. (1) Guarantees about random processes on structures: when a random graph or lattice with random defects still connects (percolation thresholds), how fast a random walk or a sampler forgets its start (mixing times), and when a queue or schedule stays stable. (2) Guarantees about decisions under uncertainty: sequential tests, confidence sequences, bandit regret bounds, conformal prediction coverage. (3) Designs: experimental designs, sampling plans, estimators with proved error. (4) Limits: lower bounds saying what no method can do (sample complexity, minimax rates). Many are about designed systems (a test procedure, a sampler, a scheduling policy) and are directly runnable. Web search was unavailable (session budget exhausted), so almost everything is from memory; only two pages were fetched.

## Sources
- S1 | https://arxiv.org/abs/2410.23614 | read in full: no (abstract only) | Ramdas and Wang book "Hypothesis testing with e-values": universal inference, e-processes, multiple testing | new leaves: 1
- S2 | https://en.wikipedia.org/wiki/Percolation_threshold | read in full: no (first 100k characters) | tables of exact and numerical percolation thresholds; exact only for self-dual 2-D lattices | new leaves: 1

## Result leaves
### R: On the square lattice with each bond kept independently with probability p, an infinite connected cluster exists exactly when p > 1/2 (Kesten 1980); on the triangular lattice the site threshold is also exactly 1/2.
- topic: MATH.stat.stochastic-processes-and-queueing
- status: proven
- detail: Harris 1960 (no percolation at 1/2), Kesten 1980 (threshold equals 1/2). Exact values known only for a few two-dimensional self-dual lattices.
- type: threshold below which random defects can be tolerated
- used: defect tolerance in nanowire crossbars and sensor networks, informally
- mark: in source
- source: S2

### R: Site percolation threshold on the square lattice (about 0.5927) and bond thresholds in three or more dimensions have no closed form; a proof of any exact value or a rigorous interval tighter than a few digits is missing.
- topic: MATH.stat.stochastic-processes-and-queueing
- status: open
- detail: Rigorous bounds are loose (e.g. square-lattice site between about 0.556 and 0.679); numerical estimates have 10+ digits.
- type: threshold
- used: not used outside the field
- mark: in source
- source: S2

### R: Sharpness of the percolation phase transition: below the threshold the connected cluster size decays exponentially, on every transitive graph, with a short proof.
- topic: MATH.stat.stochastic-processes-and-queueing
- status: proven
- detail: Menshikov 1986; Aizenman-Barsky 1987; short proofs by Duminil-Copin and Tassion 2015.
- type: local rule gives global property
- used: not used outside the field
- mark: own
- source: prior

### R: Conformal invariance of critical planar percolation: the crossing probability of a rectangle at the threshold has a closed form (Cardy's formula), proved for the triangular lattice site model.
- topic: MATH.stat.stochastic-processes-and-queueing
- status: proven
- detail: Smirnov 2001 (Fields Medal 2010). Square-lattice case open.
- type: exact crossing probability
- used: not used outside the field
- mark: own
- source: prior

### R: Random regular and random d-regular-like graphs have an expander gap; the random walk on them mixes in logarithmic time in the number of nodes (Ramanujan-type spectral gap bound 2*sqrt(d-1)).
- topic: MATH.stat.stochastic-processes-and-queueing
- status: proven
- detail: Friedman 2004 (nearly Ramanujan); Marcus-Spielman-Srivastava 2015 gave bipartite Ramanujan graphs of every degree and size.
- type: construction with proved spectral gap
- used: error-correcting codes, derandomisation, network design
- mark: own
- source: prior

### R: Fast mixing of the Glauber dynamics (single-site update sampler) for the hard-core model and spin systems up to the uniqueness threshold of the infinite tree, in time polynomial in system size.
- topic: MATH.stat.bayesian-computation-and-sampling
- status: proven
- detail: Weitz 2006 (algorithm up to threshold); Anari-Liu-Oveis Gharan 2020 (spectral independence, optimal mixing), Chen-Liu-Vigoda 2021. Above the threshold sampling is computationally hard (Sly 2010).
- type: sharp threshold between easy and hard sampling
- used: statistical physics codes, some combinatorial counting
- mark: own
- source: prior

### R: Log-concave sampling: the Langevin / Metropolis-adjusted samplers reach total-variation error eps from a warm start in a number of steps polynomial in dimension and log(1/eps); the best dimension dependence is open.
- topic: MATH.stat.bayesian-computation-and-sampling
- status: partial
- detail: Dwivedi et al 2018; Chewi et al 2021 (lower bound for MALA); Lee-Shen-Tian 2021 and others for proximal samplers. Matching lower bounds for general targets missing.
- type: algorithm with proved guarantee
- used: Bayesian inference software (as heuristics)
- mark: own
- source: prior

### R: Sampling from multimodal distributions: no sampler has a guarantee for general non-log-concave targets; tempering methods are provably slow on some targets and provably fast on mixtures of log-concave pieces.
- topic: MATH.stat.bayesian-computation-and-sampling
- status: partial
- detail: Woodard-Schmidler-Huber 2009 (tempering can be slow); Ge-Lee-Risteski 2018 (mixture case). General case open.
- type: open problem with record of attempts
- used: molecular simulation and Bayesian models run without guarantee
- mark: own
- source: prior

### R: Diagnosing convergence of Markov chain Monte Carlo with a certificate: couplings from the past (perfect simulation) and unbiased MCMC with coupled chains produce exact samples or unbiased estimates with a checkable stopping time.
- topic: MATH.stat.bayesian-computation-and-sampling
- status: proven
- detail: Propp-Wilson 1996; Jacob-O'Leary-Atchade 2020 (unbiased estimates from coupled chains). Needs a coupling that works for the target.
- type: certificate of convergence
- used: limited; some Bayesian software
- mark: own
- source: prior

### R: Cutoff phenomenon: for the random-transposition shuffle, the Ehrenfest urn and random walks on expanders, the distance to uniform drops from near 1 to near 0 within a window much shorter than the mixing time (e.g. 7 shuffles for 52 cards).
- topic: MATH.stat.stochastic-processes-and-queueing
- status: proven
- detail: Diaconis-Shahshahani 1981; Bayer-Diaconis 1992 (riffle). General criteria for cutoff open (the product condition is not sufficient in general).
- type: sharp threshold in time
- used: shuffling and randomised algorithms
- mark: own
- source: prior

### R: Counting and sampling perfect matchings, or approximating the permanent of a nonnegative matrix, to relative error eps in polynomial time.
- topic: MATH.stat.bayesian-computation-and-sampling
- status: proven
- detail: Jerrum-Sinclair-Vigoda 2004. Deterministic polynomial approximation of the permanent to 2^(-n) is open beyond Gurvits-type factor e^n.
- type: algorithm with proved guarantee
- used: not used outside the field
- mark: own
- source: prior

### R: Queueing policies with proved optimality: shortest remaining processing time minimises mean response time on one server; the Gittins index policy minimises mean waiting for stochastic job sizes; heavy-traffic optimality of join-the-shortest-queue and power-of-two-choices (maximum load log log n / log 2).
- topic: MATH.stat.stochastic-processes-and-queueing
- status: proven
- detail: Schrage 1968; Gittins index in queues by Scully-Harchol-Balter 2018; Azar-Broder-Karlin-Upfal 1994, Mitzenmacher 1996.
- type: designed scheduling rule with proved property
- used: load balancers and data centre schedulers
- mark: own
- source: prior

### R: Stability of a queueing network from its fluid limit: if the deterministic fluid model of a network with a scheduling rule drains, the stochastic network is positive recurrent.
- topic: MATH.stat.stochastic-processes-and-queueing
- status: proven
- detail: Dai 1995; Rybko-Stolyar 1992 gave an example where local load below one still gives instability. MaxWeight scheduling is throughput optimal (Tassiulas-Ephremides 1992).
- type: local rule gives global property
- used: wireless and switch scheduling
- mark: own
- source: prior

### R: Optimal scheduling for jobs with unknown sizes under uncertainty: a policy with a proved competitive ratio versus the best offline schedule for mean flow time on many machines.
- topic: MATH.stat.stochastic-processes-and-queueing
- status: partial
- detail: Leonardi-Raz 2007 (SRPT is O(log of size ratio) competitive); constant-factor results for unknown sizes with predictions (Scully et al, 2021-23). Tight bounds open for many settings.
- type: algorithm with proved guarantee
- used: cluster schedulers use heuristics instead
- mark: own
- source: prior

### R: Wald's sequential probability ratio test: among all tests with given false-positive and false-negative rates, it minimises the expected sample size under both hypotheses.
- topic: MATH.stat.design-of-experiments
- status: proven
- detail: Wald-Wolfowitz 1948. Extensions to composite hypotheses are only asymptotically optimal.
- type: optimal design
- used: clinical trials, quality control, A/B testing
- mark: own
- source: prior

### R: Anytime-valid inference: tests built from e-processes (nonnegative supermartingales under the null) keep their error rate under continuous monitoring and optional stopping; confidence sequences give intervals valid at all times, with width of order sqrt(log log t / t).
- topic: MATH.stat.design-of-experiments
- status: proven
- detail: Ville 1939 inequality; Darling-Robbins 1967; Howard-Ramdas-McAuliffe-Sekhon 2021; Ramdas-Wang book 2024. Optimal e-process for composite nulls is characterised in many but not all cases.
- type: guarantee that survives data-dependent stopping
- used: A/B-testing platforms; little use in physical engineering
- mark: in source
- source: S1

### R: Universal inference: a valid confidence set for any parameter in any model (no regularity conditions) from a split likelihood ratio, with finite-sample coverage.
- topic: MATH.stat.design-of-experiments
- status: proven
- detail: Wasserman-Ramdas-Balakrishnan 2020.
- type: certificate of coverage
- used: spreading
- mark: own
- source: prior

### R: Conformal prediction: from exchangeable calibration data, prediction sets with guaranteed finite-sample coverage of at least 1 - alpha for any model; extensions to covariate shift (weighted) and time series.
- topic: MATH.stat.statistical-learning-theory
- status: proven
- detail: Vovk-Gammerman-Shafer 2005; Lei et al 2018; Tibshirani et al 2019 (covariate shift); Barber et al 2023 (beyond exchangeability). Coverage under arbitrary adversarial shift is impossible; conditional coverage cannot be had in general (Barber et al 2021).
- type: distribution-free guarantee
- used: some uncertainty reporting for learned models
- mark: own
- source: prior

### R: Multi-armed bandit: the best achievable regret is of order log T for stochastic arms (Lai-Robbins lower bound, matched by upper-confidence and Thompson sampling) and sqrt(T) for adversarial arms (Exp3).
- topic: MATH.stat.design-of-experiments
- status: proven
- detail: Lai-Robbins 1985; Auer et al 2002; Agrawal-Goyal 2012. Best-arm identification sample complexity tight up to constants (Mannor-Tsitsiklis 2004; Garivier-Kaufmann 2016).
- type: optimal sequential design with matching lower bound
- used: recommendation systems, trial design
- mark: own
- source: prior

### R: Optimal experimental design: for a linear model, the continuous D-optimal design maximises the log determinant of the information matrix and is characterised by the Kiefer-Wolfowitz equivalence theorem (maximum prediction variance equals the number of parameters).
- topic: MATH.stat.design-of-experiments
- status: proven
- detail: Kiefer-Wolfowitz 1960. Exact designs with a small integer number of runs have only partial theory; nonlinear and Bayesian designs lack global guarantees.
- type: certificate of optimality
- used: process development, industrial experiments
- mark: own
- source: prior

### R: Adaptive Bayesian experimental design: choosing each experiment to maximise expected information gain is within factor (1 - 1/e) of the best adaptive policy when information gain is adaptive submodular; no guarantee in general.
- topic: MATH.stat.design-of-experiments
- status: partial
- detail: Golovin-Krause 2011 (adaptive submodularity). Computing information gain itself is costly; estimators with guarantees are limited.
- type: algorithm with proved approximation ratio
- used: active learning, sensor placement
- mark: own
- source: prior

### R: Group testing: with n items and d defectives, about d log(n/d) / log 2 tests are needed, and non-adaptive designs with this order of tests plus an efficient decoder exist.
- topic: MATH.stat.design-of-experiments
- status: proven
- detail: Dorfman 1943; Coja-Oghlan-Gebhard-Hahn-Klimroth-Loick 2020 (exact threshold for non-adaptive testing in the sublinear regime).
- type: code with proved property
- used: pooled screening in diagnostics
- mark: own
- source: prior

### R: Randomised controlled trials and sampling: stratified and rerandomised designs reduce variance, and design-based inference gives valid tests without a model of the outcome (Neyman 1923, Fisher randomisation test).
- topic: MATH.stat.causal-inference
- status: proven
- detail: Morgan-Rubin 2012 rerandomisation; Li-Ding-Rubin 2018 asymptotics. Optimal design with interference between units is mostly open.
- type: certificate of validity
- used: widely in trials and online platforms
- mark: own
- source: prior

### R: Causal effects are identified from observational data exactly when the do-calculus (Pearl) can express them as an observable quantity; the identification algorithm is complete for causal graphs with latent variables.
- topic: MATH.stat.causal-inference
- status: proven
- detail: Shpitser-Pearl 2006; Huang-Valtorta 2006. Finite-sample bounds for the resulting estimators vary.
- type: classification with decision procedure
- used: epidemiology, econometrics
- mark: own
- source: prior

### R: Minimax sample complexity: estimating a distribution on k symbols to total-variation error eps needs of order k/eps^2 samples; estimating entropy needs k/log k, via best polynomial approximation.
- topic: MATH.stat.statistical-learning-theory
- status: proven
- detail: Valiant-Valiant 2011; Wu-Yang 2016, Jiao et al 2015.
- type: matching upper and lower bounds
- used: spreading to testing identity of distributions
- mark: own
- source: prior

### R: The Vapnik-Chervonenkis dimension characterises learnability: a class is learnable from samples with finite complexity exactly when its VC dimension is finite, with sample size of order (d + log(1/delta)) / eps.
- topic: MATH.stat.statistical-learning-theory
- status: proven
- detail: Vapnik-Chervonenkis 1971; Blumer et al 1989; optimal bound by Hanneke 2016. Tight bounds for deep networks are open.
- type: classification
- used: guidance for model selection
- mark: own
- source: prior

### R: Concentration of measure for sums of dependent or bounded variables: Hoeffding, Bernstein, matrix Chernoff and matrix Bernstein inequalities give exponentially small failure probability for random matrices.
- topic: MATH.stat.statistical-learning-theory
- status: proven
- detail: Ahlswede-Winter 2002; Tropp 2012. Often used to prove sparse-recovery and sketching guarantees.
- type: tail bound
- used: compressed sensing, randomised linear algebra, network reliability
- mark: own
- source: prior

### R: Kalman filter optimality and stability: for linear Gaussian systems the Kalman filter is the minimum variance estimator, and its error covariance converges if the system is detectable and stabilisable; guaranteed error bounds for nonlinear filters hold only for special classes.
- topic: MATH.stat.time-series-and-forecasting
- status: partial
- detail: Kalman 1960; stability for nonlinear case: Bishop-Del Moral (many papers). Guaranteed-bound filters under unknown noise remain partial.
- type: algorithm with proved guarantee
- used: navigation everywhere
- mark: own
- source: prior

### R: Change-point detection with exact optimality: CUSUM minimises the worst-case detection delay for a given false-alarm rate (Lorden 1971; Moustakides 1986).
- topic: MATH.stat.time-series-and-forecasting
- status: proven
- detail: Page 1954; Lorden 1971; Moustakides 1986; Lai 1998 for dependent data. Unknown post-change distributions only asymptotic.
- type: optimal detection rule
- used: manufacturing monitoring, network anomaly detection
- mark: own
- source: prior

### R: Extreme-value rare-event estimation with proved relative error: importance sampling and splitting estimators that estimate probabilities of order 1e-9 with bounded relative error, for light-tailed random walks; no general rule exists for heavy tails or complex systems.
- topic: MATH.stat.bayesian-computation-and-sampling
- status: partial
- detail: Glasserman-Wang 1997 (can fail); Blanchet-Glynn 2008 (Lyapunov method for heavy tails); Dupuis-Wang 2004 (subsolutions). General certificate of estimator accuracy open.
- type: algorithm with proved guarantee on relative error
- used: some finance and reliability codes
- mark: own
- source: prior

## Link hints
- Percolation threshold 1/2 with V-010: defect tolerance in unreliable circuits depends on a connectivity threshold of the surviving components.
- Percolation threshold results with V-185: usable fraction of randomly flawed nanowire switches is governed by percolation on the defect map.
- Percolation threshold with V-288: Teramac-style defect-mapped crossbars need a connected usable fabric above threshold.
- Percolation threshold with V-284: wafer-scale processors tolerating any defect pattern require routing paths to exist above threshold.
- Random-regular expander gap with V-284: expander-like interconnect keeps connectivity after random failures.
- Anytime-valid inference (e-processes) with V-248: a test that a ported climate model matches the original with known error rate under repeated runs.
- Conformal prediction with V-126: failure-rate guarantee for learned manipulation policies without distribution assumptions.
- Conformal prediction with V-117: runtime monitor with coverage guarantee for learned driving policy.
- Conformal prediction with V-123: state estimator with guaranteed error bound.
- Fast-mixing sampler results with V-251: inference on existing physics simulators needs samplers with mixing guarantees.
- Hard-core threshold for sampling with V-333: sampling disordered magnets is easy below the tree uniqueness threshold and hard above.
- Hardness above threshold (Sly) with V-012: assembling one structure may hit hard-sampling regimes for sticky-patch models.
- Weitz / spectral independence with V-250: curvature-based samplers need provable mixing.
- Rare-event importance sampling with V-008: prediction of rare printing failures.
- Rare-event importance sampling with V-116: failure rates of one in a hundred million shown by design rather than testing.
- Rare-event importance sampling with V-178: proved yield instead of Monte Carlo and margin.
- Power of two choices with V-064: near-optimal cluster scheduling under job size uncertainty.
- Gittins/SRPT scheduling with V-064: proved near-optimal utilisation with unknown job sizes.
- MaxWeight throughput optimality with V-103: scheduling in dense networks with guaranteed fraction of the optimum.
- Fluid-limit stability with V-271: city traffic signal stability proved by queueing network theory (backpressure).
- Fluid-limit stability with V-124: decentralised robot teams without deadlock.
- Sequential testing (SPRT) with V-035: molecular classifier with stated error bound.
- Group testing codes with V-265: pooled diagnostic chip cost.
- Group testing with V-035: reading many markers with few tests.
- Optimal experimental design with V-213: reaction conditions that carry over to new molecules.
- Bandit best-arm identification with V-211: autonomous lab choosing heating schedules.
- Bayesian experimental design with V-204: catalyst search without screening.
- Adaptive submodular design with V-195: automatic mapping of reaction networks.
- Randomised trial design with V-319: simulated patients standing in for trial arms.
- Kalman filter guarantees with V-123: state estimator error bounds.
- Change-point CUSUM with V-274: bridge damage detection.
- Matrix concentration with V-114: sparse recovery under hardware error.
- Covariate-shift conformal with V-225: safe learning under shifting conditions.

## Impressions
Most transferable: distribution-free certificates (conformal, e-processes) as the statistical half of safety cases for learned components, and defect-tolerance thresholds from percolation as the design rule for self-assembled or defective hardware. Sampler mixing results with a sharp easy/hard threshold are potentially a sharp design rule for assembly and sampling in molecular systems. Queueing and scheduling results are mature but under-used in cluster and network scheduling.

## Not covered
No web search was possible (budget exhausted), so recent announcements (last five years) are from memory and may be missing items. Left out: time-series forecasting theory beyond filters, high-dimensional statistics (lasso phase transitions), random matrix theory, large deviations in depth, differential privacy (excluded), and 3-D and continuum percolation details.
