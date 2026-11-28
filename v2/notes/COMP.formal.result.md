# COMP.formal: Programming languages, logic and formal methods (result pass)

## Before reading
This subfield produces: decidability and complexity classifications (which verification questions can be answered by an algorithm, and at what cost); sound proof rules (compositional reasoning, separation logic, refinement); algorithms with proved guarantees (reactive synthesis, model checking, proof-producing solvers); type systems whose well-typed programs provably avoid a class of error; and verified artifacts (compilers, kernels, checkers). The strongest transferable pattern is "certificate plus small trusted checker": an untrusted heavy computation emits evidence that a tiny verified program checks. Second pattern: contracts (assume-guarantee) that let a proof about parts imply a proof about the whole. Search note: the shared web search budget was exhausted before any search ran, and only three Wikipedia pages were fetched (two were stubs or 404). Almost all leaves are therefore own knowledge, with no recent-breakthrough sweep.

## Sources
- S1 | https://en.wikipedia.org/wiki/Reactive_synthesis | read in full: yes | stub: Church 1962 synthesis problem, temporal-logic specs to state machines | new leaves: 0
- S2 | https://en.wikipedia.org/wiki/Hybrid_automaton | read in full: yes (via summary) | reachability undecidable in general; decidable subclasses (timed, initialized rectangular, piecewise-constant derivative) | new leaves: 1
- S3 | https://en.wikipedia.org/wiki/Assume-guarantee_contract | read in full: no | page returned 404 | new leaves: 0

## Result leaves
### R: Reachability is undecidable for hybrid automata with as few as three continuous variables, but decidable for timed automata, initialized rectangular automata and one-dimensional piecewise-constant-derivative systems.
- topic: COMP.formal.program-verification-and-static-analysis
- status: proven
- detail: Henzinger, Kopke, Puri, Varaiya 1998 (what is decidable about hybrid automata); Alur and Dill 1994 for timed automata.
- type: decidability boundary
- used: timed-automata model checkers (UPPAAL) in embedded design; the boundary guides tool design
- mark: in source
- source: S2

### R: Linear temporal logic reactive synthesis (build a controller from a specification, or prove none exists) is doubly exponential in the specification, but for the GR(1) fragment (guarantees under assumptions of "infinitely often" form) it is polynomial in the state space.
- topic: COMP.formal.program-synthesis
- status: proven
- detail: Pnueli and Rosner 1989 (hardness); Piterman, Pnueli, Sa'ar 2006 (GR(1) fragment).
- type: complexity classification
- used: robotics mission planning, protocol and arbiter synthesis (Spectra, SYNTCOMP)
- mark: own
- source: prior

### R: Controllers for continuous plants can be synthesised from temporal specifications through finite abstractions (symbolic models) with a proved simulation or bisimulation relation, but abstraction size grows exponentially in state dimension; a scalable abstraction for ten or more continuous dimensions with proved approximation error is open.
- topic: COMP.formal.program-synthesis
- status: partial
- detail: Tabuada 2009, Girard and Pappas on approximate bisimulation; tools SCOTS, Pessoa handle roughly 3 to 6 dimensions.
- type: construction with proved guarantee
- used: academic prototypes of cruise and lane-keeping controllers
- mark: own
- source: prior

### R: Compositional assume-guarantee reasoning: if component A guarantees G under assumption H and the environment guarantees H, the composition guarantees G; circular assumptions are sound for safety properties (via induction on time) and unsound in general for liveness.
- topic: COMP.formal.program-verification-and-static-analysis
- status: proven
- detail: Misra and Chandy 1981; Abadi and Lamport 1995 (composing specifications); Henzinger et al. 1998 (liveness caveats).
- type: local rule gives global property
- used: hardware protocol verification, aerospace contract tools
- mark: own
- source: prior

### R: An algebra of contracts (assume-guarantee pairs) with refinement, conjunction, parallel composition and quotient, giving a theory in which a system contract can be split into component contracts algorithmically.
- topic: COMP.formal.type-systems-and-program-semantics
- status: proven
- detail: Benveniste, Caillaud, Nickovic, Passerone, Raclet, Reinkemeier, Sangiovanni-Vincentelli, Damm, Henzinger, Larsen (meta-theory of contracts, 2012-2018); Incer et al. (Hypercontracts, quotient algebra).
- type: algebraic framework
- used: tools such as Pacti, OCRA, in systems engineering research
- mark: own
- source: prior

