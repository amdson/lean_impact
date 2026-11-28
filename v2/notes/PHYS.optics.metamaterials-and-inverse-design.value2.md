# PHYS.optics.metamaterials-and-inverse-design: Metamaterials and inverse design (value pass)

## Before reading
This topic designs structures smaller than the wavelength of light (metamaterials, and their flat form, metasurfaces) so that they bend, focus, filter or hide light in ways ordinary glass cannot. Inverse design means starting from the wanted optical behaviour and letting a computer search for the shape: the standard method runs two electromagnetic simulations per step (forward and adjoint) and descends by gradient. The money is in flat cameras and lenses for phones, augmented reality, LiDAR (laser ranging for vehicles), spectrometers and compact chips. Held already: designs robust to etching error (V-175), large high-aperture metalenses on the full wave model (V-176), achromatic flat lenses (V-340), plasmonic devices (V-341) and metamaterial lattices behaving as the unit cell predicts (V-021). Before searching I listed candidates: pixel-by-pixel tunable metasurfaces (promised, lagging); a zoom lens without moving parts; the invisibility cloak (abandoned beyond microwaves); designs that are certified optimal; devices that pass a foundry rule check by construction; solvers with error bounds; inverse design of nonlinear devices; and automatic problem setup.

## Sources
- S1 | https://arxiv.org/pdf/2602.18666 (Schul, Mason, Eun, Ahn, Vuckovic, Inverse design for scalable photonic systems, 2026) | read in full: no (abstract, introduction, large-scale metasurface section, the foundry translation section, and the conclusion; materials and quantum sections not read) | authors say fast solvers for large 3D footprints are the main goal; inverse-designed devices "frequently include small features that violate" foundry rules and are sensitive to fabrication variation; AI helps only for initialisation and objective definition "still dependent on the experienced researcher"; computational bounds that are stricter would choose the footprint instead of trial and error. Design questions | new leaves: 4
- S2 | https://arxiv.org/pdf/2201.07559 (Abdelraouf et al., Recent Advances in Tunable Metasurfaces, 2022) | read in full: no (abstract, the dynamic focusing and holography passages, the conclusions and outlook, parts of the phase-change and liquid-crystal passages; most of materials sections skipped) | authors say progress on tunable zoom lenses is "lagging behind anticipation" because of limited control and slow response; per-pixel control of nanostructures is "a grand challenge" for the whole field; most phase-change work showed only one-way switching; active materials absorb light and become "uncompetitive" against passive ones; liquid crystals cannot be addressed at nanoscale and switch in milliseconds | new leaves: 3
- S3 | https://arxiv.org/html/2503.20065v1 (Pestourie, Fast approximate solvers for metamaterials design in electromagnetism, 2025) | read in full: no (abstract, introduction, the bottleneck section, the concluding remarks; the solver sections skimmed) | author says for many parameters designs are only local optima; theoretical bounds exist but "are not guaranteed to be tight"; long time and length scales make simulation the bottleneck; how solver accuracy affects the number of degrees of freedom is "an open question that is central" | new leaves: 3
- S4 | https://en.wikipedia.org/wiki/Metamaterial_cloaking | read in full: no (introduction, limitations and challenges passages; later sections not read) | the page says cloaking works only over a narrow band because transformation optics needs resonant, dispersive elements; no visible-light cloak exists; the 2006 device hid an object under 13 mm tall | new leaves: 1
- S5 | web search summary (metasurface inverse design challenges) | read in full: no (search summary) | pointers only | new leaves: 0

## Value leaves
### V: A tunable metasurface where each subwavelength pixel can be set separately, giving a spatial light modulator without unwanted diffraction orders
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: makers of LiDAR, holographic displays, augmented-reality glasses
- state: stalled
- worth: speculative: S2 says it would be "a milestone" bringing "on-demand photonics"; current modulators have pixels of microns, larger than the wavelength
- model: designed
- obstacles: needs electric pulses or light spots aimed at individual unit cells (S2: Abdelraouf et al. call it a grand challenge: control wiring and unit-cell crosstalk, design and fabrication)
- practice: liquid-crystal and micro-mirror modulators with micron pixels
- math: a design with a proved bound on unit-cell-to-unit-cell coupling of control signals; or a method of reaching target far fields with only a few global control signals
- mark: in source
- source: S2

### V: A zoom metalens (flat lens with variable focal length) that can replace the zoom-lens stack of a camera
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: phone and camera makers
- state: stalled
- worth: speculative: S2 says progress toward such commercial devices is "lagging behind anticipation"; a 1.7 times zoom has been shown with a stretched elastic substrate
- model: designed
- obstacles: limited control mechanism and slow response speed (S2); mechanical stretch acts on the whole surface at once. Practitioners blame the tuning mechanism and design of control
- practice: moving lens groups in conventional cameras
- math: none seen
- mark: in source
- source: S2

### V: Reversible, repeatable switching of phase-change metasurfaces, designed so the unit cells switch as modelled for many cycles
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: makers of reconfigurable optics and optical memory
- state: works at toy scale
- worth: speculative: non-volatile reconfigurable optics would hold its setting without power
- model: fitted
- obstacles: S2 says most work showed only one-way switching, and the critical effort is a reliable repeatable approach to move between crystalline and amorphous states; optical or electrical two-way switching exists for single devices. Mostly materials and experiment, partly heater and pulse design
- practice: bulk heaters or pulsed lasers over the whole surface
- math: none seen
- mark: in source
- source: S2

