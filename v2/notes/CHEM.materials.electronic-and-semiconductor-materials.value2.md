# CHEM.materials.electronic-and-semiconductor-materials: Electronic and semiconductor materials (value pass)

## Before reading
This topic covers the solids and organic molecules that carry, convert or emit electric charge and light: silicon and compound semiconductors, transparent conductors, solar absorbers, superconductors, organic light-emitting diodes, magnets, memory and neuromorphic materials, and the contacts and interfaces between them. The design variables are the composition, crystal structure, dopant and defect content, layer stack and, for organic devices, the molecule. Computed screening of databases has become routine, but a long list of promised materials has not arrived in devices. Stalled or laboratory-only capabilities I thought of before reading: (1) a transparent conductor that conducts positive charge (p-type) as well as the n-type ones used in every solar cell and display; (2) a blue organic light-emitting diode that lasts as long as the green and red ones, the defect that still forces display makers into workarounds; (3) earth-abundant solar absorbers whose efficiency stays far below their limit (antimony selenide has sat near 10 percent for years); (4) superconductors above liquid nitrogen at normal pressure; (5) defect-tolerant semiconductors, predicted but rarely realised; (6) predicting how a dopant behaves in a wide-gap material (dopability), which blocks p-type oxides, n-type diamond and others; (7) growth recipes for multi-element films that do not separate into phases; (8) contacts and interfaces designed rather than tried; (9) room-temperature magnetoelectric and multiferroic materials; (10) memristor devices with repeatable switching. The held leaf V-022 (metasurface designs with a performance floor over fabrication errors) is the only one in this topic, so most of what follows is new. The owner's steer favours designed molecules and structures where an idea is missing, so I put the blue emitter and the defect-structure problems first.

