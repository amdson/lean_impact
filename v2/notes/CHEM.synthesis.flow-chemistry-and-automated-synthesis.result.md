# CHEM.synthesis.flow-chemistry-and-automated-synthesis: Flow chemistry and automated synthesis (result pass)

## Before reading
The parent note already holds, for this topic: Taylor-Aris dispersion in a pipe, bounds on conversion from the residence-time distribution (Zwietering), flow equalisation across parallel channels fed by a manifold, the absence of a blocking guarantee for solids, and no-wait scheduling of a shared platform. I do not repeat them. What is left falls into five groups. (1) Exact statements about reactors as designed objects: the attainable region of all reactor networks, optimal temperature profiles along a tube, tanks-in-series and dispersion closed forms, thermal-runaway limits on channel size. (2) Statements about how steps are chained: how much of a contaminant survives a chain of purification steps, how many stages an extraction needs, what a composition rule for chemical streams would say. (3) Results about the programming layer of automated synthesis: what a chemical programming language that is rich enough to loop and branch can and cannot have checked in advance. (4) Mixing and multiphase results from fluid mathematics that bear on small channels: lower limits on how fast any stirring can mix, thin liquid films around plugs, how likely an arch of particles is to block a constriction. (5) Precisely stated open items where design has no proved rule: runaway-safe operating region of a cooled tube, a composition theorem for multistep lines, a safe particle-to-channel ratio. Before searching I expected the theory to be classical chemical engineering with few recent theorems; the pages bear that out and show that the newest theory strand is on the language and the logic side (Turing completeness of a chemical language), where the mathematical obstacles have not been stated.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5480366/fullTextXML (Shukla and Kulkarni, "Automating multistep flow synthesis: approach and challenges in integrating chemistry, machines and logic", Beilstein J. Org. Chem. 2017) | read in full: mostly. Read: abstract, introduction, the case-study control strategies, Table 1 of challenges, the sections on special cases (clogging, maximum allowable temperature, constant conversion) and the conclusion. Not read: reference list, details of Tables 2 | what has to be solved before a multistep flow synthesis can be automated and controlled | new leaves: 3
- S2 | https://arxiv.org/pdf/2502.02872 (Gahler, Thomas, Lach, Cronin, "Achieving Operational Universality through a Turing Complete Chemputer", 2025, JACS Au 2026) | read in full: partly. Read: abstract, introduction, the simulation argument and conditional-execution construction, the discussion of conditional logic, the conclusion, and the supplementary passages on halting, finiteness and undecidability. Not read: the colour-gamut experiment details and the Busy Beaver step tables | formal computability of a chemical programming language (XDL) running on a robot | new leaves: 3
- S3 | https://en.wikipedia.org/wiki/Attainable_region_theory | read in full: yes (the whole short page) | definition of the attainable region and its two uses (reactor network synthesis, performance targeting) | new leaves: 1
- S4 | https://arxiv.org/pdf/2305.16929 (Basha, Savage, McDonough, del Rio Chanona, Matar, "Discovery of mixing characteristics for enhancing coiled reactor performance through a Bayesian Optimisation-CFD approach", 2023) | read in full: partly. Read: abstract, introduction, conclusions. Not read: methods, numerical details | plug-flow quality of a coiled oscillating tube measured by the equivalent number of tanks in series | new leaves: 1
- S5 | https://arxiv.org/pdf/2208.11643 (Vani, Escudier, Sauret, "Influence of the solid fraction on the clogging by bridging of suspensions in constricted channels", 2022) | read in full: partly. Read: abstract, introduction, the discussion with the stochastic model (section on probability of clogging), conclusions. Not read: experimental methods and result figures | probability of arch formation at a constriction | new leaves: 2
- S6 | https://en.wikipedia.org/wiki/Plug_flow_reactor_model | read in full: partly. Read: introduction, assumptions, mass balance and first-order solution | standard plug-flow model | new leaves: 0
- S7 | search summaries only (four web searches: flow reviews; chemical programming language verification; attainable region literature; clogging models) | read in full: no (search summary) | pointers to the pages above and to the Hildebrandt thesis (not opened; host not allowed) | new leaves: 0
- S8 | no page | read in full: not applicable | all other leaves are from memory and marked own | new leaves: 11

