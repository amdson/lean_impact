# ENG.electronics: Electronics, semiconductors and chip design (value pass)

## Before reading
This subfield designs and builds integrated circuits (digital logic, memory, analog, radio and photonic), the packages and stacks that join them, sensors, and machine-learning accelerators. The money is very large: the chip industry sells roughly 600 billion dollars a year, and chip design and fabrication cost, yield and power dominate the economics of computing, phones, cars and data centres. Digital design is largely automated and verified by tools. The remaining pain is where the model of the design does not yet govern the result: analog circuits (hand-drawn, layout by experienced people, re-done for each process), the thermal and mechanical behaviour of stacked chips, yield of exotic technologies (flexible, printed), drift of sensors under package stress, and noise in analog computing. Unaided leaves, by topic: (1) electronic design automation: analog circuits synthesized from a specification with a guaranteed meeting of that specification across process, voltage and temperature; analog layout generated correct by construction; (2) hardware arithmetic and cell libraries: optimal or provably smallest adders, multipliers and cell sets for a given process; (3) field-programmable gate array mapping: compilers with a bounded-optimality guarantee; (4) packaging and 3D stacking: thermal and stress design rules that hold for the whole stack; (5) memory: error-correcting codes and layouts that tolerate device drift in dense and in-memory storage; (6) printed electronics: designs whose function survives a stated defect rate; (7) sensors: compensation that provably bounds drift; (8) machine-learning accelerators: analog or low-precision arithmetic with proved accuracy; (9) fab operations: scheduling and process control with guarantees; (10) photonic circuits: designs robust to fabrication variation.

## Sources
- S1 | https://irds.ieee.org/editions/irds2024/ | International roadmap for devices and systems; grand challenges listed (variability, leakage, test cost) | new leaves: 1
- S2 | https://www.electronicdesign.com/technologies/analog/article/21771785/synthesis-edging-into-analog-eda-tool-flows | Why analog synthesis has not become push-button; layout automation failed repeatedly | new leaves: 2
- S3 | https://blogs.sw.siemens.com/semiconductor-packaging/2026/01/26/thermal-management-in-3d-ic-challenges-modeling-and-design-strategies/ | Heat through stacked dies, hotspots, no universal cooling | new leaves: 1
- S4 | https://spectrum.ieee.org/plastic-microprocessor | Plastic processor; yield falls fast with gate count | new leaves: 1
- S5 | https://nap.nationalacademies.org/read/5977/chapter/7 | MEMS packaging is over 80 percent of cost for some systems and no standard method | new leaves: 1
- S6 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10469175/ | Analog in-memory computing: drift and noise limit accuracy; only some workloads reach accuracy | new leaves: 1

## Value leaves
### V: Analog circuits (amplifiers, converters, power regulators) generated from a specification with a proof that they meet it across all manufacturing, voltage and temperature variation
- topic: ENG.electronics.analog-and-mixed-signal-design
- wants: chip makers, especially for older and specialty processes; analog design teams, the scarcest labour in chip design
- state: stalled
- worth: speculative: analog and mixed-signal design is a large share of design effort on most chips, and the 2002-2003 wave of synthesis tools did not enter mainstream use
- model: designed
- obstacles: simplified synthesis models disagree with industrial simulators (design question); huge tradeoff space (design question); simulator gives samples, not guarantees (design question)
- practice: expert hand design with corner simulations and Monte Carlo runs; margins added by experience
- math: a verified abstraction of transistor behaviour with a bound on its error, so a search over circuits yields a certificate for the real circuit
- mark: in source
- source: S2

### V: Analog chip layout produced automatically so that noise, distortion and bandwidth targets are met by construction
- topic: ACM-electronic-design-automation
- wants: analog and radio chip designers
- state: abandoned
- worth: speculative: layout is a main bottleneck of analog schedules (months per block)
- model: fitted
- obstacles: parasitic capacitance and coupling depend on routing in ways models only approximate (design question mostly)
- practice: manual layout then extraction and re-simulation loops
- math: provable bounds on parasitic effects as a function of geometry rules, giving a layout grammar that preserves performance
- mark: in source
- source: S2

### V: Thermal and stress design rules for stacked chips that guarantee no hotspot or warpage failure for any workload within a stated power envelope
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: makers of AI accelerators and memory stacks
- state: works at toy scale
- worth: speculative: heat limits how many layers can be stacked; relaxing it multiplies memory bandwidth per package
- model: designed
- obstacles: heat must pass through lower dies, interface resistance (physics inside the model); workload-dependent hotspots (design question); no single cooling answer (design question)
- practice: finite-element thermal simulation and conservative power limits
- math: worst-case thermal bounds over all workload schedules, and power-scheduling or floorplan constructions that attain them
- mark: in source
- source: S3

### V: Digital logic on flexible or printed substrates that works at useful gate counts despite defect rates that kill most conventional chips
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: makers of smart labels, disposable medical and food sensors
- state: works at toy scale
- worth: speculative: sub-penny computing in every package; today only 4-bit to 8-bit cores with yield falling quickly with gate count
- model: designed
- obstacles: device variability and defects (physics, but a design response is in the model); area-heavy circuits (design question)
- practice: simplify the processor and choose by test; discard failed parts
- math: defect-tolerant logic constructions with proved yield as a function of gate count and defect rate
- mark: in source
- source: S4

