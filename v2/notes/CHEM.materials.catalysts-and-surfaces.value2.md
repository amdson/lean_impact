# CHEM.materials.catalysts-and-surfaces: Catalysts and surfaces (value pass)

## Before reading
A catalyst is a material (a metal surface, an alloy nanoparticle, a lone metal atom held on a support, an oxide, a framework) on which reacting molecules stick, rearrange and leave faster than they would alone. Catalysis underlies most of the chemical industry, fuel cells, electrolysers, and pollution control. What is designed is the site (which atoms, in which neighbourhood), the support, the operating conditions, and, in a newer idea, a time programme applied to the catalyst itself. The field's organising model is the Sabatier principle: reactants must bind neither too weakly nor too strongly, which gives a "volcano" of rate against binding energy, together with linear "scaling relations" that tie the binding energies of related molecules together so that one cannot be tuned alone. Stalled or laboratory-only capabilities I thought of before reading: (1) catalysts whose rate beats the volcano peak because their binding energies are driven up and down in time (resonant or programmable catalysis); (2) driving a reaction past its equilibrium conversion with a catalytic ratchet; (3) sites that break scaling relations on purpose; (4) catalysts with exactly one kind of site, so that models are exact; (5) predicting the working surface structure under reaction conditions (surfaces rebuild when the reaction starts); (6) simulation of electrified interfaces that agrees across methods; (7) measuring surface state at the speed of the oscillation; (8) catalysts built from a computed specification and actually reproduced; (9) alloys with many random elements whose site population can be predicted; (10) catalyst lifetime predicted from design. Held leaves that touch this: V-584 (stable framework materials), V-577 (battery interfaces); none cover catalysis proper. The owner's steer for this sweep favours designed, programmed chemistry where the missing thing is an idea, so the first three leaves are where I expect the strongest candidates.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12973269/fullTextXML (Monai, Albrecht, Dauenhauer, Askes and about thirty co-authors, "Grand Challenges and Opportunities in Stimulated Dynamic and Resonant Catalysis", ACS Catalysis 2026, open access) | read in full: no (read the abstract, the whole introduction, the modelling outlook section 2.4, the whole charge-modulation challenges and outlook section 3.4, the opening of the light section 4, the strain outlook, and the conclusion and outlook section 9; skipped the temperature section, the detail of the modelling sections and the characterisation section) | what the authors say stops it: theory predicts order-of-magnitude rate gains but "experimental evidence of this resonance remains scarce"; the grand challenge is "the ability to exert significant changes in a catalyst's electronics in a fast and repeatable manner"; charge-based work lacks tools that measure surface charge on microsecond time scales (best present techniques reach milliseconds), and cannot yet separate dynamic effects from heating and mass-transport artefacts; strain work needs at least 0.5 percent strain at kilohertz to megahertz and nobody knows which materials survive that dynamically; models assume instantaneous switching, linear Brønsted-Evans-Polanyi barrier relations that "may fail" for strain and field, and a simple ratchet model of unproven validity for multistep reactions; effective ratchets need binding-energy swings of at least 0.2 electron-volts, ideally about 1. A mix of materials and measurement problems (experiment) and unfinished theory (design). This overturned a belief: I had thought resonant enhancement was already shown in the laboratory | new leaves: 4
- S2 | https://arxiv.org/pdf/2602.21533v1 (Back, Fung, Hu and co-authors, "Reasoning-Driven Design of Single Atom Catalysts", the MAESTRO multi-agent framework, 2026) | read in full: no (read the abstract, the whole introduction, the scaling-relation results discussion, the limitations and future directions section and the conclusions; skipped methods and supplementary material) | the language-model agents found oxygen-reduction single-atom catalysts that fall below the overpotential floor set by scaling relations; the authors state that without learning from design history, breaking the relations "occurs only sporadically by chance" (fewer than once per 100 steps) against more than three times with history; they say designed local environments "may pose challenges for experimental synthesis" because reproducing an identical atomic environment "remains difficult in practice". Computed with a machine-learned potential (fitted); not experimentally tested | new leaves: 1
- S3 | https://arxiv.org/html/2609.19837v2 (Chen, Liu, Pei, "Machine Learning for High-Entropy Catalysts: Methods and Applications", review, 2026) | read in full: no (read the abstract, the whole introduction, section 2 on advantages and challenges, and the whole conclusions and outlook; skipped the application sections 3 and 4) | the authors say the obstacles are the vast composition space, large supercells (up to millions of atoms for chemical ordering), the heterogeneity of sites ("even geometrically equivalent adsorption sites may possess substantially different local environments"), and data: the largest quantum-calculation datasets have fewer than a billion configurations and the high-entropy alloy sets are orders of magnitude smaller, and one catalyst may need 355,000 calculations. Cost and data, not a missing idea; the authors propose closed-loop laboratories and uncertainty estimates | new leaves: 1
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9990067/fullTextXML (Perspective "Challenges and Opportunities in Engineering the Electronic Structure of Single-Atom Catalysts", ACS Catalysis 2023, open access) | read in full: no (read the abstract, the whole introduction and the conclusions and outlook, and passages on characterisation of amorphous supports and single-atom alloys) | the authors say tuning methods "have often been proposed to explain observed behavior rather than applied as design strategies"; "attaining complete control over the electronic structure ... remains nontrivial"; interpretations rest on simulations assuming regular site structures and ignoring dynamics, and on ex situ data that "may not reflect" working catalysts; amorphous carbon supports with nitrogen dopants are hard to characterise because the heteroatoms scatter alike; they call for supports "with well-defined coordination site architectures". Mostly synthesis and characterisation (experiment) plus a missing design framework | new leaves: 2
- S5 | https://arxiv.org/pdf/2607.07933 (Doblhoff-Dier, Cicero and co-authors, "Atomistic Modeling for Electrochemical Reactions: From the State of the Art to a Strategic Roadmap", position paper of the EU-CONCERT network, July 2026) | read in full: no (read the abstract, the challenges section, passages on machine-learned dynamics, and the conclusion; skipped the appendix and method surveys) | four challenges: predicting the operando interface, accounting for applied potential and field, the dynamic electrolyte, and separating time and length scales; the network deliberately works on "atomically well-defined systems" so that "the grand challenge of determining the operando interface structure can be postponed"; constant-potential density-functional treatment is named a main challenge; benchmarks across methods are "urgently needed". Method and benchmark problems | new leaves: 2
- S6 | search summaries only: a web search on why computed catalysts rarely reach practice, whose summaries cite the Chemical Society Reviews article "Towards operando computational modeling in heterogeneous catalysis" (2018) and a 2024 Journal of Physical Chemistry C article "Computational Design of Catalysts with Experimental Validation: Recent Successes, Effective Strategies, and Pitfalls" | read in full: no (search summary) | the summaries say active surfaces can change substantially between vacuum and working conditions and the rebuilding can be too slow for ab initio molecular dynamics; "inaccurate modeling of surface reconstructions" is a common pitfall; methods that could handle it are "usually too computationally expensive for screening"; mean-field microkinetic models can break down at high coverage on inhomogeneous surfaces | new leaves: 1 (marked from summary only)

