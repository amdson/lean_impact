# MED.imaging: Medical imaging and diagnostics (value pass)

## Before reading
Medical imaging builds machines (magnetic resonance scanners, computed tomography (CT) scanners, ultrasound, positron emission tomography (PET), microscopes for tissue slides, endoscopes) and the software that turns raw measurements into pictures and diagnoses. The pictures are solutions of inverse problems: the machine measures something related to the body by a known physical model, and software recovers the body. Money lies in scan time (a scanner costs 1 to 3 million dollars and each minute saved is capacity), in dose and contrast agent avoided, in access (scanners are absent from much of the world), and in diagnostic errors. The imaging market is on the order of tens of billions of dollars per year (rough, not verified here). Stalled or laboratory-only capabilities I can think of, by topic. Magnetic resonance: fingerprinting (one scan giving quantitative tissue numbers that are the same on every scanner); low-field portable scanners used outside shielded rooms; scans in a few minutes with a guarantee that nothing is hallucinated; sequences designed rather than tuned by hand. CT: very low-dose or few-view CT with proven reconstruction; photon-counting spectral CT with exact material maps. Ultrasound: speed-of-sound and full waveform imaging of the breast (a safe cheap screening alternative to mammography); handheld devices that guide a novice. Nuclear: quantitative total-body PET with the same numbers on any scanner; reconstruction with proven accuracy; lower radioactive dose. Digital pathology: slides that look and measure the same at every lab despite stain differences. Machine learning for diagnosis: models that keep their accuracy at a new hospital, with a proven bound on failure when the scanner changes. Optical: diffuse optical tomography (deep optical imaging) and endoscopy that sees under the surface.

## Sources
Network note: only web search worked in this session. WebFetch could not resolve hosts and curl through the proxy returned 403 for every site except raw.githubusercontent.com. No page was read in full; all lines below come from search summaries. The "what is stopping it" lines are therefore second-hand.
- S1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7754037 (Poorman and colleagues, 2020 review of magnetic resonance fingerprinting), the Radiology editorial at https://discovery-pp.ucl.ac.uk/10079310/9/Barkhof%20VoR%20radiol.2019191146.pdf, https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7846281/ | read in full: no | slow translation from technical barriers (pulse sequences, reconstruction), little data on repeatability and reproducibility, small studies only; field-dependent T1 variation up to 24 percent in prostate; need standard validation. Mixed design and standardisation | new leaves: 1
- S2 | https://arxiv.org/pdf/2211.01159, https://arxiv.org/pdf/2011.14842, https://arxiv.org/pdf/2602.02713, https://arxiv.org/pdf/1701.03396 (spectral and sparse-view CT) | read in full: no | reconstruction cost with many energy channels; sparse and limited-angle data give artifacts; no formal guarantees found; detector pile-up, scatter, resolution and dose efficiency still open. Reconstruction design plus hardware | new leaves: 1
- S3 | https://arxiv.org/pdf/2102.00755, https://arxiv.org/pdf/1501.00021 (ultrasound waveform inversion for breast) and others | read in full: no | cost of solving the wave equation many times per iteration; cheaper ray methods lose detail; hardware and computing now making clinical translation possible. Computation design | new leaves: 1
- S4 | https://link.springer.com/article/10.1007/s00259-023-06299-w (total-body dynamic PET), https://lirias.kuleuven.be/bitstream/123456789/667627/2/Quantitative_PET_roadmap_PMB2020.pdf | read in full: no | different tracer arrival times in each organ mean one kinetic model does not fit all; large dynamic data; non-rigid, non-periodic motion and non-uniform resolution and noise "remain stubbornly in place"; goals aimed first at research laboratories. Design plus experiment | new leaves: 1
- S5 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12689012/, https://arxiv.org/pdf/2411.05824, https://arxiv.org/pdf/2102.08660 (generalisation of radiology AI) | read in full: no | models lose accuracy at new sites (specificity drop up to 24 percent in one systematic review); causes are differing patients, scanners, protocols; most studies single-site; heterogeneous workflows. Largely design (the model's training and validation) | new leaves: 1
- S6 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7575208/ and others (colour in whole slide imaging) | read in full: no | colour and stain differences not standardised; may harm reproducibility of image analysis; costs, standards and interoperability; non-technical barriers too. Mixed | new leaves: 1
- S7 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12549457/, https://link.springer.com/article/10.1186/s41747-025-00638-2, Kimberly et al. Nature Reviews Bioengineering 2023 (low-field MRI) | read in full: no | signal-to-noise ratio is the main problem, field homogeneity nearly as serious for point-of-care; unshielded rooms are vulnerable to radio noise; reconstruction helps. Physics plus design | new leaves: 1
- S8 | https://www.mdpi.com/2306-5354/12/6/650, https://arxiv.org/pdf/2101.11680 and patents on diffuse optical tomography | read in full: no | multiple scattering makes the inverse problem expensive and ill-posed (hours for finite-element 3D breast reconstruction in older work); analytical methods only for simple shapes; fibre coupling limits detector counts; depth limited to 1 to 2 millimetres for optical coherence tomography. Physics plus computation | new leaves: 1

