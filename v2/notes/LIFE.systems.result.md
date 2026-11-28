# LIFE.systems: Systems biology and bioinformatics (result pass)

## Before reading
This subfield has three theory pockets. (1) Inference: what can be recovered about the wiring or the dynamics of a cell from data, and how much data it takes. The theorems are identifiability results (can two different models give the same data?), sample-complexity bounds, and structural results linking network shape to behaviour (a loop of one sign is needed for multiple steady states, another sign for oscillations). (2) Stochastic reaction networks: exact and approximate simulation, with error bounds, and exact solutions for special classes. (3) Algorithms on sequences and genomes: alignment and edit distance (with proofs of what cannot be done faster), assembly from reads (with a sharp feasibility condition), phylogeny reconstruction (with error radius), indexing. Many results here are conditional (assuming a standard unproved conjecture in computer science) and state exactly what is impossible, which is useful because it tells a builder where effort is wasted. Already held and not repeated: deficiency-zero theorem (RP-335), reachability in vector addition systems (RP-336), reaction-network computing (RP-078, RP-386 to RP-391), trace reconstruction (RP-186), rare-event estimation (RP-367), Bayesian experimental design (RP-358), conformal prediction (RP-355).

## Sources
- S1 | https://arxiv.org/pdf/2102.09204 (Lavenant, Zhang, Kim, Schiebinger, "Towards a mathematical theory of trajectory inference") | read in full: partly. Read: abstract, contents, introduction, setup of the drift-diffusion model with branching, the first part of the summary of contributions. Not read: theorem proofs, numerical section, discussion | recovering cell trajectories from snapshots | new leaves: 1
- S2 | https://arxiv.org/pdf/1301.0068 (Bresler, Bresler, Tse, "Optimal assembly for high throughput shotgun sequencing") | read in full: partly. Read: introduction, problem statement, results summary with the feasibility plot description, the "Discussions and extensions" section and the start of the simulations section. Not read: proofs | exact condition for reconstructing a genome from reads | new leaves: 1
- S3 | https://arxiv.org/pdf/1702.05468 (Kuntz, Thomas, Stan, Barahona, rigorous bounds on stationary distributions of the chemical master equation) | read in full: partly. Read: abstract and introduction. Not read: methods, examples | certified bounds for stochastic reaction networks | new leaves: 1
- S4 | https://arxiv.org/pdf/1812.10180 (Hong, Ovchinnikov, Pogudin, Yap, SIAN software for structural identifiability) | read in full: partly. Read: introduction, section 2 (existing software), start of section 3. Not read: the rest | which parameters of an ODE model can be recovered even from perfect data | new leaves: 1
- S5 | https://arxiv.org/pdf/1810.03664 (Chakraborty, Das, Goldenberg, Koucky, Saks, constant-factor approximation of edit distance in truly subquadratic time) | read in full: partly. Read: abstract and the whole introduction including statements of Theorems 1.1 and 1.2 and the paragraph of further developments. Not read: proofs | edit distance complexity | new leaves: 1
- S6 | https://en.wikipedia.org/wiki/Chemical_reaction_network_theory and https://en.wikipedia.org/wiki/Edit_distance | read in full: no (partly). Read the passages on stability results, deficiency zero theorem and injectivity references, and on the exact algorithms for edit distance | background | new leaves: 0
- S7 | search summaries: status of the global attractor conjecture; Andoni and Nosatzki near-linear constant-factor edit distance; open problems in structural identifiability (a 2021 paper on ERK kinetics lists a criterion for identifiability at specific time points as open); near-optimal assembly with noisy reads | read in full: no (search summary) | named but not opened | new leaves: 2

Overturned by pages: (a) I believed the global attractor conjecture for complex-balanced reaction networks was settled by Craciun in 2015; the search summary says a 2025 survey calls that work an outline of a proof, with proofs accepted only for special cases (single linkage class, strongly endotactic, two-dimensional), and open for endotactic networks. (b) I believed the near-linear constant-factor edit distance algorithm had O(n polylog) time; the summary says n to the power 1 plus epsilon for any fixed epsilon. (c) S2 contradicts my belief that assembly was a hard optimisation problem with no meaningful optimum: the optimisation formulations are NP-hard, but the goal of complete reconstruction has a clean feasibility condition and a near-optimal polynomial algorithm.

