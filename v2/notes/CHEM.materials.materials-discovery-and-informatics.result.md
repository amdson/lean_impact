# CHEM.materials.materials-discovery-and-informatics: Materials discovery and informatics (result pass)

## Before reading
Materials informatics asks three questions that have mathematical answers. (1) Same or different: when are two crystals the same, how far apart are two that are not, and can a machine compute that quickly and stably under noise? This is the theory of isometry invariants of periodic point sets. (2) Is it stable: stability is a statement about the lower convex hull of energies over all competing compounds, which turns errors in learned formation energies into errors in stability in a way that can be computed. (3) How should the next experiment be chosen: sequential design with regret bounds (Gaussian-process bandits), and what these bounds say for the kinds of spaces materials search uses. Beyond these sit questions about the size of the space being searched: how many structure families exist, and how coverage of an independent set of materials can be measured. The parent note CHEM.materials.result.md already holds the pointwise distance distribution (generic completeness, Lipschitz continuity), the discontinuity of Niggli reduction and the missing out-of-distribution guarantee; the interatomic potential note holds completeness of atomic cluster expansions and geometric expressivity limits; the synthesis note holds learning synthesisability from successes only and identifiability of powder patterns. None of these is repeated. Method note: four pages were read for this unit (see Sources); a few statements are my own derivations and are marked so.

## Sources
- S1 | https://arxiv.org/pdf/2509.15088 (Widdowson and Kurlin, "Higher-order, generically complete, continuous, and polynomial-time isometry invariants of periodic sets", September 2025) | read in full: partly. Read: abstract, sections 1 (the key questions, definitions, Problem 1.2, contributions) and the opening of section 2 (review of open challenges). Skipped: the proofs, the definition of the higher-order invariants in detail, the experiments | the exact conditions a good invariant of crystals must satisfy and what is achieved | new leaves: 5
- S2 | https://arxiv.org/pdf/2001.10591 (Bartel, Trewartha, Wang, Dunn, Jain, Ceder, "A critical examination of compound stability predictions from machine-learned formation energies", 2020) | read in full: partly. Read: abstract, the whole introduction, the opening of the results section on the relation between formation energy and stability. Skipped: the remainder of the results (the seven-model comparison) and the methods | why accurate formation energies do not give accurate stability | new leaves: 2
- S3 | https://arxiv.org/pdf/0912.3995 (Srinivas, Krause, Kakade, Seeger, "Gaussian Process Optimization in the Bandit Setting: No Regret and Experimental Design", ICML 2010 and long version) | read in full: partly. Read: abstract, introduction, the statements of theorems 2, 3 and 5 and the surrounding remarks. Skipped: proofs and experiments | regret bounds for sequential experiment selection | new leaves: 2
- S4 | https://arxiv.org/html/2610.22600v1 (survey of crystal structural prototypes, October 2026; I did not record the author names from the page) | read in full: partly. Read: section 1 (introduction), the whole of section 7 (is the prototype repertoire limited), section 8 (challenges), the opening of section 9 (conclusions), the list of sections. Skipped: sections 2 to 6 and the library descriptions | counting and coverage of crystal families, sensitivity of family labels to tolerances | new leaves: 5
- S5 | search listings only (arXiv query results for complete invariants, stability from formation energies, bandit optimisation) | read in full: no | used to find S1 to S3 | new leaves: 0

Overturned by pages: (a) I believed completeness of a continuous invariant of periodic crystals was a solved or nearly solved problem after the pointwise distance distribution. S1 states the problem (completeness, reconstruction, Lipschitz continuity and polynomial time together, its Problem 1.2) as unsolved and says it "remained open even in dimension n = 1"; what S1 achieves are higher-order invariants that are generically complete, continuous and polynomial-time and that separate all known counterexamples to the older descriptors, not a full solution. (b) I believed that machine-learned formation energies with errors near the DFT accuracy would carry over to stability screening. S2 says the opposite: formation energy is predicted well but stability is predicted poorly by all compositional models tested on 85,014 compositions, because DFT benefits from systematic cancellation of errors between competing compounds, which learned models do not, and the decomposition enthalpy is one to two orders of magnitude smaller than the formation enthalpy. (c) I expected that the number of crystal structure families might be argued finite; S4 states that recurrence of families is well supported, coverage of an independent corpus can be tested only for a declared corpus and equivalence rule, and finiteness follows from neither, and that family identifiers computed by a graph-based method change for 30.2 to 76.0 percent of retained structures when the neighbour tolerance is changed.

