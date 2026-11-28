# ENG.control.hybrid-systems-and-safety-verification: Hybrid systems and safety verification (result pass)

## Before reading
Hybrid systems are machines whose state mixes a continuous part that flows (position, temperature, charge) with a discrete part that jumps (a controller mode, a gear, a switch). The theory produces five kinds of result. (1) Decidability maps: for each restricted class of hybrid automaton, whether a computer can always decide if a bad state is reachable, drawn sharply (timed automata yes, three-dimensional piecewise-constant systems no). (2) Number-theoretic open problems hiding inside the simplest cases (the Skolem problem, reachability for a piecewise-affine map of the line). (3) Proof systems and certificates (differential dynamic logic, invariants, barrier functions, Lyapunov-type functions), some of which are complete and some of which only give sufficient conditions. (4) Abstraction and bisimulation results that replace a continuous model by a finite one with a guarantee. (5) The stochastic extensions. The parent note already holds: differential dynamic logic completeness, barrier certificates, Hamilton-Jacobi reachability, scalable zonotope reachability, the simplex architecture, GR(1) synthesis, assume-guarantee contracts, control barrier function leaves. I do not repeat them. From memory before reading: undecidability of reachability for general hybrid automata (Henzinger et al. 1995), decidability of initialized rectangular automata, the two-dimensional positive result of Asarin-Maler-Pnueli, delta-decidability, the joint spectral radius results, o-minimal bisimulation, the Skolem problem.

## Sources
- S1 | https://arxiv.org/pdf/1503.04928v1 (Krishna and Trivedi, "Hybrid automata for formal modeling and verification of cyber-physical systems", 2015) | read in full: no | read the introduction, section III (undecidability and the bisimulation route), section IV (decidable subclasses: initialized rectangular, piecewise-constant derivative, integration graphs, energy automata, constant-rate multi-mode) and the summary; skipped the modelling examples in section II and the reference list | new leaves: 5
- S2 | https://arxiv.org/pdf/1805.05729 (Bournez and Pouly, "A survey on analog models of computation", section 2.4 on models from verification) | read in full: no | read section 2.4 and the start of 2.4.1 only (about two pages); the rest is about analog computation and was not read | new leaves: 4
- S3 | https://arxiv.org/pdf/2101.07491v2 (Lavaei, Soudjani, Abate and Zamani, "Automated verification and synthesis of stochastic hybrid systems: a survey", 2021) | read in full: no | read the abstract and introduction, and the text of Open Problems 1 to 10 with their surrounding paragraphs (sections 4 to 8 and 12); skipped the tool descriptions, the case studies and most of sections 9 to 11 | new leaves: 7
- S4 | https://arxiv.org/pdf/2311.09786 (Badings, Romao, Abate and Jansen, "Correct-by-construction control for stochastic and uncertain dynamical models via formal abstractions", 2023) | read in full: yes (nine pages) | an interval-Markov-decision-process abstraction framework with probability certificates, and its two open challenges | new leaves: 4
- S5 | https://arxiv.org/abs/2004.14561 (Tan and Platzer, "An axiomatic approach to existence and liveness for differential equations", 2020) | read in full: no (abstract page only) | the abstract: liveness of differential equations derived from invariance, whose axiomatisation is complete | new leaves: 1

What a page contradicted: I had assumed the discrete-time Skolem question was settled in low order only by hard number theory. S2 adds that the continuous-time version has recently been tied to conjectures from transcendental number theory, which makes it a worse candidate for a proof assistant than the discrete version. Also, the stochastic survey S3 states that its main guarantee type (a lower bound on satisfaction probability through interval abstractions) is one-sided: no result bounds the gap in both directions (Open Problem 4).

## Result leaves
### R: Reachability is undecidable for piecewise-constant derivative systems in three or more dimensions, yet decidable in two. A system where space is cut into polyhedral regions and in each region everything moves at one constant velocity vector cannot, in three dimensions, be checked for whether a trajectory from a point reaches a target; every level of the arithmetical hierarchy can be recognised by such a system of some finite dimension. In the plane there is an algorithm, extended to piecewise-Hamiltonian systems and to simple planar differential inclusions.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Asarin, Maler and Pnueli 1995 (undecidability for three or more variables, algorithm for two); Cerans and Viksna (piecewise-Hamiltonian); Asarin, Schneider and Yovine (planar differential inclusions); all as reported in S1. Missing: nothing for this class; the point is that the simplest-looking switching dynamics already sits at the boundary.
- type: decidability boundary by dimension
- used: not used outside the field; background for why tools give only semi-algorithms
- mark: in source
- source: S1

