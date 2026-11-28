# CHEM.nano.molecular-programming-and-chemical-react: Molecular programming and chemical reaction networks (result pass)

## Before reading
This topic studies chemical reaction networks (a list of reactions such as "A plus B gives C plus D") as programs. Results come in a few kinds. (1) What can be computed: discrete counts of molecules (stable computation, population protocols, semilinear sets) and continuous concentrations (mass-action rate equations, which are polynomial differential equations with a sign rule). (2) How fast and how robustly: speed independent of the inputs, convergence guarantees, behaviour when reactions can also run backwards or leak. (3) Complexity of analysing the networks: reachability, verification, equivalence between model variants. (4) Bridges from the abstract list of reactions down to real molecules (DNA strand displacement) and up to the large-volume limit (Kurtz). My held leaves already cover semilinear stable computation, fast majority and leader election, absolute concentration robustness, leaks, modular verification of DNA implementations and the large-volume limit (RP-386 to RP-391, T-P29, T-P41, RP-336 for reachability). From memory I expected here: which real numbers networks can compute, rate-independent computation, the cost of the DNA compilation, and a few open problems on error-free implementation. Because the owner works with Lean, I especially wanted to know how much of this has already been machine-checked.

## Sources
- S1 | https://arxiv.org/pdf/2607.13531 (Chen and Huang, "Ripple: an open, AI-formalized Lean 4 framework for computing with CRNs", v2 21 Jul 2026) | read in full: no (abstract, introduction, model-ladder section start, the section on gaps found by the formalization, the holonomic-series and 1/pi open-problem passages, conclusion; about two thirds of 13,000 words; I did not read the Lean code or the zeta(3) proofs) | what has been machine-checked in Lean 4 about chemical computation, with gaps found | new leaves: 7
- S2 | https://arxiv.org/pdf/2604.14355 (Kini and Doty, "Reverse-robust computation with chemical reaction networks", April 2026) | read in full: yes for abstract, introduction, conclusion and open questions (about 1500 of 8100 words); the proofs were not read | computation when reactions can run backwards | new leaves: 3
- S3 | https://arxiv.org/pdf/2607.12234 (Chen and Huang, "Bounded analog complexity", July 2026) | read in full: no (abstract, introduction start, conclusion; about 800 of 10,200 words) | time complexity of chemical computation when concentrations must stay bounded | new leaves: 2
- S4 | https://arxiv.org/pdf/2604.08859 (Anderson, Joshi, Nguyen, "Computing with reaction networks at input-independent speed: exponential and logarithmic functions", April 2026) | read in full: no (abstract, introduction, the section proving that exact computation of exp and ln needs initialisation, discussion; about 2500 of 11,700 words) | speed guarantees for chemical computation of transcendental functions; summaries of related work | new leaves: 5
- S5 | https://export.arxiv.org/api/query (abstracts only of arXiv 2604.17510, 2509.15584, 2512.20939, 2608.26305, 2608.11362, 2608.13302, 2609.17339) | read in full: no (abstract only) | further 2025 and 2026 results on reachability, model equivalence, stochastic transition systems, analog encodings, reversible computation, stability, energetic expressivity | new leaves: 8

## Result leaves
### R: Machine-checked foundations exist. The following are fully verified in Lean 4 with Mathlib, depending only on the three standard axioms and containing no unproved steps: Turing completeness of the general purpose analog computer (polynomial differential equations; Bournez, Graca and Pouly), Turing completeness of stochastic chemical reaction networks (Soloveichik, Cook, Winfree and Bruck), three population-protocol majority algorithms (three-state approximate majority with its n log n convergence time, the optimal exact majority protocol of Doty and others, a self-stabilizing exact majority protocol of Kanaya and others), Kurtz's large-volume limit theorem in three versions, and a theory of continuous-time Markov chains built from scratch.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Ripple framework, about 920 Lean files and 768 thousand lines, written predominantly by AI agents (S1, abstract, introduction, conclusion). Any target in this area must be beyond these; for the owner this is the nearest existing Lean base. Not independently checked by me.
- type: formalization of known theorems
- used: not used outside the field; reusable for other chemical and mean-field work
- mark: in source
- source: S1