## Result leaves
### R: Open (stated precisely as Problem 1.2): find an invariant I of periodic point sets in n-dimensional space with up to m points per unit cell, with values in a metric space, such that (a) completeness: two periodic sets are isometric if and only if their invariants are equal (no false negatives, no false positives); (b) invertibility: every set can be reconstructed from its invariant up to isometry; (c) Lipschitz continuity: moving every point by at most epsilon moves the invariant by at most a constant times epsilon in a distance that satisfies the metric axioms; (d) the invariant, the metric and the reconstruction are computable in time polynomial in m for fixed n. No invariant meeting all four is known, even for periodic sequences on the line.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: open
- detail: Widdowson and Kurlin 2025 (S1, section 1 and the opening of section 2). On the line, a complete invariant for a fixed period (the cyclic list of gaps) is discontinuous (the integers are arbitrarily close to a set with an added point and a period m plus 1), and a continuous metric needs an expansion to the least common multiple of the motif sizes; brute-force invariants need at least 2m points, violating polynomial time. Missing: any invariant satisfying all four conditions, in any dimension.
- type: exact specification of a missing object
- used: not used; descriptors in use fail at least one condition
- mark: in source
- source: S1

### R: Higher-order pointwise distance distributions: the invariants PDD of order h greater than 1 extend the pointwise distance distribution, remain Lipschitz continuous under bounded noise, are computable in polynomial time for fixed dimension and fixed h, are generically complete, and the order-2 version separates all known pairs of non-isometric periodic sets in three-dimensional space that the plain distribution cannot tell apart. They were applied to find thousands of near-duplicates in the largest crystal databases within two days on a desktop computer.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: partial
- detail: S1 abstract and contributions paragraph; the proofs of generic completeness and continuity were not read. Completeness is not claimed for all periodic sets; the claim for the order-2 invariant is that it separates the known counterexamples, which is not a proof of completeness. Missing: completeness for every periodic set (or a counterexample), and bounds on h needed.
- type: generically complete continuous invariant with a tested counterexample list
- used: yes, to find near-duplicates in databases
- mark: in source
- source: S1

### R: Same-or-different for finite unordered point sets: for unordered m points in n-dimensional space the vector of sorted pairwise distances is generically complete (it separates all non-isometric sets outside a measure-zero set of singular sets; Boutin and Kemper 2004); four unordered points in the plane already admit infinitely many non-isometric pairs with the same six distances; complete invariants that are polynomial-time and continuous for any m under rigid motion were obtained in 2023, with a simpler complete invariant for four points under isometry. The case of three points is the side-side-side theorem.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: proven
- detail: S1 section 1, citing earlier work; the page gives these as background, I did not read the cited proofs. Missing for crystals: the periodic analogue, since subsets of a periodic set cut by boxes or balls give many non-isometric finite sets (the hexagonal lattice example of S1).
- type: classification by invariants for finite sets
- used: the finite case is used in molecular matching
- mark: in source
- source: S1

### R: Tolerance cannot be an equivalence: if two atomic arrangements are called "the same" when every point can be moved by at most a fixed small distance, then by transitivity a chain of such moves joins any two sets of the same size, so "same within tolerance" is not an equivalence relation and any classification of crystals into distinct families depends on a metric and a threshold. Consequently the family identifier of a structure changes with the tolerance: in one library analysis, across the tested changes in neighbour tolerance the identifiers changed for 30.2 to 76.0 percent of the retained structures, and whether such changes alter family membership was not decided.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: partial
- detail: The chain argument is the "sorites" argument in S1 (section 1); the percentage range is from S4's conclusions (a graph-based identifier called GraphID). Missing: a partition-based comparison that shows how often the families (not the identifiers) change, and a rule that makes novelty claims independent of the threshold or that states the dependence.
- type: well-posedness of near-duplicate detection
- used: affects novelty claims for generated crystals; S1 notes a claim of 2.2 million new crystals was rebutted by experts, partly on this basis
- mark: in source
- source: S1, S4

