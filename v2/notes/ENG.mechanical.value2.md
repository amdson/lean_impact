# ENG.mechanical: Mechanical engineering (value pass)

## Before reading
Mechanical engineering designs and runs things that move, carry load, cut, flow and exchange heat: engines and drivetrains, machine tools, forming and casting lines, printers for metal parts, heat exchangers and heat pumps, gearboxes, mechanisms and factory cells. Its money lies in manufacturing (cost per good part, scrap, rework, tooling lead time), in energy use (engines, refrigeration, heating and cooling of buildings) and in downtime. Before searching, here is what I could think of that was promised and stalled or only works in a laboratory, topic by topic. Flow: reliable prediction of flow that separates from a surface; combustors that burn hydrogen without violent pressure oscillations. Structures: complex forming of high-strength sheet metal without trial-and-error dies; fatigue-safe hinge-free (compliant) machines. Heat: heat exchangers designed for boiling and condensing refrigerants without leaning on rival fitted formulas. Tribology (friction and wear): superlubricity (near-zero friction) at engineering scale; wear life predicted before building. Mechanisms: compliant machines. Machining: robots that cut metal as accurately as rigid machine tools. Forming and casting, printing: printers that correct themselves while building. Assembly: robots that assemble flexible things such as wire harnesses. Powertrains: engines with fully free valve timing (camless). Acoustics: thin broadband sound barriers (metamaterials). Method note: in a first step the web pages could not be opened and I wrote the note from search summaries. In a second step (network widened) I read six pages (S9 to S14 below) and revised the note: corrected leaves are marked in their obstacles lines and new leaves were added. Sources S1 to S8 are still search summaries only, and several sites (MDPI, Annual Reviews, National Academies) still could not be opened.

