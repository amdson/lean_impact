# ENG.electronics.printed-and-flexible-electronics: Printed and flexible electronics (value pass)

## Before reading
Printed and flexible electronics builds circuits by depositing inks (inkjet, screen, gravure) or thin films onto plastic foil or paper instead of etching silicon. The pitch is very low cost per item, even in small runs, and bendable or skin-conforming form: smart packaging, disposable diagnostic strips, smart bandages, wearable patches, large-area sensor skins, near-field radio tags. The money is in items sold by the billion at cents each (food and drug packaging, labels), and in health monitoring. The technology is weak: feature sizes of tens of microns, speeds from hertz to kilohertz, usually one transistor polarity only (n-type, with a resistor as the load), big variation from item to item, short operating lifetime of organic materials. What is already held in the tree: V-133 (digital logic at useful gate counts despite defects). The two nearest neighbours are the carbon-nanotube and monolithic-3D leaves held under other topics. From memory, the stalled or laboratory-only items here are: (1) a general-purpose programmable processor that fits a printed power budget (the 2021 plastic 32-bit Arm core with about 18,000 gates exists, but it is a research demonstrator, not a product); (2) a design automation flow for printed technologies, which have no complementary logic and no mature cell libraries; (3) printed radio tags with real logic (the old promise of the cent-priced tag replacing the barcode); (4) printed analog-to-digital converters and sensor front ends; (5) printed memory; (6) circuits that survive ageing of organic semiconductors; (7) hybrid systems with a silicon chip on foil. I expected the obstacle to be physics (low mobility); the pages I read say that for computing the binding limit is area and power of a design, which is a design question, but for radio-frequency speed it really is materials.

## Sources
- S1 | https://arxiv.org/html/2503.21671 (Chaidos, Armeniakos, Xydis, Soudris, "A Bespoke Design Approach to Low-Power Printed Microprocessors for Machine Learning Applications", 2025) | read in full: yes (abstract, introduction, related work, the logic-reduction and multiply-accumulate sections, conclusion; the results tables only skimmed) | the authors say printed processors are "prohibitively large, power hungry and lower performance"; a standard small RISC-V core (Zero-Riscy) comes to 67.5 square centimetres and 291 milliwatts in the printed electrolyte-gated transistor library, with the multiplier and register file nearly half of both; each printed read-only memory cell takes 0.84 square millimetres and 18 microwatts. That is a design and architecture limit, answered by tailoring the design | new leaves: 3
- S2 | https://arxiv.org/html/2508.19660 (Mrazek, Balaskas, Lozano Duarte, Vasicek, Tahoori, Zervakis, "Arbitrary Precision Printed Ternary Neural Networks with Holistic Evolutionary Approximation", 2025) | read in full: yes for abstract, introduction, background and related work, the printed analog-to-digital converter section, the process-variation discussion, comparison and conclusion; the approximate-circuit generation sections skimmed | the authors say practical printed neural networks are blocked by "low integration density and limited power from printed batteries and harvesters"; converters for the sensor are a dominant cost (including them raises area by over 47 percent for half the networks); two common converter types do not work at all in a technology with only n-type transistors; variation in the analog part is the weak point, the digital part is safe only because it has no stored state and large timing slack. Mostly design questions | new leaves: 4
- S3 | https://arxiv.org/html/2406.02442 (Parenti et al., "Ultra-thin transistors and circuits for conformable electronics", 2024) | read in full: no (introduction and the final bending tests and comparison table read; fabrication sections not read) | organic semiconductors have "poor operational stability in ambient conditions" and mobility under 100 square centimetres per volt-second; organic gate insulators need thick films and tens to hundreds of volts, whereas wearables need under 5 volts. Materials and experiment | new leaves: 1
- S4 | https://arxiv.org/pdf/1911.12764 (Perinot and Caironi, "Accessing MHz Operation at 2 V with Field-Effect Transistors Based on Printed Polymers on Plastic", 2019) | read in full: no (abstract, introduction and start of the results; later device sections not read) | radio-frequency capability "is still lacking" in printed organics; transistor cut-off frequency is proportional to bias voltage, so low voltage and high speed pull against each other; ionic (electrolyte) gating gives 1 volt but only tens of kilohertz. Physics and materials, with circuit tricks as the escape | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Printed_electronics | read in full: no (resolution, registration and printing-method section read: inkjet about 50 micron resolution and 100 square metres per hour, screen about 100 micron, gravure and flexographic far faster; organic hole transport favoured, so p-type dominates; lifetime shorter than conventional) | printing precision and registration between layers | new leaves: 0 (background)
- S6 | search summary only (roadmap on flexible and printed electronics, 2021, and a thin-film review, found by the one allowed search; page not opened) | read in full: no (search summary) | the summary said a design automation framework linking printed technologies to commercial chip design tools "is considered the most critical task" | new leaves: 1