### R: Open: the metric entropy of crystal space: the number of balls of radius epsilon in a Lipschitz metric on isometry classes of periodic sets with m atoms per cell that are needed to cover the set of physically admissible structures (minimum interatomic distance, bounded density), as a function of epsilon and m. Without such a covering bound no learning-rate statement can be made for regression of a Lipschitz property on crystals (the error of nearest-neighbour or kernel regression is controlled by the covering radius of the training set).
- topic: CHEM.materials.materials-discovery-and-informatics
- status: open
- detail: My formulation on the basis of S1's requirement for a Lipschitz metric on the crystal isometry space; not found on the pages read. Missing: covering and packing numbers for the moduli space of periodic sets with bounded density, and the resulting minimax rates.
- type: missing quantity for learning guarantees
- used: not used
- mark: own
- source: S1

### R: Formation energy versus stability: the thermodynamic stability of a compound is its decomposition enthalpy, the energy distance between its formation enthalpy and the lower convex hull of the formation enthalpies of all competing compounds in the chemical space (positive above the hull, negative if it is on the hull, measured to a hull built without it); formation enthalpies are of order several electronvolts per atom while decomposition enthalpies are typically one to two orders of magnitude smaller, and stability is a threshold at zero. Learned formation-energy models with errors close to DFT accuracy therefore fail at stability: on 85,014 compositions of one database, seven models (five compositional, one stoichiometry baseline, one structural) predicted formation energies well but all compositional ones predicted stability poorly, with many false stable predictions, because DFT gains from systematic cancellation of error between competing compounds that learned models lack; only the structural model detected stable materials efficiently in sparse chemical spaces.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: proven
- detail: Bartel and co-workers 2020 (S2, abstract, introduction and the first results section; the model comparison results were not read). The statement about hull construction is definitional; the empirical finding is for one database and seven models. Missing: a theorem that bounds stability misclassification from formation energy error (next leaf) and a learned model whose errors cancel across a chemical space.
- type: error amplification through a threshold
- used: motivates structure-based models and stability benchmarks
- mark: in source
- source: S2

### R: Misclassification rate of a stability screen (own derivation): if the decomposition enthalpy of candidates has probability density f near zero and the model error in the decomposition enthalpy is independent of the candidate with standard deviation s (Gaussian), then the fraction of candidates whose stability is misclassified is about f(0) times s times the square root of (2 over pi), for small s; and if the error in the decomposition enthalpy is a combination of the errors of the compound and its competitors, its standard deviation is at least that of a single formation energy and grows with the number of competing phases that enter the hull unless the errors are correlated (as in DFT, where cancellation reduces it).
- topic: CHEM.materials.materials-discovery-and-informatics
- status: proven
- detail: Own calculation using the integral of the Gaussian tail from 0 to infinity equal to 1 over the square root of 2 pi; it quantifies S2's qualitative point and is not stated on the pages read. Missing: the error model is idealised (errors in learned energies are correlated across chemically similar compounds), and a test on real data.
- type: error propagation through a threshold
- used: not used
- mark: own
- source: S2

### R: Gaussian-process bandit regret bound: if the unknown objective has reproducing-kernel norm at most B, the noise is bounded by sigma, and the Gaussian-process upper confidence bound algorithm (GP-UCB) runs with confidence parameter beta_t equal to 2B + 300 gamma_t times ln cubed of (t over delta), then with probability at least 1 minus delta the cumulative regret after T evaluations is at most the square root of (C1 T beta_T gamma_T) for all T, with C1 = 8 over log(1 + sigma to the minus 2), so regret is of order square root of T times (B times root gamma_T plus gamma_T), where gamma_T is the maximum information gain from T noisy evaluations.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: proven
- detail: Srinivas, Krause, Kakade and Seeger (S3, theorem 3; the case of a function drawn from the Gaussian process is theorem 2 with an assumption of four-times differentiable sample paths, which the authors say fails for the Ornstein-Uhlenbeck kernel). Missing: gamma_T bounds for the kernels used in materials search (composition simplex, categorical choices, symmetry-invariant structure descriptors), and bounds for batch and multi-fidelity experiments.
- type: regret bound for sequential experiment design
- used: the standard justification for Bayesian optimisation, including in self-driving laboratories
- mark: in source
- source: S3

