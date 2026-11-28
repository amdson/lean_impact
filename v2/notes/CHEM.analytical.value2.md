# CHEM.analytical: Analytical chemistry (value pass)

## Before reading
This subfield builds and interprets instruments that tell what a sample contains and how its molecules are built: mass spectrometers, nuclear magnetic resonance (NMR) spectrometers, chromatographs that separate mixtures, diffraction and crystallography instruments, chemical sensors, microscopes and single-molecule methods, plus the statistics (chemometrics) that turn raw signals into answers. The money and welfare lie in medicine (clinical testing, drug development), environmental and food monitoring, forensic and security work, and in research productivity: a large share of instrument output is never interpreted. The instruments are physical, but the interpretation step (turning a spectrum or a diffraction pattern into a structure) is a designed computation against a specified model, and that is where I looked. Stalled or laboratory-only capabilities I could think of before searching, by topic: (a) mass spectrometry: most tandem mass spectra of unknown molecules are never identified; (b) NMR: automatic structure determination without an expert, and NMR of large molecules; (c) chromatography: choosing a separation method without trial and error, and moving methods between columns and instruments; (d) crystallography and diffraction: the phase problem for non-crystalline samples and single molecules; (e) chemical sensors: the electronic nose, researched since 1982, still limited by selectivity and drift; (f) chemometrics: calibration models that stop working when the instrument changes; (g) single-molecule methods: protein sequencing of single molecules. Already held elsewhere in values.csv: V-212 (automatic identification of powder diffraction contents, under CHEM.synthesis), V-523 (flexible molecules from cryo-electron microscope images), V-543 (cell lineages from microscope movies), V-134 (sensor drift cancelled with a bound). No value leaf is held under CHEM.analytical itself.

IMPORTANT note on method for this unit: the shared web-search budget was used up after the previous unit, so I ran NO searches for this unit. I found pages from my own memory of what exists (two arXiv ids I checked by fetching the abstract page) and from links inside pages already read, and used Wikipedia for background. This biases the sources toward machine learning and phase retrieval and away from chromatography, sensors-by-practice and chemometrics, which are weakly covered.

## Sources
- S1 | https://arxiv.org/html/2410.23326 | read in full: no (read the abstract, the whole introduction and the whole conclusions; skipped the benchmark construction, baselines tables and appendices) | Bushuiev and 29 co-authors, MassSpecGym: decoding a molecular structure from its tandem mass spectrum "is exceptionally challenging, even when performed by human experts"; typically "less than 10% of MS/MS spectra are annotated using state-of-the-art methods"; the best methods (machine learning plus combinatorial search plus expert rules) "have not seen significant improvements in recent years due to their lack of scalability"; progress is hindered by data heterogeneity across instrument settings, scarce labelled spectra, inconsistent evaluation and data leakage; their baselines show annotation "remains a highly unsolved problem"; they say "domain adaptation techniques across different mass spectrometry systems remain largely unexplored". Mix of data scarcity (experiment) and model design | new leaves: 3
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6470538/fullTextXML | read in full: no (read the introduction, the section on metal-oxide sensors and the whole conclusions; skimmed the remaining sensor-type sections; this is a 2019 MDPI review of micro- and nano-gas sensors by Nazemi, Joseph, Park and Emadi) | the authors state that chemiresistive sensors "can be easily affected by common fluctuating environmental factors; humidity and temperature"; metal-oxide sensors need high operating temperature (high energy); organic chemiresistors "have poor selectivity, are temperature dependent" and humidity affected; acoustic sensors have "poor selectivity... related to their employed sensing materials"; fibre-optic sensors are hard to miniaturise. The obstacles are materials and physics, not design of a model-obeying system | new leaves: 1
- S3 | https://arxiv.org/pdf/1402.7350 | read in full: no (read the introduction, the passages on uniqueness and on missing guarantees for algorithms, and Section VI C on challenges, bottlenecks and vision; skipped the algorithm catalogues and application sections) | Shechtman, Eldar, Cohen, Chapman, Miao and Segev review of phase retrieval in optical imaging: no general proof exists that the standard hybrid input-output algorithm converges, algorithms "can converge to a local minimum" or stagnate; exact guarantees relating the number of samples to image type "remain an open question"; imaging is "not yet at the atomic (sub-nanometer) level", cannot handle large objects at nanometre resolution, and has not yet imaged even a simple molecule on attosecond timescales; hard X-ray coherent sources are "still a major obstacle", and "the fundamental limits on the coherent X-ray flux ... are not even known". The page calls the algorithmic part open to signal processing, so partly design, partly physics | new leaves: 2
- S4 | https://en.wikipedia.org/wiki/Nuclear_magnetic_resonance_spectroscopy_of_proteins | read in full: no (read the sections on resonance assignment, the NOE assignment passage, NMR on large proteins and automation; skipped the physics and dynamics sections) | encyclopedia text: structure determination "has traditionally been a time-consuming process, requiring interactive analysis of the data by a highly trained scientist"; assignment of thousands of NOESY peaks by hand is "very labor-intensive"; "only the FLYA and the UNIO approach were proposed to perform the entire protein NMR structure determination process in an automated manner without any human intervention"; large proteins relax fast so peaks broaden and vanish, partly cured by TROSY and deuteration (a 900 kDa complex was studied). Wikipedia is a background source, not a review | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Electronic_nose | read in full: yes (the whole article, though it says little about obstacles) | "Since 1982, research has been conducted to develop technologies, commonly referred to as electronic noses"; the article lists uses as industrial and "possible and future" and notes that a detection demonstration for explosives is "currently some way behind a well trained sniffer dog". It quotes Bell in 1914 that "no such science of odor" existed. No statement on design obstacles | new leaves: 1 (together with S2)
- S6 | Wikipedia articles on protein sequencing and metabolomics | read in full: no (read only the limitations section of protein sequencing and the biological dark matter and mass-spectrometry sections of metabolomics) | protein sequencing by mass spectrometry cannot always cover the whole sequence and cannot separate leucine from isoleucine; Edman degradation needs about 1 picomole; metabolomics: retention-time prediction software is new. Thin | new leaves: 1