Overturned by pages: (a) I believed that bending a tube (Dean vortices) always narrows the residence-time spread. S4 says secondary flow in coils appears only above a Reynolds number of about 40, an improvement in radial mixing over a straight tube is not seen until above about 300, and in an oscillating coil the plug-flow quality switches on and off with oscillation strength (equivalent tank number about 7 in one regime and about 1 in a neighbouring one, best 29.8). So no monotone design rule exists and the authors fall back on Bayesian optimisation of a flow simulation. (b) I believed the Turing completeness of a chemical programming language was a statement about logic. S2 proves it only for a finite tape, by simulating small Turing machines with coloured vials, and itself says the infinite tape is idealised; strictly the machine is a finite-state device, for which safety properties are decidable but possibly very costly to check. S2 also states that the halting problem is the exact analogue of "does a procedure finish". (c) S5 says that for a constriction of width below three particle diameters clogging happens eventually even at low solid fraction; I had no stated threshold for this before.

## Result leaves
### R: Attainable region of reactor networks: for a given reaction system and feed composition, the set of all outlet compositions reachable by any network of plug-flow reactors, stirred-tank reactors and mixing (and bypass) is a convex region in composition space that contains the feed. When the objective is a function of outlet composition alone, an optimal network exists on the boundary of this region. In two dimensions the boundary is built from plug-flow reactor trajectories, stirred-tank reactor points and straight mixing lines, and an algorithm constructs it; in three or more dimensions there are only necessary conditions (a candidate region is attainable only if its boundary is convex and the reaction rate vectors point inward or tangent to it) and no general construction.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: S3 gives the definition (collection of all outcomes of all reactor combinations, convex in state space, two uses: reactor network synthesis and performance targeting; origin Horn 1964, refined by Glasser, Hildebrandt, Feinberg). The boundary structure in two dimensions, the necessary conditions and the lack of a general higher-dimensional construction are from memory (Feinberg and Hildebrandt 1997; Feinberg 2002), not read. Missing: a complete construction, with a proof of attainability, in three or more concentrations, and inclusion of heat, pressure drop and finite mixing.
- type: geometric optimality theory for designs
- used: used in reactor network design in chemical engineering
- mark: in source
- source: S3

### R: Optimal temperature profile along a tube for a single reversible exothermic reaction: the rate at each conversion is largest at one temperature (the optimal-temperature curve, which falls as conversion rises, because the reverse reaction grows faster than the forward one), so the tube that reaches a given conversion in least residence time holds the temperature on that curve (or at the maximum allowed temperature where the curve lies above it). For an endothermic reversible reaction the best temperature is the highest allowed. A tube with several independently set heating zones can approximate the curve as closely as wanted.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: classical result of optimal reactor design (Denbigh 1944, Aris 1961), from memory, not read. Missing: the corresponding exact optimal profiles with several coupled reactions (the Pontryagin conditions give necessary conditions but need numerical solution), and a certificate of global optimality for non-convex kinetics; S1 notes that temperature is not a usable control variable where safety limits apply, which is the situation for which this theory is incomplete.
- type: optimal control solution for a designed system
- used: used in design of ammonia, sulfur trioxide and methanol converters; flow chemistry allows zoned heating
- mark: own
- source: prior

### R: Tanks in series and Jensen: a stream passed through N equal well-mixed tanks has residence-time variance equal to the square of the mean time divided by N, so N measures plug-flow quality (the dispersed-flow model with Bodenstein number Bo gives N of about Bo over 2 for large Bo). For a first-order reaction the unreacted fraction after N tanks in series is (1 plus k times tau over N) to the power minus N, which decreases in N towards exp(minus k tau), the plug-flow value, from above; for any reaction whose conversion-against-time curve is concave, any residence-time distribution with the same mean converts no more than plug flow does (Jensen's inequality applied to the segregated-flow average).
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: standard (from memory except the use of N as a figure of merit, which S4 uses: coil reactors under oscillation reach N of 29.8 at best and N of 10 is taken as the minimum acceptable). Missing: a design rule that gives, for a coiled or oscillating reactor, the geometry and oscillation that guarantee a stated N; S4 finds only an empirical optimal region (Strouhal number 0.8 to 2, oscillatory Reynolds number 60 to 300) with sharp on-off behaviour.
- type: scaling law and convexity bound
- used: used throughout reactor design
- mark: in source
- source: S4

