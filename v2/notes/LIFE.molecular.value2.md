# LIFE.molecular: Molecular and cell biology (value pass)

## Before reading
This subfield builds computational models of the cell's molecules and cells: how genes switch each other on and off, how proteins fold and what shapes they take, simulations of biomolecules atom by atom, measurements of single cells, microscope movies of cells and their tracking, and the networks of metabolism. Money lies mostly downstream: drug discovery (a failed drug candidate costs tens to hundreds of millions of dollars), diagnostics, and cell engineering. The recurrent failure is that these models are fitted to data and break outside the data. Stalled or lab-only capabilities I thought of before searching, by topic. Gene regulation: networks recovered from data that match the real wiring; a virtual cell that predicts the effect of a gene knockout never tested. Protein folding: predicted effect of a mutation on stability; folding pathways and rates; the set of shapes a flexible protein takes. Simulation: force fields that are right for disordered proteins and long enough runs for drug binding. Single-cell analysis: cell-state dynamics recovered from one-time snapshots. Imaging: every cell followed through a whole embryo without error. Metabolism: genome-scale models that predict dynamics, not just steady state.

## Sources
- S1 | Mouhib et al., Molecular Dynamics (book chapter, arXiv 2307.02176 via ar5iv); also summaries of Nature Physics 2010, the 2021 intrinsically disordered protein force-field review and Perez, Morrone and Simmerling 2023 | read in full: the chapter's outlook, timescale and convergence parts read, the rest skimmed; the other three summaries only (the force-field review's full text returned an error) | the chapter says microsecond runs are within reach and millisecond runs exist for a few systems, about 10 to the 12th timesteps are needed to reach the shortest biological timescales, and the challenges it names are accessibility and handling data and validation against experiment; the summaries blame force fields (too hydrophobic, wrong for disordered proteins) | new leaves: 1 (timescale gap)
- S2 | Chen and Mar 2018, Evaluating methods of inferring gene regulatory networks highlights their lack of performance for single cell gene expression data, BMC Bioinformatics (PMC6006753) | read in full: abstract and conclusions read; methods and results skimmed | most of five general and three single-cell methods performed poorly on both experimental and simulated single-cell data; performance improved when the simulated drop-out was removed; different methods return very different networks; the paper is from 2018 and predates later methods | new leaves: 0; leaf 2 supported with an age caveat
- S3 | Wiley et al. PerturBench (arXiv 2408.10609v4, 2025 version) and the Arc Virtual Cell Challenge wrap-up | read in full: PerturBench abstract, introduction, discussion headings and conclusion read; the Arc wrap-up summary only | no single architecture clearly outperforms; simpler architectures are generally competitive and scale well with larger data; models show mode collapse; rank metrics are needed; the paper cites work saying deep models do not yet beat simple linear methods | new leaves: 0; leaf 1 corrected
- S4 | AlphaFold limitation sources (EMBL-EBI guide, Ruff and Pappu, PMC10019719 stability study) | read in full: no (search summaries only) | static structures; disordered regions get low confidence; stability change correlates weakly (about -0.17) | new leaves: 0
- S5 | Gorin, Fang, Chari and Pachter 2022, RNA velocity unraveled, PLoS Computational Biology (PMC9499228) | read in full: abstract and author summary read; the mathematics and simulations not read | the authors say the method "is not yet reliable enough to be actionable", because of many arbitrary hyperparameters and "fundamental incompatibilities" between the biophysics of transcription and the models used; they propose a Markovian framework | new leaves: 0; leaf 7 supported
- S6 | Bragantini et al. 2025, Ultrack, Nature Methods (PMC12615266) | read in full: abstract and the whole Discussion read; methods not read | tracking is hard in crowded tissue where segmentation is ambiguous; Ultrack chooses among candidate segmentations using temporal consistency (integer linear programming) and performs better than or like others on embryo data over long periods; limits: it can fail when segmentation errors are systematic and persist over time, and when cells move far between frames; the authors add a validation scheme using sparse dual-channel labels | new leaves: 1 (uncertainty-aware lineages); leaf 8 corrected
- S7 | Review of high-throughput and genome-scale kinetic modelling, ACS Synthetic Biology 2025 (PMC12362760) | read in full: abstract, the genome-scale and identifiability passages, and the future-directions section read | steady-state genome-scale models lack enzyme kinetics and cannot predict quantitative response; generative machine learning (REKINDLE, RENAISSANCE) now parametrises large and near-genome-scale kinetic models consistent with omics data but relies on a fixed mechanism and network structure; methods that discover the structure are limited to small systems because the number of possible models explodes; algebraic identifiability methods may not scale; there are no accepted benchmarks | new leaves: 1 (structure discovery); leaf 9 corrected

Step 1 of this note was written when pages were blocked. Step 2 read S1 to S3 and S5 to S7 through Europe PMC and ar5iv/arXiv full text. Europe PMC returned errors for PMC8256680, so the disordered-protein force-field review was not read.