### R: The theorem that every bounded certified polynomial system can be compiled into a large-population protocol (a chemical network with a fixed population, concentrations being fractions of it) computing the same real number needed an extra hypothesis that the published statement left implicit: the computed output may overshoot the interval from 0 to 1 while converging, so it cannot always be read as a population fraction. The fix is a saturating low-pass filter y' = (x minus y)(U minus y) with a rational ceiling U between the target and 1, and the repaired theorem holds with no extra hypothesis.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Found when formalising in Lean; the compile error exposed the gap (S1 section 6.1). Shows the value of machine checking for molecular-programming constructions.
- type: repair of a published proof
- used: not used
- mark: in source
- source: S1

### R: Chemical urn models and a hidden deep dependency: in the Ehrenfest-type urn model (n agents with two colours, k agents sampled and recoloured by a majority-type rule, proportion converging to a fixed point of a Bernstein polynomial) the computable numbers include algebraic numbers of every degree, and the proof needs the non-existence of solutions of x to the p minus y to the q equals 1 in primes p and q apart from 3 squared minus 2 cubed, which is Catalan's conjecture (Mihailescu 2002); the elementary descent of Cassels (1960) gives only that p divides y and q divides x, and that was formalised (45 declarations).
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: S1 section 6.2. The model computes a dense set of algebraic numbers and excludes almost every rational. Whether Mihailescu's theorem itself is in Lean was not stated in the pages I read.
- type: dependency discovered by formalization
- used: not used
- mark: in source
- source: S1

### R: Real numbers computable by chemical reaction networks. Definition used in the Lean work: a real number alpha is CRN-computable if some polynomial initial value problem with rational data has a bounded coordinate y with absolute value of y(t) minus alpha at most C times e to the minus t for all t. Proven in the framework: e, pi, ln 2, Euler's constant, the Dottie number, Catalan's constant and (new, 2026) Apery's constant zeta(3), the last through its Fermi-Dirac integral form.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: S1 sections 3.2, 3.3 and 7. Positive algebraic numbers are exactly those computable in the Lyapunov sense (Fletcher, Klinge, Lathrop, Nye and Rayman, cited in S4).
- type: closure and characterisation of computable reals
- used: not used
- mark: in source
- source: S1

### R: Open: a general holonomic-series theorem. Find hypotheses on a sequence a_n satisfying a linear recurrence with polynomial coefficients under which the sum of a_n (or the limit of b_n over a_n) is provably CRN-computable at a stated rate. The encoding of the generating function's linear differential equation as a polynomial system works for zeta(3) but the exact rational seed is blocked by a neutral mode (a direction that neither grows nor decays), so exactness there came from the integral route. Multiple zeta values, which need several-variable holonomic systems, and period integrals via Picard-Fuchs equations are further open extensions.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: open
- detail: Stated as future work in S1 section 7 (formalised Frobenius theory at the Apery singular point exists). Missing: the abstraction of the singular-point argument into reusable hypotheses and a resolution of the seeding problem.
- type: general theorem from a worked example
- used: not used
- mark: in source
- source: S1

### R: Open: can Ramanujan's modular series for 1 over pi be realised by a polynomial initial value problem with rational data whose limit is exactly pi, starting at the singular point (without seeding the system away from it with a truncated Taylor polynomial)? The compiled system approximates pi to any precision but its limit is pi plus a bounded error; the obstruction is that the start point is both a singular point of the series' differential equation and a fixed point of the polynomial drive, so no rational start leaves it.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: open
- detail: S1 section 8. Note this does not say pi is not CRN-computable (pi over 4 is computed via arctan 1); the open point is the series route. The same barrier, with a near-escape through a companion solution, appears for zeta(3).
- type: exactness obstruction at a singular point
- used: not used
- mark: in source
- source: S1

