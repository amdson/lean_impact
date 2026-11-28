# LIFE.molecular: Molecular and cell biology (value pass)

## Before reading
This subfield builds computational models of the cell's molecules and cells: how genes switch each other on and off, how proteins fold and what shapes they take, simulations of biomolecules atom by atom, measurements of single cells, microscope movies of cells and their tracking, and the networks of metabolism. Money lies mostly downstream: drug discovery (a failed drug candidate costs tens to hundreds of millions of dollars), diagnostics, and cell engineering. The recurrent failure is that these models are fitted to data and break outside the data. Stalled or lab-only capabilities I thought of before searching, by topic. Gene regulation: networks recovered from data that match the real wiring; a virtual cell that predicts the effect of a gene knockout never tested. Protein folding: predicted effect of a mutation on stability; folding pathways and rates; the set of shapes a flexible protein takes. Simulation: force fields that are right for disordered proteins and long enough runs for drug binding. Single-cell analysis: cell-state dynamics recovered from one-time snapshots. Imaging: every cell followed through a whole embryo without error. Metabolism: genome-scale models that predict dynamics, not just steady state.

## Sources
- S1 | Molecular dynamics reviews: Nature Physics 2010 (nphys1713), 2021 IDP force field review (pmid 33591749), Perez, Morrone and Simmerling 2023 (search summaries only) | read in full: no | force fields too hydrophobic, overstate secondary structure in disordered proteins, folding timescale too long; the force-field model is a fitted model; sampling is cost; authors say longer runs alone will not fix inaccurate force fields | new leaves: 2
- S2 | Gene regulatory network inference benchmarks (PMC6006753, genome.cshlp.org/content/33/9/1609, 2026 diagnostic study) (search summaries only) | read in full: no | mRNA levels are poor proxies for regulatory activity; deterministic mean models cannot capture a population; dropout and confounders; modelling and identifiability question | new leaves: 2
- S3 | Virtual Cell Challenge 2025 wrap-up (Arc Institute) and PerturBench (arXiv 2408.10609) (search summaries only) | read in full: no | perturbation prediction models do not consistently beat naive baselines, especially for unseen perturbations | new leaves: 1
- S4 | AlphaFold limitation sources (EMBL-EBI guide, Ruff and Pappu, PMC10019719 stability study) (search summaries only) | read in full: no | AlphaFold predicts static structures; disordered regions get low confidence rather than ensembles; stability change correlates weakly (about -0.17) | new leaves: 2
- S5 | RNA velocity and trajectory inference critiques (PMC9499228, PMC9550177, GraphVelo PMC11642879) (search summaries only) | read in full: no | snapshots do not determine direction of change without assumptions on splicing and sampling; stochasticity; scVelo reversed a trajectory in one example | new leaves: 1
- S6 | Ultrack paper (PMC12615266), McDole 2018 mouse embryo tracking (search summaries only) | read in full: no | errors compound over time in dense tissue; imaging of 12 hours needed 3 to 6 days of tracking analysis; imaging scatters in thick tissue | new leaves: 1
- S7 | Genome-scale kinetic modelling reviews (pubmed 26332243, PMC12362760) (search summaries only) | read in full: no | non-linearity, computational tractability, parameter identifiability, estimability, uncertainty, and lack of kinetic data | new leaves: 1

Every page fetch failed (network blocks pmc.ncbi.nlm.nih.gov, arxiv.org and other hosts; WebFetch and curl both tried). No page was read in full; the stopping-factor statements come from search summaries.

## Value leaves
### V: A virtual cell that predicts what a never-tested gene knockout or drug does, and beats simple baselines
- topic: LIFE.molecular.gene-regulation-and-cell-signalling-mode
- wants: drug discovery teams, cell engineers, funders of virtual-cell programmes
- state: stalled
- worth: speculative: replaces large screening campaigns; failed drug candidates cost tens to hundreds of millions of dollars each
- model: fitted
- obstacles: Arc's 2025 challenge found models not consistently beating naive baselines for unseen perturbations (S3); models learn averages, not mechanism; a modelling question about what structure the model should have
- practice: large screens of every perturbation in a cell type
- math: a model class whose parameters are provably identifiable from the perturbations measured, with generalisation guarantees to new ones
- mark: in source
- source: S3

### V: Regulatory network wiring recovered from single-cell data that matches the true wiring, with a statement of what the data cannot tell
- topic: LIFE.molecular.gene-regulation-and-cell-signalling-mode
- wants: biologists and drug developers looking for targets
- state: stalled
- worth: speculative: target discovery; no figure read
- model: fitted
- obstacles: mRNA levels report regulatory activity poorly, mean-level models miss populations, dropout and confounding (S2); identifiability is a mathematical question
- practice: correlation networks with weak benchmark performance; manual follow-up experiments
- math: identifiability conditions for stochastic regulatory models from snapshot data; which perturbations make the network determined
- mark: in source
- source: S2

