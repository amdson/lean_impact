# PHYS.astro: Astronomy and space science (value pass)

## Before reading
This subfield builds and runs designed systems of several kinds: spacecraft trajectories and mission plans (orbital mechanics), the software that tracks satellites and debris and decides when to manoeuvre (space situational awareness), telescopes with their control loops (adaptive optics, which reshapes a deformable mirror a thousand times a second to cancel atmospheric blur), radio interferometers that turn the signals of many antennas into images, gravitational-wave detectors with their search and inference pipelines, and large simulations of the universe. Economic value is concentrated in orbit: satellites are worth hundreds of billions of dollars, and one source below says the human work of avoiding collisions is becoming unsustainable. The rest of the value is scientific. Before searching, this is what I thought was promised and stalled or toy-scale. Orbits and debris: automatic collision avoidance with a reliable decision rule when tracking data are poor; a catalogue that includes the roughly one million objects of 1 to 10 cm that cannot be tracked. Mission design: automatic global design of multi-flyby low-thrust trajectories, now done by experts. Radio: calibration and imaging for the Square Kilometre Array scale with uncertainty. Gravitational waves: the "global fit" of tens of millions of overlapping signals for the space detectors LISA and Taiji. Telescopes: imaging Earth-like planets, which needs starlight suppression of about 10 to the minus 10. Cosmological simulation: galaxy and gas predictions that do not depend on parameters tuned to match observations. The note rests on five pages I opened and partly read (S1 to S5) and four search summaries (S6 to S9).

## Sources
- S1 | https://arxiv.org/pdf/2503.22555 (Pavanello and others, "CAMmary: A Review of Spacecraft Collision Avoidance Manoeuvre Design Methods", 2025) | read in full: abstract, introduction, conclusions; sections 2 to 6 (uncertainty propagation, methods, numerical comparison) not read | authors say about 35,000 objects above 10 cm are tracked and about 900,000 objects of 1 to 10 cm are hard to detect yet dangerous; planning, uploading and executing a manoeuvre has always been manual and needs many work hours and round-the-clock experts; SpaceX uses a collision-probability threshold of 10 to the minus 5 and about 12 manoeuvres per satellite per year; human-in-the-loop "will soon become unsustainable"; numerical methods are flexible but too heavy for onboard computers and analytical methods are fast but inflexible; four needs for autonomy are optimality, efficiency, reliability and robustness. Mix of design and coordination | new leaves: 2
- S2 | https://arxiv.org/pdf/2505.16500 (Du and others, "Towards Realistic Detection Pipelines of Taiji", 2026) | read in full: abstract, introduction (part), sections III.A (signal modelling and computation) and the global-fit challenge subsection; the data-challenge sections not read | authors say space-based data hold tens of millions of overlapping sources, global fitting searches about 100,000 parameters, prototype pipelines need weeks of computation and were tested on idealised data (equal-arm analytic orbits, simplified waveforms, mild overlap, Gaussian stationary noise with known spectrum); a single event needs more than a million template evaluations; they conclude "global fit remains the core challenge". Algorithm design question | new leaves: 2
- S3 | https://arxiv.org/pdf/2305.05489 (Roth, Arras, Reinecke, Perley, Westermann, Enßlin, "Bayesian radio interferometric imaging with direction-dependent calibration", 2023) | read in full: abstract and introduction; the algorithm, the Cygnus A demonstration and the conclusions section did not extract cleanly and are not read | authors say utilising the full potential of new instruments is a major challenge because of data size and the complexity of effects; direction-dependent antenna gains were traditionally ignored, which limits dynamic range; the common method splits the field of view into facets with piecewise constant gains; they demonstrate a joint imaging and calibration algorithm on one VLA dataset of Cygnus A. Algorithm and compute question | new leaves: 1
- S4 | https://arxiv.org/pdf/2205.05696 (Currie, Biller, Lagrange, Marois, Guyon and others, "Direct Imaging and Spectroscopy of Extrasolar Planets", 2023) | read in full: abstract, introduction and sections 2.1 to 2.3 (contrast requirements, wavefront control, starlight suppression); later sections on surveys and planets not read | authors say an Earth and a Jupiter at 10 parsecs need starlight removal better than 10 to the minus 10 and 10 to the minus 9, "well beyond the capabilities of current" instruments; measurement and temporal bandwidth errors set the contrast floor at the separations now searched, chromaticity and non-common-path errors also limit it; speckle control reaches 10 to the minus 7 to 10 to the minus 10 on laboratory testbeds but on the ground "remains challenging" because turbulence changes quickly. Mix of design and physics (atmosphere) | new leaves: 1
- S5 | https://arxiv.org/pdf/2309.17075 (Crain and van de Voort, "Hydrodynamical simulations of the galaxy population", 2023) | read in full: abstract, summary points and future issues; methods and results sections not read | authors say realistic galaxies are reproduced by calibrating ill-constrained subgrid feedback parameters, simulations "remain distantly removed from ab initio theory", subgrid physics dominates the systematic uncertainty, different feedback models give similar galaxy populations but very different gas flows so predictive power is limited, convergence of dense-gas properties can be poor, and inter-simulation consensus on circumgalactic gas is low. Physics model question (unresolved physics) | new leaves: 1
- S6 | search summaries only (conjunction analysis under uncertainty: arXiv 2503.20085, 2609.13428, 2512.22399, 2603.23552) | read in full: no (search summary) | summaries say the standard collision probability can underestimate risk when covariance is large, most conjunctions have fewer than ten data messages in the final week, and decision-making is a sequential choice of act now or wait for tracking | new leaves: 1
- S7 | search summaries only (low-thrust trajectories: arXiv 2508.02904, 2609.09515, 2508.02920) | read in full: no (search summary) | summaries say global optimality is hard because of many local optima, one method approaches global optimality only for a fixed flyby sequence, and cost grows quickly with the number of flyby sequences | new leaves: 1
- S8 | search summaries only (adaptive optics on extremely large telescopes: arXiv 1607.06496, 2407.13021, 2606.26895) | read in full: no (search summary) | summaries say ground systems reach about 10 to the minus 6 at 200 milliarcseconds, rocky-planet imaging may need ten times more actuators than the roughly 1500 now used, and the control region is about 0.4 arcseconds on extremely large telescopes | new leaves: 0 (supports the high-contrast leaf)
- S9 | search summaries only (radio imaging and LISA global fit: arXiv 1701.03689, 2201.12989, 2405.04690, 2611.17266) | read in full: no (search summary) | summaries say the ionosphere is a primary limit at low frequency and that GPU pipelines for LISA global fit exist but lack precession and eccentricity | new leaves: 0
- Two of the leaves (small debris catalogue, coordination of manoeuvres) lean on S1 only.

