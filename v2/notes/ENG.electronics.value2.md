# ENG.electronics: Electronics, semiconductors and chip design (value pass)

## Before reading
This subfield designs and builds integrated circuits, the stacks and packages that join them, sensors, and machine-learning chips. The industry sells about 600 billion dollars a year, and the cost of design, power and yield sets the economics of computing. Round one gave guarantee-style leaves (analog synthesis, thermal rules, drift codes). This round looks at what the field promised and then dropped or only shows in the laboratory. By topic. Electronic design automation: clockless (asynchronous) design, which Intel prototyped in 1997 at three times the speed and half the power and then shelved; high-level synthesis (hardware generated from ordinary C code), on the market over 15 years yet still needing hardware experts; reversible and adiabatic logic that recycles switching energy. Packaging and integration: wafer-scale chips (failed in the 1980s on yield, revived by Cerebras and by silicon-interconnect wafers); monolithic three-dimensional chips built layer on layer, held back by the low-temperature limit and 2D-only design tools. Device and emerging technology: carbon nanotube logic (purity, placement and variability stalled it near 178 transistors in 2013, then a 16-bit processor); molecular and crossbar electronics (the defect-tolerant Teramac idea of configuring around a quarter million defects, then fading); neuromorphic chips with no agreed programming model. Memory and machine learning: analog in-memory computing, and self-timed memory. Fab and sensors: held in round one. Money lies where one design flaw multiplies over millions of chips, or where a technology could cut energy per computation by orders of magnitude.

## Sources
- S1 | https://semiengineering.com/asynchronous-design-is-it-time-yet | read in full: yes | Intel's own scientist: cost and schedule of changing methodology, not the circuit; testability and timing margin are methodology gaps; metastability is circuit-level; tools shifted to clock-tree synthesis (design and economics, not physics) | new leaves: 1
- S2 | https://spectrum.ieee.org/reversible-computing | read in full: yes | Resonator quality, integration of efficient resonators with logic, no design tools for reversible circuits, recovered energy lost in power supply in 1990s chips (mostly design and integration; resonator loss is physics) | new leaves: 2
- S3 | https://arxiv.org/html/2410.22352 (Neuromorphic Programming) | read in full: yes | No accepted computational model, no abstraction that covers changing (plastic) hardware, almost no formal guarantees, composition libraries only beginning (design question) | new leaves: 1
- S4 | https://www.nextplatform.com/2019/02/11/giving-waferscale-processors-another-shot | read in full: yes | Yield historically; now bonded known-good dies on silicon interconnect; power delivery, thermal and full-scale yield not addressed; commercial viability doubted | new leaves: 1
- S5 | https://semiengineering.com/challenges-in-using-hls-for-fpga-design | read in full: yes | Restricted C subset (guidelines over 1000 pages), designer must expose parallelism, type data and place directives by hand (tool and design question; vendor-sponsored) | new leaves: 1
- S6 | search results: carbon nanotube review (arxiv 2509.00947, PDF unreadable by fetch), Physics Today 2019, IBM 2012 | read in full: no | Purity above 99.99 percent, placement, chirality spread, doping variability; defect-tolerant layout the stated route | new leaves: 1
- S7 | search results: monolithic 3D (Boston University tutorial, Georgia Tech DAC 2023, CEA-Leti) | read in full: no | Top tier below about 400 C, thermal coupling, 2D place-and-route unusable; tier partitioning and 3D routing gaps | new leaves: 1
- S8 | search results: molecular electronics, Teramac, IEEE Spectrum history | read in full: no | Poor control of electrode-molecule interface, half-select problem in crossbars, silicon kept improving | new leaves: 1
- S9 | search results: wafer-scale history (Trilogy), asynchronous, neuromorphic, reversible | read in full: no | as above | new leaves: 0

## Value leaves
### V: Clockless (asynchronous) processors that are designed, tested and checked with the same push-button tool flow as clocked chips, removing clock-tree power and worst-case timing margins
- topic: ACM-electronic-design-automation
- wants: makers of low-power and internet-of-things chips; processor designers
- state: abandoned
- worth: speculative: Intel's 1997 prototype ran 3 times faster at half the power (S1); clock distribution and timing margin are a double-digit share of power on large chips
- model: designed
- obstacles: test (scan chains and automatic test-pattern tools assume a clock; design question); no standard way to describe clockless logic and tools assume clocked timing (design question); metastability at clock-domain crossings (circuit, partly physics). Intel's Ken Stevens attributes the shelving to cost and schedule of a new methodology (S1)
- practice: clock gating, many clock domains (over 150 in some designs), and razor-style margin trimming
- math: a compositional specification and verified timing and test theory for handshake circuits, so correctness and testability are checked per component and compose
- mark: in source
- source: S1

