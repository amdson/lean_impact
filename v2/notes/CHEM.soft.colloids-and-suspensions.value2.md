# CHEM.soft.colloids-and-suspensions: Colloids and suspensions (value pass)

## Before reading
This topic is about particles dispersed in a liquid, from a few nanometres (colloids, which jiggle with thermal motion) to a fraction of a millimetre (non-Brownian suspensions such as cornflour in water or cement slurry). The industries that run on them are large and mostly unglamorous: paints and coatings, cement and concrete, ceramics, food, battery electrode slurries, drilling muds, inks for printing, cosmetics and drugs. What matters in practice is flow (does it pump, spread, thicken under stress, set), stability (does it settle, clump or collapse over months) and drying (what pattern is left). The tree already holds, for this topic, a long list: a single target crystal with proved polymorph selection (V-050), finite structures with provable yield (V-051), suspension and paint formulation rules from particle specifications (V-052), stored structures retrieved on demand (V-623), macroscopic single crystals (V-624), error-correcting assembly (V-625), fewest part types (V-626) and fuel-driven steady states (V-627). Almost all are about programmed self-assembly. So I looked at the other half of the topic, the engineering rheology and stability of dense mixtures, where I could name these stalled or laboratory-only items before reading: (a) a flow law for dense shear-thickening suspensions that works in real flows (pipes, extrusion, free surfaces, start-up) and not only in a rheometer; (b) rheology of mixtures with a wide size range and non-spherical grains (cement, battery slurries); (c) a simulator that handles non-spherical particles with correct near-contact lubrication; (d) prediction of when a colloidal gel will collapse under its own weight or a steady load; (e) electrorheological fluids (liquids that stiffen by voltage, promised for brakes and clutches since the 1990s, as I recall never commercialised); (f) drying and deposition patterns of dense suspensions (inkjet, spray drying); (g) choosing the stress at which a suspension thickens by designing the particle surface. The test is whether a designed model governs the system and whether people blame the model or the physics.

## Sources
- S1 | https://arxiv.org/pdf/2603.12410 (Recent Modeling Advances in Dense Suspension Rheology, Perspective, Case Western Reserve and Lawrence Berkeley, June 2026) | read in full: no (read abstract, introduction, the start of the simulation section on implicit-solvent methods, the continuum-models passage on two-fluid closures, and the whole of section 7 "Take home messages and outlook"; skipped the particle-level method details) | authors say: simulations now reproduce shear thickening and shear jamming "with near-quantitative accuracy" for equal-sized spheres, but real materials need: (1) polydisperse and non-spherical particles, "essential for industrial applications"; (2) realistic boundaries (wall slip, free surfaces, complex geometry); (3) coupling scales; (4) transients, dilatancy, shear reversal where models "are still under active development"; (5) description beyond mean-field, using force-chain network statistics; (6) machine learning. Implicit methods are restricted to "high shape symmetry, such as spheres with moderate size dispersity" and "exacerbated in dense suspensions". Design and computation questions | new leaves: 3
- S2 | https://arxiv.org/pdf/2105.04162 (The physics of dense suspensions, Ness, Seto, Mari, Annual Review, 2022) | read in full: no (read abstract, the polydispersity passage in section 3, the start of section 4 on continuum models, the free-surface passage, section 5 closing remarks and the whole list of Future Issues; skipped the middle) | authors say: for polydisperse suspensions with radii spanning up to six orders of magnitude, "it is not clear how to define bulk dimensionless control parameters"; the effect of broad polydispersity on rate-dependent rheology "is not well understood"; the statistical physics near jamming "is limited to frictionless spheres"; the free surface boundary "is poorly understood" and "little-explored thus far". Theory | new leaves: 2
- S3 | https://arxiv.org/pdf/2011.06921 (Nonlinear mechanics of colloidal gels: creep, fatigue and shear-induced yielding, Gibaud, Divoux, Manneville, 2020) | read in full: no (read abstract, introduction summary, the fundamental questions and perspectives section, and the summary and conclusion; skipped the experiments) | authors say: two gel classes (reversible fluidisation with exponential stress dependence of failure time; irreversible brittle rupture with power-law dependence); "the reason for such a striking difference and the physical origins of these laws remain unclear"; "controlling and/or predicting their rupture appears as a major challenge for future work"; the minimal level of description needed is unknown. Theory and experiment | new leaves: 1
- S4 | https://arxiv.org/pdf/2506.11951 (Quick starch guide: A perspective on shear thickening in dense non-Brownian suspensions, Clavaud and Singh, 2025) | read in full: no (read abstract, introduction and the whole of section 8 "Conclusion and perspectives"; skipped the middle sections on models and flows) | authors say: the mechanism is a stress-activated switch from lubricated to frictional contact, predicting thickening quantitatively for spheres; the model "breaks down with a modest polydispersity in size"; theory is limited to spherical shapes because of non-spherical contacts and lubrication forces; wall slip, localisation and migration in pipe, extrusion and battery-flow conditions "none of which is currently considered theoretically"; "current modeling approaches do not consider transients". Theory | new leaves: 2 (shared with S1)
- S5 | search summary only (review literature on electrorheological fluids: a 2014 Frontiers "grand challenges" article; Wen, Huang, Sheng 2008 and Sheng and Wen 2012) | read in full: no (search summary; all hosts closed) | summary says giant electrorheological fluids exceed 100 kilopascals yield stress but "no commercial ER fluid device available up to now" (2014 statement), with off-field viscosity, shear stability, electric breakdown and sedimentation as problems | new leaves: 1