## Value leaves
### V: A design automation flow for printed circuits: from a behavioural description (or a trained model) to a printed layout that meets timing, area and power with the variation of printed transistors already accounted for, without hand design
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: makers of smart packaging, disposable diagnostics and wearables; printed-electronics foundries
- state: works at toy scale
- worth: speculative: printed electronics market forecasts are tens of billions of dollars, but a toolchain is the missing enabler rather than the market itself; the unit economics of printing depend on near-zero design cost per product
- model: designed
- obstacles: commercial tools assume complementary logic and mask-based silicon rules; printed libraries (electrolyte-gated transistor, resistor-load n-type logic) are small and each foundry differs (design question); transistor variation is large (statistical design question). The 2021 roadmap, seen only as a search summary, names the lack of a tool that links printed technologies to commercial chip tools as the most critical task (S6)
- practice: researchers synthesize with a silicon tool using a hand-made printed cell library and a Monte Carlo run by hand (S1, S2)
- math: a synthesis and timing method valid for unipolar logic with a proved bound on yield under a stated variation model
- mark: in source
- source: S6

### V: A programmable processor (one that runs different programs, not a hardwired circuit) that fits a printed battery and a printed area budget
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: smart-label and wearable makers who need one chip for many products and field updates
- state: works at toy scale
- worth: speculative: a programmable part removes the per-application design cost that hardwired printed classifiers carry; the number of product designs is the multiplier
- model: designed
- obstacles: a small standard RISC-V core is 67.5 square centimetres and 291 milliwatts in a printed library; only a minimal custom instruction set fits (S1); registers are very large in a resistor-nMOS technology (S2, flip-flops and converters). All design and architecture questions; the authors blame architecture area and the multiplier and register file, not physics. The 18,000-gate plastic Arm core cited in S1 is a demonstrator
- practice: removing unused logic per application ("bespoke" design) gave 22 percent less area, 24 percent less power, 34 percent faster, against 85 percent faster than the earlier printed core but at almost twice the area and power (S1)
- math: minimum-area instruction set and datapath for a given program family under the printed cost model (register bits, multiplier bits, read-only memory cells costed as measured), with exact optimality or a lower bound
- mark: in source
- source: S1

### V: Printed read-only and programmable memory whose total cost (cells, power, access circuits) is brought down by co-designing the program, its encoding and the memory, instead of treating memory as a fixed block
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: printed processor users; labels carrying a small fixed program
- state: works at toy scale
- worth: speculative: in S1 code size directly sets area and power through memory cells at 0.84 square millimetres and 18 microwatts each, so a stored program is often the largest block
- model: designed
- obstacles: no printed memory with good density and writability (materials, experiment); but the choice of program encoding to minimise ones, bits and cells is a design question nobody has solved exactly, since existing work reduces only the register widths and counter widths
- practice: narrowing the program counter from 32 to 10 bits and trimming the instruction set (S1)
- math: optimal instruction encoding and program layout minimising memory cells for a given cost per cell, possibly with the program stored in the wiring pattern itself
- mark: own
- source: S1

