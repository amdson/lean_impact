# PHYS.optics: Optics and photonics (value pass)

## Before reading
Optics builds lenses and imaging systems, lasers, optical fibre links, photonic chips (light guided in silicon waveguides, used to move data between processors), metasurfaces (flat surfaces patterned at sub-wavelength scale that act as lenses), displays and augmented-reality glasses, solar cells, microscopes and computational cameras, and quantum light sources. Money lies in data-centre and long-haul communication (hundreds of billions of dollars of optical networking and transceivers), cameras and lenses in phones and cars, displays, and lithography optics. Because light obeys Maxwell's equations to high accuracy, a design is close to an exact model, but the built device departs from it through fabrication variation (a few nanometres change the response), temperature, and loss. The recurring failures are: designs that are tuned or calibrated after manufacture instead of being robust by construction; error that accumulates through cascaded analog stages; non-convex design searches (lens and freeform design, inverse design) with many local optima and no optimality certificate; and capacity limits with unclear true bounds (fibre nonlinearity, display etendue). Unaided leaves, by topic: photonic chips (variation-robust circuits, thermal tuning power, yield); lens design (global optimum certificates, tolerancing); lasers and nonlinear optics (phase-matching design, frequency combs); fibre (nonlinear capacity); metamaterials (fabricable inverse design, large-aperture lenses); optical computing (error-robust meshes); quantum optics (photon loss thresholds); displays (hologram computation, etendue); computational imaging (co-designed optics and decoder).

## Sources
- S1 | https://news.mit.edu/2022/scaling-analog-optical-computing-1129 | optical neural networks: error grows with size, design change reverses it in simulation only; also arXiv 2308.00088, 2604.10841 | new leaves: 2
- S2 | https://fanlab.stanford.edu/wp-content/papercite-data/pdf/zhou2024inverse.pdf | review of inverse design for photonics, fabrication constraints, foundry translation | new leaves: 2
- S3 | https://arxiv.org/pdf/2603.21313 and https://semiengineering.com/making-on-chip-photonics-manufacturable/ | co-packaged optics: yield, thermal pathways, thermal tuning, compounded yield across dies | new leaves: 3
- S4 | https://arxiv.org/pdf/1708.06313 | fibre nonlinearity, capacity crunch, digital back-propagation limits | new leaves: 1
- S5 | https://arxiv.org/pdf/2211.02784 | holographic AR displays: etendue, eyebox, real-time hologram computation | new leaves: 2
- S6 | https://repository.tudelft.nl/record/uuid:114ce049-f700-4033-ae7e-8e371e04780c | freeform lens design has many local minima; saddle-point search | new leaves: 1

## Value leaves
### V: Photonic chips that work at their designed response despite fabrication variation, with no per-chip heater tuning
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: transceiver makers, data-centre operators, chip foundries
- state: works at cost (with tuning), stalled without it
- worth: speculative: tuning heaters take a notable share of transceiver power and calibration adds test time; a tuning-free design would cut both across a market of tens of billions of dollars a year
- model: designed
- obstacles: nanometre-scale width and thickness variation shifts resonances (design question: topologies insensitive by construction are few); temperature (physics, partly design)
- practice: thermal micro-heaters, per-chip calibration, wafer-scale characterization
- math: a guarantee that a circuit's response stays within tolerance for all variations in a stated bounded set; robust-design constructions
- mark: in source
- source: S3

### V: Yield-aware design of multi-die photonic packages, with a proved end-to-end yield bound
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: makers of co-packaged optics for AI clusters
- state: works at toy scale
- worth: speculative: yield loss compounds across dies and replaces the hot-swappable optics model; each point of yield on high-value packages is large
- model: designed
- obstacles: compounded yield and thermal coupling (design question); test access
- practice: known-good-die testing, margin
- math: composition theorems for tolerance and yield across components with interfaces
- mark: in source
- source: S3