### R: Reversible chemical networks: the numbers computable by networks whose reactions are all reversible (RevCRN) include all rationals strictly; positive algebraic numbers equal the Lyapunov-computable reals and equal those computable by one-species reversible networks; those computable by detailed-balanced reversible networks form a subset of the algebraic numbers; the exact relation between RevCRN-computable and real-time-CRN-computable reals is open, and a general hierarchy inside RevCRN is conjectured.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: partial
- detail: arXiv 2608.11362 (S5 abstract only). Motivated by Landauer and Bennett on energy saving by reversible computing.
- type: classification of computable reals by model
- used: not used
- mark: in source
- source: S5

### R: Reverse-robust computation: if a reaction network is allowed to run reactions backward or forward up to a cutoff, after which only forward steps occur, with the requirement that from every state reachable by any mixture of forward and reverse steps a correct stable state is reachable by forward steps alone, then exactly the semilinear predicates and semilinear functions can be computed, without an initial leader, and the existing constructions for the irreversible model already work unchanged; the proofs use invariants (linear combinations of species counts preserved by every reaction, hence by their reverses).
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Kini and Doty 2026 (S2). Reconciles the theory with the fact that all real reactions are reversible, at least slowly. A trap example (reactions that never fire forward but destroy the output once reversed) shows why the new notion is stronger.
- type: robustness of a known characterisation
- used: not used
- mark: in source
- source: S2

### R: Open: a necessary and sufficient condition on a stably computing network for being reverse-robust. Conjecture of Kini and Doty: absence of "trap" reactions (reactions that cannot occur forward but can fire after reverse steps and then lead to a dead state) is sufficient, so any stably computing network is made reverse-robust by deleting such reactions without changing its correctness.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: open
- detail: S2 conclusion: they could not construct a counterexample without a trap reaction. A checkable criterion would turn into a verification tool.
- type: conjectured criterion
- used: not used
- mark: in source
- source: S2

### R: Open: a formal model of computation in which reverse reactions may always occur, not only transiently. Stability cannot be required (any state can be reversed), so the proposal is "favourability": the correct answer is present most of the time at equilibrium. No definition with a characterisation theorem exists.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: open
- detail: Posed in S2 conclusion. Linked to thermodynamic binding networks, which also ask for correct equilibrium states.
- type: new computation model
- used: not used
- mark: in source
- source: S2

### R: Input-independent speed: arithmetic (addition, multiplication, inversion, and so on) can be computed by mass-action reaction networks whose convergence rate is bounded below independently of the input values and of the number of steps in the computation, since module steps run in parallel; direct (not truncated-series) modules for the exponential and logarithm with the same property, mass-action, valid on the full positive domain for the logarithm (the paper's most complete construction, built by composing several modules), and any feedforward composition of these has speed independent of chain length.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Anderson and Joshi 2025; Anderson, Joshi and Nguyen 2026 (S4). The exponential and logarithm modules require special initial values on a compatibility manifold (for example x(0) equal to ln z(0)). Rate constants are fixed at 1; extending to general rates is said to need new ideas.
- type: speed guarantee independent of input
- used: not used
- mark: in source
- source: S4

### R: Impossibility of self-correcting exponential and logarithm: no mass-action network can stabilise the exponential or the logarithm from a full-dimensional set of initial conditions of its intermediate and output species, because the functions so stabilisable are exactly the real algebraic functions (Hemery and Fages) and ln and exp are transcendental; hence some initialisation sensitivity is unavoidable for any direct network computing them.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: argument in S4 section 6 (uses only the necessity direction of the Hemery-Fages result). A precise statement of what error in initial values is tolerable as a function of the output error is not given.
- type: impossibility result for a design goal
- used: not used
- mark: in source
- source: S4

### R: Open: input-independent-speed networks for other transcendental functions, for general rate constants (not all equal to 1), and with initial-value tolerance: the exponential and logarithm are first test cases and the paper's discussion says basic structural questions remain.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: open
- detail: S4 discussion. Related fact: real-time computation (output within 2 to the minus t of target for all t at least 1) by networks reaches all algebraic numbers (Huang, Klinge, Lathrop, Li and Lutz), whereas the Hartmanis-Stearns conjecture says no irrational algebraic number is computable in real time by a Turing machine; the conjecture remains open (S4 introduction).
- type: program of constructions
- used: not used
- mark: in source
- source: S4

