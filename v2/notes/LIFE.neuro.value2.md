# LIFE.neuro: Neuroscience (value pass)

## Before reading
This subfield builds the instruments and software that read from, map, simulate and talk to brains: electrodes that record the electrical spikes of thousands of nerve cells (and the software that decides which spike came from which cell, called spike sorting), scanners and the statistics that turn them into maps of brain activity, electron-microscope pipelines that trace every cell and connection in a piece of brain (connectomics), mathematical models of nerve cells and circuits, brain-computer interfaces (a decoder that turns brain signals into a cursor, speech or movement for a paralysed person), and chips that compute with spikes (neuromorphic computing). Money and welfare lie in restoring communication and movement to people with paralysis, in understanding brain disease, and in energy-saving computing. From memory, the capabilities that do not yet work are: spike sorting with no human checking and a known error; a connectome of a mammalian brain at affordable cost; predicting a circuit's activity from its wiring; a decoder that keeps working for years without retraining and carries over to a new person; imagined-speech decoding; brain-scan analysis whose conclusions do not depend on which software the analyst picked; and a standard way to program spiking chips. I did not know which of these the field blames on design, which is what the reading was for.

## Sources
- S1 | https://arxiv.org/pdf/2510.15745 (Zanichelli et al. 2025, State of Brain Emulation Report 2025) | read in full: preface, the whole executive summary, the connectomics overview and its data-volume and proofreading passages, the human-scale simulation passage; the organism chapters (worm, zebrafish, fly, mouse, human) and method chapters not read (the text is about 370 000 characters) | the authors say proofreading "remains an important bottleneck, particularly for mammalian neurons"; models "remain severely data-constrained"; "passive neural recordings alone are often insufficient to uniquely specify model parameters, and the ability to infer function directly from structure remains an unsolved challenge"; the field "lacks standardized evaluation criteria"; mammal-scale simulation is limited by memory and interconnect bandwidth, "not raw processing power". Mixed: data and instruments mostly, with some design and identifiability questions | new leaves: 4
- S2 | https://arxiv.org/pdf/2511.05542 (Brown, Kirjner, Vivekananthan and Boyden 2025, ConnectomeBench) | read in full: abstract, introduction, conclusion; the results tables skimmed, the methods not read | the first complete fly connectome took an estimated 33 human years of manual proofreading; current multimodal language models reach 75 to 85 percent on deciding whether to join two fragments (50 percent by chance) and "generally struggle" at finding wrongly merged cells; best models lag experts. Design/learning question | new leaves: 1
- S3 | https://arxiv.org/pdf/1809.01051 (Hennig, Hurwitz and Sorbaro 2018, Scaling spike detection and sorting for next generation electrophysiology) | read in full: abstract, introduction, the whole "Challenges for large-scale spike sorting" section, the evaluation and ground-truth section and the outlook; the descriptions of the individual pipelines skimmed | traditional methods "struggle when faced with large-scale, dense arrays"; one spike is seen on many channels so removing duplicates is hard when neurons fire together; 4 096 channels give over 8 GB per minute so manual curation is impossible; only three dense-array data sets with true answers exist; errors rise strongly for small spikes; manual curation is "often still required". Algorithm design, with ground-truth data scarcity as a second cause | new leaves: 3
- S4 | https://arxiv.org/pdf/2603.12279 (2026 review of intracranial speech brain-computer interfaces) | read in full: abstract, the introduction's list of bottlenecks, the Future Directions section and the Conclusion; the sections on hardware, speech synthesis metrics and ethics skimmed or not read | five bottlenecks: decoders are subject-specific and do not carry over to other electrode layouts; long-term stability, with arrays "often requiring frequent recalibration"; inconsistent evaluation measures; limited expression of tone and emotion; imagined speech has "no directly observable acoustic ground truth". Mixed: design of adaptive decoders, plus signal and data limits | new leaves: 3
- S5 | https://ar5iv.labs.arxiv.org/html/2202.08897 (2022 review, Implementing spiking neural networks on neuromorphic architectures) | read in full: the abstract, the section on mapping and compiling networks to hardware (including the discussion of spike-timing distortion and memory-cell wear), the Outlook; the sections on individual chips skimmed | latency on shared wiring can delay some spikes more than others, "which lead to a significantly lower accuracy on the hardware"; memory cells can change state when read; "it is unclear how such scientific computations can be efficiently mapped to event-driven operations"; portability of software to large systems is unknown. Design/software question, with device physics as a second cause | new leaves: 2
- S6 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC3468892/fullTextXML (Carp 2012, On the plurality of (methodological) worlds, fMRI analytic flexibility) | read in full: abstract, the whole Discussion and Conclusion; the methods and the pipeline-by-pipeline results skimmed | one experiment run through 6 912 analysis pipelines gave activation maps in which significance varied by over 8 Z-units, peaks sat in 83 of 128 brain regions for one contrast, and the share of active voxels ranged from 0 to 26.3 percent; nearly every voxel was significant under some pipeline and none under all. The author recommends fixing a pipeline in advance. This is a 2012 paper; later many-team studies (search summary only) found the same | new leaves: 1
- S7 | search summaries only (drift and instability in chronic intracortical recordings; stabilisation of decoders by neural manifolds, Degenhart 2020; many-team neuroimaging study; ConnectomeBench2; PATHFINDER) | read in full: no (search summary) | drift from waveform change, tissue response and electrode micro-movement; a manifold-based stabiliser kept a fixed decoder working over days in recorded data | new leaves: 0 (used to support leaves)

