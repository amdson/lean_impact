# Leads: ACM 10010147.10010257 Computing methodologies / Machine learning

Retrieved 2026-11-25. Rows of the coverage table follow the task message (nine topical rows), since the ACM children are too broad.

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-ML-001 | ML: optimisation/training | source | AlgoPerf: Training Algorithms benchmark (MLCommons Algorithms working group); time-to-result on fixed hardware across realistic workloads; mine Sections 2, 8, App. A for the ruleset | https://arxiv.org/pdf/2306.07179 Dahl, Schneider et al., 2023 (status needs checking, over 3 years old by arXiv date), whole doc incl. 8.5 | 2026-11-25 | |
| L-ML-002 | ML: optimisation/training | term | "lack of a standard, convincing protocol for empirically comparing training algorithms ... progress on better training algorithms has stalled" | same, Section 9 Conclusion | 2026-11-25 | |
| L-ML-003 | ML: optimisation/training | named problem | near-formal: "a theory to predict the effect of various workload modifications on the optimal hyperparameters" (when is workload-specific tuning even necessary) | same, Section 8.5 Future Work, 2023 (check status) | 2026-11-25 | |
| L-ML-004 | ML: optimisation/training | named problem | near-formal: "completely workload-agnostic training recipes that, when given an arbitrary neural network training workload (model, dataset, loss) along with a budget, produce the best possible result" | same, Section 8.5 | 2026-11-25 | |
| L-ML-005 | ML: optimisation/training | scale | Cost of tuning is the barrier: AlgoPerf ruleset built from "tens of thousands of tuning" runs; tuning budget accounting is the place to find a scale figure for the value proxy | same, line ~314 and Sections 2.3, 8.2 | 2026-11-25 | |
| L-ML-006 | ML: optimisation/training | category | (optimiser such as Muon/Shampoo/SOAP-class second-order or matrix-based, speedup over AdamW at scale): reported speedups fall to 1.1x at 1.2B parameters under fair tuning; "design optimizers whose efficiency remains stable under scaling laws" | https://arxiv.org/pdf/2509.02046 Wen, Hall, Ma, Liang et al., v3 Oct 2026, Section 5 | 2026-11-25 | |
| L-ML-007 | ML: optimisation/training | term | "insufficient hyperparameter tuning" as the cause of claimed optimizer speedups; "optimizer rankings often change over the full training trajectory" | same, Section 5 | 2026-11-25 | |
| L-ML-008 | ML: optimisation/training | citation | Optimiser references to chase for first statements and guarantees: Anil et al. 2021 "Scalable second order optimization" (2002.09018); Ahn et al. 2025 Dion (2504.05295); Bernstein and Newhouse "Modular duality in deep learning" (2410.21265); "Practical efficiency of muon for pretraining" (2505.02222) | same, reference list | 2026-11-25 | |
| L-ML-009 | ML: scaling/generalisation | source | Compute-optimal training: N and D should scale equally (doubling model size doubles tokens); fits N_opt ~ C^a, D_opt ~ C^b from 400+ runs; the allocation is empirical, no guarantee or error bar on the extrapolation | https://arxiv.org/pdf/2203.15556 Hoffmann et al., 2022 (status needs checking), abstract, Sections 3 | 2026-11-25 | |
| L-ML-010 | ML: scaling/generalisation | category | (loss as function of parameters and tokens, validity of extrapolated scaling-law fits across scale): the compute-optimal frontier is "predicted" from small runs and then verified by one training run (Chinchilla) | same, abstract | 2026-11-25 | |
| L-ML-011 | ML: generative/sampling | named problem | Gap between Omega~(sqrt d) adaptive score queries lower bound and best known O~(d) upper bound for diffusion sampling with polynomial-accuracy score estimates: "Closing this gap is an important open problem" | https://arxiv.org/pdf/2604.10857 Xun and Price, v2 Sep 2026, Section 1 (after Thm 1.3); read in own text | 2026-11-25 | |
| L-ML-012 | ML: generative/sampling | term | "score query lower bounds"; "searching over Omega~(sqrt d) distinct noise levels"; "multiscale noise schedules"; the explicit assumptions are Assumptions 1 and 2 (check text) | same, abstract, Section 2 | 2026-11-25 | |
| L-ML-013 | ML: generative/sampling | named problem | "Question 1: Can we establish convergence guarantees for tau-leaping under more relaxed assumptions? Meanwhile, can we achieve a better dependency on S [vocabulary size]?" (discrete diffusion; iteration complexity fourth power in d and S in [9], quadratic in S in [18]) | https://arxiv.org/pdf/2509.16756 (discrete diffusion tau-leaping analysis), introduction, 2025 (check status) | 2026-11-25 | |
| L-ML-014 | ML: generative/sampling | citation | Wasserstein guarantees [AVD25] O~(sqrt d / eps) queries under log-concavity-type conditions; [GSO25] weak log-concavity; both exponential in non-log-concavity parameters | https://arxiv.org/pdf/2604.10857, "Wasserstein Distance" paragraph, Section 1 | 2026-11-25 | |
| L-ML-015 | ML: generative/sampling | source | Diffusion-language-model acceleration theory: 2505.21400 "Breaking AR's Sampling Bottleneck"; adaptive guarantees 2602.15008, 2608.23554 | [snippet] web search result, titles only | 2026-11-25 | |
| L-ML-016 | ML: fine-tuning/PEFT | source | LoRA vs full finetuning: LoRA "substantially underperforms full finetuning" in standard low-rank settings on code and math; full finetuning learns perturbations with rank "10-100x greater than typical LoRA configurations"; LoRA forgets less | https://arxiv.org/pdf/2405.09673 Biderman et al., TMLR 2024, abstract, Sections 1, 5 (check status) | 2026-11-25 | |
| L-ML-017 | ML: fine-tuning/PEFT | category | (low-rank adapters, a rule for choosing rank and target modules that guarantees a given loss gap to full finetuning): paper gives only "best practices", no guarantee | same, abstract | 2026-11-25 | |
| L-ML-018 | ML: data selection/distillation | source | Data selection survey with Section 11 "Future Directions: Challenges and Opportunities" | https://arxiv.org/pdf/2402.16827 Albalak et al., TMLR 07/2024, Section 11, read in own text (check status) | 2026-11-25 | |
| L-ML-019 | ML: data selection/distillation | named problem | near-formal: "metrics that directly evaluate the data chosen by a selection method, thereby removing the need for expensive model training"; intrinsic data measures "have yet to be connected with a model's performance on downstream data" | same, 11.1 | 2026-11-25 | |
| L-ML-020 | ML: data selection/distillation | named problem | Do results from small models scale up: "whether the results from small models scale up to larger models, or if there is any way to predict the results on large models, based on experiments from small models" | same, 11.1 Scaling down | 2026-11-25 | |
| L-ML-021 | ML: data selection/distillation | scale | Cost figure: 1B-parameter model on 50B tokens "takes roughly 5 days to train on 8 A100 GPUs"; one experiment of data selection requires a training run | same, footnote 35, p. 47 | 2026-11-25 | |
| L-ML-022 | ML: data selection/distillation | citation | Kaddour 2023 (745x less data, 1.9% GLUE loss); Polo et al. 2024 (benchmarks distilled to 100 points, within 2%); Ghorbani and Zou 2019, Ilyas et al. 2022 (data attribution) | same, 11.1 | 2026-11-25 | |
| L-ML-023 | ML: RL/bandits | source | "Open Problems and Fundamental Limitations of RLHF" splits challenges into "tractable" vs "fundamental limitations" (feedback, reward model, policy, joint training) | https://arxiv.org/pdf/2307.15217 Casper et al., 2023, Section 3 (status needs checking) | 2026-11-25 | |
| L-ML-024 | ML: RL/bandits | term | "reward model overoptimization" / policy-optimisation challenges; reference Gao et al. 2022 for dependence of overoptimisation on policy size, compute | same, Section 3.2/3.3 (line ~525) | 2026-11-25 | |
| L-ML-025 | ML: RL/bandits | people | Not reached for bandit and tabular RL theory; this source is empirical and conceptual, mostly not near-formal | same | 2026-11-25 | |
| L-ML-026 | ML: Bayesian/GP/kernel | source | Position paper: Bayesian deep learning needed for large-scale AI; Sections 3.2-3.4 on posterior sampling, priors | https://arxiv.org/pdf/2402.00809 Papamarkou et al., ICML 2024 position, Section 3 (status needs checking) | 2026-11-25 | |
| L-ML-027 | ML: Bayesian/GP/kernel | named problem | near-formal: "whether one can develop scalable Bayesian inference methods that outperform deep ensembles" (HMC beats ensembles but at "significant additional computational overhead") | same, Section 3.2 | 2026-11-25 | |
| L-ML-028 | ML: Bayesian/GP/kernel | named problem | near-formal: "SG-MCMC algorithms that not only match the speed of SGD ... but also deliver high-quality approximations of the posterior"; "simultaneously achieving time efficiency, memory efficiency, and high model utility ... remains the grand challenge ... the holy grail of approximate Bayesian inference" | same, Sections 3.3-3.4 | 2026-11-25 | |
| L-ML-029 | ML: Bayesian/GP/kernel | category | (priors over neural-network weights or functions, computational efficiency with calibrated uncertainty) | same, 3.4 | 2026-11-25 | |
| L-ML-030 | ML: uncertainty/conformal | source | CP survey from data perspective, open challenges section; journal version ACM Computing Surveys 2025 | https://arxiv.org/pdf/2410.06494 Conformal Prediction: A Data Perspective, 2024/2025, Sections 4.1 discussion and open challenges | 2026-11-25 | |
| L-ML-031 | ML: uncertainty/conformal | named problem | "Computational efficiency. The use of CP can be computationally expensive, especially with large datasets"; unbounded output spaces of LLMs; adaptive CP / weighted CP coverage gap (latter [snippet] from search) | same, Section 4.1 Discussion (own text); weighted-CP item [snippet] | 2026-11-25 | |
| L-ML-032 | ML: uncertainty/conformal | source | CP for NLP survey (TACL 2024); CP formal verification and control survey 2409.00536 | [snippet] web search only | 2026-11-25 | |
| L-ML-033 | ML: efficient inference | source | Survey of quantization methods for efficient NN inference, Section VI-VII challenges | https://arxiv.org/pdf/2103.13630 Gholami et al., 2021 (over 3 years old; status needs checking), pp. 17-18 | 2026-11-25 | |
| L-ML-034 | ML: efficient inference | named problem | near-formal: low-precision quantised training: "it has been very difficult to push this further down to INT8 precision training ... with INT8 precision, the training can become unstable and diverge" | same, "Quantized Training", p. 18 | 2026-11-25 | |
| L-ML-035 | ML: efficient inference | adopter | Software gap: "Nvidia's TensorRT does not currently support sub-INT8 quantization"; INT4 added to TVM only recently (as of 2021) | same, "Quantization Software" | 2026-11-25 | |
| L-ML-036 | ML: efficient inference | category | (quantisation + pruning + distillation coupled; hardware/architecture co-design for quantisation, e.g. "changing the width of the NN architecture could reduce/remove generalization gap after quantization") | same, "Coupled Compression", "Hardware and NN Architecture Co-Design" | 2026-11-25 | |
| L-ML-037 | ML: efficient inference | term | CALM (Confident Adaptive Language Modeling): early exit with a calibration set threshold by grid search; a conformal-style guarantee ties CP to inference cost | https://arxiv.org/pdf/2410.06494 (NLP section, ~line 915) | 2026-11-25 | |