## Value leaves
### V: A catalyst whose average rate exceeds the Sabatier maximum because its binding energies are driven up and down in time at the speed of the reaction
- topic: CHEM.materials.catalysts-and-surfaces
- wants: chemical and fuel makers; researchers on programmable catalysis (Center for Programmable Energy Catalysis and others)
- state: works at toy scale
- worth: speculative: S1 says models predict "orders of magnitude" higher turnover and steerable selectivity; it would remove the volcano ceiling that has shaped catalyst design for a century
- model: designed
- obstacles: S1: experimental evidence of resonance "remains scarce"; charge, strain and light stimuli cannot yet change a catalyst's electronics fast, repeatedly and by enough (0.2 to 1 electron-volt); measurement is too slow to see what happens; theory assumes instantaneous switching and linear barrier relations that may fail. The choice of waveform (shape, frequency, amplitude) for a given reaction network is a design question that nobody has solved in general; the materials and the speed are experiment
- practice: pulsed electrolysis and temperature or pressure cycling help in cases (older and different from stimulating the surface itself); microkinetic simulations; a few demonstrations with piezoelectric supports, catalytic condensers and light
- math: optimal periodic control of a reaction network whose binding energies can be swung by a bounded amount: the best achievable average rate and the waveform that attains it, with a proof that it exceeds the static volcano maximum under stated switching limits; none seen in print as a general theorem
- mark: in source
- source: S1

### V: A catalytic ratchet that drives a reaction past its equilibrium conversion, with the energy input accounted for
- topic: CHEM.materials.catalysts-and-surfaces
- wants: producers of ammonia, fuels and chemicals that are limited by equilibrium at moderate temperature
- state: works at toy scale
- worth: speculative: S1 notes microkinetic models of stimulated ruthenium catalysts predict ammonia yield beyond the static equilibrium limit; if real, moderate pressures would work for reactions that now need extreme ones
- model: designed
- obstacles: S1: validity of the elementary ratchet model for multistep reactions is unproven; energy delivery and artefacts such as local heating cannot yet be separated from true ratcheting; no experiment of a clean ratchet past equilibrium is reported in what I read. Whether a given network and stimulus can pump a reaction uphill, and by how much per unit of energy input, is a design and theory question
- practice: pressure and recycle in the Haber-Bosch process; electrochemical or plasma routes that push reactions by other means
- math: stochastic-thermodynamic bounds for a driven reaction network: the maximum conversion and the minimum work per molecule for a stated stimulus; none seen for surface networks
- mark: in source
- source: S1