### V: Thermal-crosstalk-aware layout of photonic chips with guaranteed operating temperature window
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: co-packaged optics designers
- state: stalled
- worth: speculative: it gates putting optics beside hot processors
- model: fitted (thermal models fitted)
- obstacles: heat flow from processor into resonant devices (design question plus physics)
- practice: thermal simulation and tuning loops
- math: bounds on temperature fields under power maps; robust control
- mark: in source
- source: S3

### V: Analog optical neural-network meshes whose output error provably shrinks or stays bounded as the mesh grows
- topic: PHYS.optics.optical-computing
- wants: AI hardware makers seeking lower energy per operation
- state: works at toy scale
- worth: speculative: AI inference and training energy is a very large cost; optical matrix multiplication has not reached products at scale
- model: designed
- obstacles: error accumulation through stages, limited ability to measure internal errors, precision of analog devices (design question; some physics in noise); simulation not validated on hardware
- practice: calibration by measurement and tuning, small meshes
- math: error-propagation bounds for cascaded unitary meshes with imperfect elements; constructions with self-correcting structure
- mark: in source
- source: S1

### V: Optical computing built as a full-system design with proved precision and conversion overhead accounted for
- topic: PHYS.optics.optical-computing
- wants: AI hardware makers
- state: stalled
- worth: speculative: electro-optic conversion can eat the energy savings, so only system-level guarantees decide viability
- model: designed
- obstacles: conversion overhead, cross-layer design (design question)
- practice: building blocks measured individually
- math: none seen beyond complexity and energy lower bounds for hybrid pipelines
- mark: in source
- source: S1

### V: Inverse-designed photonic devices that are guaranteed fabricable and robust to etching error
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: foundries, device designers
- state: works at toy scale
- worth: speculative: compact smaller devices raise chip density; today many inverse designs fail on minimum feature size and edge roughness
- model: designed
- obstacles: constraints (minimum feature, curvature) are not native to most methods; not reliably solved for deep-learning methods (design question)
- practice: post-hoc filtering, test fabrication runs, projection filters
- math: parametrizations whose every member satisfies the design rules; robust-optimization certificates
- mark: in source
- source: S2

### V: Large-aperture, high numerical aperture metasurface lenses designed on the full wave model
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: phone and car camera makers, AR glasses makers
- state: works at toy scale
- worth: moderate to large: flat lenses replace multi-element stacks in cameras (a market of tens of billions of dollars a year)
- model: designed
- obstacles: structures thousands of wavelengths across are too large for full-wave solvers; phase-mapping approximation fails at large phase gradients; chromatic dispersion (design question mostly)
- practice: local phase-mapping and tuning on small apertures
- math: error bounds for domain-decomposed or locally periodic approximations; fast solvers with a-posteriori certificates
- mark: in source
- source: S2

### V: Lens design with a certificate that no better design exists in a stated family
- topic: PHYS.optics.optical-design-and-imaging-systems
- wants: lens and freeform optics designers, lithography optics makers
- state: stalled
- worth: moderate: designers rerun optimizers from many starts; certificates would save engineer-months and expose better designs
- model: designed
- obstacles: many local minima in high-dimensional freeform spaces, no stopping rule (design question, mathematical)
- practice: genetic algorithms, saddle-point searches, designer experience
- math: global bounds for ray-tracing merit functions on a family of surfaces; polynomial relaxation
- mark: in source
- source: S6

### V: Tolerancing of lens systems with proved yield instead of Monte Carlo sampling and safety margin
- topic: PHYS.optics.optical-design-and-imaging-systems
- wants: lens makers, smartphone camera suppliers
- state: works at cost
- worth: small to moderate: tighter tolerances cost money in assembly
- model: designed
- obstacles: nonlinear response to tolerances (design question)
- practice: Monte Carlo and sensitivity analysis
- math: rigorous sensitivity bounds on image quality over a tolerance box
- mark: own
- source: prior