### R: Decidable classes of hybrid automata. LTL model checking (checking any property stated in linear temporal logic) is decidable for timed automata and for initialized rectangular hybrid automata, where every mode change that alters a variable's rate resets that variable; it is undecidable for multi-rate automata that are not initialized.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Alur and Dill 1994 (timed automata); Henzinger, Kopke, Puri and Varaiya 1998 (initialized rectangular, by rescaling all rates to one and reducing to timed automata, using lower-rate and upper-rate shadow variables). Missing: the large gap between this class and what a designer actually models (nonlinear flows, non-initialized resets); the open question is for which natural but non-initialized designs a reduction exists.
- type: decidable class by restriction on resets
- used: timed automata in tools (UPPAAL, Kronos); rectangular automata in HyTech and PHAVer
- mark: in source
- source: S1

### R: Constant-rate multi-mode systems. For a system that may use any mode at any time, with only a global invariant region and each mode a constant velocity, reachability and schedulability are solvable in polynomial time when the start is strictly inside the invariant; adding either local invariants or guards makes reachability undecidable. For bounded-rate versions the schedulability question is decidable.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Alur, Trivedi and Wojtczak (as reported in S1). A pure design-rule result: a free-switching controller has a polynomial test, one with guards does not. Missing: any extension to nonlinear rates with a stated complexity.
- type: design-rule dichotomy
- used: not used outside the field
- mark: in source
- source: S1

### R: Energy timed automata: when a timed automaton carries an energy variable that is never tested in a guard, the question whether it can be scheduled so energy never falls below a lower bound is decidable, and for a subclass where energy may grow exponentially there is an exponential-time algorithm.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Bouyer, Fahrenberg, Larsen and Markey, as reported in S1. A formal guarantee for battery-limited scheduling of a machine. Missing: versions with energy-dependent guards (battery state that changes what the machine may do), which are exactly the realistic ones and fall into the undecidable region.
- type: decidable resource-bounded scheduling
- used: research tools
- mark: in source
- source: S1

### R: Finite bisimulation implies decidability. If a hybrid system has a finite quotient that behaves identically for every temporal-logic property (a finite bisimulation), then model checking is decidable; such quotients exist for timed automata and for o-minimal hybrid systems, in which flows and guards are definable in an ordered structure with tame geometry.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Henzinger 1996 and Lafferriere, Pappas and Sastry 2000 for o-minimal hybrid systems (the latter from memory; S1 states the general bisimulation route). Missing: a catalogue of designed systems (for example, thermostat networks with polynomial flows) that provably fall in a bisimulable class.
- type: finite-quotient criterion
- used: not used outside the field
- mark: own
- source: S1

### R: Bounded-time reachability. Restricting to a bounded time horizon changes the complexity of reachability for hybrid automata and for piecewise-affine systems, and the exact complexity has been characterised for both; computability of finite-time reachable sets of continuous and hybrid systems has been studied in recursive analysis.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: partial
- detail: Brihaye, Doyen, Geeraerts, Ouaknine, Raskin and Worrell 2011; Bazille, Bournez, Gomaa and Pouly 2016; Collins and Lygeros 2005 (as cited in S2, whose text I read but whose cited papers I did not). I do not know the exact complexity classes and so do not state them. Missing: verified tools that exploit finite-horizon decidability for designed controllers.
- type: complexity map under bounded horizon
- used: bounded model checking tools
- mark: in source
- source: S2

### R: Delta-decidability. For nonlinear hybrid systems over bounded state and bounded time with Lipschitz-continuous flows, there is an algorithm that, for any chosen tolerance delta, answers either "unsafe" (a real trajectory exists) or "safe even if every constraint is relaxed by delta" (the delta-weakened problem has no trajectory); it is never wrong, and it is complete in this sense even though exact reachability is undecidable.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Gao, Avigad and Clarke 2012 (from memory; implemented in the dReal solver). Missing: a design tolerance theory: a stated delta that makes the delta-weak answer imply real safety for a given plant, and complexity in terms of delta for the dimensions of real vehicles.
- type: relaxed decision procedure with one-sided guarantee
- used: dReal, used in research on controller verification
- mark: own
- source: prior

