# PHYS.quantum: Quantum physics and quantum information (value pass)

## Before reading
The subfield builds and runs quantum computers (superconducting circuits, trapped ions, neutral atoms, photons, spin qubits), quantum simulators (devices that mimic a chosen quantum material), quantum networks that distribute entanglement over fibre, and quantum sensors (diamond defects, atom interferometers). Money lies in drug and materials design, secure and scalable links between quantum machines, and navigation or medical sensing. Already held: far fewer physical bits per reliable bit (V-001) and photonic loss budgets by proof (V-184). Stalled or lab-only capabilities I can think of, by topic. Error correction: error-corrected analog simulators (no cheap mitigation that scales), decoders fast enough for real-time use. Algorithms: loading classical data into a quantum state cheaply (quantum random access memory), a convincing chemistry advantage, quantum machine learning (largely stripped by classical "dequantized" algorithms). Hardware and control: topological qubits (stalled by the retracted 2018 result and ambiguous signals), crosstalk-free control of thousands of qubits, calibration that is not hand-tuned, wiring and cryogenic control of million-qubit chips, modular machines linked by optical interconnects. Networks: repeater chains beyond tens of km without trusted nodes, microwave-to-optical converters (the link between superconducting chips and fibre), network protocols and resource allocation for heterogeneous hardware. Sensing: a navigation-grade quantum inertial unit, standard "sensor-grade" diamond, magnetic-map navigation. Simulation: certifying a large analog simulator is right when nothing classical can check it.

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/2305.08696 (Scaling Limits of Quantum Repeater Networks) | read in full: yes | Photon loss, accumulated fidelity loss per swap, costly distillation, measurement noise; designer levers are node count, spacing, distillation rounds; best chain about 115 km under default settings | new leaves: 1
- S2 | https://ar5iv.labs.arxiv.org/html/2003.04500 (Practical verification protocols for analog quantum simulators) | read in full: yes | No way to check a big analog simulator; each protocol misses some errors (static miscalibration, crosstalk); the randomized protocol's classical cost grows quickly past tens of qubits | new leaves: 1
- S3 | https://www.quantamagazine.org/major-quantum-computing-strategy-suffers-serious-setbacks-20210929/ | read in full: yes | Nobody has convincingly shown a single Majorana mode; look-alike states mimic the signal; authors "fooled themselves"; physics idea judged sound | new leaves: 1
- S4 | https://ar5iv.labs.arxiv.org/html/1912.06938 (Quantum Simulators: Architectures and Opportunities) | read in full: yes (first 96%) | Device variability needing slow individual calibration, crosstalk that scales with size, benchmarking tools that break at 10-50 qubits, "theoretical design of benchmarking and error-correction tools is in its infancy" | new leaves: 2
- S5 | https://arxiv.org/html/2509.26349v1 (Microwave-to-optical transduction review) | read in full: no (first 100k of 174k characters) | Efficiency must exceed 1/2 with added noise well below one photon; efficiency/noise trade-off from commutation relations; weak coupling forces high pump power and heating; best membrane device 0.47 efficiency but total qubit-to-optical efficiency about 8e-4 | new leaves: 1
- S6 | https://ar5iv.labs.arxiv.org/html/2212.10820 (Azuma et al., Quantum repeaters) | read in full: no (first 100k of 348k characters) | Photon loss; probabilistic protocols versus demanding deterministic ones; heralding delay; trusted relays; "not possible with existing technology" | new leaves: 1
- S7 | search summaries only: quantum sensing deployment (McKinsey, Cosylab, Quantum Diamond Workshop 2511.11791, military review 2103.12548) | read in full: no | Miniaturising laser cooling, integrating one inertial unit, no consensus on "sensor-grade" diamond, reproducibility; judged engineering and manufacturing not physics | new leaves: 1
- S8 | search summaries only: chemistry advantage (2512.13657, 2009.12472, NERSC 2509.09882) and QRAM (2310.03011 etc.) | read in full: no | Resource estimates span orders of magnitude; data loading assumed free; dequantization | new leaves: 2