## Value leaves
### V: Quantitative magnetic resonance scans that give the same tissue numbers on any scanner, from one short scan (fingerprinting made routine)
- topic: MED.imaging.magnetic-resonance-imaging
- wants: radiologists; drug trials and screening programmes needing numbers; patients
- state: works at toy scale (small studies at a few centres; no routine use)
- worth: speculative: MRI is about one in every few imaging exams; making scans quantitative would allow earlier detection by number rather than by eye and cut repeat scans (S1, no figure)
- model: designed (the sequence is a programmed series of pulses; the signal follows the Bloch equations, the exact equations of magnetic moments)
- obstacles: suitable 3D pulse sequences and reconstruction methods missing (S1, design); no repeatability and reproducibility evidence beyond small studies (S1, experiment and standards); field-strength dependence of tissue values (S1, physics)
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
- obstacles: signal-to-noise ratio and magnet field uniformity (S7, physics plus design); radio-frequency noise from the room (S7, design: noise estimate and subtraction)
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
- state: works at toy scale (research systems and 3D reconstructions in papers; not in routine screening)
- worth: speculative: mammography screening reaches tens of millions of women yearly; a cheaper non-radiation scan could widen it (own, no source figure)
- model: designed (the acoustic wave equation is the model of the machine)
- obstacles: each reconstruction step solves the wave equation many times; cost is the main barrier (S3, computation design); ray methods are cheap but blur detail (S3); clinical validation (experiment)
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
- state: stalled (models lose accuracy outside the building where they were trained: specificity falls up to 24 percent in one systematic review, S5; most deployments need local checks)
- worth: radiology AI is a market of billions of dollars a year (rough, not verified); the main barrier named in the sources is generalisation across sites (S5)
- model: fitted (trained from data), with a designed validation layer
- obstacles: differences in patients, disease rates, scanner hardware and protocols (S5); mostly single-site studies and no ongoing monitoring (S5); workflow variety (S5). Design questions about the training and validation procedure, not physics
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
- obstacles: nonconvex design problem; hardware imperfections (design); heating limits (physics with design)
- practice: vendor sequences tuned over years; protocol adjusting by technologists
- math: a certified sequence design with robust bounds on image contrast under field and coil errors
- mark: own
- source: prior

## Impressions
Imaging has many inverse problems with exact forward models (Bloch equations, X-ray transport, wave equation, diffusion equation), which suits this project's taste. The strongest leaves are those where a guarantee would turn a promising laboratory technology into a trusted one: CT reconstruction without invented structures, magnetic resonance fingerprinting that is the same on every scanner, and wave-equation inversion for breast ultrasound. The machine learning leaf matters most economically, but there the model is fitted and the transfer guarantee needs a model of how scanners differ, which is partly an empirical question. The digital pathology leaf is a lab-to-lab standardisation problem with a smaller mathematical core. Where testing already delivers most of the benefit: standard CT and MRI protocols, which are well validated; the weak case for a guarantee is routine imaging, the strong case is new, undersampled or low-dose modes where no one yet trusts the output.

## Not covered
No page was read in full because every web host except GitHub was blocked; all source lines are from search summaries. Eight searches were run, all aimed at what has not worked or remains hard. Not covered: contrast-agent-free imaging, X-ray phase-contrast imaging, ultrasound hardware, interventional imaging, mammography tomosynthesis in detail, photoacoustic imaging, and regulatory frameworks. Market and patient figures are from memory unless a source is named.
