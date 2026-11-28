# CHEM.synthesis.reaction-optimisation: Reaction optimisation (value pass)

## Before reading
Reaction optimisation is the search for the settings (catalyst, ligand, solvent, base, temperature, concentration, time) that make one chemical reaction give a high yield or the right selectivity. It is done in every drug and fine-chemical process, usually by an expert who changes one thing at a time, increasingly by robots plus a Bayesian search procedure (a method that models the results so far and picks the next most informative experiment). The held leaf (V-213) already asks for conditions that carry over to new molecules without fresh optimisation. This pass looks at what else is missing inside the design of the search. From memory before reading: (1) searches treat chemistry as a black box and learn nothing that carries over to a new reaction; (2) the optimum found is often fragile (a little water, a different stirring speed, a different lab, and the yield collapses), and "robust" optimisation is rare; (3) yields reported by different labs are not comparable, so data cannot be merged; (4) literature data hold only successes; (5) the search space (which reagents to allow) is drawn by a chemist; (6) multistep routes are optimised step by step, so the whole is not optimal; (7) nobody can say before the experiment whether a reaction will work at all; (8) a search procedure has no guarantee about how many experiments it needs. Stalled or toy-scale programmes recalled: Shields et al. 2021 (Bayesian search beats chemists, tested on a few reactions), the Doyle group's work on general conditions, the Open Reaction Database (little curated data yet), Golem (noise-aware optimisation, few uses).

## Sources
- S1 | https://arxiv.org/html/2502.18966v2 (CurryBO, Kristiadi, Jorner, Strieth-Kalthoff et al., optimisation of general reaction conditions) | read in full: mostly (abstract, introduction, results, discussion; methods only the first problem-formulation paragraphs) | authors say single-substrate optimisation "does not ensure generality" and the plateau in their benchmark shows the conditions found do not transfer; testing generality costs experiments that grow combinatorially; the bandit method of earlier work needs every condition tried once first, so it behaves like random choice for the first 50 experiments; real benchmark suites are "an imperfect proxy" | new leaves: 2
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13098318/fullTextXML (Li et al., staged diversity-constrained machine learning, Angew. Chem. 2026) | read in full: partly (abstract, introduction, conclusion; results by search of headings and a few paragraphs) | authors say high-dimensional condition spaces remain a central challenge; greedy search gets trapped; Bayesian optimisation is faster in a four-dimensional space and the staged method in a five-dimensional one, so no single method wins; 44 experiments out of 11,880 combinations raised a ruthenium C-H functionalisation to 91% yield | new leaves: 1
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11457048/fullTextXML (Chen and Li, review of machine-learning guided reaction condition design, Beilstein J. Org. Chem. 2024) | read in full: yes for the main text (introduction, data sources, global prediction, local optimisation, limitations, outlook) | authors say data are scarce and mostly behind subscriptions; the Reaxys-trained recommender could not be re-tested because others lacked the data; models may only memorise popular conditions (Beker et al., Suzuki coupling); databases record only the highest-yield conditions; Bayesian optimisation "cannot generalize well from past reactions to unseen reaction transformations" and needs initial filtering by chemists; yields from different apparatus carry systematic errors; the best per-step conditions "do not necessarily represent the global optimum" for a multistep route | new leaves: 4
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12081921/fullTextXML (Nat. Commun. 2025, feasibility and robustness of acid-amine coupling by high-throughput experiments and Bayesian deep learning) | read in full: partly (introduction, results summary, discussion, methods on the automation and dataset split) | authors say "no universal oracle" predicts whether a reaction works; first-principles understanding of structure to outcome "remains elusive"; the robustness of reactions to moisture, oxygen, light and operator differences "is still unsolved"; their data set has 11,669 reactions on one reaction type, so one reaction class needed about 156 instrument hours | new leaves: 3
- S5 | web search summary only (WebSearch results listing Golem, a Reaction Chemistry & Engineering closed-loop descriptor study, a Minerva paper) | read in full: no (search summary) | said to claim: noise can make optima fragile and generic descriptors did as well as tailored ones | new leaves: 1 (marked as such)

