# CHEM.synthesis.reaction-optimisation: Reaction optimisation (result pass)

## Before reading
The parent note already holds five results for this topic: the regret bound for Bayesian optimisation with Gaussian processes (GP-UCB), the Kiefer-Wolfowitz verification theorem for optimal experiment sets, best-arm identification, the transfer bound between related problems, and group testing for pooled screening. I do not repeat them. What remains falls into five groups. (1) Limits and matching constructions for optimisers: lower bounds on regret, the exponential cost of global search in high dimension, effective-dimension embeddings, optimisation over mixed categorical and continuous spaces. (2) Optimisation with side conditions that a laboratory has: safety limits, several objectives at once, batches, a stopping rule, worst-case performance across substrates. (3) Experimental design combinatorics: Hadamard matrices as screening designs, sparse screening, mixture designs. (4) Learning the model of the reaction itself: identifiability of rate constants, discrimination between rival mechanisms, noise ceilings on what a yield predictor can score. (5) Portfolio selection (a small set of conditions that between them work for every substrate). Before searching I expected the theory to be bandit and design-of-experiments results imported from statistics, with little shaped by chemistry; the pages confirm this and add that the newest chemistry-facing work (generality-oriented optimisation) is benchmark-driven with no stated guarantees.

## Sources
- S1 | https://arxiv.org/pdf/2510.16293 (Oh and coauthors, "Synergizing chemical and AI communities for advancing laboratories of the future", outlook, 2025) | read in full: partly. Read: abstract, introduction, the section on featurising discrete inputs, the paragraph on experimental design optimisation, the whole case study on the open-source Bayesian optimisation tool EDBO (human comparison game, Mitsunobu reaction, multi-objective update), summary and outlook. Not read: other case studies, LLM agent section | how Bayesian optimisation is used on reaction spaces of about 1,728 to 180,000 conditions, stopping behaviour | new leaves: 1
- S2 | https://arxiv.org/pdf/2206.03301 (Wang, Jin, Schmitt, Olhofer, "Recent advances in Bayesian optimization", survey, 2022) | read in full: partly. Read: the section on high-dimensional optimisation (opening), mixed search spaces (3.2.5), noisy and robust optimisation (opening), constraints (3.4.1), batch methods (3.9.1 and 3.9.2 start), challenges and future directions (distributed), conclusion. Not read: multi-fidelity, transfer, federated, fair optimisation sections in detail | what Bayesian optimisation variants exist and what the authors call open | new leaves: 3
- S3 | https://en.wikipedia.org/wiki/Hadamard_matrix | read in full: partly. Read: the lead, Sylvester and Paley constructions, the Hadamard conjecture section including the list of 12 unknown orders below 2000 and the August 2026 announcement, and the applications list (Plackett-Burman designs, compressed sensing, coded aperture spectrometry). Not read: classification sections, generalisations | existence of orthogonal two-level designs | new leaves: 1
- S4 | https://arxiv.org/pdf/2502.18966 (Schmid and coauthors, "Bayesian Optimization for General Reaction Conditions", CurryBO, v2 June 2026) | read in full: partly. Read: abstract, introduction, the limitation passage on the bandit baseline, discussion. Not read: methods details, benchmark tables | optimisation of conditions that work across many substrates | new leaves: 2
- S5 | https://arxiv.org/pdf/1811.08336 (Jeronimo, Perez Millan, Solerno, "Identifiability from a few species for a class of biochemical reaction networks", 2019) | read in full: partly. Read: abstract, introduction, the first example. Not read: proofs | when rate constants of a mass-action network can be recovered from measurements of one species | new leaves: 1
- S6 | search summaries only (two web searches: Bayesian optimisation reviews; identifiability of reaction networks) | read in full: no (search summary) | the Chemical Society Reviews 2026 review of Bayesian optimisation for reactions is open access but its host is not allowed here, so its content is not used | new leaves: 0
- S7 | no page | read in full: not applicable | all remaining leaves are from memory and marked own | new leaves: 9