## Value leaves
### V: Satellite collision avoidance run end to end by computers, with manoeuvres that are fuel-optimal and robust to thruster and tracking errors
- topic: PHYS.astro.space-debris-and-orbit-tracking
- wants: operators of satellite constellations and single satellites; insurers; space agencies
- state: works at cost
- worth: S1: the process is manual and needs experts on call all day; one operator averages about 12 manoeuvres per satellite per year; the field calls the human-in-the-loop approach "soon unsustainable"; conference papers on the topic rose from 36 in 2021 to 93 in 2024. No dollar figure in S1.
- model: designed
- obstacles: S1: optimisation methods flexible enough for multiple conjunctions are too heavy for onboard computers; analytical methods are fast but cannot adapt; the four requirements (optimality, efficiency, reliability, robustness) are not all met by any one method; onboard decision-making is not realistic soon so ground-based systems are the best option. Design question; not physics.
- practice: operators plan manoeuvres by hand with tools such as NASA CARA and ESA CORAM; large constellations have automated parts (S1 notes the Starling and CREAM demonstrations are under way)
- math: a manoeuvre-design algorithm with a proof of optimality or bounded suboptimality under stated uncertainty, computable in milliseconds on board
- mark: in source
- source: S1

### V: A rule for deciding when to manoeuvre that is correct when tracking data are sparse and the position uncertainty is large
- topic: PHYS.astro.space-debris-and-orbit-tracking
- wants: space operators and regulators; conjunction analysts
- state: works at cost
- worth: speculative: unnecessary manoeuvres use fuel and shorten satellite lives, and missed ones risk collisions; no figure
- model: fitted
- obstacles: only search summaries (S6, not opened): the standard collision probability can understate risk when covariance is large, and most conjunctions are flagged within seven days with fewer than ten data messages, so the decision is a sequential act-or-wait choice. The covariance itself comes from sensors and orbit models, so part of this is measurement quality and not design.
- practice: fixed thresholds on collision probability (for example 10 to the minus 5) with human review
- math: a decision rule with proved risk bounds under epistemic uncertainty in the tracking data, for example sequential testing with a guarantee on the missed-collision rate
- mark: in source
- source: S6