### V: Fibre links operated beyond today's nonlinear limit with a proved achievable rate
- topic: PHYS.optics.fibre-and-optical-communications-physics
- wants: network operators
- state: stalled
- worth: large in principle, but a 50 percent capacity increase is judged not to postpone the capacity crunch much (S4)
- model: fitted (channel model approximate)
- obstacles: noise makes inverse propagation inexact; compute cost of back-propagation (design plus physics)
- practice: link power optimization, digital back-propagation of single channels, spectral shaping
- math: capacity bounds and constellation or coding constructions for the nonlinear channel
- mark: in source
- source: S4

### V: Real-time hologram computation for wide field of view, large eyebox augmented-reality glasses
- topic: PHYS.optics.displays-lighting-and-photovoltaic-optic
- wants: augmented-reality glass makers, consumers
- state: works at toy scale
- worth: speculative: the unresolved display problem for glasses; a 1080p light modulator supports an 80 degree field with under 1 mm eyebox, or the reverse
- model: designed
- obstacles: etendue set by pixel count (physics bound), hologram computation per pupil position, modulator limits; copies of one wavefront give no parallax
- practice: neural-network hologram solvers, eye tracking, pupil replication waveguides
- math: optimal hologram coding under étendue constraint; fast exact or bounded-error propagation
- mark: in source
- source: S5

### V: Waveguide displays for glasses designed with guaranteed uniformity and efficiency
- topic: PHYS.optics.displays-lighting-and-photovoltaic-optic
- wants: glasses makers
- state: stalled
- worth: speculative: efficiency and uniformity are the main complaints of waveguide glasses
- model: designed
- obstacles: grating design under many angles and colors, non-convex (design question)
- practice: rigorous coupled-wave simulation plus optimization
- math: bounds on achievable efficiency across the field; certified gratings
- mark: own
- source: prior

### V: Camera optics and image decoder designed together with a proved reconstruction guarantee
- topic: PHYS.optics.computational-imaging-and-microscopy
- wants: phone, medical, microscope makers
- state: works at toy scale
- worth: moderate: thinner cameras, cheaper microscopes and lensless imagers
- model: designed
- obstacles: noise amplification in inversion; gap between model and real device (design plus experiment)
- practice: end-to-end learned optics and calibration
- math: recovery guarantees for structured optical measurement operators (compressed sensing style)
- mark: own
- source: prior

### V: Phase-matching and dispersion-engineered nonlinear devices (frequency combs, entangled-photon sources) designed to work first time across fabrication spread
- topic: PHYS.optics.lasers-and-nonlinear-optics
- wants: sensing, communications, quantum technology makers
- state: works at toy scale
- worth: speculative: chip-scale combs and thin-film lithium niobate need sub-nanometre accuracy
- model: designed
- obstacles: dispersion sensitivity to geometry (design question)
- practice: fabrication runs with trimming
- math: robust dispersion design bounds
- mark: own
- source: prior

### V: Photonic quantum computers with a loss budget derived by a proof of fault tolerance
- topic: PHYS.optics.quantum-optics
- wants: quantum computing builders
- state: works at toy scale
- worth: speculative: photon loss thresholds decide whether photonic machines are viable
- model: designed
- obstacles: photon loss in sources, switches and detectors (physics and engineering); code and architecture overhead (design question)
- practice: component-by-component loss reduction
- math: codes and fusion-based architectures with higher loss thresholds
- mark: own
- source: prior

## Impressions
The strongest pattern is robustness to fabrication spread: photonics sits at a scale where nanometre variation defeats the model, and industry answers with heaters and calibration, which cost power and test time. A mathematical guarantee of tolerance (a robust design certificate) is the decisive object there. Second is certified fabricable inverse design and large-aperture metasurfaces, where a mathematical bound on approximation error replaces full-wave solves. Optical computing error accumulation is a clean design-level question with a partial result already. Display etendue and the fibre nonlinear limit are mostly physics bounds, so mathematics helps only by approaching those bounds, not beating them. Lens-design certificates are real but the market is smaller.

## Not covered
Solar cell optics and lighting, lithography optics (held under chip leaves), lidar, free-space and satellite links, and detailed quantum-optics sources were not searched. No source was read in full; claims rest on search summaries.