## 2. Coverage by child area

| Row | Documents read bearing on it | Leads | Status |
|---|---|---|---|
| Optimisation and training of deep networks | AlgoPerf 2306.07179 (8.5, 9, abstract, grep); optimiser benchmark 2509.02046 (Section 5, abstract) | 8 | covered |
| Generalisation and sample complexity | Chinchilla 2203.15556 (abstract, intro). No generalisation-theory review read | 2 | touched |
| Generative models and sampling | 2604.10857 (Section 1), 2509.16756 (intro question) | 5 | covered |
| Fine-tuning and PEFT | LoRA Learns Less and Forgets Less 2405.09673 (abstract, intro) | 2 | touched |
| Data selection, active learning, distillation | 2402.16827 Section 11 | 5 | touched (active learning and distillation theory not read) |
| Reinforcement learning and bandits | RLHF open problems 2307.15217 (Section 3 headings, grep) | 3 | touched (no bandit or RL theory source) |
| Kernel methods, GPs, Bayesian inference | 2402.00809 Section 3 | 4 | touched (no GP or kernel solver document) |
| Uncertainty quantification and conformal prediction | 2410.06494 (discussion paragraph); search snippets | 3 | touched |
| Efficient inference | 2103.13630 pp. 17-18 | 5 | touched (no recent LLM quantisation or pruning document) |