## Result leaves
### R: Trajectory inference from snapshots: if cells follow a drift-diffusion process whose drift is the gradient of a time-dependent potential (with known diffusion), the law of whole trajectories is determined by the curve of marginal distributions over time, and a convex estimator based on entropy-regularised optimal transport recovers that law as the number of sampled time points grows, even when each time point holds a single sample. Without the potential assumption the law is not determined (a rotating drift can leave marginals constant).
- topic: LIFE.systems.biological-network-inference
- status: partial
- detail: Lavenant, Zhang, Kim, Schiebinger (Annals of Applied Probability 2024), Theorems 1.1 and 1.2 in S1; I read the statements as summarised, not the proofs. Missing: finite-sample error rates, non-gradient drifts, cell-cell interaction, and a way to decide from data whether the potential assumption holds.
- type: identifiability theorem with consistent convex estimator
- used: the estimator (global Waddington-OT) is applied to reprogramming data
- mark: in source
- source: S1

### R: Structural identifiability of ODE models: for a model with rational right-hand sides, whether each parameter or initial condition can be uniquely recovered from continuous noise-free output is decidable by differential algebra (algorithm of Hong, Ovchinnikov, Pogudin and Yap), implemented in SIAN; local identifiability is much cheaper to test than global. The main limitation is computational cost; open items: a criterion for identifiability from measurements at specific time points, and models whose structure changes.
- topic: LIFE.systems.biological-network-inference
- status: partial
- detail: S4 states the problem and compares software (local tests: ObservabilityTest, EAR; global: DAISY, COMBOS, GenSSI, SIAN). The open items come from search summaries (S7). Missing: tests that are fast on genome-scale models and tests with noisy discrete data.
- type: decision procedure with high cost
- used: used before parameter fitting in systems biology
- mark: in source
- source: S4

### R: Modular response analysis: from steady-state responses of all n nodes of a network to one perturbation at each node, the matrix of local (direct) interaction strengths between nodes can be recovered exactly, without knowing kinetics; this gives the sign and strength of each edge, with directions.
- topic: LIFE.systems.biological-network-inference
- status: proven
- detail: Kholodenko and coauthors 2002; extensions to fewer perturbations and noise by Sontag and others (from memory, not read). Missing: guarantees under noise and hidden nodes.
- type: exact reconstruction from perturbation data
- used: used in signalling network studies
- mark: own
- source: prior

### R: Interventions needed for causal structure: to identify a causal graph on n variables, n-1 single-variable intervention experiments are needed in the worst case, whereas about log2 n experiments are enough if each may intervene on many variables at once (Eberhardt, Glymour, Scheines 2005). Observational data alone identifies the graph only up to its Markov equivalence class.
- topic: LIFE.systems.biological-network-inference
- status: proven
- detail: From memory, not read. Relevance: pooled CRISPR perturbation screens can intervene on many genes per cell. Missing: bounds with cycles, hidden variables and noisy outcomes, and a design that uses the multi-gene intervention budget optimally in a real screen.
- type: experiment count
- used: used in causal-inference literature; partly used in perturbation screens
- mark: own
- source: prior

### R: Feedback-loop rules of Thomas: a gene regulatory network can have several steady states only if its interaction graph contains a positive circuit (a loop with an even number of inhibitions), and can show sustained oscillation only if it contains a negative circuit; proved for continuous models (Soule) and discrete (Boolean, multilevel) models (Remy, Ruet, Thieffry and others).
- topic: LIFE.systems.biological-network-inference
- status: proven
- detail: From memory, not read. These are necessary conditions only; the converse (sufficiency) needs more. Missing: a sufficient-condition catalogue that lets one design a network from its graph with a guarantee of the wanted behaviour.
- type: structure-behaviour necessary conditions
- used: used to prune hypotheses for biological networks
- mark: own
- source: prior

### R: Boolean networks: the number of fixed points of an n-node Boolean network is at most 2 to the power of the size of a smallest set of nodes that hits every feedback cycle (a feedback vertex set); deciding whether a Boolean network has a fixed point is NP-complete in general.
- topic: LIFE.systems.biological-network-inference
- status: proven
- detail: Aracena 2008, Riis 2007 (from memory, not read). Missing: tight attractor-count bounds for realistic regulatory update rules.
- type: bound on behaviour from graph structure
- used: used in modelling cell fate
- mark: own
- source: prior

