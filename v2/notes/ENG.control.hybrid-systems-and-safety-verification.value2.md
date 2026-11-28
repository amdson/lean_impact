# ENG.control.hybrid-systems-and-safety-verification: Hybrid systems and safety verification (value pass)

## Before reading
A "hybrid system" is a machine whose smooth physics (motion, heat, flow) is steered by discrete software decisions (switch mode, brake, change gear). Cars, aircraft, medical devices, trains, robots and power converters are all hybrid. The field builds mathematical models of these, proves (or computes) that unsafe states cannot be reached, and sometimes synthesises the controller from a safety specification. The money is in avoiding recalls, accidents and the cost of safety testing and certification in cars, aircraft, rail and medical devices; the hard-to-count welfare is the crashes that do not happen. Capabilities I expected to be stalled before reading: (1) proofs for a whole vehicle's controller instead of a textbook example; (2) proof tools that work without a verification expert at the keyboard; (3) a proof that survives when the design changes; (4) controllers with a neural network inside that are verified in closed loop; (5) controllers synthesised from a specification for high-dimensional plants (the usual method grows exponentially with the number of state variables); (6) verification when the controller sees the world only through noisy sensors; (7) formal safety for systems with humans in the loop. Already held, so not repeated: V-125 (real vehicle scale), V-421 (camera images), V-423 (checking learned certificates for networks of thousands of neurons), V-117 (monitor with proved fallback). The leaves below concentrate on other gaps: keeping proofs alive across design change, models that are silently wrong, hand-supplied invariants, real-arithmetic bottleneck, missing property classes, compositional synthesis.

## Sources
- S1 | https://arxiv.org/pdf/2101.07491 (Lavaei, Soudjani, Abate, Zamani, "Automated Verification and Synthesis of Stochastic Hybrid Systems: A Survey", 2021) | read in full: no; read the introduction and the overview figures, the tools section (11) and the whole of sections 12 (open research directions, open problems 1 to 10) and 13; sections 2 to 10 searched for the open-problem statements but not read | new leaves: 4. Authors: abstraction by gridding the state space grows exponentially with the number of state variables, so barrier certificates (a function that separates reachable from unsafe states) are used instead, but no guarantee that a certificate of the assumed form exists; compositional synthesis and tools for continuous-time and infinite-horizon properties are missing; partially observed systems cannot be scaled. Design and mathematics questions
- S2 | https://arxiv.org/pdf/1701.08469 (Mitsch and Platzer, "The KeYmaera X Proof IDE: Concepts on Usability in Hybrid Systems Theorem Proving", 2017) | read in full: sections 1 to 3, the start of section 4, section 5 and the start of section 6; the middle of section 4 (interface details) skimmed | new leaves: 2. Authors: verification of hybrid systems is not even semi-decidable, so human insight is needed for loop invariants and differential invariants; even decidable steps such as checking formulas in real arithmetic are intractable in practice (doubly exponential in the number of variables); usability gains were so far anecdotal, with no controlled user study. A design and mathematics question, not physics
- S3 | https://arxiv.org/pdf/1811.01828 (Ivanov, Weimer, Alur, Pappas, Lee, "Verisig", 2018) | read in full: abstract, introduction, tools paragraph, conclusion and future work; the proofs and case-study sections skimmed | new leaves: 1. Authors: existing neural-network checkers (SMT and mixed-integer programming) handle only networks of "several layers and a few hundred neurons per layer" and cannot handle nonlinear plant dynamics in closed loop; their sigmoid-based method covers only that activation type; they call a specialised tool "future work"; no theory yet bounding the approximation error of the reachability tool they use. Design and mathematics
- S4 | https://drops.dagstuhl.de/storage/04dagstuhl-reports/volume13/issue01/23041/html/DagRep.13.1.155/DagRep.13.1.155.html (Dagstuhl Seminar 23041 report, "Integrated Rigorous Analysis in Cyber-Physical Systems Engineering", 2023) | read in full: no; read the executive summary, the working-group report "Formal methods for hybrid systems: challenges and research directions" in full, the start of "Human models" and "Formal methods and certification", and the abstracts of the talks by Ahrendt, Bak, Hardin, Ishikawa, Wassyng and Woodcock; other talks not read | new leaves: 5. Authors: these methods "did not find their way into regular industrial usage" since the 1990s; reasons they list: no clear way to build models from partial information, no standard modelling language, models not kept up as the system changes so earlier verification results no longer apply, a specification formalism easier for engineers is missing, tools hard to sustain, "industrial applications are doable but often need a PhD student's help", almost no support for temporal or spatial properties beyond deductive logic. Mostly design questions, plus funding
- Searches used: 2 (reachability and ARCH competition limitations; adoption barriers for CPS verification). The first search returned only pages on closed hosts, so I found papers by querying the arXiv listing interface (export.arxiv.org) instead.