### R: Danckwerts closed form for a first-order reaction in a reactor with axial dispersion: with Peclet number Pe (length times speed over dispersion coefficient), Damkohler-type number k tau, and a equal to the square root of (1 plus 4 k tau over Pe), the exit-to-inlet concentration ratio is 4a exp(Pe/2) divided by [(1 plus a) squared times exp(a Pe/2) minus (1 minus a) squared times exp(minus a Pe/2)], which tends to plug flow as Pe grows and to a single stirred tank as Pe goes to zero. S1 notes that in a multistep line, flow rate rises at each point where a reagent stream joins, so dispersion and required volume grow along the line.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: Danckwerts 1953 (formula from memory, not rederived; the effect of rising flow rate is S1's Table 1). Missing: the same closed form for consecutive reactions (yield of an intermediate), and a design rule that sizes the diameter and volume of each step of a line so that the end-to-end yield under dispersion meets a stated bound.
- type: exact closed-form conversion
- used: used in reactor design
- mark: in source
- source: S1

### R: Thermal runaway limit on channel size (Frank-Kamenetskii): for a fluid with a heat-releasing reaction of rate proportional to exp(minus E over RT) in a channel whose wall is held at temperature T0, the steady temperature field stays bounded only if the dimensionless number delta (heat released per unit volume per second times width squared over conductivity times RT0 squared over E) is below a critical value, about 0.88 for a slab, 2.0 for a long cylinder and 3.32 for a sphere; above it no steady state exists and the temperature runs away. This fixes the largest channel half-width or radius for given kinetics and wall temperature.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: Frank-Kamenetskii 1939 (critical values from memory), exact for the zero-order heat release with fixed wall temperature and conduction only. Missing: criteria with reactant depletion, convective transport along the tube and a coolant of finite capacity, which is the real situation; S1 lists maintaining temperature below the maximum allowed (diazotisation, lithiation) as a case where the control strategy rests on monitoring because no such rule is available.
- type: critical design inequality
- used: used in safety assessment of storage and reactors
- mark: own
- source: S1

### R: Runaway-safe operating region of a cooled tubular reactor is not given by a theorem: parametric sensitivity (small changes in inlet temperature, coolant temperature or flow causing a large change in hot-spot temperature) is predicted by empirical criteria (Bilous and Amundson 1956; Morbidelli and Varma 1988) which agree only approximately with each other and with simulation, and none gives a certificate for all parameter values in a stated range for arbitrary reaction orders.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: open
- detail: from memory, not read; S1 confirms that the safe region is currently handled by monitoring and cut-off logic. Missing: a computed region of operating parameters, proved to contain no runaway, for the standard tube model with a given kinetic law (possible approach: Lyapunov or sum-of-squares certificates for the steady profile family).
- type: missing safety certificate
- used: not used outside engineering practice
- mark: own
- source: S1

### R: Kremser equation for counter-current extraction (the in-line work-up step): with N ideal stages in counter-current contact and extraction factor E (distribution coefficient times solvent flow over feed flow), the fraction of solute left in the feed is (E minus 1) divided by (E to the N plus 1 minus 1), for E not equal to 1, so the number of stages needed for any stated recovery follows in closed form; a single membrane separator is one stage.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: classical (from memory). S1 lists liquid-liquid extractors and membrane separators as the in-line separation devices; the relevant gap is that distribution coefficients of intermediates are not known without measurement. Missing: predictions of partition coefficients of new intermediates in mixed solvents accurate enough (within a few tenths of a logarithmic unit) to put a guaranteed recovery on paper, and a theorem that includes emulsification and carry-over of the other phase.
- type: closed-form design equation
- used: used in extraction design
- mark: own
- source: S1

