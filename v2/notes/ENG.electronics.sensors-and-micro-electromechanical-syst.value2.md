# ENG.electronics.sensors-and-micro-electromechanical-syst: Sensors and micro-electromechanical systems (value pass)

## Before reading
Micro-electromechanical systems (MEMS) are moving silicon parts a fraction of a millimetre across, built with chip methods: the accelerometers and gyroscopes in every phone and car (inertial sensors), pressure sensors, microphones, micro-mirrors, resonators that keep time, and increasingly speakers. The money is in volume (billions of units a year at cents to dollars each) and in the high end (navigation without satellites, where a better gyroscope is worth thousands of dollars per unit). Already held in the tree: V-134 (sensors whose package-induced drift is cancelled with a proved bound). I do not repeat it. From memory, the stalled or abandoned items here are: a design flow for MEMS as push-button as the chip flow (the field has said for twenty years that every product needs its own process, "one product, one process"); gyroscopes designed so that nonlinear behaviour does not disturb them; navigation-grade MEMS gyroscopes that hold their bias for hours (a long-funded programme of the US research agency DARPA); MEMS loudspeakers (promised for fifteen years); and sensors that need no individual factory calibration. The material I read shows a split: for design flows and for nonlinear resonator design the authors blame design tools and models (good targets); for speakers and gyroscope bias the main blockers are materials, physics and manufacturing.

## Sources
- S1 | https://arxiv.org/pdf/0802.3105 (Chang et al., "One MEMS Design Tool with Maximal Six Design Flows", DTIP 2007) | read in full: no (abstract, introduction, framework and the first interface section read; the later interface and example sections not read) | the authors say commercial MEMS design tools borrow the top-down flow from chip design, but "the diversities of MEMS devices" make one such flow impossible for every device: it suits capacitive gyroscopes but fails for capacitive pressure sensors because lumped-element models cannot handle continuous space; the step from device-level finite element model to system-level model (macromodelling) "is not simply the data format changing". Tool and modelling question | new leaves: 2
- S2 | https://arxiv.org/pdf/2403.17679 (Schiwietz, Hoersting, Weig, Wenzel, Degenfeld-Schonburg of Bosch, "Shape Optimization of Geometrically Nonlinear Modal Coupling Coefficients: An Application to MEMS Gyroscopes", 2024, revised 2025) | read in full: no (abstract, introduction, the theory section 2 and the conclusion read; the numerical result sections skimmed) | nonlinear couplings between vibration modes "can interfere with device functionality and even lead to failure" in gyroscopes and micro-mirrors; the resonance conditions are "highly sensitive to fabrication tolerances" but the coupling strengths are not; shape optimisation lowered chosen couplings by 3 orders of magnitude and raised another by a factor of 250, with shapes no experienced designer would draw, but nothing was fabricated and fabrication errors were not in the optimisation. Design | new leaves: 2
- S3 | https://arxiv.org/pdf/2307.00014 (Cohen and Klein, "Inertial Navigation Meets Deep Learning: A Survey of Current Trends and Future Directions", 2024) | read in full: no (abstract, introduction, the pros and cons section, future trends and conclusion read; the platform-by-platform review sections skimmed) | low-cost inertial units accumulate errors "much faster"; the standard cure is an external aiding sensor (satellite navigation, Doppler velocity log); learned methods are spreading but have data dependency, black-box behaviour in safety-critical use, no common benchmarks, and ignored cross-correlation when learned outputs enter a filter. Software and method, mostly design | new leaves: 2
- S4 | https://arxiv.org/pdf/2512.17708 (Wittek, Melnikov, Kaiser, Zimmermann, "Review of MEMS Transducers for Audio Applications", 2025, revised 2026) | read in full: no (abstract, introduction, the electrodynamic, piezoelectric and ultrasound sections, and the outlook and conclusion read; comparison figures skimmed) | MEMS speakers "remain underrepresented": phones and earbuds still use century-old magnet designs; full-range sound pressure at low frequency (up to 140 decibels) is hard when the earbud seal is imperfect; carrier-based ultrasound concepts could reach it but "many design aspects remain unexplored"; lead-free piezoelectric materials needed; "no standardized tests exist" for environmental robustness; no listener studies. Mixed: physics (displaced volume), materials, design, standards | new leaves: 2
- S5 | https://arxiv.org/pdf/0802.3095 (Marenco, Warnat, Reinert, "Interconnect Challenges in Highly Integrated MEMS/ASIC Subsystems", DTIP 2007) | read in full: yes (whole short paper) | 2007: the cost and size of a multi-axis sensor unit "still too high" for the mass consumer market; stacking the sensor on the chip needs through-silicon vias, front-to-front contacts and vacuum-tight feedthroughs; bonding stress acts directly on the sensor and "countermeasures ... must be developed on design level"; a set of design rules is the stated goal. Process and design rules. This claim has since been overtaken: phone inertial units are cheap | new leaves: 0 (context)
- S6 | search summary only (SEMI, EE Journal, Siemens and semiengineering pages on MEMS process standardization, found by the one allowed search; not opened) | read in full: no (search summary) | the summary said that the "MEMS law" of one product and one process persists, that process-specific data is "not commonly made available" by foundries, and that without it most MEMS devices cannot be simulated to the accuracy IC designers have; remedies such as standardized process modules (Silex SmartBlocks) and a Coventor and X-FAB process design kit were named | new leaves: 1

