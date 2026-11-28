# COMP.formal.automated-reasoning-and-proof-assistants: Automated reasoning and proof assistants (result pass)

## Before reading
This topic produces four kinds of result. (1) Proof-system facts: which kinds of reasoning (resolution, cutting planes, superposition, rewriting) can or cannot produce short proofs of a given statement. (2) Decision and semi-decision procedures with proved soundness and completeness, and their undecidability boundaries (higher-order unification, equational implication, definitional equality in type theory). (3) Metatheory of the proof assistants themselves: consistency, normalisation, and verified checkers of proofs. (4) Large computer-found proofs that are pushed through a trusted checker, which are themselves constructions of a pipeline (encoding, solver, certificate, verified checker). Already held and not repeated: proof-producing SAT solvers with DRAT/LRAT and verified checkers; proof logging for pseudo-Boolean and SMT solvers (as a general statement); verified compilation and microkernel proofs; big formalisations (Four Colour, Kepler, Feit-Thompson, Liquid Tensor, Fermat in Lean); decision procedures for real closed fields. From memory before reading: Boolean Pythagorean triples, Schur number five, Keller dimension seven, empty hexagon, pigeonhole proof-size separations, CDCL simulating resolution, refutational completeness of superposition (first-order and higher-order), Nelson-Oppen combination, higher-order unification, Lean and Rocq metatheory, the Equational Theories Project, Busy Beaver five.

## Sources
- S1 | https://arxiv.org/pdf/2607.00815 (Szeider, "Streaming LRAT Certificates into Lean Theorems", 2026) | read in full: no (abstract, introduction, start of background, the five case studies and the conclusion; the construction sections 4 to 6 and the timing tables only skimmed) | turning a SAT solver's certificate into a named Lean theorem, at terabyte scale | new leaves: 5
- S2 | https://arxiv.org/pdf/2602.08692 (Szeider, "PBLean: Pseudo-Boolean Proof Certificates for Lean 4", 2026) | read in full: no (abstract, introduction, trust model, implementation start, conclusion; experiments table not read) | verified checker for cutting-plane proofs inside Lean | new leaves: 2
- S3 | https://arxiv.org/pdf/2403.14064 (Carneiro, "Lean4Lean: Verifying a Typechecker for Lean, in Lean", v3 2025) | read in full: no (abstract, introduction, section 3 passages on termination and the call graph, section 4 passage on the soundness bug, the comparison with MetaRocq, the conclusion; the typing rules and inductive-type sections not read) | independent checker for Lean written in Lean, and what its theory can and cannot prove | new leaves: 4
- S4 | https://arxiv.org/pdf/2512.07087 (Bolan et al., "The Equational Theories Project", 2025) | read in full: no (abstract, whole introduction 1.1 to 1.3, start of section 7, start of section 11 on machine learning, whole section 14 with the list of open questions; sections 2 to 6, 8 to 10 on the constructions not read) | crowdsourced, Lean-verified settlement of all implications between small magma laws | new leaves: 5
- S5 | https://en.wikipedia.org/wiki/Boolean_Pythagorean_triples_problem | read in full: yes (main text; references not read) | the 2016 SAT proof and the remaining open case | new leaves: 1
- S6 | https://arxiv.org/abs/2403.17370 (Subercaseaux et al., "Formal Verification of the Empty Hexagon Number") | read in full: no (abstract page only, plus a web search summary of the paper) | formalising the encoding of the empty hexagon proof | new leaves: 1
- S7 | https://arxiv.org/abs/2607.13662 ("Definitional Inversion, Without Normalisation", 2026) | read in full: no (abstract only, fetched through the arXiv programming interface) | proof technique for type constructors without normalisation | new leaves: 1

## Result leaves
### R: Every set of 30 points in the plane with no three on a line contains six points forming an empty convex hexagon (no other point inside), and 30 is the smallest such number; the proof reduces the geometry to the unsatisfiability of a formula with order of n to the fourth clauses, solved by a SAT solver in about 17,300 processor hours, and the reduction (encoding written in Lean, proved correct in Lean) together with a verified checker for the solver's proof has been machine-checked end to end.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: Heule and Scheucher (2024) found the result; Subercaseaux, Nawrocki, Gallicchio, Codel, Carneiro and Heule (ITP 2024) verified the encoding in Lean. The authors did not keep the proof certificates, so a skeptical reader must repeat the computation (stated in S1). Detail beyond the abstract comes from a search summary and S1, not from reading the paper.
- type: SAT-plus-verified-encoding pipeline
- used: a template for other finite geometry and Ramsey-type problems
- mark: in source
- source: S6

