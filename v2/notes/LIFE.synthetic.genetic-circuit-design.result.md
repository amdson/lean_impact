# LIFE.synthetic.genetic-circuit-design: Genetic circuit design (result pass)

## Before reading
Genetic circuit design produces five kinds of result. (1) Structural theorems about which wiring can give which behaviour: a loop of positive feedback is needed for two stable states, a loop of negative feedback for sustained oscillation, a gain condition (the secant criterion) for oscillation of a ring of repressors. (2) Composition theorems: when feedback between monotone modules is guaranteed to settle. (3) Control constructions realisable inside a cell: integral action from zero-order enzyme cycles, antithetic controllers, feedforward decoupling. (4) Exact properties of the gene expression machinery: ribosome flow models with proved concavity of production rate in the elongation rates. (5) Evolutionary and logic-synthesis limits: how fast a burdensome circuit is lost, how few parts a given logic function needs. The existing note for this subfield holds perfect adaptation, antithetic control, noise limits of feedback, retroactivity, resource competition, metabolic-network results, autocatalytic sets, DNA storage capacity and a few other leaves; reaction-network deficiency and product-form results are held under another subfield. I skip those. I wrote leaves from memory and then read four pages in part. Two things changed. I thought controllers made of enzyme reactions and gene-expression steps were mostly demonstrated in bacteria; S3 shows an integral-style controller realised by a zero-order covalent modification cycle working in mammalian cells, with the output error scaling with a small time-scale ratio. I also assumed that holding a regulator at the right level would remain stable once a controller is in place; S3 reports the opposite in a population: cells with higher Oct4 grow slower, so the population drifts to low levels even though each cell's controller works, and the reprogramming efficiency stayed below 1 percent.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6244767/fullTextXML (Xiang, Dalchau, Wang 2018, Natural Computing) | read in full: no (abstract, introduction, figure captions on paradigms, and the whole "Challenges and outlooks" section on modularity, orthogonality, retroactivity, context and genetic instability read; sections on part libraries and assembly skimmed) | scaling up genetic circuits: digital and analog computing, memory, consortia, challenges | new leaves: 2
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3440575/fullTextXML (Cardinale and Arkin 2012, Biotechnology Journal) | read in full: no (abstract and introduction, the section opening on host, environment and compositional context read; the rest not read) | classification of sources of failure of synthetic systems | new leaves: 1
- S3 | https://arxiv.org/html/2601.20135v1 (Del Vecchio, January 2026) | read in full: no (summary, introduction, plant model section, the quasi-integral controller section, controller experiments for iPSC reprogramming and the challenges and conclusion read; the feedforward architecture sections skimmed) | control systems for synthetic biology, case study cell fate reprogramming | new leaves: 4
- S4 | https://arxiv.org/pdf/1407.6340 (Poker, Zarai, Margaliot, Tuller 2014) | read in full: no (abstract, introduction, model and main results including Theorem 1 and Theorem 2 with examples, and the start of the discussion read; appendix proofs not read) | ribosome flow model: concavity of translation rate and unique optimum | new leaves: 3

## Result leaves
### R: Concavity of translation: in the ribosome flow model (a chain of n sites on an mRNA, ribosomes entering at rate lambda_0 and moving between sites at rates lambda_1 to lambda_n with the rule that a site holds at most one ribosome, described by n first-order differential equations) the steady-state protein production rate R is a strictly concave function of the positive rate parameters, so maximising R under an affine budget on the rates (a limited pool of ribosomes, initiation factors and tRNA) has a unique solution found by convex optimisation for any n.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Poker, Zarai, Margaliot, Tuller 2014, via the largest eigenvalue of a symmetric nonnegative tridiagonal matrix built from the rates; also shown that raising any rate raises R. This is a deterministic mean-field model of the exclusion process, not the stochastic process itself. Missing: extension with ribosome pool shared across several mRNAs and with finite pool depletion (the paper mentions a competition model in later work, not read).
- type: concavity of an output in design parameters
- used: used in codon optimisation research; commercial use unknown
- mark: in source
- source: S4