## Value leaves
### V: A proof about a hybrid design that survives design changes, so that after an edit only the affected parts are re-proved and the old results stay valid
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: automotive, aerospace and medical-device makers whose designs change every month; certifiers
- state: stalled
- worth: speculative: S4 says verification must be "carried out anew" when the model and system drift apart, which defeats its use over a product's life
- model: designed
- obstacles: S4 working group: the model is "often not sufficiently maintained during system construction", causing "major differences between the implementation and the current model", and "no established way to jointly represent models together with their specifications and verification results". Authors attribute this to missing methodology and tooling: design question. Also the funding of tool engineering
- practice: re-run the whole verification by hand, usually with an expert; often skipped
- math: a notion of change-impact for hybrid models: which proof obligations depend on which parts, with a proved sound incremental re-check (compositional contracts with explicit assumptions)
- mark: in source
- source: S4

### V: A mechanical check that a hybrid-system model has not made a faulty controller look safe (the model is not vacuous, not over-constrained, and does not rule out the dangerous cases)
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: any team that uses a theorem prover to certify a controller; certifiers who need trust in the model itself
- state: works at toy scale
- worth: speculative: a proof of the wrong model is worse than no proof; the talk (S4, Ahrendt) calls the result "potentially catastrophic"
- model: designed
- obstacles: S4: modelling errors in differential dynamic logic can make a faulty controller provable safe; the talk gives conditions that exclude two kinds of error on one automotive example. Design and mathematics question, general conditions unknown
- practice: expert review and simulation of the model; no systematic test
- math: a complete family of side conditions for a hybrid-program model (always some run exists, the safe set is reachable in principle, assumptions are consistent) that is checked automatically
- mark: in source
- source: S4

### V: Safety proofs for hybrid controllers produced without a person supplying the loop invariants and differential invariants
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: control engineers who are not logicians; vehicle, rail and aircraft controller teams
- state: works at toy scale
- worth: speculative: S4 says industrial verification "often needs a PhD student's help"
- model: designed
- obstacles: S2: "human insight is needed most notably for finding invariants for loop induction and finding differential invariants for unsolvable differential equations", and the problem is not semi-decidable, so no complete automation exists. Mathematics question: which classes of systems have complete or heuristic invariant generation
- practice: expert supplies the invariants or the tool searches heuristically; the automatic tactic "auto" works only for important but limited classes
- math: invariant generation procedures for polynomial differential equations with completeness for a stated class, and learning-guided search whose output is always checked by the proof kernel
- mark: in source
- source: S2, S4