## Sources
- S1 | search: turbulence modelling of separated flow, summaries of https://www.mdpi.com/2311-5521/9/12/278 and https://www.icas.org/ICAS_ARCHIVE/ICAS2022/data/papers/ICAS2022_0104_paper.pdf | read in full: no (fetch blocked) | authors say Reynolds-averaged models are unreliable once the flow separates because the turbulence is not near-wall and its stresses are not equal in all directions; ICAS paper says the approach has reached diminishing returns; this is a modelling (design-of-the-model) question | new leaves: 0 (already held as V-142)
- S2 | search: camless engine, summary of https://www.enginelabs.com/news/failure-to-launch-what-happened-to-the-freevalve-cam-less-engine/ and https://hackaday.com/2016/02/16/where-are-all-the-camless-engines | read in full: no (fetch blocked) | commentators say cost, packaging, reliability at scale, and that conventional engines improved enough to remove the incentive; no source names control design | new leaves: 1
- S3 | search: additive manufacturing qualification, summaries of https://www.nationalacademies.org/read/27939/chapter/13 (2024 National Academies workshop), https://www2.deloitte.com/insights/us/en/focus/3d-opportunity/3d-printing-quality-assurance-in-manufacturing | read in full: no (fetch blocked) | speakers say qualification is inefficient and erases the benefit of printing; re-qualification after any change costs nearly as much as the first; process control is mostly open-loop; both a modelling and a measurement problem | new leaves: 1
- S4 | search: tribology from first principles, summaries of https://www.arxiv.org/pdf/2511.20342 and https://stle.org/files/TLTArchives/2023/12_December/Cover_Story.aspx | read in full: no (fetch blocked) | authors say first-principles friction models are immature, quantum methods reach only hundreds of atoms, small changes in surface or environment shift friction by tens of percent; mostly a scale-bridging (modelling) question, partly experiment | new leaves: 1
- S5 | search: thermoacoustic instability, summary of https://annualreviews.org/doi/pdf/10.1146/annurev-fluid-122316-045125 (Juniper and Sujith) | read in full: no (fetch blocked) | authors say the oscillations are hard to predict and are removed by small ad hoc design changes that can be ruinously expensive to find; hydrogen fuel brings new instabilities; design and modelling question | new leaves: 1
- S6 | search: compliant mechanisms, summaries of https://compliantmechanisms.byu.edu/about-compliant-mechanisms and https://www.mdpi.com/2227-9717/11/10/2914/html | read in full: no (fetch blocked) | authors say design is harder than for rigid linkages, fatigue life of flexure hinges is not fully analysed, and strength and fatigue are seldom in the optimisation; design question plus thin data | new leaves: 1
- S7 | search: sheet-metal springback, summaries of https://par.nsf.gov/servlets/purl/10529303 and https://arxiv.org/pdf/2511.10852.pdf | read in full: no (fetch blocked) | authors say advanced high-strength steels (anisotropy, thickness variation) make prediction hard, industry still re-machines dies by trial and error, and physics-based models are too slow for real-time use | new leaves: 1
- S8 | search: refrigerant two-phase heat transfer, summaries of https://centaur.reading.ac.uk/121811 and https://info.ornl.gov/sites/publications/Files/Pub125082.pdf | read in full: no (fetch blocked) | authors say exchanger size and cost swing strongly with which of eight fitted boiling and condensing formulas is chosen and it is unclear how to select or combine them; mostly model-form uncertainty, partly lack of data | new leaves: 1
- S9 | https://en.wikipedia.org/wiki/Camless_piston_engine | read in full: yes | the article says the main technical limit is that cams give very high force and stiffness, so valve position is controlled accurately at very high speed, and actuators are unlikely to match 20,000 rpm; it also says camless two-stroke engines exist in marine and power-station use and that Camcon and others are still developing car versions; this is force and speed (engineering and physics), not control design | new leaves: 0 (corrected the camless leaf)
- S10 | https://arxiv.org/pdf/2511.20342 (Li, Gumbsch, Greiner, "Predicting friction under vastly different lubrication scenarios") | read in full: yes (supplement not read) | authors say friction is notoriously hard to reproduce because tribological systems are extremely sensitive to tiny variations (a 1 micrometre bump along a 132 mm track raised friction up to 300 percent) and show positive chaos measures (Lyapunov exponents); about 23 percent of primary energy goes to friction and wear (citing Holmberg and Erdemir); they predict high-friction places with 74 to 86 percent success from surface height, curvature and misalignment oscillation (fitted model, bearing steel pin-on-disk only); modelling and measurement question | new leaves: 1
- S11 | https://arxiv.org/pdf/2511.10852 (Chen et al., adaptive digital twin of sheet metal forming, Northwestern) | read in full: introduction, method outline and closure; middle sections skimmed | authors say forming by the English wheel is artisan-dependent and lacks a digital counterpart; how to generate toolpaths for a target shape when input and state are high-dimensional coupled fields is unresolved; finite-element models are too slow online, pure machine learning needs expensive data and does not generalise; they show a reduced model (proper orthogonal decomposition plus Koopman operator) with predictive control and online updating forming a coupon to target on a robot; modelling question | new leaves: 1
- S12 | https://arxiv.org/pdf/2404.13673 (Chen, Yao et al., review of in-situ monitoring and adaptive quality control in laser additive manufacturing) | read in full: introduction and the closed-loop control section (4.1); sensing sections only skimmed | authors say most machines run open loop with fixed parameters; closed-loop controllers have been shown on single tracks and thin walls only, mostly use linear plant models that ignore the nonlinear process, need laborious plant identification (adaptive tuning exists), and neglect microstructure and complex part geometry such as rocket nozzles; this is a modelling and control design question | new leaves: 1
- S13 | https://arxiv.org/html/2404.11271v1 (milling with two coupled robots) | read in full: introduction and related work; experiment sections skimmed | authors say the main challenges are robot deformation, uneven stiffness over the workspace, complicated robot dynamics and chatter; higher static stiffness does not remove chatter; coupling two robots doubles stiffness and lets natural frequencies be shifted; design and control question | new leaves: 0 (sourced the robot-machining leaf)
- S14 | https://arxiv.org/html/2603.28231 (acoustic black hole damper for a hydrogen combustor) | read in full: introduction and conclusion; model sections skimmed | authors say hydrogen flames are shorter, push instabilities to higher frequencies up to about 2000 Hz and saturate later; active control has been hindered by the need for fast robust actuators; passive Helmholtz dampers work within about 5 percent of a target frequency and need careful tuning; a broadband graded damper cut pulsation about fourfold and stabilised one case in a laboratory rig; design question, with durability open | new leaves: 1
- Other leaves are my own, from background knowledge, with no search.