## Value leaves
### V: Reaction conditions chosen to stay good when the environment varies (traces of water, oxygen, light, heating accuracy, a different operator), with the tolerance known before the process is scaled
- topic: CHEM.synthesis.reaction-optimisation
- wants: process chemists and manufacturers who must reproduce a reaction across sites
- state: works at toy scale
- worth: speculative: S4 says process engineers drop sensitive reactions "whenever possible" because scaling them takes "enormous efforts in process and operational control"
- model: fitted
- obstacles: S4: robustness estimation is "still unsolved" because it needs wide automated exploration and a systematic split of true randomness from missing data; experiments are expensive (one reaction type: 11,669 runs); the optimiser objective (best yield) differs from the wanted one (best worst-case yield), which is a design question; noise-aware optimisers exist (Golem, S5, not read)
- practice: expert judgement and repeat runs; Bayesian deep learning on one reaction class (S4)
- math: robust (worst-case or distributional) Bayesian optimisation with a guarantee on the tolerance region of the returned condition
- mark: in source
- source: S4

### V: A calibrated "will this reaction work at all" prediction before any experiment, with an honest statement of where it cannot say
- topic: CHEM.synthesis.reaction-optimisation
- wants: medicinal chemists and planners of automated syntheses
- state: stalled
- worth: speculative: S4 says it would let chemists "swiftly rule out non-viable reactions" in synthesis design
- model: fitted
- obstacles: S4: no first-principles route; published data lack failures; so mostly data and experiment, with a design question about uncertainty (which uncertainty is the model's ignorance and which is real chemical noise, which S4 separates)
- practice: expert intuition; one-reaction-class models from large automated experiments
- math: calibrated uncertainty (a coverage guarantee, e.g. conformal prediction) for yield or feasibility classes under a distribution shift to new substrates
- mark: in source
- source: S4

### V: Conditions found for one reaction type that give a head start on a different reaction type, so the first experiments are not blind
- topic: CHEM.synthesis.reaction-optimisation
- wants: groups developing new reactions
- state: stalled
- worth: speculative: the total number of experiments per new reaction might fall from dozens to a few
- model: fitted
- obstacles: S3: Bayesian optimisation "cannot generalize well from past reactions to unseen reaction transformations"; data across reaction types are sparse and inconsistent; the held leaf V-213 covers new molecules within one reaction type, and this leaf is the step beyond that; a representation design question (what is shared between reaction types)
- practice: chemists begin from literature conditions of the nearest known reaction
- math: transfer guarantees for surrogate models across tasks with a measurable similarity between reaction mechanisms
- mark: in source
- source: S3

### V: An optimiser for experiments with a stated budget and a stated guarantee: after n runs it returns conditions whose yield is at least x on a given share of the substrates, with known probability
- topic: CHEM.synthesis.reaction-optimisation
- wants: groups with expensive or scarce substrates
- state: works at toy scale
- worth: speculative: S1 benchmarks show current methods only compare empirically, and S1 admits the benchmarks are an imperfect proxy
- model: fitted
- obstacles: no theory ties search efficiency to the strength of condition-substrate interaction (S1 says gains depend on it); mostly a guarantee added to something that works, so weak
- practice: empirical benchmarking on four data sets (S1)
- math: sample-complexity bounds for generality-oriented Bayesian optimisation over curried functions (conditions first, substrates second)
- mark: in source
- source: S1

### V: One principled rule for which search method to use (Bayesian search, staged diversity, bandit) as the number of reaction variables grows, or a method that adapts by itself
- topic: CHEM.synthesis.reaction-optimisation
- wants: people running automated optimisation without an optimisation specialist
- state: works at toy scale
- worth: speculative: S2 shows the best method flips between a four- and a five-dimensional space
- model: fitted
- obstacles: S2 and S1 differ in which method wins; the evidence is a handful of data sets; no theory predicts the crossover; a design question, but weak
- practice: trial of several algorithms; tuning by an expert
- math: a regret bound for mixed categorical and continuous search with batch diversity, with the crossover dimension derived
- mark: in source
- source: S2

### V: Whole-route optimisation: conditions of every step chosen together, including isolation and purification losses, so that the route is best, not just each step
- topic: CHEM.synthesis.reaction-optimisation
- wants: process development teams; builders of automated multistep platforms
- state: works at toy scale
- worth: speculative: S3 notes that interdependencies and the purification losses "could reduce the overall yield" and that best per-step conditions are not the best overall
- model: fitted
- obstacles: S3: still needs chemical insight to check solvent compatibility between steps; purification is outside the model (design question); examples are 2 to 4 steps
- practice: step-by-step tuning, then manual joining (see also the flow topic)
- math: sequential decision methods with a state that includes what is carried to the next step
- mark: in source
- source: S3

### V: A way to merge reaction data from different laboratories by correcting for apparatus differences, so datasets can be pooled
- topic: CHEM.synthesis.reaction-optimisation
- wants: builders of shared reaction data sets
- state: stalled
- worth: speculative: S3 notes yields from different apparatus carry systematic errors and that the largest condition data set could not be re-used by others
- model: fitted
- obstacles: mainly coordination and measurement (reference reactions, standard analytics) rather than design; a model of laboratory effects is the only design part; weak
- practice: each group measures its own; the Open Reaction Database holds mostly literature-extracted patent data (S3)
- math: statistical models of lab effects that make pooled data identifiable (mixed-effects with a small calibration set)
- mark: in source
- source: S3

### V: A search space defined by the machine: from the reaction type and reagent catalogue it builds the list of safe, sensible conditions to try, rather than waiting for a chemist to prune it
- topic: CHEM.synthesis.reaction-optimisation
- wants: self-driving laboratories; groups without senior synthetic chemists
- state: stalled
- worth: speculative: S3 says initial filtering by chemists "is essential" and that safety checks of every solvent and reagent pair are done by hand
- model: fitted
- obstacles: S3: lab budget limits how many conditions can be explored; hazard and compatibility knowledge is not held in a checkable form (design question: a rule set for safe reagent combinations)
- practice: a chemist prunes the grid by experience
- math: a checkable hazard-compatibility relation over reagents, with a soundness statement (flagged combinations include all known dangerous ones)
- mark: in source
- source: S3

### V: Automatic discovery of a reaction's rate law from a few experiments with in-line measurements, then use of that rate law (not blind search) to set conditions, transfer between reactors and scale up
- topic: CHEM.synthesis.reaction-optimisation
- wants: process chemists
- state: works at toy scale
- worth: speculative: a rate law extrapolates where a black-box surrogate does not
- model: designed
- obstacles: needs in-line analytics and identifiable mechanisms; mixed systems (catalysts that change) break the model; I did not find a page that says this directly; a design question (model selection), partly experiment
- practice: kinetics studies by hand for the few reactions that justify the cost
- math: identifiability and model-selection guarantees for reaction networks from noisy time series
- mark: own
- source: prior

### V: Reaction descriptions (features) carrying enough physical information that a good optimisation needs only a handful of experiments
- topic: CHEM.synthesis.reaction-optimisation
- wants: groups running optimisation with few experiments
- state: works at toy scale
- worth: speculative: S3 reports DFT-derived features trained better surrogates than simple encodings in Shields et al., but S5's search summary says tailored descriptors did not beat generic ones in a later study; the two disagree
- model: fitted
- obstacles: conflicting evidence; descriptor design question; read in full: no for the contradicting study. A paper read for the stereochemistry topic (Chem. Sci. 2024, Pidko and Janssen, 3,552 asymmetric hydrogenation experiments) found random numbers as ligand descriptors did as well as quantum-chemistry descriptors for a new substrate, which supports the doubt
- practice: DFT or cheminformatics features plus Bayesian search; one-hot encodings
- math: none seen
- mark: in source
- source: S3

## Impressions
The reaction optimisation field is largely about algorithms already, and many gaps I found are guarantees or data fixes. The distinctly design-flavoured gaps are robustness (an optimum chosen for tolerance, not peak), search-space construction (the machine, not the chemist), and the whole-route objective. S4 changed my expectation: I had assumed feasibility prediction was a modelling problem; it says data of failures and noise separation are the central obstacle, which is experiment cost. A mathematical result looks useful for robust optimisation and for transfer guarantees; it would not help for data scarcity. The held leaf V-213 appears as S1's subject; S1's finding that single-substrate optimisation plateaus supports it.

## Not covered
Multi-objective optimisation and the economic side; enzyme and biocatalytic optimisation; optimisation of electrochemical and photochemical reactions; the Golem and Minerva papers (search summaries only); polymerisation control.
