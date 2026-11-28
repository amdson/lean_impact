# CHEM.materials: Materials science (value pass)

## Before reading
Materials science makes the substances that everything else is built from: alloys, ceramics and glasses, battery and semiconductor materials, catalysts, porous membranes, and composites. Most of its money sits in structural weight (aircraft, vehicles, wind blades), energy storage, catalysts for chemicals and fuels, and semiconductors. Most of the field is fitted and experimental: composition and processing are tuned by trial, and models are fitted to measurements. The exceptions are the designed materials, where the geometry is specified (architected lattices, metamaterials, composite layups, membrane pore networks) and an exact statement about the design could carry over to the part. The leaves below were thought of before searching. By topic: crystal structure prediction (excluded, already held); alloys (phase-diagram guarantees, rule-of-thumb heat treatment); ceramics and glasses (glass-forming rules, fracture strength set by flaws); batteries (solid interface contact, electrode microstructure); electronics (defect-tolerant device layouts); catalysts (active-site design); composites (layup design, defect knockdowns, certification); informatics (the synthesis gap); porous materials (pore networks for separation).

## Sources
- S1 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7475856/ | Review of mechanical metamaterials moving from lab to industry; defects, process dependence, scale | new leaves: 3
- S2 | https://ntrs.nasa.gov/api/citations/20230000366/downloads/TP23-0000000124.docx | NASA report on ply-level optimisation with manufacturing defects in composite laminates | new leaves: 2
- S3 | https://pdf.arxiv.org/pdf/2304.11120 | Open challenges for autonomous discovery and self-driving labs; synthesis gap | new leaves: 1
- S4 | https://www.osti.gov/pages/servlets/purl/1923748 | Solid-state battery review; solid/solid interface as main barrier | new leaves: 2
- S5 | https://www.degruyterbrill.com/document/doi/10.1515/nanoph-2021-0428/html?lang=de | Metasurface robustness to fabrication error; local sensitivity does not give exhaustive bounds | new leaves: 2
- S6 | https://arxiv.org/pdf/2507.01874 | Graded phononic metamaterials; two-photon printing limited to tens of unit cells per side | new leaves: 1

## Value leaves
### V: Architected lattices whose strength and stiffness are guaranteed for any manufacturing defect up to a stated size, so they can be certified without testing every part
- topic: CHEM.materials.composites-and-structural-materials
- wants: aircraft, spacecraft and implant makers; additive manufacturing service firms
- state: works at toy scale
- worth: speculative: lightweight lattice parts could cut structural mass by tens of percent in aircraft, where each kilogram saved is worth thousands of dollars over a fleet life; certification is the gate.
- model: designed
- obstacles: strut-level defects break the symmetry the design relies on (design question: no defect-tolerant design rule or bound); process-dependent anisotropy (partly experiment)
- practice: sample testing, large safety factors, computed tomography scans of each part
- math: a worst-case bound on the response of a lattice with a bounded set of broken or thinned struts, with a construction whose bound degrades gracefully
- mark: in source
- source: S1

### V: Lattices and metamaterials designed so that large samples behave as the small unit cell predicts, despite edge effects and finite size
- topic: CHEM.materials.composites-and-structural-materials
- wants: vibration and noise control, protective gear, vehicle makers
- state: works at toy scale
- worth: speculative: acoustic and impact-absorbing panels are a multi-billion dollar market where tuned designs are rarely used.
- model: designed
- obstacles: samples hold tens of unit cells per side in fine printing (physics of printing); how graded or finite designs depart from the infinite-lattice result (design question)
- practice: finite-element simulation of the whole part, prototype testing
- math: error bounds between a finite graded lattice and its homogenised model, with a design rule that meets them
- mark: in source
- source: S6

### V: Metamaterial and metasurface designs with a proved performance floor over all fabrication errors in a stated tolerance
- topic: CHEM.materials.electronic-and-semiconductor-materials
- wants: optical component makers (lenses, filters, couplers), antenna makers
- state: works at toy scale
- worth: speculative: yield of inverse-designed optical parts is the barrier to production; yield gains of tens of percent matter at volume.
- model: designed
- obstacles: tolerancing is mostly local sensitivity, not an exhaustive bound (design question); lithography variation (physics, but can be modelled as a tolerance set)
- practice: Monte Carlo sampling of errors, fabrication trials
- math: certified robust optimisation, bounds over all shape perturbations in a tolerance ball
- mark: in source
- source: S5

### V: Composite layups with a proved strength lower bound when manufacturing defects (gaps, overlaps, wrinkles) of a stated kind occur anywhere
- topic: CHEM.materials.composites-and-structural-materials
- wants: aircraft makers, wind-blade makers, pressure-vessel makers
- state: works at cost
- worth: speculative: knockdown factors waste a sizeable fraction of composite weight savings; aircraft composites are a large annual market.
- model: designed
- obstacles: knockdown depends on stacking sequence, ply thickness and defect pattern (design question); statistical scatter in materials (experiment)
- practice: coupon and element test pyramid, conservative knockdown factors
- math: stacking-sequence rules with defect-tolerance proofs
- mark: in source
- source: S2

