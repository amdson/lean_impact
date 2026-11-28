# COMP.ai: Artificial intelligence and machine learning (value pass)

## Before reading
This subfield builds, runs and designs: the numerical machinery that trains and serves large neural networks (number formats, optimiser and scaling rules, compilers, GPU kernels, serving schedulers, accelerator chips including analog and spiking ones), tools that check what a trained network does (verifiers, certified training), and decision systems (reinforcement learning, planning, multi-agent coordination). The money sits in compute: frontier training runs cost hundreds of millions of dollars, inference serving is a recurring cost of tens of billions a year across the industry, and every percentage of wasted compute (restarts after divergence, hand tuning, over-provisioned precision) is a direct cost. Welfare sits in safety-critical use (aircraft collision avoidance, driving, medical devices), where a learned component currently cannot be certified. Stalled, abandoned or laboratory-only capabilities I can think of, topic by topic. Machine-learning frameworks and compilers (INF-11): one model that gives the same numbers on every chip; compilers that provably preserve a model's behaviour; automatic placement across thousands of chips with no hand work. Training at scale (IND-16): 4-bit or 8-bit training that is as stable as 16-bit; training that never diverges and needs no learning-rate sweeps; training that survives silent hardware faults; analog in-memory and spiking chips that match digital accuracy; optical neural networks. Inference serving (INF-15): bit-reproducible output regardless of load; lossless compression of models with a known error bound; speculative decoding with exact distribution (works). Deep learning theory: hyperparameter settings that transfer across scale (partly works, called muP); predicting loss before training. Verification (COMP.ai.verification-and-robustness): verifying large networks (VGG, ImageNet scale) and non-classification tasks; certified robust training that does not halve accuracy; verification that is itself sound under floating-point rounding. Reinforcement learning and multi-agent: learning policies that obey hard constraints during learning and deployment; sim-to-real transfer with guarantee; coordination of fleets and traffic lights at city scale. Knowledge representation: neuro-symbolic systems where the symbolic part is checked against the network (mostly toy). Computer vision and language: little designed structure here beyond the above.

## Sources
- S1 | https://arxiv.org/pdf/2405.18710 (Lee et al., "To FP8 and Back Again") | read in full: yes (text extracted from the PDF and read through, appendix skimmed) | Authors say current FP8 recipes are not robust enough to be cost-effective: they narrow the range of learning rates and data quality that train stably, hidden instabilities appear late (after 200 billion tokens), and one cannot know whether a run matches 16-bit without also running 16-bit. They also found that even ordinary 16-bit training diverged in about 10% of seeds on a small model. They frame this as a numerical-design problem (which bits, which scaling), partly hardware (NVIDIA tensor cores lack stochastic rounding and use 14-bit accumulation). | new leaves: 2
- S2 | https://arxiv.org/pdf/2301.05815 (Brix, Müller, Bak, Johnson, "First Three Years of VNN-COMP") | read in full: yes | Authors list four open challenges: small weakly regularised networks are still intractable; precise methods do not scale to small ResNets or CIFAR-100 because branch-and-bound cost grows exponentially with split depth; large networks (VGG-16, ImageNet) need memory-efficient implementations; non-classification tasks are underexplored. Also: almost no tool is sound under floating-point arithmetic; provably robust training "still suffers severely degraded standard accuracy"; best tools need expert per-benchmark tuning of many hyperparameters. Algorithmic and design questions, not physics. | new leaves: 3
- S3 | https://arxiv.org/pdf/2608.14376 (Zhao et al., "CoRun") | read in full: yes (abstract, introduction, design and kernel-invariance sections; evaluation tables skimmed) | Authors: LLM output differs for the same prompt and seed because GPU kernels choose tiling and summation order by batch shape and floating-point addition is not associative; known fixes (batch-invariant kernels) cost more than 2x latency and up to 74% throughput. Their fix reschedules rather than rewrites kernels, so the full invariance property has no cheap general design yet. Pure software design question. | new leaves: 1
- S4 | https://arxiv.org/pdf/2407.02353 (Roadmap to Neuromorphic Computing with Emerging Technologies) | read in full: no (neuromorphic and in-memory-computing challenge sections, 3.1 and 3.2, read in full; device chapters searched) | Authors: training and running powerful spiking systems directly on the hardware is the main open problem (conversion from ordinary networks loses accuracy); emerging devices are mostly shown at single-device or small-array level; device non-idealities (drift, variability, 8 to 16 conductance levels, endurance) hurt accuracy; need co-design of materials, circuits, architecture and algorithms and a common benchmark framework; they estimate ten years or more. Mixed: device physics plus an algorithm and co-design gap. | new leaves: 2
- S5 | search summaries only (not opened): FP4 training papers (arXiv 2505.19115, 2510.04212), muP/EleutherAI, Thinking Machines batch-invariance, "Mind the Gap" cross-accelerator inconsistency (arXiv 2511.11601), certified-training paradox (arXiv 2102.06700), MARL deployment surveys (arXiv 2507.10142, 2508.20315) | read in full: no | Training instability from low precision, from the forward/backward scale mismatch; muP removes hyperparameter choice as an instability source but not numerical instability; cross-vendor accelerators disagree on about 1% of models, blamed on immature compiler stacks; certified training: best accuracy about half of standard on CIFAR-10; MARL: sim-to-real gap and shifting populations. | new leaves: 4