## Sources
- S1 | https://arxiv.org/pdf/2402.19378 (Woods-Robinson, Morales-Masis, Hautier and Crovetto, "From design to device: challenges and opportunities in computational discovery of p-type transparent conductors", 2024 perspective) | read in full: no (read the abstract, the whole introduction, the synthesizability passage on multinary compounds, the whole recommendations list, and the concluding paragraph; skipped the stage-by-stage sections on thin films, interfaces and sustainability) | the authors say "a high-performance p-type transparent conductor does not yet exist" and that most computationally predicted candidates "do not have experimentally-achieved properties on par with n-type" ones; no predicted p-type material grown in the laboratory matches the n-type oxides; the intrinsic reason is "fundamental physical trade-offs of combining transparency, p-type doping, and high hole mobilities in wide band gap oxides"; "predictive low-cost descriptors of dopability have not yet been developed"; screening uses the energy above the convex hull as a stand-in for synthesizability, and "the ability to move from thermodynamic metrics to assessment of synthesizability ... is an important future frontier"; defect calculations differ in which corrections they use; multinary candidates tend to phase-separate (the predicted material ZrOS splits into oxide and sulfide phases and its thin film "stalled"); failed experiments "usually ... are not published". A mix of physics (trade-off) and design questions (dopability, growth, interfaces) | new leaves: 3
- S2 | https://arxiv.org/pdf/2402.04434 (Wang, Kavanagh, Scanlon and Walsh, "Upper efficiency limit of Sb2Se3 solar cells", Imperial College London, 2024; later published in Joule) | read in full: no (read the abstract, the whole introduction, and the discussion and conclusion paragraph near the end of the results; skipped the computational procedures) | antimony selenide solar cells "reached a plateau of ~10 percent" (record 10.57 percent) against a detailed-balance limit near 30 percent, with a voltage deficit above 0.7 volts; "the origin of the V_OC bottleneck remains under debate" and the community has argued over whether antisites or vacancies are the killer defects; defect identification "often difficult for experiments and relies heavily on theoretical results"; global optimisation of defect geometry matters for low-symmetry materials, "calling into question conclusions based on singular defect relaxations"; their calculation predicts an upper limit of about 25 percent under optimal equilibrium growth conditions and says oxygen passivation of selenium vacancies could help. Defect physics, partly design (growth conditions, passivation) | new leaves: 1
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10839906/fullTextXML ("The Blue Problem: OLED Stability and Degradation Mechanisms", Journal of Physical Chemistry Letters 2024 review, open access) | read in full: no (read the abstract, the whole introduction, the section on lifetime metrics, the emitter-by-emitter comparison and the closing summary passage; skipped degradation chapters and the reference list) | the authors say device lifetime "is limited by the stability of the blue pixel", that "the high photon energy required ... to achieve deep-blue emission is also their Achilles heel, as this is also the origin of their photochemical instability"; industry needs at least 5000 hours to a 5 percent luminance drop (LT95) at 1000 candela per square metre; blue devices are "still about an order of magnitude shorter than those for green devices"; examples: a deep-blue multi-resonance device with 29.5 percent efficiency but a 5 hour half-life; the most stable blue thermally activated delayed fluorescence device reached a 540 hour half-life (17.3 hours to LT95) at sky blue; lifetimes are reported under inconsistent definitions (LT50 to LT97); exciton and charge density must be reduced to suppress photochemical degradation. Chemistry and device design; the cause is stated in terms of molecular and device design, not physics outside the model | new leaves: 3
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9100479/fullTextXML (Monkman, "Why Do We Still Need a Stable Long Lifetime Deep Blue OLED Emitter?", ACS Applied Materials and Interfaces 2022 viewpoint, open access) | read in full: no (read the first two thirds, including the display-architecture discussion, the emitter classes, sensitised luminescence and the exciton-routing problems; skipped the closing section) | the author says iridium blue phosphors are "fundamentally unstable" because deep-blue excitation reaches a metal-centred state that decays without light; blue thermally activated delayed fluorescence emitters reach 100 percent internal efficiency but lifetimes "remain poor"; "As yet we simply do not understand TADF well enough as an emission mechanism to propose a viable solution"; the best triplet-harvesting rate in the solid state is about 10^6 per second; hyperfluorescence needs a very high-energy sensitiser and brings two exciton-routing problems (unwanted Dexter transfer of triplets, and direct charge recombination on the narrow-band emitter), both of which cause triplets to accumulate and degrade the device; a stable blue emitter would allow a single blue back plane with colour converters, simplifying panel making. A molecular design question (mechanism understanding) | new leaves: 2
- S5 | https://arxiv.org/pdf/2502.18281 (Gao, Marques and co-authors, "The Maximum Tc of Conventional Superconductors at Ambient Pressure", Nature Communications 2025) | read in full: no (read the abstract, the introduction, the analysis of phonon frequency and coupling, the discussion of the two candidate hydrides and the synthesizability paragraph, and the conclusion; skipped the supplementary materials and methods) | from electron-phonon calculations for about 20,000 metals they find a trade-off between the logarithmic average phonon frequency and the coupling strength, "suggesting that the optimal Eliashberg function that maximizes Tc is unphysical"; the ambient-pressure ceiling is about 100 to 120 kelvin (Li2AgH6 and Li2AuH6, predicted but unmade); "all compounds with high Tc appear to be thermodynamically unstable", on a Pareto front of Tc against distance from the convex hull; "achieving room-temperature conventional superconductivity at ambient pressure is extremely unlikely". This overturned a belief: I had assumed hydrides at ambient pressure might still reach near room temperature | new leaves: 1
- S6 | search summaries only: a web search on defect-tolerant photovoltaic absorbers, whose summaries cite high-throughput searches for defect-tolerant absorbers, a Cu2SiSe3 antisite study and an arXiv paper on trigonal selenium (2606.11403), and say the supercell approach fails for shallow or resonant defects, that Sb2Se3 studies disagree on the dominant defect, and that the best Sb2Se3 thin-film cell in one paper was 5.76 percent | read in full: no (search summary) | the summaries say defect calculations and experiments disagree on which defect matters | new leaves: 0 (supports the Sb2Se3 leaf)

## Value leaves
### V: A deep-blue organic light-emitting diode that lasts as long as a green one (5000 hours to a 5 percent fade at display brightness)
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: display makers (phones, televisions); lighting; organic-electronics researchers
- state: stalled
- worth: speculative: S4 says a stable blue emitter would allow a simpler "blue back plane" panel with colour converters, better yield and a wider colour range; no figure given
- model: fitted
- obstacles: S3: lifetime of blue devices is about ten times shorter than green; the high photon energy that makes the light blue is also what breaks the molecules; S4: iridium blue phosphors are fundamentally unstable and "we simply do not understand TADF well enough as an emission mechanism to propose a viable solution". The people in the field attribute this to molecular and device design (exciton management, emitter structure), not to outside physics. Kinetic models of degradation are fitted per device
- practice: stack engineering (wide recombination zone, mixed hosts), boron-based emitters with high bond energies (540 hour half-life at sky blue in S3), hyperfluorescence; phone-maker practice is to use a larger blue pixel and drive it gently
- math: a kinetic model with provable bound on how much energy per second the exciton and charge populations can deposit into high-lying states, and so a bound on device lifetime in terms of exciton density and bond dissociation energies, which would show whether any deep-blue emitter can meet the lifetime or only a lower exciton-density operating regime can; none seen
- mark: in source
- source: S3, S4

