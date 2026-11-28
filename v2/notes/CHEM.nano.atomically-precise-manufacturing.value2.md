# CHEM.nano.atomically-precise-manufacturing: Atomically precise manufacturing (value pass)

## Before reading
Atomically precise manufacturing means building a chosen structure atom by atom or molecule by molecule, with every part where the design says. Today it is done in three ways: a sharp probe microscope that moves atoms or removes hydrogen from a silicon surface (hydrogen lithography), molecular tools carried on a probe that hand over a carbon fragment (mechanosynthesis), and self-assembly (DNA origami, already covered by the DNA topic). The long vision, from Drexler, is a desktop "nanofactory": many tiny positioning machines building bigger and bigger atomically exact parts, with a computer holding the plan. The money, if it worked, would be in electronics (devices with identical atoms and no calibration), quantum computers, and eventually cheap exact materials. The tree already holds a reliable build sequence for a chosen structure (V-038), molecular electronic circuits (V-187), many-probe parallel writing under the nanofabrication topic (V-043), and compiling a layout to a fabrication sequence tested in simulation (V-194). I tried not to repeat these. Stalled or laboratory-only capabilities I could think of before reading: (1) the diamond mechanosynthesis programme of Freitas and Merkle, simulated since 2002 but never run; (2) a closed set of tools that can build and recharge each other; (3) extension from flat patterns on a surface to three-dimensional structures; (4) per-step success high enough for long build sequences; (5) STM fabrication without a human expert (it takes weeks of operator time per device); (6) many tools in parallel, to reach billions of atoms; (7) convergent assembly from nanometre to metre; (8) circuit layouts that tolerate the defects of the starting surface; (9) quantum devices whose qubits are insensitive to a one-nanometre placement error; (10) predicting step yields before building.

## Sources
- S1 | https://arxiv.org/html/2409.00955v1 (Shvydun, Bristot, Sato, "A Comprehensive Analysis of the Future of Atomically Precise Manufacturing", arXiv 2024) | read in full: no (abstract, introduction, section 4.1 and 4.2 opening, section 5 opening on material wealth, and conclusion; the sections on environment, space travel, surveillance not read) | Authors say: the older literature is speculative and ignores physical constraints; the "huge technological barrier" is scaling bottom-up from micro to macro, because there are more failure points (they cite Randall et al.); few physical barriers for DNA origami, only technical ones (stability, size, production scale). The paper is by a few student-level authors and mostly extrapolates; I treat it as a weak source. | new leaves: 1
- S2 | https://en.wikipedia.org/wiki/Mechanosynthesis | read in full: no (introduction, diamond mechanosynthesis section, and history opening; later sections not read) | Says: getting exactly one molecule on a tip is possible but "has proven difficult to automate"; products need hundreds of millions of atoms; the main tooltip (DCB6Ge) was simulated for a full 200-atom diamond surface only, by dead reckoning with no sensing of the three outcomes (right place, wrong place, no placement), placement speed limited by slow tool recharging; broader use "awaits more advanced technology for constructing molecular machine systems". Design-side obstacles stated by the field itself. | new leaves: 3
- S3 | https://en.wikipedia.org/wiki/Molecular_assembler | read in full: no (history, nanofactory, self-replication, and the Drexler-Smalley debate sections; regulation and later sections not read) | Says: no synthetic assembler has been built; the 2013 Leigh rotaxane peptide machine and the 2017 programmable four-product molecular robot are the nearest; Smalley's "fat fingers" and "sticky fingers" objections were answered by Drexler in 2001; "no one has discovered an insurmountable problem ... and no one has proved that the theories can be translated into practice". | new leaves: 2
- S4 | https://arxiv.org/html/2605.27250v1 (Cowie et al., CBN Nano Technologies, "Atomically precise mechanosynthesis of carbon structures on hydrogenated Si(100) by inverted-mode STM", arXiv May 2026) | read in full: no (abstract, introduction, results text on yields and the three-step mechanism analysis; the methods and supplement not read) | Says: per-site C2 donation yields 93%, 97%, 92%, 84% for four target structures; about 3% hydrogen-abstraction side events and about 3% unexplained others (351 interactions); "reliable ... synthesis leveraging out-of-plane bonding to build extended structures remains a key challenge"; the two bonds that compete (germanium-carbon and silicon-carbon) are computed as nearly equal in energy (5.200 vs 5.139 eV) yet the experiment cleaves preferentially one; control depends "as much on preparation of the build site" as on the tool. Contradicts my belief that the experimental programme had not produced multi-step mechanosynthesis. Written by the company funded to do it, so promotional. | new leaves: 2
- S5 | https://arxiv.org/pdf/2501.04535 (Roadmap on Atomic-scale Semiconductor Devices, arXiv 2025; pdftotext) | read in full: no (introduction, the opening section on dopant arrays in full (challenges, advances, conclusion), the silicon dangling-bond atomic-printing section in full, and the tip-induced single-atom incorporation section in full; the other roughly twenty sections only by headings) | Says: dopant placement is limited to about 1 nanometre uncertainty from four error sources (lithography errors, stochastic precursor attachment, diffusion, non-crystalline overgrowth); only dangling-bond patterns are "error free" now but writing speed is limited by probe positioning; target is hundreds of atoms in a minute, billions in ten hours; one donor-dot device took over two weeks of dedicated operator time and an expert to identify defects and to condition the tip; layouts must tolerate pre-existing surface defects. Roadmap authors call APM for dangling bonds "at hand" (advocacy). | new leaves: 4
- Search summaries only (read in full: no (search summary)): the 2008 Freitas and Merkle systems-level reaction pathway study (1620 tooltip structures, 65 sequences, 328 steps, 354 side reactions) and patents describing build sequences with simulated reliability.