### R: Length-independent optimum: for the problem above with affine weights w_i, the optimal translation rate is R* = (lambda_0*)^2 divided by (lambda_0* + (w_1/w_0) lambda_1*), so it depends only on the optimal initiation rate and the first elongation rate, whatever the length of the transcript.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Theorem 2 of S4, by the Lagrangian; for n = 2 with weights equal to one, R* = 0.1294 at (0.3008, 0.3984, 0.3008). The optimal elongation rates are symmetric about the middle site in the equal-weight case. Missing: the same for models with traffic jams between neighbouring ribosomes at finite density that the RFM does not capture, and for tRNA recycling.
- type: closed-form optimum
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: concavity or another convexity structure for the total protein output of several genes competing for one pool of ribosomes (a network of ribosome flow models coupled through the free-ribosome pool), so that the burden-minimal design of a multi-gene circuit is a convex problem.
- topic: LIFE.synthetic.genetic-circuit-design
- status: open
- detail: Search listings show later papers on a ribosome-competition model and on allocation of translational resources, but I did not open them, so I cannot say whether this is solved. The single-gene result is S4. Missing for this leaf: a stated theorem I could check.
- type: shared-resource optimisation
- used: not used outside the field
- mark: own
- source: S4

### R: Quasi-integral controller from a zero-order enzyme cycle: when a gene's output y is made to be the enzyme that reverses a covalent modification (phosphorylation) driven by a reference enzyme v, the modified regulator u obeys du/dt = (gamma/epsilon)((k1/k2) v - y) - gamma u in the zero-order regime (epsilon the ratio of decay to the fast catalytic rate), the closed loop has a unique asymptotically stable equilibrium if the production map is increasing in u at a minimum slope and mRNA dynamics are fast, and at steady state y = (k1/k2) v + O(epsilon), so disturbances to transcription or resources are attenuated up to order epsilon.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Quasi-integral control of Huang, Qian, Del Vecchio, summarised in S3 with the technical conditions deferred to the cited paper; implemented in mammalian cells with a bacterial phosphorylation cycle (Jones et al. 2022). It is only approximately integral (error O(epsilon)), unlike the exact integral action of the antithetic controller in the parent note. Missing: a quantitative bound on the error with finite enzyme saturation constants and noise.
- type: realisable approximate integral control
- used: demonstrated in mammalian cells
- mark: in source
- source: S3

### R: Open: a controller that keeps a regulator at a set level across a growing population, not only in each cell, by preventing growth-rate differences caused by the regulator's level from shifting the population distribution (in the Oct4 reprogramming case, higher Oct4 slows growth, the distribution drifts low and efficiency stays below 1 percent even though the per-cell controller works).
- topic: LIFE.synthetic.genetic-circuit-design
- status: open
- detail: S3 proposes linking low level to death or growth-rate controllers, not yet built; the best controller variant had efficiency about two times the standard overexpression system. Missing: a population-level model with a theorem that a stated controller keeps the distribution stationary.
- type: population-level robustness
- used: not used outside the field
- mark: in source
- source: S3

### R: High-gain disturbance rejection: in the plant model dm/dt = k - delta m + H_GRN, dX/dt = kappa m - gamma X + r with a feedback controller of loop gain G, the effect of the endogenous disturbance H_GRN on the output is attenuated by a factor of order 1 over G; the achievable G is limited in practice by the number of DNA copies of the controller (set by viral multiplicity of infection), which is why multi-copy delivery was used.
- topic: LIFE.synthetic.genetic-circuit-design
- status: partial
- detail: Standard feedback attenuation; S3 gives the experimental use. Missing: a proved trade-off between gain, noise in the controller (copy-number noise) and burden, in the form of the noise-feedback limit leaf in the parent note.
- type: gain-limited robustness
- used: used in the Oct4 level controller
- mark: in source
- source: S3

### R: Open: an interface language for genetic parts, giving each part a declared input range, output range, load it places on its input, and demand on shared resources, together with a compatibility inequality such that if connected parts satisfy it then the composite circuit meets its specification for every host in a stated class (growth rate, resource availability, temperature range).
- topic: LIFE.synthetic.genetic-circuit-design
- status: open
- detail: S1 and S2 describe the failure of modularity through connectivity, retroactivity, orthogonality and context (host, environment and compositional context), with no formal composition result; only partial remedies (insulators, feedforward decoupling, orthogonal polymerases and ribosomes). The monotone-systems theorem below is the nearest proved tool. Missing: such an inequality for resource and growth coupling.
- type: composition rule across contexts
- used: not used outside the field
- mark: in source
- source: S2

### R: Monotone input-output composition (Angeli and Sontag 2003): if each module is a monotone input-output system with a well-defined steady-state input-output characteristic, then a feedback interconnection has steady states given by the fixed points of the composed characteristics, and a small-gain-type condition (the loop characteristic crossing the identity transversally with slope below one) gives convergence of almost all trajectories, independent of the dynamical details (rate constants) of the modules.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Recalled from memory (Angeli and Sontag, IEEE Transactions on Automatic Control 2003, and companion papers on multistability). Module steady-state characteristics can be measured separately, so the result supports modular design. Missing: extension to non-monotone parts, to retroactivity and to modules sharing resources.
- type: composition theorem
- used: used in analysis of toggle switches and some circuit designs
- mark: own
- source: prior

