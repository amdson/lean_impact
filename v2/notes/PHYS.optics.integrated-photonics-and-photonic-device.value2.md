# PHYS.optics.integrated-photonics-and-photonic-device: Integrated photonics and photonic devices (value pass)

## Before reading
Integrated photonics puts light-guiding circuits on a chip, usually in silicon, made in the same factories as electronic chips. What is built: transceivers for data centres, modulators, filters, meshes of tunable interferometers (programmable photonic chips, called photonic field-programmable gate arrays by analogy with electronic ones), optical phased arrays that steer a laser beam for LiDAR (laser ranging for vehicles) and lasers or amplifiers bonded onto the chip. The money is in data-centre interconnects (already a mass market), AI hardware, and sensing. Already held: chips that work despite fabrication variation (V-170), multi-die yield (V-171), thermal crosstalk layout (V-172), optical links below the energy of electrical wiring (V-337), three-dimensional photonic crystals (V-342), and programmable processors with non-volatile weights (V-344). So I looked at other things. Before searching I listed candidates: a compiler and fault-tolerant routing for programmable chips (the field has the hardware but no software flow); calibration at thousands of interferometers; non-volatile phase-change cells that do not reach a full phase swing; optical phased arrays with non-ideal pixels; light sources on the chip; stacked multi-layer waveguides to relieve routing congestion; and the months-long redesign cycle of photonic chips.

## Sources
- S1 | https://arxiv.org/pdf/2506.18592 (Chen et al., NEO-PGA: Nonvolatile electro-optically programmable gate array, 2025) | read in full: no (abstract, introduction, discussion; results sections not read) | authors say thermo-optic tuning draws about 10 mW per pi of phase, needs more than 50 micrometres and 100 micrometre spacing; several watts at thousands of elements; phase-change cells reach only about 0.23 pi reversible swing, not enough to switch an interferometer between full states; the belief that phase-change tuning is unreliable was refuted by program-and-verify feedback. Mostly materials and process, with a design side (add redundancy, design for more than 2 pi) | new leaves: 2
- S2 | https://arxiv.org/pdf/2504.01463 (Zhu et al., Versatile silicon integrated photonic processor, 2025) | read in full: no (abstract, introduction, discussion section on limitations and future work; experiments not read) | authors say application-specific photonic chips need several months and substantial cost per design-fabricate-package-test iteration; their own mesh has uncalibratable path-length differences, manual resource assignment will not scale, and an automated compilation flow with fault tolerance (route around dead interferometers) is needed; hybrid systems incur conversion overhead | new leaves: 3
- S3 | https://arxiv.org/pdf/2510.22737 (Gosciniak, Automated control strategy for setting and stabilization of photonic circuits, 2025) | read in full: no (abstract, introduction, conclusion; middle sections not read) | author says static errors from process variation "grow exponentially" with system size; a 2 percent beam-splitter variation can cut accuracy of a feed-forward circuit by almost 50 percent; hundreds of thousands of paths would need monitors. A single-author proposal, not tested at scale | new leaves: 1
- S4 | https://arxiv.org/pdf/2007.12265 (Cala Lesina et al., On the performance of optical phased array technology for beam steering, 2020) | read in full: no (abstract, introduction and beginning of technology survey, conclusion; derivations not read) | authors say optical pixels are not yet sub-wavelength, full-phase and constant-amplitude controllable like microwave ones, so grating lobes and secondary lobes appear; compensation strategies can bring secondary lobes to 1 percent of the main lobe when the phase range is 270 degrees and amplitude varies up to 30 percent | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Silicon_photonics | read in full: no (passages on light sources, multilayer integration) | page says on-chip versus off-chip laser is disputed: an early chip-to-chip link used 16 pJ per bit dominated by the off-chip laser; "some researchers believe an on-chip laser is required, others think it should remain off-chip" because of heat and CMOS compatibility; monolithic multilayer integration has reached three layers | new leaves: 2
- S6 | web search summaries (programmable photonics, optical phased array reviews) | read in full: no (search summary) | summary says a 2026 review finds no optical phased array architecture combining wide field of view, low loss, power efficiency, large scale and manufacturability; and that calibration, not function design, becomes the main challenge as architectures grow (claim attributed to a Utah group; paper not opened) | new leaves: 0 as sole source

## Value leaves
### V: A compiler and place-and-route flow for programmable photonic chips, with automatic fault tolerance when some interferometers are dead
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: makers and users of programmable photonic chips (signal processing, AI, quantum)
- state: stalled
- worth: speculative: S2 says each fixed-function photonic chip redesign takes months; a programmable chip with real software would replace many of them
- model: designed
- obstacles: S2's authors say manual resource assignment "is probably not the proper method" at scale and that an automated compilation flow is needed (design question, software); hardware in S2 also has path-length differences that cannot be calibrated because phase shifters are missing. Current chips handle only tens of optical modes (S3)
- practice: hand-made topologies for each application (S2)
- math: a synthesis algorithm that maps a target transfer function onto a given mesh with dead cells, with a proved existence condition and error bound
- mark: in source
- source: S2