## Value leaves
### V: A MEMS design flow from specification to mask layout, with performance predicted before the first fabrication run, whatever the device type (inertial, pressure, microphone)
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: sensor companies and start-ups that now need several fabrication runs per product
- state: stalled
- worth: speculative: no figure in the pages; the benefit is fewer fabrication runs per product and access for smaller teams
- model: designed
- obstacles: S1 says one unified top-down flow does not suit every device (a design question: system-level lumped models fail for continuous-space devices); S6 (search summary only) says process-specific data are not published and that without them the accuracy of chip design is out of reach, and attributes the persistence of "one product, one process" to missing process standardization (coordination question). Standard process modules and a process design kit were proposed (S6)
- practice: finite element simulation at each stage, several fabrication iterations, process tweaks per product
- math: a model transformation between the continuum device description and the system-level model with an error bound, composable across levels
- mark: in source
- source: S1, S6

### V: Certified small models of MEMS devices: a reduced model of the finite element device, including its nonlinear behaviour, with a proved bound on the error against the full model
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: MEMS design teams and the designers of the circuit that drives the sensor
- state: works at toy scale
- worth: speculative: S1 treats the device-to-system step as the key hard interface of the design flow
- model: designed
- obstacles: S1 says it is "not simply the data format changing" and has been studied by earlier researchers without closing it; S2 cites model-order reduction by normal forms for large MEMS structures with internal resonance as a recent advance (title seen only, not read). Mathematical question, partly solved for small cases
- practice: hand-built lumped models fitted to finite element results
- math: model-order reduction with a rigorous error estimate for nonlinear, weakly damped, internally resonant structures
- mark: in source
- source: S1, S2

### V: Gyroscopes designed so that nonlinear couplings between vibration modes cannot disturb them despite fabrication tolerances, with the design proved safe over the tolerance range
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: gyroscope and micro-mirror makers (Bosch is the author)
- state: works at toy scale
- worth: speculative: S2 says such couplings can cause device failure in commercial gyroscopes and micro-mirrors; no figure
- model: designed
- obstacles: S2 optimised shapes in simulation only; fabrication errors were not in the optimisation ("it would be beneficial to consider fabrication errors during optimization to obtain robust designs"); the coupling strengths are insensitive to tolerances but the resonance conditions are very sensitive, so a design must either avoid resonance for all tolerances or keep couplings tiny. Design and experiment: nothing fabricated yet
- practice: manual design and avoiding certain frequency ratios, fixing failures by redesign
- math: worst-case guarantee over a fabrication-tolerance set for the coupling coefficients and resonance conditions (robust shape optimisation with certificate)
- mark: in source
- source: S2

### V: Resonator devices (gyroscope sensitivity boost, frequency-stable oscillators) designed on purpose to use nonlinear mode coupling, by shape optimisation
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: makers of high-sensitivity rate sensors and of timing resonators
- state: works at toy scale
- worth: speculative: S2 notes proposals to use couplings for angular-rate sensing, sensitivity enhancement and frequency stabilisation; it raised one coupling by a factor of 250
- model: designed
- obstacles: S2's designs were not fabricated; the effect of fabrication error and damping on the advantage is unknown. Largely experiment next, design second
- practice: individual research devices
- math: normal-form design: choose shapes so that chosen internal-resonance couplings are exactly as required, with stability of the resulting oscillation
- mark: in source
- source: S2

### V: Navigation by low-cost inertial sensors with learned error correction inside the filter, and a guarantee that the filter stays consistent (honest about its own uncertainty) when a learned part feeds it
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: makers of drones, vehicles and robots that lose satellite signals
- state: works at toy scale
- worth: speculative: S3 says low-cost inertial units accumulate errors quickly and aiding sensors are the standard cure; each minute of unaided accuracy is value in tunnels, indoors and under jamming
- model: fitted
- obstacles: S3 lists data dependency (each platform has different motion), black-box behaviour in safety-critical use, ignored cross-correlation between aiding sensors and learned corrections, and lack of benchmarks. The model is fitted to measured data. Design and statistics question rather than physics (the sensor noise itself is physics, V-134 side)
- practice: Kalman filters with satellite aiding; learned denoising and calibration, learned noise covariance (S3)
- math: consistency and stability conditions for an extended Kalman filter with learned noise models and correlated measurements, with a proved bound on estimate error covariance
- mark: in source
- source: S3

