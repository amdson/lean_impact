# MED.imaging: Medical imaging and diagnostics (value pass)

## Before reading
Medical imaging builds machines (magnetic resonance scanners, computed tomography (CT) scanners, ultrasound, positron emission tomography (PET), microscopes for tissue slides, endoscopes) and the software that turns raw measurements into pictures and diagnoses. The pictures are solutions of inverse problems: the machine measures something related to the body by a known physical model, and software recovers the body. Money lies in scan time (a scanner costs 1 to 3 million dollars and each minute saved is capacity), in dose and contrast agent avoided, in access (scanners are absent from much of the world), and in diagnostic errors. The imaging market is on the order of tens of billions of dollars per year (rough, not verified here). Stalled or laboratory-only capabilities I can think of, by topic. Magnetic resonance: fingerprinting (one scan giving quantitative tissue numbers that are the same on every scanner); low-field portable scanners used outside shielded rooms; scans in a few minutes with a guarantee that nothing is hallucinated; sequences designed rather than tuned by hand. CT: very low-dose or few-view CT with proven reconstruction; photon-counting spectral CT with exact material maps. Ultrasound: speed-of-sound and full waveform imaging of the breast (a safe cheap screening alternative to mammography); handheld devices that guide a novice. Nuclear: quantitative total-body PET with the same numbers on any scanner; reconstruction with proven accuracy; lower radioactive dose. Digital pathology: slides that look and measure the same at every lab despite stain differences. Machine learning for diagnosis: models that keep their accuracy at a new hospital, with a proven bound on failure when the scanner changes. Optical: diffuse optical tomography (deep optical imaging) and endoscopy that sees under the surface.