### V: Sensor-to-classifier chains for printed systems built as one design: converter, comparator and classifier together, with the accuracy loss under 10 percent component variation shown by construction
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: printed diagnostics and wearables that must read a sensor and decide on the item
- state: works at toy scale
- worth: speculative: S2 says converters dominate area and power; removing that overhead is what first allowed printed-battery operation of a digital classifier
- model: designed
- obstacles: sigma-delta and binary converters do not work in n-type-only printed technology because of parasitics (S2); converter area grows exponentially with bits, 2^N minus 1 comparators for flash (S2); analog parts degrade under variation (design question, S2 checked this only by random simulation at 10 percent). Datasets above about 250 inputs are unrealistic (S2)
- practice: random (Monte Carlo) simulation of the analog part at 10 percent variation (S2)
- math: exact accuracy bound for a classifier fed by a threshold-based, noisy, low-bit front end; joint optimisation of thresholds and network
- mark: in source
- source: S2

### V: Any trained machine-learning model compiled into the smallest printed circuit with a proved maximum accuracy loss, replacing today's evolutionary search over approximate parts
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: printed smart-packaging and healthcare-patch makers
- state: works at toy scale
- worth: speculative: the 17 times area and 59 times power reduction S2 reports over earlier printed networks shows how much design headroom a better method might still hold
- model: designed
- obstacles: the best methods are heuristic multi-objective evolutionary searches; S2 uses formal verification and decision diagrams only to check error of each part, not to find the optimum (design question); results are for small classification tasks with few inputs
- practice: evolutionary approximation of threshold gates and popcount units, 2 to 5 percent accuracy loss (S2)
- math: exact or near-exact minimisation of threshold-gate networks under an error budget, with a lower bound on area
- mark: in source
- source: S2

### V: Printed circuits that keep state (registers, counters, finite-state machines, small memories) and still work under printed-level variation, by a design style that needs neither a clock tree nor large timing margins
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: printed tag and sensor makers; anyone needing more than a combinational lookup
- state: stalled
- worth: speculative: nearly all useful computation needs state; S2's classifiers avoided it entirely
- model: designed
- obstacles: S2 states its digital classifiers are safe only because they are "fully parallel, unfolded" with no sequential elements and large clock slack; registers are "highly area-inefficient" in the printed library (S2). The authors attribute the limit to the design style, not the physics. Self-timed (clockless) design would remove timing margins (see V-280 held under another topic) but I found no printed demonstration
- practice: avoid sequential logic; unroll
- math: a timing-independent (delay-insensitive) circuit style for n-type-only logic with a proved yield under a stated variation distribution
- mark: own
- source: S2

### V: Print-time repair: because every printed copy is made separately without a mask, inspect each printed chip as it is made and print different wiring to route around that copy's own defects
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: printed circuit makers who lose most chips at useful gate counts
- state: works at toy scale
- worth: speculative: if yield at large gate counts is the cost wall (V-133), per-copy repair turns an exponential yield loss into a one-time cost; I have no number
- model: designed
- obstacles: needs fast in-line electrical or optical inspection and a router that finds a working wiring for a known defect map quickly (design and algorithm question); inkjet is slow and its resolution is about 50 microns (S5). I did not find a source stating this idea, so whether the field has tried it is unverified
- practice: laser trimming of single parts, redundant copies with majority vote
- math: routing and placement with a known defect map, a guaranteed repair for any defect map within a stated size, with the number of spare cells needed
- mark: own
- source: S5