## Value leaves
### V: A network that distributes entanglement over hundreds of kilometres with no trusted relay, using a chain whose node spacing and purification schedule are chosen once and known to work
- topic: PHYS.quantum.quantum-communication-and-networks
- wants: telecom carriers, quantum-computer makers wanting to link machines, national labs
- state: works at toy scale
- worth: speculative: linking quantum machines is the route to scale for several hardware makers; the same capability makes a quantum internet worth, in market forecasts, tens of billions of dollars per year
- model: designed
- obstacles: S1 attributes range (about 115 km at default settings, 267 km with perfect devices) to the combined effect of loss, swap noise and distillation cost, and finds the schedule matters (design). S6 lists probabilistic versus deterministic protocol trade-offs and heralding delay (design) and fibre loss and memory quality (physics/experiment).
- practice: optimization by search on a fixed model (S1 uses a genetic algorithm); lab links of a few nodes
- math: a closed-form optimum or proved extremal schedule for mixed purification, swapping and spacing under noise, including heterogeneous links, with a bound on achievable distance
- mark: in source
- source: S1, S6

### V: A certificate that a large analog quantum simulator is computing the model it was told to, when no classical computer can check it
- topic: PHYS.quantum.quantum-algorithms
- wants: materials and chemistry researchers using simulators, funders judging quantum advantage claims
- state: works at toy scale
- worth: speculative: without it a quantum simulator's answers on the hardest problems cannot be trusted, and these are the problems it exists to solve
- model: designed
- obstacles: S2 says each protocol misses some errors and the sensitive one costs too much classical computing past tens of qubits (design). S4 says benchmarking for analog devices is "in its infancy" (design). A 2024 paper (seen in search only) argues many checks can be spoofed.
- practice: comparison with classical numerics at small size, time-reversal tests, hand calibration
- math: a verification scheme whose cost grows polynomially, with proved sensitivity to all errors above a stated size
- mark: in source
- source: S2, S4

### V: Topological qubits that are built and recognised as such
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: Microsoft and academic groups, anyone wanting qubits with built-in error resistance
- state: stalled
- worth: speculative: if real, error correction overhead could fall by orders of magnitude
- model: designed
- obstacles: S3 (Quanta, Delft retraction): no convincing single Majorana mode, look-alike states, data selection; the community blames materials and identification, with the braiding idea judged sound. This is mostly physics/experiment, but the question of which measurable signature proves the device has the intended topology is a design/specification question.
- practice: tuning devices until a signal appears; a protocol of five diagnostic signatures proposed by critics
- math: a decision-grade test, with proved false-positive rate, separating topological from trivial zero-energy states from realistic transport data
- mark: in source
- source: S3

### V: Quantum simulators whose errors are not tuned away device by device, with crosstalk that does not grow with system size
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: simulator builders, materials scientists
- state: works at toy scale
- worth: speculative: lets simulators of strongly correlated materials grow past what experts can tune by hand
- model: designed
- obstacles: S4 names device-to-device variability needing slow individual calibration, wiring and crosstalk limits (design/engineering), and unwanted Hamiltonian terms and decoherence (physics). The authors say the best method so far is to "address every imperfection individually."
- practice: expert hand calibration of each device
- math: robustness bounds showing which imperfections preserve the target low-energy behaviour, and a mitigation scheme with proved scaling, short of full error correction
- mark: in source
- source: S4

### V: Loading classical data into a quantum computer at logarithmic cost (quantum random access memory), without a memory of exponentially many parts
- topic: PHYS.quantum.quantum-algorithms
- wants: quantum machine learning and linear-algebra users, finance and search
- state: stalled
- worth: speculative: the exponential speedup of many data-heavy quantum algorithms depends on it
- model: designed
- obstacles: search summaries (S8): needs about N qubits for N items, error correction may cancel the gain, dequantization removed many claimed speedups; whether large devices are practical is "open". This is a design question (architecture and encoding), partly physics (fan-out noise).
- practice: use of classical preprocessing, small datasets only
- math: a loading architecture with proved poly-log resources and noise-resilient access, or a proof that none exists
- mark: in source
- source: S8

### V: A chemistry calculation, on a quantum computer, that classical methods cannot match, with a resource count everyone agrees on
- topic: PHYS.quantum.quantum-algorithms
- wants: pharmaceutical and catalysis companies, battery and fertiliser makers
- state: stalled
- worth: speculative: S8 notes the economic benefit is not yet clearly defined; catalysts and batteries are very large markets
- model: designed
- obstacles: S8: resource estimates span orders of magnitude; a Google-led study doubts large systems are reachable; classical baselines keep improving. Mostly a design/algorithm question.
- practice: classical methods (density functional, coupled cluster) and small quantum experiments
- math: algorithms with better state preparation and proved cost, or proved lower bounds saying where no advantage exists
- mark: in source
- source: S8