Overturned by pages: (a) I believed the smallest order for which no Hadamard matrix is known was 668, with the conjecture open for all multiples of four. S3 (Wikipedia) says that in August 2026 Alpoge, Voinov and Reynolds-Haertle, assisted by Claude, announced explicit constructions for all twelve unknown orders below 2000, including 668. The general conjecture (order 4k for every k) is still listed as open. I could not verify the announcement beyond that page. (b) I believed generality-oriented reaction optimisation had at least some regret theory. S4 gives none: it is a benchmark study of strategies with the claim that exploring conditions first and then choosing substrates by uncertainty is best, and it reports that a bandit baseline needs about 50 experiments to initialise on spaces of 20 to 96 conditions. (c) S2 says that very few studies address mixed categorical and continuous variables and that the high-dimensional case is "a critical open challenge"; I had thought embedding methods had closed it for practical purposes.

## Result leaves
### R: Regret lower bound for Gaussian process bandits: for a smoothness-nu Matern kernel in d dimensions, no algorithm has cumulative regret below order T to the power (nu plus d) over (2 nu plus d) in the worst case over functions of bounded kernel norm, and there are algorithms (not plain GP-UCB) that match this up to logarithmic factors; for the squared-exponential kernel the optimal regret is only polylogarithmic in T times the square root of T.
- topic: CHEM.synthesis.reaction-optimisation
- status: partial
- detail: Scarlett, Bogunovic, Cevher 2017 for the lower bound; Vakili and coauthors 2021 and Li and Scarlett 2022 for near-matching upper bounds (all from memory, not read). Missing: lower and upper bounds for mixed categorical and continuous spaces with kernels built from molecular descriptors, which is the case S1 describes (three categorical and two continuous variables in the game; seven mixed variables, 180,000 conditions in the Mitsunobu case).
- type: sharp rate for an optimiser class
- used: not used by chemists explicitly
- mark: own
- source: prior

### R: Global optimisation of a Lipschitz function in d dimensions needs of order (L times diameter over epsilon) to the power d evaluations in the worst case to find a point within epsilon of the maximum, for any algorithm (adaptive or not), and a grid or the Piyavskii-Shubert method achieves this order. So no optimiser can be fast in a high-dimensional condition space without further structure on the yield surface.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Nemirovski and Yudin 1983 (from memory, not read). S2 states that extending Bayesian optimisation to high dimensions is a critical open challenge and attributes it to the search space growing exponentially with dimension. Missing: a statement of which structural assumptions chemical yield surfaces satisfy (few active variables, additive terms, monotone trends) that are checkable from a few experiments.
- type: curse-of-dimensionality lower bound
- used: not used outside optimisation theory
- mark: in source
- source: S2

### R: Low effective dimension embedding: if the yield depends on only d_e directions among D variables (the function is constant along a D minus d_e dimensional subspace), then with probability one a random linear map from d dimensions, with d at least d_e, contains a point achieving the global optimum, so the search can be done in d dimensions; with box constraints d must be larger by a margin (sufficient: d equal to d_e times a constant); a random embedding therefore lets optimisation scale with d_e, not D.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Wang, Zoghi, Hutter, Matheson, de Freitas 2016, theorem on random embeddings (from memory; S2 lists linear and non-linear embedding methods in its high-dimensional section, read). Missing: versions for categorical variables (a solvent has no direction), for effective dimension that changes with the substrate, and a way to check d_e from data before relying on it.
- type: structural assumption giving a dimension-free rate
- used: used in machine learning hyperparameter search
- mark: in source
- source: S2

### R: Sparse screening of factors: if only s of p two-level factors (temperature high or low, ligand present or not) have a main effect, a random plus-or-minus-one design with m of order s log(p over s) runs identifies the active factors and their effects with high probability by L1-minimisation (the restricted isometry property of random sign matrices; Candes, Tao, Donoho); a Hadamard design of n runs estimates up to n minus 1 main effects orthogonally with the smallest possible variance. With interactions the run count rises with the number of active interaction terms, of order (s squared) log p in the worst case without heredity assumptions.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: compressed sensing theorems (from memory) and Plackett-Burman designs (S3 lists them as an application of Hadamard matrices). Missing: guarantee for screening with graded noisy yields and categorical factors with more than two levels, and with yield censored at 100 percent, which is the typical response.
- type: sample-complexity bound for sparse effects
- used: Plackett-Burman screening is used in process development; sparse recovery is not
- mark: own
- source: S3