## Value leaves
### V: Spike sorting for probes with thousands of channels that runs with no human checking and reports its own error for every nerve cell it finds
- topic: LIFE.neuro.neural-recording-and-spike-sorting
- wants: neuroscience laboratories using Neuropixels-class probes; brain-computer interface developers; drug-effect studies using electrodes
- state: works at cost
- worth: speculative: recordings of thousands of cells are already routine; sorting errors "can severely bias subsequent analysis" of cell populations (S3), so every downstream circuit result depends on it
- model: designed
- obstacles: traditional algorithms were made for a few well-separated channels and "struggle" on dense arrays; one spike appears on many channels and duplicate removal fails when neighbouring neurons fire together; manual curation is impossible at 8 GB a minute (S3; algorithm design). Truth data exist for only three dense-array recordings (S3; experiment)
- practice: six free pipelines are used with manual curation; units with small spikes are thrown out because errors rise strongly below about 50 microvolts (the page prints "mV") (S3)
- math: a guarantee of sorting error as a function of signal-to-noise ratio and spatial overlap of neurons, with a detection method that is optimal for overlapping spikes
- mark: in source
- source: S3

### V: Spike sorting that keeps working when the probe moves in the tissue during a recording
- topic: LIFE.neuro.neural-recording-and-spike-sorting
- wants: long recordings in moving animals, including human clinical recordings and brain-computer interfaces
- state: works at cost
- worth: speculative: movement of the probe is the dominant error source in search summaries of recent sorting studies, and limits recording length
- model: designed
- obstacles: search summaries (S7) say drift correction has mostly been judged by eye, rigorous tests need the true motion, and interpolation inside template matching causes sorting failures; I did not read the original papers. Design plus lack of ground truth
- practice: motion estimation then interpolation, checked on simulated data
- math: a template-matching rule that is provably invariant to rigid motion of the probe, or a bound on error given the motion estimate error
- mark: in source
- source: S7

### V: A certified simulator of electrode recordings that stands in for ground truth, so that a spike sorter's score on it predicts its score on real recordings
- topic: LIFE.neuro.neural-recording-and-spike-sorting
- wants: spike-sorter developers and funders; clinical groups needing validated tools
- state: works at toy scale
- worth: speculative: unlocks tuning and validation of all automated sorters, as the authors note that machine-learned sorters are held back by lack of ground truth
- model: fitted
- obstacles: true labels need an electrode placed against one cell and exist for three data sets, from conditions that "may not generalize" (S3; experiment cost). Synthetic data exist but nobody has shown they match real recordings in the properties that matter (own judgement)
- practice: simulated and juxtacellular ground truth used together
- math: none seen
- mark: in source
- source: S3

### V: A mammalian connectome (a map of every cell and synapse in a mouse brain) at a cost near that of imaging it
- topic: LIFE.neuro.connectomics
- wants: neuroscience and brain disease research; whole-brain simulation efforts; brain-inspired computing
- state: works at toy scale
- worth: search summaries (S7) cite estimates that proofreading a mouse brain by current techniques could cost around a billion dollars or more, and over 90 percent of a project budget; the fly connectome took 33 human years of proofreading (S2). S1 reports cost per reconstructed neuron falling from about 16 500 dollars (worm) to about 100 dollars (larval zebrafish)
- model: designed
- obstacles: S1 says proofreading "remains an important bottleneck" for large mammalian neurons and that exabyte-scale data adds cost (mostly engineering and cost); S2: automated tools still fail on merge errors (design and learning question). S1 also notes the latest methods reduce key errors by an order of magnitude and bring proofreading near imaging cost for cubic-millimetre volumes, so this is improving by engineering, not stalled
- practice: AI segmentation then human fixing; expansion microscopy with molecular barcodes to match cut fragments is at proof of concept (S1)
- math: an error model that links segmentation mistakes in thin axons to errors in the final wiring, plus a method that proposes the cheapest set of human checks for a target accuracy
- mark: in source
- source: S1