### R: Boolean Pythagorean triples: the numbers 1 to 7824 can be coloured with two colours with no all-one-colour triple a squared plus b squared equals c squared, and 1 to 7825 cannot (Heule, Kullmann, Marek 2016, a proof of about 200 terabytes found by cube-and-conquer); the same question with three or more colours is open.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: partial
- detail: The two-colour case took about 4 processor-years; the proof was checked by a verified checker. Missing: any result for three colours; the search space for even the smallest candidate bound is far beyond current encodings.
- type: SAT-proved finite Ramsey-type bound
- used: not used outside the field
- mark: in source
- source: S5

### R: Chunked verified checking of SAT proofs: a SAT certificate of any size (tested up to 174 terabytes, the empty hexagon problem re-solved) can be checked in Lean while the solver is still producing it, by dividing the check into chunks that each start from a serialised checker state; the soundness theorem covers any stream of bytes, so a garbled or hostile stream can only fail, never prove a false statement, and memory depends on the live clause set, not on the certificate size (under 4 gigabytes for a certificate of about 500 gigabytes).
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: Szeider 2026 (tool lrat-catcher, about 2,300 lines of Lean, no change to Lean core's verified checker). Costs: about 15 times the processor time of the fastest verified checker on a 276-megabyte certificate; about 140 processor-seconds per gigabyte in the case studies; the trusted base gains a small byte reader and Lean's native-evaluation axiom. Missing: because nothing is stored, the theorem cannot be rechecked without re-solving; closing the 15 times gap; extension to certificates written by many solver processes in parallel (the author expects it to work but did not do it).
- type: scalable verified certificate import
- used: used for the five case studies in the same paper
- mark: in source
- source: S1

### R: Machine-checked values of several published combinatorial numbers: the Ramsey number R(4,4) equals 18; the van der Waerden numbers w(2;3,17) equals 279 and w(2;3,18) equals 312 (the second took 13.6 processor-years by earlier computation); the Keller graph in dimension 7 (vertices: words of length 7 over six symbols) has no clique of size 27, which closes the last open dimension of Keller's cube-tiling conjecture; and the number of 16-by-16 minimum queen-domination placements is 371, not 43 as the standard integer-sequence database lists, as found by Rostami and Bright and confirmed in Lean.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: S1 section 7. The Keller symmetry-breaking argument was formalised for all dimensions of at least 5 in about 2,000 lines of Lean; the step from cliques to tilings is only formalised in Lean 3 (Clune 2023). Illustrates that unchecked search code can give wrong published numbers, which a verified encoding catches.
- type: verified finite computation results
- used: not used outside the field
- mark: in source
- source: S1

### R: A verified encoding of a combinatorial problem plus a checked proof certificate produces a theorem about the original problem, not about the encoded formula; the gap that remains in all current pipelines is the trust in native code evaluation (Lean's compiler-trust axiom) unless the proof is built as an explicit term, which does not scale beyond small instances.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: open
- detail: S1 and S2 state the trust model: three standard axioms plus one native-evaluation axiom per evaluation. Missing: a checker whose result is accepted by Lean's small kernel itself at certificates of billions of steps (or a proof that the compiled code agrees with the kernel's evaluator), which would remove the extra axiom.
- type: trusted-base reduction
- used: not applicable
- mark: in source
- source: S1

### R: Verified checking of pseudo-Boolean proofs with cutting planes (linear inequalities over yes/no variables, with rounding steps) inside Lean through a checker whose soundness is proved once and then run as compiled code; the largest case, the independence number of the Paley graph on 101 vertices, took about 63,000 proof lines and 3.5 minutes.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: Szeider 2026 (PBLean). Covers all kernel rules of the VeriPB format including symmetry-breaking by redundance rules. Missing: a Lean tactic that calls the solver and imports the proof automatically (named by the author as future work); and the efficiency of the alternative of compiling pseudo-Boolean proofs into clausal proofs through binary decision diagrams, which handles pigeonhole and parity but whether it keeps efficiency for all such reasoning is stated as open.
- type: verified checker for a stronger proof system
- used: not used outside the field
- mark: in source
- source: S2