### V: Automatic exchange and agreement of avoidance manoeuvres between different operators so that two satellites do not both dodge into each other
- topic: PHYS.astro.space-debris-and-orbit-tracking
- wants: constellation operators and national space agencies
- state: works at toy scale
- worth: speculative: no figure; benefit is fewer collisions and less duplicated fuel use
- model: designed
- obstacles: S1 mentions ESA's CREAM project aiming at a decision support system and "automated and secure exchange of spacecraft manoeuvre plans" and NASA's Starling; coordination between operators is mainly a matter of standards and agreements (coordination, not mathematics), though a protocol with proved safety when both parties act at once is a design question. I did not read how far either project has got.
- practice: operators telephone and email each other
- math: a distributed decision protocol with proved conflict-free outcomes under delays and lost messages
- mark: in source
- source: S1

### V: Resolving and fitting tens of thousands of overlapping gravitational-wave signals from the space detectors LISA and Taiji, in days rather than weeks and on realistic data
- topic: PHYS.astro.gravitational-wave-data-analysis
- wants: LISA and Taiji science collaborations; astrophysicists studying binary stars and massive black holes
- state: works at toy scale
- worth: speculative: the missions cost billions; failing to solve the global fit would degrade the science return. No figure in S2.
- model: designed
- obstacles: S2: the data are a mixture of tens of millions of overlapping sources with about 100,000 parameters to fit at once; sequential subtraction leaves residuals that bias later analyses; prototype pipelines need weeks and were tested only on idealised data; a search summary (S9, not opened) says missing about 1000 binaries biases other sources. Algorithm design question; the detector physics is known.
- practice: parallel-tempering and trans-dimensional Markov chain sampling on GPUs; local fits for sub-bands
- math: a sampling or inference scheme for a trans-dimensional model with proved convergence and cost scaling that is linear in source count, with a bound on bias from unresolved sources
- mark: in source
- source: S2

### V: Fast and accurate waveform models for long-duration, eccentric and precessing sources, accurate enough for the space detectors' strict requirements
- topic: PHYS.astro.gravitational-wave-data-analysis
- wants: gravitational-wave analysts for LISA, Taiji and third-generation ground detectors
- state: works at toy scale
- worth: speculative: no figure; accuracy of templates limits detection and parameter accuracy
- model: designed
- obstacles: S2: a single event needs more than a million template evaluations; templates must be accurate over months or years of signal; for massive black hole binaries higher harmonics and for white dwarf binaries eccentricity "would become non-negligible". Part of the problem is solving the equations of relativity accurately (physics theory), part is speed (design).
- practice: GPU-parallel waveform calculators and approximants such as IMRPhenom families
- math: reduced-order or surrogate waveform models with rigorous error bounds across the parameter space
- mark: in source
- source: S2

### V: Radio-telescope imaging at Square Kilometre Array scale that jointly calibrates antennas (including direction-dependent errors) and images the sky with trustworthy uncertainty maps
- topic: PHYS.astro.radio-astronomy-and-interferometric-imag
- wants: radio astronomers using LOFAR, MeerKAT, the SKA and similar arrays
- state: works at toy scale
- worth: speculative: the SKA costs billions; S3 says neglecting direction-dependent errors limits image quality and dynamic range
- model: designed
- obstacles: S3 says the data size and complexity of effects make full use hard; the standard method uses facets with piecewise constant gains; the authors' joint Bayesian algorithm was demonstrated on one VLA dataset (Cygnus A). A search summary (S9) says the ionosphere is the primary limit at low frequencies (physics, partly outside the model). Design and compute question; I did not read the cost of the method.
- practice: facet-based calibration with tools such as DDFacet and WSClean; compressed-sensing methods
- math: joint calibration and imaging with identifiability guarantees (when gains and sky can be separated) and algorithms that scale linearly with data volume
- mark: in source
- source: S3