### V: Computers that recover most of the energy of each switching step (reversible and adiabatic logic) and so run at far less than today's energy per operation
- topic: ACM-emerging-technologies
- wants: data-centre operators, makers of power-limited inference chips
- state: stalled
- worth: speculative: claimed up to 4000 times efficiency gain 10 to 15 years out (S2); conventional logic efficiency is expected to plateau this decade
- model: designed
- obstacles: resonator quality (physics, but the circuit around it is a design question); energy recovered inside the chip lost again in power supply (design, system level); no synthesis tools or reversible gate libraries, so adiabatic circuits are laid out by hand (design question). Frank and Vaire Computing attribute it to integration and missing tools (S2)
- practice: the 2025 prototype recovers 50 percent of energy in the resonator circuit only (S2)
- math: synthesis of reversible circuits with minimal garbage and "decomputation" cost, and clocking schedules with proved energy bounds given a resonator quality
- mark: in source
- source: S2

### V: Reversible-logic compiler: ordinary programs turned into reversible circuits with the least extra memory and recomputation
- topic: ACM-emerging-technologies
- wants: whoever builds the reversible hardware above
- state: works at toy scale
- worth: speculative: without it the 4000 times figure cannot be reached on real programs; a precondition for the leaf above
- model: designed
- obstacles: Bennett's decompute trades memory against time, optimal pebbling-style schedules unknown for real programs (design question)
- practice: hand design of small adders and multipliers
- math: space-time tradeoff bounds for reversible simulation and algorithms attaining them on program structures
- mark: own
- source: S2

### V: Chips with no agreed programming model (neuromorphic spiking chips) that can be programmed with a stated, checkable meaning of the program, so applications move between chips
- topic: ENG.electronics.accelerators-for-machine-learning
- wants: makers of always-on sensors and edge devices; vendors such as Intel (no plans to productise Loihi, as reported)
- state: stalled
- worth: speculative: milliwatt-level always-on sensing for billions of devices; commercial uptake so far near zero
- model: designed
- obstacles: no accepted computational model; abstractions assume fixed hardware but plastic hardware changes while it computes; noise and unobservable analog state; no formal guarantees (S3, all design questions; only matching to analog physics is experimental)
- practice: hand tuning per chip; converting trained conventional networks to spikes, which is generally suboptimal (S3)
- math: a semantics for continuous-time, noisy, plastic networks with an error bound between abstract program and physical machine, and a compositional library of primitives
- mark: in source
- source: S3

### V: Wafer-scale processors (a whole wafer as one machine) that tolerate any defect pattern, with power delivery and cooling designed with the wafer
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: builders of AI training systems
- state: works at cost
- worth: speculative: simulation shows 5.2 times average speedup and 22.5 times energy-delay gain for a 40-GPU wafer against packages (S4); a single machine of that size would change training cost
- model: designed
- obstacles: yield historically (Amdahl: needed 99.99 percent, per Wikipedia; now handled by bonding tested dies or spare cores); power delivery and heat of a whole wafer not addressed in S4; commercial viability doubted by S4. Mostly design questions
- practice: Cerebras ships one design with core-level redundancy; bonded-die prototype of ten dies (S4)
- math: routing and sparing schemes with proved connectivity of the working fabric under random defects, and power-grid bounds over a wafer
- mark: in source
- source: S4

### V: Hardware generated from ordinary C code that matches an expert's circuit, with no pragmas, rewrite or expertise needed
- topic: INF-21
- wants: software teams using accelerators; FPGA vendors
- state: stalled
- worth: speculative: hardware designers are scarce; tools exist over 15 years yet adoption stays narrow (S5)
- model: designed
- obstacles: restricted C subset with guidelines over 1000 pages; parallelism, data widths and partitioning left to the designer (S5, design and tool questions; source is vendor-sponsored)
- practice: designer rewrites code and tunes directives by hand over many iterations
- math: a verified compiler from a general program to a pipelined circuit with proved resource and latency bounds, plus automatic bit-width inference with proved error
- mark: in source
- source: S5