## Value leaves
### V: Gas-turbine and furnace burners that run on hydrogen or any fuel mix with no damaging pressure oscillations, by design from the first prototype
- topic: ENG.mechanical.computational-fluid-dynamics-for-design
- wants: turbine makers, utilities decarbonising power, industrial heat users
- state: stalled
- worth: speculative: hydrogen-ready gas turbines are a large part of firm low-carbon power; oscillations destroy hardware and are today found late in test rigs
- model: designed
- obstacles: Juniper and Sujith (S5) say prediction is hard and fixes are ad hoc and ruinously expensive; flame response to the flow changes with fuel (hydrogen). S14 (read in part) adds that hydrogen flames are shorter, shift instabilities to higher frequencies (gain up to about 2000 Hz in aeroengine burners) and saturate later, and that passive dampers work only within about 5 percent of a target frequency. Mostly a design and modelling question (flame, flow and sound interact), the flame chemistry is partly experiment.
- practice: full-scale rig tests, tuning of fuel injection and dampers by experts after the oscillation appears
- math: a stability certificate for the coupled flame, flow and acoustic system that holds for a whole family of flame responses (a robust stability margin computed from the geometry)
- mark: in source
- source: S5, S14

### V: Engines with fully free valve timing whose valve control is designed so the gain is certain across all loads, temperatures and wear
- topic: ENG.mechanical.vehicle-dynamics-and-powertrains
- wants: engine makers, makers of hybrid and hydrogen or e-fuel engines
- state: stalled
- worth: speculative: camless engines were promised double-digit fuel savings and are still not in mass production
- model: designed
- obstacles: commentators (S2) give cost, packaging, reliability at scale and improved conventional engines. The Wikipedia article (S9, read in full) names the force and stiffness of cams, which valve actuators are unlikely to match at very high speed; it also notes camless engines are in use in large marine engines, so the stall is for road cars. This is mostly an engineering and physics limit; my own reading that control design (fast soft-landing across wear) matters is not supported by a source.
- practice: calibration of each engine by experts; actuators with cam-like fallbacks
- math: a controller for fast hit-and-stop actuators with a proved bound on landing speed under wear and temperature drift
- mark: own
- source: S2

### V: Metal printers that watch each layer and correct it while building, so a part is good because the loop is proved to remove defects, not because it was inspected afterward
- topic: ENG.mechanical.metal-forming-and-casting
- wants: aerospace, medical-implant and energy part makers; printer makers
- state: works at toy scale
- worth: speculative: the 2024 workshop (S3) says qualification erases much of the benefit of printing; removing most of it would unlock series production of printed metal parts
- model: designed
- obstacles: process control is mostly open-loop (S3, S12). The review S12 (read in part) adds that controllers have been shown on single tracks and thin walls only, use linear models of a nonlinear process, and need laborious plant identification; adaptive tuning exists. Design and modelling question; sensing at layer rate is also an experimental limit. A first-round claim here that the heat model is too slow for a loop is not stated in S12.
- practice: build monitoring and after-the-fact scanning, per-part test coupons, repeat qualification after every change
- math: a feedback law with a guarantee that defects cannot accumulate across layers, built on a reduced heat model with a certified error
- mark: in source
- source: S3, S12

### V: Near-zero-friction surfaces (structural superlubricity) working in real machines at engineering size and in air
- topic: ENG.mechanical.tribology-and-wear
- wants: bearing, gear, seal and drivetrain makers; energy savers (friction is a large share of world energy use)
- state: works at toy scale
- worth: about 23 percent of primary energy goes into overcoming friction and wear, as cited in S10 (Holmberg and Erdemir 2017); superlubricity itself has been shown for micrometre-size graphite contacts only (my background knowledge)
- model: designed
- obstacles: contact between atomically flat crystals loses superlubricity when edges, steps, contaminants or lattice alignment appear; first-principles methods reach only hundreds of atoms (S4). S10 (read in full) adds that even carefully prepared steel surfaces behave chaotically, so tiny height variations change friction a great deal. Partly physics and experiment; the design question is which contact geometries keep the lattices mismatched under load and wear.
- practice: empirical coatings and lubricant additives found by trial
- math: none seen clearly; possibly a construction of surface patterns whose contact is provably incommensurate at every scale
- mark: own
- source: S4

### V: Machines made of one flexing piece (no hinges, bearings or lubricant) that are proved to last a stated number of cycles
- topic: ENG.mechanical.mechanism-and-machine-design
- wants: precision instrument, medical device and space-mechanism makers; robot makers
- state: works at toy scale
- worth: speculative: removing joints removes backlash, wear, assembly steps and lubricant, but compliant designs are used mostly for small flexures
- model: designed
- obstacles: S6 authors say design is harder than for rigid linkages, many local stress limits make optimisation nonlinear, fatigue life of flexure hinges is not fully analysed and fatigue is seldom in the optimisation. A design question with some missing fatigue data.
- practice: hand design with safe margins, prototype fatigue tests
- math: topology optimisation with a built-in fatigue constraint solved to a certified bound
- mark: in source
- source: S6