### V: Photonic meshes of a thousand or more modes that configure themselves despite component errors, using local feedback
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: makers of photonic processors
- state: works at toy scale
- worth: speculative: S3 says 2 percent splitter error can cost nearly 50 percent accuracy; programmable circuits "require scaling to hundreds or thousands of modes"
- model: designed
- obstacles: errors accumulate with size; monitoring every path needs on-chip monitors; S3's proposal (Wheatstone-bridge power monitors) is untested at scale (design). Close to V-173 (error growth in optical networks); this leaf is for calibration architecture
- practice: external measurement and per-chip calibration
- math: a mesh topology and local update rule with a proved error bound independent of mesh size
- mark: in source
- source: S3, S6, prior

### V: A non-volatile photonic gate array whose cells deliver a full phase swing, reversibly and repeatably, set by program-and-verify
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: makers of programmable photonics
- state: works at toy scale
- worth: speculative: S1 says thermo-optic tuning would cost several watts at thousands of elements; non-volatile cells cost no holding power
- model: fitted
- obstacles: S1 got only about 0.23 pi reversible swing; the contrast shrinks with repeated large switching, a process issue the authors say "is not fundamental". Materials and process, with a design remedy (build in more than 2 pi of range). Overlaps V-344
- practice: program-and-verify feedback from external monitors
- math: none seen
- mark: in source
- source: S1, prior

### V: Phased arrays for beam steering from imperfect optical pixels, with a guaranteed bound on stray lobes
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: makers of solid-state LiDAR and free-space communication
- state: works at toy scale
- worth: speculative: S4 says mechanical LiDAR is bulky and slow; a 2026 review in S6 says no optical phased array yet combines wide field of view, low loss, efficiency, scale and manufacturability
- model: designed
- obstacles: pixels larger than a wavelength give grating lobes; incomplete phase range and uneven amplitude give long-period lobes (S4: partly physics of pixels, partly design); S4 shows 1 percent lobes are reachable with 270 degrees of phase range and 30 percent amplitude variation, using windowing and compensation
- practice: windowing, reduced steering range, calibration of each element
- math: array patterns and phase compensation rules with a proved sidelobe bound for given pixel limits (S4 gives numerical results, not a proof)
- mark: in source
- source: S4, S6

### V: A silicon photonic transceiver with its laser on the chip and an energy per bit that includes the laser
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: data-centre and processor makers
- state: works at cost
- worth: speculative: S5 says the off-chip laser dominated link energy in an early demonstration (16 pJ per bit)
- model: fitted
- obstacles: heat reduces laser efficiency; CMOS compatibility; the field is split on whether the laser should be on chip at all (S5: materials and packaging, not a design-model matter). Weak leaf for this project
- practice: off-chip lasers; hybrid indium-phosphide-on-silicon lasers
- math: none seen
- mark: in source
- source: S5

### V: Stacked multi-layer waveguide circuits that relieve routing congestion, with a layout algorithm that guarantees low crossing loss
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: makers of dense photonic circuits
- state: works at toy scale
- worth: speculative: unknown; S5 says planar photonic circuits suffer routing congestion and waveguide crossings
- model: designed
- obstacles: only three vertical layers shown (S5); fabrication, plus layout design
- practice: planar routing with crossings
- math: routing of waveguide networks in layers with proved loss and crosstalk bound (a graph layout problem with physical constraints)
- mark: in source
- source: S5

### V: Photonic chips that reach a working product in one fabrication round, using a programmable prototype to validate the function first
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: photonics start-ups and foundries
- state: works at cost
- worth: speculative: S2 says each design-fab-package-test iteration takes months and substantial cost
- model: designed
- obstacles: depends on a programmable chip whose behaviour predicts the fixed one (S2: design, plus the compiler leaf above)
- practice: several iterations
- math: equivalence between a programmed mesh and the fixed layout with a proved error bound
- mark: in source
- source: S2

### V: Hybrid photonic AI clusters with minimal electro-optic conversion at each stage
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- wants: AI data-centre operators
- state: works at toy scale
- worth: speculative: S2's authors say implementing photonics in small parts of an electronic cluster causes power overhead and speed bottlenecks from conversion
- model: designed
- obstacles: architecture and interfaces; the authors give a vision, not a design (design question)
- practice: photonic links only, compute in electronics
- math: a cost model with a proved lower bound on conversions for a given computation graph
- mark: in source
- source: S2

## Impressions
For this topic the pattern is that hardware exists at tens of modes, and missing pieces are software and calibration (S2, S3). Two surprises: S1 refutes a common belief that electrical programming of phase-change cells is too unreliable for precise tuning, since program-and-verify works; but its achieved reversible swing is small, so the claim is partial. S5 shows the on-chip versus off-chip laser question is still open after many years. Where a mathematical result would decide: synthesis and routing on faulty meshes, size-independent calibration, and provable stray-lobe levels. It would not help on laser integration or material loss. Most of these sources are single research papers, not roadmaps, so claims of stalled status are the authors' own statements about future work.

## Not covered
Heterogeneous integration of lithium niobate and III-V, fibre-to-chip coupling and packaging, co-packaged optics roadmaps, optical switching fabrics (held in the parent note), photonic quantum chips (held elsewhere), and mid-infrared platforms.
