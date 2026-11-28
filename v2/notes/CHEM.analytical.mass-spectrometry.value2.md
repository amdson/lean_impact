# CHEM.analytical.mass-spectrometry: Mass spectrometry (value pass)

## Before reading
A mass spectrometer turns molecules into charged particles, sorts them by mass per charge in an electric or magnetic field, and counts them. Tandem versions break selected ions and weigh the pieces, which is how peptides, metabolites, drugs and pollutants are identified. What is designed: the analyser (electrode geometry, ion traps, flight tubes), the schedule of what to fragment and when, and the software that turns peaks into molecules. The welfare lies in proteomics and drug discovery, clinical testing, environmental screening for unknown contaminants, and, if the instrument could weigh whole viruses or protein machines quickly, virology and vaccine production. Two leaves are already held (V-568 structure of unknown small molecules; V-569 predicting spectra), so I avoid them. Stalled or toy-scale capabilities I could think of before reading: (1) reading the amount of any detected molecule without a reference standard; (2) fragmenting many peptides at once and still decoding each; (3) de novo sequencing of peptides never seen, with modifications; (4) a trustworthy confidence for each reported answer; (5) weighing megadalton particles both fast and accurately; (6) instruments whose electrode geometry is computed from a target specification; (7) instruments that decide for themselves what to fragment next; (8) reading a whole protein with all its modifications at once; (9) knowing which standards to measure so a response model covers a chemical region. I also expected that most of the trouble would be data; the question was which parts are design.

## Sources
- S1 | https://arxiv.org/html/2406.11906 (NovoBench: benchmarking deep learning-based de novo peptide sequencing methods in proteomics, 2024) | read in full: no (read the abstract, the introduction, the metric definitions, the results text on peptide-level and modification-level accuracy, the conclusion and the limitations; skipped the model architecture descriptions and the appendix) | the authors name no physical limit; they say results across papers were not comparable because datasets differ, that existing metrics hide the weak point (modifications are identified far worse than ordinary amino acids), and that "missing fragmentation" leaves regions of a peptide with too little information; the leave-one-species-out test (train on six species, test on yeast) gives peptide-level precision of about 0.2 (DeepNovo 0.204); the benchmark is limited to data-dependent acquisition | new leaves: 2
- S2 | https://arxiv.org/html/2402.11363 (Transformer-based de novo peptide sequencing for data-independent acquisition mass spectrometry, 2024) | read in full: no (read the abstract, the introduction, the discussion and conclusion; skipped the model and training sections) | data-independent acquisition fragments everything in sliding mass windows (for example 12 mass-per-charge units) and gives "highly accurate and reproducible data", but "each spectrum encapsulates fragmented product ions originating from multiple precursor peptides", an "acute challenge in de novo sequencing, where current methods are ill-equipped to address the multiplexing conundrum"; the proposed model gains 15 to 35 percent in amino-acid precision but the authors report only that, with the peptide level remaining "challenging". Design of acquisition plus decoding | new leaves: 1
- S3 | https://arxiv.org/html/2506.01593 (Nanoelectrospray ionization coupled to a linear charge detection array ion trap spectrometer for single viral particles analysis, 2025) | read in full: yes for the abstract, introduction and conclusion (about three quarters of the page); skipped the details of the electronics and one results subsection | in charge-detection mass spectrometry each ion's charge and flight time are measured one particle at a time; the trapping mode is accurate but slow ("1 ion/10 s", "several hours to record mass spectra"), the single-pass mode is fast ("1000s of ions/s") but least accurate, and the array mode is a compromise (up to 100 ions per second); the early instruments had a detection limit of about 450 elementary charges; the instrument geometry "has been developed based on ion optics simulations"; the stated goal is "direct and instantaneous detection of intact viral particles in breath and water". Design (trade-off) plus experiment | new leaves: 3
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12224155/fullTextXML (Wang, Amini, Huber, Kull and Kruve, Active learning improves ionization efficiency predictions and quantification in nontargeted LC/HRMS, Analytical Chemistry 2025) | read in full: no (read the abstract, the introduction and the conclusions; skipped the methods and results tables) | in non-targeted screening "confirmation and quantification with analytical standards are often possible for only up to 10% of detected features"; machine-learning models predict ionization efficiency but "the error in the predictions is high for chemicals structurally different from the training data"; after adding chosen standards the fold error on five natural products fell from 4.13 to 2.94; the authors conclude the work shows "potential" for quantification without standards. Data and model-design question, with physics of ionization as a hidden input | new leaves: 2
- S5 | (earlier note) https://arxiv.org/html/2410.23326 (MassSpecGym) | read in full: no (not reread in this pass; used only for the figure that under 10 percent of spectra are annotated, already held in V-568) | not used for new leaves | new leaves: 0