Something a page contradicted: I expected that a model for dense-suspension flow in real geometries did not exist at all. S1 and S4 say simulations of equal-sized spheres are now near-quantitative and constitutive models exist for steady simple shear; what is missing is transients, boundaries and polydispersity. The gap is narrower and more precisely stated than I believed.

## Value leaves
### V: A flow law for dense suspensions that works in real flows (start-up, shear reversal, pipes, extrusion, free surfaces), not only in a rheometer
- topic: CHEM.soft.colloids-and-suspensions
- wants: makers of concrete, ceramic and battery slurries and pastes, who must pump and extrude them; designers of 3D printing inks
- state: works at toy scale (steady simple shear of nearly equal spheres, near-quantitative; S1, S4)
- worth: speculative: cement transport, slurry processing and printing; S1 names these as central industries; unpriced
- model: fitted in part (constitutive closures calibrated against particle-level simulation, S1); the two-state friction picture is mechanistic
- obstacles: "current modeling approaches do not consider transients" (S4); wall slip, localisation and migration "none of which is currently considered theoretically" (S4); constitutive models for complex flow histories "still under active development" (S1); mean-field closures cannot give the local state (S4); these are theory questions
- practice: pilot tests and conservative design; empirical rules
- math: a closed constitutive equation with a proved well-posed flow problem (existence, stability of the thickened branch, thermodynamic consistency) in unsteady, bounded flows; a reduction from force-chain networks to a field variable with a proven closure; compare with V-045 for polymer melts, which is the same kind of object
- mark: in source
- source: S1, S4

### V: Rheology of mixtures with a wide range of particle sizes and shapes (cement, battery slurries, mineral pastes), with a rule that gives the size distribution of least viscosity at a given solids loading
- topic: CHEM.soft.colloids-and-suspensions
- wants: concrete, ceramics and battery producers; every industry that packs as much solid as possible into a pumpable fluid
- state: works at toy scale (monodisperse spheres only; "breaks down with a modest polydispersity", S4)
- worth: speculative: higher solids loading at the same viscosity cuts cement, energy and drying costs; unpriced
- model: fitted (since for real mixtures the control parameters are not even defined, S2)
- obstacles: particle radii "may span 6 orders of magnitude" and "it is not clear how to define bulk dimensionless control parameters" (S2, theory); the statistical physics near jamming "is limited to frictionless spheres" (S2, theory); non-spherical contacts and the lubrication forces for face-face, edge-edge and face-edge contacts "impede the development" (S4, computational design)
- practice: empirical packing rules and rheometer trials per recipe
- math: a generalisation of the isostatic (just-rigid) condition and of the friction-activated transition to polydisperse and non-spherical grains; an exact or bounded formula for the maximum flowable packing of a given size distribution
- mark: in source
- source: S2, S4

### V: A simulator for dense suspensions of non-spherical, polydisperse particles with correct near-contact forces, fast enough for design work
- topic: CHEM.soft.colloids-and-suspensions
- wants: formulation engineers and rheologists
- state: works at toy scale (spheres of moderate size spread; S1)
- worth: speculative: replaces rheometer campaigns with computation; unpriced
- model: designed (Stokes flow with lubrication and contact friction)
- obstacles: analytic resistance tensors exist only for "spheres with moderate size dispersity" (S1, mathematics of the fluid problem); correct evaluation of the mobility tensor divergence needed for thermal consistency is hard in dense cases (S1, computational); implementing non-spherical granular contacts (S4)
- practice: particle-resolved simulation of spheres, discrete element methods; experiments for other shapes
- math: a fast, error-bounded approximation to the many-particle resistance tensor including near-contact lubrication for general convex shapes, with provable consistency with the fluctuation-dissipation relation
- mark: in source
- source: S1, S4