### V: Robots that cut metal as accurately and without vibration as rigid machine tools, so large parts can be machined by cheap arms
- topic: ENG.mechanical.machining-and-numerical-control
- wants: aerospace, shipbuilding, wind-energy and large-casting makers
- state: stalled
- worth: speculative: machine tools for very large parts cost many millions; arms cost a fraction but flex
- model: designed
- obstacles: S13 (read in part) lists four challenges: robot deformation, uneven stiffness over the workspace, complicated robot dynamics and chatter; higher static stiffness does not remove chatter; coupling two robots doubles stiffness and allows shifting natural frequencies as a chatter remedy. A design and control question.
- practice: arms used for light cutting and deburring; large parts on large machines; per-job tuning by experts
- math: a pose-dependent stability map computed with a proved guarantee, plus a toolpath planner that stays inside it
- mark: in source
- source: S13

### V: Complex shapes in the strongest sheet steels formed right the first time, because the forming model is quick enough to correct the process while it runs
- topic: ENG.mechanical.metal-forming-and-casting
- wants: automakers, appliance makers, aircraft skin makers
- state: works at toy scale
- worth: speculative: die tryout and re-machining take weeks and cost much per die; sheet-metal forming is a market above 480 billion US dollars (S11)
- model: fitted
- obstacles: S7 authors say anisotropy and thickness variation of high-strength steel make material models inaccurate, physics-based simulation is too slow for real-time use, and digital twins of forming remain research-stage. S11 (read in part) shows a reduced model with predictive control and online updating forming a small coupon to target shape on a robot, so a laboratory demonstration exists; unresolved: full three-dimensional sheets and real high-strength steels. Material model is fitted to tests, so partly experiment; speed is a design question.
- practice: iterative die re-machining, springback compensation in simulation, machine-learning surrogates
- math: reduced-order model of forming with a certified error bound, usable in a feedback loop
- mark: in source
- source: S7, S11

### V: Heat exchangers for boiling and condensing refrigerants whose size comes from a model with a stated uncertainty, not from a chosen fitted formula
- topic: ENG.mechanical.heating-ventilation-and-refrigeration
- wants: heat pump and refrigeration makers; building decarbonisation
- state: works at cost
- worth: speculative: S8 shows exchanger size, cost and carbon vary strongly with the formula chosen; over-sizing everywhere is a cost across millions of units
- model: fitted
- obstacles: formulas are fitted to limited test data and combining them is unclear (S8); physics and experiment mostly.
- practice: pick a favoured formula, then test prototypes and add margin
- math: bounds on heat transfer and pressure drop for two-phase flow in a given channel shape that hold for all admissible closure models
- mark: in source
- source: S8

### V: Robots that assemble flexible parts (wire harnesses, hoses, cables, seals) as reliably as rigid ones
- topic: ENG.mechanical.assembly-and-factory-layout
- wants: carmakers, aircraft and appliance makers (harness assembly is still largely manual)
- state: stalled
- worth: speculative: wire harnesses are a major part of vehicle assembly labour
- model: designed
- obstacles: no source read; my view: floppy parts have no fixed shape, so assembly sequences and grasps cannot be planned as for rigid parts; design and modelling question (what shape states exist and how to guarantee reaching the goal).
- practice: human hands, dedicated fixtures, product redesign to make parts rigid
- math: planning in the configuration space of deformable linear objects with a completeness guarantee
- mark: own
- source: prior

### V: Thin sound barriers and silencers that block low frequencies over a wide band, to the limit physics allows
- topic: ENG.mechanical.acoustics-and-vibration
- wants: transport, buildings, appliances, aircraft cabins
- state: works at toy scale
- worth: speculative: low-frequency noise needs thick, heavy walls today; acoustic metamaterials show narrow-band effects only
- model: designed
- obstacles: narrow bandwidth and loss; a general limit links thickness and bandwidth; design question of reaching that limit; no source read.
- practice: mass, absorbers and active cancelling
- math: construction of layered structures that reach the proved bandwidth-versus-thickness limit
- mark: own
- source: prior