### R: Impurity carry-over bound for a chain of steps: for a molecule that is an impurity at the start of a multistep process, the fraction reaching the final product is at most the product of conservative purge factors of the steps after its formation (each factor an upper bound on the share of the impurity that passes that step), assuming that the impurity does not form again later and that purge factors do not depend on each other. This gives a guaranteed ceiling that can be compared with a specified limit.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: composition of bounds is trivial; the practice of assigning purge factors from reactivity, solubility, volatility and partition behaviour is from memory (Teasdale and coauthors 2013). S1 notes that a by-product can affect the yield of the next step, a coupling not covered by this bound. Missing: validated per-step bounds computed from molecular structure, and a bound that remains valid when by-products from one step change the chemistry of the next.
- type: compositional guarantee
- used: used in regulatory assessment of impurities, by scoring rather than proof
- mark: own
- source: S1

### R: A composition rule for chemical streams: if each unit of a line (reactor, mixer, separator, pump) is described by an input set (ranges of flow, temperature, concentrations, solvent, impurity levels it tolerates) and a guaranteed output set, then for a feed-forward line with no recycle, containment of each unit's output set in the next unit's input set implies that every steady state of the line is within every unit's tolerance; with recycle or shared utility loops, existence of a steady state inside the tolerances follows from a fixed-point argument if the line map is continuous and maps a closed convex set into itself. The elementary containment argument is a theorem about sets; what is missing is any way to obtain guaranteed (not estimated) output sets for reactors with non-linear kinetics and dispersion.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: my own statement; the fixed-point part is Brouwer's theorem. S1 says automating a multistep line needs each unit's set-points and time scale re-examined and that laboratory systems may not carry over; no formal composition exists in any page I read. Missing: guaranteed enclosures of reactor outputs (validated numerical enclosures of the model's solutions, with a sound model of the dispersion), and a type system for streams.
- type: compositional design theorem (set containment)
- used: not used
- mark: own
- source: S1

### R: Turing completeness of a chemical programming language: the chemical description language XDL, extended with a Measure step that stores a Boolean from a sensor reading, a condition on any step, and loops with exit conditions, can simulate a Turing machine with a finite tape on a robot platform, as shown by running two- and three-state Busy Beaver machines and a binary adder with coloured vials as tape cells; the authors state that this makes the platform able to carry out any algorithm over its unit operations.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: Gahler, Thomas, Lach, Cronin (S2): a demonstration by simulation argument on finite tapes, not a proof that covers every program; the supplement says the infinite tape is an idealisation and that termination of a procedure is the halting problem. Missing: a precise formal semantics of the language (including time, volume and failure of steps), and a theorem about which unit operations are needed for completeness over chemical (rather than computational) transformations.
- type: expressive power of a language
- used: used on the Glasgow Chemputer platform
- mark: in source
- source: S2

### R: Static checking of a chemical program: because a language with unbounded loops and sensor-dependent branching can encode the halting problem, no algorithm can decide for every program whether it ever overflows a vessel, exceeds a temperature or mixes incompatible reagents (Rice's theorem); but for programs whose loops have bounded repeat counts and whose branches depend on a finite set of sensor outcomes, such properties are decidable by exhaustive symbolic execution of volumes, temperatures and vessel contents, and for loop-free programs the check is linear in program length. Since a physical platform has finite state, the general check is also decidable, only with state-space cost.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: my own derivation from S2's statements (Turing completeness in the finite-tape sense, halting problem undecidable). Missing: an actual checker with a proof of soundness for volumes, solvent compatibility and reaction hazards over uncertain sensor outcomes, and a statement of the hazard rules as machine-checkable predicates (the compatibility tables are chemical data, not mathematics).
- type: decidability boundary for a safety checker
- used: simulation mode in XDL runs a final check by simulating, not by proof
- mark: own
- source: S2