### V: A procedure that designs a catalytic site to break the scaling relations between reaction intermediates on purpose
- topic: CHEM.materials.catalysts-and-surfaces
- wants: designers of electrocatalysts for oxygen reduction, water splitting, carbon dioxide reduction and ammonia
- state: works at toy scale
- worth: speculative: scaling relations set a floor on the overpotential (energy lost) for a whole family of reactions; S2 shows computed sites below the floor
- model: fitted
- obstacles: S2: breaking the relations happens "only sporadically by chance" in unguided search; the agent that learned from history found it three times per 100 steps but gave no rule; the sites were not tested in a laboratory and "may pose challenges for experimental synthesis". The missing item is a design rule, which sources describe only as examples (dual-site pathways, strain, fields). The computed energies come from a fitted potential
- practice: trial and error with strain, ligands, and dual-atom sites; machine-learning screening, which stays near the established relations
- math: a characterisation, for a class of surface models, of which site geometries decouple the binding energies of two intermediates (the slope of a scaling relation is set by how many bonds each intermediate makes; a theorem saying which topologies escape it would be the object); none seen
- mark: in source
- source: S2, S1

### V: Catalysts with exactly one kind of active site, by construction, so that a computed model of the site is the whole catalyst
- topic: CHEM.materials.catalysts-and-surfaces
- wants: catalyst makers; computational catalysis groups; anyone who must know which site does the work
- state: works at toy scale
- worth: speculative: S4 says single-atom catalysts promise "atomically precise design" but interpretation rests on assumed regular sites; real supports are inhomogeneous
- model: designed
- obstacles: S4: amorphous carbon supports with nitrogen dopants give a distribution of environments and are hard to characterise; "supports with well-defined coordination site architectures" are named as the priority; S2: designed environments are hard to reproduce. Making a support in which every anchoring site is related by symmetry (a single site type) is a design question; whether the atoms stay put at working temperature is an experiment
- practice: crystalline supports (oxides, zeolites, metal-organic frameworks) with one or few site types; spectroscopic averages (X-ray absorption) that cannot show a distribution
- math: periodic supports with a single symmetry orbit of anchoring sites and a chosen coordination shell, enumerated by space group; a stability criterion against aggregation (S4 reviews single-atom aggregation)
- mark: own
- source: S4, S2

### V: Predicting the surface structure a catalyst actually has while it is working, from composition and conditions alone
- topic: CHEM.materials.catalysts-and-surfaces
- wants: catalyst designers; electrochemists
- state: stalled
- worth: speculative: every computed activity assumes a surface; if the surface rebuilds under reaction the computation answers a different question
- model: fitted
- obstacles: S5: determining the operando interface is called a "grand challenge" and the network chooses to postpone it by studying atomically well-defined systems; S6 (search summary): rebuilding "can be too slow" for ab initio molecular dynamics and surface phase diagrams neglect kinetics; S4: simulations rely on ex situ structures. A partly design question (coarse-grained surface models with known error) and partly physics (slow rare events)
- practice: surface phase diagrams from thermodynamics; operando spectroscopy of selected systems; trial and error
- math: coarse-grained lattice models of reconstruction with proved error against the quantum model; rare-event sampling with certified rates; none seen
- mark: in source
- source: S5, S6, S4

### V: Simulation of an electrified solid-liquid interface whose answers agree across independent methods on stated benchmarks
- topic: CHEM.materials.catalysts-and-surfaces
- wants: electrolyser and fuel-cell catalyst developers
- state: stalled
- worth: speculative: the computed activity of electrocatalysts depends on how potential, field and solvent are treated, and methods disagree
- model: fitted
- obstacles: S5: effects of applied potential, the dynamic electrolyte, and coupling of scales are open; "benchmark tests ... are urgently needed"; constant-potential density-functional theory is "a main challenge". Part method design, part missing benchmark and coordination; the paper is a roadmap for a funded network, so it is partly coordination rather than a missing idea
- practice: computational hydrogen electrode with fixed charge, explicit-solvent molecular dynamics for small systems
- math: error bounds for implicit-solvent and constant-potential schemes against an explicit reference; none seen
- mark: in source
- source: S5

