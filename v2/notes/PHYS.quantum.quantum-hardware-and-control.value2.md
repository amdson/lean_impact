# PHYS.quantum.quantum-hardware-and-control: Quantum hardware and control (value pass)

## Before reading
Quantum hardware is the engineering of the machines themselves: superconducting circuit chips, trapped ions, arrays of neutral atoms held by laser tweezers, spin qubits in silicon, and the control electronics, wiring, calibration software and decoders around them. The money is in quantum computers, simulators and sensors, but this topic is the layer under them: whether a machine with thousands of qubits can be built so that its parts behave as the design model says. Existing leaves already cover topological qubits (V-347), simulators whose errors are not tuned away (V-348), self-calibrating control for thousands of qubits (V-354), defect-free atom arrays (V-361) and a circuit-protected superconducting qubit (V-566), so I looked for others. Before searching I listed candidates: chips whose qubit frequencies must be fabricated to a tolerance nobody reaches; wiring and crosstalk that grow with qubit count; rare bursts of correlated errors that put a floor under error-corrected memories; decoders that must keep up in real time; ion transport through junctions in two-dimensional traps; the ten or more electrodes per ion; long ion chains whose gates slow down; atom reservoirs that run out; and hand-calibrated systems.

## Sources
- S1 | https://arxiv.org/html/2303.04663 (Osman et al., Mitigation of frequency collisions in superconducting quantum processors, 2023) | read in full: no (abstract, introduction and the simulation framing read; reference list skimmed; methods not read) | authors say the reproducibility of qubit frequencies from fabrication is "hardly sufficient for scaling up beyond tens of qubits"; cross-resonance architecture needs under 6 MHz spread to pass 1000 qubits; they reach 40 MHz (1 percent) and simulate 100 qubits with about 3 frequency collisions. Mostly fabrication, but the choice of architecture (which gate, which frequency pattern) is design | new leaves: 2
- S2 | https://arxiv.org/html/2403.00285v1 (Kosen et al., Signal crosstalk in a flip-chip quantum processor, 2024) | read in full: no (introduction and conclusion and outlook read; measurements not read) | authors say active crosstalk cancellation (measure the crosstalk matrix, apply its inverse) is "prohibitively challenging at scale", so the layout must suppress crosstalk passively; the source of the remaining crosstalk is not known and "there is still no clear lower limit" | new leaves: 2
- S3 | https://arxiv.org/html/2408.13687 (Google Quantum AI, Quantum error correction below the surface code threshold; page dated 2026 revision) | read in full: no (abstract, introduction, section IV start on repetition codes, and the Outlook read) | authors say reaching a logical error of one in a million needs a distance-27 code on 1457 physical qubits; decoding work grows as the code grows; correlated bursts of errors set a floor; calibration software, decoders and compilers must scale | new leaves: 3
- S4 | https://arxiv.org/html/2506.20661 (Bluvstein et al., Architectural mechanisms of a universal fault-tolerant quantum computer, 2025) | read in full: no (abstract, introduction, Discussion and outlook read; methods and extended data not read) | authors say experiments are only about a factor of 2 below threshold; machine-learning decoding "requires more work to ensure scalability"; circuit depth is limited by a depleting atom reservoir, with continuous reloading shown separately on a 3000-atom apparatus | new leaves: 2
- S5 | https://arxiv.org/pdf/1904.04178 (Bruzewicz et al., Trapped-Ion Quantum Computing: Progress and Challenges, 2019) | read in full: no (section on architectures for scaling: linear arrays, two-dimensional arrays and the quantum charge-coupled device, ion transport and junctions; and the Outlook start. Later sections on integrated technology not read) | authors say gates in a long chain slow down and suffer mode crosstalk; the fix proposed for a 50-ion chain "has yet to be demonstrated experimentally"; two-dimensional transport needs junctions, which are complex | new leaves: 3
- S6 | web search result summary on QCCD (quantum charge-coupled device) scaling, mentioning a 2026 preprint arXiv 2605.17824 on time-division-multiplexed voltage control | read in full: no (search summary) | summary says about ten electrodes per ion make vacuum feedthroughs the bottleneck, and junction transport of mixed-species crystals with low heating is open | new leaves: 1 (weak)

