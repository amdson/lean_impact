# PHYS.plasma: Plasma physics (value pass)

## Before reading
This subfield designs and runs hot ionised gases for four purposes. (1) Magnetic confinement fusion: doughnut-shaped machines (tokamaks) and twisted-coil machines (stellarators) that hold plasma at over 100 million degrees with magnetic fields; the money is clean electricity, a market of trillions of dollars if it ever works, plus the public spending on ITER (about 20 billion euros or more). (2) Inertial fusion: lasers or pulsed power crush a fuel capsule; the National Ignition Facility got gain above one in 2024, but a power plant needs a hundred-fold more gain and several shots per second. (3) Plasma accelerators: particle accelerators a thousand times shorter than today's, for colliders, cancer therapy and light sources. (4) Low-temperature plasmas: the cold plasmas used for chip etching and deposition (a chip equipment market of about 100 billion dollars a year), surface treatment, medicine, and space plasmas (forecasting solar storms that threaten satellites and grids). Stalled or laboratory-only capabilities I can think of, by topic. Magnetic confinement: stellarators whose coils are simple enough to build (NCSX was cancelled over coil cost); a tokamak that never suffers a sudden loss of confinement (disruption); runaway-electron beams that can be stopped; a plasma control law proven stable across the whole operating range; first-wall and divertor heat handling by design; burning-plasma operating scenarios found by computation rather than by experiment. Inertial: implosions that stay symmetric and stable at high gain; a repeatable, cheap target factory. Accelerators: staging of many plasma stages with the beam quality preserved; positron acceleration; a plasma that recovers fast enough for kilohertz to megahertz repetition. Low-temperature: etch reactors designed from first principles rather than recipe tuning; atomic-layer-precise etching. Space plasmas: global simulations that include the small-scale physics of magnetic reconnection.