### V: A prediction of when a colloidal gel will collapse or break under a steady load, from its structure
- topic: CHEM.soft.colloids-and-suspensions
- wants: producers of paints, foods, construction materials and battery slurries (shelf life, settling, delayed collapse); 3D printing inks that must hold their shape
- state: stalled (two empirical failure laws are measured and unexplained: exponential in stress for reversible gels, power law for brittle ones; S3)
- worth: speculative: shelf-life and process design for gels; unpriced
- model: fitted
- obstacles: "the reason for such a striking difference ... remain[s] unclear" (S3, theory); the minimal level of description needed for yielding is unknown (S3); direct visualisation of rupture precursors at the scale of single strands is needed (S3, experiment)
- practice: accelerated ageing tests and creep experiments for each recipe
- math: a network-level theory, cluster versus strand structure with size and fractal dimension as the only parameters (S3's suggested direction), that derives the failure-time law and tells which class a gel falls in
- mark: in source
- source: S3

### V: Choose the stress at which a suspension thickens by designing the particle surface
- topic: CHEM.soft.colloids-and-suspensions
- wants: makers of protective materials, dampers, pumps, extruders and printing inks (who must avoid or use thickening)
- state: works at toy scale (a minimal two-state model gives the onset stress from short-range repulsion; strategies to mitigate thickening exist: orthogonal deformation, particle deformation, polymer interactions; S1, S4)
- worth: speculative; unpriced
- model: fitted (the onset depends on roughness, asperities and surface chemistry, S4)
- obstacles: roughness and contact physics with few asperities are not well understood (S2); only for spheres (S4); theory plus surface chemistry
- practice: formulation by trial; the onset stress is measured per batch
- math: a map from surface roughness and coating to the contact-activation stress with an error bound; part of the polydisperse theory above
- mark: in source
- source: S1, S2, S4

### V: Predicting the pattern left when a drop or film of a dense suspension dries or recedes (inkjet inks, spray-dried powders, coatings)
- topic: CHEM.soft.colloids-and-suspensions
- wants: inkjet and coating makers, battery electrode makers, detergent and food powder producers (granulation)
- state: works at toy scale
- worth: speculative: yields of printed electronics, powder uniformity; unpriced
- model: fitted
- obstacles: the free surface "is poorly understood because it often involves particle-size curvature" and "little-explored thus far" for dense suspension rheology (S2, theory and modelling); free-surface instabilities and sample ejection spoil rheometer experiments (S1)
- practice: formulation trials and additives
- math: a boundary-condition model for a free surface carrying grains, derived from the particle scale, giving deposition patterns with an error bound; none exists
- mark: in source
- source: S2, S1

### V: Predicting suspension rheology from the contact-force network (mesoscale statistics) near jamming
- topic: CHEM.soft.colloids-and-suspensions
- wants: theorists first; a product is a more predictive closure for the flow law above
- state: works at toy scale (hierarchy micro-meso-macro seen in simulations of equal spheres; S1, S4)
- worth: speculative: low direct value; it is a route to leaf 1; unpriced
- model: designed (simulations), no closed theory
- obstacles: "dense suspensions cannot be fully characterized by scalar viscosity or mean-field closures alone" (S1); the statistical theory needs frictional extension (S2, S4); three-dimensional network descriptors needed (S1)
- practice: none
- math: network-topological or higher-order structural descriptors with a closure theorem; a statistical theory of friction-constrained jamming
- mark: in source
- source: S1, S2, S4

### V: Electrorheological fluids that stiffen on command by hundreds of kilopascals in a commercial brake, clutch or haptic device
- topic: CHEM.soft.colloids-and-suspensions
- wants: automotive and robotics makers; the programme dates from the 1990s
- state: abandoned or stalled (giant electrorheological fluids reach more than 100 kilopascals yield stress, about 100 times conventional ones, but "no commercial ER fluid device" was available as of a 2014 article; status now unknown; S5, search summary only)
- worth: speculative; unpriced
- model: fitted
- obstacles: per the summary: large off-field viscosity, poor shear stability, electric breakdown, sedimentation and particle stability (materials and experiment, not a model problem; I note plainly this is the kind of leaf where a mathematical result would help little)
- practice: magnetorheological fluids filled the niche (my belief, unsourced)
- math: none seen
- mark: in source
- source: S5

## Impressions
- The suspension side of this topic is a theory-with-experiment field with a clear missing piece: a flow law that survives real flows with real grains. Both reviews (S1, S4) end with the same list. This looks like the most direct place for mathematics: a closed continuum model with proved properties.
- S2's observation that polydispersity breaks the definition of the control parameters is stronger than a gap in data: it says the usual dimensionless numbers do not exist for real mixtures.
- The colloidal-gel failure laws (S3) are an open problem with a clean statement but weak value and only fitted models.
- My leaves overlap V-052 (formulation rules from particle specifications); mine are the specific missing pieces: the flow law, polydispersity, simulator, gels.
- I found no stalled programme inside programmed colloidal self-assembly beyond what the tree already holds (see the sister note on programmable colloids).
- ER fluids rest on one search summary and should be treated as unverified.

## Not covered
Active (self-propelled) colloids, magnetorheological fluids, colloidal glass and glass transition, Pickering emulsions, nanoparticle dispersions stability (DLVO limits), sedimentation of polydisperse suspensions, cement hydration chemistry, blood flow. The programmed-assembly half of this topic is largely covered by the existing leaves.