### R: Proof-system separation: any resolution proof of the pigeonhole principle (n+1 pigeons, n holes) has exponential size (Haken 1985), while cutting-plane proofs of polynomial size exist (Cook, Coullard, Turan 1987), and extended resolution also has polynomial proofs; CDCL solvers with restarts can polynomially simulate general resolution (Pipatsrisawat and Darwiche; Atserias, Fichte, Thurley 2011), and whether they can simulate stronger systems, or whether CDCL without restarts matches resolution, is open; super-polynomial lower bounds for Frege proofs are open.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: partial
- detail: The first two facts are quoted in S2's introduction; the rest is own recollection and not checked in this pass. Missing: a solver architecture, with a proof of simulation, that is stronger than resolution and as automatic as CDCL (the currently proposed route is pseudo-Boolean or BDD-based reasoning with proof logging).
- type: proof-complexity separation and simulation
- used: motivates pseudo-Boolean solvers and symmetry-breaking proof formats
- mark: in source
- source: S2

### R: Lean's type theory is not strongly normalising: Abel and Coquand (2020) built a term whose reduction does not terminate in impredicative type theory with proof-irrelevant propositional equality, and this affects checking of definitional equality even for ordinary types, so the typechecker may fail to terminate and is known to be incomplete.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: S3, section 3 and the MetaRocq comparison. This overturned a belief of mine that proof assistants based on type theory can be assumed to have terminating conversion; Rocq's formalised metatheory (MetaRocq) has a completeness proof for its checker, but Lean's does not, partly because its proof-irrelevance rule makes conversion and typing mutually dependent.
- type: failure of a desirable property
- used: matters for anyone verifying a kernel
- mark: in source
- source: S3

### R: Termination of a typechecker for Lean cannot be proved inside Lean, by Goedel's second incompleteness theorem (a termination proof would imply the consistency of Lean), and the relative consistency proof of Lean's type theory (with respect to set theory with n inaccessible cardinals for every finite n, Carneiro 2019) does not directly cover Lean 4's nested inductive types and the eta rule for structures; a complete formal proof that the Lean 4 kernel implements its stated type theory is not done.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: partial
- detail: S3. Lean4Lean already checks all of Mathlib, runs between 20 and 50 percent slower than the C++ kernel, verified parts of its code, and found one real soundness bug in the production kernel that was then fixed (the fix, per the author, only partly addresses the problems found). Missing: the formal relative-consistency proof for the Lean 4 theory and verification of the whole checker; the author's long-term aim is a fully verified self-hosted kernel.
- type: verified kernel (partial) and impossibility of self-termination proof
- used: Lean4Lean is used as an independent check of Mathlib
- mark: in source
- source: S3

### R: Injectivity and "no confusion" of type constructors (two function types or two product types are equal only if their parts are equal) can be proved without using normalisation, by a domain-theoretic argument, even for the type-in-type rule and with eta laws; this is the first such proof for such a system, aimed at type theories like those of Idris, Lean and dependent Haskell that are known not to be normalising.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: 2026 paper, abstract only read. Missing: not checked how far the method extends (inductive types, universes, quotients), which the abstract says is explained for "more ambitious extensions".
- type: metatheory proof technique
- used: not used outside the field yet
- mark: in source
- source: S7

### R: The implication graph between the 4,694 simplest equational laws on magmas (a set with one binary operation; laws with at most four occurrences of the operation) is completely determined: all 22,028,942 ordered pairs are proved or refuted, each with a proof checked in Lean; 37.12 percent of implications hold, the laws fall into 1,415 equivalence classes (the largest has 1,496 laws, all equivalent to the singleton law x equals y), and the longest chain of strictly weaker laws has length 15.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: Equational Theories Project, finished 14 April 2025, announced as a paper December 2025. Positive implications used automated provers (Vampire, Prover9, Duper) with proof reconstruction; only 10,657 positive implications needed a direct proof; refutations used finite magmas, linear models, translation-invariant models, greedy constructions, a "twisting semigroup" invariant and about two dozen special constructions (hardest took months). Language models helped little beyond one guessed rewriting system; automated provers were far more effective.
- type: exhaustive classification, machine-checked
- used: used as a benchmark set for theorem provers
- mark: in source
- source: S4

