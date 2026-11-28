# CHEM.nano.two-dimensional-materials: Two-dimensional materials (value pass)

## Before reading
Two-dimensional materials are crystals one to a few atoms thick: graphene, molybdenum disulphide (MoS2) and its relatives, boron nitride, and stacks of them. Two things are built from them. First, transistors and chips, where the pitch is that a channel a single layer thick keeps working when silicon channels become too short; the money is the chip market (hundreds of billions of dollars a year), mostly as a successor or add-on to silicon. Second, twisted stacks of sheets (moire materials), where turning one sheet a degree or so relative to the next gives designed electronic behaviour such as superconductivity; the value there is science now and sensors or quantum devices later. Already held in the tree: twisted stacks designed to a target property (V-042) and compiling a nanoscale layout into a fabrication sequence checked only in simulation (V-194). Stalled or laboratory-only capabilities I could think of before reading: (1) graphene logic, abandoned because graphene has no band gap; (2) 2D chips beyond a few hundred transistors, where yield collapses; (3) a trusted design model (compact model) and design tools for 2D circuits; (4) complementary logic from one 2D material; (5) 2D processors at useful clock speed; (6) twisted devices that are reproducible, not made by hand with a third of them usable; (7) a way to know in advance which of the thousands of computer-predicted 2D crystals can be grown; (8) hybrid 2D on silicon chips (stacked in the back-end wiring layers).

## Sources
- S1 | https://arxiv.org/pdf/2605.26555 (Trakarnvanich et al., "Chips in the Flatland: 2D Semiconductors for Future Computing Electronics", arXiv May 2026; pdftotext of the PDF, the HTML copy cut off) | read in full: no (abstract; introduction; the memory-circuit and microprocessor passage on yields; all of section V on challenges, section VI on milestones, and the conclusion; the sections on logic families and inverters only skimmed by figure captions) | Authors say: a "valley of death" lies between high-performance single transistors and working chips; module yields near 80 percent fell to "a few percent" when assembled into a full 115-transistor processor, mainly from defects made when the MoS2 film was transferred; 2D inverters reach about 99 percent yield but chips suffer "accumulated failures and the lack of fault-tolerant chip design"; there is no standardised quantum-aware compact model (the fitted circuit model, like silicon's BSIM) compatible with SPICE and Verilog-A; the standard cell library is incomplete (no scan flip-flop, few arithmetic cells); the p-type contact resistance is about an order of magnitude worse than the n-type (123 ohm micrometres for bismuth contacts on n-type MoS2 versus 230 to 642 on p-type WSe2 and kilo-ohm range for undoped contacts); 2D microprocessors run at kilohertz clock, about 2 to 20 kHz. They set six milestones and say failing them by the 2030s would mean bottlenecks "more fundamental than presently anticipated". Internal inconsistency: the same review says the frequency is "approximately 100 times lower" than silicon and, two pages later, "approximately 10^5 times slower" than first-generation silicon at comparable transistor count. | new leaves: 6
- S2 | https://arxiv.org/pdf/2405.11323 (Diez-Merida et al., "High-yield fabrication of bubble-free magic-angle twisted bilayer graphene devices with high twist-angle homogeneity", arXiv 2024; pdftotext) | read in full: no (abstract, introduction, and the crystal preparation section; the stacking, anchoring and transport measurement sections skimmed) | Authors say: "the fabrication of MATBG is still manual, and remains to be a challenging and inefficient process", devices are "highly dependent on specific fabrication methods", notoriously low yield and strong inhomogeneity; even their optimised protocol gives usable homogeneous regions (twist 1.1 plus or minus 0.1 degrees, variation up to 0.02 degrees) in only about 38 percent of devices. Mostly experiment and process, not design. | new leaves: 1
- S3 | https://arxiv.org/html/2603.10462v1 (Ono, "Beyond geometrical screening in predicting two-dimensional materials", arXiv March 2026) | read in full: no (abstract, introduction, start of the screening sections, beginning of II.2, and the summary) | Says: a few thousand 2D crystals predicted exfoliable or stable versus a few hundred synthesised; stability conditions (non-positive formation energy and no soft vibrational mode) "do not provide how to reach the energy minimum"; including kinetics and growth pathways in simulation "remains an open question"; reliable screening for non-van der Waals 2D materials (silicene-like) has not been established; how many predicted van der Waals ones can really be made "remains unclear". The author's own proposed indicator is a thin-film excess-energy test, validated on a few elemental cases. Physics and chemistry, partly modelling. | new leaves: 1
- S4 | https://arxiv.org/pdf/2201.00964 (Moss, "Fabrication methods for integrating 2D materials", arXiv 2022 review) | read in full: no (abstract, introduction, the heterostructure challenges passage and all of section 5 on challenges and perspectives; the technique sections skipped) | Says: it is "difficult" to control stacking sequence, spacing and twist angle accurately and stably; incompatible fabrication methods for different materials limit scale and cost; no unified synthesis protocols or standards ("2D materials are highly affected by their fabrication process"); "there are no fundamental roadblocks to the industrial implementation". The author is an optics group lead and the review is broad and optimistic. | new leaves: 1
- Search summaries only (read in full: no (search summary)): contact resistance and wafer-scale uniformity in an imec 300 mm pilot line, graphene lacking a band gap for digital logic, and substrate-aware computational design of 2D materials.