## Value leaves
### V: Identify the structure of an unknown small molecule from its tandem mass spectrum, with a stated hit rate on molecules never seen before
- topic: CHEM.analytical.mass-spectrometry
- wants: metabolomics and natural-product researchers; drug discovery; environmental and clinical laboratories
- state: works at toy scale
- worth: speculative: S1 says under 10 percent of spectra in typical samples are annotated, so most of the chemistry measured is never read; value is whatever those unread molecules contain (new drugs, pollutants, disease markers)
- model: fitted
- obstacles: S1: decoding is hard even for experts; best classical methods stopped improving for lack of scalability; data are scarce, heterogeneous across instrument settings, and evaluation had been inconsistent (data leakage). The physical fragmentation process is only partly modelled. Mostly data and model design; a generalisation guarantee is the missing object
- practice: database matching for known compounds, fragmentation-tree and fingerprint-based search tools, machine learning models, expert interpretation
- math: a probabilistic fragmentation model with an identifiability statement (which structure classes are distinguishable from their spectra), and a calibrated confidence that holds for structures far from the training set
- mark: in source
- source: S1

### V: Predict the tandem mass spectrum of any molecule on any instrument and setting, accurately enough to replace measured reference libraries
- topic: CHEM.analytical.mass-spectrometry
- wants: laboratories that lack reference standards; software that identifies molecules by matching
- state: works at toy scale
- worth: speculative: reference standards exist for a small fraction of molecules; no sourced figure
- model: fitted
- obstacles: S1 lists spectrum simulation as one of three open annotation challenges; heterogeneity between instruments and collision settings; scarce high-quality labelled data. Design question (what the model should condition on) plus data and experiment
- practice: library matching against measured spectra; simulation tools of limited accuracy
- math: none seen (a physical fragmentation simulator with calibrated error would be the object)
- mark: in source
- source: S1

### V: Spectral models that transfer between instruments, columns and laboratories without recalibration
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: clinical and industrial laboratories using many instruments; manufacturers of instruments
- state: works at cost
- worth: speculative: every new instrument or replaced column otherwise needs new calibration; no sourced figure
- model: fitted
- obstacles: S1: domain adaptation across mass spectrometry systems "remain[s] largely unexplored"; data heterogeneity across settings. For general chemometric calibration transfer I read no page; that part is from memory and is own. Largely a statistics and model-design question
- practice: calibration transfer by measuring standard samples on each instrument; retraining
- math: a model class whose prediction error under a stated class of instrument-response changes is provably bounded, with a test for when the bound fails
- mark: own
- source: S1

### V: Recovery of an image or structure from diffraction intensities by an algorithm that provably converges to the right answer at realistic noise and sampling
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: users of X-ray free-electron lasers, coherent diffraction imaging and ptychography; structural biologists; materials scientists
- state: works at cost
- worth: speculative: the standard iterative methods work well in many settings without proof (S3), so the gain is reliability, larger objects and fewer measurements; it is a guarantee added to something that mostly works
- model: designed
- obstacles: S3: no general proof that the standard hybrid input-output method converges; local minima and stagnation; exact sample-count guarantees "remain an open question"; semidefinite and rank-minimisation methods lack scalability. A mathematical design question. Held leaf V-212 is a different problem (identifying phases in a powder pattern)
- practice: hybrid input-output iterations, restarts and expert tuning, extra constraints and holography
- math: phase retrieval algorithms with a global convergence proof and sample-complexity bound for realistic measurement models (noise, partial coherence, limited support)
- mark: in source
- source: S3

### V: Imaging a single biological molecule at atomic resolution from coherent X-ray pulses, with no crystal
- topic: CHEM.analytical.crystallography-and-diffraction
- wants: structural biologists; drug designers
- state: works at toy scale
- worth: speculative: S3 describes this as the long-term vision of the field (imaging complex biological molecules and their dynamics directly)
- model: designed
- obstacles: S3: resolution is "not yet at the atomic level"; objects with very large support compared with resolution cannot be handled; hard X-ray coherent flux is "a major obstacle" and its fundamental limit "not even known"; the scattering of ultrashort pulses by molecules is not like passing light through a mask, so the model itself needs extension. Mostly physics and experiment; the algorithmic part (reconstruction at low photon counts) is a design question. Weak leaf for this project
- practice: crystals, cryo-electron microscopy, serial crystallography at X-ray lasers
- math: reconstruction from very few photons per pattern with a proved error bound, and a statement of the minimum photons needed for a stated resolution
- mark: in source
- source: S3

