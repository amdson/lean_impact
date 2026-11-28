# CHEM.analytical.chemometrics-and-calibration: Chemometrics and calibration (value pass)

## Before reading
This topic is the mathematics of turning an instrument's raw signal (a spectrum, a chromatogram, a sensor array) into a number or an answer: how much of a substance is in a sample, what is in a mixture, whether a sample is genuine. Its workhorses are partial least squares regression (fit a few combinations of wavelengths that predict the answer), curve resolution (split a mixture signal into pure components), and now neural networks. The money is in quality control of food, grain, drugs and chemicals, in process monitoring (near-infrared sensors in factories), in environmental and planetary measurements (the laser spectrometers on Mars rovers), and in medical spectroscopy. Already held: V-570 and an analytical-subfield leaf on spectral models that transfer between instruments; chemical-sensors notes hold factory calibration, sparse readout and drift correction. I tried not to repeat them. Before searching, the stalled or laboratory-only capabilities I could think of: (a) quantifying an analyte when an unknown interferent is present, without a separation step (the "second-order advantage" of three-way data); (b) splitting mixtures into pure spectra with a unique answer (rotational ambiguity is the central unsolved problem); (c) calibrations with honest error bars; (d) calibrations that know how many samples they need; (e) calibration-free elemental analysis by laser plasma; (f) pocket spectrometers that read food or drug composition; (g) neural network models that actually beat the old ones on new instruments. The owner's steer is for a designed measurement scheme or instrument where the obstacle is a missing idea in the design; chemometrics is naturally mathematical, so I looked at where the mathematics (identifiability, error bounds) is the missing part, and where the instrument design is.

## Sources
- S1 | https://arxiv.org/pdf/2412.12114 | read in full: no (read the abstract, the whole introduction and background, the discussion of calibration-set results with the area-of-feasible-solutions figure caption, and the whole conclusions; skipped the algorithm derivations) | Schneide, Armstrong, Gallagher and Bro (Copenhagen, BASF, Granada, Eigenvector Research), a new deconvolution algorithm for two-dimensional gas chromatography with mass spectrometry. The limits of existing methods as stated: multivariate curve resolution "does not generally provide unique solutions" and its "rotational ambiguity ... can cause large variabilities"; PARAFAC (a unique three-way decomposition) "needs to be perfectly aligned" and "retention time shifts violate the PARAFAC model assumptions"; the flexible PARAFAC2 variant "comes with a high algorithmic complexity"; commercial software packages differ greatly. Their shift-invariant method gave relative prediction errors under 2 percent against about plus or minus 50 percent for ordinary curve resolution, on a real dilution series where shared fragments from derivatisation correlate the spectra; the method's error "increases drastically" when 11 calibration points are removed. A design question (a decomposition that is unique under realistic shifts) | new leaves: 2
- S2 | https://arxiv.org/pdf/2605.02636 | read in full: no (read the abstract, the whole introduction, section 9 on guidelines and the whole conclusions; skipped sections 2 to 8 on architectures) | Dario Passos (Algarve), a 2026 review of convolutional neural networks for near-infrared spectra: the literature gives "mutually incompatible conclusions regarding nearly every major design decision"; apparent contradictions "arise from incomplete conditioning"; "validation design can act as a hidden hyperparameter", because random splits "may favour architectures that exploit shared batch, instrument, season, or process-run structure rather than transferable chemical information"; deep models "can overfit within-domain structure more efficiently, producing apparently strong performance under random splits and poor performance under external evaluation"; saliency-map explanations "fall short of the standard required for scientific inference"; the field needs "controlled, falsifiable comparisons". Mixed method and protocol obstacle | new leaves: 2
- S3 | https://arxiv.org/pdf/2512.23444 | read in full: no (read the abstract, the whole introduction and the whole conclusion; skipped the methods, appendices and results) | Duma, Haario, Reinikainen and co-authors (LUT University, NASA Jet Propulsion Laboratory, Wisconsin), December 2025: partial least squares and related regression "do not incorporate uncertainty quantification as part of their output", usually giving point estimates; they adapt conformal prediction (distribution-free intervals with coverage under the assumption that calibration and test samples are exchangeable) using the model's latent variables to give input-dependent intervals; for a nominal 95 percent interval, about 95 percent of true values fell inside on laboratory near-infrared and airborne hyperspectral tests. The page notes localizing conformal methods in raw spectral space is hard because of the curse of dimensionality | new leaves: 1
- S4 | https://arxiv.org/pdf/2510.01210 | read in full: no (read the abstract, the whole introduction and the whole conclusion; skipped the worked examples and appendix) | Konstantinidis, Lalla, Daly and co-authors (Toronto, York, Valladolid), September 2025: "despite the widespread adoption of minimum sample size requirements in other fields, such requirements remain overwhelmingly absent in chemometrics"; in planetary exploration (laser-induced breakdown spectroscopy models for Mars rovers) calibration data are laborious and expensive, "systematic development of a calibration set may be forgone, and instead, a smaller convenience set may be used", causing overfitting and optimism; they import three sample-size criteria from biomedical statistics for linear regression with continuous outcomes; this is "the first step", not a solution for collinear spectral data | new leaves: 1
- S5 | https://arxiv.org/pdf/2107.02906 | read in full: no (read the abstract, the whole introduction and the whole conclusion; skipped the individual entries) | Frizzarin, Casa and co-authors (Dublin), a data analysis competition on predicting three milk traits from mid-infrared spectra: "several different models provide good prediction and ... their ranking can be strongly trait dependent"; attention to "relatively simple, parsimonious and interpretable models". Shows that no single method wins and that the choice is empirical | new leaves: 0 (supports leaf 6)
- S6 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6571657/fullTextXML | read in full: no (read the abstract, the whole introduction and the whole conclusion; skipped the algorithm details and results tables) | Viavi Solutions authors (instrument maker; Molecules 2019): when many compact near-infrared instruments are deployed, building a model per instrument "is too time and labor consuming"; calibration-transfer techniques "are difficult to apply when a large number of instruments and/or a large number of classes are involved"; on their instrument line a model built on one unit worked on others (cross-unit polymer classification and drug quantification), and "the successful direct model transfer is enabled by the robust design of the MicroNIR hardware". This is a vendor paper on one product; it qualifies the idea that transfer must be algorithmic | new leaves: 1
- S7 | search summaries only (two web searches; pages on PubMed Central, patents and arXiv listings were mostly not opened) | read in full: no (search summary) | the summaries say: the second-order advantage (quantifying analytes despite unmodelled interferents) holds only if the data are trilinear, and fluorescence and chromatography data may not be; rotational ambiguity is "the main weakness of MCR-ALS" (curve resolution) and PARAFAC uniqueness is not guaranteed in every case; handheld near-infrared units have fallen below 500 dollars and are argued to be heading to consumers, but models are food-specific and transfer between spectrometers is limited by wavelength-scale differences; a forage study found low-cost spectrometers give models with less precision | new leaves: 1

