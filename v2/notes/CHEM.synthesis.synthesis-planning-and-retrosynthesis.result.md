# CHEM.synthesis.synthesis-planning-and-retrosynthesis: Synthesis planning and retrosynthesis (result pass)

## Before reading
The parent note already holds five leaves for this topic: the optimality theorem for neural-guided A-star search (Retro*), NP-completeness of mass-conserving routes, polynomial-time molecule matching, convexity of equilibrium composition, and the missing route-level confidence guarantee. This note does not repeat them. What is left falls into five groups. (1) Search guarantees beyond the single-cost case: several objectives at once, uncertainty about whether each step works, and how reuse of an intermediate changes the problem from easy to hard. (2) Hardness and tractability of the route-counting problems that surround planning: assembly index, smallest set of starting materials, reachability in reaction networks. (3) Exact algorithms on the shapes of routes that chemists actually use (convergent fragment trees, order of protecting-group removal). (4) Matching and enumeration facts underneath a planner (reaction patterns as subgraph search, counting of isomers, atom mapping). (5) Open items named by the authors of current planners: tight lower bounds on the cost of making an arbitrary molecule, non-additive objectives, and a worst-case comparison of the new uncertainty-aware algorithm with the older one. Before searching I expected the theory here to be mostly search and complexity results borrowed from computer science; the pages confirm that, and also show that the one active theory strand (Pareto fronts, backup plans) is from 2024 to 2026 and is narrowly conditional.

## Sources
- S1 | https://arxiv.org/pdf/2605.07521 (Hastedt, Zhang, del Rio Chanona, "From Feasible to Practical: Pareto-Optimal Synthesis Planning", ICML 2026) | read in full: mostly. Read: abstract, introduction, related work, problem setting, methods (sections 3.1 to 3.5 including the pruning definitions, Theorem 3.4, Corollary 3.5, Remark 3.6), the results paragraph on pruning, limitations, conclusion. Not read: appendices, the other experiment tables | multi-objective search over the reaction tree with a proved Pareto-front recovery under a lower-bound condition | new leaves: 3
- S2 | https://arxiv.org/pdf/2301.05864 (Zhong and coauthors, "Recent advances in artificial intelligence for retrosynthesis", review, 2023) | read in full: partly. Read: introduction, the whole multi-step retrosynthesis section (proof-number search, Monte Carlo tree search, the lopsided search space), the challenges section and the conclusion. Not read: single-step prediction methods, datasets and benchmark tables | state of search methods and what the authors call open | new leaves: 2
- S3 | https://arxiv.org/pdf/2604.16302 (Masierak, "Computational Complexity of Determining the Assembly Index", IPI Letters 2026) | read in full: yes (the whole four-page paper) | assembly index of strings is NP-complete, via equivalence with the smallest grammar problem | new leaves: 2
- S4 | https://arxiv.org/pdf/2310.09270 (Tripp, Maziarz, Lewis, Segler, Hernandez-Lobato, "Retro-fallback: retrosynthetic planning in an uncertain world", ICLR 2024) | read in full: partly. Read: abstract, introduction, background, the stochastic formulation and Section 3.3 with Theorem 3.1, the start of Section 4, the discussion, limitations (Appendix H) and future work (Appendix I). Not read: proofs in Appendix D, benchmark appendices | probability that at least one planned route works; exact computation is intractable | new leaves: 3
- S5 | https://en.wikipedia.org/wiki/Petri_net | read in full: partly. Read: definitions of reachable markings, the reachability section (lines on EXPSPACE-hardness, not ELEMENTARY, Ackermann-complete) and the note on reset arcs. Not read: applications, tools | reachability for general Petri nets (a standard model of reaction networks) | new leaves: 1
- S6 | search summary only (one web search: retrosynthesis review, open problems, AND-OR guarantees) | read in full: no (search summary) | the search found no source with completeness or bounded-suboptimality guarantees for retrosynthesis search apart from S1 | new leaves: 0
- S7 | no page | read in full: not applicable | all remaining leaves are from memory and marked own | new leaves: 11

Overturned by pages: (a) I believed the probability that a set of planned routes contains a working one could be computed exactly by dynamic programming over the route graph. S4 shows the recursion is polynomial only for one fixed outcome of the random feasibility choices; computing the exact probability is NP-hard (Theorem 3.1), so planners must estimate it by sampling. (b) I believed the NP-completeness of the assembly index was settled in a 2025 paper on assembly theory and complexity. S3 says that earlier proof was shown to violate the rules of assembly theory, because it used a fixed list of allowed assembly steps; S3's own proof covers strings joined two at a time, not molecular graphs. (c) S1 states that its pruning guarantee needs a lower bound on the future cost of each molecule, but the heuristics it actually uses are not provably lower bounds, so in practice it substitutes the zero vector and the guarantee is idle (it still pruned about half the search space on a test set of 190 molecules).