## Sources
Network note: in the first step of this session only web search worked, so the first draft rested on search summaries. After the network was widened (arxiv.org and some others), a second step read six pages as PDF text (S1, S2, S3, S6, S7 and S9 were upgraded; the part read is stated on each line). Sources marked "no" are still search summaries only.
- S1 | https://arxiv.org/pdf/2507.12681 (Gil, Li, Stratton, Kaptanoglu, Stenson, augmented Lagrangian method for stellarator coils; version of August 2026) | read in full: partly (title, abstract, introduction, method setup and conclusion read in full; results sections skimmed); the PRL paper and arXiv 2302.10622 are search summaries only | coil design is an ill-posed inverse problem (one plasma shape fits infinitely many coil sets, most unbuildable); the landscape is highly nonconvex and results may be suboptimal; coil complexity and tolerances delayed Wendelstein 7-X and contributed to cancelling NCSX (one analysis puts 66 percent of its cost growth on coils); reactor-scale coil forces need steel between coils. Design questions. Second step: the authors say coil design is a constrained nonconvex problem normally turned into an unconstrained one with 10 to 15 weights that are "manually tuned" with no prior knowledge of good values, and that existing methods search vast parameter spaces "with no guarantee of arriving at a viable, let alone optimal, solution"; the reactor example Stellaris (Proxima Fusion) is expected to deform by about 15 millimetres under electromagnetic load; their own method sets weights automatically and runs on a laptop, so the search-effort part of the obstacle is now being removed | new leaves: 2 (plus 1 in second step)
- S2 | https://arxiv.org/pdf/2101.10138 (Boozer, plasma steering to avoid disruptions in ITER and tokamak power plants) | read in full: yes (the whole 3-page paper); the IAEA and FESAC slides are search summaries only | ITER needs at most 1 disruption per 100 pulses and 95 to 100 percent mitigation success; a 15 megaampere current takes at least 60 seconds to ramp down gently and emergency action has about 30 milliseconds; prediction has improved but predictors are not yet integrated with actuators; 2014 slides called near-100 percent avoidance an urgent need. Mix of control design and physics. Second step: Boozer states the limit is mostly the actuators and the time they need, not the prediction alone: shutting down a 15 megaampere ITER plasma takes at least 60 seconds, emergency action must start in about 30 milliseconds, and all ITER actuators except particle injection need seconds; best real-time prediction on DIII-D was about 95 percent reliable and falls sharply beyond milliseconds; "it is unclear how to use the actuators" to control the current profile; loss of control "is difficult to regain"; he argues that non-axisymmetric (stellarator-like) designs are "robust against disruptions and runaways" by construction | new leaves: 2 (plus 1 in second step)
- S3 | https://arxiv.org/pdf/2401.14167 (Vallhagen et al., runaway electrons in ITER with shattered pellet injection, simulations with the Dream code) | read in full: partly (abstract, introduction start and the full conclusion read; model sections skimmed); arXiv 2602.22177 is a search summary only | simulations find megaampere runaway currents in every tried 15 megaampere deuterium-tritium case; authors blame the mitigation design (pellet sizes, timing, staging) and incomplete models (ion transport after ablation neglected). Design plus physics. Second step, this overturns part of the first draft: a two-stage injection (pure hydrogen first, then hydrogen with neon) removes the runaway current completely in all non-activated discharges, even at 15 megaampere; only the deuterium-tritium case with activated sources fails, and there the authors find an "irreducible nuclear seed" that leaves a floor of about 4.5 megaamperes. That floor is a physics limit of the nuclear seeds (tritium decay, gamma rays), not a shortfall of the injection design; they call their modelling choices conservative and ask for experimental validation | new leaves: 1
- S4 | https://www.lle.rochester.edu/media/publications/lle_review/documents/v106/106_03Basic.pdf and the IOP review https://iopscience.iop.org/article/10.1088/1741-4326/ab1ecf, from search summary | read in full: no | lower fuel entropy gives better compression in one dimension but more Rayleigh-Taylor instability growth; stability judged by an empirical rule (6 alpha^1.1 / IFAR above 1); laser speckle imprint, two-plasmon decay electrons, symmetry and pulse shape all coupled. Mostly physics inside a design space | new leaves: 1
- S5 | https://www.osti.gov/biblio/3028327, https://www.nap.edu/read/18289/chapter/6, https://doi.org/10.1017/hpl.2023.80, from search summary | read in full: no | inertial energy needs driver efficiency, repetition rate to about 10 hertz, durable optics, and cheap targets made fast with tight tolerances and layer quality; the authors frame it as a milestone roadmap because schedule risk is high. Engineering design questions | new leaves: 1
- S6 | https://arxiv.org/pdf/2504.05558 (Lindstrom, Corde, D'Arcy, Gessner, Hogan, Gilljohann, Osterhoff, review of beam-driven plasma wakefield acceleration) | read in full: partly (summary, collider and light-source section with the requirements table, and the full conclusion read; the long theory sections skimmed); arXiv 2403.17855 and 1904.09205 are search summaries only | collider needs sub-micron emittance and percent energy spread preserved, high wall-plug efficiency, many stages, high repetition rate (plasma recovery time and gas motion may cap near 1 megahertz), final focus. Mixed physics and design. Second step: the review's Table II gives collider needs against best results: emittance 0.1 versus 2.8 millimetre-milliradian, charge 1 nanocoulomb versus 0.04, driver-to-beam efficiency 10 to 50 percent versus 0.4 percent, repetition rate about 10 kilohertz versus 10 hertz, 10 to 100 stages versus 1; individual numbers have been reached separately (29 gigaelectronvolts gain, 20 percent efficiency, 0.1 nanocoulomb) but never all at once; named roadmap priorities are emittance preservation with tight misalignment tolerances, instability suppression and ion motion, compact achromatic staging, high average beam power, and positron acceleration with both high quality and efficiency, which "may be circumvented" by gamma-gamma or hybrid colliders | new leaves: 2 (plus 1 in second step)
- S7 | https://arxiv.org/pdf/2307.00131 (Trieschmann, Vialetto, Gergs, review of machine learning for low-temperature plasma modelling) | read in full: partly (abstract, plasma physics and plasma-surface sections and the challenges and concluding sections read; the plasma chemistry and process control sections skimmed); https://www.nap.edu/catalog/5434 and the Sandia report are search summaries only | etch tools are designed and optimised empirically; predictive models usually need calibration and look predictive only in narrow ranges; diagnostics of radical density and gas temperature during processing remain difficult. Mostly physics and chemistry data plus design. Second step: the authors say plasma modelling faces two challenges, many coupled physical effects and dynamics across many orders of magnitude in length and time; plasma-surface interaction needs atomic-scale information but accuracy was long traded against speed; basic inputs such as secondary electron emission coefficients are "scarce"; machine-learned atomic potentials are only starting to be used for plasmas. Largely a data and multiscale-modelling gap, with a design side | new leaves: 1 (plus 1 in second step)
- S8 | https://arxiv.org/pdf/2012.06669 (kinetic modelling of magnetospheres) and https://arxiv.org/pdf/2209.03611, from search summary | read in full: no | kinetic scales are at least ten orders of magnitude below global scales; operating forecast tools are fluid models with a crude stand-in for reconnection; the ionospheric plasma source is not understood. Computational design plus physics | new leaves: 1
- S9 | https://arxiv.org/pdf/2508.20878 (Crilly, Moloney, Shi, Ferdinandi, multi-fidelity design of laser direct drive implosions) | read in full: partly (abstract, introduction and design-space method read; results skimmed) | design space is high-dimensional and strongly coupled (changing one parameter forces others); two-dimensional simulations that capture instability growth cost two orders of magnitude more than one-dimensional ones, and one-dimensional design is only an upper bound, so designs are found by searching with machine-learned surrogates; their eight-parameter design scales to high gain at 2 megajoules in simulation only. Design and computation, with instability physics inside | new leaves: 1

