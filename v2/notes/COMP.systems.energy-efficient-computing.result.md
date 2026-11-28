# COMP.systems.energy-efficient-computing: Energy-efficient computing (result pass)

## Before reading
Theory on the energy of computing comes in two families that rarely meet. The first is algorithmic: how to schedule work and set processor speed, sleep states and server counts when energy is a convex function of speed (power equal to speed to the power alpha, alpha between 1 and 3), with exact algorithms, competitive ratios for online use, hardness and approximation results. The second is physical: the thermodynamic cost of logical operations (Landauer's bound of kT ln 2 per erased bit, reversible and adiabatic logic, finite-time costs), which lives in statistical physics. A third thread, online convex optimisation with switching costs, supplies the mathematics for right-sizing servers and storage. Held already and not repeated: reversible logic synthesis and reversible simulation time-space tradeoff (Bennett); adiabatic charging; fault-tolerant circuits from noisy gates; scheduling results in general (shortest remaining processing time, Gittins). From memory before reading: the Yao-Demers-Shenker algorithm and the online algorithms Average Rate, Optimal Available, BKP and qOA; sleep states and race-to-idle; strong NP-hardness of multiprocessor speed scaling without migration; flow time plus energy; the Landauer bound and its finite-time corrections; dynamic right-sizing of data centres; chasing convex bodies.

## Sources
- S1 | https://arxiv.org/pdf/1407.7654 (Bampis, Letsios, Lucarelli, "Speed-scaling with no Preemptions", 2014) | read in full: no (abstract, introduction with the whole related-work survey, conclusion; the algorithms and proofs not read) | non-preemptive energy-minimising scheduling: what is known about complexity and approximation | new leaves: 3
- S2 | https://arxiv.org/pdf/1303.0377 (Kumar and Shannigrahi, "New Online Algorithm for Dynamic Speed Scaling with Sleep State", 2013) | read in full: no (abstract, introduction including section 1.1 start, conclusion; analysis not read) | online algorithms for speed scaling with a sleep state and their competitive ratios | new leaves: 3
- S3 | https://arxiv.org/pdf/0902.1260 (Chan, Edmonds, Lam, Lee, Marchetti-Spaccamela, Pruhs, "Nonclairvoyant Speed Scaling for Flow and Energy", STACS 2009) | read in full: no (abstract, introduction, the final lemma of the lower bound, conclusion; main algorithm analysis not read) | speed scaling when job sizes are unknown | new leaves: 1
- S4 | https://arxiv.org/pdf/1905.05669 (Wolpert, "Stochastic thermodynamics of computation", J. Phys. A, 2019, revised 2025, 113 pages) | read in full: no (abstract page, introduction sections A to C in full, the start of section XI on reversible circuits, section XVI on future directions in full; the technical sections II to X and XII to XV not read, only their roadmap summary) | the physical cost of computation, circuits, automata, Turing machines | new leaves: 6
- S5 | https://arxiv.org/abs/1905.11968 and https://arxiv.org/abs/1811.00999 (Sellke, "Chasing Convex Bodies Optimally"; Bubeck, Klartag, Lee, Li, Sellke, "Chasing Nested Convex Bodies Nearly Optimally") | read in full: no (abstracts only, fetched through the arXiv programming interface) | online chasing of convex sets, the basis of right-sizing with movement costs | new leaves: 1
- (own recollection, no page read: leaves marked prior)

## Result leaves
### R: Offline energy-optimal speed scaling for one processor with preemption: given jobs with release times, deadlines and work, and power equal to speed to the power alpha, the schedule that minimises total energy is computed in polynomial time (Yao, Demers and Shenker 1995; running time n cubed, later n squared log n) by repeatedly finding the interval of highest work density, running it at that constant speed, and removing it.
- topic: COMP.systems.energy-efficient-computing
- status: proven
- detail: S2 introduction. Run constant speed within each critical interval is optimal because the power function is convex. Missing: a polynomial algorithm for the same problem when only a finite set of speeds is available together with realistic transition costs; the extension with sleep states (see below).
- type: exact algorithm for a designed schedule
- used: used as the optimum against which online policies are measured
- mark: in source
- source: S2

### R: Online speed scaling for deadlines (jobs revealed at release): the algorithm Average Rate is at most 2 to the power (alpha minus 1) times alpha to the power alpha competitive; Optimal Available (recompute the optimal schedule of the unfinished work whenever a job arrives) has competitive ratio exactly alpha to the power alpha (Bansal, Kimbrel, Pruhs); the algorithm BKP is 2 times (alpha over alpha minus 1) to the alpha times e to the alpha competitive, which is better for large alpha; qOA, which runs q times faster than Optimal Available with q equal to 2 minus 1/alpha, is better for small alpha.
- topic: COMP.systems.energy-efficient-computing
- status: partial
- detail: S2 introduction (statements of the ratios). Missing: matching lower and upper bounds for the actual exponents in use (alpha near 3 for modern chips, and as low as 1.1 to 1.7 measured, per S1); I recall the best lower bound is exponential in alpha too, but did not check the gap.
- type: competitive ratio of online algorithms
- used: not used in operating systems directly; real governors are heuristic
- mark: in source
- source: S2

### R: Speed scaling with a sleep state: when a processor consumes speed to the alpha plus a constant g while active, zero while asleep, and needs a wake-up energy L, the algorithm SqOA (Kumar and Shannigrahi 2013) has competitive ratio the larger of 4 and 2 plus (2 minus 1/alpha) to the alpha times 2 to the (alpha minus 1), which beats the earlier best (the larger of 4 and 2 plus alpha to the alpha, Han et al.) for every alpha of at least 3.
- topic: COMP.systems.energy-efficient-computing
- status: partial
- detail: S2 abstract and conclusion. Missing: any lower bound close to these upper bounds; analysis on several processors and under a maximum-speed limit (named by the authors as future work). The "race to idle" setting (Albers and Antoniadis 2012) is referenced; I recall the complexity of the offline problem with a sleep state was open at that time (not verified).
- type: online algorithm with competitive ratio
- used: not used outside the field
- mark: in source
- source: S2

### R: Non-preemptive speed scaling is hard: for one processor, minimising energy when jobs may not be interrupted is strongly NP-hard (Antoniadis and Huang), with approximation ratios of (1 plus epsilon) to the alpha times a generalised Bell number B-alpha for the single-processor case and about B-alpha times (1+epsilon)(1 + w_max over w_min) to the alpha for several processors, where the ratio depends on the spread of job sizes; for jobs of equal work an exact polynomial algorithm exists (dynamic programming); for agreeable jobs (earlier release means earlier deadline) the preemptive optimum is already non-preemptive.
- topic: COMP.systems.energy-efficient-computing
- status: partial
- detail: S1 introduction and related work. Also stated there: with preemption but without migration between processors the problem is strongly NP-hard even with equal release dates and deadlines (with a polynomial-time approximation scheme in that special case), while with migration it is polynomial for identical processors. Missing: a constant-factor approximation for non-preemptive scheduling on several processors, and hardness-of-approximation results (both listed as open by the authors).
- type: hardness and approximation classification
- used: not used outside the field
- mark: in source
- source: S1

### R: Non-preemptive multiprocessor speed scaling has no known constant-factor approximation, and no non-approximability result is known for it.
- topic: COMP.systems.energy-efficient-computing
- status: open
- detail: Stated as the challenging open question in the conclusion of S1 (2014); not checked whether later work settled it. What would be needed: either an algorithm whose energy is at most a constant times the optimum for every number of processors and every job set, or a proof that none exists unless a standard conjecture fails.
- type: open approximation problem
- used: not applicable
- mark: in source
- source: S1

### R: Speed scaling when the work of a job is unknown (nonclairvoyant) with the objective total flow time plus energy: there is an algorithm that is O(alpha cubed) competitive for power equal to speed to the alpha, every nonclairvoyant algorithm has ratio at least alpha to the one third minus epsilon, and for some power functions that grow quickly enough no nonclairvoyant algorithm is O(1) competitive, in contrast to the clairvoyant case where a 3-competitive policy exists for essentially every power function.
- topic: COMP.systems.energy-efficient-computing
- status: partial
- detail: Chan, Edmonds, Lam, Lee, Marchetti-Spaccamela, Pruhs 2009. For the cube-root rule (power equal to speed cubed, which is the case of interest for processors) the ratio obtained is high; reducing it is the stated open problem, and an analysis of the natural policy (shortest elapsed time first for job choice with speed set above the number of active jobs) is missing because no suitable potential function is known.
- type: competitive ratio with impossibility
- used: not used outside the field
- mark: in source
- source: S3

### R: Any logically irreversible function, including erasing a bit, can be implemented by a physical process with zero entropy production (thermodynamically reversibly) when the process is designed for the actual distribution of its inputs, and this holds even for universal Turing machine input-output maps; the unavoidable cost of Landauer's bound appears only when the process is run on a distribution it was not designed for, as a "mismatch cost" equal to the drop in the divergence between the true and the design distributions.
- topic: COMP.systems.energy-efficient-computing
- status: proven
- detail: S4 introduction (the first statement, in the reviewer's words: erasing a bit reversibly is no more forbidden than compressing a piston of gas reversibly). The mismatch-cost formulation is from my memory of the same review and the underlying papers, not checked on the page I read. This overturned my prior that Landauer's bound is a hard floor on any computation with erasure: it is a floor only for a fixed machine facing an uncertain input distribution.
- type: thermodynamic equivalence and cost decomposition
- used: not used outside the field
- mark: in source
- source: S4

### R: Replacing a circuit of irreversible gates by one made of logically reversible gates does not by itself remove the thermodynamic cost: the standard construction that avoids storing garbage bits (compute, copy the output, run backwards) doubles the number of gates and the depth and can raise the number of wires leaving each gate by up to a factor of 3, and claims that a reversible circuit costs zero thermodynamic work are as unreliable as claims about Maxwell's demon, because running the direct reversible implementation of the function backwards would extract heat in a cycle.
- topic: COMP.systems.energy-efficient-computing
- status: proven
- detail: S4 section XI (first part only read). The review states there are some advantages and some disadvantages to reversible circuits and elaborates them in the following subsections, which I did not read. This contradicts the common belief, which I shared, that reversible logic is the route to computing below the Landauer energy. Missing: a clean characterisation of which function families benefit from reversible implementation, under the convention of the review for who pays to re-initialise variables.
- type: negative result on reversible logic
- used: not used outside the field
- mark: in source
- source: S4

### R: Hidden-state theorem: a non-trivial computation on visible physical states cannot be the discrete-time dynamics induced by a continuous-time Markov chain over only those states; the chain must couple the visible states to hidden states, the number of which depends on the computation, and its dynamics must pass through a countable number of successive intervals separated by raising or lowering infinite energy barriers; for a simple bit flip at least one hidden state and at least three intervals are needed.
- topic: COMP.systems.energy-efficient-computing
- status: proven
- detail: S4 summarising section XV (the proof section itself not read); work of Owen, Gingrich, Wolpert and Kolchinsky (my recollection). Missing: the minimum number of hidden states and intervals for given circuits (such as a full adder or a multiplier), and the entropy cost of the hidden layer.
- type: impossibility of embedding computation without hidden state
- used: not used outside the field
- mark: in source
- source: S4

### R: Kolmogorov work: the smallest thermodynamic work needed by a given Turing machine to output a string is related by a simple (but uncomputable) relation to the Kolmogorov complexity of that string for that machine.
- topic: COMP.systems.energy-efficient-computing
- status: proven
- detail: Stated in the introduction of S4; the form of the relation is not given there and I did not read the section (XIV). Missing: any computable bounds on the work of specific programs, and the extension to machines that run on realistic memory (S4 notes the analysed machines act on whole configurations at once, not one tape cell at a time).
- type: link between algorithmic information and thermodynamic work
- used: not used outside the field
- mark: in source
- source: S4

### R: Open questions listed in the review on the thermodynamic cost of automata: (1) does the minimal deterministic finite automaton for a language also have the smallest total Landauer cost among all automata accepting it; (2) is the minimum-cost automaton unique; (3) what is the largest possible cost of any automaton for the language; (4) for two automata sharing an input distribution, how likely is one to cost more than the other on a string both accept; (5) do the costs per step of an automaton that can loop forever converge, and to how many limits; each also with mismatch cost instead of Landauer cost.
- topic: COMP.systems.energy-efficient-computing
- status: open
- detail: S4 section XVI, copied in substance. These are statements a proof or a counterexample could settle with a small computation, once cost is defined as in the review. Missing: all of them.
- type: open problems on cost of machines
- used: not applicable
- mark: in source
- source: S4

### R: Resource tradeoffs including thermodynamics: every textbook tradeoff of computer science (time against memory, depth against size) could be revisited with entropy production as a third resource, and so far none has; related: uncertainty relations bound how precise a physical process can be against the entropy it produces, and classical speed limits bound the confidence of a transition in time against entropy production, and their consequences for computers are unexplored.
- topic: COMP.systems.energy-efficient-computing
- status: open
- detail: S4 section XVI. Missing: a tradeoff theorem such as "any circuit family computing f in depth d and size s dissipates at least ..." with matching constructions.
- type: open research programme
- used: not applicable
- mark: in source
- source: S4

### R: Chasing convex bodies: for an online player who sees a sequence of convex sets in d dimensions and must move to a point in each, paying the distance moved, there is a deterministic algorithm with competitive ratio d in any normed space (exactly tight for the maximum norm), and in Euclidean space the ratio O(square root of d log N) for N requests, against a lower bound of square root of d; the exponential 2 to the O(d) ratio had solved the conjecture of Friedman and Linial first; for nested sets a memoryless algorithm moving to the Steiner point is optimal among memoryless algorithms.
- topic: COMP.systems.energy-efficient-computing
- status: partial
- detail: Sellke 2019 and Bubeck, Klartag, Lee, Li, Sellke 2018, abstracts only. Missing: the exact ratio in Euclidean space when the number of requests is exponential in the dimension (between square root of d and d); I link this to server right-sizing from memory, the abstracts do not mention energy.
- type: online algorithm with tight ratio
- used: the model underlies smoothed online convex optimisation for capacity provisioning
- mark: in source
- source: S5

### R: Dynamic right-sizing of a data centre: for convex operating cost per time step and a cost for switching servers on or off, the "lazy capacity provisioning" online algorithm is 3-competitive against the best schedule chosen in hindsight (Lin, Wierman, Andrew, Thereska 2011), and with a bounded lookahead window the ratio improves.
- topic: COMP.systems.energy-efficient-computing
- status: proven
- detail: Own recollection, no page read. Missing: tight bounds for heterogeneous servers, for several resource types at once (the multidimensional case connects to the previous leaf), and with predictions of known quality.
- type: online algorithm with constant competitive ratio
- used: used as the template for capacity provisioning in services
- mark: own
- source: prior

### R: Finite-time Landauer principle: erasing one bit in finite time tau, in contact with a heat bath at temperature T, dissipates at least kT ln 2 plus a term that grows as 1 over tau, so a fast operation pays an extra cost; optimal protocols and the form of the extra term have been derived for simple models (Aurell et al. 2012; Proesmans, Ehrich, Bechhoefer 2020), and several 2024-2026 papers study how to approach the bound without slowing down.
- topic: COMP.systems.energy-efficient-computing
- status: partial
- detail: Own recollection; the search listing showed titles such as "Approaching the Landauer Bound without Slowing Down" but I did not read any of them. Missing: the corresponding statement for multi-bit gates built from limited couplings, for logic with error probability, and for the mixed analog-digital circuits of actual chips.
- type: energy-time bound
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- Yao-Demers-Shenker and online algorithms with V-069: power and frequency control of processors with proved deadline guarantees.
- Sleep-state online algorithms with V-069: running at the edge of a power budget with sleep and wake-up costs.
- Nonclairvoyant speed scaling with V-064: cluster scheduling when job sizes are unknown.
- Non-preemptive multiprocessor approximation gap with V-064: scheduling jobs on a cluster with proved near-optimal utilisation and energy.
- Zero-entropy implementation of irreversible maps with V-281: computers that recover most of the energy of each switching step.
- Reversible circuit overhead result with V-282: a reversible-logic compiler with the least extra memory, because doubling of size is the baseline cost.
- Hidden-state theorem with V-010: circuits that compute from unreliable parts, and the true minimum of hidden machinery per gate.
- Mismatch cost with V-220: analog in-memory chips at a tenth of the energy, whose cost depends on matching the stored distribution.
- Thermodynamic tradeoffs with V-280: clockless processors that remove clock-tree power and worst-case margin.
- Chasing convex bodies with V-161: millions of home batteries and heaters coordinated with online movement costs.
- Chasing convex bodies with V-129: building and district energy control with switching costs.
- Dynamic right-sizing with V-304: data centres on direct-current buses with servers switched with cost.

## Impressions
Two kinds of result look transferable. The online-scheduling results carry a clean template: a convex energy function, a worst-case ratio, and a lower bound that shows what no policy can do; they bear on any system that sets speeds, powers or capacity without knowing the future. The thermodynamic results, read through the Wolpert review, overturned two beliefs I had: Landauer's bound is not a floor for a machine tuned to its input distribution, and reversible logic does not remove thermodynamic cost by itself. Neither side has a quantitative bridge to the other: no theorem says what energy a given circuit of a given depth must dissipate while computing a given function in a given time, and the review lists this as open. A weakness of my pass is that the thermodynamics technical sections were not read.

## Not covered
Approximate and stochastic computing (accuracy-energy tradeoff proofs); energy models of memory and data movement in algorithms; dark silicon and multicore scaling models (Amdahl-type bounds with power limits); thermal-aware scheduling (the temperature version of speed scaling); energy of neural-network inference and quantisation bounds; learning-augmented speed scaling (a paper appeared in the search results but was not read); network speed scaling (a 2026 paper listed three open problems; I saw only its title); carbon-aware scheduling and geographic load balancing; the Albers survey itself.