### V: A molecule-and-layer design for blue emission with a certificate that no accessible excited state or exciton collision can break any bond
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: emitter chemists and display makers
- state: works at toy scale
- worth: speculative: turns "reduce the exciton density" into a specification; weak as stated because the certificate cannot yet be computed for realistic stacks
- model: designed
- obstacles: S3 says reducing both charge and exciton concentrations "is paramount" and lists bond dissociation energy as the property of the most stable emitter; from my own knowledge, two triplet excitons of a 2.7 electron-volt emitter together carry about 5.4 electron-volts, more than most chemical bonds, so annihilation events are a plausible route to damage. That argument is mine, not in a page I read in full. Enumerating the accessible high-lying states and bond energies of an emitter is a design and computation question; excited-state methods are expensive and uncertain
- practice: ad hoc measurement of lifetime under varied brightness; photochemical stability tests of single molecules
- math: a theorem relating triplet energy, annihilation channels and bond energies to a lower bound on degradation rate; none seen
- mark: own
- source: S3

### V: A design rule for fast triplet harvesting (reverse intersystem crossing) in blue thermally activated delayed fluorescence emitters
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: emitter chemists; display makers
- state: stalled
- worth: speculative: S4 gives the best solid-state rate as about 10^6 per second, which causes efficiency to fall at high brightness and exposes the excited molecule to damage for longer
- model: designed
- obstacles: S4: the mechanism is not understood well enough to propose a solution; this is a quantum-chemistry design question (coupling of spin and molecular motion), not an outside-physics limit
- practice: trial-and-error molecular design; kinetic modelling of measured decays (S4)
- math: a bound on the reverse intersystem crossing rate in terms of singlet-triplet energy gap and spin-orbit and vibronic coupling for a molecular family, with the design that attains it; none seen
- mark: in source
- source: S4

### V: A sensitiser-emitter pair for deep-blue narrow-band emission with exciton routing designed so that triplets cannot leak to the emitter
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: display makers; emitter chemists
- state: works at toy scale
- worth: speculative: S4 says the colour standard for the widest gamut (x = 0.145, y = 0.046) is "very challenging" and that routing problems (unwanted Dexter transfer, direct charge recombination on the narrow-band emitter) cause accumulation of triplets and short lives
- model: designed
- obstacles: S4: both routing problems are open; Dexter transfer is reduced by low concentrations and bulky groups, but direct charge recombination on the emitter is harder to control. A designed-molecule and layer-design question
- practice: low-concentration co-doping, bulky shielding groups on narrow-band boron-nitrogen emitters; multi-resonance emitters with 14 nanometre line width (S4)
- math: none seen (a kinetic network with provable absence of a triplet trap)
- mark: in source
- source: S4

### V: A p-type transparent conductor with conductivity close to the n-type oxides used in solar cells and displays
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: solar-cell makers (hole contacts, tandem cells), transparent electronics
- state: stalled
- worth: speculative: S1 lists new cell architectures and transparent electronics as enabled; no figure given
- model: designed
- obstacles: S1: no predicted material grown in the laboratory performs on par; the authors blame "fundamental physical trade-offs" among transparency, p-type doping and hole mobility in wide-gap oxides (physics) together with synthesis, phase purity, dopability and interfaces (design and process questions). Some successes exist (Ba2BiTaO6 and TaIrGe with high mobility and transparency but only moderately p-type, S1)
- practice: serendipity and chemical principles (copper-based delafossites, copper iodide); high-throughput screening with energy above hull, band gap and hole effective mass as proxies
- math: a bound on the trade-off between transparency, hole density and mobility for oxides and non-oxides, showing which chemistries escape it; a design rule using forbidden optical transitions (a 2023 arXiv paper title I saw, not read)
- mark: in source
- source: S1

### V: A cheap and reliable criterion for whether a wide-gap semiconductor can be doped p-type or n-type, with defect calculations that agree between groups
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: materials discovery groups screening for transparent conductors, power electronics and photovoltaic absorbers
- state: stalled
- worth: speculative: S1 says dopability is "among the most expensive computations" and that "predictive low-cost descriptors of dopability have not yet been developed", which would "accelerate screening tremendously"
- model: fitted
- obstacles: S1: defect calculations use inconsistent corrections and conventions; the field lacks a cheap proxy. A computational-method design question with a mathematical side (error control for charged defects in periodic cells)
- practice: expensive supercell hybrid-functional defect calculations done after other filters
- math: provable finite-size error bounds for charged-defect formation energies; a descriptor with a stated error against full calculation; none seen
- mark: in source
- source: S1