### R: Does the law x equals y times (x times ((y times x) times y)) (number E677 in the project) imply x equals ((x times x) times x) times x for finite magmas? This is the last implication, up to duality, left unresolved among the 4,694 laws for finite magmas; it is false for arbitrary magmas (shown by a greedy construction) and the authors conjecture it is false for finite magmas too.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: open
- detail: S4 section 1.3 and 14. Missing: a finite magma satisfying the first law but not the second (a table that a program could check in seconds if found), or a proof of implication. Existing refutation techniques are "immune", in the authors' words.
- type: open problem with checkable certificate
- used: not applicable
- mark: in source
- source: S4

### R: Whether one equational law implies another is undecidable in general, but by Birkhoff's completeness theorem it is semi-decidable (a finite chain of substitution rewrites exists exactly when the implication holds); for finite models there is no analogue of that theorem, and implication for all magmas is strictly different from implication for finite magmas (Austin). The project lists as open: whether the law x equals y times (y times (y times (x times (z times y)))) (E5093) has any infinite model (it has no non-trivial finite model), and whether the same methods classify conjunctions of laws and implications in semigroups.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: partial
- detail: S4 sections 1.1 and 14. Missing: for each law an explicit description of its free magma; the spectrum (possible finite sizes) of each law, for example whether finite weak central groupoids all have size n squared or twice n squared.
- type: decidability boundary and open classification
- used: not used outside the field
- mark: in source
- source: S4

### R: Busy Beaver five: the largest number of steps taken by a halting two-symbol five-state Turing machine started on a blank tape is 47,176,870, established by analysing about 180 million machines, with a formal proof checked in Coq (2024); the value for six states is open and known to exceed a tower of exponentials, and a six-state machine of Collatz type (nicknamed Antihydra) whose halting would settle a Collatz-like question is not understood.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: partial
- detail: The five-state value is quoted in S4's introduction as a model of a crowdsourced, formally verified project; the six-state statement is own recollection and unverified here. Missing: any proof of the value for six states, which would require resolving open number-theoretic dynamics.
- type: exhaustive classification of small machines with certified non-halting proofs
- used: not used outside the field
- mark: in source
- source: S4

### R: Computer-only proofs of equational problems: the Robbins problem (every Robbins algebra is Boolean) was proved by the automated prover EQP in 1996, and the order-four law x equals (y times x) times ((x times z) times z) was shown to give the one-element magma only with computer assistance, a proof that the project later made human-readable.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: S4 footnote and introduction. Missing: a general method for turning prover output into short human-readable proofs.
- type: prover-found proofs
- used: not applicable
- mark: in source
- source: S4

### R: Superposition calculus: the calculus of Bachmair and Ganzinger (1994) is refutationally complete for first-order logic with equality, so a saturation prover (Vampire, E, Prover9) finds a contradiction from any unsatisfiable set of clauses; a version for extensional higher-order logic (lambda-superposition, Bentkamp, Blanchette, Tourret, Vukmirovic 2021) is also refutationally complete.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: Own recollection; the Equational Theories Project used Vampire, whose saturation proofs were reconstructed in Lean. Missing: a complete calculus that is efficient for dependent type theory (Lean's duper tactic uses a superposition-style calculus for dependent types, completeness unknown to me).
- type: refutational completeness
- used: used in provers inside Isabelle, Lean and for set-theory libraries
- mark: own
- source: prior

### R: Higher-order unification (finding a substitution making two lambda terms equal) is undecidable (Huet 1973, Goldfarb 1981 for second order), but the pattern fragment, where each applied variable has distinct bound variables as arguments, is decidable with a most general unifier (Miller 1991); proof-assistant elaborators rely on this fragment and on incomplete heuristics outside it.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: proven
- detail: Own recollection. Missing: a larger decidable fragment that covers common cases of inference of implicit arguments with proved completeness, and a characterisation of which elaboration failures come from incompleteness.
- type: decidable fragment with undecidable boundary
- used: used in Lean, Rocq, Agda elaborators
- mark: own
- source: prior