### V: Stacked logic built layer on layer on one wafer (monolithic three-dimensional chips) with automatic partitioning, placement and routing in 3D and a thermal guarantee
- topic: ENG.electronics.packaging-three-dimensional-integration
- wants: chip makers seeking density without a smaller transistor node
- state: works at toy scale
- worth: speculative: CEA-Leti reported 55 percent area cut and half the energy-delay for a 14 nm programmable chip (S7); no commercial chip yet
- model: designed
- obstacles: upper layer must be made below about 400 C (physics/process); design tools are 2D and use "pseudo-3D" tricks; tier partitioning, 3D routing and thermal analysis gaps (design questions, S7)
- practice: pseudo-3D flows on 2D tools, lab demonstrations
- math: partitioning and routing algorithms for 3D with approximation bounds, and thermal bounds across tiers
- mark: in source
- source: S7

### V: Carbon nanotube logic that works at chip scale because the layout is designed to survive wrong-type and misplaced tubes
- topic: ENG.electronics.device-physics-and-transistor-design
- wants: makers of low-energy processors beyond silicon scaling
- state: stalled
- worth: speculative: claimed energy-delay gains of several times over silicon; 178 transistors in 2013 and a 16-bit processor later, no process qualified (S6)
- model: designed
- obstacles: purity above 99.99 percent not met by growth, placement of tubes, chirality spread and doping variability (S6: Rogers group, IBM, Physics Today; mainly materials and process, but the 2025 review says chip scale is only viable with defect-tolerant layout, a design question)
- practice: post-growth sorting and per-circuit tests
- math: logic synthesis that is correct for any pattern of metallic or missing tubes up to a stated fraction, with area bounds
- mark: in source
- source: S6

### V: Molecular and crossbar memory and logic built from unreliable switching elements, configured around defects like the Teramac machine did
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: makers of dense memory and logic beyond lithography
- state: abandoned
- worth: speculative: crossbar density is far above transistor memory if the half-select and defect problems are solved by design
- model: designed
- obstacles: half-select leakage and irregular switching in crossbars; poorly understood electrode-molecule interface (S8: NIST, review articles; mixed physics and design); silicon kept improving (S8, economics)
- practice: hybrid designs with silicon control circuits
- math: defect-mapping and configuration schemes with proved routing success at stated defect rates, and selector-free crossbar read codes
- mark: in source
- source: S8

### V: Analog and self-timed memory arrays whose read and write timing is derived from the cell itself rather than margins
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: makers of cache and embedded memory
- state: works at toy scale
- worth: speculative: self-timed cache showed over 22 percent energy gain and 25 percent faster access (S1, a small result)
- model: designed
- obstacles: same methodology and test gaps as clockless logic (design)
- practice: replica-bitline timing with margin
- math: timing-closure conditions for self-timed arrays under variation, with proved margin bounds
- mark: in source
- source: S1

### V: Test and certification of clockless or reversible chips by construction, so the test is derived from the design
- topic: ACM-hardware-robustness-test
- wants: makers of any of the stalled technologies above
- state: stalled
- worth: speculative: test cost and no scan chain are named in S1 as a barrier to clockless adoption
- model: designed
- obstacles: handshake signals are internal; the proposal of exposing links and joints exists (S1, design)
- practice: custom test hardware per design
- math: testability theorems for handshake pipelines (fault coverage as a function of exposed signals)
- mark: in source
- source: S1

## Impressions
The pattern across clockless logic, reversible logic, wafer-scale, high-level synthesis and neuromorphic chips is the same: the circuit idea works in a lab, and what stalls it is a missing design methodology (tools, test, a semantics that says what the program means on the chip) plus the cost of leaving the clocked, verified flow. These are the places where a mathematical result looks most useful: a compositional theory for handshake circuits, a programming semantics for noisy plastic hardware, reversible-circuit space-time bounds. Carbon nanotube and molecular leaves are weaker: the blocker there is mostly materials (purity, placement), though defect-tolerant logic is a real design lever. Wafer-scale is closer to working, so math would add little except power and routing bounds. Caveat: Intel's own account stresses economics over circuit failure, so a math result alone would not restart clockless logic without tools. I could not open the carbon nanotube review as text (PDF unreadable), so that leaf rests on search summaries.

## Not covered
Transistor device physics, lithography, quantum, superconducting and spintronic logic, optical computing, power electronics. Also I did not verify the 16-bit nanotube processor claim in a read page.