### V: Fast, practical decision of the real-arithmetic formulas that end hybrid-system proofs, so the last step stops being the bottleneck
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: all users of hybrid theorem provers and reachability tools; also optimisation and robotics users of nonlinear constraints
- state: works at toy scale
- worth: speculative: S2 names this step as "intractable in practice" even though it is decidable
- model: designed
- obstacles: S2 footnote: the decision procedures are doubly exponential in the number of quantifier alternations, and practical implementations are doubly exponential in the number of variables. A mathematics question: faster algorithms or certificates for the formulas that actually occur
- practice: users rewrite formulas by hand to make them tractable (S2: "picking and transforming relevant formulas to make intractable arithmetic tractable")
- math: certificate-producing (sum-of-squares or cylindrical-decomposition-free) procedures for the structured fragments produced by safety proofs, with a proved complexity bound for them
- mark: in source
- source: S2

### V: Controllers for systems with neural networks inside, verified in closed loop with the real nonlinear plant, for networks with any activation function and thousands of neurons
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: autonomous vehicle, aircraft collision-avoidance (ACAS Xu), robot and drone makers who use neural-network controllers
- state: works at toy scale
- worth: speculative: S4 (Bak talk) reports that a compressed neural-network version of an early aircraft collision-avoidance prototype was found unsafe by closed-loop verification; the market for such controllers is the whole of autonomy
- model: designed (verification), fitted (the network)
- obstacles: S3: tools for networks work for "several layers and a few hundred neurons per layer" but not with nonlinear plant dynamics; the paper's own method covers only sigmoid networks and relies on a general reachability tool, with the authors calling a specialised tool "future work". Overlaps held leaf V-423 (certificate checking) but concerns the closed-loop reachability version. Design and mathematics question
- practice: simulate many runs; use a safe fallback; verify small networks only
- math: reachability bounds for neural-network controllers with analytic approximation error for general activations, and compositional closed-loop proofs that scale linearly with depth
- mark: in source
- source: S3, S4

### V: Verification of properties beyond "never reaches the unsafe set" for continuous dynamics: sequences, deadlines, always-eventually, and properties of space
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: automated driving rules, robot task specifications, medical devices with timing requirements, rail
- state: stalled
- worth: speculative: S4 working group says there is "nearly no support" for such properties except in deductive logic; many real requirements are of this kind
- model: designed
- obstacles: S4: most reachability techniques compute the set of reachable states only. S1 adds that tools for infinite-horizon specifications and continuous-time stochastic models are missing (section 12.7). Mathematics and tool design
- practice: translate the property to a reachability check by hand, or test by simulation
- math: a reachability-style semantics for temporal and spatial logic over hybrid trajectories with sound approximation, plus compositional rules
- mark: in source
- source: S4, S1

### V: Controllers synthesised from a safety specification for plants with tens or hundreds of state variables, by composing small verified pieces
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: power grid, building, vehicle platoon and process-plant controllers; any network of interacting subsystems
- state: works at toy scale
- worth: speculative: no figure in S1; it is the step from verified controller synthesis in the lab to networks of many subsystems
- model: designed
- obstacles: S1: finite abstractions by gridding "grow exponentially with the state and input dimension"; compositional synthesis from local controllers to a global guarantee is listed as unfinished (12.6); "there is no tool at the moment that handles the construction of finite MDPs compositionally". Design and mathematics question
- practice: design by hand with simulation; synthesis tools used for small examples (a few state variables)
- math: compositional relation between local satisfaction probabilities and global satisfaction on the whole interconnection, with computable bounds on abstraction error
- mark: in source
- source: S1

### V: A method that either finds a safety certificate (barrier function) for a nonlinear stochastic system or proves no certificate of that form exists
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: designers who use barrier certificates as the scalable alternative to gridding
- state: stalled
- worth: speculative: with no completeness result the failure to find a certificate says nothing
- model: designed
- obstacles: S1 open problems 5 and 6: "no a-priori guarantee on the existence of barrier certificates", and no computational method for general nonlinear discrete-time stochastic systems beyond restricted forms. Mathematics question
- practice: guess a template (polynomial of some degree) and search; if the search fails, try another
- math: necessary and sufficient conditions for existence of a certificate in a given function class; converse theorems with computable degree bounds
- mark: in source
- source: S1

