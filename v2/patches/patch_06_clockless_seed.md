# Patch 6: circuits that are correct whatever the delays, as a seed for systems that have no clock

Written 28 November 2026 by patch worker A, in the seeded wide form of patch 5.

**Seed:** one result type from `v2/notes/ENG.electronics.result.md`: "a design is correct for any delays of its parts". Four leaves read in full: the characterisation of delay-insensitive and quasi-delay-insensitive circuits (Muller 1959, Martin 1990: with no timing assumption at all very little can be built; with one mild assumption, that the two ends of a forked wire see a signal at about the same time, anything can be built); the metastability impossibility and the circuits that contain it (an undecided input spoils at most one output bit); the open problem of a general compiler with that containment; and gradient clock synchronisation (how closely neighbouring clocks can agree as a network grows).

**Values read in full (eight sections, five subfields):** lab-on-a-chip from sample to answer (V-265) and microfluidic circuits compiled from an assay protocol (V-266) from ENG.biomedical; spiking chips with a checkable meaning of the program (V-283), wafer-scale processors (V-284), self-timed memory arrays (V-289) and test of clockless chips (V-290) from ENG.electronics; cascadable all-optical logic from PHYS.optics; plug-and-play bedside devices from MED.devices. Printed logic (V-133) was read from the csv row only.

**Method:** four searches, summaries only; no page opened. Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine and unchecked.

## Candidates, in my order

### A1. Passive microfluidic chips whose steps happen in the right order whatever the flow rates: a delay-insensitive compiler for capillary circuits

