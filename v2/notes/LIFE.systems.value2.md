# LIFE.systems: Quantitative and systems biology (value pass)

## Before reading
This subfield builds mathematical and computer models of how a living cell works as a system: which genes switch which other genes on and off (regulatory networks), how the chemical reactions inside one cell play out when only a handful of molecules are present so that chance matters (stochastic simulation), and the software pipelines that turn raw measurements into biological conclusions. The money and welfare lie in drug target discovery (a wrong network wastes years of laboratory work), in the dream of a computer model of a whole cell that could replace many experiments, and in genomic analysis that has to give the same answer when repeated before it is used in medicine. Capabilities I could think of before reading, topic by topic. Network inference: recovering the directed wiring of a gene network from expression data (stalled, with benchmark papers repeatedly finding results near random); knowing which experiments are enough to pin a network down; ordering cells in time from one-time snapshots. Stochastic simulation: a whole human-cell simulation with chance included (toy scale only); hybrid methods that treat abundant molecules as smooth and rare ones as discrete, with a proven error; fast simulation of reactions that run on wildly different time scales; simulation in space that agrees with the particle picture. Pipelines: aligners and variant callers whose answers do not change when input order changes; pipelines where each step's uncertainty is carried forward.

## Sources
- S1 | https://arxiv.org/html/1911.04046 (Saint-Antoine and Singh 2019, Network Inference in Systems Biology) | read in full: abstract, the algorithm-classes section, the whole "Computational Challenges" section (combining algorithms, multiple data sources, pseudo-temporal ordering) and the conclusion; the cancer application section skimmed | the authors say inference "remains an unsolved problem and even the most sophisticated inference algorithms are far from perfect"; no best class of algorithm; Bayesian methods are expensive and cannot see feedback loops in their simple form; time ordering of snapshots rests on the assumption that cell changes are smooth, which is criticised. Mostly a design and mathematics question, with missing data as a second cause | new leaves: 3
- S2 | https://arxiv.org/pdf/2307.08463 (Uzun 2023, Approaches for benchmarking single-cell gene regulatory network inference methods) | read in full: abstract, introduction, the ground-truth section, the metrics section, the software-quality criteria and the conclusion | independent benchmarks report "unsatisfactory levels of success and reproducibility" compared with the original method papers; ground truth needs a gain-and-loss-of-function experiment for every regulator, so it exists only for simple organisms such as E. coli and yeast. That is an experiment-cost obstacle that sits beside the design obstacle | new leaves: 1
- S3 | https://arxiv.org/pdf/2005.05295 (Goldberg, Jefferson, Sekar and Karr 2020, Exact parallelization of the stochastic simulation algorithm) | read in full: abstract, introduction, the conclusions; the algorithm sections skimmed, the evaluation plan not read | existing serial exact simulation is "prohibitively slow" for networks of millions of species and reactions, and existing parallel versions synchronise only now and then and so "sacrifice accuracy". The authors propose an exact parallel version but present it as a plan to implement and evaluate, not a finished tool. Design and algorithm | new leaves: 2
- S4 | https://ar5iv.labs.arxiv.org/html/1608.06582 (Schnoerr, Sanguinetti and Grima 2017, Approximation and inference methods for stochastic biochemical kinetics) | read in full: abstract, structure, the whole hybrid-methods section (4.6.4) and the conclusions; the system-size and moment-closure sections not read in detail | hybrid methods "are heuristic" so performance and convergence are hard to assess, with error bounds known only for some; choosing which molecules to treat as discrete is "a key challenge"; the spatial particle model is "computationally extremely expensive", and the usual spatial grid model (reaction-diffusion master equation) in two or more dimensions does not converge to the particle model it is supposed to approximate. Mathematics and design | new leaves: 3
- S5 | https://arxiv.org/pdf/2308.09558v1.pdf (genomic reproducibility review, 2023) | read in full: introduction, the section on alignment tools and variant callers, and the conclusion; the sections on sequencing technologies and visualisation skimmed | alignment tools can give different answers on the same reads: some choose a random position for reads that match several places, and in two common aligners the choice depends on the order of reads in the file; three structural variant callers gave 3.5 to 25 percent different variant sets on randomly shuffled input. Design of the algorithms, not physics | new leaves: 2
- S6 | search summaries only (DREAM5 network inference comparison; arXiv 2605.04930 on when network inference breaks; Chen and Mar 2018 BMC Bioinformatics; a CEUR workshop paper on heuristic steps in workflows; Genome Biology 2022 on software quality) | read in full: no (search summary) | in real data the dependence between interacting genes "barely exceeded background"; simple correlation matched or beat many inference methods; imputation often hurt | new leaves: 0