### R: The regret bound is sublinear only for smooth kernels or low dimension: the information gain gamma_T is of order d log T for a linear kernel, of order (log T) to the power d+1 for the squared-exponential kernel, and of order T to the power d(d+1) over (2 nu + d(d+1)) times log T for Matern kernels with smoothness nu greater than 1. Since the regret bound is of order the square root of T times gamma_T, it is vacuous (not below order T) when gamma_T grows at least like the square root of T; for example with d = 10 and nu = 2.5 the exponent is 110 over 115, about 0.96, so the bound says nothing. [The last example is my arithmetic.]
- topic: CHEM.materials.materials-discovery-and-informatics
- status: proven
- detail: S3 theorem 5 for the three bounds; the vacuity consequence for Matern kernels in ten dimensions is my own calculation with the stated exponent. Missing: tighter information gain bounds for kernels with additive or low-dimensional structure (as used for descriptors) and lower bounds showing what is unavoidable.
- type: dimension-dependent limit of a guarantee
- used: not used outside the bandit literature
- mark: in source
- source: S3

### R: Open: a regret or sample-complexity guarantee for choosing synthesis experiments in a materials space, in a setting that matches practice: objective with a threshold (find any material above a target), batch evaluation, categorical and continuous variables, a property that is a convex-hull distance (a non-smooth function of compositions) and failed syntheses that return no value. The gamma_T bounds above apply to smooth objectives and one-at-a-time evaluations.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: open
- detail: My formulation from S3 (what the theorem covers) together with S2 (properties that are hull distances); not found as a statement in the pages read. Missing: bounds on the number of experiments to find a material above the threshold with a stated probability, for a model class that includes hull-distance structure.
- type: missing guarantee for experiment selection
- used: not used
- mark: own
- source: S3, S2

### R: Open: is the number of realisable crystal structure families finite or effectively bounded? S4 separates three claims that are often confused: (i) recurrence, that many records reuse few families (well supported: space groups are populated very unevenly, intermetallic structure types follow a heavy-tailed frequency distribution, a few nets dominate coordination polymers); (ii) coverage, that a bounded catalogue covers a declared fraction of an independent corpus (testable only for a declared corpus and equivalence rule, rarely measured); (iii) finiteness of the space of physically realisable families, which follows from neither. It proposes the measurable quantities C(K), the fraction of an independent corpus covered by K families chosen from a reference corpus, and F(N) or F(t), the number of distinct families seen after N structures or by year t, and compares with proteins (an estimate of about 1000 families by Chothia; 92 percent of 369,512 domains from 21 organisms assigned to existing CATH superfamilies in a later study).
- topic: CHEM.materials.materials-discovery-and-informatics
- status: open
- detail: S4 section 7 (read in full). The chronological test set MPTS-52 has 40,476 entries with earliest reference years from 1913 to 2013 (a proxy for first report). Missing: a proved or estimated bound on F(N) (for example a species-richness estimator with confidence interval) under a fixed family definition, and a statement of how the bound depends on the tolerance (the previous tolerance leaf).
- type: precisely stated open question about a count
- used: relevant to whether catalogues of structures can be complete
- mark: in source
- source: S4

### R: Open: a canonical, computable test of whether an ordered computed structure is an ordering of a known disordered phase (a decoration of a parent structure with partial occupancy), with continuity under noise. S4 reports that ordered computational predictions that correspond to known disordered phases have been counted as new materials, that high-entropy materials make the relation between a parent arrangement and its configurational realisations central, and that a static ordered template cannot represent partial occupancy or fluctuating structure.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: open
- detail: S4 section 8.2; the formulation as a test with required properties is mine, modelled on the four conditions of Problem 1.2. Missing: a definition of equivalence between an ordered supercell family and a partially occupied parent, and an algorithm in polynomial time for a fixed supercell size.
- type: missing equivalence for disordered phases
- used: not used
- mark: in source
- source: S4