### R: Reachability for a piecewise-affine map on the real line is open. Given a map of the line to itself that is affine on each of finitely many intervals, a start point and a target, deciding whether iterating the map ever reaches the target is not known to be decidable or undecidable; partial progress exists for restricted classes.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Described in S2 as a famous open problem, with several related questions apparently linked to it. The problem is a one-dimensional hybrid system with one mode switch rule. A proof of decidability would need a new structural theorem on orbits; an undecidability proof would need a one-dimensional encoding of a Turing machine counter.
- type: decidability of the simplest switching map
- used: not used
- mark: in source
- source: S2

### R: The Skolem problem is open. For a linear recurrence with integer coefficients (a discrete-time linear system with a rational start and a linear readout), deciding whether the readout is ever exactly zero is decidable up to order four and open from order five; the related positivity problem (is it always positive) is decidable up to order five and open beyond. The continuous-time version, whether a linear differential system hits a hyperplane, has been shown related to open conjectures in transcendental number theory.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Mignotte, Shorey and Tijdeman 1984 and Vereshchagin 1985 for order at most four (from memory); Ouaknine and Worrell for positivity up to order five (from memory); Chonev, Ouaknine and Worrell for the continuous case (cited in S2 as arXiv 1506.00695). The statement is precise and machine-checkable in each order; a proof for order five or a general method would also settle one-dimensional hybrid reachability questions.
- type: number-theoretic open problem at the core of verification
- used: not used outside the field
- mark: in source
- source: S2

### R: Polynomial invariants of affine programs are computable. For a program that updates a vector by affine maps (with branching, loops and tests that can be ignored), the strongest polynomial equalities that hold at every reachable state (the Zariski closure of the reachable set) can be computed exactly.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Hrushovski, Ouaknine, Pouly and Worrell 2018 (from memory), with Muller-Olm and Seidl 2004 for the earlier algorithm for the case of ignored guards. Missing: a version for hybrid programs that include continuous flows (affine flows exist for linear systems), and with inequalities (the semialgebraic closure is not covered).
- type: exact invariant generation
- used: program analysis research
- mark: own
- source: prior

### R: Complete axiomatisation of invariance and refinement to liveness for ordinary differential equations. Every true statement that a set is invariant under a polynomial differential equation has a proof in differential dynamic logic from a small set of axioms, and liveness (a solution reaches a target region without leaving an evolution domain) can be derived by successively refining a liveness property with invariance facts, taking care of finite-time blow-up and of progress that shrinks to zero.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Platzer and Tan 2020 (invariance axiomatisation, from memory) and Tan and Platzer 2020 (this abstract, S5). Missing: reading of the proof system as an automatic prover for liveness that scales to controllers; liveness for hybrid programs with many modes. Distinct from the held completeness of differential dynamic logic: this is the liveness (eventually something good happens) side.
- type: complete proof calculus for a continuous-dynamics property
- used: KeYmaera X proof assistant
- mark: in source
- source: S5

### R: Stability under arbitrary switching is undecidable for sets of matrices and hard to approximate. Given a finite set of matrices, whether all infinite products converge to zero (equivalently whether the joint spectral radius is below one) is undecidable for sets of rational matrices of some fixed size, and NP-hard to approximate to any fixed relative accuracy; the case of two matrices of small size is open.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Blondel and Tsitsiklis 1997 to 2000 (from memory; exact matrix sizes in the undecidability proof not checked). Open: whether stability is decidable for a pair of matrices, and the decidability of the boundedness question for small dimensions. For a hybrid designer this is the central impossibility: no algorithm decides if a switched linear controller is stable under every switching rule.
- type: impossibility with open small cases
- used: not used outside the field
- mark: own
- source: prior

### R: Sum-of-squares approximation of the joint spectral radius. For a finite set of matrices in dimension n, searching for a common Lyapunov function that is a sum of squares of degree 2d gives an upper bound on the joint spectral radius within a factor of n to the power one over 2d of the true value; the factor tends to one as d grows, at a rising cost.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Parrilo and Jadbabaie 2008 (from memory). A checkable certificate of stability of a switched linear system that is arbitrarily tight in principle, with the undecidability result above as the reason a finite d may never suffice. Missing: certificates for which d is small for classes arising in design (power converters with few modes).
- type: hierarchy of certificates with one-sided tolerance
- used: research tools
- mark: own
- source: prior