## Value leaves
### V: Reading off a cell's regulatory wiring (which gene directly switches which) from experiments, together with a guarantee of which experiments are sufficient to determine it
- topic: LIFE.systems.biological-network-inference
- wants: drug developers and cell biologists who today spend years validating a wiring diagram that turns out wrong; cell-reprogramming and cancer groups
- state: stalled
- worth: speculative: a trustworthy directed map of gene regulation for human cell types would steer most target discovery, and the pharmaceutical industry spends hundreds of billions of dollars a year on research that is partly aimed by such guesses
- model: fitted
- obstacles: methods score near random on real data and simple correlation matches them (S1, S2, S6; design and statistics question, because the models are not told what perturbation data could ever separate cause from correlation); gold-standard networks exist only for bacteria and yeast (S2; experiment cost); snapshots cannot show feedback loops or self-regulation (S1; data, but also a design question about which experiments to run). Authors: Saint-Antoine and Singh call it unsolved; Uzun reports unsatisfactory independent benchmark results
- practice: researchers choose a method by trial, combine several methods, then validate a few edges by gene knockout; the combination step "needs more research" for the best recipe (S1)
- math: an identifiability theorem for a stated model class (for example sparse nonlinear regulation with noise) saying which set of knockouts or other perturbations is enough for the wiring to be uniquely recoverable, with a recovery algorithm that comes with a sample count
- mark: in source
- source: S1

### V: Ordering cells in time and recovering how they change from one-time snapshots, with a stated condition under which the answer is right
- topic: LIFE.systems.biological-network-inference
- wants: developmental biology, stem cell and cancer-progression research; anyone building networks that need time series but only have snapshots
- state: stalled
- worth: speculative: reliable cell trajectories from cheap single-time measurements would remove the need for costly time-lapse and lineage-tracing experiments across much of developmental and cancer biology
- model: fitted
- obstacles: methods assume cell-state changes are smooth and continuous, which is criticised, and they work mostly for differentiation, not for cells that flip between transient states (S1; a design and modelling question). The RNA velocity method is described elsewhere in the project (LIFE.molecular) as "not yet reliable enough to be actionable"
- practice: authors compare several ordering methods by eye and check against marker genes; for networks they test how much the order changes the result (S1)
- math: a statement of what can and cannot be recovered about a drift-and-noise process from independent snapshots (known results say very little can be recovered without extra assumptions or barcodes), plus an algorithm that is correct under named, checkable assumptions
- mark: in source
- source: S1

### V: A benchmark for network inference whose ground truth is built by design, so that a method's score tells you how it will do on a real cell
- topic: LIFE.systems.biological-network-inference
- wants: method developers and the funders who choose among them
- state: stalled
- worth: speculative: without an honest yardstick the field cannot tell progress from noise, so every other leaf in this topic is held back by it
- model: designed
- obstacles: real ground truth costs a perturbation experiment for every regulator (S2; experiment cost); synthetic data from simulators is used instead but in real data the interacting gene pairs "barely exceed the background" unlike synthetic data (S6, search summary; a design question: nobody has a simulator whose statistics are certified to match real cells). Authors: Uzun says independent studies "report unsatisfactory levels" against inflated method papers
- practice: simulated networks, protein interaction databases and regulatory databases are used as stand-ins, each with known flaws (S2)
- math: a generative model of expression with provable properties (such as a fixed degree of nonlinearity, noise and dropout) that is verified to reproduce a list of statistics of real data, so that failure on it is informative
- mark: own
- source: S2

