# CHEM.synthesis.flow-chemistry-and-automated-synthesis: Flow chemistry and automated synthesis (value pass)

## Before reading
This topic covers two things that are now joined: chemistry run by pumping liquids through narrow tubes or chips ("flow chemistry"), and machines that carry out chemical procedures with little human handling (robot arms, liquid handlers, synthesis "printers", self-driving laboratories that choose the next experiment by an algorithm). Welfare lies in making drugs, crop chemicals and fine chemicals with fewer hazards (hot, explosive or toxic steps done in tiny volumes), fewer people-hours per molecule, and on-demand small-batch supply. The parent subfield already holds four leaves (solids in flow, scale-up by copying channels, a multistep line checked on paper, a chemistry programming language), so I aim at the internal design gaps those leave open. From memory before reading: (1) Peptide and DNA synthesizers work because one repeated chemistry fits all targets; no such repeated chemistry exists for small molecules (Burke's iterative building-block machine is the nearest, and it is limited to a few bond types); (2) multistep flow lines are tuned step by step, then joined, and the joined line often fails because leftovers from one step hurt the next; (3) steps with different speeds need holding tanks and the timing of the whole line is hand-tuned; (4) gases released by a reaction (nitrogen, hydrogen) wreck the flow regime; (5) a flow recipe does not transfer between reactors because mixing and residence-time distribution are not reported; (6) purification is the unautomated step: telescoping avoids it, but only for sequences that happen to be compatible; (7) errors compound over many steps, with no per-step error control for small molecules as there is for sequence-defined polymers; (8) light-driven reactions do not scale by enlarging the vessel because light does not penetrate; (9) mobile laboratory robots (Cooper, Liverpool, 2020) ran optimisation campaigns but the search space was drawn by hand. Stalled programmes recalled: DARPA Make-It (planner plus robot, 15 drugs made by Jamison and Jensen in 2019), Cronin's Chemputer (a universal machine whose route to chemistry beyond a few reactions is open), Burke's small-molecule synthesizer.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12933328/fullTextXML (Chen et al., "Trends and Challenges in Multistep Continuous Flow Synthesis", JACS Au 2026, a perspective from academic and industrial work on tiadinil, methiadinil, emamectin benzoate) | read in full: mostly (introduction; gas-liquid perspective; solid-liquid challenges and perspective; all of reaction compatibility; numbering-up challenges and the scale-up perspective; all of AI-assisted flow including process analytical technology, digital twins and "de novo flow"; outlook; sizing-up details and the individual solid-handling methods skimmed) | authors name compatibility between consecutive steps (solvent, material, residence time), solids and gases, uniform flow among parallel channels (and its cost), batch data that does not match flow, and missing flow-specific data (reactor geometry, residence time distribution) with no unified reporting format; they call "whether de novo flow can function effectively in complex reaction systems an open challenge"; mostly design plus data | new leaves: 5
- S2 | https://arxiv.org/pdf/2408.09171v3 (Cronin group, "Chemputer and Chemputation", 2024) | read in full: mostly (introduction, section 1, the error-propagation and assembly-index discussion, section 10 practical limitations, conclusions; the formal Turing-machine definitions skimmed) | authors say systems today "are all encoded from the hardware up", so no abstract programming of chemistry exists; they list universally configurable hardware (miniaturisation versus scalability), automatic mapping of a route to a hardware layout, real-time error correction that does not compound over steps, and incomplete reaction knowledge as the hurdles; a 5% error per step leaves under 40% flawless product after 20 steps; their claim of universality holds only within a defined chemical space and finite reagents | new leaves: 3
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11363023/fullTextXML (Tom et al., "Self-Driving Laboratories for Chemistry and Materials Science", Chem. Rev. 2024) | read in full: partly (section 4.3 on multi-step optimisation and telescoping with the Ley, Jensen, Felpin and Bedard examples; section 4.4 opening; 4.8 outlook; section 5 introduction and the closing lines of 5.1; introduction skimmed) | authors say purification hardware kept early multistep self-driving labs to crude-mixture hand-offs that need "cross-compatibility" between steps; ranking routes and choosing the condition search space "usually require large degrees of expert knowledge ... chemical intuition", an "active challenge"; domain expertise defines and constrains the search problem | new leaves: 3
- S4 | https://arxiv.org/html/2312.00808v1 (review of organic chemistry, automation and AI, 2023) | read in full: partly (the robot-based automation and autonomisation sections, the conclusion, outlook and recommendations) | says the range of reactions that can be performed autonomously "remains limited"; MIDA boronate cages work for sp2-sp2 bond formation but not for stereo-specific sp3 bonds, which the new TIDA cage (Burke, 2022) addresses; most platforms are partial automation; weak on stated obstacles (a survey of successes) | new leaves: 1

## Value leaves
### V: A small-molecule synthesis machine built on one repeated coupling chemistry, as peptide and DNA synthesizers are, that makes drug-like molecules containing many saturated carbon-carbon bonds and stereocentres
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: medicinal chemists who need quick, repeatable access to new molecules
- state: works at toy scale
- worth: speculative: if one repeated cycle could build a wide class of drug-like molecules, the number of hand steps per molecule would fall from dozens to a program run
- model: designed
- obstacles: S4: the iterative building block (MIDA boronate) only supports flat (sp2-sp2) bonds; a new block (TIDA) was reported in 2022 to extend it to saturated bonds; S2: universality is claimed only for a chosen chemical space; the missing piece is a building-block design (a protecting-group cage plus a coupling reaction that is clean enough to repeat), an idea question and partly chemistry experiment
- practice: peptides, DNA and RNA are built this way; small molecules are made by hand route by route, with a few special-purpose machines
- math: none seen directly; a classification of which bond-forming steps can be made repeatable (clean, selective, no step-specific tuning) would define the target
- mark: in source
- source: S4

### V: A flow plan that works the first time, with the flow behaviour (mixing, time spent in the reactor) predicted from reactor shape and the reaction's rate law, so batch screening is skipped
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: process chemists; makers of flow equipment
- state: works at toy scale
- worth: speculative: S1 says moving from batch to flow wastes "considerable time and resources" and that flow is used for only one or two steps in industry today
- model: fitted
- obstacles: S1: batch data does not match flow; datasets lack reactor geometry and residence time distribution; whether "de novo flow" (starting directly in flow) works in complex systems "remains an open challenge"; part data and experiment, part a design question (how to describe a reactor in a form that predicts its behaviour)
- practice: batch screening first, then manual retuning in flow; closed-loop optimisation in flow (Jensen, Noel) works for single steps
- math: a reduced model of mixing and residence time distribution with proven accuracy ranges
- mark: in source
- source: S1

### V: A flow recipe that transfers between reactors from different makers, because the reactor is described by a standard set of numbers (mixing, residence time distribution, heat transfer) from which results carry over
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: groups that share, buy or scale processes; builders of data sets for machine learning
- state: stalled
- worth: speculative: removes re-development when a process moves between sites
- model: designed
- obstacles: S1: reaction data sets lack reactor geometry, residence time distribution and mixing efficiency, and laboratories use different hardware with no common reporting scheme; the Open Reaction Database includes some fields; mostly a design (what to report) plus community adoption
- practice: processes are re-optimised at each site
- math: a minimal sufficient set of dimensionless descriptors such that two reactors with equal descriptors give equal outcomes within a stated tolerance
- mark: in source
- source: S1

### V: Gas-evolving and gas-consuming reactions (nitrogen from diazonium chemistry, hydrogen from borohydride, hydrogenation) run in narrow tubes with a flow pattern that is predicted and stays stable
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: process chemists who use gas-forming reagents
- state: works at cost
- worth: speculative: these reaction classes are common in drug and dye manufacture and a major reason flow is not used for them
- model: designed
- obstacles: S1: sudden gas release "disrupts the laminar flow" and makes the gas-liquid mixing irregular; remedies are special reactors (back-pressure, tube-in-tube, ultrasound, spinning disk) that are reaction specific; a design question about regime control rather than physics outside the model
- practice: back-pressure regulators and tube-in-tube reactors tuned per reaction
- math: stability analysis of gas-liquid slug flow with a source term; a control law that holds the regime stable
- mark: in source
- source: S1

### V: A continuous line whose steps run at very different speeds (seconds to hours) stays timed and stable without hand tuning, with a rule that sets holding volumes and pump rates
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: makers of multistep continuous processes
- state: stalled
- worth: speculative: S1 calls multistep continuous lines "the foundation of future smart factories and dark plants" but says industry uses flow for only one or two steps
- model: designed
- obstacles: S1: residence time for each step must match the others; remedies (raise concentration, hold tanks, loops) are case by case; a scheduling and control design question (the model is a network of tanks and tubes with reactions)
- practice: hand tuning, then monitoring with in-line infrared and NMR (Kappe, S1)
- math: scheduling and stability theorems for reaction networks with delay (a pipeline with proven bounded buffers and no starvation)
- mark: in source
- source: S1

### V: Joint optimisation of a multistep sequence, not step by step, so a good second step is chosen knowing what the first leaves behind
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: groups building self-driving multistep flow platforms
- state: works at toy scale
- worth: speculative: the examples reach 2 to 4 steps; S3 says the hardware shows "existing constraints to a simultaneous optimization of telescoped reaction sequences"
- model: fitted
- obstacles: S3: early examples optimised each step separately then joined them (Ley: lidocaine, bupropion), and joint work needs the steps to be "cross-compatible" with no isolation; hardware for purification in the loop is the obstacle; the optimisation methods (Bayesian search) exist, so the missing piece is the formal coupling model between steps (leftover composition passed on), a design question
- practice: separate optimisation of each step followed by manual joining
- math: sequential decision methods where the state is the composition passed to the next step, with sample-size guarantees
- mark: in source
- source: S3

### V: Automated purification that decides, from the crude mixture alone, which separation to use and carries it out, so that sequences need not be limited to steps that tolerate each other's by-products
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: groups building automated multistep synthesis machines
- state: stalled
- worth: speculative: S3 states purification hardware is the reason early self-driving laboratories avoided isolation altogether
- model: fitted
- obstacles: S3: separation (extraction, filtration, chromatography) is hard to automate; S2: the chemputer's modules for filtration and extraction must serve very different reaction types; choosing a separation requires a model of the mixture, partly fitted; no formal decision rule exists (design question); the hardware itself is engineering effort
- practice: chemists choose columns and solvents by thin-layer chromatography by eye; a robot for thin-layer chromatography data exists (S4) but the choice remains human
- math: a decision procedure for separation from measured features, with a stated failure case that hands the mixture to a person
- mark: in source
- source: S3

### V: Automated multistep synthesis with error control: after each step a measurement decides whether to continue, repeat or discard, with a stated bound on the chance that a wrong intermediate goes on
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: groups running long automated sequences, including for sequence-defined molecules
- state: works at toy scale
- worth: speculative: S2's own example is a 5% per-step error giving under 40% perfect product after 20 steps
- model: designed
- obstacles: S2: errors compound; dynamic error correction needs in-line sensors that work across reaction types and recursive correction loops; "emergent properties not predicted by existing models" can appear; the assembly-index bound on how hard a molecule is to make is theoretical; the design of checkpoints with guarantees is a design question; sensors are an engineering matter
- practice: chemists test intermediates by hand; peptide synthesizers use in-line deprotection checks
- math: sequential testing and error-correcting control for chemical processes with an unreliable sensor (a coding-theory style guarantee)
- mark: in source
- source: S2

### V: Automatic wiring of a machine for a given route: from a chemical procedure, a compiler picks the modules, valves and connections and proves the layout can run the procedure
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: laboratories with modular robotic platforms
- state: works at toy scale
- worth: speculative: S2 says universally configurable hardware and its mapping from synthesis route to hardware are central unmet needs
- model: designed
- obstacles: S2: "chempiling" must adjust the hardware set-up in real time and needs a level of synchronisation that is "difficult to achieve"; modules must handle many reaction types at several scales; this is partly engineering and partly a design question (the layout language and its checks). Overlaps with the held programming-language leaf (V-208); this one is the hardware side
- practice: engineers wire a platform by hand for each route
- math: a typed hardware-graph language with a check that a layout realises a procedure (reachability and volume constraints)
- mark: in source
- source: S2

### V: A self-driving chemistry laboratory that draws up its own experimental search space (which reagents, which ranges, which routes to try) instead of having a chemist define it
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: any group running automated optimisation
- state: stalled
- worth: speculative: S3 says domain expertise to "define and constrain the experimental search problem" is one of the two pillars behind every self-driving laboratory success so far
- model: fitted
- obstacles: S3: ranking routes and identifying "reasonable condition search spaces" still need a human; "chemical intuition" is not formalised; a design question about representing chemical plausibility, though largely data
- practice: expert defines the search space; Bayesian optimisation searches inside it
- math: none seen
- mark: in source
- source: S3

### V: Scaling a single flow reactor up in size, not by copying it, while keeping its mixing and heat removal (and, for light-driven reactions, its light delivery)
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: manufacturers of fine chemicals and drugs
- state: works at cost
- worth: speculative: the copying route (held leaf V-206) is costly; S1 says copying "will increase both capital investment and operational expenses"
- model: designed
- obstacles: S1: enlarging channels "inevitably alters the hydrodynamic and transport" behaviour; predictive scale-up models are called crucial; for light-driven reactions, light penetration (own knowledge, no page read) falls with depth, so a larger tube lets the reaction slow; a design question (similarity rules)
- practice: scale-up by trial and tuning; numbering up
- math: scale-invariant design rules (a family of reactors with provably equal mixing and heat-removal behaviour as size grows)
- mark: in source
- source: S1

### V: A digital twin of a whole multi-unit flow plant that predicts residence time and solvent-swap results well enough to train control software without wasting experiments
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- wants: operators of continuous plants
- state: works at toy scale
- worth: speculative: reinforcement-learning solvent switching was demonstrated on a model plant only (S1)
- model: fitted
- obstacles: S1: examples are trained on past campaigns and a differential-algebraic model; whether twins carry over to new reactions is not shown; data are scarce, negative results rarely published, so mostly a data problem
- practice: trial runs; kinetic models fitted per process
- math: none seen
- mark: in source
- source: S1

## Impressions
The strongest unmet idea in this topic is the one in S2 and S4 together: an automated machine for small molecules needs the equivalent of the peptide synthesizer's single repeated cycle, and nobody has an accepted design for it; the iterative building-block approach has one working bond type extended in 2022. The second is error control across many steps, where no theory of "how many steps can an automated machine take before the product is useless, and how to measure and fix" exists for small molecules; S2 only sketches it. Flow-specific leaves (timing of steps, gas flow regimes, transferability of recipes) are real design gaps but several are mainly engineering. Data gaps (negative results, reporting standards) are real, but they are not what a proof can fix. I expected solids handling to dominate this topic's complaints; S1's text on solids says the right solution "is not universal" and varies with reaction, which supports the held solids leaf but also says no single design fixes it.

## Not covered
Photochemical and electrochemical flow in depth (only recalled); biocatalytic and enzymatic cascades in flow; the Make-It and Cooper mobile robot post-mortems (no source page was reachable); cost studies of dark plants; the sections on gas-fed methods and individual solid-feeding methods in S1 were skimmed, not read.
