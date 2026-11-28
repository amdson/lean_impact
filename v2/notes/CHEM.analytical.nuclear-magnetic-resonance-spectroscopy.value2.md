# CHEM.analytical.nuclear-magnetic-resonance-spectroscopy: Nuclear magnetic resonance spectroscopy (value pass)

## Before reading
Nuclear magnetic resonance (NMR) puts a sample in a strong magnet and listens to the radio-frequency echoes of atomic nuclei, which carry information about which atoms are neighbours. What is designed: the radio-frequency pulse sequences that steer the nuclei (a pulse sequence is a program for the spins), the way data are sampled, the programs that simulate spin behaviour, the programs that turn peaks into assignments and structures, and the polarization schemes that raise the weak signal. The welfare lies in drug discovery and quality control (confirming what a molecule is), protein structure and dynamics, materials and batteries, and metabolic testing. Existing leaf V-573 already holds fully automatic protein structure from raw NMR data, so I stay clear of it. Stalled or toy-scale capabilities I could think of before reading: (1) assignment of every protein peak with a certificate that the answer is the best one; (2) small-molecule structure from routine spectra at expert level with a trustworthy uncertainty; (3) a generator that returns all and only the structures consistent with the spectra; (4) exact simulation of big coupled spin systems; (5) NMR quantum computing, which I knew was abandoned; (6) pulsed polarization boosting at the high fields where research NMR is done; (7) pulse sequences with a proved ceiling on what is achievable; (8) mixture analysis for unknown compounds; (9) accurate prediction of spectra for floppy molecules in solution; (10) faster sampling with guarantees. Before reading I believed that large spin-system simulation was stuck at exponential cost and that pulse design by theory was an open frontier; two pages overturned that, as marked below.

## Sources
- S1 | https://arxiv.org/pdf/1104.3866 (Karabanov, Kuprov and colleagues, On the accuracy of the state space restriction approximation for spin dynamics simulations, 2011) | read in full: no (read the abstract, the introduction, the opening of the applicability section and the conclusions; skipped the algebraic derivation and the examples) | the authors say simulation cost used to be exponential in the number of spins and is now "polynomial, rather than exponential", because large spin systems occupy only a fraction of their state space, mainly "the inevitable presence of relaxation processes"; they derive "rigorous error bounds and basis set requirements". They add that "this does not necessarily mean that the simulation is going to be easy". Contradicts my belief: for liquid-state NMR the simulation scaling problem is largely solved | new leaves: 1
- S2 | https://arxiv.org/html/2607.19406 (Espejo Morales and colleagues, NMR elucidation as an agentic search problem, not a modeling problem, 2026) | read in full: no (read the abstract, the introduction and the discussion; skipped methods, benchmarks and case studies) | structure elucidation "remains a fundamental bottleneck"; the process "is time consuming and requires years of experience"; the earliest expert system (DENDRAL) was "brittle" because rules were hand-coded, and the field then moved from constraint search to end-to-end learning, which "lack[s] the interpretability and explicit reasoning of earlier expert systems"; the new agent reached 71 percent top-1 accuracy against 66 percent for graduate students on one data set, 80 percent on a textbook set, and only about 20 percent on drug-like molecules measured in an industrial laboratory; failures come from committing early to a molecular family, noise, impurities, overlapping peaks, and unstable results across repeated runs. Contradicts my belief that automated 1D NMR elucidation was far from human level: on simple molecules it is at student level, on drug-like molecules it is not | new leaves: 2
- S3 | https://arxiv.org/pdf/1808.00564 (Klukowski and Gonczarek, Towards fully automated protein structure elucidation with NMR spectroscopy, 2018) | read in full: yes for the abstract, introduction and closing paragraph (the whole paper is about four pages, I read about three quarters) | "no robust approach for fully automated analysis of NMR data has been proposed, and some crucial steps in the pipeline are being performed manually", taking "weeks to months"; "the scientific community has been struggling for 30 years"; one survey lists 44 chemical-shift assignment methods; the authors find the global optimum of an assignment formulation by relaxation for sequences over 100 residues and call the method promising but needing "more comprehensive studies" | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/Nuclear_magnetic_resonance_quantum_computer | read in full: yes (the main text) | NMR quantum computing used ensembles of about 10^15 molecules near thermal equilibrium; "as we introduce more logical qubits into our system we require larger samples in order to attain discernable signals"; it was recognised early "that NMR quantum computers would never be very useful due to the poor scaling of the signal-to-noise ratio"; later work found that liquid-state bulk ensemble experiments "do not possess quantum entanglement" so they were "likely to have been only classical simulations"; the largest demonstrations were 7 qubits (Shor's algorithm, 2001). Physics, outside the designed model | new leaves: 1
- S5 | https://arxiv.org/pdf/1111.6647 (Skinner, Glaser and colleagues, Broadband 180 degree universal rotation pulses for NMR spectroscopy designed by optimal control, 2011) | read in full: no (read the abstract and the introduction; skipped the algorithm modifications and the pulse tables) | optimal control can produce stand-alone broadband pulses that beat constructions made of composites of older pulses, "most evident" when tolerance to radio-frequency inhomogeneity is included; they say de novo design of such pulses "has received comparatively little attention" and that it is "an open question whether the composite constructions ... achieve the best possible performance". Contradicts my belief that pulse design was unsolved: single pulses are designed by computation today | new leaves: 1
- S6 | https://arxiv.org/html/2511.19244 (Carvalho, Nielsen and colleagues, Longitudinal pulsed dynamic nuclear polarization transfer via periodic optimal control, 2025) | read in full: no (read the abstract and the introduction; skipped methods and supporting information) | dynamic nuclear polarization raises nuclear signal "by orders of magnitude"; nearly all applications use continuous microwaves; pulsed schemes give "increased control over the spin dynamics"; the authors cope with "microwave power limits, inhomogeneity, and phase transients"; the new sequences reach transfer bandwidths over 100 MHz with a peak microwave field of 32 MHz, but at a magnetic field of only 0.35 tesla | new leaves: 1