## Value leaves
### V: A twisted-coil fusion reactor (stellarator) whose magnet coils are simple, strong and buildable by design, with the plasma performance kept
- topic: PHYS.plasma.magnetic-confinement-fusion
- wants: fusion developers (Wendelstein 7-X successors, private stellarator companies); electricity buyers
- state: stalled (NCSX in the United States cancelled in 2008; Wendelstein 7-X delayed by coil complexity; reactor designs still unbuilt)
- worth: speculative: a stellarator has no disruptions and runs steadily, so a working design would open a fusion plant class worth part of a multi-trillion-dollar energy market; coil cost is the part that has killed projects
- model: designed (the plasma shape and coil currents are computed from the equations of magnetic equilibrium)
- obstacles: coil design from a target plasma is ill-posed and nonconvex (design question, S1); read in the second step: the weights that balance field accuracy against engineering limits are tuned by hand (10 to 15 of them) with no prior knowledge of good values, and a new automated-weight method (S1) now finds coil sets on a laptop that beat published ones for five stellarators, so the search-effort part of this obstacle is being removed; what remains is build tolerances (66 percent of the NCSX overrun, an analysis cited in S1), forces at reactor scale (S1: about 15 millimetres of expected deformation in one reactor design) and whether the plasma turbulence is as low as the optimiser predicts (physics)
- practice: two-stage optimisation (plasma shape first, then coils) by computer search and expert hand-tuning of weights; the automated-weight method is the first sign of this being replaced
- math: an existence-and-construction result, such as a certified family of plasma shapes admitting simple coils with a proved bound on field error per coil complexity, or a convex formulation of the coil problem
- mark: in source
- source: S1