## Value leaves
### V: 2D-material chips of thousands to millions of transistors that work despite the defects every fabrication run makes, by design redundancy and layout around faults
- topic: CHEM.nano.two-dimensional-materials
- wants: chip makers; developers of flexible and low-power 2D electronics
- state: works at toy scale
- worth: speculative: the "valley of death" between hero transistors and products (S1); the entire value of 2D logic sits behind this bridge
- model: designed
- obstacles: S1: single modules reached about 80% yield, a whole 115-transistor processor only a few percent, because film transfer introduces defects; "lack of fault-tolerant chip design" is named by the authors as a cause alongside process. Silicon survives similar problems with redundancy and spare units and the authors expect the same to help. Design question with a process cause behind it. Related to V-185 (compiling around each chip's defect map) but for 2D logic.
- practice: improve transfer by direct growth; test and discard
- math: a circuit family whose function is certified to survive a stated rate of dead or stuck transistors, with area overhead bounded; yield versus redundancy bound
- mark: in source
- source: S1

### V: A validated design model (compact model) for 2D transistors that is accurate for sub-10-nanometre channels, so circuits are designed right before fabrication
- topic: CHEM.nano.two-dimensional-materials
- wants: chip designers; electronic design automation vendors
- state: stalled
- worth: speculative: nothing at scale can be designed without it; silicon's BSIM model played this role
- model: fitted
- obstacles: S1: atomic-accurate simulation (NEGF, DFT) is "computationally prohibitive" for large circuits; many compact models exist, but a "standardized, quantum-aware compact model ... is still lacking" and none is validated across groups. Design and modelling question; fitted to measurements, so the exact-result route is weak here.
- practice: each group fits its own model to its own devices
- math: a compact model with proved error bound against the atomistic simulation across the design range
- mark: in source
- source: S1

### V: Complementary logic (n-type and p-type devices with matched strength) from one 2D process or one 2D material
- topic: CHEM.nano.two-dimensional-materials
- wants: low-power 2D chip makers
- state: works at toy scale
- worth: speculative: needed for the low-power advantage of CMOS (S1)
- model: fitted
- obstacles: S1: n-type MoS2 contacts reach 123 ohm micrometres (bismuth) but p-type contacts on WSe2 are 230 to 642 ohm micrometres only with special doping and in the kilo-ohm range otherwise; heterogeneous integration of two materials adds process complexity and drive imbalance. This is a materials and contact-physics obstacle, so the leaf is weak for a mathematics target; I record it for the record.
- practice: n-type-only logic (works at kilohertz) and heterogeneous integration
- math: none seen; circuit-level design that tolerates unbalanced pull-up strength might help
- mark: in source
- source: S1

### V: A 2D-material microprocessor that runs at megahertz clock speed, not kilohertz
- topic: CHEM.nano.two-dimensional-materials
- wants: 2D chip developers
- state: works at toy scale
- worth: speculative: S1 sets a 10 MHz, below 2 volt, non-trivial instruction sequence as a milestone
- model: designed
- obstacles: S1: current 2D processors run about 2 to 20 kHz, limited by the pull-up transistor and drive current; logic families such as DCFL could help "without large channel width". The review is inconsistent about how large the gap to silicon is (100 times versus 10^5 times). Mostly device physics (mobility, contacts) with a design side (logic family).
- practice: improving mobility and contacts
- math: none seen
- mark: in source
- source: S1

### V: A complete standard-cell library and design flow for 2D circuits (scan flip-flops, multipliers, carry logic)
- topic: CHEM.nano.two-dimensional-materials
- wants: designers of 2D chips
- state: stalled
- worth: speculative: needed for compact large circuits
- model: designed
- obstacles: S1: standard cell library "largely incomplete", arithmetic cells beyond adders and the scan flip-flop missing. This is engineering effort and waits on the compact model above; it is routine and I treat it as weak (undone work).
- practice: hand-built cells
- math: none seen
- mark: in source
- source: S1

### V: Magic-angle twisted devices that can be made on demand at a chosen angle with uniform twist, by an automated process instead of hand stacking
- topic: CHEM.nano.two-dimensional-materials
- wants: moire-materials researchers; later quantum sensor builders
- state: works at toy scale
- worth: speculative: without reproducibility, designed twisted stacks (V-042) cannot become devices
- model: designed
- obstacles: S2 states fabrication "is still manual", irreproducible and low yield, only about 38% of devices with micrometre-scale homogeneous regions even with the optimised protocol; S4 says accurate and stable control of twist angle and spacing is "difficult". The obstacles are process, strain and lattice relaxation: experimental, not design. A weak leaf for mathematics except where a design could tolerate angle spread.
- practice: manual dry transfer, anchoring, bubble removal
- math: a design that is certified to keep its designed property under a stated twist-angle disorder
- mark: in source
- source: S2, S4

### V: A computable test of whether a predicted 2D crystal can actually be grown, and by what route
- topic: CHEM.nano.two-dimensional-materials
- wants: materials developers and computational screening groups
- state: works at toy scale
- worth: speculative: a few thousand predicted versus a few hundred synthesised (S3); a hit-rate improvement on every future screening
- model: fitted
- obstacles: S3: stable-on-paper conditions say nothing about how to reach the structure; growth kinetics in simulation is "an open question"; no screening for the non-van der Waals family. Physics and modelling (energy surfaces, kinetics), fitted. The author's own proposed indicator is tested on a few elements only.
- practice: try to grow the candidate
- math: a certificate of synthesisability (path from known precursors with a barrier bound)
- mark: in source
- source: S3

### V: Several different 2D materials combined into one stack on a chip in a planned order, with spacing and twist set by design
- topic: CHEM.nano.two-dimensional-materials
- wants: integrated optics and electronics builders
- state: works at toy scale
- worth: speculative: unlocks designed heterostructure devices at scale
- model: designed
- obstacles: S4: different fabrication techniques for different 2D materials are incompatible, limiting scale and cost; accurate control of stack order, spacing and twist "is still difficult"; combining several tuning techniques is "an open challenge". Process and experiment.
- practice: sequential transfer by hand or by printing
- math: none seen
- mark: in source
- source: S4

## Impressions
The most design-shaped gap is in S1: chips that tolerate their own defects, and a validated design model. Both are what the review itself says is missing, and fault tolerance in particular is named by the authors as a design omission. Most of the other obstacles are process, contacts or growth physics. Twisted-sheet reproducibility (S2) is mainly an experimental craft problem. S1 contradicted a belief of mine that 2D transistors beat silicon in speed; its own numbers say the opposite so far, and the review is inconsistent about the size of the gap. I did not find a graphene-logic stalled-programme source; it only appears in a search summary. I read no page on 2D-material cost or market numbers.

## Not covered
Photonics with 2D materials, graphene composites and coatings, 2D sensors and batteries, MXenes, magnetic 2D materials, and the imec 300 mm pilot-line numbers (page not open).