## Value leaves
### V: Reading how much of any detected molecule is present from the signal alone, with no reference standard, with a stated error factor
- topic: CHEM.analytical.mass-spectrometry
- wants: environmental screening of unknown contaminants, metabolomics, food and drug safety laboratories
- state: works at toy scale
- worth: speculative: S4 says standards exist for at most about 10 percent of what is detected in screening, so for the rest only presence, not amount, is known; the value is risk assessment of the unquantified 90 percent
- model: fitted
- obstacles: S4: prediction error is high for structures unlike the training set; after adding well-chosen standards the typical fold error fell from 4.13 to 2.94, which is still a factor of about three. Ionization in the spray depends on the molecule, the solvent, the instrument and what else is in the sample (physics not in any model used). Design question for the model; experiment for the physics
- practice: machine-learning prediction of ionization efficiency from structure; semi-quantitative reporting with wide factors; matched standards where available
- math: a physical model of electrospray response with few parameters per molecule class and an error bound that holds for any molecule in a declared structural family; see the leaf on covering a chemical region
- mark: in source
- source: S4

### V: A choice of which standards to measure so that the predicted instrument response is accurate for every molecule in a declared region of chemical space after only k measurements
- topic: CHEM.analytical.mass-spectrometry
- wants: laboratories with a limited standards budget; regulators defining which chemicals a method covers
- state: works at toy scale
- worth: speculative: S4 shows that a single round of chosen measurements reduces error by up to 0.3 log units, so the choice matters; the gain is in making the previous leaf trustworthy
- model: fitted
- obstacles: S4: the best selection rule depends on stage (diversity first, then uncertainty) and was tested on a small chemical space; uncertainty-based picking failed when ten or more compounds are chosen at once; no guarantee about coverage. Design question
- practice: random or diversity-based choice of standards; one or two rounds of active learning (S4)
- math: a learning-theory bound: number of measurements needed to guarantee error under a stated factor over a region, in terms of the region's covering number under a molecular distance
- mark: in source
- source: S4

### V: Fragmentation of many peptides at once with a selection scheme designed as a code, so that each peptide's pieces can be separated again afterwards
- topic: CHEM.analytical.mass-spectrometry
- wants: proteomics laboratories running data-independent acquisition; clinical proteomics
- state: works at cost
- worth: speculative: data-independent runs give reproducible quantification (S2) but their mixed spectra defeat sequencing of unknown peptides, so a decodable design would join the two benefits
- model: designed
- obstacles: S2: each spectrum mixes fragments from several precursor peptides and current de novo methods cannot handle it; peptide-level results remain hard even after the new model. The windows are fixed sliding windows chosen for convenience; I found nothing in the pages saying they were designed for decodability. The decoding is a design question; whether ion signal is strong enough is an experiment question
- practice: sliding or variable isolation windows, spectral libraries, deep-learning decoders
- math: window schedules (overlapping or Hadamard-like) for which the sum of fragment spectra from at most m peptides in a window can be uniquely demixed, with the number of runs needed (own thought; S2 supplies the problem)
- mark: own
- source: S2

### V: Sequencing a peptide or protein that is in no database, including its chemical modifications, correctly from its fragments
- topic: CHEM.analytical.mass-spectrometry
- wants: antibody and venom discovery, microbiome and paleo-proteomics, cancer antigen discovery
- state: works at toy scale
- worth: speculative: databases miss novel and modified peptides (S1); no sourced figure
- model: fitted
- obstacles: S1: leave-one-species-out peptide precision about 0.2; modifications are found much less accurately than ordinary residues; missing fragmentation leaves gaps. Part is physics (a peptide bond that does not break gives no peak), part is design of the inference. Not previously held: V-576 is single-molecule protein sequencing, a different route
- practice: database search (cannot find the unknown); machine-learning sequencers (S1) with partial sequence tags
- math: a reconstruction guarantee: which combinations of fragmentation types and enzymes make a sequence uniquely determined from incomplete ladders with errors (a string-reconstruction problem from partial mass information)
- mark: in source
- source: S1

### V: A confidence attached to every reported peptide or molecule that can be trusted, so that a list of identifications has a known proportion of mistakes
- topic: CHEM.analytical.mass-spectrometry
- wants: anyone acting on identifications of novel peptides or unknown molecules
- state: works at toy scale
- worth: speculative: with a trustworthy confidence, low-confidence answers are filtered and the rest used; no sourced figure
- model: fitted
- obstacles: S1 reports that the confidence scores of the models differ widely by architecture (transformer models "notably higher") and uses a precision-recall curve ordered by score, which shows the scores rank answers but not that they are probabilities. The target-decoy trick used with database search does not exist for generated answers. This is a guarantee added to something that partly works, so weaker
- practice: ranking by model score; decoy databases for database search
- math: distribution-free coverage guarantees (conformal prediction) for structured outputs such as sequences or molecular graphs
- mark: own
- source: S1