### R: Hadamard conjecture: a square matrix of plus and minus ones with H times its transpose equal to n times the identity exists for every n that is a multiple of 4. Such matrices give two-level orthogonal screening designs for n minus 1 factors in n runs. Known for all multiples of 4 below 2000 except twelve (668, 716, 892, 1132, 1244, 1388, 1436, 1676, 1772, 1916, 1948, 1964) as of 2014; a construction for all twelve was announced in August 2026; the conjecture for all orders remains open. Any proposed matrix is checked by a matrix multiplication.
- topic: CHEM.synthesis.reaction-optimisation
- status: open
- detail: S3 (read): Sylvester 1867 (orders power of two), Paley 1933 (orders q plus 1 for prime powers q congruent to 3 mod 4, and 2(q plus 1) for q congruent to 1 mod 4), order 92 by Baumert, Golomb, Hall 1962, order 428 by Kharaghani and Tayfeh-Rezaie 2005; the August 2026 announcement is reported on the page and I have not seen the matrices. Missing: a proof for all orders. For reaction screening only small orders matter and all are known; the relevance is as a model of an open construction with a trivially machine-checkable certificate.
- type: existence of designs, with certificate check
- used: used in screening designs, signal coding and spectrometry masks
- mark: in source
- source: S3

### R: Safe Bayesian optimisation: given a safety function (for example peak exotherm or pressure, learned from a Gaussian process whose smoothness is bounded in the kernel norm) and a threshold, an algorithm that only runs conditions whose lower confidence bound on safety is above the threshold never runs an unsafe condition with probability at least 1 minus delta, and within a finite number of experiments returns a condition within epsilon of the best one among those reachable from the initial known-safe set by safe steps.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Sui, Gotovos, Burdick, Krause 2015 (SafeOpt) and Berkenkamp, Krause, Schoellig 2016/2021 (from memory, not read). S2 describes constrained acquisition by the probability of feasibility and says the constrained expected improvement can be brittle for highly constrained problems; that method has no such guarantee. Missing: safety functions with cliffs (runaway onset is a threshold, not a smooth function), disconnected safe regions that the algorithm cannot reach, and categorical variables; S1 of the flow note shows that real systems rely on cut-off logic instead.
- type: optimisation with a probabilistic safety guarantee
- used: used in robotics tuning; not used in chemistry
- mark: own
- source: S2

### R: Pareto-set identification with a guarantee: with a Gaussian process model for each objective (yield, selectivity, cost), an adaptive algorithm (epsilon-PAL) classifies every candidate condition as epsilon-Pareto-optimal or dominated, and returns a set that contains all conditions that are Pareto-optimal and no condition worse than epsilon from the front, with probability at least 1 minus delta after a number of evaluations bounded by the maximum information gain, for a finite set of candidates.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Zuluaga, Krause, Puschel 2016 (from memory). S1 reports that the reaction optimiser EDBO+ added multi-objective use (yield, selectivity, cost) with no such guarantee; S2 notes expected hypervolume improvement has desirable theoretical properties but gives no bounds. Missing: batch versions with the plate sizes of high-throughput experiments, and the stopping certificate for continuous variables.
- type: PAC guarantee for multi-objective search
- used: not used in chemistry
- mark: own
- source: S1

### R: Batch Bayesian optimisation with a regret guarantee: GP-BUCB (choose B conditions per round using the posterior variance that would hold after the pending experiments, with the mean frozen) has cumulative regret within a factor exp(C) of sequential GP-UCB, where C bounds the information gained within one batch, and C is a constant independent of batch size B if the first rounds spend a stated initial number of experiments by pure uncertainty sampling.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Desautels, Krause, Burdick 2014 (from memory; S2 describes GP-BUCB as the extension of GP-UCB that keeps the sublinear regret). Missing: a guarantee for batches of tens to hundreds (96-well plates) where C may be large, for mixed spaces, and with plates that must share some conditions (same temperature in one block).
- type: regret bound with batch penalty
- used: batches of 5 to 10 are used by EDBO (S1) without this guarantee
- mark: in source
- source: S2

### R: Optimising over a mixed discrete space is hard in general: maximising an upper confidence bound over the choices of n binary or categorical reaction components (ligand, base, solvent, additive present or not), when the surrogate has pairwise interaction terms, is a binary quadratic optimisation problem, NP-hard (it contains maximum cut). With additive surrogates (no interactions) it separates by component and is solved in time linear in the number of components. S1's practitioners avoid the problem by scoring the entire enumerated reaction space (1,728 and 180,000 conditions).
- topic: CHEM.synthesis.reaction-optimisation
- status: partial
- detail: the hardness is my own statement (reduction from maximum cut by choosing pairwise terms equal to graph edge weights; not written out). S2 (3.2.5, read) says very few studies address mixed variables. Missing: approximation guarantees (semidefinite rounding gives a constant factor for the quadratic case when interaction weights are non-negative) and a rule that connects surrogate interaction structure to chemistry so that the hard instances are excluded.
- type: hardness of the inner optimisation step
- used: enumeration is used when the space is small enough
- mark: own
- source: S2