### V: A tokamak that cannot suffer a sudden full loss of confinement, because the control law steers the plasma away from every unstable region in time
- topic: PHYS.plasma.magnetic-confinement-fusion
- wants: ITER and tokamak power plant operators; insurers and funders
- state: stalled (ITER's required rate of at most one disruption per hundred pulses has not been shown; prediction by machine learning is good but avoidance is not)
- worth: speculative: a power plant tokamak that melts or cracks its wall in one disruption cannot be operated; avoidance is a gate for a whole plant class, within a multi-trillion-dollar market
- model: fitted (disruption predictors are trained on past shots) with a designed control layer
- obstacles: read in full in the second step. Boozer (S2) says the first limit is actuators: a gentle shutdown of a 15 megaampere plasma takes at least 60 seconds, emergency action must begin in about 30 milliseconds, and all ITER actuators except particle injection take seconds; it is "unclear how to use the actuators" to hold the current profile, which drives disruptions; prediction is about 95 percent reliable at short times and worse at long ones; a burning plasma makes it harder. He treats this as largely a design problem of the machine and its actuators, and proposes that non-axisymmetric designs avoid it, so the leaf as worded (a control law alone) may be too optimistic
- practice: machine-learning alarms on existing tokamaks, then mitigation by injecting pellets; even one unmitigated disruption in ten thousand pulses could matter for ITER (S2)
- math: a verified stability margin for a reduced plasma model with actuator limits, so the control law has a proved safe operating region and a computable warning time
- mark: in source
- source: S2

### V: A mitigation system that provably stops runaway electron beams in a full-current deuterium-tritium burning plasma
- topic: PHYS.plasma.magnetic-confinement-fusion
- wants: ITER; any tokamak power plant
- state: stalled for deuterium-tritium plasmas (second step: simulations with a two-stage pellet scheme remove runaway current entirely in non-activated 15 megaampere discharges; only the deuterium-tritium case with activated sources fails, with a floor of about 4.5 megaamperes)
- worth: speculative: the best known single unsolved machine-protection problem for full-power tokamaks
- model: fitted (the physics models are approximate and have shown gaps) around a designed injection scheme
- obstacles: the first draft called this a pellet design question. After reading the 2024 paper (S3) that is overturned for the non-nuclear case, which two-stage injection solves in simulation; in the deuterium-tritium case the authors find an "irreducible nuclear seed" (tritium decay and gamma-ray scattering) that leaves about 4.5 megaamperes, and megaampere currents can grow from a single runaway electron in the avalanche regime (physics, not injection design); the results are called conservative and need experimental validation of the Dream code; plasma shifts after the thermal quench could eject injected material (model question)
- practice: simulation scans of two-stage injection; experiments only at lower current in smaller tokamaks
- math: a reduced model with a proved bound on the runaway seed and avalanche as a function of the injected material schedule, plus an optimal injection schedule found by optimal control; given S3, the decisive question is whether any schedule can remove a nuclear seed at all, or whether the design must change
- mark: in source
- source: S3

### V: A plan for operating a burning fusion plasma found entirely by computation, rather than through years of shots and expert tuning
- topic: PHYS.plasma.magnetic-confinement-fusion
- wants: fusion operators; ITER's schedule
- state: works at toy scale (reduced-model scenario design exists; the full-physics version is far too slow)
- worth: speculative: each ITER-class machine year costs on the order of a billion dollars; one saved experimental campaign is worth hundreds of millions
- model: fitted (turbulent transport models are fitted to experiments)
- obstacles: turbulent transport is not predicted from first principles (physics); a fast, accurate surrogate that is trustworthy outside the training range (design question); optimisation across control actuators at once
- practice: operators tune ramp-up and heating by hand over many shots; scenario simulators fitted per machine
- math: none seen in a clean form; perhaps error certificates for reduced transport models
- mark: own
- source: prior

### V: An implosion design that stays symmetric and stable at high gain, with the stability checked by design before any shot
- topic: PHYS.plasma.inertial-fusion-and-high-energy-density
- wants: inertial fusion energy developers; national laboratories
- state: works at toy scale (gain above one in 2024 at the National Ignition Facility; a power plant needs gain of about 50 to 100)
- worth: speculative: the only fusion route that has yet shown more energy out than laser energy in; a plant class worth part of the energy market
- model: fitted (radiation-hydrodynamics codes are calibrated against shots) around a designed target
- obstacles: reducing fuel entropy improves compression but raises Rayleigh-Taylor growth; stability is judged by an empirical rule (S4); laser speckle imprint and two-plasmon decay electrons seed or damage the target (S4, physics); symmetry and pulse shape are coupled (design)
- practice: many shots with hand adjustments of pulse shape and capsule design; codes retuned after surprises. Second step (S9, partly read): designs are now searched with machine-learned surrogates trained on many cheap one-dimensional and few expensive two-dimensional simulations, because two-dimensional runs that show instability cost about 100 times more; high gain at 2 megajoules was confirmed only in simulation
- math: a design-space description in which a proved stability margin is computed for a family of pulse shapes and capsules, or optimisation under uncertainty with a certified worst case
- mark: in source
- source: S4

### V: A target factory and launcher that supplies fusion fuel capsules at about 10 per second at a cost of cents to a dollar each
- topic: PHYS.plasma.inertial-fusion-and-high-energy-density
- wants: inertial fusion plant developers
- state: stalled (targets today are made slowly and cost thousands of dollars each; high-repetition laser rigs reach about 10 hertz at small energy)
- worth: speculative: about 1 billion capsules a year per plant, so cost per capsule is the key economic variable; a plant cannot pay more than about a dollar each
- model: designed (a manufacturing process with tolerances) but target performance is fitted
- obstacles: dimensional tolerance, fuel-layer quality, fabrication rate, tracking and injection into a hot chamber (S5, engineering design questions); no proof that a cheap-to-make target keeps enough gain (physics plus design)
- practice: hand-made targets; nanoscale additive manufacturing proposed (a Georgia Tech roadmap, S5)
- math: a tolerance theory linking allowed shape errors to gain loss, so manufacturing specs follow from a design rather than from trial shots
- mark: in source
- source: S5

### V: Chained plasma-wakefield stages that add energy without spoiling the beam, to build a collider or compact accelerator hundreds of times shorter than present ones
- topic: PHYS.plasma.plasma-accelerators-and-beams
- wants: particle physics laboratories; medical and light-source users
- state: works at toy scale (single stages with good energy gain; no multi-stage chain with preserved emittance at collider quality)
- worth: speculative: a linear collider costs on the order of 10 billion dollars; a hundred-fold shorter machine might cut that by a large factor
- model: designed (plasma density profiles, matching sections and beam optics are computed) with fitted instability parameters
- obstacles: read in the second step (S6). Best simultaneous result: emittance 2.8 millimetre-milliradian (collider needs about 0.1), 40 picocoulombs (needs about 1 nanocoulomb), driver-to-beam efficiency 0.4 percent (needs 10 to 50 percent), 10 hertz (needs about 10 kilohertz), 1 stage (needs 10 to 100); roadmap priorities are emittance preservation with tight misalignment tolerances, instability suppression and ion motion, compact achromatic staging, and high average beam power; the authors name no physics bar and say simulations indicate the numbers are achievable (design plus experiment)
- practice: single-stage experiments at DESY (FLASHForward) and SLAC (FACET-II), tuned by hand and with simulation
- math: matched-beam and transport theory giving conditions under which emittance growth stays bounded across any number of stages, plus a design rule for the matching sections
- mark: in source
- source: S6

### V: Plasma accelerator stages that recover quickly enough to fire at kilohertz to megahertz rates
- topic: PHYS.plasma.plasma-accelerators-and-beams
- wants: collider designers; free-electron laser operators; medical beam users
- state: stalled (today's repetition rates are far below collider needs; gas motion and plasma recovery time may cap near 1 megahertz)
- worth: speculative: collider luminosity is repetition rate times bunch charge; without the rate the compact size has no use
- model: designed
- obstacles: plasma recovery time and heat deposited per shot (physics); the plasma-source design to remove heat and refill (design; search summary of S6: Hooker and D'Arcy estimate a megahertz cap under assumptions); the S6 table shows 10 hertz achieved against about 10 kilohertz needed for a collider, a factor of a thousand
- practice: slow shots tuned by hand; gas jets and capillaries tested at hertz to kilohertz
- math: none seen; perhaps a design rule for heat flow and refill schedule
- mark: in source
- source: S6

### V: Global forecasts of solar storms and the Earth's magnetic environment that include the small-scale reconnection physics that sets them off
- topic: PHYS.plasma.space-and-astrophysical-plasmas
- wants: power grid operators, satellite operators, airlines; the space weather forecasting agencies
- state: works at toy scale (operational fluid-based models exist; fully kinetic global models do not)
- worth: a single severe geomagnetic storm could cost the United States on the order of tens to hundreds of billions of dollars (commonly cited estimates, not verified here); better lead time is worth a fraction of that
- model: fitted (the fluid models use resistivity or viscosity tuned to stand in for reconnection)
- obstacles: kinetic scales are at least ten orders of magnitude below global scales (S8, computational design question); no accepted account of ionospheric plasma sources (S8, physics); models not checked against expected system behaviour (S8)
- practice: magnetohydrodynamic models run at NOAA's Space Weather Prediction Center; validation scoring against past events
- math: a multi-scale coupling scheme with an error bound, for example adaptive kinetic-fluid coupling that adds kinetic terms only where needed (a proposal quoted in S8)
- mark: in source
- source: S8

### V: A chip-etch plasma reactor and recipe designed from a model that predicts the result without per-tool calibration
- topic: PHYS.plasma.low-temperature-plasmas-and-processing
- wants: chip makers and equipment makers
- state: stalled (the Sandia report defines predictive understanding as prediction without model calibration; practice is still empirical)
- worth: the chip equipment market is about 100 billion dollars a year; etch and deposition steps are the largest cost centre of each new node; cutting recipe development time by even a few percent is billions of dollars (order of magnitude, own estimate)
- model: fitted (reaction rates and surface chemistry fitted to experiments)
- obstacles: sparse reaction data and surface chemistry, including basic inputs like secondary electron emission coefficients that are "scarce" (S7, read in the second step; data and physics); atomic-scale information was long limited by an accuracy-versus-speed trade-off (S7); dynamics span many orders of magnitude in length and time (S7); diagnostics of radicals and gas temperature during processing are weak (search summary); models look predictive only in a narrow range (search summary); recipe space is large (design)
- practice: recipe tuning by trial and error by process engineers, with some Bayesian optimisation and neural-network surrogates
- math: a verified reduction of the reaction network with error bounds, so the model remains valid across the recipe space
- mark: in source
- source: S7

### V: A fusion power plant design in which disruptions and runaway electrons cannot arise by construction (a configuration with no induced plasma current, proved stable across its operating range)
- topic: PHYS.plasma.magnetic-confinement-fusion
- wants: fusion plant developers; funders weighing tokamak against stellarator
- state: works at toy scale (research stellarators; no power plant)
- worth: speculative: Boozer (S2) says each year of delay in carbon-free energy costs of order a trillion dollars and that a negative conclusion on tokamak practicality could come within five to fifteen years
- model: designed (configuration from the equations of magnetic equilibrium)
- obstacles: complexity of three-dimensional coils (S1, design); no plant-scale demonstration; confinement quality of optimised stellarators at reactor scale (physics)
- practice: none for power plants; the argument is by analogy and from existing stellarators (S2)
- math: a proved statement that a stated class of non-axisymmetric configurations has no mechanism for a current quench or runaway growth, with bounds on the pressure it can hold
- mark: in source
- source: S2

### V: A controlled shutdown of a burning tokamak plasma that stays within the voltage and speed limits of the machine's own actuators, with a proved safe path
- topic: PHYS.plasma.magnetic-confinement-fusion
- wants: ITER and power plant operators
- state: stalled (no demonstrated shutdown path for 15 megaamperes in the nuclear phase)
- worth: speculative: avoiding even rare unmitigated disruptions in ITER's planned 15 megaampere operation (S2)
- model: designed (circuit and plasma-current equations are exact in a reduced model) with fitted plasma transport
- obstacles: poloidal coil voltage limits; flux that takes seconds to remove; fusion power falling as the fourth power of current; centring of the plasma as pressure drops; risk of dropping from high to low confinement (S2, physics inside a design problem)
- practice: multi-machine analysis and simulation of controlled shutdown (reference in S2); no burning-plasma data
- math: reachability analysis: a proof that a control trajectory exists from the operating point to zero current inside actuator limits for a reduced model with uncertainty
- mark: in source
- source: S2

### V: Plasma-based acceleration of positrons with high beam quality and efficiency, enabling a plasma electron-positron collider
- topic: PHYS.plasma.plasma-accelerators-and-beams
- wants: particle physics laboratories planning a Higgs factory
- state: stalled (positron acceleration demonstrated but not with high quality and efficiency at once; S6 lists it as a roadmap priority and says it may be bypassed by gamma-gamma or hybrid colliders)
- worth: a linear collider costs on the order of 10 billion dollars (own estimate); without positrons a plasma electron-positron collider is not possible (S6)
- model: designed (plasma density profile and positron bunch shaping) with simulated wakes
- obstacles: plasma is made of electrons, so the wake treats positrons differently from electrons (physics, S6); quality and efficiency not shown together (S6)
- practice: experiments at SLAC with a positron bunch of broad energy spread (S6)
- math: design of a plasma-density profile or drive-bunch shape with a proved accelerating and focusing region for positrons with bounded emittance growth
- mark: in source
- source: S6

### V: A multiscale plasma-surface model that predicts etch and deposition outcomes from atomic interaction data, with certified error
- topic: PHYS.plasma.low-temperature-plasmas-and-processing
- wants: chip makers; plasma-processing equipment makers; plasma-catalysis developers
- state: works at toy scale (machine-learned atomic potentials used in a few studies; feature-scale surrogates proposed)
- worth: speculative: would replace much of the recipe tuning cost named in the etch leaf above
- model: fitted (data-driven potentials and surrogates) over exact atomic dynamics
- obstacles: atomic scales differ by orders of magnitude from plasma scales and multiscale coupling loses information (S7); scarce secondary electron emission data (S7); only a few machine-learned potential works for plasma so far (S7); authors blame data and method adaptation, not fundamental physics
- practice: separate atomistic studies and reactor-scale models; empirical recipe tuning
- math: an error-controlled coupling of atomistic surrogates to reactor-scale models, with proved propagation of surrogate error
- mark: in source
- source: S7

## Impressions
Second-step changes: the runaway-electron leaf was overturned in part (a two-stage injection scheme removes runaway current in simulation except where nuclear seeds are present); the disruption leaf was widened because the author puts the limit on actuator speed; the stellarator coil search leaf is partly being solved by automated weight setting. Four of the strongest leaves cluster around the same shape: a design space too large for experiment (stellarator coils, disruption-free operating regions, runaway-electron mitigation schedules, target tolerances), where the field names design as the blocker and the current method is search plus hand tuning. The molecular self-assembly pattern (a model the machine must obey, with an exact guarantee) fits the plasma control leaves best: if the plasma behaves as the reduced model says, a proved safe operating region carries over. The weak point is that fusion models are often fitted, not designed, and the physics of turbulence is outside any exact model, so I marked them accordingly. Stellarator coil design looks the most promising for a mathematical result because the equations (magnetic fields from currents) are exact and the question is existence and construction. Wakefield staging also has a clean beam-transport core. Space plasma and etch leaves are weaker for this project because of fitted models. A surprise was the weight on integration (predictors with actuators) rather than prediction itself.

## Not covered
In the second step six pages were read at least in part (S1, S2, S3, S6, S7, S9; only S2 in full, the others by the sections named on each line). S4, S5 (inertial fusion) and S8 (space plasma) are still search summaries only, so the inertial fusion leaves and the space weather leaf are the least checked. Eight searches were run in the first step and one more in the second, all aimed at what has not worked or roadmaps; none was a grand-challenge list. Not covered: plasma-based quantum and nuclear thruster plasmas, plasma medicine, plasma-wall interaction and divertor design as its own topic, plasma-based waste treatment, pulsed-power (Z-pinch) approaches, and magnetised target fusion. The cost figures are from memory except where a source is named; no spending figure here was verified.