## 3. Documents read

Read in their own text (pdftotext, selected sections plus grep; none read end to end):
1. https://arxiv.org/pdf/2306.07179 Benchmarking Neural Network Training Algorithms, 2023: abstract, Sections 8.5, 9, tuning passages.
2. https://arxiv.org/pdf/2509.02046 Fantastic pretraining optimizers and where to find them (title not verified in text; Wen, Hall, Ma, Liang et al.), v3 2026: abstract header, Section 5.
3. https://arxiv.org/pdf/2203.15556 Training Compute-Optimal Large Language Models, 2022: abstract.
4. https://arxiv.org/pdf/2604.10857 Query Lower Bounds for Diffusion Sampling, 2026: abstract, Section 1.
5. https://arxiv.org/pdf/2509.16756 discrete diffusion tau-leaping paper, 2025: introduction question 1.
6. https://arxiv.org/pdf/2402.16827 A Survey on Data Selection for Language Models, 2024: Section 11.1.
7. https://arxiv.org/pdf/2307.15217 Open Problems and Fundamental Limitations of RLHF, 2023: Section 3 intro and greps.
8. https://arxiv.org/pdf/2402.00809 Position: Bayesian Deep Learning is Needed in the Age of Large-Scale AI, 2024: Section 3.2-3.4.
9. https://arxiv.org/pdf/2410.06494 Conformal Prediction: A Data Perspective, 2024: Section 4.1 discussion, intro.
10. https://arxiv.org/pdf/2103.13630 A Survey of Quantization Methods for Efficient NN Inference, 2021: pp. 17-18.
11. https://arxiv.org/pdf/2405.09673 LoRA Learns Less and Forgets Less, 2024: abstract.

