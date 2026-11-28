# CHEM.analytical.microscopy-and-single-molecule-methods: Microscopy and single-molecule methods (value pass)

## Before reading
This topic covers instruments that look at molecules one at a time or in place: electron cryo-microscopy (freeze a sample, image it with electrons, combine many noisy pictures of the same kind of molecule into one 3D structure), cryo-electron tomography (tilt one frozen cell and rebuild it in 3D, then average repeated particles), super-resolution fluorescence microscopy that localises single glowing molecules to a few nanometres, single-molecule force and energy-transfer methods, and nanopore and optical readouts. What is designed: the image-combination algorithms (alignment, reconstruction, classification), the illumination and labelling schemes, the way detections are turned into counts and positions, and the experiment plans. The welfare lies in drug design (structures of drug targets), in seeing what molecules do inside cells, and in diagnostic counting of molecules. One leaf is already held (V-576, sequencing a single protein molecule), so I do not repeat it. Stalled or toy-scale capabilities I thought of before reading: (1) structures of small proteins by cryo-EM; (2) exact molecule counts from localization microscopy; (3) naming every molecule type in a crowded cell tomogram; (4) tomograms that say which parts are measured and which are filled in; (5) globally optimal alignment of noisy 3D particles; (6) illumination schemes that reach the information limit per photon for tracking one molecule for minutes; (7) microscopes that choose where to look next. I expected the main obstacles to be physics (radiation damage, photon budgets); I checked how much the authors blame analysis design instead.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13715348/fullTextXML (Quantitative in-cell localization microscopy: from single-molecule localizations to mechanistic inference, Chemical and Biomedical Imaging 2026) | read in full: no (read the introduction, the claims-ladder description, and the outlook; skipped the detailed control tables and the glossary) | "a central conceptual point is that localizations are not molecules": a list of detections is not a list of molecules or copy numbers; blinking and reactivation, labelling heterogeneity, motion, background and user-chosen thresholds "can systematically reshape point patterns ... so that clusters appear, disappear, or change apparent size without an obvious warning in the rendered super-resolution image"; datasets are hierarchical, so treating detections as independent "overstates the effective sample size"; calibrated molecule counts require "an explicit events-to-molecules model" with "bounded-counting biases". Mostly analysis and statistical design, with photophysics a physical input | new leaves: 2
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8133831/fullTextXML (Pyle and Zanetti, Current data processing strategies for cryo-electron tomography and subtomogram averaging, Biochemical Journal 2021) | read in full: no (read the abstract, the introduction, the post-processing section and the discussion; skipped the sections on tilt-series alignment and software descriptions) | single-particle analysis needs purified, homogeneous, well-oriented, non-overlapping particles and "many proteins do not meet these requirements"; tomography averaging reaches subnanometre resolution; outstanding issues are processing speed, which "prevents high-throughput data analysis", and in situ data where "classification remains an issue particularly for small particles or particles in low abundance"; resolution is limited by alignment accuracy. Algorithm design plus data | new leaves: 2
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10586593/fullTextXML (Computational methods for in situ structural studies with cryogenic electron tomography, Frontiers in Cellular and Infection Microbiology 2023) | read in full: no (read the introduction and the discussion; skipped the survey of individual methods) | tomograms contain crowded complexes with low signal-to-noise and a missing wedge of unsampled directions; "the inherent problems of cryo-ET are the limiting electron dose, the algorithmic enhancement, and the non-unique and unstable numerical solution due to the missing wedge"; "there is no unified benchmark of cryo-ET for deep learning method training, testing, and comparing"; software packages use incompatible file formats. Design and data, with the dose limit as physics | new leaves: 1
- S4 | https://arxiv.org/pdf/2210.15727 (Bendory and Edidin, The sample complexity of sparse multi-reference alignment and single-particle cryo-electron microscopy, 2022) | read in full: no (read the abstract and the opening of the introduction; skipped the representation-theory proofs) | in the high-noise regime the number of images needed grows as the noise variance to the power 3 (generic signals) and the authors show it falls to the power 2 when at most about one third of the coefficients of the molecular structure are non-zero, a bound they call near-optimal; the proofs use representation theory and algebraic geometry; the same results bound recovery of a sparse signal from its power spectrum, "the main computational problem of X-ray crystallography". A mathematical result about the model, not a statement of what stops practice | new leaves: 1
- S5 | search summary (one web search) that surfaced Maurer and colleagues, IUCr 2024, on template matching, and Bauerlein and Baumeister 2021 on visual proteomics | read in full: no (search summary) | template matching on heavily binned tomograms is inaccurate "because similarly shaped and sized macromolecules have similar low-frequency spectra"; only a few near-atomic cryo-ET structures exist | new leaves: 1