### R: Thomas rules: for an interaction graph with fixed signs of the effects of each gene on each other, the presence of a positive feedback loop (a cycle with an even number of repressions) is necessary for more than one stable steady state, and the presence of a negative feedback loop (a cycle with an odd number of repressions) is necessary for sustained oscillation (René Thomas's conjectures, proved for ordinary differential equations with a sign-constant Jacobian by Gouzé 1998, Snoussi 1998, Soulé 2003 and Kaufman, Soulé, Thomas 2007).
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Recalled from memory and the exact hypotheses (Jacobian sign pattern constant over state space) not checked. These are necessary conditions only; sufficient conditions need gain conditions as in the next two leaves. Missing: necessary and sufficient conditions in terms of the graph only (none exist).
- type: necessary wiring conditions
- used: used to screen circuit topologies
- mark: own
- source: prior

### R: Secant criterion: a ring of n species, each repressing the next, with loop gain K (the product of the logarithmic slopes of the transfer functions) has a stable fixed point whenever K is below sec(pi/n) to the power n (for n = 3, K below 8) and, in the symmetric case with equal species, loses stability by a Hopf bifurcation exactly at that value, so a three-gene repressilator with no leak needs effective Hill exponent above 2 for oscillation.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Thron 1991; Arcak and Sontag 2006 for the general case; recalled from memory. Missing: stability and amplitude of the oscillation as a function of parameters (nonlinear regime), robustness of the oscillation to noise and growth, and conditions for unequal species.
- type: gain condition for oscillation
- used: used in repressilator and oscillator design
- mark: own
- source: prior

### R: Cooperativity for the toggle switch: for two genes mutually repressing each other with Hill-type repression of exponents n1 and n2 and equal degradation, two stable states exist for some parameters if and only if n1 times n2 is greater than 1 (Cherry and Adler 2000; Gardner, Cantor, Collins 2000), so non-cooperative repression (exponent 1 for both) can never give a switch.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Recalled from memory for the standard two-equation model; for models with explicit mRNA, dimerisation or sequestration the cooperativity requirement is replaced by ultrasensitivity from other sources. Missing: a general statement of the minimum sharpness required for bistability in arbitrary two-component mutual-repression networks.
- type: threshold for multistability
- used: used in toggle switch design
- mark: own
- source: prior

### R: Turing instability conditions: in a two-species reaction-diffusion system, a stable homogeneous state becomes unstable to spatial patterns only if the Jacobian has an activator-inhibitor sign structure and the inhibitor diffuses faster than the activator (ratio of diffusivities greater than 1, typically much greater), with explicit inequalities on the Jacobian entries and diffusion coefficients (Turing 1952; Murray).
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Recalled from memory. Engineered cell-based patterning (V-553) faces the requirement for a diffusion contrast that signalling molecules rarely supply; the way around it by binding or sequestration is analysed only for specific models. Missing: general conditions for patterning by cell-based circuits with short-range contact signals and discrete cells.
- type: pattern-forming threshold
- used: used to design and interpret synthetic patterning circuits
- mark: own
- source: prior

### R: Internal model principle for adaptation (Francis and Wonham 1976; Sontag 2003 for biochemical systems): if a system with signal detection adapts perfectly (output returns to a fixed value) to every signal generated by an external dynamical system of a given class (steps, ramps, sinusoids), then the system must contain a model of that class; for constant disturbances this is integral feedback, for ramps a double integrator, for sinusoids an oscillator at the same frequency.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Recalled from memory; related to the perfect adaptation structure leaf in the parent note, which is specific to constant inputs and mass-action networks. Missing: how to realise the higher-order internal models (ramp, oscillating) with enzyme and gene-expression parts of bounded size.
- type: necessary structure for tracking
- used: used in the design of adaptive circuits
- mark: own
- source: prior

### R: Open: the minimum number of gates (and of distinct orthogonal repressors) needed by a NOR-only genetic circuit computing a given Boolean function, and a polynomial-time algorithm that finds an optimal circuit; the minimum circuit size problem for exact optimum is not known to be efficiently solvable, nor known to be hard (hardness of partial or learning variants was shown by Hirahara 2022, recalled), while heuristic compression (shared regulatory parts) has been demonstrated.
- topic: LIFE.synthetic.genetic-circuit-design
- status: open
- detail: Recalled from memory; S1 describes sequence compression by sharing regulatory parts as taking circuits out of the context where they were characterised. Missing: complexity classification of the genetic-circuit-specific version where the number of orthogonal repressors is the cost and fan-out has a limit.
- type: logic synthesis bound
- used: used heuristically in design automation
- mark: own
- source: S1