### V: A mass spectrometer that weighs single megadalton particles (viruses, protein machines, gene-therapy capsids) both quickly and accurately
- topic: CHEM.analytical.mass-spectrometry
- wants: virology, vaccine and gene-therapy manufacturing quality control
- state: works at toy scale
- worth: speculative: gene-therapy and vaccine particles are made empty or full or part-full and the proportion matters; no sourced figure
- model: designed
- obstacles: S3: trapping gives accuracy but at about one ion per ten seconds and hours per spectrum; single pass is fast but least accurate; arrays are a compromise at up to 100 ions per second. The design question is how to get the accuracy of repeated measurement without serial trapping; whether the charge amplifiers can do it is physics
- practice: charge detection mass spectrometry in trapping, single-pass or array form (S3)
- math: optimal estimators of charge and mass from multi-detector signals with a bound on error per ion, and a design of the detector array (spacing, number) that meets a stated resolution at a stated throughput; trapping many ions at once with provable separation of their signals
- mark: in source
- source: S3

### V: Direct detection of intact viruses in breath or water by mass spectrometry, without sample preparation
- topic: CHEM.analytical.mass-spectrometry
- wants: public health agencies; hospitals
- state: works at toy scale
- worth: speculative: S3 states the aim of "direct and instantaneous detection of intact viral particles in breath and water"
- model: designed
- obstacles: S3 shows virus-like particles measured from purified samples. Getting intact particles from air or water into the instrument, and telling a virus from similar particles, is mostly engineering and experiment, not a design-model gap. Recorded as weak
- practice: laboratory measurement of purified particles (S3); polymerase chain reaction tests for detection
- math: none seen
- mark: in source
- source: S3

### V: A mass analyser whose electrode geometry is computed directly from a target specification (resolution, mass range, size), with performance proved before it is built
- topic: CHEM.analytical.mass-spectrometry
- wants: makers of portable and field instruments; designers of new analysers
- state: works at toy scale
- worth: speculative: handheld instruments exist but with much lower resolution than benchtop ones; no sourced figure
- model: designed
- obstacles: S3 shows the usual practice: geometry is chosen and then checked with ion optics simulation. Inverse design with space charge (ions repel each other) and manufacturing tolerances is not available as a method. Design question; this is my own thought and S3 supplies only the practice
- practice: simulate, build, measure, adjust
- math: shape optimisation of electrode fields with a certified bound on resolution loss under tolerance and space-charge perturbation
- mark: own
- source: S3

### V: An instrument that decides during the run which ions to fragment next so as to maximise the number of correct identifications, with a proved fraction of the best possible
- topic: CHEM.analytical.mass-spectrometry
- wants: metabolomics and proteomics laboratories with limited sample and time
- state: works at cost
- worth: speculative: samples have thousands of features and limited scan time (S4 mentions thousands of features per sample); no sourced figure
- model: designed
- obstacles: top-N intensity selection with exclusion lists is the usual rule; it does not account for what is already identified, or how likely each fragmentation is to be informative. Design question; my own thought, not stated in the pages read
- practice: intensity-ranked selection with dynamic exclusion; iterative re-injection
- math: online submodular maximisation with a guarantee relative to the best offline schedule, under scan-time limits
- mark: own
- source: prior

### V: Reading a whole protein with all its modifications at once (the exact molecular form) from fragmenting the intact protein
- topic: CHEM.analytical.mass-spectrometry
- wants: biologics makers (antibody quality control), cell biologists
- state: works at toy scale
- worth: speculative: most proteomics breaks proteins into pieces and loses which modifications occur together; no sourced figure
- model: fitted
- obstacles: not in the pages read; my knowledge. Spectra of large ions are crowded and fragmentation covers only part of the chain; interpretation tools handle only small proteins. Mixed physics and design
- practice: top-down methods on proteins up to tens of kilodaltons; bottom-up for the rest
- math: combinatorial reconstruction of a modified chain from partial fragment ladders; see the sequencing leaf
- mark: own
- source: prior

## Impressions
The surprise was how many of the reported obstacles are about evaluation and data, not the instrument: S1 and S4 both say the apparent progress is hard to read because test sets differ and training chemistry does not cover the target chemistry. That favours leaves where a guarantee of coverage or a decodable acquisition design is the missing object (the standards-selection leaf, the window-code leaf) over leaves about the instrument. The charge-detection source (S3) shows a real design trade-off with numbers (hours per spectrum against 100 ions per second); that is the one hardware-side leaf with a clear design obstacle. Mathematics looks decisive for decodable acquisition, for coverage bounds in response prediction, and for the charge-detection estimators; it would not help detection of viruses in air (engineering) or the physics of whether a bond breaks. I found no abandoned programme in this topic from these pages. The pages are machine-learning heavy and say little about instrument design; the instrument-side leaves are mostly my thought and are marked as such.

## Not covered
Ion mobility, imaging mass spectrometry, isotope-ratio and inorganic mass spectrometry, calibration of mass accuracy, glycan and lipid structure reading, sample preparation, cost and size of high-resolution instruments, and the leucine versus isoleucine problem (already noted in an earlier note). I did not read the full text of MassSpecGym in this pass.