### V: Controllers that act on noisy sensors, synthesised and verified for a stated probability of safety at realistic size
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: automated driving, medical devices, drones, air traffic; anyone whose controller does not see the true state
- state: stalled
- worth: speculative: S1 notes most of the survey's work assumes the full state is seen, which is not true of real machines
- model: designed
- obstacles: S1 open problem 9: synthesis for partially observed systems (even finite-state ones) is hard and "the available methods are not scalable". Mathematics and algorithms
- practice: use a separate estimator and verify the controller as if the estimate were true, with margin
- math: scalable bounds on belief-space (information-state) safety probability with an error guarantee for the estimator-controller pair
- mark: in source
- source: S1

### V: Formal safety arguments for machines that share work with people, built on human-behaviour models that are written down, tested against data and have stated limits
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: automated vehicle makers, factory-robot and surgical-robot makers, regulators
- state: stalled
- worth: speculative: S4 says the topic has just started and no accepted approach exists
- model: fitted (the human part)
- obstacles: S4 working group on human models: it is not clear how to turn psychologists' cognitive models into formal ones, whether human behaviour should be modelled as continuous or hybrid, what assumptions (rational, irrational, "evil" agents) to adopt for worst-case analysis. Model is fitted for the human, so guarantees are conditional. Mostly design and science question
- practice: user studies and simulation with recorded human data
- math: a family of human models with stated assumptions and a theorem that the system is safe against every behaviour in the family, plus a statistical test of membership
- mark: in source
- source: S4

### V: Hybrid verification tools that stay maintained and usable for decades, with a single modelling language so one model can be run through several tools
- topic: ENG.control.hybrid-systems-and-safety-verification
- wants: aerospace, automotive and rail firms that need a tool chain for the life of a product
- state: stalled
- worth: speculative: the obstacle named by S4 is lack of funding for engineering, not mathematics
- model: designed
- obstacles: S4: "no standard language exists", different semantics make transforming models between tools hard; "rigorous verification needs a stack of rigorous tools that is hard to sustain"; "the development of usable tools requires both strong science and significant engineering effort that is often impossible to find funding for". Mostly coordination and funding, partly design of a semantics; this is a weak leaf for a mathematical result, recorded for completeness
- practice: each group writes its own translation; the ARCH competition (S1, S4) shares benchmarks and tool results yearly but only a handful of tools take part
- math: a common formal semantics with proved-correct translations between the main hybrid-system formalisms
- mark: in source
- source: S4, S1

## Impressions
The people in the field say plainly why these methods have not entered everyday industry: not that the mathematics is missing, but that models drift from the machine, the specification languages are hard for engineers, human experts are needed for invariants, and tools are hard to sustain. This is a design-and-tooling diagnosis, which suits the project: the most promising leaves are the ones with a mathematical object on the critical path. Those are (a) completeness results for certificates and invariants (a method that fails with a proof of failure), (b) practical real-arithmetic decision, and (c) compositional synthesis with computable abstraction error. Two pages overturned something I assumed. I had thought that verified hybrid systems proofs were mostly limited by computing power; S2 says even small problems need human-supplied invariants because the problem is undecidable in general, so more computing alone will not fix it. And I had thought the field's main worry was scale; the Dagstuhl working group puts model upkeep and engineer-friendly specification first. Where a mathematical result would clearly not help: tool funding, regulator familiarity with formal artefacts (S4 notes some agencies, such as NSA for a cryptographic product, accept formal evidence while others do not understand it), and the public availability of human behaviour data.

## Not covered
Security-by-construction (S1 open problem 10, excluded by project rules), runtime monitoring of distributed systems, digital twins (touched only in the Dagstuhl talk list), the full ARCH competition reports (their host was not open), the many tool papers cited in S1. S1 sections 2 to 10 and most Dagstuhl talks were not read.