### R: Orthogonality capacity under an additive energy model: if binding energy between a transcription factor and an operator is the sum over L positions of a penalty per mismatch epsilon, then N pairs are mutually orthogonal by a margin M exactly when their operator strings form a code of minimum Hamming distance about M over epsilon, so the maximum N is the maximum size of a code of length L and that distance, with Gilbert-Varshamov and sphere-packing bounds, which grow exponentially in L; real transcription factors are not additive and each factor has its own recognition rule, so this is an upper estimate only.
- topic: LIFE.synthetic.genetic-circuit-design
- status: partial
- detail: Own statement, using the coding-theory bounds already in the parent note's leaf on large sets of non-interfering DNA strands. The libraries known in practice are tens of parts (16 orthogonal repressors in one library, from the value list). Missing: a model of protein-DNA recognition with a proved relationship between the number of designable specificities and interface size.
- type: reduction to coding theory
- used: not used outside the field
- mark: own
- source: prior

### R: Evolutionary lifetime of a burdensome circuit: a loss-of-function mutant that removes a growth burden of selection coefficient s fixes with probability about 2s (Haldane 1927) and then sweeps in about (1/s) ln(N s) generations in a population of size N, and with an inactivating mutation rate mu per generation such a mutant first arises after about 1 over (N mu) generations, so a circuit with burden s much larger than 1 over N is lost in a number of generations that does not grow with the care taken to build it, unless function is tied to survival.
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Classical population genetics (Haldane, Kimura), standard approximations for large populations; S1 notes the same observation qualitatively (genetic instability, populations keep only the minimum genes required). Missing: designs that couple the circuit to growth with a proved bound on the sweep probability, which is the open leaf on cheaters in the parent note.
- type: loss time scale
- used: used informally to set culture durations
- mark: own
- source: prior

### R: Restoring cascades: a cascade of identical inverting gates with monotone decreasing transfer function f restores logic levels (outputs drift toward a pair of alternating levels, high and low) when the composed map has a stable period-two orbit, which holds for a Hill repressor with exponent above 1 and enough dynamic range, and fails when the slope of f at its fixed point is smaller than one in magnitude (signals decay to a middle level).
- topic: LIFE.synthetic.genetic-circuit-design
- status: proven
- detail: Elementary one-dimensional dynamics (own statement; S1 states the qualitative principle that large dynamic range protects signals through a cascade). Missing: the same with noise and with different gates in sequence, the case relevant to compiled circuits.
- type: signal restoration condition
- used: used in circuit design rules (steep transfer curves)
- mark: own
- source: S1

## Link hints
- Concavity of translation and optimum formula with V-546: a convex model of per-gene burden is the first step to a burden-proof design method.
- Open shared-pool concavity leaf with V-546: the multi-gene version of the same.
- Quasi-integral controller with V-545: first-time-working circuits in a new cell need robustness to resource variation.
- Open population-level controller with V-545: keep working as the cell grows and evolves.
- Open interface-language leaf with V-555: proved composition rule across cell types or modules.
- Open interface-language leaf with V-545: predicted from parts' specifications.
- Monotone composition theorem with V-555: composes modules whose characteristics are measured separately.
- Orthogonality capacity leaf with V-556: sets of regulators provably not interfering, via coding bounds.
- Secant criterion with V-562: self-generated clocks, and gain required for local coupling to synchronise oscillators.
- Turing instability leaf with V-553: tissue that builds itself from programmed cell rules.
- Restoring cascade leaf with V-011: DNA logic with many gates needs restoration against spurious firing.
- Evolutionary lifetime leaf with V-549: cell-free systems avoid mutation; contrasts with living cells.
- Minimum-circuit leaf with V-010: reliable computation from unreliable parts uses fewer parts per function.
- Internal model leaf with V-554: batches steered in real time need controller structure consistent with disturbance class.

## Impressions
The most transferable results are the convexity and composition results (ribosome flow concavity, monotone input-output composition, secant criterion): each turns a design question with unknown rate constants into one on gains or budgets, which can be machine-checked. The missing results are interface and population-level theorems; both pages reviewing the field (S1, S2) state modularity and context as unsolved but give no formal statement, so the open leaves are my formulations. The Del Vecchio overview is strong on what controller architectures work in cells and states clearly that only control laws realisable by biomolecular processes are feasible.

## Not covered
Stochastic gene expression moment bounds and bursting (the parent note holds noise limits), CRISPR memory and recombinase state machines (no theorem read), multicellular consortia theory beyond V-555, genetic circuit parts libraries and characterisation methods, and the 2024 host-aware design review (PMC11223972), which I could not open (Europe PMC returned an error).