### R: Contract-based design with physically meaningful contracts (timing, thermal, power, mass flow) has no accepted theory that propagates quantitative bounds through composition with a proved tightness; the best known quantitative contract theories give sound but often loose bounds.
- topic: COMP.formal.program-verification-and-static-analysis
- status: open
- detail: probabilistic and signal-temporal-logic contracts exist; tightness and scaling not established.
- type: open problem with record of attempts
- used: not used outside the field
- mark: own
- source: prior

### R: Separation logic proof rules (frame rule) allow local reasoning about heap-manipulating programs, and concurrent separation logic extends it to shared memory; Iris gives a machine-checked higher-order foundation.
- topic: COMP.formal.program-verification-and-static-analysis
- status: proven
- detail: Reynolds, O'Hearn 2001; Brookes, O'Hearn 2004; Jung et al., Iris 2015-2018.
- type: local rule gives global property
- used: Facebook Infer, verified file systems, RustBelt
- mark: own
- source: prior

### R: Soundness of Rust's ownership type system, including a model of unsafe library code, is machine-checked (RustBelt); extending it to full weak-memory concurrency and the complete standard library is incomplete.
- topic: COMP.formal.type-systems-and-program-semantics
- status: partial
- detail: Jung, Jourdan, Krebbers, Dreyer 2018; follow-ups on Stacked and Tree Borrows aliasing models.
- type: type system with safety theorem
- used: informs Rust compiler and Miri checks
- mark: own
- source: prior

### R: Dimension and unit type systems: a program that type-checks under units-of-measure rules is dimensionally consistent, and by Buckingham pi style parametricity results, functions on dimensioned quantities are invariant under unit rescaling.
- topic: COMP.formal.type-systems-and-program-semantics
- status: proven
- detail: Kennedy 1994-97 (dimension types, free-theorem consequences); implemented in F#.
- type: type system enforcing a physical invariant
- used: F# units of measure; little used in industrial simulation or control code
- mark: own
- source: prior

### R: Resource-bound type systems (amortised resource analysis) infer polynomial bounds on time or memory of functional programs by linear programming, with a proof that the bound is sound.
- topic: COMP.formal.type-systems-and-program-semantics
- status: proven
- detail: Hofmann and Jost 2003; Hoffmann, Aehlig, Hofmann 2012 (multivariate polynomial bounds, RaML).
- type: type system with quantitative guarantee
- used: research tools; worst-case execution time analysis uses other methods
- mark: own
- source: prior

### R: Refinement and session types guarantee deadlock freedom and protocol conformance for communicating components; multiparty session types project a global protocol to local types so that the composition is deadlock-free.
- topic: COMP.formal.type-systems-and-program-semantics
- status: proven
- detail: Honda, Yoshida, Carbone 2008; Scalas and Yoshida 2019 (less is more).
- type: local rule gives global property
- used: research tools and some Rust and Scala libraries
- mark: own
- source: prior

### R: Deductive verification of hybrid programs: differential dynamic logic has a sound and relatively complete proof calculus over the reals (complete relative to differential equations), mechanised in KeYmaera X.
- topic: COMP.formal.program-verification-and-static-analysis
- status: proven
- detail: Platzer 2008-2017; completeness relative to continuous dynamics.
- type: proof calculus
- used: verified train, aircraft collision avoidance (ACAS X) and robot-speed-and-separation proofs
- mark: own
- source: prior

### R: Barrier certificates: if a function of the state is nonpositive on initial states and positive on unsafe states and does not increase along the dynamics, the system never reaches the unsafe set; polynomial barriers are found by sum-of-squares programming.
- topic: COMP.formal.program-verification-and-static-analysis
- status: proven
- detail: Prajna and Jadbabaie 2004; Ames et al. control barrier functions 2017 turn it into a safe controller.
- type: certificate of safety
- used: safety filters in robotics research and some automotive prototypes
- mark: own
- source: prior

### R: Scalable verification of hybrid systems with tens to hundreds of continuous variables and nonlinear dynamics, with proved over-approximation, is open; the best tools (support-function and Taylor-model methods) handle linear systems with hundreds of variables but nonlinear ones only to about ten.
- topic: COMP.formal.program-verification-and-static-analysis
- status: open
- detail: ARCH-COMP competition record shows tool limits; no polynomial-time scheme for guaranteed tight nonlinear flowpipes.
- type: open problem with record of attempts
- used: not used outside the field
- mark: own
- source: prior

### R: Proof-producing SAT solvers: modern solvers emit clausal proofs (DRAT, LRAT, and versions with extended resolution) that formally verified checkers (cake_lpr, verified in CakeML/HOL4 and Isabelle) validate, including for the Boolean Pythagorean triples problem (200 terabytes) and Keller's conjecture.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: Heule et al. 2016, 2020; Tan, Heule, Myreen 2021 (verified LRAT checker).
- type: certificate plus small checker
- used: hardware equivalence checking, SAT competition requires proofs
- mark: own
- source: prior

