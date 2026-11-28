# MED.trials: Clinical trials and biostatistics (value pass)

## Before reading
This subfield designs the experiments that decide whether a medicine works and the statistics that read their results: how many patients, how to assign them to treatments (and whether to shift assignment as results come in, called adaptive design), how fast to raise the dose in early cancer trials, how to summarise survival when treatment effects change over time, how to learn from patient records when no randomised trial exists (real-world evidence), how to judge a diagnostic test and how to combine many trials (meta-analysis). The money lies in the cost and length of trials (hundreds of millions of dollars per drug; phase III failures dominate cost), in patients exposed to inferior or toxic treatments, and in decisions made on weak evidence. Everything here is a designed procedure with exact mathematical properties (error rates, power), so a theorem carries over to practice exactly when the model assumptions hold. From memory, the stalled capabilities are: adaptive allocation with valid inference (heavily debated, rarely used); combination-drug dose finding that practitioners actually use; a single trustworthy summary of effect when survival curves cross or plateau (immunotherapy); causal conclusions from external controls with a certified bound on hidden confounding; meta-analysis that stays valid when updated continuously.

## Sources
- S1 | https://arxiv.org/pdf/2005.00564 (Robertson, Lee, Lopez-Kolkovska, Villar and others 2020-23, Response-adaptive randomization in clinical trials: from myths to practical considerations, Statistical Science) | read in full: the introduction, the whole closing section "Final considerations and discussion"; the history, the simulation study and the technical sections skimmed or not read (130 000 characters) | use of adaptive randomization "remains rare and debated"; leading statisticians recommend against it ("Just Say No", "we discourage the use"), while others find it superior; the authors say the debate and the methods are "disconnected"; open areas are valid and powerful inference for small samples and for time trends in patient outcomes ("little work estimating the likelihood and magnitude of such trends"), missing data, adjusted confidence intervals, comparison with group sequential designs, and software. Statistics and design questions, mostly | new leaves: 2
- S2 | https://arxiv.org/pdf/2307.07442 (American Statistical Association Biopharmaceutical Section working group on real-world evidence, sensitivity analysis for unmeasured confounding) | read in full: introduction, definition of sensitivity analysis, the discussion; the classification of methods and the case study not read in detail | the assumption of no unmeasured confounders "has been a key challenge" for studies without randomisation and cannot be tested from the data; methods are classified by assumption strength; "the other methods mentioned in this manuscript may not be readily implementable using existing software"; interpretation and communication to regulators is a stated concern. Fundamental non-identifiability (not a design flaw) plus missing tools | new leaves: 1
- S3 | https://arxiv.org/pdf/2604.24360 (April 2026 preprint, milestone and tau-process framework for survival under non-proportional hazards in immunotherapy trials) | read in full: the introduction and background, the whole discussion and limitations; methods and examples not read | the hazard ratio "may not provide a meaningful summary because it averages over qualitatively different treatment phases", the log-rank test loses power, restricted mean survival time depends on a chosen horizon; the author proposes a descriptive framework and says it is "primarily an interpretive tool". Estimand (what to estimate) choice is unresolved; a statistics and design question | new leaves: 2
- S4 | https://arxiv.org/pdf/2103.07746 (Wang, Sayour and Lee 2022, Evaluation of phase I clinical trial designs for combinational agents) | read in full: abstract, the introduction's account of designs and their limits and the whole Discussion; the simulation tables not read | for two drugs only a partial order of toxicity is known; of 543 papers on drug combinations, only one used a design suited to combinations, and the nine designs they tested were cited in fewer than 5 of 591 registered trials; model-based designs are "relatively complicated", need calibration and prior guesses "not easy for clinicians to provide", and performance fluctuates across scenarios; the simpler table-based designs are stable. The obstacle is more adoption and complexity than missing mathematics | new leaves: 2
- S5 | search summaries only (Ades 2024 Twenty years of network meta-analysis; Veroniki 2021 on power to detect inconsistency; living network meta-analysis 2016; arXiv 2510.16560 on calibrating confounding strength; arXiv 2406.11043 and 1908.10502 on non-proportional hazards; seamless phase I-II combination design papers) | read in full: no (search summary) | inconsistency tests have low power when heterogeneity is high; less than half of published networks test inconsistency; repeated updating of living reviews needs multiplicity adjustment that "depends on ongoing debate"; phase I methods name one combination as optimal, which can fail in phase II | new leaves: 2