### R: Average dwell time theorem. A switched system whose every mode is exponentially stable with a Lyapunov function, and whose Lyapunov functions at a switch increase by at most a factor mu, is exponentially stable for every switching signal whose average time between switches exceeds the natural logarithm of mu divided by the decay rate.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Hespanha and Morse 1999 (from memory). A design rule for how often a controller may switch. Missing: an analogue for hybrid systems with state jumps and for stochastic switching with a bound on the probability of fast switching.
- type: switching-rate design rule
- used: switched control design
- mark: own
- source: prior

### R: Controllers with a probability certificate from a finite abstraction. For a linear system with additive noise of unknown distribution, partition the state space into convex regions, estimate transition probability intervals between regions from a finite number of noise samples by the scenario approach, solve the resulting interval Markov decision process for the controller maximising the lowest reach-avoid probability, and refine it to a feedback controller: with a stated confidence the real system satisfies the reach-avoid specification with at least the computed probability.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: proven
- detail: Badings, Romao, Abate and Jansen and coauthors, 2022 to 2023 (S4, which reports a six-dimensional drone under turbulence and shows the naive Markov abstraction overstates safety). Missing: nonlinear dynamics (backward reachability becomes non-convex) and scaling beyond a few state dimensions, see the next two leaves.
- type: probability certificate from finite abstraction with a confidence level
- used: research tools (a drone case study)
- mark: in source
- source: S4

### R: A tight set-bounded representation of linearisation error would make the abstraction method above work for nonlinear stochastic systems. Open: for a nonlinear plant, partition the state space by regions and give within each a linear model plus a bounded disturbance set whose size is provably small, so that the interval abstraction yields a useful (not vacuous) probability bound.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Named as the main challenge in S4 (section 3.1); the authors propose learned polyhedral partitions with a loss that minimises linearisation error. Missing: any theorem bounding abstraction quality in terms of the curvature of the dynamics and the partition size.
- type: abstraction error bound
- used: not used
- mark: in source
- source: S4

### R: Abstraction by Lyapunov sublevel sets with a number of abstract states independent of the state dimension. Open: construct a sound finite abstraction of a stochastic system whose states are the annuli between sublevel sets of a Lyapunov function, with the required strict-decrease condition relaxed to stochastic dynamics, giving a probability certificate with cost not growing exponentially in dimension.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Proposed in S4 (section 3.2) as ongoing work, building on a deterministic linear version by others that needs strict decrease. Missing: soundness proof for stochastic nonlinear dynamics and a quality guarantee; the idea avoids the exponential cost of gridding space.
- type: dimension-free abstraction
- used: not used
- mark: in source
- source: S4

### R: Probabilistic bisimilarity distance for all temporal specifications. Open: for two discrete-time stochastic control systems, compute a number lambda such that for every omega-regular specification phi the probabilities of satisfying phi differ by at most lambda, with lambda small whenever the two systems have close kernels.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Open Problem 1 of S3. Known results bound reach-avoid style properties only, not all omega-regular ones. Missing: a metric on stochastic kernels that controls every such property uniformly, and a way to compute it.
- type: metric guaranteeing uniform closeness of specification probabilities
- used: not used
- mark: in source
- source: S3

### R: Two-sided guarantees from interval abstractions. Open: the interval-abstraction results give only a lower bound on the satisfaction probability of the real system; quantify the difference between the computed probability and the real one in a form like the two-sided bounds of the exact-abstraction results.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Open Problem 4 of S3. Without a two-sided bound one cannot tell if a certificate is tight or wasteful, so cannot decide how fine to make the abstraction.
- type: tightness bound on a certificate
- used: not used
- mark: in source
- source: S3

### R: Absorbing sets of continuous-state stochastic systems. Open: for a discrete-time stochastic system on a continuous state space, compute inner and outer approximations of its absorbing sets (sets that, once entered, are never left) to a precision chosen in advance, to handle infinite-horizon specifications.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Open Problem 2 of S3. Without it infinite-horizon properties (stay safe forever, recurring tasks) are not covered by finite-horizon abstractions.
- type: invariant set computation under noise
- used: not used
- mark: in source
- source: S3

### R: Existence of barrier certificates for stochastic hybrid systems. Open: necessary and sufficient conditions for a control barrier certificate to exist for a given stochastic hybrid system (the known conditions are sufficient only), and a method to construct them for nonlinear dynamics that are not polynomial.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Open Problems 5 and 6 of S3; the polynomial case uses sum-of-squares programming (SOSTOOLS with a semidefinite solver in their running example). Compare the held leaf on constructing a control barrier function, which is the deterministic side; the missing piece here is a converse theorem for the stochastic case.
- type: converse theorem and construction for certificates
- used: sum-of-squares tools
- mark: in source
- source: S3