## Value leaves
### V: A virtual cell that predicts what a never-tested gene knockout or drug does, and beats simple baselines
- topic: LIFE.molecular.gene-regulation-and-cell-signalling-mode
- wants: drug discovery teams, cell engineers, funders of virtual-cell programmes
- state: stalled
- worth: speculative: replaces large screening campaigns; failed drug candidates cost tens to hundreds of millions of dollars each
- model: fitted
- obstacles: Arc's 2025 challenge reportedly found models not consistently beating naive baselines for unseen perturbations (S3, summary only); PerturBench (read in part) finds no single architecture clearly ahead, simple ones competitive and improving with more data, and mode collapse (predicting a blurred average); a modelling question about what structure the model should have, plus data scale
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
- obstacles: a 2018 benchmark (S2, read in part) found most methods performed poorly on real and simulated single-cell data, and better once the simulated drop-out was removed, so noise handling matters; later methods are not covered by that paper; summaries add that mRNA levels report regulatory activity poorly; identifiability is a mathematical question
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
- obstacles: summaries (S1) say force fields are too hydrophobic and wrong for disordered proteins and that longer runs will not fix that; the one chapter read says microsecond runs are within reach, millisecond for a few systems, and names accessibility, data handling and validation as challenges; force field design is a modelling question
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
- obstacles: S5 (abstract read): RNA velocity is "not yet reliable enough to be actionable" because of arbitrary hyperparameters and "fundamental incompatibilities" between transcription biophysics and the models used; the authors propose a Markovian stochastic framework; a modelling and identifiability question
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
- practice: automatic tracking followed by human correction; Ultrack (S6, discussion read) picks among candidate segmentations by integer linear programming and does well on embryo data over long periods, but may fail when segmentation errors are systematic and persist, or cells move far between frames; its authors propose sparse dual-channel labelling for validation
- math: tracking as a global optimisation with bounded error propagation and a certificate for corrections
- mark: in source
- source: S6

### V: Genome-scale kinetic models of metabolism, with identifiable parameters, that predict dynamic response and not only steady state
- topic: LIFE.molecular.metabolism-and-metabolic-networks
- wants: fermentation firms, drug metabolism teams, personalised nutrition
- state: works at toy scale
- worth: speculative: feeds strain design and process control; no figure read
- model: fitted
- obstacles: S7 (read in part) reports that generative machine learning now parametrises large and near-genome-scale kinetic models consistent with omics data, so the old tractability barrier is easing; what remains is a fixed mechanism assumption, algebraic identifiability methods that may not scale, and missing benchmarks and curated data; identifiability is mathematical, data are experiment
- practice: constraint-based steady-state models and small detailed kinetic models
- math: model forms that stay consistent with thermodynamics while parameters are identifiable and the problem is convex enough to fit
- mark: in source
- source: S7

### V: Kinetic models whose reaction mechanisms are discovered from time-series data together with their parameters, at the scale of a whole network
- topic: LIFE.molecular.metabolism-and-metabolic-networks
- wants: metabolic engineers and systems biologists
- state: works at toy scale
- worth: speculative: removes the need to guess rate laws
- model: fitted
- obstacles: S7 (read in part) says methods that predict the mathematical structure from a library of putative mechanisms are limited to small systems because the number of possible model configurations expands fast; a search and design question
- practice: rate laws chosen by hand from a library, then parametrised
- math: structure search with convex relaxation or pruning that has a proved guarantee of finding the right mechanism class
- mark: in source
- source: S7

### V: Cell lineages from microscope movies with an error bar on every link, so a biologist knows which parts need checking
- topic: LIFE.molecular.cell-imaging-and-tracking
- wants: developmental biologists, organoid screens
- state: works at toy scale
- worth: speculative: cuts the days of correction per embryo noted in S6
- model: fitted
- obstacles: S6 (read in part) says tracking can fail when segmentation errors are systematic and persist and gives no per-link guarantee; the dual-channel ground truth helps validation after the fact; a modelling and optimisation question
- practice: integer linear programming over candidate segmentations; human correction
- math: dual or probabilistic bounds from the optimisation giving a certified confidence for each link
- mark: own
- source: S6

### V: Simulation that reaches millisecond-to-second biological timescales for large complexes with a proved bound on the error of the reduced model
- topic: LIFE.molecular.molecular-simulation-of-biomolecules
- wants: drug discovery, vaccine and enzyme designers
- state: works at toy scale
- worth: speculative: S1 says about 10 to the 12th timesteps are needed to reach the shortest biologically relevant times; millisecond runs exist for only a few systems
- model: fitted
- obstacles: the cost of timesteps is computing; the reduced (coarse-grained) models are fitted, so errors are unbounded; a modelling question
- practice: special hardware, enhanced sampling, coarse-grained models validated against experiment case by case
- math: model-reduction results for molecular dynamics with a bound on the error in rates and populations
- mark: in source
- source: S1

## Impressions
Step 2 reading changed little in direction: the field's own papers confirm RNA velocity is not yet actionable, 2018 gene network inference performed poorly (older evidence), and kinetic modelling is moving toward large models with the structure-discovery gap left open; the perturbation benchmark paper says simple models are competitive, not that all models fail. This subfield is dominated by fitted models, so exact results rarely carry over to the real cell. The mathematical leaves that look decisive are identifiability results (networks, snapshot dynamics, kinetic parameters) and sampling with certified error; they tell you what data can and cannot say. Leaves 1 and 4 have large value but depend on data scale more than on theorems. The single leaf with a designed model is experiment design for identifiability, which is my own guess.

## Not covered
Pages S1 to S3 and S5 to S7 were read in part (see Sources); S4 is a search summary only. Not read: the disordered-protein force-field review, any paper on AlphaFold limitations, the Arc Virtual Cell Challenge write-up, and stability-prediction papers. Not covered: cell signalling pathway models specifically, super-resolution imaging, spatial transcriptomics, whole-cell model integration, and quantum-chemical treatments of biomolecules.