### R: Global attractor conjecture: a mass-action reaction network that is complex balanced has, within each set of states with the same conserved quantities, a unique positive steady state that attracts every trajectory starting in the positive region. Proved for networks with a single linkage class (Anderson 2011), for strongly endotactic networks, and in two dimensions; Craciun (2015) claims the general case with toric differential inclusions, but a 2025 survey described it as an outline and acceptance is not confirmed in my sources; open for endotactic networks.
- topic: LIFE.systems.biological-network-inference
- status: partial
- detail: From a search summary (S7), not opened. The conjecture is also stated as a gap for circuits built from reactions: it would say that a compiled chemical program with complex balance cannot fail to converge.
- type: global stability conjecture for a structural class
- used: complex-balanced theory used to certify stability of reaction models
- mark: in source
- source: S7

### R: Multiple-steady-state criteria for reaction networks: if the rate function of a network is injective on every conserved-quantity class (checked by a sign condition on a determinant, the Jacobian polynomial) then there is no choice of rate constants giving two steady states; the deficiency one theorem gives sufficient conditions for existence of multiple steady states or their absence. Whether a given network can have multiple steady states for some rate constants is decidable (real algebraic geometry) but no efficient complete test is known.
- topic: LIFE.systems.biological-network-inference
- status: partial
- detail: Craciun and Feinberg 2005-2006; Feinberg 1987 (cited on S6, statements from memory). Missing: a test that scales to networks with hundreds of species and returns a certificate of either behaviour.
- type: criteria with incomplete coverage
- used: Chemical Reaction Network Toolbox
- mark: own
- source: S6

### R: Learning network structure from samples: finding a highest-scoring Bayesian network is NP-hard (Chickering 1996) but solvable exactly by dynamic programming in time about n times 2^n for n variables; bounded-degree Ising models can be learned in polynomial time (Bresler 2015), and any method needs at least a number of samples growing like the log of the number of variables (Santhanam and Wainwright 2012).
- topic: LIFE.systems.biological-network-inference
- status: proven
- detail: From memory, not read. Missing: sample-complexity theory that matches single-cell data (zero inflation, time ordering, hidden variables) and says when inferred edges are real.
- type: complexity and sample bounds
- used: used in gene network inference practice
- mark: own
- source: prior

### R: Rigorous bounds on stationary distributions of the chemical master equation: for networks with rational propensities, semidefinite programming gives increasingly tight upper and lower bounds on the moments of the stationary distributions, and linear programs built on them give converging upper and lower bounds on the distributions themselves (in total variation, with a computable error), plus a test for uniqueness. Illustrated on Schlogl's bifurcation, a toggle switch, bursty expression and a dimerisation model.
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- status: proven
- detail: Kuntz, Thomas, Stan, Barahona (J. Chem. Phys. 2019). Search summary notes the semidefinite constraints grow combinatorially with the number of species, so only small networks are handled. Missing: certified bounds for tens of species; bounds on transient behaviour with the same guarantee (a related preprint exists, not opened).
- type: certified approximation
- used: examples only
- mark: in source
- source: S3

### R: Finite state projection: truncating the chemical master equation to a finite set of states gives a lower bound on every probability, with a total error at most the probability mass lost, which is computable; expanding the state set until the lost mass is below a tolerance gives a certified solution.
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- status: proven
- detail: Munsky and Khammash 2006 (from memory, not read). Missing: efficient truncation sets for high dimensions and a version that carries the error bound through parameter inference.
- type: certified truncation
- used: used for small gene circuits
- mark: own
- source: prior

### R: Multilevel Monte Carlo for stochastic reaction networks: coupling approximate simulations at several time steps reduces the cost of estimating an expected value to accuracy epsilon from order epsilon^-3 (tau-leaping with plain Monte Carlo) to order epsilon^-2 up to logarithms.
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- status: proven
- detail: Anderson and Higham 2012 (from memory, not read). Missing: guarantees when rates change by orders of magnitude (stiff networks) and for rare events.
- type: sample-cost improvement with proof
- used: used in stochastic simulation software
- mark: own
- source: prior

### R: Product-form stationary distributions: a stochastic mass-action reaction network that is complex balanced has, on each irreducible class of states, a stationary distribution that is a product of independent Poisson distributions; Absolute concentration robustness (a species whose steady-state level does not depend on total amounts) gives a related exact statement.
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- status: proven
- detail: Anderson, Craciun, Kurtz 2010 (from memory; the search for this result returned nothing). Missing: classes beyond complex balance that give exact distributions, and a design rule using this to build a molecular circuit with a known output noise.
- type: exact solution for a class
- used: used for theoretical models
- mark: own
- source: prior