## Value leaves
### V: Training large language models in 4-bit or 8-bit arithmetic that is as stable as 16-bit, with settings chosen by a rule instead of by trial
- topic: IND-16
- wants: frontier labs and cloud providers training models; chip makers
- state: works at toy scale
- worth: speculative: training is a large share of AI capital spending (tens of billions of dollars a year for the industry); halving the bits per number roughly doubles matrix throughput per chip, so even a third of that saved is billions a year. Cost framing is in S1 ("our concern is whether it is profitable").
- model: designed
- obstacles: narrow range of stable learning rates and data quality (design: scaling and rounding rule); late-emerging instability invisible in early loss curves (design); gradient quantisation and forward/backward scale mismatch (design); hardware lacks stochastic rounding and has 14-bit accumulators (hardware design, changeable). Attributed by S1 authors to the recipes, not physics.
- practice: DeepSeek-V3 wrote custom kernels with fine-grained scaling and periodic 32-bit accumulation; labs run small-scale ablations and babysit runs with restarts. Works but each recipe is hand-tuned and re-validated at scale.
- math: an error-propagation bound for a block-scaled number format through training dynamics that says which learning rates and scale granularity stay stable.
- mark: in source
- source: S1

### V: A training run that provably does not diverge: loss spikes and restarts eliminated, with no per-model learning-rate sweeps
- topic: COMP.ai.deep-learning-theory-and-optimisation
- wants: every group training large models; lowers hidden cost of failed runs
- state: stalled
- worth: speculative: S1 measured about 10% of seeds diverging even in standard 16-bit training of a small model; failures and restarts at large scale waste weeks of cluster time, plausibly several percent of training budgets (billions of dollars industry-wide).
- model: designed
- obstacles: muP-type parametrisations fix hyperparameter and feature-learning stability but not numerical stability (EleutherAI, u-muP authors, from search summaries); loss landscape sharpness only measurable after the fact (S1). Design question: the training procedure is a specified algorithm, the instability is a property of that algorithm plus rounding.
- practice: tuning small proxy models and transferring settings, loss-spike skipping, restarting from checkpoints, query-key normalisation. Delivers much, but not guarantees; frontier teams report spikes still happen.
- math: a Lyapunov-style stability condition for the optimiser plus attention plus finite-precision arithmetic system that is checkable from the architecture description.
- mark: in source
- source: S1, S5

### V: A language-model service that returns the same answer to the same prompt on any day, load or hardware, at full speed
- topic: INF-15
- wants: model evaluators, regulated users (medicine, law, finance), developers debugging agent pipelines, reinforcement-learning trainers who need training and serving to match
- state: works at cost
- worth: speculative: batch-invariant serving costs 2x latency or up to 74% throughput (S3), so removing that cost is worth tens of percent of serving compute on deployments that need it; reproducibility also shortens debugging of AI products. Distinct from the already-held rerun-and-compare check: here the output itself becomes stable so no rerun is needed.
- model: designed
- obstacles: floating-point addition order depends on batch shape and tile choice (design); changing the number of GPUs in parallel still changes results and is called open (from search summary of arXiv 2511.17826); cross-vendor differences (design). Authors of S3 attribute it to kernel design.
- practice: batch-invariant kernels (2x slower), isolated-prefill scheduling (CoRun, 15 to 324% faster than that), temperature zero (does not suffice).
- math: a reduction-order-independent exact or error-free accumulation scheme (a fixed-point or compensated summation with proved bit-exactness) cheap enough for tensor cores.
- mark: in source
- source: S3