### R: Proof logging for stronger reasoning (pseudo-Boolean proofs with VeriPB covering cardinality, symmetry, graph-isomorphism and constraint-programming solvers; SMT proofs with Alethe/cvc5 covering most theories) exists, but proof production for the full set of solver preprocessing and bit-vector reasoning remains incomplete.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: partial
- detail: Gocht, Nordstrom et al. 2020-2024; cvc5 proof work 2022; see existing leaves R2-OPS-019 to R2-OPS-024.
- type: certificate plus small checker
- used: some solver competitions; not used in industrial verification flows
- mark: own
- source: prior

### R: Verified compilation: CompCert proves that compiled code behaves as the source semantics specifies; CakeML verifies a full compiler for a functional language down to machine code; seL4 proves binary correctness of a microkernel.
- topic: COMP.formal.type-systems-and-program-semantics
- status: proven
- detail: Leroy 2006-2009; Klein et al. 2009; Kumar et al. 2014.
- type: verified artifact
- used: avionics (CompCert), defence and aerospace (seL4)
- mark: own
- source: prior

### R: Translation validation and certified controller implementation: a proof that a discrete-time controller implementation (fixed-point, delays, sampling) preserves a Lyapunov stability certificate from the continuous design, checkable by a verified tool, exists for linear controllers; for nonlinear and model-predictive controllers with solvers in the loop it does not.
- topic: COMP.formal.program-verification-and-static-analysis
- status: partial
- detail: Feron and coworkers on Lyapunov certificates in code (annotated C, 2010 onward); Roux et al. on floating-point.
- type: certificate carried to code
- used: research demonstrations (Frama-C annotated flight code)
- mark: own
- source: prior

### R: Counterexample-guided inductive synthesis (CEGIS) with a solver as verifier terminates and returns a correct program when the candidate space is finite; for syntax-guided synthesis, bounded-size search is complete but no polynomial bound exists, and synthesis of loop invariants with a completeness guarantee is open for nonlinear arithmetic.
- topic: COMP.formal.program-synthesis
- status: partial
- detail: Solar-Lezama 2006; Alur et al. 2013 (syntax-guided synthesis); SyGuS competition.
- type: algorithm with proved guarantee
- used: Microsoft Excel flash-fill, compiler superoptimisers, controller parameter synthesis
- mark: own
- source: prior

### R: Certified synthesis of control programs for programmable logic controllers from temporal specifications (IEC 61131 code with proof that it meets the spec for all environment behaviour allowed by the assumptions) is demonstrated on small plants but no result covers plant-scale logic with timing and safety interlocks.
- topic: COMP.formal.program-synthesis
- status: open
- detail: reactive-synthesis case studies (e.g. Spectra applied to automation); scaling blocked by specification size and state explosion.
- type: open problem with record of attempts
- used: not used outside the field
- mark: own
- source: prior

### R: Parameterised verification: for many cache-coherence and mutual exclusion protocols, a cutoff theorem shows that checking a small fixed number of processes proves correctness for any number; a general cutoff or decision procedure for protocols with arbitrary topologies and data is undecidable, with many decidable fragments.
- topic: COMP.formal.program-verification-and-static-analysis
- status: partial
- detail: Emerson and Namjoshi 1995; Abdulla et al. regular model checking, well-structured systems; Apt and Kozen 1986 undecidability.
- type: cutoff / threshold result
- used: protocol design at chip makers (parameterised models in Murphi)
- mark: own
- source: prior

### R: Linearizability and weak-memory verification: concurrent data structures can be proved linearizable against specified memory models (C11, ARM, x86-TSO); full decision procedures exist only for bounded settings, and checking linearizability is undecidable for unbounded threads.
- topic: COMP.formal.program-verification-and-static-analysis
- status: partial
- detail: Alur et al. 2000; Bouajjani et al. 2013; Kang et al. promising semantics 2017.
- type: classification
- used: model-checking tools for lock-free code (GenMC, CDSChecker)
- mark: own
- source: prior

### R: Interactive theorem prover formalisations of large proofs (Four Colour Theorem, Kepler conjecture / Flyspeck, Feit-Thompson, Liquid Tensor Experiment, Fermat's Last Theorem effort in Lean) show that large mathematical statements can be checked end to end by a small kernel.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: Gonthier 2005, 2012; Hales et al. 2017; Scholze and Commelin 2022.
- type: verified artifact
- used: proof assistants adopted by some industries, not yet for production mathematical software
- mark: own
- source: prior