## Value leaves
### V: A superconducting chip design whose frequency plan works despite the unavoidable spread in qubit frequencies from fabrication, so that thousands of qubits can be built without sorting or after-the-fact trimming
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of superconducting quantum computers
- state: works at toy scale
- worth: speculative: every superconducting machine beyond a few hundred qubits depends on it; yield of working chips sets the cost of the machine
- model: designed
- obstacles: fixed-frequency designs need under 6 MHz spread for 1000 qubits while the best reported is 40 MHz (S1: fabrication, but the authors also say the architecture choice decides how much spread can be tolerated, a design question); laser trimming of junctions is a hand-run fix (S1)
- practice: process tuning and laser annealing of junctions; simulation of average collision counts (S1)
- math: a frequency allocation pattern (a colouring of the qubit graph by frequency) with a proved bound on collisions given the fabrication spread, or a gate scheme whose collision conditions are provably rarer
- mark: in source
- source: S1

### V: A wiring and layout rule for superconducting chips that keeps control-line crosstalk below a fixed bound at any qubit count, without measuring and inverting a crosstalk matrix
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of large superconducting processors
- state: works at toy scale
- worth: speculative: crosstalk limits how many qubits one control system can address (a 2026 search summary mentions a Physical Review Letters paper framing wiring crosstalk as the limit)
- model: designed
- obstacles: the authors measured about -40 dB on 25 qubits but "further investigations into the source of crosstalk would be required"; unclear whether bumps and through-silicon vias add crosstalk (S2: understanding, partly experiment, partly electromagnetic design); active cancellation does not scale (S2)
- practice: measure the matrix and cancel it, fine for tens of qubits (S2)
- math: a layout family with an electromagnetic-coupling bound independent of array size, for instance by a shielding or routing construction with a proved decay of coupling with distance
- mark: in source
- source: S2

### V: Error-corrected quantum memories that do not hit a floor from rare bursts of correlated errors across the whole chip
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of fault-tolerant quantum computers
- state: works at toy scale
- worth: speculative: algorithms of commercial interest need logical error rates around 10^-10 or lower (S3 cites this range); a floor above that blocks them
- model: designed
- obstacles: S3 reports bursts every few seconds in earlier devices giving a floor near 10^-6, reduced to roughly one burst an hour (floor near 10^-10) in newer ones; the authors call identifying and mitigating this mechanism "integral". Cause is physical (energy impacts), but whether codes and layouts can be made tolerant of a burst across many qubits is a design question
- practice: chip shielding and device changes lowered the rate; minimum-weight matching decoders (S3)
- math: a code and decoder pair with a proved logical error rate under a model where many adjacent qubits fail together for a few hundred microseconds
- mark: in source
- source: S3

### V: A real-time decoder for error-corrected superconducting machines that keeps up as the code grows to a thousand physical qubits per logical qubit
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of fault-tolerant quantum computers
- state: works at toy scale
- worth: speculative: without it no large machine runs error correction in real time
- model: designed
- obstacles: S3 achieved 63 microsecond latency at distance 5 with 1.1 microsecond cycles, but notes syndrome data per cycle grows quadratically with distance, and the authors list scalable decoders among the open challenges. Design question (algorithm and hardware architecture)
- practice: matching decoders with some accuracy loss; S4 uses machine-learned decoders on graphics processors and says scalability needs more work
- math: a decoder with proved worst-case latency that is constant or logarithmic in code size, with a proved accuracy loss against the best decoder
- mark: in source
- source: S3, S4

### V: Error-correcting codes that cut the overhead of the surface code for chips limited to neighbour connections
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of superconducting machines
- state: works at toy scale
- worth: speculative: S3 says one in a million logical error needs 1457 physical qubits per logical qubit with the surface code; a tenfold saving would change machine size by a factor ten
- model: designed
- obstacles: better codes need long-range connections that planar chips lack; the authors say overheads "will reduce with advances in error correction protocols". Design question; the prior held leaf on fewer physical bits per reliable bit is general, this one is for fixed local wiring
- practice: surface code with matching decoders (S3)
- math: a code family with constant rate that is realisable on a two-dimensional nearest-neighbour layout (possibly with a few long-range couplers) with a threshold proof
- mark: in source
- source: S3, prior

### V: Neutral-atom quantum computers that run for hours: continuous atom reloading with error correction and circuit depth no longer capped by the atom reservoir
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of neutral-atom computers
- state: works at toy scale
- worth: speculative: deep algorithms need hours of operation
- model: designed
- obstacles: in S4 maximum circuit depth is limited by the reservoir, and continuous operation of over 3000 atoms was shown on a separate apparatus, not yet joined with logical operations. Mostly engineering integration, partly a design question of how to schedule reloading with error correction cycles
- practice: mid-circuit reuse of atoms gave a hundredfold faster cycle rate (S4)
- math: a schedule of atom reloading, loss detection and syndrome rounds with a proved effect on logical error
- mark: in source
- source: S4