## Value leaves
### V: Structures of small proteins (under about 50 thousand daltons) from electron cryo-microscopy, with no need to align each noisy image to the others
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: drug-discovery groups whose targets are small and cannot be crystallised
- state: works at toy scale
- worth: speculative: S2 says many proteins do not meet the requirements of single-particle analysis, and small particles give images too noisy to align; no figure
- model: designed
- obstacles: S4: without alignment the number of images grows steeply with noise (variance to the power 3 in general, to the power 2 under sparsity); the authors prove sample bounds, not an algorithm that works on real images. Whether real images carry the information at the dose a sample survives is physics (radiation damage); what estimator to use is a design question. I found no source saying a moment-based reconstruction has been run on real small-protein data (not verified)
- practice: iterative alignment and averaging by expectation maximisation, which works for large particles and fails when the signal in one image is too weak to align; scaffolds and binders to enlarge small proteins
- math: moment-based estimators of a 3D density from images with unknown orientation, with sample-complexity bounds matched by a practical algorithm and extended to continuously varying shapes (S4 supplies the bounds)
- mark: in source
- source: S4, S2

### V: The number of molecules in a nanoscale cluster from a localization-microscopy experiment, with an error bar, instead of an image of dots
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: cell biologists studying receptors, signalling clusters and assembly; diagnostic developers counting proteins
- state: works at toy scale
- worth: speculative: S1 says most of the field's mechanistic claims rest on spatial metrics and not on calibrated counts; no figure
- model: fitted
- obstacles: S1: "localizations are not molecules"; the same emitter blinks and is detected several times, labelling is incomplete, background and thresholds change the counts; calibrated counts need "an explicit events-to-molecules model" with bounded bias, which the field has not generally adopted. Mixed: the photophysics is physical, the statistical model and the label design are design questions
- practice: ad hoc corrections for blinking; calibration with known standards; programmable labels with designed binding kinetics are used for counting in some DNA-based schemes (own knowledge, not in S1)
- math: an estimator of molecule number from a blinking point process with unknown label efficiency, with confidence intervals valid under stated photophysical models; label designs (kinetics tuned by sequence) that make counting identifiable
- mark: in source
- source: S1

### V: Naming every macromolecule in a crowded cell tomogram, with a stated error rate, including small and rare ones
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: cell biologists and drug developers who want a map of molecular machines inside cells ("visual proteomics")
- state: works at toy scale
- worth: speculative: no figure; S5 notes only a few near-atomic cryo-ET structures exist
- model: fitted
- obstacles: S2: "classification remains an issue particularly for small particles or particles in low abundance"; S5: template matching fails because similarly shaped macromolecules share low-frequency spectra, and binning for cost makes it worse. A physical part (noise at the dose a cell survives) and a detection-theory part (error-rate control under crowding)
- practice: template matching on binned tomograms; neural-network picking; manual annotation
- math: detection and classification with a controlled false-discovery rate under a crowded-noise model, and a bound on the smallest particle identifiable at a given dose
- mark: in source
- source: S2, S5

### V: A tomogram that comes with a map of which features were measured and which were filled in by the reconstruction
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: structural biologists interpreting tomograms; builders of learned reconstruction tools
- state: works at toy scale
- worth: speculative: no figure
- model: designed
- obstacles: S3 says the missing wedge makes the numerical solution "non-unique and unstable", and that learned methods lack a common benchmark; learned filling-in can invent plausible structure. Design question
- practice: wedge-aware averaging over many particles; deep-learning denoising and wedge restoration (S3, S2)
- math: a reconstruction with a certified region of the volume that is determined by the data (stable inversion of the limited-angle Radon transform with an uncertainty map)
- mark: in source
- source: S3