### V: An invisibility cloak that works across a broad band, then in visible light
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: speculative: stealth, vehicle and sensor shielding; also antennas without shadowing
- state: abandoned
- worth: speculative: unknown; the main prize would now be non-military cloaking of masts and sensors
- model: designed
- obstacles: S4 says the dispersive resonant elements needed by transformation optics are narrow band, and that no visible-light cloak exists. Whether the narrowness is a law (physics, in the form of bandwidth bounds I recall from the literature but did not verify here) or merely the cost of the cloak designs tried is the question; 'abandoned' is my reading, the page does not say work stopped
- practice: narrow-band or carpet cloaks of small size
- math: an upper bound on cloak bandwidth against object size, plus a construction that meets it; none seen in S4
- mark: in source
- source: S4

### V: Inverse design that returns a certificate: the design is within a stated factor of the best possible, given the physics
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: designers of photonic devices
- state: works at toy scale
- worth: speculative: lets teams stop searching and pick footprint size by calculation (S1)
- model: designed
- obstacles: with over 100 parameters only local optima are found; theoretical bounds exist but "are not guaranteed to be tight" (S3); S1 says stricter bounds "will eventually help". Theory and computation, a design question
- practice: many random restarts
- math: convex relaxation or dual bounds on achievable figures of merit that are tight for a stated class
- mark: in source
- source: S3, S1

### V: A solver for large metasurfaces with a known error bound against the full Maxwell solution, to be used inside the design loop
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: designers of metasurfaces
- state: works at toy scale
- worth: speculative: full-wave design of whole metasurfaces is where inverse design is currently limited (S1, S3)
- model: designed
- obstacles: the common approximation (local periodic approximation) may not be adequate for new applications such as optical inference; how solver accuracy affects the number of degrees of freedom is an open question (S3). Design (numerical analysis)
- practice: symmetry tricks (zones in cylindrical coordinates), GPU solvers, approximate solvers (S1, S3)
- math: a posteriori error bounds for overlapping-domain or domain-decomposition approximations
- mark: in source
- source: S3, S1

### V: Inverse design of nonlinear metasurfaces and cavities in which the weak nonlinear effect is designed, not found by trial
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: makers of frequency converters and light sources
- state: works at toy scale
- worth: speculative: unknown
- model: designed
- obstacles: S3 says weak nonlinearities need long time simulations; semi-analytic methods reduce Raman and second-harmonic design to two linear solves; other nonlinearities are not yet covered. Design question
- practice: hand-designed resonators
- math: reduction of nonlinear design objectives to linear frequency-domain problems with proved error
- mark: in source
- source: S3

### V: Inverse-designed photonic devices that are design-rule-correct by construction, so that no rule-check failure or redesign is needed for foundry fabrication
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: silicon photonics designers, foundries
- state: works at cost
- worth: speculative: closes a gap between demonstration and product; S1 reports one seeding method raised conforming devices from 13 percent to 87 percent
- model: designed
- obstacles: S1 says inverse-designed devices frequently violate rules; four strategies exist (analytic constraints, feasible parameterisations, lithography models, machine learning) but none is complete: the over-etched / under-etched test assumes the same topology, which "may not hold" for small features. Near-duplicate of V-175; this leaf is the rule-check part
- practice: hand repairs and rerun
- math: a parameterisation guaranteeing every foundry rule (width, spacing, curvature, area) and a proof the robustness model covers topology change
- mark: in source
- source: S1, prior

### V: Fully automatic setup of an inverse-design problem (footprint, starting shape, objective) with no expert in the loop
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: engineers who are not photonics experts
- state: works at toy scale
- worth: speculative: widening the number of people who can use inverse design
- model: designed
- obstacles: S1 says initialisation and objective definition "are now still dependent on the experienced researcher", and AI tools may help; this is an expert-tuned step. Design
- practice: expert judgement and trial and error
- math: bounds that choose the footprint (see certificate leaf); none seen for initialisation
- mark: in source
- source: S1

### V: Multi-layer three-dimensional metaoptics made at wafer scale at visible wavelengths
- topic: PHYS.optics.metamaterials-and-inverse-design
- wants: makers of compact spectral and polarisation sensors
- state: works at toy scale
- worth: speculative: S1 shows a six-layer mid-infrared device sorting angular momentum, polarisation and spectrum
- model: designed
- obstacles: multi-layer fabrication and alignment (experiment/cost); the design side is solved only for small footprints (S1). Weak leaf: mostly fabrication
- practice: single-layer metasurfaces
- math: none seen
- mark: in source
- source: S1

## Impressions
A pattern across S1 and S3: inverse design works because the model (Maxwell's equations) is trusted, and S3 says gaps with experiment are blamed on fabrication, not the model. The stalled items are on the tunable side (S2: pixel control, zoom lenses, reversible phase change), where the blocking issue is control and materials rather than electromagnetic design, so a proof would help less there. Where it would help: certificates of optimality, solver error bounds and rules-correct-by-construction designs. S4 gave a surprise: the 2006 cloak was a tiny object in microwaves and nothing visible has followed, which I had half-expected to have changed.

## Not covered
Superlens and hyperbolic imaging, thermal-radiation metamaterials, acoustic and mechanical metamaterials (held elsewhere), metasurface mass production methods such as nanoimprint, and the machine-learning surrogate literature (only mentioned through S3 and a search summary).