## Value leaves
### V: A decomposition of mixture data (chromatography with mass spectrometry, fluorescence, spectra over time) into pure components whose uniqueness is proved under realistic noise and retention-time shifts, so every instrument user gets the same pure spectra and amounts
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: makers of untargeted analysis software for food, environment, metabolomics and oil analysis
- state: works at toy scale
- worth: speculative: S1 reports plus or minus 50 percent quantification error from ordinary curve resolution on a calibration series against under 2 percent for the new method, and large differences between eight software packages on feature identification
- model: designed
- obstacles: ordinary curve resolution "does not generally provide unique solutions" (rotational ambiguity); PARAFAC is unique but needs perfect alignment; the flexible variant has "high algorithmic complexity" (S1). The authors say uniqueness holds for their method but the page I read gives evidence by benchmark, not a proof under noise (I did not read the derivation). A design and mathematics question, not data
- practice: curve resolution with constraints, run in many starts; "area of feasible solutions" plots showing how large the ambiguity is (S1)
- math: an identifiability theorem for multilinear decompositions with unknown per-sample shifts and noise, with a stated minimum number of samples and a bound on error from noise and from shared fragments
- mark: in source
- source: S1

### V: Routine quantification of a substance in a sample containing unknown interferents with no separation step (the "second-order advantage"), because the instrument is designed to record data that stay trilinear
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: clinical, environmental and food laboratories that now separate samples by chromatography before measuring
- state: works at toy scale
- worth: speculative: removes sample preparation; no figure
- model: designed
- obstacles: the search summaries say the advantage "depends on the data actually being trilinear" and fluorescence and chromatographic data may not be (retention-time shifts, scattering); uniqueness of PARAFAC is not guaranteed in every case (S7, summary only); S1 states the same for retention shifts in two-dimensional chromatography. Instrument design (how to record data so that the model holds) and algorithm design; not physics outside the model
- practice: published applications by laboratories with liquid chromatography and a diode array or fluorescence detector, mostly on research samples (S7)
- math: a bound on quantification error when trilinearity is violated by a stated amount of shift or scatter; a condition on the recorded data that guarantees the interferent cannot bias the analyte estimate
- mark: in source
- source: S7

