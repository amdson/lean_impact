# COMP.ai: Artificial intelligence and machine learning (result pass)

## Before reading
This subfield produces results of six kinds. (1) Exact characterisations of designed learning systems: which training parameterisations keep behaviour stable as a network grows (maximal update parameterisation), what a given architecture can and cannot compute (circuit-class bounds for transformers and linear recurrent models). (2) Sample-complexity theorems for sequential decision making: minimax rates, instance-dependent rates and impossibility results when data does not cover the situations of interest. (3) Complexity results: verification of networks is NP-complete, exact attention needs quadratic time under a standard hypothesis, equilibria are hard to compute. (4) Input-output lower bounds for hardware-aware algorithms (FlashAttention's memory-traffic bound, all-reduce bandwidth optimality). (5) Guarantees for components wrapped around a model (speculative decoding preserves the output distribution; randomized smoothing gives a certified radius). (6) A large list of open questions framed as "no theory yet predicts X" (scaling-law exponents, why adaptive optimizers beat plain gradient descent, a formal definition of a learned feature). From memory before searching: muP and hyperparameter transfer; Katz et al. ReLU verification NP-completeness; Cohen-Rosenfeld-Kolter smoothing; Alman-Song on attention; Leviathan and Chen on speculative decoding; Dao on FlashAttention; PPAD-completeness of Nash equilibrium.

## Sources
- S1 | https://arxiv.org/html/2604.21691 | read in full: no (read abstract, introduction, section 2.4 on hyperparameters with muP and curvature-penalized flow, and section 5, all ten open directions; skimmed the rest) | Simon et al., "There will be a scientific theory of deep learning" (learning mechanics) | new leaves: 8
- S2 | https://arxiv.org/html/2603.01309v1 | read in full: no (read the introduction, section 4.1 on tabular minimax rates, and section 13 on open problems and impossibility results in full; not sections 5 to 12 or 14) | PAC guarantees for reinforcement learning: sample complexity, coverage and structure (March 2026 survey) | new leaves: 6
- S3 | https://ar5iv.labs.arxiv.org/html/1805.09938 | read in full: no (read section 5, challenges and perspectives, in full; the title and abstract; not the survey of tools in section 4) | Leofante et al., automated verification of neural networks (2018, so dated) | new leaves: 2
- S4 | https://arxiv.org/html/2601.02907 | read in full: no (read section 3.1, section 3.3 on linear models and looped transformers, and section 4.3 on hyperparameter transfer and optimizers; not the data, alignment or inference sections in detail) | Survey of the theory and mechanism of large language models (January 2026) | new leaves: 5
- S5 | search summaries only: surveys of neural-network verification (arXiv 2206.12227, 2501.05867, 2404.08285), the RL monograph arXiv 2507.14444 and review arXiv 2302.09703 | read in full: no (search summary) | NP-completeness of ReLU verification; open problems in RL with function approximation | new leaves: 2
- Note: the verification survey S3 is from 2018 and predates current tools; the NP-completeness claim there is cited, not proved there.

## Result leaves
### R: Under the standard way of scaling a network's width, every non-trivial, non-exploding choice of how learning rate and initial size scale with width falls into one of two limits: the neural tangent parameterisation, where hidden features stay frozen, or the maximal update parameterisation (muP), where features evolve; in muP the best learning rate stays nearly constant as width grows, so it can be tuned on a small network and reused on a large one.
- topic: COMP.ai.deep-learning-theory-and-optimisation
- status: partial
- detail: Yang and Hu (Tensor Programs), reported in S1 and S4. The proof is asymptotic in width. S1 says the theory "does not fully account" for how well transfer works at finite width; Noci 2024, Ghosh 2025 and Hayou 2025 give evidence that a few spectral statistics stabilise quickly, but no theorem gives a width at which transfer holds to a stated tolerance.
- type: classification of limits with practical transfer rule
- used: learning-rate transfer in several large-model training pipelines
- mark: in source
- source: S1
### R: Quantitative hyperparameter transfer: a theorem giving, for a stated architecture and data model, the width and depth beyond which the optimal learning rate under muP is within a stated factor of its limit, and extending transfer to depth, batch size and training length.
- topic: COMP.ai.deep-learning-theory-and-optimisation
- status: open
- detail: S1 Open Direction 6 ("can we understand and eliminate all hyperparameters") and S4 section 4.3.1 (Step Law, norm transfer are empirical power-law fits). Depth scaling results exist (Yang 2023, Bordelon 2023, Dey 2025) but are asymptotic. What is missing: finite-size error bounds and handling of the batch size and number of steps.
- type: finite-size version of an asymptotic law
- used: not used
- mark: in source
- source: S1
### R: Full-batch training of real networks follows a curvature-penalised gradient flow: the trajectory is well modelled by gradient descent on the loss plus a penalty on its largest curvature (Hessian) directions, with the learning rate setting the penalty strength; a derivation exists by third-order Taylor expansion in simplified settings.
- topic: COMP.ai.deep-learning-theory-and-optimisation
- status: partial
- detail: Cohen et al. 2025 (empirical on realistic networks), Blanc 2020, Damian 2021, Li 2021 and later (proofs in simplified settings), all via S1. What is missing: a proof for realistic networks, and the extension to stochastic and adaptive optimizers (Open Direction 8).
- type: effective equation for training dynamics
- used: informs learning-rate and stability heuristics
- mark: in source
- source: S1
### R: A theory that predicts the exponents of neural scaling laws (loss as a power of model size, data and compute) from measurable properties of the data, architecture and optimiser, before training.
- topic: COMP.ai.deep-learning-theory-and-optimisation
- status: open
- detail: S1 Open Direction 7: observed exponents are not simple fractions and no framework predicts them across realistic settings. Solvable toy models (power-law spectrum kernels) give exponents in their own settings. What is missing: a model whose exponent matches measurement for language or vision data.
- type: quantitative prediction from first principles
- used: not used
- mark: in source
- source: S1
### R: A solvable model of learning that is nonlinear both in the parameters (deep dynamics, feature learning) and in the function of the data (not just a kernel or a deep linear network), general enough to treat normalisation layers, residual streams and attention.
- topic: COMP.ai.deep-learning-theory-and-optimisation
- status: open
- detail: S1 Open Direction 1. Deep linear networks and kernel methods are the two workhorses; a few special cases with both nonlinearities are known. What is missing: a unified class with a closed-form or low-dimensional description.
- type: model class
- used: not used
- mark: in source
- source: S1
### R: Whether training by gradient methods implicitly minimises a precise measure of function complexity among low-loss solutions (weight norm, circuit size, Kolmogorov complexity), and a general statement of when this holds exactly.
- topic: ACM-machine-learning
- status: open
- detail: S1 Open Direction 3. Implicit bias is characterised only in specific settings (maximum margin for linear models on separable data, rank minimisation in some matrix factorisations). What is missing: a general theorem for nonlinear deep networks.
- type: implicit-bias characterisation
- used: not used
- mark: in source
- source: S1
### R: Explain, with a proof, why adaptive optimisers (Adam, and matrix-orthogonalising ones such as Muon) train large language models faster than plain stochastic gradient descent, and predict when they fail.
- topic: COMP.ai.deep-learning-theory-and-optimisation
- status: open
- detail: S1 Open Direction 9, S4 section 4.3.2. Known pieces: Adam can fail to converge on some convex problems (Reddi, Kale, Kumar 2019, counterexample); heavy-tailed gradient noise and class imbalance explain part of the gap (Zhang 2020, Kunstner 2024); Muon is motivated by approximately block-diagonal low-rank Hessian structure and by steepest descent in the spectral norm. What is missing: a convergence theorem on realistic loss structure showing a rate advantage.
- type: optimiser comparison
- used: all large-model training uses Adam variants; Muon adopted in some runs
- mark: in source
- source: S4
### R: The linear scaling rule (double learning rate when doubling batch size) follows from treating stochastic gradient descent as a stochastic differential equation, with a square-root rule for adaptive optimisers; the best batch size trades serial time against total compute along a curve modelled as a hyperbola.
- topic: IND-16
- status: partial
- detail: Mandt 2017, Li 2019, Malladi 2022 (square-root rule), McCandlish 2018 (hyperbola), all via S1. Proofs hold in small-learning-rate limits and simplified models; the critical-batch-size curve is an empirical model. What is missing: a derivation of the frontier from the data and architecture.
- type: scaling rule
- used: batch size and learning rate selection in distributed training
- mark: in source
- source: S1
### R: Recurrent models with a fixed-size state cannot copy sequences of exponential length, which transformers can; linear recurrent models with diagonal state transitions are no more expressive than transformers (both within the circuit class TC0), while linear recurrent models with data-dependent non-diagonal transitions can exceed TC0 (under the standard conjecture that the classes differ); adding a single transformer layer to a recurrent model closes its in-context retrieval gap.
- topic: COMP.ai.deep-learning-theory-and-optimisation
- status: proven
- detail: Jelassi et al. 2024; Merrill et al. 2024; Grazzi et al. 2024; Siems et al. 2025; Wen et al. 2024; Bhattamishra et al. 2024 (bounded Dyck languages: constant-size recurrent nets but linear width for a one-layer transformer). All as reported in S4 section 3.3.1; the theorems were not read. Contradicts my belief that state-space models were simply weaker: the picture is mixed.
- type: expressivity separations between architectures
- used: motivates hybrid state-space/attention models in deployed systems
- mark: in source
- source: S4
### R: Looped transformers (one block applied repeatedly) can run programmable iterative computations, implement multi-step gradient descent in context and generalise to longer inputs, and many reasoning problems need depth rather than more parameters, so a looped model with far fewer parameters matches a deeper one.
- topic: COMP.ai.deep-learning-theory-and-optimisation
- status: partial
- detail: Giannou 2023, Gatmiry 2024, Saunshi 2025 and others via S4 section 3.3.2; theory plus small-scale experiments, with scaled looped models (3.5 billion parameters) reported. What is missing: a complete characterisation of which tasks are depth-limited and a guarantee of trainability.
- type: depth versus parameters tradeoff
- used: first scaled looped language models
- mark: in source
- source: S4
### R: The minimax sample complexity of finding an epsilon-optimal policy in an episodic finite Markov decision process with S states, A actions and horizon H is of order S A H^3 / epsilon^2 up to logarithmic factors, matched by upper and lower bounds; with instance-dependent gaps the rate can be replaced by a sum over states of visit probability times inverse squared action gaps.
- topic: COMP.ai.reinforcement-learning-and-planning
- status: proven
- detail: Domingues et al. (lower bounds) and Zhang et al. (optimal dependence) for the minimax rate; Wagenmaker et al. and Tirinzoni et al. for the gap-weighted rate (S2 section 4). Rates for structured models have higher horizon exponents (H^4 for linear, H^4 to H^6 for kernel), so tightness is open there.
- type: tight minimax bound
- used: tabular benchmark for all theory
- mark: in source
- source: S2
### R: Extend instance-dependent (gap-weighted) sample complexity from tabular reinforcement learning to linear and low-rank models, with gaps defined through the eigenstructure of the feature design matrix so that one-hot features recover the tabular bound.
- topic: COMP.ai.reinforcement-learning-and-planning
- status: open
- detail: S2 section 13.1. The difficulty is that gaps are per state in the tabular case but per direction in feature space with function approximation.
- type: instance-dependent rates
- used: not used
- mark: in source
- source: S2
### R: Uniform-PAC guarantees for reinforcement learning with kernel value functions under a condition that can be verified from data (a test for Bellman completeness), with sample complexity of order effective dimension times poly(H) over epsilon^2; and a matching lower bound plus the true horizon exponent (currently anywhere from H^4 to H^6 in upper bounds).
- topic: COMP.ai.reinforcement-learning-and-planning
- status: open
- detail: S2 sections 13.1 and 13.2. Completeness can be tested for linear classes but there is no analogue for kernels. Lower bounds are largely absent because kernel smoothness blocks the usual combinatorial hard instances.
- type: verifiable assumptions and tight rates
- used: not used
- mark: in source
- source: S2
### R: Polynomial-time reinforcement learning that degrades gracefully when the low-rank or latent-state structure holds only approximately, with rates polynomial in rank, horizon and 1/epsilon and a penalty that shrinks with the approximation error rather than staying as an additive floor.
- topic: COMP.ai.reinforcement-learning-and-planning
- status: open
- detail: S2 section 13.2, first frontier problem. Existing guarantees assume exact rank or exact decodability; computational efficiency of joint representation and policy learning is unclear even in benign cases.
- type: robust version of a structured-model guarantee
- used: not used
- mark: in source
- source: S2
### R: Offline reinforcement learning with simultaneous model misspecification and partial coverage: a sharp characterisation of how approximation error, sample size and concentrability jointly set the achievable policy quality, with tractable pessimistic algorithms robust to both.
- topic: COMP.ai.reinforcement-learning-and-planning
- status: open
- detail: S2 section 13.2. Each of the three error sources is handled alone; misspecification changes which states matter, so the effects are coupled.
- type: three-way tradeoff
- used: not used
- mark: in source
- source: S2
### R: Without a bound on how well the logged data covers the states the target policy visits, consistent policy improvement from offline data is impossible; the correct output is an interval estimate of policy value. Likewise kernel reinforcement learning without Bellman completeness cannot have PAC guarantees in general (aliasing of value functions), and agnostic learning with unrestricted function classes is information-theoretically possible but computationally unlikely to be polynomial.
- topic: COMP.ai.reinforcement-learning-and-planning
- status: proven
- detail: S2 section 13.3 states these as impossibility results (cited, not reproved in the part read). Directly relevant to learning controllers that must stay safe on states the data never showed.
- type: impossibility results for learning from data
- used: justifies off-policy evaluation intervals
- mark: in source
- source: S2
### R: Deciding properties of ReLU networks (for example, whether any input in a box yields output above a threshold) is NP-complete, so sound, complete and terminating verification of arbitrary networks cannot be polynomial unless P equals NP; incomplete verifiers trade precision for scale.
- topic: COMP.ai.verification-and-robustness-of-neural-ne
- status: proven
- detail: Katz et al. 2017 (Reluplex), cited in S3 and the search summaries of S5. The theorem does not say which families (for example networks with structured inputs or small width) are tractable.
- type: hardness
- used: motivates incomplete verifiers and specialised solvers
- mark: in source
- source: S5
### R: A verifier that proves a stated input-output property for production-size networks (millions to billions of parameters, with attention and normalisation layers) with a bound on the gap between proved and true worst case, built on structure (layered graph, parameter sharing, decomposition into critical parts).
- topic: COMP.ai.verification-and-robustness-of-neural-ne
- status: open
- detail: S3 section 5 names scalability versus precision as the second main challenge and says tools hardly scale to networks with millions of parameters; verification as a hybrid reasoning problem. S3 is from 2018; newer incomplete verifiers scale further (not read here). What is missing: bounds on the loss of precision at scale and handling of non-piecewise-linear layers.
- type: scalable certification
- used: small controller and classifier verification
- mark: in source
- source: S3
### R: Randomized smoothing certifies that a classifier's answer cannot change within an L2 ball of radius sigma times the inverse normal distribution at the top-class probability, and this radius is tight for the smoothed classifier; for the L-infinity norm, smoothing cannot certify radii that grow with dimension as needed.
- topic: COMP.ai.verification-and-robustness-of-neural-ne
- status: proven
- detail: Cohen, Rosenfeld, Kolter 2019 for the L2 radius; later work (Yang et al. 2020, Blum et al. 2020, from memory) for the L-infinity barrier. Own, not read in this pass. What is missing: a certification method that is tight for other norms and cheap at inference.
- type: certified radius with matching barrier
- used: certified classifiers in research; costly at inference
- mark: own
- source: prior
### R: Exact attention cannot be computed in time n^(2 - eps) for sequence length n and head dimension above order log n unless the strong exponential time hypothesis fails, whereas approximating attention to additive error 1/poly(n) takes almost linear time when the entries of the query, key and value matrices are bounded by o(sqrt(log n)).
- topic: INF-15
- status: proven
- detail: Keles, Wijewardena, Hegde 2023 and Alman, Song 2023 (own, from memory). Conditional on a hypothesis. What is missing: whether the bounded-entry regime is realistic for trained models.
- type: conditional hardness with a matching easy regime
- used: justifies approximate and linear attention research
- mark: own
- source: prior
### R: Exact attention needs on the order of N^2 d^2 / M reads and writes of slow memory for sequence length N, head dimension d and fast memory size M, for all M between d and N d; the tiled FlashAttention algorithm meets this bound.
- topic: INF-11
- status: proven
- detail: Dao et al. 2022 (own, from memory). Applies to exact attention on a two-level memory model; says nothing about multi-level or distributed memory.
- type: input-output complexity, matching algorithm
- used: FlashAttention is default in training and serving stacks
- mark: own
- source: prior
### R: Speculative decoding (a small model proposes tokens, the large model accepts or corrects them with a modified rejection rule) produces exactly the large model's output distribution, and the expected speedup is given by a closed formula in the acceptance rate and proposal length.
- topic: INF-15
- status: proven
- detail: Leviathan, Kalman, Matias 2023 and Chen et al. 2023 (own, from memory). Exact equality of distributions holds in exact arithmetic; floating-point differences between batch shapes break bit-identity.
- type: lossless acceleration with a proof
- used: widely deployed in serving
- mark: own
- source: prior
### R: Ring all-reduce is bandwidth-optimal for summing a vector across p machines (each machine sends and receives 2(p-1)/p of the data size, matching a lower bound), but on realistic hierarchical topologies the optimal schedule that avoids congestion is not known in general.
- topic: IND-16
- status: partial
- detail: Patarasuk and Yuan 2009 for the optimal bandwidth on trees and rings (own, from memory). What is missing: provably congestion-free collective schedules on oversubscribed or optical topologies.
- type: optimal collective with a missing generalisation
- used: all large-scale training communication
- mark: own
- source: prior
### R: Computing a Nash equilibrium of a finite game (even two players) is complete for the class PPAD, so no polynomial algorithm is expected, while no-regret learning dynamics converge in time-average to the set of coarse correlated equilibria at a rate of order 1/sqrt(T).
- topic: COMP.ai.multi-agent-systems
- status: proven
- detail: Daskalakis, Goldberg, Papadimitriou 2006; Chen, Deng 2006; no-regret convergence is classical (own, from memory). Says nothing about learning agents that must stay inside hard safety constraints while learning.
- type: hardness plus convergent weaker solution concept
- used: self-play training and market design
- mark: own
- source: prior
### R: Learning agents (fleets of controllers) that provably satisfy hard safety constraints during learning and when conditions shift, with a regret or sample bound that accounts for the constraint cost.
- topic: COMP.ai.multi-agent-systems
- status: open
- detail: Single-agent safe exploration has guarantees under known-constraint or Lipschitz assumptions (own, from memory); for multiple interacting agents with shared constraints no general guarantee is known to me. The impossibility result in S2 (no guarantee on uncovered states) bounds what any data-driven method can promise.
- type: constrained learning guarantee
- used: not used
- mark: own
- source: prior
### R: Relative pose of two calibrated cameras from five point correspondences has at most ten solutions, found by a degree-ten polynomial; classifying which point-and-line configurations (minimal problems) in several views admit finitely many reconstructions, and their solution counts, is partly done by computer algebra.
- topic: COMP.ai.computer-vision
- status: partial
- detail: Nister 2004 for the five-point algorithm (own, from memory); classification of minimal problems by Kileel, Duff, Fabbri, Kohn, Pajdla and others (own, from memory, not read). What is missing: a complete classification and solvers that are numerically stable at video rate.
- type: algebraic classification with solver
- used: structure-from-motion pipelines use five-point solvers inside robust fitting
- mark: own
- source: prior
### R: Formal definition of a feature learned by a neural network, grounded in first principles, such that linear representability, sparsity, locality and compositionality (the assumptions of mechanistic interpretability) can be stated and tested.
- topic: ACM-artificial-intelligence
- status: open
- detail: S1 Open Direction 4. Links the "rich versus lazy" picture of feature learning, which is precise but not semantically meaningful, with the circuits picture, which is meaningful but not precise.
- type: definition
- used: not used
- mark: in source
- source: S1

## Link hints
- muP learning-rate transfer with V-216: a proved width limit is a start on a training run that does not diverge with no per-model sweeps.
- Finite-size hyperparameter transfer (open) with V-216: exactly what is missing for a rule instead of a sweep.
- Curvature-penalised flow with V-216: explains loss spikes through curvature growth (progressive sharpening); a bound would give a stability rule.
- Speculative decoding exactness with V-217: output identical to the large model, but batch-shape dependent rounding is the missing piece for bit-identical service.
- Attention conditional hardness and bounded-entry easy regime with V-219: says when approximation can be cheap and when quantisation range matters.
- FlashAttention I/O bound with V-215: the memory-traffic model that low-precision kernels would sit inside.
- ReLU verification NP-completeness with V-222: hardness barrier plus the open scalable-certification leaf.
- Randomized smoothing with V-223: certified radius that costs accuracy and has an L-infinity barrier.
- Offline RL coverage impossibility with V-225: bounds what safe learning fleets can promise from logged data.
- Offline RL coverage impossibility with V-421: certificates for image-based controllers cannot exceed what the data covers.
- Ring all-reduce optimality with V-070: starting point for congestion-free collective schedules.
- Nash PPAD-hardness and no-regret convergence with V-225: what fleets of learners can and cannot be made to converge to.
- Linear scaling rule and critical batch size with V-064: both are resource-tradeoff laws with partial proofs, relevant to scheduling jobs under uncertainty.
- Recurrent versus transformer expressivity with V-283: stated, checkable meanings for programs on unusual architectures.

## Impressions
Most of the clean statements are in two places: sample-complexity theory (tight rates and impossibility results for learning from fixed data) and complexity-theoretic hardness (verification, attention, equilibria). The deep-learning "open directions" (S1) are mostly not yet precise enough to be checked by machine; the exceptions are finite-size versions of existing asymptotic theorems (muP transfer error, curvature-penalised flow for realistic nets) and the RL problems in S2 section 13, which are stated with explicit target rates. The impossibility results transfer to any capability that promises behaviour from data alone (V-225, V-421).

## Not covered
Generalisation theory (PAC-Bayes, double descent), diffusion-model sampling (held as STA-003), formal results about alignment and reward modelling, planning with large language models, knowledge-representation reasoning complexity, computer-vision geometry beyond one example, mechanistic interpretability results, and the data and alignment sections of S4.