## Value leaves
### V: Assignment of every peak of a protein spectrum with a proof that the assignment is the best one consistent with the data, for proteins of several hundred residues
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: structural biologists and drug-discovery groups using NMR
- state: works at toy scale
- worth: speculative: S3 says the manual part of the pipeline takes weeks to months per protein; no sourced figure for the value
- model: designed
- obstacles: S3: "struggling for 30 years", 44 assignment methods listed in one survey, none robust enough to go unattended; the authors reached a global optimum of an assignment formulation by relaxation only for sequences just over 100 residues, and the method "requires more comprehensive studies". Peaks missing from the data (overlap, relaxation) are a physics problem, but the formulation of what counts as a consistent assignment is a design problem. This sits under, and is narrower than, V-573
- practice: semi-automatic programs with expert checking; heuristic search
- math: an assignment formulation as an optimisation with a tight relaxation, with a stated condition (peak completeness, noise) under which the relaxation returns the true assignment, and a certificate when it does not
- mark: in source
- source: S3

### V: Structure of a drug-sized molecule from its routine spectra at expert chemist level, with the uncertainty of the answer reported
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: medicinal and process chemists; natural-product and quality-control laboratories
- state: works at toy scale
- worth: speculative: S2 says elucidation "is time consuming and requires years of experience"; the number of such determinations is large but I have no sourced figure
- model: fitted
- obstacles: S2: about 20 percent top-1 accuracy on industrial drug-like data against 71 to 80 percent on simpler sets; errors from early commitment to a molecular family, noise, overlap; answers vary between repeated runs. End-to-end models trained on simulated spectra did worse than the search agent on lab data, so the gap between simulated and real spectra matters. Mostly design of the search and verification, with data a second factor
- practice: expert interpretation; software that suggests candidates from tabulated shifts; learning models (S2)
- math: a verification procedure with a guarantee: a proposed structure is accepted only if a stated discrepancy between predicted and measured spectrum cannot be matched by any rival in the generated candidate set, with a bound on false acceptance
- mark: in source
- source: S2