### R: A certified stopping rule for a reaction optimisation campaign is missing. A model-free certificate is impossible: for a function on a continuum, no finite set of evaluations can show that the best value seen is within epsilon of the maximum unless a smoothness bound is assumed (this is the lower bound above); on a finite list of K conditions certification requires evaluating all K. With a Gaussian process prior, stopping when the posterior probability of a better condition by more than epsilon is below a threshold gives a guarantee only if the prior is right.
- topic: CHEM.synthesis.reaction-optimisation
- status: open
- detail: S1 reports that EDBO ends when the optimum is reached or the probability of finding an improved condition is low, and that many human participants stopped before reaching a quantitative yield, while the optimiser found the best in all fifty plays of its benchmark game (1,728 conditions, 5 experiments per day, 20 days). Missing: a stopping rule with a stated error probability under a smoothness class that chemists can check (for example Lipschitz in descriptors with a measured constant), and a lower bound for the number of extra experiments needed to certify.
- type: missing certificate
- used: used heuristically
- mark: in source
- source: S1

### R: Generality-oriented optimisation has no regret theory: the task is to pick reaction conditions whose mean yield (or minimum yield, or number of substrates above a threshold) over a set of substrates is highest, when each experiment reveals a single condition-substrate pair, so each condition is evaluated only on a sample of the substrates. A regret bound for mean-yield generality, with the learner choosing both condition and substrate, and for worst-case generality, is not stated anywhere I read. The relevant theory (contextual Gaussian process bandits where the context is chosen by nature; adversarially robust optimisation with a regret bound, StableOpt) covers neighbouring problems, not this one.
- topic: CHEM.synthesis.reaction-optimisation
- status: open
- detail: S4 formalises the problem as optimisation of curried functions (a function from conditions to a function of substrates) and reports only benchmark results on four tasks with 20 to 96 conditions, finding that explorative condition choice plus uncertainty-guided substrate choice works best; the neighbouring theory is from memory (Krause and Ong 2011; Bogunovic and coauthors 2018). Missing: a regret or sample-complexity bound for this problem under a product kernel on conditions and substrates, showing how many experiments are needed per substrate to certify generality.
- type: missing sample-complexity result
- used: not used
- mark: in source
- source: S4

### R: Portfolio of conditions for a library: if a plate can run K different conditions per substrate and the aim is that for every substrate at least one of the K gives a good yield, the expected best-of-K yield over a set of substrates is a monotone submodular function of the chosen set of conditions, so greedy selection achieves at least 1 minus 1 over e (about 63 percent) of the best possible value, and no polynomial algorithm does better in the worst case unless P equals NP (the problem contains maximum coverage).
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Nemhauser, Wolsey, Fisher 1978 for greedy; Feige 1998 for hardness (from memory, not read). Missing: the version in which yields are unknown and learned during the selection (submodular bandits give regret bounds with the same factor) and substrates with unequal importance and yield noise; S4's definitions of generality (mean, threshold count) do not use best-of-K.
- type: approximation guarantee for portfolio design
- used: not used in chemistry
- mark: own
- source: S4

### R: Identifiability of rate constants: under mass-action kinetics a reaction network defines a polynomial system of differential equations; necessary and sufficient conditions for the rate constants to be uniquely determined by the trajectories (noise-free, any length) are known (Craciun and Pantea 2008), and different networks can give identical dynamics, so some reaction mechanisms cannot be told apart by any data. For sequential multisite phosphorylation-type networks, successive time derivatives of one chosen species per connected component, up to an order bounded roughly by the component length, determine all rate constants.
- topic: CHEM.synthesis.reaction-optimisation
- status: partial
- detail: S5 (abstract and introduction read; proofs not read) for the second statement; the first is cited there. Missing: identifiability from noisy samples at finitely many times (derivatives of noisy data are unstable), and designs of experiments that make a network identifiable when it is not from a single species.
- type: identifiability theorem under exact data
- used: used in systems biology; not used in reaction optimisation
- mark: in source
- source: S5