## Value leaves
### V: The diamond mechanosynthesis programme: a chosen diamond-like part built from a computed full set of tools, simulated since 2002 and never carried out in a laboratory
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: advanced materials and machine parts; the long-term nanofactory
- state: stalled
- worth: speculative: exact diamond-grade parts at low cost; the premise of Drexler's "radical abundance", no cost figure available
- model: designed
- obstacles: S2: only one tool (DCB6Ge) simulated on a full 200-atom surface; no way proposed to tell right, wrong or missing placement; slow recharging; the whole route "awaits more advanced technology for constructing molecular machine systems". Patents (search summary) call it a laboratory curiosity. Smalley blamed physics (fat and sticky fingers); Drexler replied; Wikipedia (S3) records the dispute unresolved. As far as these pages go, the missing parts are design (a complete tool set with sensing and recharging) and experimental (S4 now shows C2 donation on silicon, not diamond).
- practice: STM-based fragment transfer on silicon is the closest experiment (S4); simulations by computational chemistry
- math: a proof that a given tool set is closed (can make and recharge itself from feedstock) and that every step has a target yield over the allowed tip errors
- mark: in source
- source: S2, S3

### V: A closed tool set: molecular tools that can build every tool in the set, recharge each other from simple feedstock, and make a wide range of stiff carbon structures
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: whoever wants positional chemistry without importing exotic tools each time
- state: works at toy scale
- worth: speculative: the bootstrapping step needed for any manufacturing line
- model: designed
- obstacles: S2 reports a computed nine-tool set (hydrogen, carbon, germanium) that makes and recharges itself by standard quantum chemistry, but only on paper; "Further research to consider alternate tips will require time-consuming computational chemistry and difficult laboratory work". Computational cost is a design-side constraint; the lab part is experimental.
- practice: single tools tested one at a time (S4 uses one tool type, C2 on germanium-adamantane)
- math: closure of a reaction network under tool synthesis; a search over tool sets with proved reaction reliability
- mark: in source
- source: S2

### V: Mechanosynthesis that builds extended three-dimensional covalent structures, not only short patterns on a flat surface
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: nanoscale electronics, quantum devices, materials
- state: works at toy scale
- worth: speculative: needed for out-of-plane devices
- model: designed
- obstacles: S4 states that building extended structures remains "a key challenge"; their result is short carbon chains (polyynes) on silicon. Obstacle is both chemistry (next-bond reliability) and design (planning the order of tool and surface preparation).
- practice: hand-run STM sequences by a team; 84 to 97 percent per target (S4)
- math: none seen
- mark: in source
- source: S4

### V: Build sequences whose per-step success is made close to certain by sensing each outcome and repairing it, so structures of thousands to billions of atoms come out right
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: any atom-by-atom manufacturer
- state: works at toy scale
- worth: speculative: success of a 1000-step sequence at 93 percent per step is about zero, at 99.99 percent is 90 percent; no market figure
- model: designed
- obstacles: S4: 93%, 97%, 92%, 84% per site with about 3% unexplained outcomes; S2: the original diamond tool plan used dead reckoning with no sensing of the three outcomes. The sensing exists in the experiment (the tool images the site) but is applied by hand. Design question (when to check, what to repair), partly experimental. Overlaps with V-038 (reliable build sequence) but this leaf is the self-correcting loop, not the ordering.
- practice: operators inspect after each step; S5 notes errors force the operator to repair or abandon the site
- math: error-correcting construction: the probability of a correct final structure given step error rates and a repair rule, and the repair rule that maximises it
- mark: in source
- source: S4, S2, S5

### V: Atomic fabrication that runs without an expert: tip conditioning, defect recognition and repair done by the machine
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: quantum-device and atomic-circuit makers
- state: works at cost
- worth: speculative: one donor-dot device took over two weeks of operator time (S5); automation turns this into a production process
- model: designed
- obstacles: S5: the tip must be atomically perfect, tip conditioning consumes effort, expertise is needed to read defects; machine learning for feature detection and tip conditioning has been tried "with promising results" on dangling-bond devices but not on the full precursor and incorporation process. Mostly engineering and data, not a missing idea; I record it as weak.
- practice: human operators plus early machine learning
- math: none seen
- mark: in source
- source: S5

