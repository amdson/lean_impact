# CHEM.nano.molecular-programming-and-chemical-react: Molecular programming and chemical reaction networks (value pass)

## Before reading
This topic treats a test tube as a computer. Information is carried by DNA strands (or enzymes and other molecules) that react by strand displacement (one strand kicks another out of a partly paired complex), and a program is written as a chemical reaction network (a list of reactions such as A plus B giving A plus C) that a compiler turns into real DNA. Uses: diagnostics that decide inside the sample (for example "is this disease profile present"), molecular controllers for synthetic cells and materials, smart drug release, and chemical computation where silicon cannot go. Already held in the tree: compiling any reaction network into a small set of real molecules (V-034), classifiers with error bounds (V-035), error-correcting codes for molecular storage (V-036), tested self-assembled memory and logic (V-192), self-clocked molecular circuits (V-562), bulk copying of information polymers (V-565). Stalled or laboratory-only capabilities I could think of before reading: (1) large DNA circuits that do not leak; (2) circuits that finish in minutes, not days; (3) circuits that survive blood or cell culture; (4) circuits that can be reused; (5) enzyme-free or cold-chain-free field diagnostics; (6) chemical networks that learn, not only recognise; (7) chemical timers and counters from a uniform start; (8) a molecular computer with more than a few hundred distinct parts, given the cost of sequence design; (9) cells programmed by DNA-level logic from a compiler.