### V: Experiments chosen by a design rule so that a regulatory model is guaranteed to be pinned down in few measurements
- topic: LIFE.molecular.gene-regulation-and-cell-signalling-mode
- wants: groups running perturbation screens
- state: works at toy scale
- worth: speculative: cuts the number of measurements needed
- model: designed
- obstacles: needs theory of which perturbation sets suffice; a design question
- practice: all-gene screens or intuition
- math: minimal intervention sets that make a network identifiable under stochastic, partly observed dynamics
- mark: own
- source: prior

### V: Prediction of how any mutation changes a protein's stability and shape distribution, accurate enough to replace laboratory measurement
- topic: LIFE.molecular.protein-folding-and-structure
- wants: biologic drug and enzyme developers, genetic-variant interpretation
- state: stalled
- worth: speculative: variant interpretation and protein engineering; no figure read
- model: fitted
- obstacles: structure predictors give static snapshots and the change in confidence score correlates only about -0.17 with measured stability change (S4); stability data are scarce relative to possible mutations; modelling question with data limits
- practice: laboratory stability measurements of each variant; fine-tuned predictors on small data sets
- math: none seen; possibly a physical energy model with proved error bound
- mark: in source
- source: S4

### V: Predicting the set of shapes a flexible or disordered protein takes, and the folding pathway and rate
- topic: LIFE.molecular.protein-folding-and-structure
- wants: drug developers (disordered targets), neurodegeneration researchers
- state: stalled
- worth: speculative: disordered regions are large share of the human proteome and mostly untargeted
- model: fitted
- obstacles: structure predictors yield one structure and low confidence on disordered regions; no source on kinetics found (S4); the learned model is a design choice, data are experiment
- practice: NMR and small-angle X-ray measurements combined with simulation
- math: ensemble-level objectives with proved properties for equilibrium sampling
- mark: in source
- source: S4

### V: Atom-level simulation of drug binding and folding that is accurate enough to trust, with a force field built to a stated error
- topic: LIFE.molecular.molecular-simulation-of-biomolecules
- wants: drug discovery teams, enzyme designers
- state: works at cost
- worth: speculative: predicted binding strength at scale would replace part of the screening cost
- model: fitted
- obstacles: force fields too hydrophobic and wrong for disordered proteins, microsecond folding times beyond routine runs (S1); the authors say longer runs will not fix inaccuracy; force field design is a modelling question
- practice: special hardware and enhanced sampling for a few systems; per-project checks against experiment
- math: sampling methods with certified error for rare events; force field functional forms whose errors can be bounded
- mark: in source
- source: S1

### V: Dynamics of cell-state change recovered from one-time single-cell snapshots, with stated assumptions that are checked
- topic: LIFE.molecular.single-cell-analysis
- wants: developmental and cancer biologists, cell therapy developers (differentiation protocols)
- state: stalled
- worth: speculative: reprogramming protocols; no figure read
- model: fitted
- obstacles: snapshots do not determine direction; RNA velocity rests on splicing kinetics and sampling assumptions and reversed a trajectory in one test (S5); an identifiability question
- practice: time-course experiments and lineage barcodes
- math: theorems on when snapshot distributions determine dynamics (optimal transport and stochastic process identifiability)
- mark: in source
- source: S5

### V: Every cell followed through a whole embryo or tissue for days with no tracking errors, replacing days of manual correction
- topic: LIFE.molecular.cell-imaging-and-tracking
- wants: developmental biologists, drug testing in organoids
- state: works at cost
- worth: speculative: lineage maps of whole organisms; one mouse study needed 12 hours of imaging and 3 to 6 days of analysis (S6)
- model: fitted
- obstacles: errors compound over time in dense, dividing tissue; scattering in thick tissue is physics (S6); linking algorithms are a design question
- practice: automatic tracking followed by human correction (Ultrack roughly halves correction time per its authors)
- math: tracking as a global optimisation with bounded error propagation and a certificate for corrections
- mark: in source
- source: S6

### V: Genome-scale kinetic models of metabolism, with identifiable parameters, that predict dynamic response and not only steady state
- topic: LIFE.molecular.metabolism-and-metabolic-networks
- wants: fermentation firms, drug metabolism teams, personalised nutrition
- state: stalled
- worth: speculative: feeds strain design and process control; no figure read
- model: fitted
- obstacles: non-linearity, tractability, parameter identifiability, estimability, uncertainty, lack of kinetic data (S7); identifiability and tractability are mathematical, data are experiment
- practice: constraint-based steady-state models and small detailed kinetic models
- math: model forms that stay consistent with thermodynamics while parameters are identifiable and the problem is convex enough to fit
- mark: in source
- source: S7

## Impressions
This subfield is dominated by fitted models, so exact results rarely carry over to the real cell. The mathematical leaves that look decisive are identifiability results (networks, snapshot dynamics, kinetic parameters) and sampling with certified error; they tell you what data can and cannot say. Leaves 1 and 4 have large value but depend on data scale more than on theorems. The single leaf with a designed model is experiment design for identifiability, which is my own guess.

## Not covered
No page read in full; eight searches, summaries only. Not covered: cell signalling pathway models specifically, super-resolution imaging, spatial transcriptomics, whole-cell model integration, and quantum-chemical treatments of biomolecules.