### V: Printed circuits that stay correct as their organic semiconductors age, by circuits that compensate drift of threshold voltage without calibration or recalibration by the user
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: wearable and sensor-patch makers; long-lifetime labels
- state: stalled
- worth: speculative: shelf life and operating life decide whether printed devices can replace silicon in a product with any lifetime beyond a day
- model: fitted
- obstacles: organic semiconductors show "poor operational stability in ambient conditions" (S3), lifetime shorter than conventional materials (S5); that is a materials and encapsulation problem first. A design-level answer (self-compensating circuits with a proved tolerance band) is possible but the sources do not discuss it; model must be fitted to measured drift
- practice: encapsulation; periodic recalibration
- math: a circuit family whose output error is bounded for any threshold shift in a stated range
- mark: own
- source: S3

### V: Intermittent computing for printed systems: programs that checkpoint and finish across power gaps from printed batteries and harvesters, with a proved guarantee of making progress
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: battery-free labels and patches
- state: works at toy scale
- worth: speculative: S2 names "limited power from printed batteries and harvesters" as a main blocker
- model: designed
- obstacles: printed non-volatile memory for checkpoints is not mature (materials); the scheduling and checkpoint-placement question is a design question that silicon intermittent computing has partly solved, but not for a technology without registers (S2)
- practice: sizing the battery to the worst-case run by hand
- math: checkpoint placement that guarantees progress with a given energy buffer, in the printed cost model
- mark: own
- source: S2

### V: Fully printed radio tags with logic (13.56 megahertz near-field) at cent prices
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: retail and logistics, replacing the barcode
- state: stalled
- worth: speculative: the long-promised item-level tag; no number in the pages read
- model: fitted
- obstacles: S4 says printed organic electronics "has struggled to deliver" the speed-at-low-voltage needed; transistor speed is proportional to bias voltage and ionic gating, the low-voltage route, is slow. The authors call this a materials and device limit (physics and experiment), partly sidestepped by circuit design such as pseudo-complementary logic. S4 reached 1 MHz at 2 volts and 14 MHz at 7 volts, and a 13.56 megahertz rectifier. Weak leaf for this tree: the obstacle is mainly experiment
- practice: silicon tags are already at a few cents
- math: none seen
- mark: in source
- source: S4

### V: Conformable, skin-thin circuits operating below 5 volts with usable logic
- topic: ENG.electronics.printed-and-flexible-electronics
- wants: health patches, electronic skin, soft robotics
- state: works at toy scale
- worth: speculative: S3 names health, robotics, wearables and Internet-of-things as "high economic and scientific interest"
- model: fitted
- obstacles: bending stiffness scales with the cube of thickness, so films must be nanometres thick; organic insulators leak or need tens to hundreds of volts; S3's alternative (a monolayer of molybdenum disulfide with organic insulator and printed electrodes) reached simple inverters, 500 bend cycles only. Materials and experiment, not design; recorded as a weak leaf
- practice: monolayer transistors on polyimide foil, simple inverters
- math: none seen
- mark: in source
- source: S3

## Impressions
For computing on foil the barrier is the cost of a design in area and power, and the people building it say so (S1, S2), which makes this a better hunting ground than the roadmap talk of materials suggested. The most promising mathematics is exact design under a printed cost model: instruction sets, threshold-gate networks, encodings and sensor interfaces that are minimal with a proof, because every cell is expensive and the heuristics found 17-fold gains in one step (S2), suggesting the optimum is far from where the field stands. Print-time repair and delay-insensitive printed logic are my own ideas, unchecked against the literature. Where I would be cautious: radio speed and ageing are materials problems, and the field looks stuck there for physical reasons, not for lack of a theorem. A page that overturned something I believed: I expected the field to be limited by transistor mobility for every use; for classification it is limited by the converter and the register file instead (S1, S2).

## Not covered
The 2021 roadmap and the thin-film review were not opened (search summary only). Not read: the Nature paper on the plastic Arm core (publisher site blocked), printed batteries and harvesters themselves, stretchable electronics, flexible displays, and recycling of printed electronics. Large-area flexible sensor arrays and thin-film transistor backplanes for displays are only touched. No search tested whether print-time repair has been tried.