### R: Compositional, multi-objective synthesis for continuous-space stochastic hybrid systems. Open: a framework that builds a controller for an interconnection of many subsystems from controllers for the parts, handling several objectives at once (safety, reaching, cost), with a demonstration on a real large-scale problem.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Open Problem 8 of S3; compositional abstraction reduces state explosion but dimension at the level of one subsystem still hurts. Missing: a composition theorem whose assumptions can be checked at each component, in the style of the held assume-guarantee contracts but with probabilities.
- type: compositional certificate with probabilities
- used: not used
- mark: in source
- source: S3

### R: Optimality guarantees for learned controllers on temporal-logic goals. Open: a bound on how far a controller found by reinforcement learning for a linear temporal logic specification on a stochastic dynamical system is from the best controller, instead of the current absence of any quantitative guarantee.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Open Problem 7 of S3, together with the remark in its section 12.1 that learning-based synthesis results "do not provide any quantitative guarantee" on the optimality of synthesised policies. Missing: sample-complexity or abstraction-based bound.
- type: guarantee for learned policies
- used: not used
- mark: in source
- source: S3

### R: Scalable formal synthesis for partially observed systems. Open: algorithms for synthesising controllers for finite-state partially observable Markov decision processes against temporal specifications that scale beyond toy sizes; the problem is hard (undecidable in general for qualitative objectives over infinite horizon) and current tools do not scale.
- topic: ENG.control.hybrid-systems-and-safety-verification
- status: open
- detail: Open Problem 9 of S3 (the undecidability remark is from memory, not from S3). Matters because a real controller sees the plant through sensors with error.
- type: scalability barrier for estimation-aware synthesis
- used: not used
- mark: in source
- source: S3

## Link hints
- Control barrier certificate converse and construction (open) with V-117: a safety case for learned driving policy needs certificates whose existence is known.
- Skolem problem and piecewise-affine line map with V-125: verification of hybrid systems at real size is bounded below by these simple unsolved cases.
- Stability under arbitrary switching (undecidable) with V-125 and V-128: no algorithm decides stability of a switched controller, so design rules (dwell time) are the only route.
- Average dwell time theorem with V-128: controller and implementation co-design with a stability proof that carries to code (switching rate becomes a code timing requirement).
- Interval-abstraction probability certificate with V-117: probability certificate in place of billions of test miles, once the nonlinear and perception gaps are closed.
- Two-sided guarantee and bisimulation distance (open) with V-123: state estimators with a guaranteed error bound; same shape (bound in both directions).
- Compositional multi-objective synthesis with V-122: plug-and-play production lines with composable interface guarantees.
- Liveness by invariance refinement with V-121: correct-by-construction controller programs from specifications; proof of progress rather than safety only.
- Delta-decidability with V-074: certificate of flutter freedom needs a decision procedure with a one-sided but trustworthy answer.
- Constant-rate multi-mode and energy timed automata with V-129: building energy control with proved comfort under mode switching.
- Learned controller optimality bound (open) with V-120: certified safe learning rule.
- Joint spectral radius SOS hierarchy with V-092: proved constraint satisfaction for nonlinear plants via switched-system relaxations.

## Impressions
The most transferable pieces are the sharp decidability boundaries and the design-rule results (initialised resets, free-switching versus guarded, dwell time), because they tell a designer which architectures can be verified at all. The most valuable open items for machine-checking are the precise ones in S3 (bisimilarity distance over all specifications, two-sided certificate bounds, converse barrier theorem for stochastic systems) and the number-theoretic core (Skolem, piecewise-affine line map). The abstraction line of S4 gives a working pipeline with a confidence-level certificate but only for linear plants; the nonlinear extension is stated as a plain open problem, which is promising as a target.

## Not covered
Hybrid automata with delays or neural components, cyber-physical falsification and testing, runtime monitoring of signal temporal logic (apart from the held simplex leaf), and tool competition results (ARCH-COMP). I did not obtain Chen and Sankaranarayanan's 2022 reachability survey: its host is not in the allowed list. A search summary only (not read): it surveys reachability for affine hybrid systems and open challenges.