### R: Dilution by repeated one-to-one mixing: any target concentration of the form c over 2 to the d, of a stock solution diluted by a buffer, is reached exactly with d mixing steps of equal volumes (one for each binary digit, scanned from the least significant digit), using at most d plus 1 input droplets of stock or buffer in the bit-scanning construction, and the number of droplets discarded as waste can be reduced further by sharing intermediate droplets.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: bit-scanning dilution on digital microfluidic chips (Thies, Urbanski and coauthors, 2008; later waste-minimising mixing-tree work), from memory, not read. Missing: exact complexity of preparing a target ratio of several reagents with minimum waste and mixing steps, and tolerance to volume errors in each mixing (error propagation grows with depth).
- type: construction with exact step count
- used: used in biochip sample preparation
- mark: own
- source: prior

### R: Lower limits on how fast any stirring can mix: for a velocity field with bounded speed gradient (or bounded enstrophy), the scale of a mixed passive scalar can shrink no faster than exponentially in time (Crippa and De Lellis 2008; Lin, Thiffeault, Doering 2011), so the mixing time to reach scale s grows at least like the logarithm of the initial scale over s; the matching construction, flows that mix at exponential rate under the same budget, exists (Alberti, Crippa, Mazzucato 2019; Elgindi and Zlatos 2019). With molecular diffusion the time to mix to the Batchelor scale is of order one over the stretching rate times the logarithm of the Peclet number, against width squared over diffusivity without stirring.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: from memory, not read; these are results in fluid mathematics. Missing: three-dimensional channel designs (static mixers, twisted or curved tubes) with a proof that they achieve exponential stretching under steady laminar flow at the Reynolds numbers of flow chemistry (S4 notes that coil Dean flow only helps above certain Reynolds numbers), which is why mixing in small reactors is still designed numerically.
- type: sharp bound with matching construction
- used: not used outside the field; chaotic advection design is numerical
- mark: own
- source: prior

### R: Liquid film around a plug in segmented flow (Bretherton): for a long gas bubble or immiscible plug moving at small capillary number Ca (viscous force over surface tension) in a tube of radius R, the wall film left behind has thickness about 0.643 R (3 Ca) to the power two thirds, so the film thins quickly as speed falls; exchange of dissolved species between neighbouring slugs is carried by this film and falls with it.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: Bretherton 1961 (lubrication theory, small capillary number; from memory, not read); extended empirically at larger Ca (Aussillous and Quere 2000). Missing: a proof-grade bound on the dispersion of a solute in slug flow including the film, and treatment of reaction in the film and of solids carried in slugs.
- type: asymptotic law
- used: used in design of gas-liquid and liquid-liquid segmented-flow reactors
- mark: own
- source: prior

### R: Probability model of clogging by arches: for a suspension of particles of diameter d flowing to a constriction of width W, an arch spans the constriction when n = floor(W over d) plus 1 particles are present in an area of (n minus 1) times pi d squared over (4 times the maximum packing fraction) around an arriving particle, and then the arch must be stable, with an assumed probability alpha0 to the power n minus 1; this reproduces the measured decrease in the average number of particles that pass before clogging as solid fraction rises, and the sharp jumps as n changes. A constriction narrower than about three particle diameters clogs eventually even at low solid fraction.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: partial
- detail: Vani, Escudier, Sauret 2022 (S5); the arch-stability probability alpha0 to the n minus 1 is a fitted ansatz (value about 0.08 in their fit, from the search summary), with particles treated as points that may overlap. Missing: a derivation of the stability probability from friction coefficient, particle shape and constriction angle, three-dimensional geometry, and the effect of flow rate, which the authors say matters.
- type: stochastic model with fitted ingredient
- used: not used outside the field
- mark: in source
- source: S5

### R: Is there a safe opening-to-particle ratio, above which a constriction never clogs? For dry grains leaving a silo, experiments gave a mean avalanche size that appears to diverge at a finite critical orifice size of about five grain diameters, while later analysis argues the mean grows exponentially without ever diverging, so clogging probability would be small but never zero. S5 says that for suspensions numerical studies disagree on whether bridging needs a threshold solid fraction. A theorem or a decisive measurement, for a stated geometry, would turn "channel at least k times the particle size" from a rule of thumb into a design rule with a stated blocking probability per litre.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: open
- detail: S5 introduction (disagreement on threshold fraction, read); the silo findings are from memory (Zuriguel and coauthors 2005; Thomas and Durian 2015). Missing: a proof or counter-example in a stated model (two-dimensional frictional disks with a flat orifice would be the cleanest case) and its extension to suspensions.
- type: existence of a threshold
- used: not used outside the field
- mark: in source
- source: S5