## Sources
- S1 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol347-dna31/LIPIcs.DNA.31.11/LIPIcs.DNA.31.11.pdf (Derauf and Thachuk, "Leakless Polymerase-Dependent Strand Displacement Systems", DNA 31 conference 2025; pdftotext) | read in full: no (abstract, introduction, summary of contributions, and discussion; the gate construction and appendix experiments only skimmed) | Authors say: spurious "leak" output with no correct input "remains a persistent limitation", worsened by poor DNA quality and fraying at helix ends, and it "severely degrades the reliability of large-scale DNA circuits"; the leakless motif can be made arbitrarily robust but only by redundancy that deepens the network and slows kinetics; polymerase systems mis-prime; polymerases often need refrigeration so diagnostics "may require a cold-chain". Mostly design (their own architecture is a design fix), with enzyme stability as chemistry. | new leaves: 3
- S2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10127273 (Wang, Thachuk, Soloveichik, "Speed and Correctness Guarantees for Programmable Enthalpy-Neutral DNA Reactions", ACS Synthetic Biology 2023; Europe PMC full text) | read in full: no (introduction and the intro's statement of results and tail; the proofs and supplement not read) | Authors say: leak is "an important obstacle to scaling up strand displacement systems"; their combinatorial analysis shows the penalty to leak can be made arbitrarily large and that the completion level "does not decrease arbitrarily with the depth of the cascade". It is theory about linearly connected cascades with no fan-in or fan-out. Design question. | new leaves: 1
- S3 | https://ar5iv.labs.arxiv.org/html/1304.0872 (Doty, "Timing in chemical reaction networks", arXiv 1304.0872) | read in full: no (abstract, introduction, conclusion; the proof sections not read) | Says: for any reaction network respecting finite density and starting from a dense uniform mixture, every producible species appears in constant time, so no such network can act as a timer; consequence for an open question of Angluin, Aspnes and Eisenstat on fast reliable leader election and universal computation from a uniform start; preparing a single copy of a molecule in a test tube "is experimentally difficult". A theory result, not an engineering complaint. | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/DNA_computing | read in full: no (history, applications through renewable computing, capabilities and pros-and-cons sections; the rest not read) | Says: the benchmark square-root circuit takes over 100 hours; localised circuits on a breadboard-like substrate may cut time by orders of magnitude; reusable gate designs "face some issues (such as reaction leaks)"; Cherry and Qian's network recognises 100-bit handwritten digits with weights set by the experimenter in advance; computing answers is slow (minutes to days) and "much harder to analyze" than a digital one. Wikipedia is a secondary source. | new leaves: 3
- S5 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9992816 (Chen et al., "DNA strand displacement based computational systems and their applications", Frontiers in Genetics 2023; Europe PMC full text) | read in full: no (introduction and summary only; the applications sections skimmed by headings) | Says little about obstacles: the summary says DSD is "a simple tool" with "a lot of development potential". Weak as a source for what is stopping the technology. | new leaves: 0
- Search summaries only (read in full: no (search summary)): serum stability of strand displacement circuits (nucleases destroy them; enzyme programs lasted 24 hours before parasitic amplification, from bioRxiv and a 2017 ACS Synthetic Biology paper), a 2024 ChemBioChem minireview on substrate-bound gates, and the Soloveichik-Seelig-Winfree and Johnson-Qian compilation papers.
- Also opened but not used: arXiv 2401.15669 (Shu et al., a JACS perspective on biomolecule processors); read the abstract and opening only, judged too general.

## Value leaves
### V: Large strand-displacement circuits (thousands of gates) whose leak is proved low without making the circuit slower or bigger
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: diagnostics, molecular controllers, synthetic biology
- state: works at toy scale
- worth: speculative: unlocks all large molecular circuits; a molecular diagnostic market is billions of dollars a year but no figure cited by sources
- model: designed
- obstacles: S1 says leak is persistent and worsens with size; each drop in leak costs redundancy, so depth and kinetic slowdown grow. Their polymerase hybrid claims to avoid this, "backed by preliminary experimental demonstrations". Authors attribute the problem to design (partial interactions, branch migration) with a chemistry part (DNA quality, fraying).
- practice: thresholding, shadow circuits, clamps, purification; all fixes by hand and by experiment
- math: a lower bound on redundancy needed per unit leak, and a design matching it
- mark: in source
- source: S1, S2

### V: Molecular circuits that finish a computation in minutes instead of days
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: point-of-care diagnostics, molecular controllers
- state: works at toy scale
- worth: speculative: a diagnostic that answers while the patient waits
- model: designed
- obstacles: S4: the benchmark square-root circuit takes more than 100 hours; low concentrations needed to limit leak slow reactions (from search summary); localised circuits on a substrate may speed by orders of magnitude. Speed and correctness trade against each other (search summary on a 2023 paper). Design question: where to place gates, what concentrations.
- practice: add enzymes or fuel strands to speed up, at the cost of complexity and cold chain (S1)
- math: a bound on the completion time of a circuit as a function of leak level and gate layout
- mark: in source
- source: S4, S1

### V: Strand-displacement cascades that keep their signal and have proved low leak at any depth
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: designers of large molecular circuits
- state: works at toy scale
- worth: speculative: a design rule for any deep molecular logic
- model: designed
- obstacles: S2 proves for linear cascades (no fan-in or fan-out) that leak can be made arbitrarily costly and output does not shrink with depth; nothing proved for branching networks and the 2023 paper is theory about a restricted topology. Design (extend to full circuits) question.
- practice: none seen at scale
- math: extension of the combinatorial leak and completion bounds to circuits with fan-in and fan-out
- mark: in source
- source: S2

### V: A chemical timer, counter and leader election from a uniform well-mixed start, fast and reliable
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: designers of autonomous chemical controllers, synthetic cells
- state: stalled
- worth: speculative: without it, a test tube controller cannot be started from identical molecules; every published universal construction needs a single "leader" molecule, which is "experimentally difficult" to supply (S3)
- model: designed
- obstacles: S3: a reaction network that respects finite density cannot act as a timer from a dense uniform start (a theorem); the open question of whether fast reliable universal computation is possible from a uniform start, posed by Angluin, Aspnes and Eisenstat in 2006, remains open in the page; the author characterises the class of networks to which the theorem applies as unfinished. A theory question that either needs a new construction outside the theorem's assumptions or a proof of impossibility.
- practice: single-copy preparation by dilution or manual picking, or leader election by pairwise elimination that takes time proportional to the number of molecules
- math: decide the open question: construct a fast universal network from a uniform start, or prove none exists inside the finite density model; characterise the class of timer-free networks
- mark: in source
- source: S3

### V: Reusable circuits: gates that run again after being used, with proved leak and renewal
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: sensing, repeated computation, sustained controllers
- state: works at toy scale
- worth: speculative: closer to "DNA that computes like a chip" than one-shot reagents
- model: designed
- obstacles: S4: Reif's group proposed renewable gate designs; both "face some issues (such as reaction leaks)"; other groups tried too. Design question.
- practice: consumable fuel strands
- math: a design for which the renewal cycle has a proved leak and completion bound
- mark: in source
- source: S4

### V: Enzyme-assisted circuits that need no refrigerated enzymes, so molecular diagnostics work in the field
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: field diagnostics in low-resource settings
- state: works at toy scale
- worth: speculative: enzyme-assisted circuits are the fast ones, but polymerases are not stable at ambient temperature and "not all polymerases are amenable to lyophilization" (S1)
- model: designed
- obstacles: S1 names the cold chain as the limit; some thermostable variants exist; this is mostly biochemistry and logistics, with a design component (enzyme-free leakless designs).
- practice: cold storage
- math: none seen
- mark: in source
- source: S1

### V: Chemical neural networks that are trained in the test tube, not only used after the experimenter loads the weights
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: smart diagnostics, adaptive chemical controllers
- state: works at toy scale
- worth: speculative: classifiers that adapt to a sample without a computer in the loop
- model: designed
- obstacles: S4: the 100-bit digit recogniser used weights computed on a computer in advance and set as concentrations; supervised learning inside a chemical neural network was shown in simulation (search summary of Arredondo and Lakin, not read). Design question (implementing learning rules with conserved fuels and leaks).
- practice: weights computed offline and encoded by hand
- math: a chemical learning rule with a proved convergence rate and a bound on the effect of leak
- mark: in source
- source: S4

### V: Circuits that survive blood or cell culture for days without parasitic side reactions
- topic: CHEM.nano.molecular-programming-and-chemical-react
- wants: in-body diagnostics and drug controllers
- state: works at toy scale
- worth: speculative: enables diagnostics and logic-gated drug release in serum
- model: designed
- obstacles: from search summaries only (not read): nucleases digest DNA circuits in serum; DNA and enzyme programs worked for 24 hours before "nuclease-driven parasitic amplification" disrupted them. Mostly chemistry (protective modifications) with a design side (parasite-proof gate architecture).
- practice: protected strands, heat-inactivated serum
- math: a design in which spurious amplification cannot start from any single spurious reaction
- mark: in source
- source: search summary

## Impressions
The central unmet capability is leak control that does not cost speed or size (S1, S2); the field itself says so and has theory aimed at it. The clearest open mathematics is S3: the uniform start timer problem, a precise theory question with a stated consequence for building universal chemical controllers. A weakness: my sources were strongest on theory and thin on the experimental state of the art, and one of my pages (S5) turned out to be a shallow review. S4 contradicted a belief of mine: I thought the speed problem was largely solved by enzyme-assisted designs, but the benchmark circuit still takes over 100 hours (from a secondary source). I could not find the largest circuit built or per-gate cost figures.

## Not covered
DNA data storage (held), DNA origami (separate topic), molecular programming inside living cells (CRISPR logic), cost of DNA synthesis per gate, and chemical oscillators and pattern formation.