### R: Instantaneous arithmetic by ratio encoding: encode a number as the ratio of two species concentrations; if modules satisfy two easily checked structural conditions then every finite feedforward composition computes the arithmetic expression with every intermediate and output ratio correct at every positive time; modules for identity, inversion, multiplication and addition satisfy them, giving truncated power series and matrix products with network size proportional to the operation count.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: arXiv 2608.26305, August 2026 (S5 abstract only). Reading out the answer needs a division, and signed values need a rectified subtraction; the cost of readout is flagged by the authors as a separate resource.
- type: exact-at-all-times composition theorem
- used: not used
- mark: in source
- source: S5

### R: Bounded analog complexity: any polynomial differential-equation system can be compiled into one whose variables stay in compact intervals (bounded surrogate compilation), preserving limits, with the wall-clock time of the compiled system polynomial in the arc length and time of the original; there are bounded constructions computing the constant 1 with time to precision r nats of order r, r log r (Lambert W based), r to the n, and a tower of iterated logarithms realising every level of the elementary exponential hierarchy; bounded systems are closed under taking powers alpha to the beta with time equal to the harder input, and compilation to chemical networks via dual rail preserves the time class.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: Chen and Huang 2026 (S3). Open (S3 conclusion): whether Turing-complete simulation is possible in entirely bounded polynomial state with rational coefficients, since known constructions store the tape in variables growing like 10 to the n.
- type: complexity theory with a physical boundedness constraint
- used: not used
- mark: in source
- source: S3

### R: Open: Turing-complete simulation by a mass-action reaction network or rational-coefficient polynomial system whose state variables all stay in a bounded set, with time polynomial in the machine's running time.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: open
- detail: Left open in S3 conclusion. Existing constructions use unbounded variables. A bounded-universality theorem would settle what a finite-concentration pot can compute in polynomial wall-clock time.
- type: universality under physical constraints
- used: not used
- mark: in source
- source: S3

### R: Reachability in restricted networks with inhibition: in networks where some reactions can be inhibited by the presence of species, with reactions limited to unimolecular and bimolecular and to deleting-only or volume-preserving types, reachability stays in polynomial time for deletion-only networks with priorities in most cases but is NP-complete in one case, is mostly NP-complete for deletion-only inhibitory networks, and is PSPACE-complete even for reactions with one input and one output; fixed-parameter-tractable algorithms exist for most cases. General reachability is Ackermann-complete.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: arXiv 2604.17510 (S5 abstract only). Complements RP-336, which gives the general Ackermann-complete result.
- type: complexity map of a model family
- used: not used
- mark: in source
- source: S5

### R: Equivalence of extended reaction-network models: a "void genesis" network (a species count is incremented whenever any other species count drops to zero) is Turing universal, and inhibitor species, reactions at different speeds, parallel reaction firing and even growing volume are all polynomially equivalent to it by simulation, so none gives more power than detecting that a count is zero.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: arXiv 2509.15584 (S5 abstract only). The equivalence is stronger than both being Turing universal.
- type: polynomial equivalence between model variants
- used: not used
- mark: in source
- source: S5

### R: Stochastic well-structured transition systems (a class containing population protocols, chemical reaction networks and gossip models, with a random scheduler) cannot implement a phase clock that stays accurate: any phase clock either stops or ticks too fast after polynomially many expected steps; every terminating computation finishes or fails in expected polynomial time; with a total order or an equivalence relation on agents they compute exactly the languages in BPP, and without it exactly the symmetric languages in BPL.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: arXiv 2512.20939, December 2025 (S5 abstract only). Limits what a clock made from a well-mixed pot can do.
- type: impossibility and exact characterisation
- used: not used
- mark: in source
- source: S5