### V: One trained model that gives the same behaviour on every vendor's chip and every compiler version, certified at compile time
- topic: INF-11
- wants: companies deploying models to phones, cars and several cloud chips; chip start-ups needing customers to switch
- state: stalled
- worth: speculative: porting and re-validating models across accelerators is a main cost of leaving a single dominant vendor; the market for non-dominant accelerators is tens of billions of dollars a year.
- model: designed
- obstacles: compiler optimisations reorder arithmetic; vendor kernels differ (design); about 1% of synthesised variant models disagree across five accelerators, blamed on immature compiler stacks (S5, search summary); no accepted way to say how much deviation is acceptable for a given model (design).
- practice: differential testing across devices, per-model re-validation by hand.
- math: a compiler-pass equivalence proof framework that bounds output deviation as a function of the model's sensitivity (a certified tolerance), rather than bit equality.
- mark: in source
- source: S5

### V: Post-training compression of a large model to 4 bits or less with a known worst-case output error, instead of benchmark testing after the fact
- topic: INF-15
- wants: inference providers; on-device deployment
- state: works at cost
- worth: speculative: inference serving is a recurring cost of tens of billions a year; compression gains of 2x to 4x per chip are already taken by testing, so the gain is marginal assurance and the last bit-width; moderate value.
- model: designed
- obstacles: sensitive layers (language-model head, attention outliers) found only by trial (S1 shows the head is highly sensitive); error accumulates over layers and over generated tokens (design).
- practice: calibration sets and benchmark suites; works well for 8 and 4 bit; failures show up on rare inputs.
- math: layer-wise error propagation bounds that compose through attention and softmax, giving a per-layer bit allocation.
- mark: own
- source: prior

### V: Analog in-memory chips that run large-model inference at a tenth of the energy, with accuracy predicted from the design before fabrication
- topic: IND-16
- wants: data-centre inference operators, edge devices
- state: works at toy scale
- worth: speculative: inference energy is a leading data-centre cost; IBM's 14 nm prototype reported about 14x better performance per watt on a benchmark (search summary), a tenfold energy cut over a good fraction of inference would be billions of dollars a year.
- model: fitted (device noise and drift are fitted from measurements); the circuit and compiler layer is designed
- obstacles: conductance drift and variability, 8 to 16 levels per device, limited endurance (S4: physics/materials), but S4 also says co-design of algorithms and architecture is needed and that non-matrix operations must be done on digital units (design); no unified design-automation tools (search summary).
- practice: noise-aware training and per-chip calibration; works for small fixed networks.
- math: error budgets that compose device noise through a whole transformer, plus a mapping of weights to arrays that minimises worst-case error.
- mark: in source
- source: S4, S5

### V: Spiking (event-driven, brain-like) chips that can be trained directly on the chip and match ordinary networks at a fraction of the power
- topic: IND-16
- wants: edge and sensing devices, robots; low-power AI
- state: stalled
- worth: speculative: decades of promise with no mass-market product; if it worked, the low-power edge AI market is tens of billions of dollars.
- model: fitted
- obstacles: authors of S4 name training directly on neuromorphic hardware as the main unsolved problem (conversion from ordinary networks always loses accuracy, an algorithm/design question); devices only shown at single-device level and need up to ten years (physics/experiment); no common benchmarks or killer application (ecosystem).
- practice: train an ordinary network and convert; small demonstrations on Intel Loihi and similar.
- math: a training rule for spiking networks with a convergence guarantee under device quantisation, i.e. local learning rules proved equivalent to gradient descent to within a bound.
- mark: in source
- source: S4

### V: Neural-network verifiers that handle production-size networks (image-recognition scale, segmentation, perception stacks) and are themselves correct under rounding
- topic: COMP.ai.verification-and-robustness-of-neural-ne
- wants: aircraft, automotive and medical-device makers needing certification of learned components; regulators
- state: stalled
- worth: speculative: certification of learned perception is a gate on autonomous driving and on learned avionics; the value of removing that gate is in the tens of billions of dollars, but depends on regulators accepting such proofs.
- model: designed (the network is a fixed function; its weights are the model)
- obstacles: S2 authors: branch-and-bound cost grows exponentially in split depth, precise methods do not reach small ResNets on CIFAR-100, memory limits at VGG-16 and ImageNet, non-classification tasks underexplored, floating-point soundness absent from almost all tools, results depend on expert per-benchmark tuning. All algorithmic.
- practice: adversarial attack testing and statistical evaluation, which find failures but cannot certify; verification used for small controllers (ACAS Xu).
- math: tighter abstractions with linear-in-depth cost, proof certificates checkable in floating point, specifications that are meaningful beyond tiny perturbation balls.
- mark: in source
- source: S2