### V: Automatic detection of wrongly merged neurons in a segmentation, matching expert accuracy
- topic: LIFE.neuro.connectomics
- wants: connectomics projects
- state: works at toy scale
- worth: speculative: merge errors are the part of proofreading that automation handles worst, so this is the missing piece of the previous leaf
- model: designed
- obstacles: general-purpose multimodal language models are better than chance on joining fragments (75 to 85 percent against 50) but "generally struggle" with merges; best models lag experts (S2; design of the learning method). A search summary reports a specialised vision model reaching human-level on both tasks in a newer benchmark, not verified (S7)
- practice: human proofreaders and special classifiers
- math: none seen
- mark: in source
- source: S2

### V: A connectome with a stated error rate for each connection, derived from the segmentation process, not from sampling and hand checks
- topic: LIFE.neuro.connectomics
- wants: modellers who use the wiring diagram as input; clinical connectomics
- state: works at toy scale
- worth: speculative: models built on a wiring map need to know which connections to trust
- model: fitted
- obstacles: I found no source naming this; the sources describe error rates by sampling (S1, S2). Own idea
- practice: proofread a sample, extrapolate
- math: probabilistic reconstruction (a distribution over wiring diagrams) with propagation of errors to network statistics
- mark: own
- source: prior

### V: Predicting a circuit's activity from its wiring and a sparse set of recordings
- topic: LIFE.neuro.computational-models-of-neurons-and-circ
- wants: neuroscience; whole-brain emulation; drug discovery for circuit diseases
- state: works at toy scale
- worth: speculative: connectomes of ever larger brains are becoming feasible while recording coverage "will remain limited for the foreseeable future" (S1), so inferring function from structure is the route to using them
- model: fitted
- obstacles: "the ability to infer function directly from structure remains an unsolved challenge"; data sets that align structure and function in the same animal are "exceptionally rare"; molecular detail (receptor types, neuromodulators) is missing from wiring maps (S1; mostly data and experiment, with a mathematical question of what is determined)
- practice: connectome-constrained models for worm and fly reproduce some behaviours; fitting uses automatic differentiation (S1)
- math: a statement of which circuit parameters are determined by wiring plus given recordings, and an inference method with an error bound
- mark: in source
- source: S1

### V: A design of perturbation experiments that provably determines a circuit model's parameters, where passive recordings cannot
- topic: LIFE.neuro.computational-models-of-neurons-and-circ
- wants: circuit-modelling labs, optogenetics groups
- state: stalled
- worth: speculative: S1 says passive recordings are "often insufficient to uniquely specify model parameters" and calls for causal data from targeted perturbations; a design theorem would tell labs which stimulations to run
- model: fitted
- obstacles: the report names data constraints; I did not find a source that frames it as a design-of-experiment problem (that framing is my own)
- practice: stimulate neurons one by one in the worm; propose to map input-output relations for every neuron (S1)
- math: identifiability results for spiking or rate network models under a given stimulation protocol, with the number of stimulations needed
- mark: own
- source: S1

### V: A simulation of a mammalian brain with correct biophysics at near real-time speed
- topic: LIFE.neuro.computational-models-of-neurons-and-circ
- wants: brain disease research; drug development; neuroscience
- state: works at toy scale
- worth: speculative: no number given in the source
- model: designed
- obstacles: S1 says hardware limits are now memory capacity and interconnect bandwidth, "not raw processing power"; one human-scale feasibility run on a cluster of over 14 000 GPUs ran 65 to 118.8 times slower than real time with simplified neurons, using a partitioning algorithm to cut communication. Largely engineering and hardware; a design question only in the partitioning
- practice: simplified neuron models on GPU clusters
- math: a partitioning of the connectome that provably minimises traffic, and a coarse-graining of neurons with an error bound
- mark: in source
- source: S1

### V: A brain-computer interface decoder that keeps working for months or years with no retraining sessions
- topic: LIFE.neuro.brain-computer-interfaces
- wants: people with paralysis or loss of speech; manufacturers of implants
- state: works at cost
- worth: speculative: the daily setup and recalibration burden is the barrier to home use; the review says "recalibration burden and setup dependence remain important barriers" (S4)
- model: fitted
- obstacles: arrays "often requiring frequent recalibration" (S4). Causes in search summaries (S7): spike waveforms change, tissue reacts to the implant, electrodes move, and the user's own strategy changes; part is physics and biology of the implant, part is decoder design. A published stabiliser that keeps the decoder fixed and aligns new data to old worked in recorded data (S7, not verified by me), so the design side is partly addressed
- practice: daily recalibration, or self-training from language-model-corrected output (S7)
- math: a stabilisation method with a proved bound on decoder error under drift in a given class (rotations and shifts within a low-dimensional neural subspace)
- mark: in source
- source: S4