### V: A simulation of an entire human cell with chance included, finishing a cell cycle in hours, not months
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- wants: pharmaceutical groups, synthetic biologists and cell modellers who now run whole-cell models only for tiny bacteria
- state: works at toy scale
- worth: speculative: a model that predicts the effect of a drug or a gene edit on a whole cell would cut experimental cost across drug development; the authors state the potential as helping "physicians treat disease and engineers design biological machines"
- model: designed
- obstacles: networks of tens of thousands to millions of species and reactions; exact serial simulation is "prohibitively slow" and existing parallel versions give up accuracy (S3; algorithm design, not physics). The authors present their exact parallel method as a plan, so I did not see a result that runs a human cell
- practice: whole-cell models are built for small bacteria, and large models are run with approximations or deterministic rate equations that lose the effect of small counts
- math: an exact parallel simulation, correct to the same distribution as the serial algorithm, with a bound on wasted work (cancelled and rolled-back reactions) as a function of how weakly the cell's compartments are coupled
- mark: in source
- source: S3

### V: A parallel exact simulator whose speed-up is known in advance from the structure of the reaction network
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- wants: anyone running large biochemical simulations on a computing cluster; the whole-cell groups above
- state: works at toy scale
- worth: speculative: tool of the previous leaf; useful on its own for large signalling and metabolic models
- model: designed
- obstacles: the exact scheme in S3 depends on optimistic parallel event simulation, where work is thrown away when a guess about shared molecule counts proves wrong; how often depends on the network and has not been shown in general (S3; algorithm analysis, a design question). Authors say a plan for implementing and optimising is still ahead
- practice: users partition networks by hand and accept loss of accuracy at the borders
- math: a theorem on the rollback rate or the available parallelism for networks decomposed into weakly coupled compartments, and an algorithm for choosing the partition
- mark: in source
- source: S3

### V: Mixed discrete and smooth ("hybrid") simulation of cell chemistry that chooses automatically which molecules to treat as discrete and carries an error bound for the choice
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- wants: systems biologists simulating gene circuits where some molecules number in the single digits and others in the thousands
- state: works at cost
- worth: speculative: sets the cost of every simulation of a living cell; the review notes hybrid methods are often orders of magnitude cheaper than exact simulation
- model: designed
- obstacles: the review says many hybrid methods "are heuristic", so their performance and convergence to the exact answer are hard to assess; error bounds exist for some (S4; mathematics question). Choosing the split is "a key challenge" because a molecule can move between low and high count during one run (S4; design question)
- practice: modellers choose the split by hand, run an exact simulation on a small case and compare
- math: an adaptive splitting rule with an a-priori error bound in a stated distance between the true and the simulated distribution, valid when species counts cross the threshold
- mark: in source
- source: S4

### V: Chance-aware simulation of chemical systems whose reactions run on time scales many orders of magnitude apart, with controlled accuracy and no hand tuning
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- wants: anyone modelling cell chemistry with fast binding and slow gene expression in the same model
- state: works at cost
- worth: speculative: affects the runtime of nearly all stochastic cell models
- model: designed
- obstacles: exact simulation spends most of its steps on the fast reactions and makes little progress (search summary only for this statement, S6 type; the review S4 treats time-scale separation methods but I did not read that section). Method design question; the existing approximate schemes need tuning
- practice: tau-leaping and time-scale-separation shortcuts exist; each needs the user to set a step size or declare which reactions are fast
- math: an integrator with a guaranteed error in distribution that picks its own step and reduced model, with cost independent of the stiffness ratio
- mark: own
- source: prior