### V: Contacts whose friction and wear come out the same every time, by design, rather than depending on micrometre-scale surface details
- topic: ENG.mechanical.tribology-and-wear
- wants: bearing, brake, seal and engine makers; test laboratories (variation up to 20 percent between laboratories, 13 percent within one, S10)
- state: stalled
- worth: about 23 percent of primary energy goes to friction and wear (S10, citing Holmberg and Erdemir); predictable friction is the base of any wear-life guarantee
- model: fitted
- obstacles: S10 authors (read in full) show a 1 micrometre bump on a 132 mm track can raise friction up to 300 percent, positive chaos measures, and unavoidable misalignment; they predict high-friction spots with 74 to 86 percent success from mid-scale height, curvature and oscillation, one bearing steel in the laboratory only. Modelling and measurement question.
- practice: tight surface finishing, repeated tests, safety factors
- math: a bound on how much friction can change for a given variation of surface height and tilt, or a surface family for which that bound is small
- mark: in source
- source: S10

### V: Passive dampers for combustors that cover a broad band of frequencies with no tuning, so fuel changes do not bring back oscillations
- topic: ENG.mechanical.acoustics-and-vibration
- wants: gas-turbine makers and operators running hydrogen blends
- state: works at toy scale
- worth: speculative: allows fuel-flexible turbines; S14 reports a laboratory damper reducing pulsations about fourfold and stabilising one condition
- model: designed
- obstacles: S14 (read in part) says Helmholtz dampers work within about 5 percent of a target frequency and need careful tuning, broadening costs effectiveness, active control needs fast robust actuators, and the metal, near-flame version is not yet built. Design question; durability is engineering.
- practice: tuned Helmholtz and quarter-wave resonators for the known frequency
- math: optimal graded damper geometry that reaches the proved limit of absorption against bandwidth and size
- mark: in source
- source: S14

### V: Skilled hand-forming trades (English wheel, hammering, spinning) replaced by robots that plan and adapt their own toolpaths to reach a target shape
- topic: ENG.mechanical.metal-forming-and-casting
- wants: makers of small runs of aircraft, car and architectural panels; restoration trades short of skilled labour
- state: works at toy scale
- worth: speculative: S11 says these processes are highly flexible but artisan-dependent and skilled labour is declining
- model: fitted
- obstacles: S11 (read in part) says it is unclear how to systematically generate toolpaths for a target when input and sheet state are coupled high-dimensional fields; finite-element is too slow online; their reduced-model controller works on coupons, not full 3D sheets. Modelling and control design question.
- practice: artisans adjusting force and path by sight and touch
- math: reduced models of forming with a bound on prediction error that can be used inside predictive control
- mark: in source
- source: S11

### V: Printer control that works on whole bulky parts (rocket nozzles, propellers) and not only on single tracks and thin walls
- topic: ENG.mechanical.metal-forming-and-casting
- wants: makers of large printed metal components
- state: works at toy scale
- worth: speculative: S12 names rocket nozzles and propellers as the real targets
- model: fitted
- obstacles: S12 (read in part) says closed-loop controllers have been demonstrated on single tracks and thin walls, use linear plant models of a nonlinear process, and ignore part geometry and microstructure; heat-flow models used in learned controllers leave out convection and radiation. Modelling and control design question. Overlaps the printer-feedback leaf above.
- practice: fixed parameters with extra margin; layer-by-layer tweaks by experts
- math: nonlinear control with guarantee that heat accumulation stays bounded across geometry changes
- mark: in source
- source: S12

## Impressions
Six pages were read in the second step (S9 to S14); the failure attributions from S1 to S8 are still search summaries, treat them as leads. The second step overturned one idea: the camless engine is stalled by cam-like force and speed limits and cost (S9), not by control design, and large marine camless engines already work. It also showed that the forming and printing controllers exist in the laboratory (S11, S12), so those leaves are about scale and geometry, not about a missing first demonstration. A recurring pattern is that the stalled item is stalled for a model reason: a fitted closure (flow, two-phase heat, material in forming) or a loop that cannot run in real time. Where a certified reduced model could sit in a feedback loop (printing, forming, machining) a mathematical result looks most decisive. Where the barrier is surface chemistry or actuator cost (superlubricity, camless valves) a result alone would not suffice.

## Not covered
Pages S1 to S8 not opened (MDPI, Annual Reviews, National Academies and others blocked or not retried; MDPI refused curl even after the network was widened). Of the pages read, none was a full-text read of every section except S9 and S10; others were read in part as stated. Second step used 3 further searches. Not searched: gearbox and vibration isolation, casting defects, factory layout, thermal management of electronics, two-phase heat transfer beyond the summaries.