### V: Alignment of noisy 3D particles to a common reference that is guaranteed to be globally best, and fast enough for high throughput
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: cryo-electron tomography groups doing subtomogram averaging
- state: works at cost
- worth: speculative: S2 names processing speed as "one of the main issues" preventing high-throughput analysis, and says resolution is limited by alignment accuracy
- model: designed
- obstacles: S2: alignment can take considerable computing time; subtomogram alignment is a search over rotations and shifts with many local optima (my addition). Design question and engineering
- practice: local refinement from a starting orientation, with GPU acceleration (S2)
- math: branch-and-bound or certified global search for rigid alignment of a noisy volume to a template in 3D rotation and translation, with a bound on failure at a given signal level
- mark: in source
- source: S2

### V: Following a single molecule inside a living cell at nanometre and millisecond precision for minutes, using an illumination scheme designed to reach the information limit per photon
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: cell biologists studying motor proteins, transporters and transcription factors
- state: works at toy scale
- worth: speculative: no figure
- model: designed
- obstacles: my own thought; no page here covers it. The number of photons a dye gives before bleaching is a chemistry limit; how to spend them (where to place the excitation pattern, how fast to move it) is a design question. S1 stresses that precision is not accuracy: model mismatch and drift produce precise but biased positions
- practice: camera-based localization at tens of milliseconds; scanning schemes that place a minimum of the excitation pattern on the molecule exist (own knowledge)
- math: optimal sequential excitation under a Cramér-Rao-type bound for a moving emitter with bleaching, with guarantees on tracking loss
- mark: own
- source: S1

### V: A microscope that decides, during the experiment, where to look and how to scan next so as to maximise what is learned about the sample, with a performance guarantee
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: electron-microscopy, scanning-probe and fluorescence users with sensitive samples and limited dose
- state: works at toy scale
- worth: speculative: S3 names the limiting electron dose as an inherent problem of cryo-ET; no figure
- model: designed
- obstacles: my own extension; not in the pages. Standard practice collects data by fixed schemes (regular tilt series, grid scans). Sequential design needs a model of what is already known, which is available for some tasks. Design question, with dose a physical budget
- practice: fixed tilt schemes and raster scans; fast incremental tilt acquisition (S2)
- math: adaptive sampling with proved information gain per dose (submodular or Bayesian design bounds)
- mark: own
- source: S3

### V: A universally accepted measure of resolution for localization and reconstruction methods that cannot be inflated by analysis choices
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: reviewers and users comparing methods
- state: works at toy scale
- worth: speculative: S3 says no unified benchmark exists for cryo-ET methods, and S1 says precision can be mistaken for accuracy; no figure
- model: fitted
- obstacles: S3 and S1 attribute the problem to disunity of data sets and to unstated analysis choices; the missing object is a metric with a proved property. Weak leaf (a standard, not a new capability)
- practice: Fourier shell and ring correlations; reported localization uncertainty
- math: a resolution estimator with a proof of non-inflation under data re-use, or a calibrated benchmark generator
- mark: in source
- source: S3, S1

## Impressions
The most telling sentence was "localizations are not molecules" (S1): the super-resolution field, by its own account, draws conclusions from images whose dot patterns can appear or vanish with analysis settings, so the missing object is an events-to-molecules model with a guarantee. The strongest mathematical base is S4, which proves how many images single-particle cryo-EM needs without alignment; what is missing is an algorithm that meets the bound on real data, which is the leaf with the clearest design obstacle for small proteins. In tomography (S2, S3) the sources blame processing speed, classification of small or rare particles, the missing wedge and the lack of benchmarks; none of that is the electron dose alone, which says design and data matter as much as physics. Mathematics looks decisive for counting, for moment-based reconstruction and for certified alignment; it would not help dye photon budgets or radiation damage. I found no abandoned programme in these pages. Two leaves (adaptive microscopes, single-molecule tracking) rest on my own knowledge and are marked own, and one (the resolution measure) is a standard, not a capability.

## Not covered
Nanopore and optical-trap protein methods (V-576 holds sequencing), atomic-force and scanning-probe microscopy, expansion and light-sheet microscopy, single-molecule FRET standardisation, label-free mass photometry, atomic electron tomography and electron ptychography, and sample preparation (ice, grids, damage). The search for single-molecule reviews surfaced pages I did not read (a biosensing review and a bioelectronic sensors review).