### R: Optimal experiments to choose between rival mechanisms: for two candidate models, the design that maximises the least squared difference between their best-fitting predictions (T-optimality) satisfies an equivalence theorem, like Kiefer-Wolfowitz, so that the optimality of a proposed set of experiments can be checked by a simple condition on the difference function.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Atkinson and Fedorov 1975 (from memory). Missing: sequential designs with many rival mechanisms (the number grows with the reaction network), with non-linear models for which the criterion is not concave in the design, and with identifiability gaps (see the previous leaf).
- type: optimality certificate for model discrimination
- used: used in kinetic model discrimination
- mark: own
- source: prior

### R: Noise ceiling for yield prediction: if repeating the same reaction gives yields with variance sigma squared and the yields across the data set have variance V, no predictor, however good, has expected squared error below sigma squared, so the squared correlation (R squared) on new data cannot exceed 1 minus sigma squared over V; a reported value above this indicates leakage from test to training data or a noise estimate that is too high.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: elementary (decomposition of squared error); nothing in S1 or S4 states a replicate noise level. Missing: measured replicate variances for common high-throughput experiment platforms (plate position effects, reagent age) and a procedure to bound the ceiling from a small number of replicates.
- type: upper bound on achievable accuracy
- used: not used in reporting
- mark: own
- source: S4

### R: Mixture designs for solvent blends: for the quadratic Scheffe model of a response over blends of q components (proportions summing to one), the D-optimal design puts weight only on the pure components and the equal binary blends (edge midpoints), and a simplex-lattice design of degree m needs the number of runs equal to the binomial coefficient of (q plus m minus 1) choose m.
- topic: CHEM.synthesis.reaction-optimisation
- status: proven
- detail: Scheffe 1958 for the models and lattice counts; Kiefer 1961 for the optimal quadratic design on the simplex (from memory, not read). Missing: designs with constraints that chemists impose (miscibility gaps, boiling point limits), and blends combined with categorical choices.
- type: optimal design on a constrained domain
- used: used in formulation development
- mark: own
- source: prior

## Link hints
- Matern regret lower bound with V-213: conditions that carry over to new molecules without fresh optimisation are limited by rates that need chemistry-specific kernels.
- Lipschitz lower bound and random embedding with V-213: yield surfaces with few active variables are what makes reaction conditions transferable.
- Hadamard conjecture and sparse screening with V-195: factor screening to map which parts of a reaction network matter, with a trivially checkable design certificate.
- Safe Bayesian optimisation with V-206 and V-205: self-optimising flow systems that never cross a runaway or blocking boundary while searching.
- Pareto-set identification with V-209: routes and conditions chosen on yield, cost and selectivity together with a stated confidence.
- Generality regret gap with V-213: conditions that carry over to new molecules have no stated number of experiments per substrate.
- Certified stopping rule with V-213 and V-211: autonomous campaigns that know when to stop, instead of stopping on a heuristic.
- Portfolio submodularity with V-213: a small plate of conditions that between them cover a compound library.
- Identifiability theorem with V-195 and V-542: mechanisms recovered from time series only when the network is identifiable at all.
- T-optimal design with V-542: experiments chosen to tell mechanisms apart.
- Noise ceiling with V-213: honest accuracy limits on yield predictors across laboratories.
- Mixed-space acquisition hardness with V-214: choosing a ligand on screen for yield and selectivity involves optimisation over combinatorial spaces.

## Impressions
The most transferable results are the guarantees that exist for bandit and Gaussian process methods but have not been proved for the shape of chemical search spaces: mixed categorical and continuous variables, batches of tens, safety cliffs, and worst-case or mean performance across substrates. Each is a precisely stated gap with a known neighbouring theorem, so the missing idea is a modelling assumption that is both checkable by chemists and strong enough to give a rate. Two clean statements cut against optimism: global optimisation over a continuum is exponentially hard without structure, and a stopping certificate without a smoothness assumption is impossible. The Hadamard conjecture is an unusual item in this note: it is a pure construction problem with a one-line certificate, and the page I read says a large part of it was settled with AI assistance in August 2026.

## Not covered
Kinetic parameter estimation algorithms; self-driving laboratory architecture; multi-fidelity optimisation (computed versus measured yields); high-throughput plate effects; optimisation with unknown constraints in flow (covered partly in the flow note); reinforcement learning for sequential experimentation; LLM-guided optimisation. The 2026 Chemical Society Reviews review of Bayesian optimisation for reactions was not opened (host not allowed).