### V: Sensors (gyroscopes, pressure, microphones) whose package-induced drift is cancelled with a proved bound, so each need not be individually calibrated
- topic: ENG.electronics.sensors-and-micro-electromechanical-syst
- wants: phone, car and medical-device makers
- state: works at cost
- worth: speculative: packaging is up to 80 percent of cost for some systems (S5); per-unit calibration is a large part of cost
- model: fitted
- obstacles: mismatched thermal expansion, differing per application (physics partly, but compensation is design)
- practice: per-unit factory calibration and stress-isolating packages
- math: error bound for a compensation scheme given a stress model, giving design rules for the layout
- mark: in source
- source: S5

### V: Analog in-memory computing for neural networks with an accuracy guarantee under device drift and noise
- topic: ENG.electronics.accelerators-for-machine-learning
- wants: makers of low-power inference chips for phones, sensors and data centres
- state: works at toy scale
- worth: speculative: order-of-magnitude energy cut for inference; only five of eleven tested workloads kept accuracy within 1 percent after an hour of drift
- model: designed
- obstacles: drift and output noise (physics, but the compensation and training are design); unknown long-term stability (experiment)
- practice: hardware-aware retraining, periodic recalibration
- math: network and encoding constructions with a proved error bound given a noise and drift model
- mark: in source
- source: S6

### V: Dense memory and storage tolerant of drift with codes matched to the device's actual error pattern
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: makers of phase-change, resistive and flash memory
- state: works at cost
- worth: speculative: higher bits per cell is directly more capacity per dollar
- model: fitted
- obstacles: asymmetric, time-dependent errors (physics) but code design is a design question
- practice: generic error-correcting codes with margins
- math: codes designed for asymmetric and drifting error channels with proved decoding thresholds
- mark: own
- source: prior

### V: Provably smallest or fastest arithmetic circuits (adders, multipliers, multiply-accumulate units) for a given cell library
- topic: INF-13
- wants: processor and accelerator designers
- state: works at toy scale
- worth: speculative: arithmetic units dominate accelerator area and energy; a few percent saving applies to every chip
- model: designed
- obstacles: search space grows exponentially with width (design question)
- practice: heuristic and machine-learned search, hand tuning
- math: optimality proofs or constructions with matching lower bounds on depth, area and energy
- mark: own
- source: prior

### V: Field-programmable gate array compilers with optimality bounds and fast, predictable compile times
- topic: INF-21
- wants: users of hardware acceleration in data centres and communications
- state: stalled
- worth: speculative: compile times of hours slow adoption of programmable hardware
- model: designed
- obstacles: placement and routing are hard combinatorial problems (design question)
- practice: heuristics with iteration until timing is met
- math: approximation algorithms with proved quality for placement and routing
- mark: own
- source: prior

### V: Photonic chips designed to work despite fabrication variation, without per-chip tuning heaters
- topic: ENG.electronics.photonic-and-radio-frequency-integrated
- wants: data-centre optical interconnect makers
- state: works at cost
- worth: speculative: tuning heaters consume a large share of optical link power
- model: designed
- obstacles: nanometre-scale width variation shifts resonances (physics, but robust topologies are design)
- practice: thermal tuning per device and trimming
- math: layouts with proved insensitivity (to first order) to width and thickness error
- mark: own
- source: prior

### V: Semiconductor factory scheduling and process control with proved bounds on cycle time and yield loss
- topic: IND-29
- wants: chip fabs
- state: works at cost
- worth: speculative: fabs cost 10 to 20 billion dollars; a few percent of throughput is hundreds of millions per year
- model: fitted
- obstacles: re-entrant flows, uncertain tool failures (design question)
- practice: dispatch rules and simulation
- math: stability and throughput bounds for re-entrant queueing networks with failures
- mark: own
- source: prior

### V: Chip-wide power-delivery networks and clocks with a guaranteed bound on voltage droop under every workload
- topic: ACM-integrated-circuits-power
- wants: processor designers
- state: works at cost
- worth: speculative: voltage margin costs a double-digit percent of power on large chips
- model: designed
- obstacles: workload dependence makes the worst case hard to find (design question)
- practice: simulating selected workloads and adding guard bands
- math: worst-case droop bounds over all current patterns (a convex or dual certificate)
- mark: own
- source: prior

## Impressions
Most strong leaves here are analog, thermal and variation problems where today's answer is a margin plus simulation. Digital design is already well served, which is why the two digital leaves are weak. Analog synthesis and layout are the largest and have a clear history of failed attempts (the 2002-2003 wave), but the obstacle may be the quality of device models rather than missing mathematics, so a result would be decisive only if it comes with a certified abstraction. Stack thermal bounds and analog in-memory computing accuracy are the two with the clearest dollar link (AI hardware). Several held leaves (unreliable parts, timing margins, verified designs) already cover the digital side. Thin: memory and fab leaves are own and lightly sourced.

## Not covered
Device physics and transistor design (mostly physics, not a model-obeying design), lithography and mask optimization, quantum devices (held elsewhere), power electronics, battery and energy-storage electronics.