## Value leaves
### V: Adaptive allocation of patients to treatments that shifts toward the better treatment during a trial and still gives valid, powerful conclusions under changing patient outcomes
- topic: MED.trials.adaptive-trial-design
- wants: trial sponsors, regulators, and patients in trials of serious diseases and epidemics (Ebola and COVID-19 were named as cases where the debate flared)
- state: stalled
- worth: speculative: fewer patients on an inferior arm and faster answers in multi-arm trials; no figure in the sources; clinical trials cost hundreds of millions of dollars per drug
- model: designed
- obstacles: leading statisticians reject it because it can inflate the false-positive rate when patient outcomes drift over time and can lose power; valid small-sample methods (randomisation-based tests) "suffer from low power"; adjusted confidence intervals, missing data and software are under-developed (S1). The authors argue the debate and the methods are "disconnected". Statistics and design question; coordination with practice is a second obstacle
- practice: fixed 1:1 randomisation remains most common; Bayesian adaptive designs are used in some cancer platform trials (S1)
- math: an allocation rule together with a finite-sample test that has exact false-positive control for any drift of outcomes in a stated class and power close to that of fixed randomisation
- mark: in source
- source: S1

### V: An optimal design for the trade-off between patients inside the trial and future patients, with a proof of optimality in a stated sense
- topic: MED.trials.adaptive-trial-design
- wants: trialists; ethics committees
- state: works at toy scale
- worth: speculative: puts adaptive designs on a footing where a trialist states goals and gets a design
- model: designed
- obstacles: the authors report that "optimal" is used in many senses, that designs are compared by many metrics, and say the better approach is to define priorities first and then find the optimal design within that framework (S1); no complete theory is stated. Design and mathematics
- practice: a procedure is picked and simulated under assumed scenarios
- math: a dynamic-programming or bandit-with-testing formulation with a two-part objective and a valid-inference constraint, with a computable optimal rule
- mark: in source
- source: S1

### V: Phase I dose-finding for two or more drugs given together, using a design that clinicians can run and that has guaranteed stable behaviour in every scenario
- topic: MED.trials.dose-finding-studies
- wants: oncology trial teams; patients receiving drug combinations
- state: works at cost
- worth: speculative: combination therapy is standard in cancer, and early trials with poor designs expose patients to under- or over-dose and mis-select combinations for phase II; no figure in the sources
- model: designed
- obstacles: only partial order of toxicity is known; model-based designs need statisticians, calibration and prior guesses that "are not easy for clinicians to provide", and their performance "fluctuates" across scenarios; the table-based designs were found stable but still were used in fewer than 5 of 591 registered trials; of 543 combination papers only one used a suitable design (S4). Mostly adoption and complexity; the mathematics exists in several forms
- practice: most trials raise one drug while holding the second fixed, or use the 3+3 rule, which is less accurate and exposes patients to low doses (S4)
- math: a design with a proved guarantee on the probability of picking an overly toxic combination and on convergence to the set of acceptable combinations, without any prior guess
- mark: in source
- source: S4

### V: Dose-finding that outputs a set of acceptable doses and schedules for efficacy and toxicity together, so that phase II can choose among them
- topic: MED.trials.dose-finding-studies
- wants: oncology and immunotherapy developers, especially for targeted drugs whose benefit does not rise steadily with dose
- state: works at toy scale
- worth: speculative: avoids phase II failure because the one recommended dose was the wrong one
- model: designed
- obstacles: search summaries (S5) say that most methods name a single "optimal" combination, which can fail in phase II when others have better efficacy at the same toxicity, and that standard continual reassessment assumes toxicity rises with dose, which fails for targeted agents; late toxicities and schedule changes are handled ad hoc. I read only reference lists and abstracts
- practice: utility-based designs (BOIN12 and similar) exist; schedules varied by ad hoc decisions
- math: a design that guarantees identification of the whole Pareto set of dose-schedule pairs with controlled error
- mark: in source
- source: S5