## Result leaves
### R: Multi-objective retrosynthesis (MORetro-star): for a fixed single-step reaction model, with additive vector-valued reaction costs (for example toxicity, energy, ease of separation) and a known lower bound on the cost vector of making each unexpanded molecule, a best-first search over the AND-OR graph that stops when every frontier molecule is dominated (some route already found has a cost vector smaller than the lower bound through that molecule) returns exactly the set of Pareto-optimal routes (routes no other route beats on all objectives at once). Relaxing dominance by a slack epsilon gives the epsilon-Pareto front.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: partial
- detail: Hastedt, Zhang, del Rio Chanona 2026, Theorem 3.4 and Corollary 3.5 (S1). Missing: a cheap lower bound that is truly a lower bound for toxicity, sustainability or scale-up scores (the authors use the zero vector in practice), non-additive costs, and growth of the cost of the guarantee with the number of objectives (they test three).
- type: optimality theorem conditional on a lower bound
- used: tested on a benchmark of 190 hard molecules from patent reactions; pruned about 54 percent of open nodes on average with the exact bound
- mark: in source
- source: S1

### R: Exact successful synthesis probability is intractable: given a graph of candidate molecules and reactions, and independent chances that each reaction works and each molecule is purchasable, computing the probability that at least one complete route works is NP-hard (so no algorithm polynomial in the size of the graph exists unless P equals NP). For one fixed outcome of all the random choices the success of every node follows by a polynomial recursion (a molecule succeeds if buyable or any producing reaction succeeds; a reaction succeeds if feasible and all its reactants succeed), so the probability can be estimated by sampling outcomes.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: Tripp and coauthors 2024, Theorem 3.1, shown by reduction from 3-satisfiability (S4, proof not read, statement and recursion read). Missing: the hardness for correlated failures, which is the realistic case, and approximation guarantees with a stated sample count (the authors only observe that about 100 samples suffice in tests).
- type: hardness of reliability computation
- used: retro-fallback estimates the probability by sampling
- mark: in source
- source: S4

### R: Backup-plan search: the greedy algorithm retro-fallback (expand the frontier molecule predicted to raise the probability that some route works) has no proved worst-case guarantee. The authors say they suspect it is never worse than the cost-minimising search Retro-star on a scenario they describe, and could not complete a proof; nor is there a statement of how far the sampled version is from the exact one as a function of sample count.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: open
- detail: S4, Appendix I (future work, read). Missing: an approximation ratio (or an example showing none exists) for greedy maximisation of the success probability under a fixed expansion budget; the objective is a monotone function of the explored graph, so submodularity may or may not hold (my question, not in S4).
- type: missing guarantee for a greedy algorithm
- used: not used outside the field
- mark: in source
- source: S4

### R: Assembly index of strings is NP-complete and APX-hard: for a word over a finite alphabet, built by joining exactly two existing words at a time with unlimited reuse of earlier products, the minimum number of joining steps equals the size of the smallest straight-line grammar generating the word; hence deciding whether k steps suffice is NP-complete, and no polynomial-time approximation scheme exists unless P equals NP.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: Masierak 2026 (S3, read in full), by identity reduction to the smallest grammar problem (Charikar and coauthors 2005; Rytter 2003; Casel and coauthors 2021). Missing: the same statement for molecular graphs (joining at chosen atoms, rings, several reactants), which is the form that matters for synthesis; the paper explicitly treats only strings, and an earlier attempt for general assembly spaces is reported in S3 to have been shown invalid.
- type: hardness of the minimum number of construction steps with reuse
- used: not used outside the field; assembly theory uses the index as a complexity measure for molecules
- mark: in source
- source: S3

### R: Approximation of the smallest grammar (hence of the string assembly index): a polynomial-time algorithm exists whose grammar is within a factor of order log(n over g) of optimal, where n is the word length and g the optimal size, and it is NP-hard to approximate within a factor of 8569 over 8568. The gap between the logarithmic upper bound and the tiny constant lower bound is open.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: partial
- detail: Charikar, Lehman, Liu, Panigrahy, Prabhakaran, Sahai, Shelat 2005 (cited in S3; the numbers are from my memory, not read). Missing: the true approximability threshold, and any analogue for assembling a molecule from building blocks where the allowed joins are limited by chemistry.
- type: approximation gap
- used: grammar compression
- mark: own
- source: S3