### V: Treating lost atoms and ions as known erasures: codes and decoders whose guarantees are written for loss as well as for flips
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of neutral-atom and ion machines
- state: works at toy scale
- worth: speculative: S4 used loss detection plus learned decoding to reach 2.14 times better-than-threshold in a four-round test
- model: designed
- obstacles: threshold theory mostly assumes flip errors; practice uses ad hoc learned decoders (S4). Design and theory
- practice: machine-learned decoding (S4)
- math: threshold theorems for mixed erasure and flip noise with leakage and loss for the specific codes used (surface and small high-rate codes)
- mark: own
- source: S4

### V: Ion computers that move chains through two-dimensional junctions with low heating, so that any ion can be brought next to any other
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of trapped-ion machines
- state: works at toy scale
- worth: speculative: the quantum charge-coupled device layout has been the intended route past about 50 ions since 2002
- model: designed
- obstacles: S5 says 2D needs junctions and a 2D electrode layout, and transport must not heat the ions; most large demonstrations stay one-dimensional or nearly so (S6 summary: mixed-species crystals through junctions remain open). Transport speed: 50 metres per second with 0.1 quanta of heating has been shown on a straight line (S5). Design question for waveforms and trap geometry, partly experiment
- practice: hand-tuned voltage waveforms
- math: voltage waveform design with a proved bound on motional excitation at the end of a junction crossing, as a control problem
- mark: in source
- source: S5, S6

### V: Gate pulses for chains of 50 or more ions that give high fidelity between any pair despite the crowded set of motion modes
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of trapped-ion machines
- state: stalled
- worth: speculative: a 50-ion single chain would be a simpler machine than a 2D trap
- model: designed
- obstacles: S5 says gate speed falls as the chain lengthens and unwanted mode crosstalk rises; the pulsed-control proposal for a 50-ion chain "has yet to be demonstrated experimentally" and is "unlikely to be an efficient way to scale", though the 2019 review's authors do not say the effort stopped; the stalled label is my reading. Design question (pulse design)
- practice: shorter chains; modular trap designs
- math: pulse sequences with a proved bound on residual coupling to all modes and on heating sensitivity for N ions
- mark: in source
- source: S5

### V: Ion trap control that does not need ten wires per ion: multiplexed or integrated voltage control at cold temperature
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of trapped-ion machines
- state: works at toy scale
- worth: speculative: wiring is called the system bottleneck in the search summary
- model: designed
- obstacles: about ten electrodes per ion; plus voltages of 10 V need amplifiers whose heat load strains the cryostat (S6, summary only, a preprint not checked). Design question (circuit and multiplexing scheme)
- practice: room-temperature electronics with many feedthroughs
- math: none seen
- mark: in source
- source: S6

### V: Calibration and compiling software for error-corrected machines that scales to many logical operations
- topic: PHYS.quantum.quantum-hardware-and-control
- wants: builders of fault-tolerant quantum computers
- state: works at toy scale
- worth: speculative: S3's authors say calibration protocols, decoders and logical compilers must scale to multi-code operations
- model: designed
- obstacles: today expert-tuned; related to V-354, which covers control settings; this leaf is the whole software stack. Design question
- practice: hours-stable operation on 100 qubits (S3)
- math: none seen
- mark: in source
- source: S3, prior

## Impressions
All five readable sources put the next barrier in design or architecture rather than basic physics: frequency plans, wiring layouts, code overhead, decoder speed, transport schedules. A surprise: S3 shows the correlated burst problem moved from every ten seconds to about once an hour on newer chips, so the floor is now about 10^-10, not 10^-6 as I believed. Another: the Harvard paper stresses that fixed-physics-based design principles (entropy removal versus logic) still emerge from experiment, so theory there is catching up. Mathematics looks decisive for decoder latency, bursts and loss-aware thresholds; it would not help with fabrication spread beyond choosing a tolerant pattern.

## Not covered
Spin qubits in silicon, photonic and microwave-to-optical links, cryogenic CMOS control chips, dilution refrigerator limits, and qubit materials loss (two-level defects). I did not read the 2026 Bluefors crosstalk paper or the QCCD preprint.