### R: Reaction-diffusion master equations (cells split into compartments, molecules hop between them): convergence to the continuum (Doi) model as the compartment size goes to zero holds for first-order reactions, but for bimolecular reactions in two and three dimensions the naive model loses the reactions as compartments shrink, so the compartment size must stay above a lower limit; corrected rate constants restore convergence.
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- status: partial
- detail: Isaacson 2013 and Hellander and coauthors (from memory, not read). Missing: error bounds for a given mesh that a user can compute.
- type: convergence with a mesh restriction
- used: used in spatial stochastic simulators
- mark: own
- source: prior

### R: Cell tracking: following all cells through time lapse images without divisions is a minimum-cost flow problem (solvable exactly in polynomial time); with divisions it is an integer linear programme. No method gives a calibrated error bar on each link of the resulting lineage, and the complexity of tracking with divisions under natural cost models is not settled in my sources.
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- status: partial
- detail: Min-cost flow tracking from the computer vision literature and integer programming trackers (from memory, not read). Missing: calibrated link confidence, certificate that a returned lineage is optimal under a stated model, approximation guarantees for tracking with divisions.
- type: tractable core with uncertain extension
- used: used in cell-tracking software
- mark: own
- source: prior

### R: Edit distance (the minimum number of insertions, deletions and substitutions to turn one string into another): the classical dynamic programme takes quadratic time; a truly subquadratic exact algorithm would break the Strong Exponential Time Hypothesis (Backurs and Indyk). A constant-factor approximation is possible in truly subquadratic time (n to the 2 - 2/7, Chakraborty and coauthors), later improved to about n^(3/2) (Andoni) and to n^(1+epsilon) for every fixed epsilon (Brakensiek and Rubinstein; Koucky and Saks), per S5's list of further developments; a polylogarithmic-factor approximation in n^(1+epsilon) is older (Andoni, Krauthgamer, Onak).
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- status: proven
- detail: S5 gives all of these as statements; the first approximation factor proved was 1680 and the authors expect (3 + epsilon) to be reachable but have not proved it. Missing: practical constants; exact alignment when the true distance is small is already fast (Landau, Myers, Schmidt: time n plus distance squared).
- type: conditional hardness plus approximation
- used: banded alignment is used in read mapping; the approximation algorithms are not
- mark: in source
- source: S5

### R: Pattern matching on graphs (such as pangenome graphs): a graph cannot be indexed in polynomial time for subquadratic-time exact string matching unless the Strong Exponential Time Hypothesis fails, even for graphs of very restricted shape; heuristic indexes exist.
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- status: proven
- detail: Equi, Grossi, Makinen, Tomescu 2019 (from memory, not read). Missing: tractable graph classes that match real pangenomes (low width of the graph) with a guarantee.
- type: conditional lower bound
- used: it motivates restrictions in pangenome tools
- mark: own
- source: prior

### R: Optimal shotgun assembly: for N exact reads of length L drawn uniformly from a genome of length G, reconstruction of the genome is impossible whatever the coverage if L is below the length of the longest interleaved repeat or triple repeat (plus one), and above that length reconstruction needs only the coverage that covers the genome (the Lander-Waterman bound). A polynomial-time de Bruijn graph algorithm (MultiBridging) is near optimal for a wide range of real repeat statistics, while the optimisation formulations (shortest common superstring, de Bruijn superwalk) are NP-hard.
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- status: partial
- detail: Bresler, Bresler, Tse 2013, S2: necessary and sufficient conditions are the shotgun analogue of Ukkonen's conditions for sequencing by hybridisation. Verified by simulation on GAGE genomes. Missing: noisy reads (a later paper treats noise near-optimally, from a search summary), diploid and mixed samples, and a proof of optimality for all repeat structures (the authors say near-optimal for a wide range, not for all).
- type: feasibility characterisation with matching algorithm
- used: its ideas appear in assemblers; it is used as a benchmark in theory
- mark: in source
- source: S2

