# COMP.systems.energy-efficient-computing: Energy-efficient computing (value pass)

## Before reading
Energy-efficient computing covers how to get more computation per joule: processor design, power management, data-centre operation, and unconventional routes such as reversible logic (circuits that avoid destroying information, so that in principle the switching energy can be recovered), approximate computing (accept slightly wrong answers to save energy), and intermittent computing (devices with no battery that run on harvested energy and switch off many times a second). The money is the electricity bill of data centres and AI, and a new class of batteryless sensors. Already held: power and frequency control with deadline and thermal guarantees (V-069), a cross-layer specification of power intent (V-657) and energy-proportional servers (V-658). So I looked at stalled or toy-scale programmes elsewhere. Before searching I listed: reversible and adiabatic processors (built in the 1990s, never commercialised); approximate computing (with no quality guarantee); intermittent batteryless computing (programs that must survive hundreds of power failures a second); near-threshold and voltage-overscaled circuits whose error models are assumed; carbon-aware scheduling; and thermal-aware 3D chips.

## Sources
- S1 | https://www.osti.gov/servlets/purl/1639682 (Frank, Why reversible computing is the only way forward for general digital computing, Sandia slides, 2019) | read in full: no (abstract, the roadmap argument, the Landauer proof slide, the computer science, device technology and adiabatic circuit slides, up to the resonator design slides; final slides not read) | the author says reversible computing has had "little attention", barriers are "difficult (not insurmountable)", the power supply that recovers the signal energy is "an extremely nontrivial, and extremely under-emphasized engineering challenge", and "ignoring" it "sweeps the entire real energy dissipation problem under the rug"; device groups are scattered and one line (nSQUID) "is not currently active". The author is an advocate | new leaves: 5
- S2 | https://www.osti.gov/servlets/purl/1459779 (Frank, Adiabatic Circuits: A Tutorial Introduction, Sandia slides, 2017) | read in full: no (about the first third and the middle section on generalized reversible computing, the dry switching rules, two-level adiabatic logic) | author states design rules and a theorem that fully adiabatic circuits are conditionally reversible; adiabatic designs need power-clock resonators with high quality factor and many clocks distributed to every gate | new leaves: 1
- S3 | https://arxiv.org/html/2307.11128v2 (Leon et al., Approximate Computing Survey Part II, 2025) | read in full: no (abstract, the challenges and future directions section, the conclusion; the technique survey not read) | authors say the field lacks tools to quantify the effect of approximations on application accuracy, validated hardware models, representative benchmarks, approximation-aware testing, and reproducibility | new leaves: 2
- S4 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol071-snapl2017/LIPIcs.SNAPL.2017.8/LIPIcs.SNAPL.2017.8.pdf (Lucia et al., Intermittent Computing: Challenges and Opportunities, 2017) | read in full: no (introduction, the challenges section on control flow, forward progress, data consistency, environment, concurrency and distribution, the conclusion; design space and language directions skimmed) | authors say guaranteeing forward progress is "an important, unsolved challenge"; keeping non-volatile and volatile memory consistent needs "careful, expert-level programming"; they "are unaware of existing work" on concurrency with intermittence; synchronising intermittent devices "is an unsolved problem" | new leaves: 4
- S5 | web search summaries (reversible computing; approximate computing; intermittent computing) | read in full: no (search summary) | one summary says an adiabatic logic family showed only about threefold saving over CMOS and the figure omitted clock and recycling power (a news article on a Notre Dame processor, not opened); another says that deciding whether an approximate program always meets a quality threshold is undecidable (a blog by Sampson, not opened) | new leaves: 0 as sole source