### V: Fully automatic determination of a protein's structure from raw NMR data, error-tolerant and with no expert in the loop
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: structural biology and drug discovery groups; structural genomics projects
- state: works at cost
- worth: speculative: S4 says the process has needed highly trained scientists; no sourced figure
- model: designed
- obstacles: S4: the two slowest steps are sequence-specific resonance assignment and assignment of thousands of NOE peaks; only two programs were proposed to do the whole job unattended; raw data still often needs manual pre-processing into peak lists; large proteins give broad vanishing peaks (physics, partly beaten by labelling). Mostly algorithm design plus data quality
- practice: partly automated packages with human checking at each stage
- math: assignment and structure calculation formulated as constraint problems with error-tolerant guarantees, so that a wrong peak assignment cannot silently produce a wrong structure
- mark: in source
- source: S4

### V: A chemical sensor array that identifies the components of a gas mixture reliably under changing humidity, temperature and ageing (the electronic nose that works outside the lab)
- topic: CHEM.analytical.chemical-sensors
- wants: food, environmental, medical (breath) and industrial users
- state: stalled
- worth: speculative: S5 and S2 list uses in quality control, environment, disease detection by breath and security, but the demonstrations are far behind trained dogs for explosives (S5)
- model: fitted
- obstacles: S2: chemiresistive sensors are strongly affected by humidity and temperature; organic ones have poor selectivity; acoustic ones too; the sensing layers are materials whose behaviour drifts. Research since 1982 (S5). Attribution is mostly materials and physics rather than design; the design part is the array and pattern-recognition layer, for which a drift-robust identification guarantee would be the object
- practice: pattern recognition on arrays, frequent recalibration, controlled sampling chambers
- math: an array and decoding scheme with proved identifiability of mixture components under a stated class of drift in sensor responses
- mark: in source
- source: S2

### V: Predict chromatographic retention from molecular structure so a separation method is designed in the computer, not by trial runs
- topic: CHEM.analytical.chromatography-and-separations
- wants: analytical, pharmaceutical and metabolomics laboratories
- state: works at toy scale
- worth: speculative: method development is a standing cost in every laboratory; no sourced figure
- model: fitted
- obstacles: own thought, not from a page I read; S6's metabolomics page says retention-time prediction software is recent. The physics of retention is well understood in principle, the difficulty is transfer between columns and conditions; I did not read a page on this and rate it as weak
- practice: expert method development, screening columns and gradients
- math: a transferable retention model with a bound on error across column batches
- mark: own
- source: prior

### V: Sequencing of single protein molecules, residue by residue, read directly without breaking them into pieces
- topic: CHEM.analytical.microscopy-and-single-molecule-methods
- wants: proteomics and clinical laboratories
- state: works at toy scale
- worth: speculative: mass spectrometry cannot always cover a whole sequence or tell leucine from isoleucine, and Edman degradation needs picomole amounts (S6)
- model: designed
- obstacles: own thought for the capability; S6 only supplies the limits of current methods. Obstacles are chemistry and engineering of the readout (experiment), not a design question I can name. Weak leaf, recorded for completeness
- practice: bottom-up mass spectrometry; Edman degradation
- math: none seen
- mark: own
- source: S6

## Impressions
The clearest finding is the mass-spectrometry annotation gap (S1): under 10 percent of spectra annotated, classical methods stalled, and the authors blame data and evaluation, which suggests the missing object is a model with a generalisation guarantee more than a better instrument. The phase-retrieval review (S3) shows a case where practice (hybrid input-output iterations) works without proof and where a convergence theorem and sample bound are explicitly listed as open: this is a "guarantee added to something that works", so I rate it lower than the first. The electronic nose is the clearest stalled programme here (40 years), but the sources put the cause in materials (humidity and selectivity), so a mathematical result would help only the array-decoding layer. Mathematics looks decisive for: identifiability and calibrated confidence in spectrum interpretation, global convergence of phase retrieval, error-tolerant NMR assignment. It looks unhelpful for: coherent X-ray flux, sensing-layer chemistry. Limits of this pass: no searches were possible, no review of chromatography, chemometrics or microscopy was read, and three leaves (retention prediction, calibration transfer, protein sequencing) are my own thoughts with no supporting page. The two Wikipedia sources are background only.

## Not covered
Chromatography (no page read), chemometrics (a Wikipedia page was fetched but had nothing usable on calibration transfer), microscopy and super-resolution (nothing read), cryo-electron microscopy (held elsewhere), quantitative proteomics, trace-level environmental analysis, portable and point-of-care instruments, and reference materials. A proper pass would need review articles from analytical-chemistry journals, which are on blocked hosts.