### V: One valid, interpretable primary result for immunotherapy trials where survival curves overlap, cross or plateau
- topic: MED.trials.survival-analysis-and-endpoints
- wants: oncology trial sponsors and regulators; patients and clinicians reading results
- state: stalled
- worth: speculative: immunotherapy trials number in the hundreds, and the hazard ratio, the standard summary, "averages over qualitatively different treatment phases"; the wrong primary analysis can sink a drug that works
- model: designed
- obstacles: the log-rank test loses power under delayed effects; restricted mean survival time depends on an arbitrary horizon; the cure-mixture model needs strong identifiability assumptions; the 2026 framework is called "primarily an interpretive tool" (S3). Search summaries add that authors explicitly decline to settle whether mean survival or milestone survival is the right primary estimand (S5). A question of what to estimate (design) more than of how to compute
- practice: pre-specify several analyses as sensitivity checks, use combination tests (S5, summary)
- math: a test that holds exact type I error and has near-best power over the whole family of delayed, crossing and plateau alternatives, with an estimand whose meaning does not change with follow-up length
- mark: in source
- source: S3

### V: Valid interim looks and early stopping for trials with delayed treatment effects
- topic: MED.trials.survival-analysis-and-endpoints
- wants: sponsors who need to stop early for futility without stopping a late-benefit drug
- state: works at toy scale
- worth: speculative: delayed-effect drugs can be wrongly stopped for futility in early looks
- model: designed
- obstacles: I found no source that states this; it follows from S3, which shows late separation of curves after early overlap. Own judgement, unverified
- practice: group sequential designs assume proportional hazards; simulation checks
- math: a group sequential boundary theory for weighted log-rank and combination tests with exact error control under non-proportional hazards
- mark: own
- source: S3

### V: Causal conclusions from a single-arm trial or patient records, with a certified bound on how much hidden confounding could change them
- topic: MED.trials.observational-studies-and-real-world-evi
- wants: regulators, sponsors of rare-disease and single-arm trials, health systems using records
- state: works at toy scale
- worth: speculative: where a randomised trial is impossible, external controls could replace one; no figure in the sources
- model: fitted
- obstacles: the assumption of no unmeasured confounders cannot be tested from the data (S2); many sensitivity methods exist but "may not be readily implementable using existing software" and interpretation to regulators is hard (S2); a further source (search summary) says the confounding-strength parameter is hard to bound (S5). The core obstacle is non-identification, which mathematics cannot remove; what it can offer is bounds that are tight and calibrated from negative controls or similar studies
- practice: the E-value and related one-number summaries, quantitative bias analysis done by hand
- math: partial-identification bounds for treatment effects with a confounding-strength parameter calibrated from negative-control outcomes, delivered with software and a stated coverage guarantee
- mark: in source
- source: S2

### V: Meta-analysis that stays valid when new studies are added continuously (a living review) without multiplicity inflation
- topic: MED.trials.meta-analysis-and-evidence-synthesis
- wants: guideline bodies and health technology agencies; any review that is updated for years
- state: stalled
- worth: speculative: guideline updates cost months and large sums; living reviews were proposed to cut research waste
- model: designed
- obstacles: search summaries (S5) say that repeated updating needs multiplicity adjustment and that this "depends on ongoing debate"; inconsistency tests have low power when heterogeneity is high and depend on the heterogeneity estimator when few studies exist; less than half of published networks test inconsistency. I read only summaries. Statistics and design question
- practice: update the review and re-run the standard tests with no adjustment, or fix a schedule
- math: anytime-valid sequential inference (confidence sequences) for pooled effects and for inconsistency under a random-effects model
- mark: in source
- source: S5

## Impressions
- The most striking result of reading is that the field's own sources give adoption and complexity as the first barrier to combination dose-finding (one in 543 papers used a suitable design) and the debate itself as the barrier for adaptive randomisation. Mathematics matters in both, but a theorem would change little unless it comes with designs that look like the table-based rules clinicians already use.
- The immunotherapy summary question is a case where the field has not agreed on what quantity to estimate; a mathematical result would help only after that agreement, so the leaf is weaker than it looks.
- The real-world evidence leaf is limited by non-identification, which I state plainly: a result can give bounds, not remove the assumption.
- Diagnostic test evaluation, recruitment and logistics were not read at all and carry no leaves.

## Not covered
Evaluation of diagnostic tests; trial logistics and recruitment (including site selection and patient matching); surrogate endpoints; multiplicity across endpoints in platform trials; sample-size re-estimation; Bayesian borrowing from historical controls beyond the one sensitivity paper; missing data in trials. I read only the introductions and discussions of the four arXiv papers and none of the technical sections.