### R: Tree cost versus shared-intermediate cost: if a route is a tree in which every use of an intermediate is paid for again, and costs combine by sum, the minimum-cost route to a target over an AND-OR graph is found in polynomial time by the generalised Dijkstra algorithm (Knuth 1977), provided each reaction's cost is a nondecreasing function that is at least as large as each of its inputs' costs. If an intermediate made once can be used several times and paid for once (a route as a directed acyclic graph with sharing), minimum cost becomes a directed-Steiner-tree-like problem and is NP-hard in general.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: partial
- detail: Knuth 1977 (from memory) for the easy half. The hardness half is my own sketch of a reduction from directed Steiner tree (a single root reaction requiring all terminals, inner nodes with several producing reactions); not checked. S1 uses a directed acyclic graph and S4 notes repeated molecules in a tree can give suboptimal answers, which is the same issue. Missing: the exact statement that matters (small branching, sharing only of purchasable stock), and parameterised or approximate algorithms.
- type: tractable versus hard depending on reuse
- used: the tree version underlies Retro-star and best-first planners; the reuse version is handled heuristically
- mark: own
- source: S1

### R: Choosing a smallest set of starting materials: given a reaction network and a library of target molecules, finding the smallest set of purchasable starting materials from which every target can be reached by repeated application of the reactions (without conservation of atoms) is NP-hard; computing the set of everything reachable from a given starting set (the scope, or network expansion) is polynomial.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: Handorf, Ebenhoeh, Heinrich 2005 for the expansion; Borenstein and coauthors 2008 for NP-hardness of the minimal seed set (both from memory, not read). Missing: approximation ratios for chemical networks (they behave as sparse graphs with bounded reaction size) and an answer that respects mass balance and by-products.
- type: hardness of seed selection
- used: used in metabolic network analysis; used by network-of-organic-chemistry work to pick starting stock
- mark: own
- source: prior

### R: Reachability in reaction networks as Petri nets: whether a given amount-vector of molecules (a marking) can be reached from another by firing reactions is decidable but Ackermann-complete for general Petri nets (so not elementary and not primitive recursive); it was shown EXPSPACE-hard long before it was shown decidable (Mayr 1981). Adding a reset arc (a step that empties a species, like an irreversible quench of all of it) makes reachability undecidable. For nets in which every reaction conserves total atom count, the reachable set is finite and reachability is PSPACE-complete (Jones, Landweber, Lien 1977, from memory).
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: S5 for the general Ackermann-complete result (2021, two independent proofs), the lower bound that it is not elementary (Czerwinski and coauthors 2018) and the reset-arc undecidability; the PSPACE statement for conservative nets is from memory. Missing: a class of chemically realistic networks (bounded reaction size, catalytic steps, huge excess of solvent and reagent) with a polynomial or fixed-parameter algorithm.
- type: decidability and complexity of reachability
- used: model checking of concurrent systems; not used in synthesis planning
- mark: in source
- source: S5

### R: Optimal convergent coupling order for a linear sequence of fragments: for a target built by joining n fragments in sequence (a peptide, an oligonucleotide, a repeat-unit oligomer), where the cost or yield of joining two adjacent blocks depends on the two blocks, the best coupling tree (which adjacent pieces to couple first, allowing convergent routes) is found exactly by interval dynamic programming in time proportional to the cube of n, the same recursion as the optimal order for multiplying a chain of matrices. For a uniform step yield y, a balanced tree puts the longest linear sequence at about the base-2 logarithm of n joins, so the amount of product per unit of the worst-placed fragment is of order y to that power, against y to the n for a purely linear route.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: standard dynamic programming (own application; the yield comparison is arithmetic). Missing: the version in which the join cost also depends on protecting-group state and on solubility of the growing block, which breaks the independence of subproblems, and a statement of how much convergence gains once purification losses are counted.
- type: exact dynamic programme for a route shape
- used: used implicitly in fragment-condensation planning; not stated as a theorem in synthesis planning
- mark: own
- source: prior