### V: A measurement scheme that recovers the rate constants of a surface reaction from the response of the working catalyst to a periodic stimulus, at microsecond resolution
- topic: CHEM.materials.catalysts-and-surfaces
- wants: researchers on dynamic catalysis; operando spectroscopists
- state: works at toy scale
- worth: speculative: S1 says the field needs "stimulando" characterisation to see transient states, and that today's tools show only time-averaged behaviour
- model: designed
- obstacles: S1: Kelvin probes and spectroscopic tools resolve at best milliseconds while the transients are microseconds or faster; heating and mass-transport artefacts cannot be separated from true dynamic effects; benchmark reactions are proposed (carbon monoxide methanation, alkyne hydrogenation, carbon monoxide oxidation). The instrument speed is physics and engineering; deciding what to modulate and which responses to record so the rate constants are uniquely determined is a measurement-design question
- practice: modulation-excitation spectroscopy with phase-sensitive detection (established for slow modulation); time-resolved infrared and X-ray absorption in some systems
- math: identifiability of a reaction network's rate constants from its periodic steady-state response at several frequencies, with a proof of which harmonics determine them; none seen
- mark: in source
- source: S1

### V: Predicting the average activity and site population of a random multi-metal alloy surface from a limited number of calculations, with an error bound
- topic: CHEM.materials.catalysts-and-surfaces
- wants: designers of high-entropy alloy catalysts
- state: works at cost
- worth: speculative: weak; the sources name data and compute as the limit
- model: fitted
- obstacles: S3: site heterogeneity, short-range order needs up to millions of atoms, and "one catalyst may need 355,000" calculations; the field's own answer is more data, foundation potentials and uncertainty estimates. This is mostly cost and data, with a small design part (what to sample)
- practice: special quasirandom structures, machine-learned potentials with Monte Carlo, adsorption-energy regression
- math: concentration bounds on the activity of a random surface in terms of a finite sample of local environments; none seen
- mark: in source
- source: S3

### V: A rate model for crowded, non-uniform catalyst surfaces that is provably close to exact lattice kinetics, replacing mean-field microkinetics
- topic: CHEM.materials.catalysts-and-surfaces
- wants: catalyst modellers who use microkinetic models to rank candidates
- state: works at cost
- worth: speculative: ranking of candidates depends on a model that is known to fail at high coverage
- model: fitted
- obstacles: S6 (search summary only): mean-field models "can break down" at high coverage on inhomogeneous surfaces; kinetic Monte Carlo is exact for lattice models but costly; I did not open the source. A design and mathematics question
- practice: kinetic Monte Carlo for chosen systems; mean-field models for screening
- math: cluster-closure or moment-closure approximations with proved error against the lattice master equation, valid for a stated coverage range
- mark: own
- source: S6

### V: Catalyst lifetime (sintering, leaching, poisoning) predicted from the design before years of operation
- topic: CHEM.materials.catalysts-and-surfaces
- wants: catalyst makers; operators of electrolysers and fuel cells
- state: stalled
- worth: speculative: S3 and S1 both list stability as the trade-off that kills many promising catalysts; weak as a mathematical target because the obstacle is mostly slow physics and experiment
- model: fitted
- obstacles: slow degradation processes are rare events and testing takes months or years; S3 notes sluggish diffusion as an argument for stability but gives no predictive rule. Mainly physics and experiment; a small design question in which accelerated tests can be proved to extrapolate
- practice: accelerated stress tests (on and off cycling, high temperature); long runs
- math: rigorous extrapolation from accelerated to real conditions for a stated degradation model; none seen
- mark: own
- source: S3, S4

## Impressions
This unit has one clearly strong cluster, in the owner's preferred territory: dynamic, programmable catalysis (the first, second and seventh leaves). It is a capability that does not exist yet, in a system that follows a stated model (microkinetic equations with a time-varying binding energy), where the authors of the field's roadmap themselves say theory is unfinished (instantaneous switching, linear barrier relations, ratchet validity). The mathematical objects look like optimal periodic control and thermodynamic bounds on a driven reaction network, and I saw none in print. Against that, the hardest present obstacle is materials and measurement (fast, large, repeatable swings; microsecond sensing), so the maths would not by itself deliver the capability. A caution: the leaf on scaling relations came from a language-model search paper that had only computed results, and the practice side is already heavy in screening. The weaker leaves (random alloys, lifetime, electrochemical benchmarks) rest on cost, data or coordination, and I flagged each.

## Not covered
Homogeneous (molecular) catalysis and enzymes, asymmetric catalysis and enantioselectivity prediction, photocatalysis beyond what S1 says, zeolite catalysts, catalytic converters and industrial process catalysts, and plasma or electrochemical routes to ammonia as such. I did not read the temperature and strain modelling sections of S1 in detail, and I did not open the 2018 and 2024 reviews behind S6.
