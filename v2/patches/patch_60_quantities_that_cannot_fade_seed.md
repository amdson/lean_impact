# Patch 60 (seeded wide): a physical quantity that carries information and cannot fade, carried into synthesis, analysis and materials

Written 28 November 2026 by patch worker N (Opus), in the form of patch 5.

**Seed:** some quantities change only by whole steps, or not at all, under the conditions of use: a topological charge (the Burgers vector of a dislocation, the angle deficit of a cone, a winding number), a handedness, a linking number, a covalent sequence, an isotope count. Such a quantity is a bit or an integer that does not drift, decay or blur, and it often fixes something larger by a conservation law (a dislocation fixes the twist of the layers around it; the integral of curvature fixes the defect content of a sheet; a winding number fixes the charge pumped per cycle). Patch 47 used liquid-crystal defects and fluxons, and patch 41 used knots; both are left out here. The question asked of each value: where does a capability fail because a quantity drifts, relaxes or is lost, and could it be tied to one that cannot?

**Values read in full (nine, from six topics):** magic-angle twisted devices made on demand with uniform twist (V-620); several 2D materials stacked in a planned order with designed twist; a membrane pump that builds a real chemical gradient (V-603); many motors in one material rotating together, with one handedness in gram amounts; an instrument reading the enantiomer ratio of a slurry in real time; a recycling-plant controller that reads a mixed bale (V-1361); a small library of building blocks so any mixed bale can be rebuilt (V-1356); a catalytic ratchet past equilibrium; and (re-read from patch 57) sequence-defined chains. **Not read:** any paper beyond search summaries; the arXiv preprint 2403.01704 and the pumping-quantisation paper 0906.3032 were found but not opened.

**Method:** three web searches, summaries only. Nothing is verified by one search. Worth statements are guesses. Statements marked "from memory" are mine.

## Candidates, in my order

### N-10. A twist that cannot relax: moiré stacks whose interlayer twist is fixed by a topological quantity (a screw dislocation over a cone of designed angle deficit), so the twist angle is set by integrated curvature and not by local shape

- **Where it came from:** V-620. The source says twisted devices are made by hand, only about 38 percent have micrometre-scale uniform regions even with the best protocol, and accurate, stable control of twist is "difficult"; the leaf's author calls the obstacles process and relaxation, and asks for designs tolerant of angle spread. The seed suggests the other route: tie the twist to something that cannot change. The search found that this route half exists: Jin's group (Science 2020) grew "supertwisted" spirals of tungsten disulfide and diselenide over nanoparticles; a screw dislocation drives spiral growth, and the mismatch between flat layers and the curved base twists each layer against the next by a set angle; a 2024 preprint (Tong and coauthors, arXiv 2403.01704) tunes the angle and reports variations of about 0.5 degrees, which it attributes to uneven strain.
- **Capability:** twisted stacks (magic-angle bilayers, moiré heterostructures) grown, not assembled, with every pair of layers at the designed angle and uniform over device areas, so moiré physics becomes a wafer process.
- **Model:** designed geometry: the substrate shape (a cone or bump with a chosen angle deficit, made by lithography), the dislocation's Burgers vector (a lattice vector: an integer), and continuum elasticity of the layers (measured constants).
- **Failure:** inside the model. On a smooth bump, the twist depends on the local shape the layer sits on, so shape errors and uneven strain spread the angle (0.5 degrees in the 2024 report, while the magic angle in graphene needs about 1.1 degrees held to within about 0.1, from memory).
- **Target:** (a) a substrate geometry for which the interlayer twist of a dislocation-driven spiral depends only on topological data: the integer Burgers vector and the total angle deficit of the cone (which by the Gauss-Bonnet theorem equals the integral of curvature, insensitive to how that curvature is distributed), with a bound on the twist error from local shape errors of stated size; (b) the family of reachable twist angles (a lattice of values set by the integers available), and whether the magic angle of a chosen material pair is reachable within tolerance; (c) a bound on twist relaxation (the layers reconstructing into domains), which cannot remove the twist without moving the dislocation off the cone.
- **Search result:** spirals with geometry-set twist exist (2020) and are tunable with about 0.5 degree spread (2024); I found no design that makes the twist depend only on topological quantities, and no magic-angle spirals.
- **Worth:** speculative. If it works it replaces hand stacking; moiré materials are a research field, not an industry, so the worth is a guess.
- **Weak point:** the growth chemistry (nucleating exactly one dislocation per cone, layer-by-layer growth of graphene rather than of the dichalcogenides used so far) is laboratory work, which the owner marks down; spirals are stacks of many layers, while magic-angle devices are often two layers.
- **Kin:** V-620, the stacking value of the same note, RP-324 (defect charge fixed by topology), L-228 (valence from topology), L-196.

### N-11. A membrane pump with integer stoichiometry: a light- or fuel-driven molecular pump whose transport per drive cycle is a winding number, with a proved error per cycle