### V: Millions to billions of atoms placed in hours by parallel or much faster tools (the throughput that makes the technique a manufacturing method)
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: electronics makers; nanofactory builders
- state: works at toy scale
- worth: speculative: roadmap aim is hundreds of atoms per minute, billions in ten hours (S5); S2 says products need hundreds of millions of atoms
- model: designed
- obstacles: S5: dangling-bond printing is error-free now, but speed is limited by probe positioning accuracy; S2: one-molecule-on-tip is hard to automate. Mostly instrument speed and cost; the design part is scheduling and parallel error handling, already held as V-043 (many-probe parallel writing); recorded here for completeness.
- practice: serial writing
- math: see V-043
- mark: in source
- source: S5, S2

### V: Convergent assembly: a plan for building a macroscopic exact part from nanometre-scale tools with a proved bound on total error and time
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: nanofactory builders
- state: stalled
- worth: speculative: the architecture needed to go from atoms to objects
- model: designed
- obstacles: S3 lists many architecture proposals since 1992 (convergent assembly, replicating nanofactory, exponential assembly) that exist as designs; "no one has proved that the theories can be translated into practice". S1 independently says scaling bottom-up from micro to macro "leads to significantly more potential failing points". Nobody I read attributes the stall to a particular missing design result; the objection is rather that nobody has funded building the parts. Design questions plus funding.
- practice: only paper design
- math: a bound on error and throughput of a hierarchy of positioners, given error per step and defects at each level
- mark: in source
- source: S3, S1

### V: A machine that builds a molecule from a chosen sequence of building blocks by following a programmed track, scaled beyond four-product and short-chain demonstrations
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: pharmaceuticals, sequence-defined materials
- state: works at toy scale
- worth: speculative: ribosome-like synthesis of arbitrary sequences without biology
- model: designed
- obstacles: S3: Leigh's rotaxane machine adds amino acids in sequence (2013), the 2017 robot makes any of four stereoisomers; no more general assembler has been built. The page names no obstacle beyond the absence of research effort until recently; the real limits (programmable reading head, feeding supply) are my guess, design questions. Related leaf in the molecular-machines note.
- practice: automated solid-phase synthesis does the job at the macroscale
- math: none seen
- mark: in source
- source: S3

### V: Predicting, before the experiment, the yield of each tool step from the tool's design
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: designers of mechanosynthesis tools
- state: works at toy scale
- worth: speculative: lets a build plan be accepted or rejected on paper
- model: fitted
- obstacles: S2 (search summary for the numbers): Freitas and Merkle note 0.14 eV energy errors could change which pathway dominates; S4: the two competing bonds are computed nearly equal in energy yet experiment cleanly prefers one, so the computation does not predict the observed selectivity. Physics-model accuracy plus design.
- practice: run it and count (351 interactions in S4)
- math: a computable certificate of selectivity robust to quantum-chemistry error bars
- mark: own
- source: S4, S2

### V: Quantum devices from dopant atoms whose qubit gates tolerate the one-nanometre placement uncertainty of current fabrication
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: quantum computer builders
- state: works at toy scale
- worth: speculative: part of the route to silicon quantum computers; numbers not given in S5
- model: designed
- obstacles: S5: placement uncertainty about 1 nm from four error sources; the donor wavefunction oscillates so exchange coupling varies with position, which "creates variability" and makes high-fidelity two-qubit gates "challenging". The authors propose dangling-bond devices as an alternative and electric-field-compatible encodings. Both design (encoding choice) and process (chemistry).
- practice: tune each device after measuring it
- math: a gate or encoding with proved insensitivity to placement jitter of a stated size
- mark: in source
- source: S5

### V: Atom-scale circuits laid out automatically around the defects found on the starting silicon surface
- topic: CHEM.nano.atomically-precise-manufacturing
- wants: atomic-circuit and quantum-device makers
- state: works at toy scale
- worth: speculative: converts surface defect density from a yield killer to a layout constraint
- model: designed
- obstacles: S5: automated mapping of defects and defect-avoiding layout is "needed"; circuits must "allow for a degree of morphing". Related to V-185 (compiling around each chip's defect map) but for atom-scale silicon. Design question.
- practice: operator chooses a clean patch by eye and starts afresh elsewhere on error
- math: layout with a guarantee of fitting a circuit into a random defect field at a given density; percolation-type bounds
- mark: in source
- source: S5

## Impressions
The field has two distinct stories. One is the long nanofactory vision, which looks stalled at design on paper (S2, S3), and which none of the pages blames on physics proved wrong, only on lack of build effort. The other is atomic-scale silicon fabrication, now with a first multi-step mechanosynthesis result (S4) and a roadmap (S5) that says error-free printing is in hand. S4 contradicted my picture: experimental carbon-fragment transfer at 84 to 97 percent per step exists, in 2026. The strongest structural point is the arithmetic of long sequences: per-step success of 93 percent is far from enough, so error-correcting construction is the mathematical gap. Several of my leaves repeat things already in the tree (V-038, V-043); I marked them.

## Not covered
Self-assembly routes (DNA, covered elsewhere), atomic layer deposition, atom-by-atom writing in other materials (graphene nanoribbons, single-atom catalysts), cost accounting, and the policy and risk literature (S1 sections 5.2 to 5.4).