### V: A calibration that refuses to answer when a sample contains something it was not trained on, with a stated smallest detectable amount of the unknown, and a design rule for when a measurement must add a second dimension
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: process-control and regulatory users who cannot see why a number is wrong
- state: works at toy scale
- worth: speculative: protects against silent wrong answers
- model: designed
- obstacles: from memory (not on the pages read): with ordinary one-dimensional spectra, an interferent whose spectrum lies in the span of the calibration set cannot be detected at all, so no algorithm can fix this; only a different measurement (the second leaf above) can. S3 gives intervals that adapt to the input but guarantees coverage only for samples exchangeable with the calibration data. Design and mathematics
- practice: Mahalanobis distance and residual limits on new samples, set by experience
- math: a characterisation of exactly which interferents are detectable for a given calibration set and a given spectrometer, plus a detection-limit formula
- mark: own
- source: S3

### V: Calibrations that report prediction intervals which stay valid when the instrument, season, batch or operator changes, not only for samples like the training set
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: grain, dairy, fuel and drug testing; remote sensing of plants and soil
- state: works at toy scale
- worth: speculative: no figure
- model: fitted
- obstacles: S3 achieves nominal coverage on test data but the guarantee requires calibration and new samples to be exchangeable; S2 says random splits favour models that exploit batch, instrument or season structure and that external evaluation is much worse. So in the deployment case that matters most the coverage guarantee is not in force. This is a guarantee added to something that works, but the gap is sharply stated by two pages. Mathematics, not data
- practice: bootstrap intervals; random-split validation (S2, S3)
- math: coverage guarantees under a stated class of shifts (a bounded change of instrument response or covariate distribution), with the width as a function of the class size; weighted conformal methods are the starting object
- mark: in source
- source: S3

### V: A rule that says in advance how many calibration samples, and of what kind, a spectroscopic calibration needs to reach a stated prediction error, for strongly correlated spectral variables
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: instrument makers and planetary missions (calibration samples are costly), pharmaceutical firms validating models
- state: stalled
- worth: speculative: avoids over-fitted models and wasted calibration campaigns; planetary-instrument calibration sets are small by necessity (S4)
- model: designed
- obstacles: S4 says minimum sample sizes "remain overwhelmingly absent in chemometrics" and borrows criteria that assume independent predictors; spectral variables are highly collinear, so the borrowed criteria are a first step only (S4, and my reading). A design-of-experiments and mathematics question
- practice: convenience calibration sets; cross-validation after the fact (S4)
- math: sample-size formulas for latent-variable regression with a given number of components, noise level and spectral correlation structure, with proved bounds on optimism (the gap between fitted and true error)
- mark: in source
- source: S4

### V: A validation protocol and benchmark for spectral models (including neural networks) under which a model's score predicts its performance on a new instrument, season or batch
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: chemometrics groups, industry buyers of spectral sensors
- state: works at toy scale
- worth: speculative: ends the situation in which reviews find "mutually incompatible conclusions regarding nearly every major design decision" (S2)
- model: fitted
- obstacles: the stated causes are incomplete reporting, random splits that hide batch and instrument structure, application-led studies and no common benchmark (S2); the dairy competition (S5) found model ranking depends on the trait. A design of evaluation, mostly organisational, with a statistical core
- practice: random splits and cross-validation; occasional competitions (S5)
- math: a test-design result: split constructions whose score is an unbiased estimate of deployment error under a stated class of shifts
- mark: in source
- source: S2