### V: Imaging an Earth-like planet around a nearby Sun-like star, which needs starlight suppression of about one part in ten billion
- topic: PHYS.astro.telescopes-and-adaptive-optics
- wants: exoplanet astronomers; future space telescope and extremely large telescope programmes
- state: works at toy scale
- worth: speculative: finding life-bearing planets; the missions cost billions. No economic figure.
- model: designed
- obstacles: S4: the required contrast (about 10 to the minus 10 for an Earth at 0.1 arcsecond) is "well beyond the capabilities of current" instruments; laboratory testbeds reach 10 to the minus 7 to 10 to the minus 10 with speckle control, but on the ground it "remains challenging" because turbulence changes faster than the loop; non-common-path errors and chromatic errors also limit. The atmosphere is physics outside any control design; in space the limits are the design of the wavefront control and coronagraph. A search summary (S8) says ground systems reach about 10 to the minus 6 at 200 milliarcseconds and rocky-planet imaging needs about ten times more actuators.
- practice: extreme adaptive optics on 5 to 10 metre telescopes, coronagraphs, and post-processing (angular and spectral differential imaging) detect hot giant planets only
- math: wavefront control laws with proved contrast floors under drift and measurement noise, and optimal coronagraph designs for segmented apertures
- mark: in source
- source: S4

### V: Galaxy-formation simulations whose predictions do not rely on feedback parameters tuned to observations
- topic: PHYS.astro.cosmological-simulation
- wants: cosmologists who need baryonic effects for lensing surveys; galaxy-formation theorists
- state: stalled
- worth: speculative: S5 gives no figure; the value is reliable inputs for survey cosmology
- model: fitted
- obstacles: S5: unresolved processes (star and black-hole feedback) are handled by subgrid models with free parameters calibrated to match galaxy observations; subgrid physics dominates the systematic error; different models give similar galaxies but different gas flows, so predictive power is limited; dense-gas convergence is poor. The cause is unresolved physics and limited resolution, so a theorem would not remove it; a physics and compute limit, not a design question.
- practice: calibrate a few parameters to the stellar mass function, often with emulators trained on dozens to hundreds of small runs (search summary of FLAMINGO and COLIBRE, not opened)
- math: none seen
- mark: in source
- source: S5

### V: Automatic global design of low-thrust, multi-flyby spacecraft trajectories that finds the best route without an expert's first guess
- topic: PHYS.astro.orbital-mechanics-and-mission-design
- wants: space agencies and mission design teams; asteroid-mining and deep-space companies
- state: works at cost
- worth: speculative: no figure; benefit is expert design hours and missions that save fuel
- model: designed
- obstacles: search summaries only (S7): many local optima; one method approaches global optimality only when the sequence of flybys is fixed; cost grows quickly with the number of sequences. Design and mathematics question. I read none of these papers.
- practice: global search such as particle swarms or evolutionary methods with local refinement, run by experts (the Global Trajectory Optimisation Competition format)
- math: a global optimality certificate for trajectories over a sequence, plus a bound or pruning rule for the sequence choice
- mark: in source
- source: S7

### V: A tracked catalogue of centimetre-sized debris (the roughly 900,000 objects of 1 to 10 cm), so that they can be avoided
- topic: PHYS.astro.space-debris-and-orbit-tracking
- wants: satellite operators; space agencies
- state: works at toy scale
- worth: S1: about 900,000 objects of 1 to 10 cm are "challenging to detect yet sufficiently large to threaten operational satellites"; no dollar figure
- model: fitted
- obstacles: S1 says only objects above about 10 cm are tracked; detecting smaller objects is a matter of sensors (radar and optical) and cost, not of a designed model, so this leaf is outside the intended kind and is recorded for completeness.
- practice: statistical models (ESA MASTER) estimate populations; shielding handles objects below 1 cm
- math: none seen
- mark: in source
- source: S1

## Impressions
- The strongest leaves are automatic collision avoidance with a reliable decision rule (S1, S6) and the gravitational-wave global fit (S2). In both the people in the field blame the algorithm, there is a clear statement of what is unmet, and a result with a proof (optimality under uncertainty; convergence of trans-dimensional sampling) would matter. Collision avoidance is also the only one here with a plain economic driver (satellite value, operator workload).
- Surprise: I expected orbital mechanics to be a solved textbook subject. It is not for global design under many local optima, although I read only summaries there.
- The cosmology and exoplanet-imaging leaves are mostly limited by physics outside the model (unresolved feedback, atmosphere) so a theorem is unlikely to be decisive; I flagged this in the obstacles lines.
- Most pages I read were reviews with no cost figures; the economic value of all leaves except collision avoidance is scientific.

## Not covered
Planetary science and exploration (no search made), spacecraft navigation, the cost side of launch, telescope scheduling, the detail of gravitational-wave searches by ground detectors, and the algorithm and results sections of S1, S3 and S5. The conclusion of S3 did not extract and was not read.