### R: Runtime monitoring with a verified fallback (the "simplex" architecture): a verified safety controller plus a switching rule guarantees safety regardless of what an untrusted (including learned) controller outputs, provided the switch fires while recovery is still possible.
- topic: COMP.formal.program-verification-and-static-analysis
- status: proven
- detail: Sha 2001 simplex architecture; Mitsch and Platzer 2016 ModelPlex verified monitors; Seto et al.
- type: certified safe wrapper around untrusted component
- used: ACAS-style avionics, research robots and vehicles
- mark: own
- source: prior

### R: Proofs that a learned neural-network controller satisfies a safety specification over its whole input range: complete verifiers (branch and bound, alpha-beta-CROWN) handle networks with up to roughly a million neurons for simple properties; closed-loop verification with the physical plant over long horizons is open.
- topic: COMP.formal.program-verification-and-static-analysis
- status: partial
- detail: VNN-COMP competition 2020-2024; closed-loop reachability tools (NNV, JuliaReach) limited by wrapping effect.
- type: open problem with record of attempts
- used: aircraft collision avoidance neural compression (ACAS Xu) research
- mark: own
- source: prior

### R: Property-based, model-based and conformance testing with proved coverage: for finite-state specifications, the W-method and its successors give a test suite that is complete for all implementations with at most a stated number of extra states; tight bounds for timed and hybrid conformance are open.
- topic: COMP.formal.software-engineering-and-testing
- status: partial
- detail: Chow 1978; Vasilevskii 1973; hybrid conformance (Abbas, Fainekos) is partial.
- type: complete test suite
- used: protocol conformance testing in telecoms
- mark: own
- source: prior

### R: Decision procedures for the first-order theory of real closed fields (cylindrical algebraic decomposition, doubly exponential) and its use in verification; polynomial-time procedures for fixed alternation exist, and proof-producing versions (certificates checkable in a proof assistant) cover only parts.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: partial
- detail: Tarski 1951; Collins 1975; Basu, Pollack, Roy 1996; nlsat, MCSAT 2012; Positivstellensatz certificates.
- type: decision procedure
- used: KeYmaera X, SMT solvers for nonlinear arithmetic
- mark: own
- source: prior

## Link hints
- Simplex architecture with V-117: verified runtime monitor with safe fallback is exactly the safety case structure asked for.
- Simplex architecture with V-075: certified envelope around an adaptive flight controller.
- Barrier certificates with V-118: speed-and-separation guarantee for robots near people.
- Barrier certificates with V-015: collision probability evidence for dense air traffic, by certificate instead of test.
- Differential dynamic logic with V-125: deductive route to hybrid-system verification at vehicle scale.
- Differential dynamic logic with V-085: proofs of collision-free sequencing.
- Contract algebra with V-122: interface contracts for plug-and-play production modules.
- Contract algebra with V-013: component contracts for inverter-only grid stability across makers.
- Reactive synthesis (GR(1)) with V-121: controller programs generated from a specification.
- Certified synthesis of control programs with V-121: proof that generated logic meets spec.
- Controller implementation certificate with V-128: carry a stability proof into code.
- Controller implementation certificate with V-119: certified solve time and feasibility on cheap chips.
- Proof-producing SAT with V-006: whole-chip proof relies on checkable solver evidence.
- Proof logging for solvers with V-006: unpredictable proof methods get independent checkers.
- Parameterised verification cutoffs with V-071: coherence protocols for all core counts.
- Separation logic with V-061: verified kernel adopted step by step.
- Concurrent verification on weak memory with V-066: lock-free structures on weak hardware.
- Verified compilers with V-076: avionics software proved against specification.
- Amortised resource type systems with V-127: proved timing bounds in embedded code.
- Dimension types with V-092: units and constraints correctness in controller code.
- Neural network verification with V-120: guarantees for learned controllers.
- Barrier certificates with V-082: recovery from actuator failure.
- Abstraction-based synthesis with V-124: decentralised robot rules with proved completion.

## Impressions
Most transferable: certificate-plus-small-checker (proof logs, barrier certificates, Lyapunov certificates in code), and the simplex pattern, a verified shell around an untrusted component. Both fit any capability that asks for evidence replacing testing: avionics, vehicles, robots, chips. Contracts are the likely route to V-122 and V-013, but the quantitative (physical bound) version is not mature. The gap between continuous-time proofs and discrete code (V-128) looks under-served.

## Not covered
Recent breakthrough sweep (no searches possible), quantum program verification, probabilistic programming guarantees (existing STA-011), smart contract verification (security excluded), gradual and dependent types in depth, abstract interpretation precision theory, termination analysis, model counting and constraint programming, and compiler optimisation correctness beyond CompCert.