- **Where it came from:** V-603 (a molecular pump in a membrane that builds a real gradient; rotaxane pumps exist in solution only). The search found the pumping-quantisation theorem of Chernyak and Sinitsyn (2009): for a stochastic machine described by a network of states with Arrhenius rates, slowly driven around a loop of control parameters, the number of particles moved per cycle becomes an integer at low temperature, fixed by the topology of the loop, and a later paper ties it to topological invariants. That integer is exactly the quantity that cannot fade: it does not depend on the rate constants.
- **Capability:** artificial membranes that pump a chosen molecule uphill, a fixed number per cycle, independent of copy-to-copy variation and of the environment, as storage (a concentration difference) or as a separation by pumping.
- **Model:** designed: the pump's state network (binding sites, gates), the drive loop (light colours and timing, or fuel pulses), and the barrier heights set by chemistry.
- **Failure:** inside the model. At finite temperature and finite drive speed the transport per cycle falls below the integer (slip), and in a membrane the leak back through the pump adds to it; today's rotaxane pumps are characterised one ring at a time.
- **Target:** (a) a design rule: which state networks and drive loops give quantised transport of one molecule per cycle in the membrane setting (two compartments, a gradient pushing back); (b) the error per cycle (slip plus backflow) as an explicit function of barrier heights, drive period and the gradient being pumped against, so that the largest gradient reachable at a stated error is known; (c) the least energy per cycle (light or fuel) for a stated error, compared with the thermodynamic minimum.
- **Search result:** the quantisation theorem and the no-pumping theorem for detailed-balance drives exist (2009 to 2012); I found no application to membrane pumps and no finite-temperature error bound used as a design rule.
- **Worth:** speculative; the source calls a pump that stores energy as a gradient a first for artificial machines.
- **Weak point:** inserting oriented pumps in a membrane is chemistry (the source's own obstacle); quantisation needs low temperature relative to barriers or slow driving, which may make the pump too slow to beat leaks.
- **Kin:** V-603, L-120 (molecular clock at the precision bound), L-121 (walker run length), L-188 (photochemical rotation with no thermal step), L-223 (motor gear selection).

### N-12. Plastics that carry their history in isotopes: a code of isotope ratios that survives melting and blending, designed so a blend of up to k coded grades can be unmixed from one spectrum

- **Where it came from:** V-1361 (a plant controller that reads a mixed bale) and V-1356 (a building-block library) read against the seed. Isotope content does not degrade, does not leach, and does not change a polymer's properties; it survives shredding and remelting, and when two grades are blended the isotope signature becomes the weighted average, which is itself information. The search found tracer-based sorting with fluorescent inorganic markers (about 80 candidates screened, three chosen, 2022), with survival of markers through reprocessing a concern; nothing on isotope markers.
- **Capability:** recycled plastic whose grade and blending history can be read at sorting speed, so mixed streams can be recombined to a target recipe rather than downcycled.
- **Model:** designed codes (deuterium or carbon-13 fractions in a few monomer types), linear mixing of signatures, a spectroscopic read (for example carbon-deuterium bands in infrared or Raman) with stated noise.
- **Failure:** inside the model: with arbitrary label choices, a blend of two coded grades can look like a third grade.
- **Target:** a set of code vectors such that every blend of at most k codewords, with any weights, decodes uniquely to its components and weights under bounded noise (a real-valued analogue of superimposed codes, related to non-negative sparse recovery); the largest number of grades codable with d isotope channels at a stated weight resolution; and decoding of repeated blending (blends of blends).
- **Search result:** no isotope tracers in plastics found; fluorescent tracer sorting exists.
- **Worth and weak point:** low. Labelled monomers cost more (material cost), and the scheme only pays if every producer adopts it, which is coordination between parties, both marked down by the owner. Reading isotope bands at low label fraction and at belt speed is physics I have not checked.
- **Kin:** V-1361, V-1356, N-2 (sum-unique isotope codes), L-172.

## Considered and not written up

- **Handedness as stored information in helical polymers (helicity memory):** known chemistry, and the value it serves (bulk motion from many motors) is limited by synthesis of enantiopure motors, the source says.
- **Integer-defined calibration standards (atom-precise clusters, DNA origami) for instruments that cannot drift:** the calibration-transfer leaf blames unit-to-unit hardware spread, which a standard does not remove.
- **Spiral waves in oscillating reactions as topological information carriers:** chemical computing in excitable media has no value leaf and no clear capability.
- **Burgers-vector bookkeeping for grain-boundary design in metals:** known theory (Frank-Bilby), and grain-boundary engineering is process-limited.
- **Linking-number-locked networks:** covered by patch 41 and L-206.

## What I noticed

- Two of three candidates rest on a theorem that exists (Gauss-Bonnet; the pumping-quantisation theorem) and point it at a chemistry device that has not used it; the missing piece in both is a design rule with an error bound, the form the owner graded strong for tile assembly.
- The seed works best where the uncontrolled quantity is a continuous one that relaxes (twist angle, slip per cycle) and can be pinned to an integer; it works worst where the information must be read by an instrument at speed (isotopes in plastics), because then the reading, not the storing, is the bottleneck.

## Sources for the searches

- https://www.pubmed.gov/33093106/ (supertwisted spirals, Science 2020), https://pdf.arxiv.org/pdf/2403.01704 (tunable supertwisted spirals, 2024), https://physicsworld.com/?p=91746 ; search summary only
- https://arxiv.org/pdf/0906.3032 (robust quantisation of molecular motor motion, Chernyak and Sinitsyn 2009), https://pdf.arxiv.org/pdf/1112.0528 , https://arxiv.org/pdf/1109.2871 (no-pumping theorem); search summary only
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9370613/ (marker materials for tracer-based sorting, 2022), https://www.hs-pforzheim.de/en/research/research_institutes/inec/projects/marek/tracer_based_sorting ; search summary only