Practitioner sources: AlgoPerf is an MLCommons working-group benchmark (partly practitioner). No release notes, vendor white papers or agency roadmap were read.

Found but not read: 2602.15008, 2601.06715, 2508.03210, 2505.21400, 2608.23554 (diffusion theory); https://dl.acm.org/doi/10.1145/3736575 (CP, ACM version); https://arxiv.org/pdf/2405.01976 (CP for NLP); https://arxiv.org/abs/2409.00536 (CP verification and control); 2607.01693 (A Mathematical Introduction to Diffusion Models).

## 4. Not reached
- Generalisation and sample-complexity theory, reviews of deep-learning theory open problems; scaling-law fit validity.
- Bandits and RL theory sample complexity; Gaussian process and kernel solvers (iterative methods, inducing points), conjugate gradient at scale.
- Active learning theory; distillation guarantees.
- Pruning and LLM-era quantisation (GPTQ-class, KV cache) and speculative decoding with exactness guarantees; vendor or serving-engine notes (vLLM, TensorRT-LLM) for adopter and scale leads.
- Reading full sections of AlgoPerf Sections 2 and 8.2; Chinchilla method sections.
- Reference lists were not mined beyond the optimiser entries listed.

## 5. Yield signal

Modest to moderate. The clearest checker-test candidates are mathematical: diffusion-sampling query complexity (L-ML-011, the sqrt d vs d gap, with an explicit statement and an obvious cost, score evaluations per sample), discrete-diffusion tau-leaping guarantees under weaker assumptions (L-ML-013), and conformal-prediction cost and coverage for large or unbounded outputs (L-ML-031). Near-formal candidates (L-ML-003, 004, 019, 027, 028, 034) are stated by sources as wanted objects but need a class or threshold. Roughly 6 to 8 distinct (object, property) categories were seen; strongest are diffusion sampler query complexity, scalable Bayesian posterior sampling vs ensembles, and workload-agnostic tuning rules. For the largest cost loops (pretraining optimisers, scaling laws, LoRA) the sources say the obstacle is empirical: insufficient tuning, benchmarking protocol and data, not a missing guarantee, so these rows likely fail the checker test part 3 unless a formal statement is found. Confidence is low to moderate: most rows were touched through one document each, many reads were partial, and no practitioner engineering document was read.

## 6. Run stats
- Start 14:44:42; end approximately 14:47 (clock from `date` at 14:45:59 plus writing).
- Web searches: 2. Downloads: 11 (all succeeded). Summarising fetches: 0. Failed or refused requests: 0.
- Documents read in own text: 11 (partially).
- Tool calls: about 12, below the budget of 35; I stopped early on time and coverage stayed shallow in several rows.