## Sources
Network note: in the first step only web search worked, so the first draft rested on search summaries. After the network was widened, a second step read six pages (S1, S3, S4, S5, S7 and the new S9; the part read is stated on each line). S2, S6 and S8 remain search summaries only, so the CT, digital pathology and optical imaging leaves are the least checked. Note that the first draft named the wrong paper for S1: the page read is the Hsieh and Svalbe review, not Poorman.
- S1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7754037 (Hsieh and Svalbe, 2020, magnetic resonance fingerprinting from evolution to clinical applications; read through the Europe PMC text) | read in full: mostly (abstract, the section on repeatability, phantoms, standards and acceptance, the future and the conclusion read in full; the technique sections skimmed); the Radiology editorial and PMC7846281 are search summaries only | slow translation from technical barriers (pulse sequences, reconstruction), little data on repeatability and reproducibility, small studies only; field-dependent T1 variation up to 24 percent in prostate; need standard validation. Mixed design and standardisation. Second step, which weakens the first draft: in a phantom measured over 34 days the fingerprinting estimates varied by under 5 percent (under 8 percent for short T2); in vivo repeatability coefficients of variation were under 8 percent (T1) and 14 percent (T2) in brain, and 3 to 4 percent and 5 to 7 percent in breast, so numbers are fairly stable already; what remains, in the authors' words, is that all studies were small, 1 percent consistency is "still some way" off, existing phantoms (American College of Radiology) were not designed for quantitative work, and standard system phantoms with traceable components, large healthy cohorts and site accreditation are needed. These are standardisation and design questions more than mathematical ones | new leaves: 1 (plus 1 in second step)
- S2 | https://arxiv.org/pdf/2211.01159, https://arxiv.org/pdf/2011.14842, https://arxiv.org/pdf/2602.02713, https://arxiv.org/pdf/1701.03396 (spectral and sparse-view CT) | read in full: no | reconstruction cost with many energy channels; sparse and limited-angle data give artifacts; no formal guarantees found; detector pile-up, scatter, resolution and dose efficiency still open. Reconstruction design plus hardware | new leaves: 1
- S3 | https://arxiv.org/pdf/2102.00755 (Lucka, Perez-Liva, Treeby, Cox, high resolution 3D ultrasonic breast imaging by time-domain full waveform inversion) | read in full: partly (abstract, introduction, the discussion and outlook and the conclusions read in full; derivations skimmed); arXiv 1501.00021 is a search summary only | cost of solving the wave equation many times per iteration; cheaper ray methods lose detail; hardware and computing now making clinical translation possible. Computation design. Second step, which partly overturns the first draft: the authors name three challenges (a huge memory footprint, thousands of wave simulations per image run for days on clusters, and slow convergence to local minima) and report that their combination of time-reversal gradients, source encoding and a multigrid scheme obtains a 0.5 millimetre 3D image on a single graphics card in under 24 hours; but it is a simulation study with idealised transducers, the cost is "still too high for screening", though it "may already fit" diagnosis and therapy planning, and realistic transducer models and real scanner data (from the PAMMOTH scanner under development) are future work | new leaves: 1 (plus 1 in second step)
- S4 | https://link.springer.com/article/10.1007/s00259-023-06299-w (Gu and Wu, quantitation of dynamic total-body PET; read through the Europe PMC text) | read in full: partly (the opportunities and challenges section and the conclusion read in full; the methods sections skimmed); the 2020 quantitative PET roadmap is a search summary only | different tracer arrival times in each organ mean one kinetic model does not fit all; large dynamic data; non-rigid, non-periodic motion and non-uniform resolution and noise "remain stubbornly in place"; goals aimed first at research laboratories. Design plus experiment. Second step: the authors list the image-derived input function from several blood pools, organ-dependent tracer delay, tissue-specific kinetics so "a single kinetic model may not be feasible", fast kinetics, noise that rises toward the ends of the long scanner, and huge data; they conclude "there is still a long way to fully understand and handle the complexities of total-body dynamics" | new leaves: 1
- S5 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12689012/ (systematic review of the generalisability of radiology AI; read through the Europe PMC text) | read in full: mostly (abstract, discussion, limitations, conclusion and recommendations read in full; methods and tables skimmed); arXiv 2411.05824 and 2102.08660 are search summaries only | models lose accuracy at new sites (specificity drop up to 24 percent in one systematic review); causes are differing patients, scanners, protocols; most studies single-site; heterogeneous workflows. Largely design (the model's training and validation). Second step, which tempers the first draft: the review found only 6 eligible studies (2022 to 2025), all retrospective; external AUC fell only modestly (median drop about 0.03) while specificity fell by up to about 24 percentage points; the authors blame domain shift (scanner, protocol, hospital), different disease rates, overfitting, under-specification (several models fit the training data but differ on new data) and poor calibration (overconfident outputs); multicentre training, generative-adversarial augmentation and clinical variables helped; they call for external validation on diverse cohorts, calibration analyses and monitoring after deployment | new leaves: 1 (plus 1 in second step)
- S6 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7575208/ and others (colour in whole slide imaging) | read in full: no | colour and stain differences not standardised; may harm reproducibility of image analysis; costs, standards and interoperability; non-technical barriers too. Mixed | new leaves: 1
- S7 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12549457/ (Kravchenko et al., low-field and portable MRI, European Radiology Experimental 2025; read through the Europe PMC text) | read in full: partly (abstract, the challenges and limitations section and the conclusions read in full; the clinical application sections skimmed); Kimberly et al. 2023 is a search summary only | signal-to-noise ratio is the main problem, field homogeneity nearly as serious for point-of-care; unshielded rooms are vulnerable to radio noise; reconstruction helps. Physics plus design. Second step: the authors say signal-to-noise ratio is proportional to field strength so low-field needs longer scans or reconstruction tricks; fat suppression gets harder (the fat-water frequency gap is about 220 hertz at 1.5 tesla and about 80 hertz at 0.55 tesla; the Dixon method is more robust); diffusion imaging on portable scanners was diagnostically adequate in only 27 percent of scans in one study; a 0.25 tesla upright scanner agreed with computed tomography only 50 percent for endoleak detection; cardiac imaging below 0.1 tesla is hard; low-field is today "a valuable adjunct" and may become stand-alone with further work | new leaves: 1 (plus 1 in second step)
- S8 | https://www.mdpi.com/2306-5354/12/6/650, https://arxiv.org/pdf/2101.11680 and patents on diffuse optical tomography | read in full: no | multiple scattering makes the inverse problem expensive and ill-posed (hours for finite-element 3D breast reconstruction in older work); analytical methods only for simple shapes; fibre coupling limits detector counts; depth limited to 1 to 2 millimetres for optical coherence tomography. Physics plus computation | new leaves: 1
- S9 | https://arxiv.org/pdf/2404.15692 (review of deep learning for accelerated and robust MRI reconstruction) | read in full: partly (abstract and introduction, the sections on tools and pulse-sequence frameworks, and the whole section on robustness challenges read; the method sections skimmed) | models trained on one scanner, protocol or sampling scheme are sensitive to distribution shifts (the 2019 fastMRI challenge entries, and trained and untrained networks alike); the organisers of the second fastMRI challenge found that many top models hallucinated false realistic features not caught by standard image-quality scores, and that hallucinations could turn abnormal structures into normal-looking ones; the authors say "the best strategy" now is for radiology experts to check the images; worst-case robustness is an open issue and there is a trade-off between robustness and performance; a local-constraint method with a proved convergence guarantee is cited; a hardware-independent pulse-sequence framework (Pulseq) with spin physics simulation already exists. Design and theory | new leaves: 2

## Value leaves
### V: Quantitative magnetic resonance scans that give the same tissue numbers on any scanner, from one short scan (fingerprinting made routine)
- topic: MED.imaging.magnetic-resonance-imaging
- wants: radiologists; drug trials and screening programmes needing numbers; patients
- state: works at toy scale (phantom variation under 5 percent over 34 days and in vivo variation of a few percent in small studies; no routine use; S1)
- worth: speculative: MRI is about one in every few imaging exams; making scans quantitative would allow earlier detection by number rather than by eye and cut repeat scans (S1, no figure)
- model: designed (the sequence is a programmed series of pulses; the signal follows the Bloch equations, the exact equations of magnetic moments)
- obstacles: second step (S1, read in part): repeatability is already fairly good in small studies, so the first draft's "no evidence" is too strong; what remains is larger studies, 1 percent consistency, standard traceable phantoms, accreditation of sites, and a pragmatic definition of relaxation times where tissues relax in several components (standards and design more than mathematics); field-strength dependence of tissue values (physics)
- practice: qualitative weighted images read by eye; a few quantitative mapping sequences tuned per site
- math: a pulse-sequence design theory that proves identifiability of tissue parameters from the pulse series under hardware imperfections, and a bound on the variation between scanners
- mark: in source
- source: S1

### V: Brain and body MRI scanners that work in a normal room, with no shielding, using a light low-field magnet, with image quality good enough to replace a hospital scanner for common questions
- topic: MED.imaging.magnetic-resonance-imaging
- wants: emergency departments, intensive care, neonatal units, low-income countries
- state: works at cost (commercial portable scanners exist; image quality lower than high-field)
- worth: speculative: most of the world's population lives where a high-field scanner is not within reach; a bedside scan for stroke or bleeding is worth lives saved per hour (own statement)
- model: designed (physics of the magnet and coils is exact) with learned reconstruction
- obstacles: signal-to-noise ratio scales with field strength so low field needs long scans or reconstruction tricks (S7, physics); fat suppression gets harder (about 80 hertz fat-water gap at 0.55 tesla versus about 220 at 1.5 tesla; S7); portable diffusion imaging adequate in only 27 percent of scans in one study (S7); radio-frequency noise from the room (search summary, design: noise estimate and subtraction); S7 judges low-field today a valuable adjunct that may become stand-alone
- practice: noise cancellation coils plus deep-learning reconstruction tuned for each device
- math: a reconstruction method for undersampled low-signal data with a proved error bound and a calibration scheme for field inhomogeneity
- mark: in source
- source: S7

### V: CT scans at a small fraction of the present radiation dose, using few views or low photon counts, with reconstructions that provably contain no invented structures
- topic: MED.imaging.computed-tomography-and-x-ray
- wants: patients (especially children and those scanned repeatedly), hospitals, screening programmes
- state: works at toy scale (learned reconstructions look good, but come with no guarantee, S2)
- worth: about 80 million CT scans a year are done in the United States (a widely quoted figure, not verified here); dose cuts of several times would reduce the small cancer risk per scan; screening programmes would be cheaper to justify
- model: designed (X-ray transport is a known linear model) with learned priors
- obstacles: sparse or limited-angle data are mathematically under-determined, giving artifacts (S2, design); no formal guarantees for learned methods (S2); photon-counting detector issues (physics and engineering)
- practice: iterative reconstruction with total variation penalties; dose set by experience; learned denoisers with human review
- math: a recovery guarantee, for example a certified error bound for a reconstruction from sparse or limited-angle data under a stated image class, or a method that flags with proof which regions of the image are not determined by the data
- mark: in source
- source: S2

### V: Ultrasound scans of the breast that give a full 3D speed-of-sound picture, as a cheap, radiation-free screening scan
- topic: MED.imaging.ultrasound
- wants: women in breast screening programmes, especially with dense breasts where mammography is weak; health systems
- state: works at toy scale (S3, second step: a 3D 0.5 millimetre simulated image in under 24 hours on one graphics card; no real-data clinical use yet, scanner prototype under development; cost still too high for screening)
- worth: speculative: mammography screening reaches tens of millions of women yearly; a cheaper non-radiation scan could widen it (own, no source figure)
- model: designed (the acoustic wave equation is the model of the machine)
- obstacles: second step (S3, read in part): the authors name memory footprint, thousands of wave simulations per image and slow convergence or local minima; their time-reversal gradient, source encoding and multigrid methods remove much of it in simulation, so cost is no longer the sole barrier; what remains is realistic transducer models, real-scanner data, density and attenuation reconstruction, and further speed for screening (computation design plus experiment); ray methods are cheap but blur detail (search summary)
- practice: handheld B-mode ultrasound read by experts; research ultrasound tomography rings
- math: a fast solver for wave-equation inversion with convergence guarantee (avoiding local minima, the known failure of full waveform inversion at low frequencies), or a certified surrogate model
- mark: in source
- source: S3

### V: Total-body PET scans that give blood flow and metabolism numbers per organ that agree across scanners and centres
- topic: MED.imaging.nuclear-and-molecular-imaging
- wants: cancer and neurology centres; drug developers; patients monitored for treatment response
- state: works at toy scale (total-body scanners exist; dynamic quantification at research level, S4)
- worth: speculative: drug development trials use imaging response measures; reliable numbers can shorten trials by cutting patient counts (own estimate)
- model: fitted (the kinetic models are compartment models whose structure is chosen for each tracer and organ)
- obstacles: one kinetic model does not suit all organs (S4, design of model selection); non-rigid motion, non-uniform resolution and noise (S4 roadmap, physics and design); data volume
- practice: static uptake values read by eye; research-only kinetic analysis
- math: a model-selection and identifiability theory with proven bias bounds for kinetic parameters estimated from noisy dynamic scans of moving organs
- mark: in source
- source: S4

### V: A diagnostic imaging model that keeps its accuracy at every new hospital, scanner and patient group, with an advance bound on how much it can fail when the scanner changes
- topic: MED.imaging.machine-learning-for-image-based-diagnos
- wants: hospitals, regulators, patients; radiology AI makers
- state: works at cost (second step: S5 finds external AUC falls only modestly, median about 0.03, while specificity falls up to about 24 percentage points, in only six studies; deployments need local validation)
- worth: radiology AI is a market of billions of dollars a year (rough, not verified); the main barrier named in S5 is generalisation across sites, with the specificity loss (more false alarms) the main cost
- model: fitted (trained from data), with a designed validation layer
- obstacles: differences in patients, disease rates, scanner hardware and protocols (S5); overfitting, under-specification and poor calibration of outputs (S5, read); all six reviewed studies retrospective, none prospective (S5); workflow variety. Design questions about the training and validation procedure, not physics
- practice: external validation on a few sites; retraining per hospital; surveillance after deployment recommended by a framework paper
- math: a transfer guarantee that bounds error under a defined family of scanner and protocol changes (invariance by design, not by data), and a statistical test with proven power to detect drift after deployment
- mark: in source
- source: S5

### V: A digital pathology slide whose colours and measurements are identical across labs, whatever the stain batch or scanner, so analysis algorithms transfer
- topic: MED.imaging.digital-pathology
- wants: pathology labs, drug trials, AI makers
- state: stalled (colour standardisation named as one of the most important unresolved issues in a 2020 review, S6)
- worth: speculative: cancer pathology slides are the basis of most cancer treatment decisions; unified digital slides enable remote reading across a region (own statement)
- model: fitted (stain colour is a result of chemistry and scanner response modelled from images)
- obstacles: stain variability and scanner colour response (S6, partly physics and chemistry, partly standardisation design); costs, interoperability and standards (S6, non-technical)
- practice: per-lab colour normalisation algorithms and re-calibration to each pathologist's preference
- math: a stain-invariant representation with proved invariance to the family of staining and scanner transformations
- mark: in source
- source: S6

### V: Deep optical imaging of tissue (diffuse optical tomography) that gives a stable 3D map of blood and oxygen in the breast or brain, bedside and without radiation
- topic: MED.imaging.endoscopy-and-optical-imaging
- wants: breast cancer imaging, neonatal brain monitoring, tumour response monitors
- state: stalled (research since the 1990s; no routine clinical standard; optical coherence tomography succeeded but only to 1 to 2 millimetres of depth)
- worth: speculative: a cheap, non-radiation, bedside blood-oxygen map has a large possible use but I found no market figure
- model: designed (light diffusion equation) but the inverse problem is ill-posed
- obstacles: multiple scattering, ill-posed inverse problem (S8, physics and mathematics); slow forward solves (S8, computation design); fibre coupling limit on detector counts (S8, engineering)
- practice: research systems; coarse contrast images; hybrid with other modalities
- math: an inversion method with proved stability and resolution limits, and a fast forward solver with an error bound
- mark: in source
- source: S8

### V: A pulse sequence designed by computation, with proved safe radio-frequency heating limit and image quality, instead of tuned by an expert at each scanner
- topic: MED.imaging.magnetic-resonance-imaging
- wants: scanner makers, hospital physicists
- state: works at cost (optimal control used in research; most sequences tuned by hand and by trial)
- worth: speculative: scan time and safety limits are the main costs; a design that guarantees limits would reduce testing time on each new scanner
- model: designed (Bloch equations are exact)
- obstacles: nonconvex design problem; hardware imperfections (design); heating limits (physics with design); second step (S9): the vendor-specific prototyping environments are named as the main obstacle to reproducing complex sequences across scanners, and a hardware-independent framework (Pulseq) with spin-physics simulation already exists, so portability is partly done while certified design is not
- practice: vendor sequences tuned over years; protocol adjusting by technologists; Pulseq prototyping in research
- math: a certified sequence design with robust bounds on image contrast under field and coil errors
- mark: own
- source: prior

### V: Accelerated MRI reconstruction that cannot invent or hide structures, with a stated bound on what the data leave undetermined
- topic: MED.imaging.magnetic-resonance-imaging
- wants: radiologists; scanner makers; patients who would get shorter scans
- state: works at toy scale (learned reconstruction is fast and sharp but untrusted; S9)
- worth: speculative: shorter scans mean more patients per scanner and fewer repeats; trust is the gate
- model: designed (the measurement model is exact) with a learned image prior
- obstacles: S9 (read): many top models in the second fastMRI challenge hallucinated realistic false features that standard image-quality scores missed, and abnormal structures could be turned into normal-looking ones; the best current defence is expert checking; robustness trades against performance; distribution shift (scanner, protocol, sampling pattern) is a main cause; a method with a local constraint and a proved convergence guarantee exists but not a guarantee about content. Design and theory
- practice: radiologists inspect reconstructions; image-quality scores such as SSIM
- math: a certified error or uncertainty bound at the level of image regions (for example, a region-wise posterior bound or a hallucination map with proved coverage) for undersampled reconstruction
- mark: in source
- source: S9

### V: A diagnostic model that knows when it does not know, with calibrated confidence that holds at a new hospital and a rule to hand the case to a human
- topic: MED.imaging.machine-learning-for-image-based-diagnos
- wants: hospitals, regulators, radiologists
- state: works at toy scale (ensembling and Monte Carlo dropout improve calibration in studies; S5)
- worth: speculative: much of the cost of generalisation failure is specificity loss (false alarms, S5); good abstention would limit it
- model: fitted
- obstacles: deep networks are overconfident on unseen data (S5); under-specification (many models fit the same data and disagree on new data, S5); no prospective studies (S5)
- practice: ensembles and dropout in research; external validation before use
- math: distribution-free guarantees (such as conformal prediction coverage) that hold under a stated class of scanner or population shift
- mark: in source
- source: S5

### V: Wave-equation breast ultrasound imaging that works on real scanner data, with realistic sensor models, not only in simulation
- topic: MED.imaging.ultrasound
- wants: breast imaging centres; developers of ultrasound tomography scanners (a prototype, PAMMOTH, is under development, S3)
- state: works at toy scale (simulation with idealised transducers, S3)
- worth: speculative: diagnosis and therapy planning first, screening later (S3: cost still too high for screening)
- model: designed (wave equation) but real sensors and tissue are not ideal
- obstacles: realistic transducer models; density and attenuation reconstruction; experimental phantoms, volunteers and patients still to be done (all named as future work in S3); speed for screening (S3)
- practice: simulation studies only
- math: stability and convergence results for full waveform inversion with model mismatch in transducer response and noise
- mark: in source
- source: S3

### V: A traceable reference standard for quantitative MRI (phantoms and site accreditation), so tissue relaxation times can be used as biomarkers across vendors
- topic: MED.imaging.magnetic-resonance-imaging
- wants: drug trials, radiology departments, scanner makers
- state: works at toy scale (a standard system phantom with traceable components was recommended, S1; accreditation not established)
- worth: speculative: a gate for all quantitative MRI, including fingerprinting
- model: designed (the phantom and measurement protocol)
- obstacles: existing phantoms were built for qualitative work and not monitored for long-term stability; accreditation; large cohort benchmarks (S1, standards, not mathematical)
- practice: per-site calibration; small multi-site studies
- math: none seen beyond measurement uncertainty analysis
- mark: in source
- source: S1

### V: Diffusion-weighted and fat-suppressed imaging at low field on portable scanners, good enough for stroke and tumour questions
- topic: MED.imaging.magnetic-resonance-imaging
- wants: emergency and intensive care units; places without high-field scanners
- state: works at toy scale (only 27 percent of portable diffusion scans were diagnostically adequate in one study; S7)
- worth: speculative: stroke and infection decisions at the bedside
- model: designed (physics of the sequence) with learned reconstruction
- obstacles: electromagnetic interference and hardware limits (S7, design and physics); smaller fat-water frequency gap (physics); acceleration-related artifacts in learned reconstruction (S7)
- practice: sequence and coil tuning; Dixon fat-water separation as workaround (S7)
- math: reconstruction with proved noise and artifact bounds for low-signal diffusion data
- mark: in source
- source: S7

## Impressions
Second-step changes: the fingerprinting leaf was weakened (repeatability is already good in small studies and the remaining barrier is standards); the breast ultrasound leaf was partly overturned (a 24-hour single-graphics-card inversion in simulation); the diagnostic AI leaf was tempered (the average accuracy drop between hospitals is small, the loss is in specificity); new in this step is the stronger and better-sourced hallucination leaf in accelerated MRI, where the field's own review says the best defence today is a human checking the picture. Imaging has many inverse problems with exact forward models (Bloch equations, X-ray transport, wave equation, diffusion equation), which suits this project's taste. The strongest leaves are those where a guarantee would turn a promising laboratory technology into a trusted one: CT reconstruction without invented structures, magnetic resonance fingerprinting that is the same on every scanner, and wave-equation inversion for breast ultrasound. The machine learning leaf matters most economically, but there the model is fitted and the transfer guarantee needs a model of how scanners differ, which is partly an empirical question. The digital pathology leaf is a lab-to-lab standardisation problem with a smaller mathematical core. Where testing already delivers most of the benefit: standard CT and MRI protocols, which are well validated; the weak case for a guarantee is routine imaging, the strong case is new, undersampled or low-dose modes where no one yet trusts the output.

## Not covered
In the second step six pages were read at least in part (S1, S3, S4, S5, S7, S9; none entirely, the sections read are named on each line). S2 (CT), S6 (digital pathology) and S8 (optical) are still search summaries only. Eight searches were run in the first step, all aimed at what has not worked or remains hard; the second step used no new search for imaging. Not covered: contrast-agent-free imaging, X-ray phase-contrast imaging, ultrasound hardware, interventional imaging, mammography tomosynthesis in detail, photoacoustic imaging, and regulatory frameworks. Market and patient figures are from memory unless a source is named.