### R: Template retrieval and substitution are strong baselines and generative models depend on training families: S4 reports that substitution, enumeration and template retrieval remain useful discovery methods and strong baselines for generative models, that a recent study found deep generative models implicitly use structural templates, and that a stoichiometric ablation shows sensitivity to training coverage but does not isolate generalisation to unseen structural families; it calls for tests in which whole structural families are withheld from training.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: partial
- detail: S4 sections 1 and 9 (the claim that generative models use templates is quoted from a cited study I did not open). Missing: the family-held-out test itself on an agreed family definition, with a statement of the tolerance used.
- type: evaluation design with an open measurement
- used: used to benchmark generators
- mark: in source
- source: S4

### R: Counting the search space: with about 80 technologically relevant elements there are about 1.6 million quaternary chemical spaces (80 choose 4 equals 1,581,580 by arithmetic), about 10 to the 10 quaternary compositions are plausible under electronegativity and charge-balance rules, and the experimental inorganic structure database contains about 10 to the 5 entries; this is the quantitative basis of the "needle in a haystack" view of discovery. The count of charge-balanced compositions with bounded stoichiometry is a bounded integer counting problem solvable by dynamic programming in time polynomial in the largest allowed stoichiometric coefficient.
- topic: CHEM.materials.materials-discovery-and-informatics
- status: proven
- detail: The counts are from S2's introduction; the exact binomial and the dynamic-programming remark are mine. Missing: the number of distinct structures per composition, which is the bigger factor and has no estimate (see the open family-count leaf).
- type: counting statement
- used: used to argue the scale of discovery problems
- mark: in source
- source: S2

## Link hints
- Problem 1.2 and higher-order pointwise distance distributions with V-028 and V-005: checking whether a predicted material is new, with a metric rather than a tolerance, before asking if it can be made.
- Tolerance is not an equivalence, family identifier sensitivity with V-028: novelty and discovery counts of generated materials depend on a stated threshold.
- Formation energy versus stability and the misclassification formula with V-028 and V-578: which computed materials can be made needs decomposition-energy errors, not formation-energy errors.
- Gaussian-process regret bound and its dimension limit with V-579 and V-204: a planner or catalyst search that chooses experiments should state what guarantee its model class gives.
- Open sample-complexity for hull-distance objectives with V-213 and V-214: reaction conditions and catalysts chosen from few experiments need a guarantee for threshold objectives.
- Finiteness of structure families (open) with V-359 and V-230: a catalogue that claims to cover every achievable behaviour needs a count of the families.
- Ordered versus disordered parent test with V-580 and V-005: phase identification and structure prediction both need a rule for ordered models of disordered phases.
- Metric entropy of crystal space (open) with V-583 and V-570: guarantees on a learned model's accuracy beyond its training set need covering numbers.
- Generator coverage by family-held-out tests with V-005 and V-578: structure generators that find types absent from training need the family definition fixed first.

## Impressions
The cleanest object here is Problem 1.2: a four-part specification of an invariant of crystals that nobody has met, with an explicit partial answer (generically complete invariants of higher order) and a list of counterexamples to test any candidate. It is the type of target an AI prover could attack directly (a construction plus a proof of completeness and continuity). The stability error amplification and the dimension limit of the bandit regret bound are small exact statements that explain why standard machine-learning pipelines for discovery under-deliver, and each leaves a precise gap (error correlation, structured kernels). The family-count question is open in a way that has a measurable form and a protein analogy; its answer depends on a tolerance, which links it to the first leaves. I found no result in this unit that guarantees extrapolation outside the training data; that guarantee (held in the parent note) is still missing.

## Not covered
Generative model architectures and benchmarks; molecular property prediction; the synthesisability and autonomous laboratory literature (synthesis note and value pass); uncertainty quantification methods (conformal prediction, held under another leaf); symmetry-equivariant networks (interatomic potential note); the proofs in S1 and S3; a survey of the cited chronological test sets; reproducibility and database interoperability beyond the point made in S4.