### R: Photon-limited throughput of photochemical flow reactors: the number of product molecules per second cannot exceed the quantum yield times the rate of absorbed photons (so the throughput of a given lamp and reactor is bounded above for a reaction of quantum yield not greater than one, higher only for chain processes), and by the Beer-Lambert law the fraction of light absorbed across a channel of depth d is 1 minus 10 to the power of minus (extinction coefficient times concentration times d), so for a strongly absorbing mixture most light is absorbed within a depth of about two over (extinction coefficient times concentration) and a deeper channel has a dark core. Uniform illumination at larger scale therefore needs numbering-up in the light direction, not wider channels.
- topic: CHEM.synthesis.flow-chemistry-and-automated-synthesis
- status: proven
- detail: from memory (elementary physics). Missing: a design theorem for the geometry (lamp arrangement and channel layout) that gives a stated uniformity of absorbed dose with scale; S1 lists induction heating and photochemistry scale-up as unreported at large scale.
- type: upper bound from conservation of photons
- used: used in photoreactor design
- mark: own
- source: prior

## Link hints
- Attainable region theory with V-099 and V-206: a design for continuous production that is shown, not just tested, to be the best reactor network, with scale-up by copying.
- Static checking of chemical programs with V-208: the programming language whose procedures are checked before any chemical is touched has a decidability boundary that sets which checks are possible.
- Stream composition rule with V-207: multistep synthesis in one line checked on paper to fit together needs guaranteed output sets for reactors with dispersion.
- Impurity carry-over bound with V-099: continuous drug manufacture with quality guaranteed by design needs validated purge bounds per step.
- Kremser equation with V-207 and V-088: in-line separators sized to a guaranteed recovery, and provably minimum-energy separation.
- Mixing lower bounds and constructions with V-206 and V-207: channel designs with a proved mixing time make scale-up by copying predictable.
- Arch probability model and critical ratio with V-205: flow reactors that move solids without blocking need a probability of blocking per unit volume.
- Runaway-safe region with V-206 and V-099: copying channels or scaling up with a certificate that no copy can run away.
- Tanks-in-series figure of merit with V-206: coil and oscillating reactor design that guarantees a stated plug-flow quality.
- Thermal runaway limit with V-205: a maximum channel size that holds for exothermic steps with solids formation.
- Optimal temperature profile with V-213: conditions on a tube carry over to new molecules only if the optimal curve can be recomputed from measured rate data.
- Photon-limited throughput with V-206: scale-up of photochemical steps by copying needs a rule for uniform dose.

## Impressions
The most transferable pieces are exact statements that are rarely used together: the attainable region, the Danckwerts and Kremser closed forms, the Frank-Kamenetskii limit and the lower bounds on mixing speed are each a complete theorem in their home model, and all of them are used one at a time by designers who then tune. A theorem that composes them into a guarantee for a whole line (every unit's output inside the next unit's tolerance, with enclosures for non-linear kinetics and dispersion) is the missing idea in this topic, not laboratory effort. On the programming side the new fact is that a chemical language that can loop and branch has undecidable safety properties in general, so a checker has to be built for a restricted fragment and the restriction itself is a design choice worth specifying and proving. The solids problem has a clean statement (is there a finite safe ratio) that is open even for idealised grains.

## Not covered
Photoredox and electrochemical flow cells in detail; biocatalytic flow; crystallisation and continuous solids processing beyond clogging; gas-liquid mass transfer correlations; kinetics identification from flow experiments (identifiability); optimisation algorithms (belongs to reaction optimisation); process analytical technology and sensor design; costs. The Hildebrandt thesis on attainable regions was not opened because its host is not on the allowed list.