### V: Spatial simulation of molecules in a cell that is cheap and provably agrees with the particle model it approximates
- topic: LIFE.systems.stochastic-simulation-of-cellular-proces
- wants: cell biologists studying signalling at membranes, in the nucleus, or in crowded spaces where the well-mixed assumption fails
- state: works at toy scale
- worth: speculative: much of cell signalling is spatial, and today there is no cheap trustworthy tool for it
- model: designed
- obstacles: following each particle is "computationally extremely expensive"; the standard grid shortcut does not converge to the particle model in two or more dimensions because reactions between two molecules vanish as the grid is refined (S4; mathematics and design). Few methods exist for approximating or fitting spatial models (S4)
- practice: particle simulation for small regions, a grid model with its flaw accepted for larger ones, tuned to match
- math: a grid or coarse-graining scheme with a reaction rule rescaled by grid size, with a proved convergence statement and error rate to the particle model
- mark: in source
- source: S4

### V: A reproducible read aligner and structural variant caller, whose output does not change when the order of the input, the number of processors, or the random seed changes
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- wants: clinical genomics laboratories, regulators validating genome tests, anyone comparing results between laboratories
- state: stalled
- worth: speculative: genome sequencing in clinics is a large market (tens of billions of dollars a year) and a test whose answer depends on read order cannot be validated cleanly
- model: designed
- obstacles: some aligners choose a random place for reads that map to several locations, and in two common tools the choice depends on read order, so shuffling the input changes the result (S5); variant callers gave 3.5 to 25 percent different sets on shuffled data (S5). Fixing the random seed restores repeatability but not independence from order. Design question, with no physics involved
- practice: users fix the seed and the file order, then report tool versions; one cited study found that only 7 of 50 papers reported both the settings and the version for the BWA aligner (search summary only)
- math: a definition of the aligner's output as a function of the set of reads (not the sequence), for example a posterior probability over placements for each read, with a proof that it does not depend on order, plus guaranteed agreement between runs up to a stated tolerance
- mark: in source
- source: S5

### V: A genomics pipeline in which every heuristic step reports an uncertainty that the next step uses, so that the final answer comes with a trustworthy confidence
- topic: LIFE.systems.bioinformatics-algorithms-and-pipelines
- wants: laboratories running multi-step analyses; regulators; any group whose pipeline gives different answers from different tool chains
- state: stalled
- worth: speculative: reduces false findings and repeated work in genomics and any similar multi-step data analysis
- model: designed
- obstacles: many steps are heuristic and there is no known correct output, so different tool chains give different results on the same data (S6, search summary of a workshop paper; S5 confirms the different-results claim for alignment and calling). Design and mathematics question: no composition theory for uncertain steps
- practice: users run two or three pipelines and compare; replicates and synthetic spike-in data are used to estimate variation (S5)
- math: an uncertainty calculus for pipeline composition, with a bound on how an error in one stage propagates through the next stage
- mark: own
- source: S5

## Impressions
- The strongest pattern in this subfield is the gap between what network inference methods claim and what independent comparisons find, and the authors blame the missing ground truth and the missing theory of what data could in principle settle the answer. A result on which perturbations suffice (identifiability) is where mathematics could be decisive; a better algorithm alone is not.
- Whole-cell simulation is limited by algorithm design, and the one exact scalable method I read is a plan, not a result.
- The reproducibility finding was a surprise: I had assumed the aligner results are mostly deterministic given a seed. The page says the choice among equal-looking positions can depend on read order, which a seed does not fix.
- Where mathematics would not help: the cost of ground-truth experiments (S2).

## Not covered
Metabolic network modelling (flux balance analysis) and parameter identifiability of signalling models; protein interaction networks; the Georgouli review of whole-cell models (Frontiers, blocked); single-cell analysis tools beyond network inference.