### V: A structure generator that returns all and only the molecules consistent with a set of spectral constraints, fast enough for drug-sized molecules
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: structure elucidation in pharmaceutical and natural-product laboratories; anyone who needs to know that a rival structure was not missed
- state: stalled
- worth: speculative: completeness would turn an elucidation into a statement that no other structure fits; no sourced figure
- model: designed
- obstacles: S2 gives the history: the early expert systems (DENDRAL) had hand-coded rules and were "brittle", and "the field subsequently shifted away from constraint-based search" toward learned end-to-end prediction, which lacks the explicit reasoning. The authors of S2 attribute the earlier failure to the design (hand-coded knowledge). The combinatorial growth of candidates with molecule size is my own addition. Design question
- practice: older exhaustive generators for small molecules; learned proposals without completeness; agent-guided search (S2)
- math: constrained graph enumeration (all molecular graphs with given atom counts and forbidden or required fragments, with tolerant constraints from noisy shifts) with output-sensitive running time and a proof of completeness
- mark: in source
- source: S2

### V: Exact simulation of large coupled spin systems where relaxation does not cut the problem down (solids, long-lived states, quantum-sensor spin clusters), with a certified error
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: designers of solid-state NMR and polarization experiments; designers of spin-based sensors and memories
- state: works at toy scale
- worth: speculative: no sourced figure
- model: designed
- obstacles: contradiction of my earlier belief: S1 says liquid-state simulation is now polynomial because relaxation keeps spin systems in a small part of their state space; so the unsolved case is where that condition fails. S1 does not discuss it; this leaf is my extrapolation from the condition they state. Design question (error bounds without the relaxation assumption)
- practice: restricted-basis simulation (S1) with checks on small systems; brute force on a dozen or so spins
- math: rigorous error bounds for truncated spin-correlation bases when decoherence is weak, or tensor-network or cluster expansions with certified error
- mark: own
- source: S1

### V: Pulsed polarization transfer that works at the magnetic fields of research NMR, with the microwave power that exists there
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: solid-state and biological NMR groups needing more sensitivity
- state: works at toy scale
- worth: speculative: dynamic nuclear polarization raises signal by orders of magnitude (S6), which cuts measurement time by the square of the gain; no sourced dollar figure
- model: designed
- obstacles: S6 designs sequences by optimal control and reaches broad bandwidth with low microwave amplitude, but at 0.35 tesla; high-field research instruments (9 tesla and more) are my knowledge and there microwave sources deliver little field amplitude and the electron line is much broader. S6 names power limits, inhomogeneity and phase transients as the hardware difficulties. Design question under power and bandwidth constraints; the source hardware is an engineering limit
- practice: continuous-microwave DNP with the efficiency falling at high field (own knowledge); pulsed sequences in the laboratory at low field
- math: a bound on the achievable transfer bandwidth for a given peak microwave amplitude and electron line shape; sequences achieving it
- mark: in source
- source: S6

### V: A proved ceiling on the signal any pulse sequence can obtain for a given spin system and relaxation, so a designed sequence is known to be optimal or how far from optimal it is
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: designers of experiments for big proteins and weak samples
- state: works at toy scale
- worth: speculative: no sourced figure
- model: designed
- obstacles: S5 shows optimal control gives excellent single pulses but says it is "an open question whether the composite constructions ... achieve the best possible performance"; optimisation finds local optima and gives no ceiling. Limits are known for transfer between coupled spins without relaxation (own knowledge); with relaxation and many spins, not. Design question. Contradicted my belief that pulse design was open: single pulses are done, what is missing is the bound and whole-experiment design
- practice: numerical optimal control of single pulses and short blocks (S5); hand-built sequences for whole experiments
- math: upper bounds on coherence transfer with relaxation (an optimisation over completely positive maps), and sequences meeting them
- mark: in source
- source: S5