### R: Rate-independent continuous computation: the functions computed by continuous chemical networks whose output does not depend on rate constants are exactly the piecewise rational linear functions; continuous networks are strongly Turing complete and can be compiled from mathematical functions (Fages, Le Guludec, Bournez, Pouly); stochastic networks can robustly approximate any discrete probability distribution in stationarity (Cappelletti, Ortiz-Munoz, Anderson and Winfree); mass-action networks can implement neural networks with exponentially fast convergence from any initial condition (Anderson, Joshi and Deshpande).
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: proven
- detail: named as prior work in S4 introduction (Chen, Doty, Reeves and Soloveichik for the piecewise-linear result); I read the sentence, not the papers.
- type: characterisations and universality
- used: not used outside the field
- mark: in source
- source: S4

### R: Input-to-state stability of reaction networks: weakly reversible networks with nonzero deficiency and several linkage classes are input-to-state stable (outputs stay bounded under bounded changing inputs), and so are some non-weakly-reversible networks through linear conjugacy; this is used to justify layer-by-layer composition of molecular computations.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: partial
- detail: arXiv 2608.13302 and companions 2512.07116, 2510.13116 (S5 abstract only). Missing: quantitative stability margins as a function of network size for composition of many layers.
- type: composition-friendly stability
- used: not used
- mark: in source
- source: S5

### R: Open: expressivity of thermodynamically consistent networks. Trained networks built from ligation and cleavage steps fit nonmonotonic polynomials with expressivity growing only logarithmically with the number of reactions, and nonequilibrium drive (thermodynamic force breaking detailed balance) is the most effective single resource; a proved upper bound on the polynomial degree computed at steady state by a network with n reactions and a given drive is not known.
- topic: CHEM.nano.molecular-programming-and-chemical-react
- status: open
- detail: arXiv 2609.17339 (S5 abstract only); the finding is numerical training, not a theorem. The proposed theorem is my own.
- type: expressivity bound under thermodynamic constraints
- used: not used
- mark: own
- source: S5

## Link hints
- Bounded Turing-complete simulation (open) with V-562: self-timed molecular systems need computation that stays bounded and has a stated time.
- Phase clock impossibility with V-562: a no-go for clocks from a single well-mixed pot, shaping what a distributed clock must add.
- Reverse-robust computation with V-034: compiling any specified reaction network into real molecules needs the specification to survive reversible reactions.
- Reverse-robust criterion (trap-free conjecture) with V-034: a checkable criterion could be built into the compiler.
- Machine-checked foundations (Ripple) with V-034: a verified base to extend to a verified compilation to strand displacement.
- Input-independent speed with V-563: analog co-processors with certified convergence time and accuracy.
- Bounded analog complexity with V-563: wall-clock time guarantees under bounded variables for analog solvers.
- Instantaneous arithmetic with V-035: molecular classifiers that read marker concentrations and decide, using ratio-encoded arithmetic that is exact at all times.
- Input-to-state stability with V-010: composition of unreliable molecular layers with bounded error.
- Reverse-robust computation with V-011: DNA logic circuits where all reactions are slightly reversible.
- Absence of a self-correcting exponential and logarithm with V-035: classifiers that need such functions need to control initial amounts.
- Thermodynamic expressivity with V-565: copying networks that run on a free-energy drive.

## Impressions
The most transferable results are those that bring the theory in line with physics: reverse-robustness (all reactions reversible), boundedness (finite concentrations) and thermodynamic consistency. All three lead to precisely stated open questions. The Ripple paper shows that machine-checked mathematics of chemical networks is already possible at scale, and that it found real errors, so a target in this area should either extend that base or be a statement outside it. The reverse-robust trap conjecture and the bounded Turing-universality question are small enough to be attacked by machine; the open 1/pi series question is a clean problem about exactness at a singular point.

## Not covered
Strand-displacement compilation costs (the bound on fuel overhead in RP-389 and V-034, including the thesis result mentioned in the value list), kinetic proofreading in networks, deficiency theory and global attractor conjecture (held in other topics, RP-335, RP-1166), rule-based and spatial models, and the full Lean development which I did not read. The zeta(3) proofs and the section on how the AI-written formalization was produced were not read.