### R: Order of deprotection as an acyclicity condition: for a molecule with several protected groups, where each protecting group is removed by one condition and that condition may also destroy certain other protecting groups still present, a valid removal order exists exactly when the directed graph "removal of A destroys B" restricted to the groups present at that time has no cycle among the groups to be removed in sequence (a topological order exists); choosing, for each functional group, one protecting group from a menu so that the resulting graph is acyclic is a constraint-satisfaction problem whose complexity for realistic menus is not known to me.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: open
- detail: my own formulation; the acyclic-order statement is elementary graph theory, the selection problem is the open part. S2 notes that current search value functions seek only shortest routes and lose sight of protection and deprotection strategies, which is the practical reason this matters. Missing: a proved hardness or a polynomial algorithm for the selection problem; compatibility data are only tables from chemistry textbooks.
- type: ordering constraint with a design choice
- used: not used outside chemistry; done by chemists by hand
- mark: own
- source: S2

### R: Atom mapping of a reaction (which atom in the reactants becomes which atom in the products) with the fewest bonds broken and formed is a maximum common subgraph problem on the reactant and product graphs, NP-hard for general graphs; polynomial-time algorithms are known for restricted families (trees; graphs of bounded degree with bounded cycle structure, Akutsu), which cover many but not all molecules.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: partial
- detail: from memory, not read. Missing: a proved polynomial algorithm for the molecular graphs that occur in drug synthesis (ring systems of several fused rings), and a statement of when minimal bond change gives the chemically correct mapping (it does not for rearrangements).
- type: complexity with tractable special cases
- used: used to extract reaction templates from patent data
- mark: own
- source: prior

### R: Applying a reaction template is a subgraph search: finding every place where a pattern of k atoms occurs in a molecule of n atoms takes at most of order n to the power k operations by brute force, and for patterns of bounded treewidth is polynomial by dynamic programming; for patterns that are trees of k atoms, colour coding (Alon, Yuster, Zwick 1995) finds a copy in time 2 to the power of order k times a polynomial in n. With bounded valence of atoms the search from a matched atom outward is local.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: from memory, not read. Missing: nothing mathematical; it explains why template-based single-step expansion is cheap and why the cost is in having too many templates (over ten thousand transformations per step, per S2), not in each match.
- type: parameterised tractability
- used: used in every template-based planner
- mark: own
- source: S2

### R: Counting of molecules: the number of structural isomers of a hydrocarbon with n carbon atoms (trees with all degrees at most four, counted up to isomorphism) was enumerated by Cayley (1875) and Polya, and grows like a constant times n to the minus five halves times a fixed base to the n (Otter 1948); structure generators produce all isomers without duplicates by canonical augmentation (McKay), and the count is a hard upper bound on what any search over a given formula must cover.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: proven
- detail: from memory. Missing: counts for molecules with rings, heteroatoms and stereocentres at the sizes of drugs (the estimated chemical space is far too large to enumerate), and any proof that structure of reaction rules shrinks the reachable part of it.
- type: enumeration theorem
- used: used in structure elucidation and chemical space estimates
- mark: own
- source: prior

### R: Tight admissible lower bound on the cost of making any molecule is missing: a planner's best-first search can only certify optimality, and prune safely, if it has an estimate that never exceeds the true cost of the cheapest route to each intermediate. One provable ingredient exists: if every reaction has at most two reactants, a route that assembles a target from p purchasable pieces needs at least p minus 1 joining steps and depth at least the base-2 logarithm of p, so any lower bound on the number of pieces in a partition of the target into purchasable fragments gives a step-count bound. How to compute that bound cheaply for a given catalogue of purchasable molecules (it is itself a set-partition problem) is not solved.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: open
- detail: S1 states in its limitations that constructing tight admissible lower bounds for its objectives remains open; S4 uses unproved search heuristics. The step-count argument is my own and the counting inequality is easy; the open part is cost bounds that include yield and price. Missing: an admissible bound computable in time polynomial in molecule size, and a measure of how loose it is on benchmark routes.
- type: missing certificate ingredient
- used: not used; planners use learned estimates
- mark: own
- source: S1

### R: Proof-number search on AND-OR trees: a best-first search that always expands the node whose proof or disproof needs the fewest further open leaves finds a proof (a complete route to purchasable molecules) whenever one exists in a finite tree; when molecules recur or cycles occur, the interaction between the history of a path and node values (the graph history interaction problem) can give wrong answers unless handled. In synthesis, molecules have many more producing reactions than reactions have reactants, so the search space is lopsided and the plain method wastes effort; a variant that gives each reaction edge an initial heuristic cost was proposed.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: partial
- detail: S2 (multi-step section, read) describes proof-number search by Heifets and Jurisica, the lopsidedness found by Kishimoto and coauthors and the depth-first variant with heuristic edge initialisation; the completeness statement is classical (Allis 1994, from memory). Missing: a bound on the number of expansions in terms of the size of the smallest proof, and correct treatment of repeated molecules in chemistry graphs.
- type: completeness theorem with a known failure mode
- used: used in published planners
- mark: in source
- source: S2