### V: Certification of composite structures by verified analysis, replacing most of the building-block test programme
- topic: CHEM.materials.composites-and-structural-materials
- wants: aircraft makers and aviation regulators
- state: stalled
- worth: speculative: test programmes cost tens to hundreds of millions of dollars per aircraft type and take years.
- model: fitted
- obstacles: analysis must be traceable and validated by test data (practice); failure models are fitted, so the guarantee is only as good as the fit
- practice: the full test pyramid
- math: none seen (the fitted part resists), except for the geometric part
- mark: own
- source: prior

### V: Ply-angle and fibre-path designs found with a certificate of global optimality, not a local search result
- topic: CHEM.materials.composites-and-structural-materials
- wants: aircraft and automotive structural designers
- state: works at toy scale
- worth: speculative: a few percent mass saving on large composite parts; fibre placement machines allow curved paths that are now seldom exploited.
- model: designed
- obstacles: evolutionary search cost grows with candidate angles (design question: nonconvex search); manufacturing constraints (design)
- practice: gradient methods and genetic algorithms with no optimality proof
- math: convex relaxations of laminate design with proved gap
- mark: in source
- source: S2

### V: Solid-state battery layers whose contact stays intact through cycling at low pressure, by a designed interface or particle packing
- topic: CHEM.materials.battery-and-energy-materials
- wants: electric vehicle makers, battery makers
- state: stalled
- worth: electric vehicle batteries are a market of hundreds of billions of dollars; energy density gains of tens of percent are claimed (S4).
- model: fitted
- obstacles: chemical side reactions and dendrites (physics/experiment); mechanical contact loss and stack pressure (partly a design question for microstructure)
- practice: trial processing and cell tests
- math: packing and contact-mechanics bounds for electrode microstructures under volume change
- mark: in source
- source: S4

### V: Porous membranes and frameworks with pore networks designed from a specification to separate a given gas or liquid mixture
- topic: CHEM.materials.porous-materials-and-membranes
- wants: carbon capture, hydrogen, and desalination operators
- state: works at toy scale
- worth: speculative: separation consumes a large share of industrial energy; membranes in place of distillation could save a sizeable fraction.
- model: fitted
- obstacles: diffusion models are fitted; making defect-free thin films at scale (experiment)
- practice: screening thousands of candidate structures by simulation, then trial synthesis
- math: none seen
- mark: own
- source: prior

### V: A rule that decides which computer-predicted materials can actually be made, and by what route
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: materials companies, self-driving laboratories
- state: stalled
- worth: speculative: millions of predicted compounds, few synthesised; synthesis, not prediction, is the bottleneck (S3).
- model: fitted
- obstacles: synthesis is built by heuristics and empiricism; kinetics outside the model (physics/experiment)
- practice: robotic trial-and-error laboratories
- math: none seen (reaction-network search bounds could help a little)
- mark: in source
- source: S3

### V: Heat-treatment and processing schedules for alloys with a proved guarantee that the target phase mix is reached
- topic: CHEM.materials.alloys-and-metallurgy
- wants: forging, casting and additive manufacturing producers
- state: works at cost
- worth: speculative: scrap and qualification cost in aerospace alloys is large.
- model: fitted
- obstacles: kinetic data are fitted (experiment)
- practice: process maps, test coupons
- math: none seen
- mark: own
- source: prior

### V: Ceramic and glass parts with strength guaranteed by a design that limits stress at the worst flaw
- topic: CHEM.materials.ceramics-and-glasses
- wants: glass, armour and engine part makers
- state: works at cost
- worth: speculative: ceramics are used far below potential because strength scatter forces big margins.
- model: fitted
- obstacles: flaw statistics are measured (experiment)
- practice: Weibull statistics and proof testing
- math: none seen
- mark: own
- source: prior

### V: Designed lattices that can be built with a short printing path and still meet properties, to make large parts in feasible time
- topic: CHEM.materials.composites-and-structural-materials
- wants: additive manufacturing users
- state: works at toy scale
- worth: speculative: build time sets cost of every printed lattice part.
- model: designed
- obstacles: faster printing raises defect risk (S1); scan-path and support design (design question)
- practice: trial builds
- math: path planning with proved coverage and defect-count trade-offs
- mark: in source
- source: S1

## Impressions
The designed-structure leaves are the strongest: lattices, metamaterials and layups where the geometry is specified, and the shortfall comes from defects and tolerances that the design does not account for. Practitioners attribute failure to defect sensitivity and the lack of a bound (S1, S2, S5), which makes a worst-case guarantee the missing object. Fitted-model leaves (batteries, membranes, alloys, ceramics) are weaker because physics or experiment dominates. Certification is a market gate, and the geometric part of it is where mathematics could help. Thin spot: most of materials science is fitted.

## Not covered
Crystal structure prediction (held). Catalyst active-site design, semiconductor defect physics, polymers, and soft matter were not developed. No cost figures were found in searches; worth lines are speculative.