### V: Gyroscopes and accelerometers calibrated in the field from ordinary motion, with a proof of which motions identify all parameters, so no turntable or factory calibration is needed
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: sensor makers; anyone deploying many low-cost inertial units
- state: works at cost
- worth: speculative: calibration is a per-unit cost in production; V-134 (held) covers package-induced drift, this is the calibration side
- model: fitted
- obstacles: I saw only titles on arXiv (field calibration of triaxial gyroscopes using gravity and rotation consistency; scale-factor linearity calibration on site; tiny neural networks for calibration), not read. The sources I read do not say what stops complete field calibration. Weak leaf: practice already delivers much of the benefit
- practice: gravity-referenced and learned calibration for gyroscopes (titles only)
- math: observability conditions: which excitation sequences make all scale, bias and misalignment parameters identifiable
- mark: own
- source: S3

### V: MEMS loudspeakers that cover the full audible range at earbud sound levels, so the magnet and coil speaker can be replaced
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: earbud, hearing-aid and phone makers
- state: works at toy scale
- worth: speculative: S4 cites market research that expects MEMS speakers to enter through wireless earbuds; no figure
- model: fitted
- obstacles: S4 names low-frequency sound pressure (up to 140 decibels in a leaky seal), which is a displaced-volume physics limit for a tiny membrane; lead-free piezoelectric materials (AlScN, KNN) (materials); no standardized environmental tests and no listener studies (standards and experiment); and design: "optimal speaker geometry and the choice between piezoelectric and electrostatic actuation" are unexplored for ultrasound-carrier speakers. Mainly physics and materials; weak for this project
- practice: piezoelectric membranes with baseband displacement; ultrasound-based concepts emerging (S4)
- math: acoustic and electromechanical design optimisation for the carrier-based concept with a bound on distortion
- mark: in source
- source: S4

### V: Lifetime and environmental robustness of MEMS devices predicted from accelerated tests with a validated model, replacing years of waiting
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: makers of sensors and actuators for cars and medical devices
- state: stalled
- worth: speculative: S4 notes no standardized robustness tests exist for MEMS speakers, so each maker invents its own; no figure
- model: fitted
- obstacles: S4 says packaging is constrained because MEMS speakers must stay open to air, and passivation and packaging affect biocompatibility and acoustics; the cause is mixed (physics of degradation, standards). The fitted model needs experiments first. Weak leaf
- practice: accelerated ageing run by each maker
- math: acceleration models with a stated extrapolation error for the dominant failure mechanisms
- mark: in source
- source: S4

### V: MEMS process data (layer stresses, material properties, tolerances) published in a standard form, so designers outside the foundry can simulate to chip-design accuracy
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: MEMS design start-ups and universities
- state: stalled
- worth: speculative: S6 says without process data most MEMS cannot be simulated to IC accuracy
- model: fitted
- obstacles: S6 (search summary only): process-specific data are not commonly made available by foundries and processes are not standardized; this is a coordination and business question, not a design or theorem question, so recorded as a weak leaf for completeness
- practice: foundry-specific kits for a few processes (S6)
- math: none seen
- mark: in source
- source: S6

## Impressions
For this topic the clearest design-side leaves are the certified reduced models and the robust design of nonlinear resonators (S1, S2): in both, the authors say the tool or model is what is missing, and a mathematical guarantee over fabrication tolerance would remove the obstacle that S2 itself names. The inertial navigation survey (S3) shows a field moving to learned corrections with no consistency guarantee, and I think a guarantee for filters with learned parts is the most useful mathematical gap there. The loudspeaker and process-data leaves are weak: the authors point to physics, materials and coordination. A belief overturned: from the 2007 paper (S5) I expected cost and size of multi-axis units to still be the barrier; phone inertial units have long since solved it, so that source dates the problem. I found nothing on navigation-grade gyroscope bias stability (physics of the resonator and packaging; V-134 touches it), because the one search returned nothing on it.

## Not covered
Not read: the full text of the Siemens, SEMI and EE Journal pages. Not covered: microphones, pressure sensors, chemical and biological sensors, quantum and atomic sensors, optical MEMS, energy harvesters, MEMS timing devices in depth, and radar and lidar sensors. No page was found about navigation-grade MEMS gyroscopes or about thermoelastic damping limits (a paper on the latter was seen as a title only).