- **Where it came from:** the value note says every lab-on-a-chip is hand-designed and that what stops sample-to-answer chips is programmability and automation, not physics. The seed says that a computing circuit can be made correct for any delays of its parts, provided each step signals that it is finished before the next starts. Capillary circuits (chips that move liquid by surface tension alone, with no pump, no power and no electronics) already have the parts of such a design: retention valves that hold a liquid until another liquid arrives, and trigger valves that open only when a front reaches them (Juncker's group, 2013 onward). Today they are sequenced by timing: one channel is made longer or narrower than another so that its liquid arrives later.
- **Capability:** a disposable, unpowered plastic chip that runs a multi-step assay (wash, add reagent, incubate, wash, amplify, read) in the right order every time, compiled automatically from the written protocol. This is what would turn a lateral-flow strip into a laboratory test.
- **Model:** designed: channel network, valve types, which liquid front opens which valve.
- **Failure:** inside the model. Sequencing by relative flow resistance fails when channels are made a little off size, when a sample is more viscous (blood against buffer), or when surface wetting varies from batch to batch: two liquids arrive in the wrong order and the assay is ruined. In circuit terms, the chip relies on timing assumptions that manufacturing does not keep.
- **Target:** (1) a set of passive capillary primitives that act like handshake elements (a step starts only when the previous step's liquid has physically arrived), with a characterisation, in the style of Muller and Martin, of which protocols can be realised with no timing assumption at all and which need one stated assumption; (2) a compiler from a protocol to a channel network that is correct for every flow resistance in a stated range, with a bound on chip area and on dead volume; (3) where a timing assumption cannot be avoided, the smallest one, so that only that one channel needs tight tolerance.
- **Search result:** capillary circuits with preprogrammed sequences, retention burst valves and trigger valves exist; sequential bursting is achieved by designing junction pressures. I found no robustness analysis against variation of channel resistance or viscosity, no compiler and no characterisation of what can be sequenced without timing. Compilers exist for valve-based chips driven by external pumps (from memory, Ho, Chakrabarty and others), which is a different and powered model.
- **Worth:** speculative but large if it works: the value note gives the point-of-care market as tens of billions of dollars and says the gap is capability. A passive chip has no electronics to fail.
- **Weak point:** liquids leave films, mix at interfaces and evaporate; a liquid "signal" is consumed when used, unlike an electrical one, so fan-out (one event opening two valves) may be the hard part. Whether wetting variation is the dominant failure in practice is not established by what I read.
- **Kin:** V-265, V-266; L-063 (plug-and-play modules); the seeded assembly links (L-078) share the theme "a step fires only when its trigger has arrived".

### A2. Logic printed from transistors whose speeds differ a hundredfold, made to work by design that needs no timing

- **Where it came from:** V-133 and L-013 address dead printed transistors. A second, separate failure of printed and organic transistors is the spread of speed: film thickness and morphology make some devices many times slower than others, and the transistors drift under use (bias stress). A clocked design must use the slowest possible case everywhere. The seed's quasi-delay-insensitive design makes no assumption on any delay except at forked wires.
- **Capability:** printed processors and sensor tags with thousands of gates, made on a roll-to-roll printer, that work on every unit without per-unit test of timing and keep working as devices age.
- **Model:** designed (gate library, encoding of signals on two wires, handshake protocol).
- **Failure:** inside the model, with one subtlety that makes this a real target: the one assumption quasi-delay-insensitive design keeps (both branches of a fork see the signal at the same time) may itself fail when neighbouring printed transistors differ hugely in speed and threshold. The class of circuits that remain correct then is the strictly delay-insensitive class, which Martin showed is very limited for single-output gates.
- **Target:** a gate set and synthesis method for printed technology that removes the forked-wire assumption at a stated area cost (for example by using multi-output gates, which escape Martin's limit), with a proof of correctness for any delays and a combined yield bound when a fraction of devices is also dead (joining L-013).
- **Search result:** Martin's group argues that asynchronous logic is the natural choice for devices with extreme delay variability; a patent proposes asynchronous printed logic, but by measuring delays with matched replica circuits (a timing assumption, not delay insensitivity). I found no quasi-delay-insensitive or delay-insensitive circuit built in printed organic transistors and no study of the forked-wire assumption under printed variability.
- **Worth:** moderate, speculative. Printed electronics is a small market; the main draw is that the same design rule would serve every immature device technology (nanotube, molecular, two-dimensional materials).
- **Weak point:** printed logic may be held back as much by power, voltage and gate count as by timing; and the area overhead of two-wire signalling (about twice, from memory) hurts a technology whose gates are already large.
- **Kin:** V-133, L-013, V-186 and L-041 (nanotube logic), V-280.

### A3. A meaning for spiking-chip programs that does not depend on exact spike times, with a compiler that respects it

- **Where it came from:** V-283 says spiking chips have no accepted computational model and are hand-tuned per chip because analog delays and noise vary. There is a little-known algebra for exactly the timing-free part of the problem: Smith's space-time algebra, and race logic (Madhavan, Sherwood, Strukov, about 2014), describe computation where values are arrival times, minimum is "first to arrive", maximum is "last to arrive" and adding a constant is a delay. Their defining property is invariance: shifting all inputs later shifts the output by the same amount, and networks of such blocks compose.
- **Capability:** spiking chips that can be programmed once and run on any chip in a family, so applications move between chips, which the value note names as the missing piece for milliwatt always-on sensing.
- **Model:** designed (the network) on hardware with known bounds on delay error and spike jitter.
- **Failure:** inside the model: programs that depend on exact delays break when a chip's analog delays differ; nothing tells the programmer which programs are safe.
- **Target:** a graded semantics: the class of spiking programs whose output depends only on the order of spike arrivals (fully delay-insensitive), the class that tolerates delay error up to a factor (1 plus epsilon) with a bound on output error, a characterisation of what each class can compute, and a compiler from a conventional network into the most robust class at stated cost in neurons.
- **Search result:** the space-time algebra defines implementability, causality and invariance and shows that feedforward compositions stay in the class; race-logic and temporal-memory architectures exist. The search did not show a characterisation of what such networks compute under bounded delay error, nor a link to the delay-insensitive circuit theory, nor a compiler with a robustness guarantee.
- **Worth:** speculative. The value note says commercial uptake is near zero and Intel has no plans to make a product of its chip; a programming model is named as the gap, but adoption is a risk the owner marks down.
- **Weak point:** much spiking-chip work uses rate codes, not first-arrival codes; the theory may fit only a minority of the hardware.
- **Kin:** V-283, V-221.

## Considered and not written up

- **Molecular assembly lines with handshakes (each chemical step releases the trigger for the next, so a multi-step synthesis is correct whatever the reaction rates):** the search found no delay-insensitive strand-displacement work, but rate-independent chemical networks are already characterised (Chen, Doty, Soloveichik, about 2014, from memory) and the remaining limits are leak and speed in the laboratory, which the owner marks down (L-003).
- **Wafer-scale processors with gradient clock synchronisation under defects:** fault-tolerant clock grids with proved skew already exist (the HEX grid of Lenzen, Schmid and others, from memory); the value note puts the open problems in sparing and power delivery.
- **Self-timed memory arrays (V-289):** a guarantee added to a technique that works on a small scale; the value note itself calls the gap methodology.
- **Cascadable all-optical logic:** the seed does not help: the source puts the failure in missing optical gain and nonlinear power 10,000 to 100,000 times the on-chip budget, which is outside any design model.
- **Plug-and-play bedside devices:** timing-independent protocols are standard; the note could not establish that the failure is technical.
- **Metastability containment as a general design rule ("a rare unavoidable fault touches one bit only"):** I could not find a value where this is the decisive missing piece rather than an improvement to chips that already work with synchronisers.

## What I noticed

- The seed travelled best to systems that are not electronic at all (liquids in channels, spikes) but that share the defining problem of clockless circuits: a step must not start before its trigger has arrived, and arrival times are not controlled. A1 is the most concrete and the one I would rank highest.
- The interesting mathematics in A1 and A2 is the same question: which tasks can be built with no timing assumption in a given primitive set, and what is the cheapest single assumption otherwise. Martin's answer for transistors does not carry over automatically, because the primitive sets differ (liquid signals are consumed; printed transistors break the forked-wire assumption).
- Cost: about 15,000 characters read, four searches.

## Sources for the searches

- https://pubs.rsc.org/en/content/articlehtml/2013/lc/c3lc50691f , https://pubs.rsc.org/en/content/articlehtml/2021/lc/d0lc00811g , https://www.nature.com/articles/s41378-022-00360-8 , https://pubs.rsc.org/en/content/articlelanding/2016/lc/c6lc00764c (capillary circuits)
- https://authors.library.caltech.edu/75263/1/05410925.pdf , https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9577620 , https://www.nature.com/articles/srep00585 (asynchronous logic and printed transistors)
- https://arxiv.org/pdf/2001.04242 , https://arxiv.org/pdf/2009.14243 (space-time algebra, race logic)
- https://par.nsf.gov/servlets/purl/10093584 , https://arxiv.org/pdf/1003.3275 (strand-displacement circuits)