### V: An earth-abundant thin-film solar absorber that reaches most of its efficiency limit, found by a defect-tolerance design rule
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: makers of low-cost, non-toxic solar cells; research groups on antimony selenide and related absorbers
- state: stalled
- worth: speculative: S2 gives about 10 percent achieved, 25 percent predicted possible, 30 percent detailed-balance limit
- model: fitted
- obstacles: S2: the voltage deficit above 0.7 volts has an origin that "remains under debate"; first-principles studies disagree on whether antisites or vacancies are the killers (S6, summary); defect geometries in low-symmetry crystals need global search for the true ground state, so published single-relaxation conclusions are doubtful. Finding the right defect structures is a design and computation question (a structure-prediction problem for defects, related to the crystal prediction unit); growth control is process work
- practice: post-selenisation, oxygen treatment, many deposition methods; best cells near 10 percent
- math: certified global minimum of defect structures in low-symmetry crystals (a structure-search problem with a certificate); a structural criterion that guarantees small capture cross-sections for all intrinsic defects; none seen
- mark: in source
- source: S2, S6

### V: A superconductor of the high-hydride type, above liquid nitrogen temperature, stable at normal pressure
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: makers of superconducting wire, magnets and quantum devices
- state: stalled
- worth: speculative: S5 says room-temperature is "extremely unlikely" but 100 to 120 kelvin is allowed by the physics for two predicted compounds, which would be a large jump over MgB2 at 39 kelvin
- model: designed
- obstacles: S5: every compound with high predicted Tc is thermodynamically unstable, and the Pareto front between Tc and stability is the obstacle; two hydrides (Li2AgH6, Li2AuH6) sit near the practical limit and have not been made at normal pressure. This is mostly physics (thermodynamics) and experiment; a design question remains if kinetic stabilisation (high-pressure synthesis then quench; thin-film epitaxy) can be shown to work. Overlaps the metastability-persistence leaf under crystal structure prediction
- practice: high-pressure synthesis in diamond anvil cells (S5 lists H3S, LaH10 and others as very high-Tc but needing "very high pressures"), conventional compounds at 18 to 39 kelvin (Nb3Sn, Nb3Ge, MgB2 in S5)
- math: a rigorous maximum Tc given physical constraints on the electron-phonon spectrum (the paper argues it empirically from 20,000 metals); a proof of the Tc-stability trade-off; none seen
- mark: in source
- source: S5

### V: Growth recipes for multi-element thin films that stay one phase, predicted from the phase diagram and growth kinetics
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: makers of multinary photovoltaic absorbers (kesterites) and predicted transparent conductors
- state: stalled
- worth: speculative: S1 says the predicted ZrOS "stalled" because it separates into oxide and sulfide phases and kesterite absorbers "tend to easily phase separate"
- model: fitted
- obstacles: S1: more elements raise the chance of phase separation and complex disorder; the stated energy-above-hull filter does not predict thin-film synthesizability. Overlaps held leaves V-578 (a synthesis recipe for any predicted material) and V-028 (which predicted materials can be made); this is the thin-film case with named failures. Design and kinetics question; mostly experiment
- practice: trial and error with deposition conditions, annealing and doping
- math: none seen
- mark: in source
- source: S1

### V: Contacts and interfaces designed for a new semiconductor, with contact resistance and band alignment predicted before fabrication
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: device makers using new absorbers or transparent conductors
- state: stalled
- worth: speculative: weak leaf; S1 names making good contact, tuning band alignment and growing defect-free interfaces as barriers that arise after the film exists
- model: fitted
- obstacles: S1: interface chemistry and defects at junctions are hard to predict; mostly experiment and process
- practice: trial and error with buffer layers and interlayers
- math: none seen
- mark: in source
- source: S1

## Impressions
Two strong designed-molecule leaves come from the blue problem. It is a case where the people in the field blame design (excitons and molecules), where a stalled industry programme exists, and where the missing item may be a model that bounds degradation from molecular and exciton properties, but I only have an energy argument of my own for what that bound might look like. The Sb2Se3 and dopability leaves are really one structure-search problem: finding the true lowest-energy defect structures with a certificate, which ties to the crystal-structure-prediction unit. The superconductor leaf is mostly physics: its source says high Tc and stability trade off, so a proof would clarify the limit and not deliver a material. The p-type conductor leaf is similar, with a physical trade-off named alongside the design obstacles. Several leaves rest on one source each and read only parts of it.

## Not covered
Silicon and III-V power devices (gallium nitride, silicon carbide, diamond, gallium oxide), two-dimensional semiconductors (a separate nano unit note exists), perovskite solar-cell stability, thermoelectrics, spintronics and magnetoelectric multiferroics, memristor and neuromorphic materials (I searched and found only device papers, no roadmap), quantum-device materials, photoresists and lithography materials, and organic semiconductors for transistors. I did not read the Chemical Science 2026 paper on exciton-density-dependent blue degradation or the 2019 arXiv degradation model (seen only as titles).