## Value leaves
### V: A general-purpose processor built from reversible adiabatic logic whose energy savings are measured including the supply and clock circuits
- topic: COMP.systems.energy-efficient-computing
- wants: makers of data-centre and supercomputer hardware
- state: stalled
- worth: speculative: S1 argues that conventional logic has a practical floor near 1 keV per bit (about 500 times the minimum gate energy) and that only reversibility goes below it; the same slide deck is an advocacy document, so the claim is the author's
- model: designed
- obstacles: pendulum-project chips with reversible adiabatic processors were built in 1997-99 as proof of concept (S1) and not followed up commercially; the author blames the missing efficient power-clock supply ("almost the entire problem" in S1) and fine-tuning of high-Q resonators, plus clock distribution complexity (design questions). Search-summary S5 says a later adiabatic processor saved only threefold once clocks were included (not verified)
- practice: simulated 2LAL (two-level adiabatic logic) shift registers show 500 times lower dissipation per transistor without supply losses (S1); a Sandia effort targets a 230 kHz resonator
- math: an adiabatic circuit and resonant supply pair with a proved energy-recovery efficiency including clock distribution
- mark: in source
- source: S1, S2, S5

### V: A resonant power-clock supply that recovers almost all signal energy for a whole adiabatic chip
- topic: COMP.systems.energy-efficient-computing
- wants: reversible-computing hardware builders
- state: works at toy scale
- worth: speculative: same as above
- model: designed
- obstacles: "all existing adiabatic schemes" rely on an unspecified external system to deliver precise AC waveforms, and few groups design it (S1); S1's own resonator target is trapezoidal waves flat to 0.5 percent at 230 kHz, a far lower frequency than conventional clocks. Design question (circuit theory)
- practice: single-resonator designs in progress
- math: a bound on recoverable energy fraction versus waveform distortion, number of harmonics and load variation
- mark: in source
- source: S1

### V: Hardware description languages, synthesis and verification tools for reversible and adiabatic circuits, in the way electronic design tools exist for ordinary chips
- topic: COMP.systems.energy-efficient-computing
- wants: reversible-computing hardware builders
- state: works at toy scale
- worth: speculative: no design flow means no product
- model: designed
- obstacles: S1 lists hardware description languages and synthesis as needs; a collaboration on automatic synthesis of adiabatic circuits is reported (graph-based rules; S1 slide) but small. Design question
- practice: hand-designed families (2LAL, SCRL)
- math: synthesis with proved preservation of conditional reversibility, from S2's theorem on dry switching
- mark: in source
- source: S1, S2

### V: Reversible algorithms that are as fast and use as little memory as ordinary algorithms for important problems
- topic: COMP.systems.energy-efficient-computing
- wants: designers of reversible hardware, and the software that would run on it
- state: works at toy scale
- worth: speculative: without it a reversible chip needs extra space to undo steps
- model: designed
- obstacles: S1 says more "space/time efficient reversible algorithms for important problems" are needed, including general models of conditional reversibility; known results trade time against space (my background knowledge). A pure mathematics and computer science question
- practice: reversible simulation of irreversible programs at a time or space overhead
- math: reversible algorithms with matching space and time to the best irreversible ones, or lower bounds that show the overhead is needed
- mark: in source
- source: S1

### V: A complete, buildable quantum-mechanical model of reversible computing with proved minimum dissipation
- topic: COMP.systems.energy-efficient-computing
- wants: reversible-computing researchers and funders
- state: stalled
- worth: speculative: S1 says the literature "is full of fundamental misunderstandings" and false "disproofs" of the Landauer principle, so lack of an accepted model affects funding
- model: designed
- obstacles: S1 says a non-equilibrium quantum thermodynamic formulation is work in progress. Theory
- practice: one-slide proof of Landauer's principle (S1)
- math: a self-contained model with a proved dissipation lower bound for a stated machine class
- mark: in source
- source: S1

### V: Approximate-computing design tools that pick approximations across software and hardware layers and certify the result stays within a quality bound
- topic: COMP.systems.energy-efficient-computing
- wants: makers of AI, signal-processing and mobile hardware
- state: works at toy scale
- worth: speculative: S5 summary cites savings over 90 percent from combined techniques, not verified
- model: fitted
- obstacles: S3 says no tools quantify the effect of several approximations at once on application accuracy; hardware error models are assumptions; S5 summary says checking that a program always meets a quality threshold is undecidable in general. Practitioners: design and tooling
- practice: offline testing on sample inputs; hand-chosen relaxations
- math: restricted program classes in which quality is decidable or boundable, with statistical certificates that are not vacuous
- mark: in source
- source: S3, S5