### V: Networks trained to be provably robust without losing half their accuracy
- topic: COMP.ai.verification-and-robustness-of-neural-ne
- wants: safety-critical users; the other half of the verification problem
- state: stalled
- worth: speculative: if certified accuracy matched standard accuracy, verification of leaf above becomes routine; same gate as above.
- model: designed
- obstacles: S2 authors: provably robust training "still suffers severely degraded standard accuracy". The ETH paper (S5, search summary) attributes it to training dynamics of the relaxation (continuity, sensitivity), where tighter relaxations train worse; a 2024 paper says best certified accuracy on CIFAR-10 is about half of standard. Design question; some argue part of the gap is intrinsic (Bayes error).
- practice: interval-bound training; adversarial training with empirical tests, which gives no certificate.
- math: a training objective whose certification relaxation is both tight and smooth, or a Lipschitz-constrained architecture family proved expressive enough.
- mark: in source
- source: S2, S5

### V: Detecting silently corrupted arithmetic during large training runs cheaply, so that a faulty chip does not poison a month-long run
- topic: IND-16
- wants: labs running tens of thousands of chips; chip vendors
- state: works at toy scale
- worth: speculative: large operators report silent data corruption as a known cause of training failures; a corrupted run can waste weeks of a cluster costing tens of millions of dollars. Not the held "rerun to check" idea, because rerunning doubles cost.
- model: designed
- obstacles: matrix multiplication checksums exist but their error threshold under low precision is hard to set (design); overhead (design).
- practice: periodic checkpoint comparison, loss monitoring, hardware burn-in tests, bad-node screening.
- math: algorithm-based fault tolerance (checksum encodings of matrix products) with proved detection thresholds in reduced-precision floating point.
- mark: own
- source: prior

### V: Fleets of learning agents (traffic lights, warehouse robots, grid devices) that obey hard safety constraints while they learn and when conditions shift
- topic: COMP.ai.multi-agent-systems
- wants: cities, logistics operators, grid operators
- state: stalled
- worth: speculative: congestion costs and logistics are hundreds of billions of dollars; adaptive control of signals alone is a multi-billion-dollar gain if deployed.
- model: fitted (traffic and environment models are fitted); the controller is designed
- obstacles: surveys (S5, search summaries) blame sim-to-real gap, shifting agent populations, communication loss, and lack of safety assurance. Partly modelling (experimental), partly design (no guaranteed constraint satisfaction during exploration).
- practice: fixed-time or rule-based adaptive control (SCATS, actuated signals) dominate; learned policies run as pilots.
- math: shielded or constrained multi-agent policy optimisation with a worst-case violation bound under bounded model mismatch.
- mark: in source
- source: S5

## Impressions
The strongest pattern is that the field's designed substrate (number formats, summation order, tile choices, compilers) is not specified precisely enough for anything to be proved, so every capability above is protected by testing at small scale and hand-tuned recipes. The three numerical leaves (stable low-precision training, no-divergence training, reproducible serving) share one root: floating-point rounding interacting with a designed algorithm. A single good result about error propagation through a transformer with a given number format would unlock several leaves at once. The verification leaves are the clearest case of a field blaming the design: the competition report itself lists algorithmic walls. Where mathematics would clearly not help: analog and spiking chips are limited by device physics, and the sim-to-real gap in multi-agent control is mostly about the world model. Surprise: even 16-bit standard training diverged on about 10% of seeds in one small experiment, suggesting that "works at scale" rests on tuning.

## Not covered
Computer vision and natural language processing as application areas; knowledge representation and neuro-symbolic systems (nothing concrete beyond toy scale surfaced); optical neural networks; scaling-law prediction; distributed-training communication and parallelism placement; model-merging and data-pipeline design. Eight further searches returned summaries only; the S5 items were not opened.