### R: Distance-based phylogeny reconstruction: neighbour joining returns the true tree if every estimated pairwise distance is within half of the shortest edge length of the truth (Atteson's radius), and a tree on n leaves can be reconstructed from sequences of length of order log n under standard Markov models when branch lengths are bounded (Erdos, Steel, Szekely, Warnow); maximum parsimony and maximum likelihood tree search are NP-hard.
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- status: proven
- detail: From memory, not read. Missing: matching bounds for lineage-tracing recorders whose edits cannot be undone (a different model from sequence evolution).
- type: reconstruction radius and sample bound
- used: neighbour joining widely used
- mark: own
- source: prior

### R: MinHash sketching: the Jaccard similarity of two sets of k-mers is estimated to relative error epsilon by comparing about 1/epsilon^2 stored hashes, giving a distance between genomes from small sketches.
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- status: proven
- detail: Broder 1997; Mash (Ondov and coauthors 2016), from memory. Missing: error control for the step from Jaccard to evolutionary distance under realistic repeat content.
- type: sketch with error bound
- used: widely used
- mark: own
- source: prior

### R: Haplotype phasing by minimum error correction is NP-hard in general but solvable exactly in time linear in the number of variants and exponential only in the read coverage (fixed-parameter tractable), which is practical at typical coverage.
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- status: proven
- detail: Patterson, Marschall, Schonhuth and coauthors 2015, WhatsHap (from memory, not read). Missing: polyploid and mixed samples with guarantees.
- type: tractability in a parameter
- used: yes
- mark: own
- source: prior

### R: Compressed text indexes: the Burrows-Wheeler transform with the FM-index counts the occurrences of a pattern of length m in a text of length n in time proportional to m, using space close to the compressed size of the text.
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- status: proven
- detail: Ferragina and Manzini 2000 (from memory). Missing: indexes for approximate matching with guaranteed time (known results need space exponential in the number of allowed errors).
- type: data structure with proved bounds
- used: yes, the core of short-read aligners
- mark: own
- source: prior

## Link hints
- Trajectory inference identifiability with V-539: dynamics of cell-state change from one-time snapshots, with assumptions that are stated and checkable (the potential-drift condition).
- Trajectory inference with V-533: a virtual cell predicting never-tested knockouts needs the same identifiability.
- Structural identifiability (SIAN) with V-541 and V-542: genome-scale kinetic models whose parameters are identifiable, mechanisms found from time series.
- Structural identifiability with V-260 and V-534: personalising a heart model, or recovering wiring, only after a test shows the answer is recoverable.
- Interventions-needed theorem with V-534 and V-533: pooled perturbation screens designed to identify wiring.
- Modular response analysis with V-534: wiring recovered with directions from perturbation responses.
- Thomas feedback rules with V-545: gene circuits designed to be bistable or oscillating from their graph.
- Global attractor conjecture with V-034: a compiled set of real molecules that follows the specified reaction network exactly would need stability guarantees.
- CME stationary bounds with V-035 and V-545: molecular classifiers and circuits with stated error bounds (noise as a certified quantity).
- Product-form Poisson stationary distributions with V-035 and V-011: DNA logic with an exactly known output distribution.
- Optimal shotgun assembly with V-551: reading one stored file from a DNA pool using cheap low-accuracy reads depends on the same feasibility theory.
- Edit distance complexity with V-036: decoding for DNA storage with synthesis and sequencing errors.
- Min-cost-flow cell tracking with V-540 and V-543: every cell followed with an error bar on every link.
- Reaction-diffusion master equation mesh limit with V-544: millisecond to second simulation with a proved error bound.

## Impressions
The strongest transferable material is the pair "what can be identified" (trajectory inference theorem, structural identifiability, interventions count) and "what can be certified" (moment bounds for the master equation, finite state projection). Both give an answer that either holds with a stated guarantee or says clearly why not. The sequence-algorithm leaves are mostly conditional lower bounds, which are useful as targets in reverse: where proving something new would be worthless unless the conjecture itself falls. The shotgun assembly leaf is the model case of a result that replaced an ill-posed optimisation by a feasibility characterisation with a matching algorithm; a similar treatment could be tried for single-cell lineage reconstruction.

## Not covered
Gene-expression statistics and normalisation methods; population genetics (coalescent theory, selection scans); protein-protein interaction network analytics; flux balance and metabolic models (in LIFE.synthetic); genome-wide association statistics; spatial transcriptomics methods; machine-learning models of cells (no theorems here).