### V: A spectrometer built to a tolerance specification derived from a model, so that one calibration works on every unit without transfer algorithms, with the specification stated before the instrument is built
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: makers of low-cost and process spectrometers deploying hundreds of units
- state: works at cost
- worth: speculative: S6 says per-instrument calibration is "too time and labor consuming" when many units are deployed
- model: designed
- obstacles: S6 (a vendor paper) shows direct cross-unit transfer for one product line and attributes it to hardware design, but gives no general rule for the tolerance on wavelength scale and line shape; S7's summary says low-cost units give less precise models and wavelength-scale mismatch is a major cause of transfer failure. Design question; evidence from a vendor, not independent
- practice: calibration transfer algorithms that need shared samples; direct transfer on one hardware line (S6, S7)
- math: a sensitivity bound from hardware errors (wavelength shift, line-shape change, noise) to the error of a regression model, giving a tolerance specification for a stated cross-unit error; the regression vector itself determines the sensitivity
- mark: in source
- source: S6

### V: Quantitative elemental analysis by laser-induced plasma without matrix-matched standards (calibration-free), using a plasma model whose validity is checked on each shot
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: space missions, mining, scrap sorting, forensics and any field use where standards cannot be carried
- state: stalled
- worth: speculative: S4 shows the Mars instruments (ChemCam, SuperCam) rely on regression models calibrated on standards, where "generating data remains a laborious and expensive process"
- model: designed
- obstacles: S4 states the dependence on calibration sets; the idea of replacing regression by a plasma-physics model is from my memory, not the pages read. From memory the model needs the plasma to be in local thermodynamic equilibrium and optically thin, which fails in practice (self-absorption, matrix effects, fast changing plasma); the missing piece is a check that tells when the model applies. Physics partly, design of the check
- practice: regression on standards; partial least squares and independent component models (S4)
- math: a test, computable from each spectrum, that certifies local equilibrium and absence of self-absorption, with an error bound on composition when it passes
- mark: own
- source: S4

### V: A pocket spectrometer that reads the composition of any food or the identity of a drug tablet reliably across varieties, storage and temperature, from a model of how light scatters in the sample rather than a calibration per product
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: consumers, regulators checking counterfeit drugs, food processors
- state: stalled
- worth: speculative: handheld units cost under 500 dollars (S7 summary) and the consumer case is claimed to be coming, not shown
- model: designed
- obstacles: S7's summaries say models are specific to the type of food and its storage conditions, need large data sets, transfer between units is limited, and low-cost units give less precise models; I did not retrieve accuracy figures for a consumer scanner and cannot say whether any consumer product was withdrawn. The physics-model route (radiative transfer in scattering media) is my own suggestion. Design question plus physics of scatter
- practice: per-product calibrations with benchtop instruments (S7)
- math: an inverse radiative-transfer result that separates absorption from scattering in diffuse reflectance with a proved identifiability condition
- mark: own
- source: S7

### V: A statement, for a given spectral regression problem and a given amount of data, of which model family is likely to be best, so that practitioners stop choosing by trial and by selective citation
- topic: CHEM.analytical.chemometrics-and-calibration
- wants: practitioners across food, pharma and agriculture
- state: works at toy scale
- worth: speculative: S5 found the ranking of six top entries trait-dependent in one competition; S2 says design advice in the literature is contradictory
- model: fitted
- obstacles: S2 argues the contradictions are explained by data size, shift risk and validation, and gives a decision table; the table is a literature synthesis, not a tested rule; S5 shows trait dependence. Mostly empirical; weak target for mathematics
- practice: competitions and decision matrices (S2, S5)
- math: none seen
- mark: in source
- source: S2

## Impressions
Two things stand out. First, identifiability is the thread: curve resolution has no unique answer in general (S1), a calibration cannot see an interferent inside its own span (my memory, leaf 3), and conformal intervals need exchangeability (S3). Each is a precise mathematical statement about what can and cannot be learned from the recorded data, and in each the answer might be "record different data", which makes the design of the measurement the decisive choice. Second, S2 and S5 suggest that much of the neural-network work is an evaluation problem: random splits hide failure on new instruments. The strongest leaves are the unique decomposition under shifts and the shift-robust prediction intervals. Surprise: the vendor paper (S6) shows instrument-to-instrument transfer from hardware design alone for one product line, which contradicts my assumption that transfer needs an algorithm; but it is one vendor and I could not test it. A mathematical result would be decisive for the first, fourth and fifth leaves, and clearly not for the model-choice leaf.

## Not covered
Process monitoring with latent-variable control charts, multiblock data fusion, hyperspectral imaging, metabolomics normalisation, variable selection theory, sensor-array calibration (held under chemical sensors) and the spectral transfer topic already held (V-570). I did not open the tutorial references on rotational ambiguity named in the search result. I used two of four web searches.