### V: Validated hardware error models for voltage-overscaled and approximate memory and circuits, shared across research groups
- topic: COMP.systems.energy-efficient-computing
- wants: approximate-hardware designers
- state: works at toy scale
- worth: speculative: S3 calls for them as a "dire need"
- model: fitted
- obstacles: S3: models "based on assumptions about the distribution of errors"; different works use different assumptions, so comparison is not possible. Experimental and coordination
- practice: assumed models
- math: none seen
- mark: in source
- source: S3

### V: Programs for batteryless devices that are guaranteed to make forward progress on a given energy budget
- topic: COMP.systems.energy-efficient-computing
- wants: makers of energy-harvesting sensors and medical and satellite devices
- state: stalled
- worth: speculative: S4 lists IoT, wearable, implantable and satellite uses
- model: designed
- obstacles: if the energy at start is too small to reach the next checkpoint, a device repeats the same span forever ("Sisyphean" computation); S4 calls guaranteeing forward progress "an important, unsolved challenge" (design question: placing checkpoints and tasks by energy cost)
- practice: programmer-chosen checkpoint and task boundaries
- math: a static analysis that places checkpoints so that every segment fits in the energy quantum, with proved termination
- mark: in source
- source: S4

### V: Automatic memory and sensor-data consistency for intermittent programs, with no expert hand-tuning
- topic: COMP.systems.energy-efficient-computing
- wants: makers of batteryless devices
- state: works at toy scale
- worth: speculative: unknown
- model: designed
- obstacles: naive checkpointing plus non-volatile memory gives inconsistent state; S4 says correctness needs "careful, expert-level programming or system support"; sensor data go stale if split by power failures. Overlaps V-651 (crash consistency); this is for tiny devices with volatile registers
- practice: task-based systems where programmers mark atomic regions
- math: a compiler pass with a proved equivalence between the intermittent and continuous executions
- mark: in source
- source: S4

### V: A semantics and runtime for concurrent programs (several sensors and chips) on intermittent power
- topic: COMP.systems.energy-efficient-computing
- wants: makers of multi-chip batteryless devices
- state: works at toy scale
- worth: speculative: unknown
- model: designed
- obstacles: S4 says they are "unaware of existing work" on concurrency with intermittence, since most work assumes a single thread; devices with separate energy stores make each component available at different times (design/theory)
- practice: single-thread systems
- math: a memory and ordering model for intermittent concurrent computation, with proved correctness of a runtime
- mark: in source
- source: S4

### V: Networks of batteryless devices that communicate reliably despite never being awake at the same time
- topic: COMP.systems.energy-efficient-computing
- wants: makers of batteryless sensor networks
- state: stalled
- worth: speculative: unknown
- model: designed
- obstacles: S4 says synchronising intermittent devices "is an unsolved problem"; communication costs an order of magnitude more energy than computation; most work addresses the physical layer (design: protocol theory)
- practice: opportunistic communication when both happen to be on
- math: rendezvous protocols with proved meeting time under random energy arrival
- mark: in source
- source: S4

## Impressions
This unit shows two cases of a sound idea with an unbuilt middle layer: reversible logic lacks an efficient energy-recovering supply and a design flow, and intermittent computing lacks forward-progress and consistency guarantees. In both, a mathematical object would be new: an energy-recovery theory and a checkpoint-placement analysis. The reversible case rests on one author's talks (advocacy), with a search summary hinting at disappointing measured savings, so its worth is uncertain; I did not read an independent assessment. The approximate-computing evidence is weaker (survey problems are mostly tooling and benchmarks; some is coordination). One overturned belief: I thought reversible chips had never been fabricated; S1 says several were in the late 1990s (MIT Pendulum), but as unoptimised proofs of concept.

## Not covered
Carbon-aware data-centre scheduling, cooling and thermal design, near-threshold computing, neuromorphic hardware, dark silicon, and energy measurement and accounting in software.