### V: Identification and amounts of every compound in a complex mixture (blood, urine, food, natural extract) from one NMR spectrum, including compounds in no library
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: metabolic testing and food authenticity laboratories
- state: works at toy scale
- worth: speculative: no sourced figure
- model: fitted
- obstacles: my own thought; none of the pages read treats mixtures. Peak overlap, shifts that move with acidity and ions, and no predicted spectrum for unlisted compounds. S2 reports overlapping peaks as a main failure even for single compounds. Mix of design (deconvolution model) and data
- practice: library fitting for several dozen known metabolites; expert assignment
- math: identifiability of components in overlapped spectra under a line-shape model with shift variation, and recovery guarantees
- mark: own
- source: S2

### V: Predicted spectra of flexible, solvated drug-like molecules accurate enough to tell isomers apart
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: chemists checking proposed structures; automated elucidation tools
- state: works at toy scale
- worth: speculative: no sourced figure
- model: fitted
- obstacles: S2 reports that learning models trained on large sets of simulated spectra did worse than a tabulated-shift agent on laboratory spectra of drug-like molecules, which shows a gap between predicted and measured spectra. The cause (conformational averaging, solvent, errors in the quantum calculation) is my addition, not from S2. Mix of physics and model design
- practice: quantum-chemical shift calculations on a few conformers; learned shift predictors
- math: none seen
- mark: in source
- source: S2

### V: Multidimensional spectra measured from a small random subset of points, with a reconstruction that is guaranteed to preserve peak positions and relative intensities
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: protein and metabolomics NMR groups who spend days on one multidimensional experiment
- state: works at cost
- worth: speculative: the measurement time falls roughly in proportion to the points skipped; no sourced figure
- model: designed
- obstacles: my own thought; not in the pages read. Non-uniform sampling with reconstruction is routine, but quantitative accuracy depends on the sampling schedule and the algorithm, with no general guarantee for intensities. Design question
- practice: schedules chosen by experience; compressed-sensing and maximum-entropy reconstruction
- math: sparse-recovery guarantees for the structured (exponentially damped) signals of NMR, with sampling schedules meeting the conditions
- mark: own
- source: prior

### V: A quantum computer built from the nuclear spins of molecules in a liquid
- topic: CHEM.analytical.nuclear-magnetic-resonance-spectroscopy
- wants: quantum-computing researchers (historically)
- state: abandoned
- worth: speculative: low; the approach was dropped
- model: designed
- obstacles: S4: signal falls as qubits are added so samples must grow; liquid-state ensemble experiments contained no entanglement, so they were "likely ... only classical simulations"; the largest was 7 qubits. The attribution is to physics (ensemble at thermal equilibrium), outside the designed model, so not a target. Recorded for completeness
- practice: other qubit technologies
- math: none seen
- mark: in source
- source: S4

## Impressions
Two surprises. First, the simulation of large spin systems is no longer a stuck problem for liquid samples (S1), and optimal-control pulse design is a working tool (S5), so the two NMR-specific mathematical leaves that remain are the ones beyond those results: certified error without relaxation, and a ceiling on what any sequence can do. Second, the 2026 elucidation paper (S2) shows automation of small-molecule structure at student level on easy data and 20 percent on industrial data; the stated failures (commitment too early, instability across runs) are design failures of the search, which makes a complete, verifiable structure generator the most distinctive new object. For proteins, S3 shows the same pattern: an optimisation formulation that works at 100 residues but not beyond. Mathematics looks decisive for completeness of generators and for certified assignment; it would not help the spectrum prediction leaf (conformations and solvent) or the quantum-computing leaf (physics). I found no source for the polarization leaf at high field and am reasoning from the low-field demonstration.

## Not covered
Hyperpolarization by dissolution and by parahydrogen, nuclear magnetic resonance imaging and relaxometry, solid-state crystallography by NMR, low-field benchtop instruments, NMR of intrinsically disordered proteins, magnet and probe design. Pages from journals (the Schanda perspective on dynamics and the 2016 quantitative NMR perspective) were not in Europe PMC full text, so they were not read.