### V: A converter between microwave signals (superconducting chips) and light (fibre) that keeps quantum information
- topic: PHYS.quantum.quantum-communication-and-networks
- wants: superconducting quantum computer makers (IBM, Google), network builders
- state: works at toy scale
- worth: speculative: the only route known for linking superconducting machines across rooms or cities
- model: designed
- obstacles: S5: efficiency must exceed 1/2 with low noise; best devices reach 0.47 with high noise, or about 1e-2 with low noise; limits from commutation relations (physics), and cooperativity, mode volume, pump power, material choice (design).
- practice: device-by-device trial of materials (thin-film lithium niobate, membranes, magnon systems)
- math: design bounds that give the best achievable efficiency, noise and bandwidth trade-off for a given coupling and loss, and an optimal multi-mode layout
- mark: in source
- source: S5

### V: A chip-scale quantum inertial navigation unit that works without satellite signals
- topic: PHYS.quantum.quantum-sensing-and-metrology
- wants: aircraft, ships, defence, mining
- state: stalled
- worth: speculative: navigation without satellite signals; sector reports describe a multi-billion dollar market
- model: fitted
- obstacles: S7: miniaturising laser cooling while keeping coherence; integrating one sensor into one inertial unit; manufacturing consistency. Authors attribute this to engineering rather than physics, but I have not read a source that says design question.
- practice: lab and ship trials; field magnetic map navigation with diamond sensors reported to more than double accuracy
- math: none seen
- mark: in source
- source: S7

### V: A sensor-grade standard for diamond defect material, with a specification that predicts sensor performance
- topic: PHYS.quantum.quantum-sensing-and-metrology
- wants: diamond suppliers, magnetometer makers
- state: works at cost
- worth: speculative: unlocks supply for medical, geophysical and navigation sensors
- model: fitted
- obstacles: S7: no consensus on "sensor-grade", yield limits in etching and polishing; materials/supply chain, not design.
- practice: grade by trial on finished sensors
- math: none seen
- mark: in source
- source: S7

### V: Quantum control that finds its own gate settings for thousands of qubits, with a guaranteed bound on crosstalk
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: trapped-ion and neutral-atom machine builders
- state: works at toy scale
- worth: speculative: calibration labour is a bottleneck for scale
- model: designed
- obstacles: search summaries: crosstalk grows with qubit number, gate fidelity short of about 99.9% needed for low overhead; mitigation is by composite pulses and spectral separation; mixed physics and design.
- practice: expert calibration, in-line recalibration at millisecond cycles
- math: control pulse families with a proved crosstalk bound that holds as the array grows
- mark: own
- source: prior

### V: A quantum network protocol stack and scheduler for repeaters from different makers that share standards
- topic: PHYS.quantum.quantum-communication-and-networks
- wants: network operators
- state: abandoned
- worth: speculative: standard interfaces are a precondition for any network larger than a lab testbed
- model: designed
- obstacles: a search summary of a thesis says there are no agreed interfaces, wavelengths or detector characteristics; design/standards.
- practice: bespoke testbeds
- math: scheduling and resource-allocation algorithms with proved fairness and throughput under heralded entanglement
- mark: own
- source: prior

## Impressions
Most real stalls here are physics or materials (topological qubits, transducers' trade-off, diamond), where mathematics helps only at the edges. The clearest mathematical openings are design-side: a repeater schedule that is provably optimal, a verification scheme for analog simulators that scales, and a loading scheme for data. The verification leaf stands out because the authors themselves say theory is "in its infancy" and the capability (trusting a machine that cannot be checked) has no testing substitute. Surprise: most sensing stalls are manufacturing, not design. Caution: pages S5 and S6 were read only in part, and S7 and S8 are search summaries only, so those leaves are weaker.

## Not covered
Quantum error correction decoders, spin-qubit wiring and cryogenic control, photonic hardware loss, quantum metrology theory (entangled sensor networks), atomic clocks and time distribution, quantum thermodynamics.