### R: Mass-based route cost is monotone but not obviously handled by the standard algorithm: the amount of starting material needed per gram of target is cost(m) = min over reactions r of (1 over yield of r) times (reagent mass plus sum over reactants of stoichiometric ratio times cost of that reactant), which multiplies upstream costs by the inverse yields downstream. Whether the least-cost route under this process-mass measure is found exactly in polynomial time on the tree version is not settled by the Dijkstra-type argument (the combining function can output less than one of its inputs because a reactant can be needed in smaller mass than the product); it may be solved as a linear programme.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: open
- detail: my own formulation, checked only against the conditions for Knuth's algorithm (not satisfied as stated); the linear programming route is a guess and not worked out. S1 states that its guarantee requires additive reaction costs, which excludes mass efficiency measures that scale through the route. Missing: a proof of exactness for the mass-based measure, with the yield and stoichiometry data as input.
- type: exactness question for a non-additive cost
- used: not used outside the field
- mark: own
- source: S1

### R: Chemistry-specific hardness is unknown: no result states the complexity of planning when each reaction rule is a graph rewrite (double-pushout rewriting) on molecules of bounded size and valence, with a fixed rule set and a purchasable catalogue. Without mass balance reachability from the catalogue is polynomial in the number of molecules explicitly listed (forward closure) but the number of molecules is exponential in size; with mass balance the NP-completeness result for integer flows applies to explicit reaction lists, not to rule-generated networks.
- topic: CHEM.synthesis.synthesis-planning-and-retrosynthesis
- status: open
- detail: my own statement; related to the generic graph-grammar results of Andersen, Flamm, Merkle, Stadler (not read). Missing: complexity classification (polynomial, NP-complete, PSPACE-complete) of reachability for rule-based networks with bounded molecule size, including whether bounded size makes it PSPACE-complete in general.
- type: missing classification
- used: not used
- mark: own
- source: S2

## Link hints
- Multi-objective Pareto optimality theorem with V-210: route planning that accounts for how the route will be run needs objectives like separability and automatability inside the search with a proof of front recovery.
- Admissible lower-bound gap with V-209: planners that return routes certified optimal need an estimate that never exceeds true cost.
- Exact success probability hardness with V-209: planner whose routes carry a stated chance of working; estimate by sampling has no proved error bound.
- Backup-plan greedy search with V-210: plans with fallbacks for steps that fail on the real substrates.
- Assembly index NP-completeness with V-591: convergent assembly plans for exact macroscopic parts need the cost of building with reuse, which is hard in general.
- Convergent coupling dynamic programme with V-591 and V-099: choose fragment coupling order with computed yield bounds.
- Tree-versus-reuse cost with V-100: automatic synthesis of a whole process from a reaction list involves sharing of intermediates across branches.
- Smallest starting-material set with V-195: mapping a reaction network from a minimal stock of reagents.
- Petri net reachability with V-195: reachability bounds on a reaction network found automatically with stated confidence.
- Deprotection order as a graph with V-208: a chemistry programming language that checks, before any chemical is touched, that a procedure's removal order is valid.
- Rule-based network classification with V-579: backward from a target to precursors needs the complexity picture for rule-generated networks.
- Template matching tractability with V-209: why a planner can afford thousands of rules per step.

## Impressions
The most transferable pieces are certificates for planners: Pareto-front recovery, optimality of best-first search and the hardness of exact success probability each state a condition under which a computed route comes with a guarantee, and in every case the condition is a lower bound or a reliability model that nobody has. A theorem that would build this missing ingredient (a computable estimate that never overestimates the cost of making a molecule) would unlock all three at once. A second strand is exact algorithms for the shapes of routes chemists use: convergent fragment trees, order of protecting-group removal, tree cost versus shared intermediates. These are small, clean and under-used. I did not find any theory in which planners are checked against a chemistry-specific model of what is feasible, only against data.

## Not covered
Single-step reaction prediction accuracy and its datasets; template extraction methods; scoring of synthetic accessibility; condition recommendation; enzymatic and biosynthetic planning; planning with stereochemistry and selectivity constraints; economic models of price and supply. Appendix proofs of S1 and S4 were not read.