### V: A decoder trained on other people that works for a new person and a new electrode layout without personal calibration
- topic: LIFE.neuro.brain-computer-interfaces
- wants: speech and movement BCI developers; clinics
- state: works at toy scale
- worth: speculative: removes weeks of per-patient training data collection
- model: fitted
- obstacles: "many decoders remain subject-specific, do not transfer across electrode layouts" (S4; design question: models that assume a layout), partly because data sets are small and mostly English, and implant placement differs (data)
- practice: transformer models over variable electrode positions, adaptation with a little personal data (S4)
- math: none seen
- mark: in source
- source: S4

### V: Reliable decoding of imagined (not attempted) speech
- topic: LIFE.neuro.brain-computer-interfaces
- wants: people unable to attempt speech movements
- state: works at toy scale
- worth: speculative: extends BCI to the most severely affected
- model: fitted
- obstacles: signals are "less discriminable and less time-locked" and have "no directly observable acoustic ground truth" (S4). This is a signal and experiment obstacle, not clearly a design one; weak leaf
- practice: attempted or mimed speech decoding works for large vocabularies in implanted people
- math: none seen
- mark: in source
- source: S4

### V: A compiler that maps a spiking network onto neuromorphic hardware so that the mapped network is provably as accurate as the original
- topic: LIFE.neuro.neuromorphic-computing
- wants: makers of low-power sensing and edge-computing chips; anyone running spiking models
- state: works at toy scale
- worth: speculative: neuromorphic chips offer low power, but software that carries accuracy to hardware is the stated gap
- model: designed
- obstacles: delays on shared wiring reorder spikes and distort the intervals between them, "significantly lower accuracy on the hardware" than in the simulator; memory cells can change when read; the authors say programming such systems is still hard (S5; design and software question, with device wear a physical second cause)
- practice: partition the network, place clusters with heuristic search, and test on hardware
- math: a bound on output error as a function of spike delay jitter for a class of spiking networks, used as a constraint for mapping
- mark: in source
- source: S5

### V: A way to run scientific computation (differential equations, graph problems, optimisation) efficiently on event-driven spiking hardware
- topic: LIFE.neuro.neuromorphic-computing
- wants: supercomputing centres; low-power computing
- state: works at toy scale
- worth: speculative: chips already run beyond machine learning, but the mapping is unknown
- model: designed
- obstacles: "unclear how such scientific computations can be efficiently mapped to event-driven operations"; software portability to large multi-node systems "remained to be seen" (S5; algorithm design)
- practice: hand-built spiking algorithms for a few problems
- math: spiking algorithms with proved complexity and accuracy for standard numerical problems
- mark: in source
- source: S5

### V: Brain-scan analysis whose findings do not change with the choice of software and settings, with a valid error rate across that choice
- topic: LIFE.neuro.brain-imaging-analysis
- wants: every functional MRI laboratory; clinical trials that use imaging endpoints; regulators
- state: stalled
- worth: speculative: tens of thousands of imaging studies; Carp's survey found nearly as many pipelines as studies (S6, citing his own survey)
- model: fitted
- obstacles: one experiment under 6 912 pipelines gave significance varying by over 8 Z-units and 0 to 26.3 percent active voxels; "a motivated researcher ... will very likely succeed" in finding or erasing activation (S6). The remedy offered is to fix the pipeline in advance, which is a process rule, not a method. Statistics and design question. A caution: this is a 2012 paper, and the claim that errors are inflated rests partly on a model, per the paper's own wording as summarised in search results
- practice: pre-registered pipelines; reporting all pipelines; many-team analyses (S7)
- math: a procedure that gives a valid false-positive rate for the result "over all pipelines in a stated family", or an estimator that is invariant to pipeline choice
- mark: in source
- source: S6

## Impressions
- The strongest new idea here is the pair "identifiability of circuit parameters from perturbations" and "what wiring plus a few recordings determines". The Brain Emulation Report calls both unsolved, and both are questions of what a model class lets you determine, which is where a theorem could actually change what experiments are run. Framing the first as experiment design is mine; the report states the data problem only.
- Spike sorting is a clean design target: the source blames algorithm design for dense arrays and says verification data are scarce. Connectomics is mostly engineering and cost, and the report says the cost is falling fast, so it is a weak target for pure mathematics apart from the merge-error problem.
- Surprise: I expected neuromorphic computing to be limited by device physics. The review spends most of its mapping section on spike-timing distortion from the wiring of the chip, which is a design problem, though memory-cell wear and variability are physical.
- Brain-computer interface stability has an existing mathematical fix (a manifold stabiliser) in the literature that I saw only in a search summary; the leaf records it but I could not check how well it works in humans.

## Not covered
Neural field and Hodgkin-Huxley model fitting; deep brain stimulation control; structural MRI and diffusion tractography; EEG source localisation; electrode materials; invasive-surgery risk; whole-brain emulation ethics. I read only parts of the 370 000-character State of Brain Emulation Report.