### R: Combining decision procedures: if two first-order theories over disjoint signatures are both decidable for quantifier-free satisfiability and both stably infinite (or one is, with the other having a bounded number of models of each size), their union is decidable by Nelson-Oppen's exchange of equalities between shared variables; extensions for theories sharing symbols (polite and shiny theories) exist.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: partial
- detail: Own recollection (Nelson and Oppen 1979; Tinelli and Zarba; Jovanovic and Barrett 2010). Missing: a complete combination method for theories that share symbols and are not polite, such as sets with cardinality constraints combined with arithmetic, with a proved bound on the interface exchanged.
- type: combination theorem
- used: used inside every SMT solver
- mark: own
- source: prior

### R: Homotopy canonicity for univalent type theory (every closed term of natural-number type in type theory with the univalence axiom is provably equal to a numeral) is open; cubical type theories give computational univalence with canonicity, but the axiom-based theory has no such proof.
- topic: COMP.formal.automated-reasoning-and-proof-assistants
- status: open
- detail: Own recollection; not checked in this pass and I may be out of date on recent partial results. Missing: a proof or a counterexample for type theory with the univalence axiom added as an axiom; the stated aim is a proof assistant where univalence computes.
- type: open metatheory problem
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- Streaming verified proof import (lrat-catcher) with V-006: proofs for whole chip subsystems need finite-state certificates with terabyte scale checked in a proof assistant.
- Verified encodings plus certificates with V-071: coherence protocols for all core counts could pair cutoff theorems with SAT-proved base cases checked in Lean.
- Lean4Lean (verified kernel) with V-061: a verified OS kernel needs a trusted proof checker down to the last axiom.
- Verified encodings of finite problems with V-222: neural-network verifiers correct under rounding could emit certificates imported as theorems.
- PBLean and cutting-plane certificates with V-169: power-converter topologies found by exhaustive search could come with a proved optimum as a pseudo-Boolean certificate.
- Pseudo-Boolean proof logging with V-138: field-programmable gate array placement and routing with optimality bounds need certified optimisation.
- Equational Theories Project with V-077: a machine-checked certification calculus has the same shape (many small implications, each checked).
- Pigeonhole proof separations with V-010: counting arguments for reliable circuits from unreliable parts depend on proof systems able to count.
- Busy Beaver and certified non-halting with V-066: concurrent data structures proved correct on weak memory need certified exhaustive search of small programs.
- Superposition and unification with V-239: intent-to-configuration translation could use complete reasoning over equations.
- Verified count of queen-domination numbers with V-253: verified computing that catches wrong published tables.

## Impressions
The most transferable object is the pipeline: verified encoding in a proof assistant, off-the-shelf solver, certificate checked in a streaming verified checker. It already turns finite design questions (a circuit subsystem, a protocol for a fixed number of cores, a layout) into named theorems. Its limits are known and measurable: certificates in the hundreds of terabytes, one extra axiom for native evaluation, and no verified path from the cardinality of a design family to a statement for all sizes. The second transferable object is the Equational Theories Project pattern: a very large family of precisely stated questions, each of a different difficulty, settled by whichever method works, all verified in one proof assistant; the single stubborn question left (E677 for finite magmas) is a clean open item with a table-sized certificate. The metatheory pages overturned something I expected: Lean's type theory is not normalising, so a verified checker cannot prove its own termination and the checker may be incomplete.

## Not covered
Satisfiability modulo theories proof formats (Alethe, cvc5 proofs) beyond the held leaf; interactive proof automation by language models (AlphaProof, DeepSeek-Prover and similar) and benchmark results, where I found no precise theorem; Schur number five and other Ramsey-type SAT results beyond those in the pages read; first-order theorem provers' completeness for fragments (guarded fragment, Bernays-Schonfinkel); inductive theorem proving; QBF and dependency QBF proof systems; Gröbner basis complexity and the Nullstellensatz degree bounds; verified SAT solvers (IsaSAT); Isabelle sledgehammer evaluations.
