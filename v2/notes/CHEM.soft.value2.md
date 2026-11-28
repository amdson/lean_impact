# CHEM.soft: Soft matter and polymers (value pass)

## Before reading
This subfield studies and makes materials that are soft and made of long chains or loosely bound particles: plastics and rubbers, polymer melts and how they flow (rheology), block copolymers that organise themselves into nanopatterns, colloidal suspensions (paint, ink, milk), liquid crystals and liquid crystal elastomers, gels, foams and emulsions, and the recycling or breakdown of polymers. Money and welfare lie in plastics (processing, recycling, waste), in coatings and formulations (paint, food, cosmetics, pharmaceuticals), in patterning for chip making, and in new soft machines such as actuators. Much of it can be written as exact models (chain statistics, free-energy models of mixtures, geometric rules for shape change) and some of it is built to obey a specified model on purpose (DNA-programmed particles, programmed alignment in elastomers). Stalled or laboratory-only capabilities I could think of before searching, by topic: (a) rheology: predicting how a real, mixed-architecture polymer melt flows in fast processing flows (the tube model works for slow deformation and fails in strong flows); (b) sequence control: sequence-exact synthetic polymers at scale; (c) block copolymers: directed self-assembly for chip patterning, a technology of the 2010s that I believe did not reach production (I did not verify why); (d) colloids: DNA-programmed particles that make a target crystal, but only in tiny amounts and often trapped in disordered states; (e) liquid crystals: elastomer actuators whose 3D shape change can be designed only for thin sheets; (f) gels and foams: stability prediction; (g) recycling: mixed plastic streams. Already held in values.csv (V-045 to V-059): a thermodynamically consistent flow law for entangled melts, sequence-exact polymers, bounded sequence drift, directed self-assembly guides, block copolymer architecture design, single-target colloidal crystal selection, programmable finite-structure assembly with provable yield, suspension formulation rules, programmed alignment for 3D shape change, topological defect layouts, gel/foam/emulsion rules, clean depolymerisation, compatibilisers, mixed-stream recycling planning and degradation-lifetime design. I looked for neighbouring capabilities that those do not state.

## Sources
- S1 | https://arxiv.org/html/2409.08988v1 | read in full: no (read the abstract, Sections I.2 and I.3, the opening of Section III and the protocol-optimisation subsection III.4, the supracrystal subsection on subunit economy, and all of Section V Outlook through the start of V.3; skipped the middle sections on binding and rolling kinetics and the later part of V.3) | a review of DNA-programmed colloidal self-assembly: bulk crystals with high yield or macroscopic size remain hard "in large part because the kinetic pathways governing crystallization are less well understood than the equilibrium behavior... and self-assembly is prone to kinetic trapping"; successful protocols "were largely designed by intuition"; the authors call for "a paradigm shift from viewing self-assembly kinetics as a complicating practical challenge to an exploitable design feature", an "inverse problem for dynamical pathways", multiple target structures from one suspension retrieved by seeds, and nonequilibrium (energy-driven) steady states. They state a design problem: the least number of component types needed to build a given unit cell ("subunit economy"). Design questions throughout, tested against experiments that exist | new leaves: 4
- S2 | https://arxiv.org/html/2605.25187 | read in full: no (read the abstract, the whole introduction and the whole discussion; skipped the derivations and appendices) | Rotem and Aharoni on bulk liquid crystal elastomers: thin sheets can be programmed precisely but volumetric shape change "remains a major challenge due to geometric frustration, which inevitably generates complex, residual elastic stresses"; they prove that a stress-free-for-all-temperatures director field in an open 3D region must be twistless, give two families (planar and smectic) with a "holographic" design rule (fix the deformation on a 2D surface and the bulk follows), and state "full inverse design of deformations in 3D is not within our current reach". Manufacturing (printing of alignment with voxel control) is described as largely solved. A pure design (mathematics) question | new leaves: 1
- S3 | https://arxiv.org/pdf/1505.02673 | read in full: no (read the abstract, the introduction, the first part of Section 2 on hierarchical relaxation of branched polymers, and the Summary and Outlook; skipped the experimental sections in the middle) | Snijkers, Pasquino, Olmsted and Vlassopoulos 2015, a perspective on entangled polymers: the tube model is the framework but "a fundamental understanding of the physics of entanglements remains elusive"; branched polymers show effects not explained (extensional hardening, multiple stress overshoots, failure of the Cox-Merz rule, weaker shear-thinning), shear banding is only beginning to be understood even for the simplest linear chains, and the stated aim is "the much desired link of molecular design, reaction engineering, polymer processing and final properties". The authors blame model shortcomings and missing well-characterised experiments | new leaves: 1
- S4 | https://arxiv.org/pdf/2309.08354 | read in full: no (read the abstract, the introduction and the whole Section 5 Conclusion and Outlook; skipped the mechanism sections) | review of catalytic upcycling of plastic waste (Yue and co-authors): the field is "still in its nascent phase, primarily because of the challenges related to reaction efficiency, economic viability, and product selectivity"; breaking C-C bonds at high temperature gives complex low-value products; electrocatalysis and photocatalysis have low rates and high energy cost. Mostly experiment and catalyst chemistry, not design of a model-obeying system | new leaves: 1
- S5 | https://arxiv.org/html/2510.02715 | read in full: no (read the abstract, the whole introduction and the opening of the conclusion; skipped the method and results) | Fudan group on directed self-assembly of block copolymers for contact holes: a template of the wrong shape or size makes the cylinders deviate in circularity and position "and may even lead to the formation of extraneous domains"; each experimental test needs a full workflow of template making, spin coating, annealing and pattern transfer, so "formidably expensive"; they optimise template shape and polymer blend by Bayesian optimisation in simulation only. Context given: EUV (extreme ultraviolet) lithography equipment is expensive and short of capacity. No statement on why industry did not adopt the technique | new leaves: 0 (informs impressions)
- S6 | search summaries only: arXiv 2312.08619 (proofreading for colloidal self-assembly), 2411.03720 (magic sizes for shells), 1806.09509 and 1505.02673 on tube-model limits in strong elongation, 2608.00149 (database of one million recyclable-polymer candidates with synthesis scores), mixed-plastics vitrimer paper | read in full: no (search summary) | a two-stage proofreading scheme for patchy particles removes kinetic traps over a wide temperature range but "perfect assembly does not occur even in this extremely simple structure"; no generalisation of the tube model predicts strong elongational flows; recyclable-polymer candidates are computational only | new leaves: 3

## Value leaves
### V: Several different target structures stored in one suspension of programmed particles, each retrieved on demand by a seed or a change of conditions
- topic: CHEM.soft.colloids-and-suspensions
- wants: makers of responsive and multifunctional materials; fundamental self-assembly research
- state: works at toy scale
- worth: speculative: one reagent pool producing a chosen one of many structures would make soft manufacturing reconfigurable; no sourced figure
- model: designed
- obstacles: S1 (V.2): two or three crystals from one particle pool have been made, selected by temperature or linker concentration; the larger idea (retrieval by nucleation seed, demonstrated with DNA tiles) is not yet shown at colloidal scale; the design problem is to ensure a path exists to each target and which one is taken. Design question; a theory of kinetic pathways is missing
- practice: single-target designs and trial-and-error protocols
- math: a design rule guaranteeing that each of a listed set of structures is reachable from its own seed with a bound on cross-contamination (related to the associative-memory view of assembly)
- mark: in source
- source: S1

### V: Macroscopic single crystals, at high yield, from programmed particles by a protocol computed in advance
- topic: CHEM.soft.colloids-and-suspensions
- wants: makers of photonic and metamaterial crystals (for example diamond-lattice crystals for light control)
- state: works at toy scale
- worth: speculative: S1 notes the lattices exist in small amounts; scale is the barrier
- model: designed
- obstacles: S1: kinetic trapping into gels and arrested states, nucleation and growth rates extremely temperature dependent, and short-range interactions for micrometre particles; protocols (cooling ramps, seed particles, two-step methods) "were largely designed by intuition". Authors say kinetics are less understood than equilibrium: a design and theory question. Held leaf V-050 is about choosing the right crystal; this is about getting a large amount of it
- practice: intuition-designed temperature ramps, seeded growth, droplet-based two-step protocols
- math: a protocol (temperature or concentration schedule) with a proved lower bound on yield and crystal size for a stated kinetic model
- mark: in source
- source: S1

### V: Self-assembly with built-in error correction, so a target forms with a proved yield even when wrong bonds form
- topic: CHEM.soft.colloids-and-suspensions
- wants: molecular and colloidal manufacturing; this is the project's model case (programmed self-assembly with a proved error rate)
- state: works at toy scale
- worth: speculative: many soft-matter fabrication routes fail because wrongly bound parts cannot detach (S1, kinetic arrest)
- model: designed
- obstacles: search summary (S6): a two-stage proofreading scheme for patchy particles removes traps and widens the temperature range with high yield, yet "perfect assembly does not occur even in this extremely simple structure". S1 lists kinetically arrested states as the primary challenge. Design question; the summary page was not opened, so the detail is unverified
- practice: slow cooling, weak reversible bonds (a 2011 study cited in the summary), empirical annealing
- math: a proofreading scheme with a proved error rate per structure size and a stated energy cost
- mark: in source
- source: S6

### V: Fewest-parts designs: the minimum number of different component types needed to assemble a given multi-component crystal or tiling
- topic: CHEM.soft.colloids-and-suspensions
- wants: makers of DNA-origami and nanoparticle superlattices where each component type costs separate folding and purification
- state: works at toy scale
- worth: speculative: reduces number of species from the number of unit-cell sites (full addressability) to something affordable; S1 gives an example of 72 subunits made from 12 components
- model: designed
- obstacles: S1 (supracrystal section): the problem is "simple to pose" but "challenging given the enormity of the design space"; one approach turns it into a Boolean satisfiability problem, another uses symmetry and gives deterministic constructions (hundreds of components feasible). Minimum counts and tradeoffs with assembly speed are not known. A pure design and combinatorics question
- practice: SAT-solver designs of small crystals; symmetry constructions for 2D tilings
- math: lower and upper bounds on component count for a given unit cell; algorithms whose output assembles correctly without off-target structures
- mark: in source
- source: S1

### V: Assemblies held in a designed non-equilibrium steady state by a fuel, such as identical finite-size structures that equilibrium cannot give
- topic: CHEM.soft.colloids-and-suspensions
- wants: designers of adaptive and self-regulating materials
- state: works at toy scale
- worth: speculative: copies the way living systems build microtubules; no sourced figure
- model: designed
- obstacles: S1 (V.3, only the opening read): dissipative assembly seeks structures "not stable or kinetically accessible at thermal equilibrium" by continuously supplying energy; examples are mostly in biology. Design theory of such steady states is early; whether chemistry can supply the fuel cleanly is an experiment question
- practice: driven-reaction assemblies and shear-driven studies in simulation (a variational design study I saw in search results, not read)
- math: a design principle that maps a desired steady-state structure distribution to driving and interaction parameters, with a proof of stability against noise
- mark: in source
- source: S1

### V: Thick (bulk) elastomer actuators that change shape in a prescribed way with no leftover internal stress
- topic: CHEM.soft.liquid-crystals
- wants: soft-robot and adaptive-structure makers; medical device makers
- state: works at toy scale
- worth: speculative: thin sheets cannot do much mechanical work (S2), so thick actuators open uses sheets cannot reach
- model: designed
- obstacles: S2: precise thin-sheet programming exists and 3D printing can now set local alignment, but in 3D "geometric frustration" leaves residual stress; S2 proves the stress-free fields must be twistless, finds two families with a design rule from a 2D surface, and says full 3D inverse design is out of reach. The obstacle is mathematical, not manufacturing. Held leaf V-053 states the 3D shape-change goal; this leaf records that the bulk case is genuinely open and that a partial theory exists
- practice: sheets, bilayers and partial 3D designs by simulation and trial
- math: complete classification of compatible director fields and an inverse-design algorithm for given target boundary deformation, with a bound on residual stress for fields that are only nearly compatible
- mark: in source
- source: S2

### V: Predict how a real branched polymer melt behaves in fast processing flows from its reactor recipe
- topic: CHEM.soft.polymer-physics-and-rheology
- wants: polyolefin producers (low-density polyethylene and similar); processors who extrude, blow-mould and spin
- state: stalled
- worth: speculative: S3 states the aim of linking molecular design, reaction engineering, processing and final properties; the value is fewer trial runs of grades
- model: fitted
- obstacles: S3: the tube-model family works for linear response (a free program, BoB, takes predicted random branched structures from reaction kinetics and handles industrial polydisperse material for slow deformation), but branched melts in strong flows show extensional hardening, multiple stress overshoots and breakdown of the Cox-Merz rule that remain unexplained; "no generalization of the tube model" predicts strong elongation (summary S6, 1806.09509, not opened). Authors attribute it to model shortcomings and gaps in well-characterised experiments. Held leaf V-045 asks for a consistent and stable flow law; this leaf adds the molecular-structure input and the branched case
- practice: measuring rheology of each grade; extrapolating by empirical constitutive models
- math: a closed constitutive model, derived from chain-level assumptions, whose predictions are proved stable and consistent in strong flows and that accepts a branching distribution as input
- mark: in source
- source: S3

### V: A rule that says which computer-designed recyclable polymers can actually be made and will depolymerise cleanly
- topic: CHEM.soft.polymer-recycling-and-degradation
- wants: plastics makers and recyclers; regulators
- state: works at toy scale
- worth: speculative: recyclability would need to be built into polymers at design time; the search summary mentions a computational set of about one million ring-opening polymerisation candidates with synthesis-accessibility scores, not validated by experiment
- model: fitted
- obstacles: search summary S6 (not opened): candidate lists are computational only; synthesis-accessibility scores are heuristic. Part design (what makes a monomer/polymer accessible and reversible), part experiment. Held leaf V-056 is the polymer design itself; this is the screening rule, analogous to held V-028 for inorganic materials
- practice: chemists choosing candidates by judgement; chemical recyclable polymer families such as polyesters and polyolefin-like cleavable-bond designs
- math: none seen (a thermodynamic criterion for ring-opening and depolymerisation, plus a synthesis-route cost model, would be the objects)
- mark: own
- source: S6

### V: Catalysts that cut chosen bonds in plastics selectively, at modest temperature, from mixed waste
- topic: CHEM.soft.polymer-recycling-and-degradation
- wants: recyclers; plastics makers
- state: works at toy scale
- worth: speculative: S4 says the conversion of plastic waste to chemicals and fuels is a "transformative strategy" but nascent
- model: fitted
- obstacles: S4 Section 5: reaction efficiency, economic viability and product selectivity; high-temperature C-C bond breaking gives complex low-value products; electro- and photo-routes have low rates, high energy and need pretreatment. This is catalyst chemistry and experiment; not a design question that mathematics unlocks. Recorded as a weak leaf on purpose
- practice: pyrolysis and hydrogenolysis demonstrations; lab-scale photo- and electro-reforming
- math: none seen
- mark: in source
- source: S4

## Impressions
Soft matter is the subfield where the project's model case sits, and the most useful finding is how the people in it phrase the gap: S1's authors say the field must stop treating kinetics as a nuisance and design for pathways, and that today's best protocols were found by intuition. That is a statement that the missing object is a design theory (a protocol or interaction set with a proved yield), not a better experiment. The liquid crystal elastomer paper (S2) shows a case where mathematics has just started to move a field: a clean proof about which alignment fields can work in 3D, with a remaining inverse-design problem. Rheology of branched melts (S3) is a long-stalled case where model failure, not manufacturing, is the stated cause, but the problem is deep (even the physics of entanglement is called elusive), so a mathematical result is less obviously within reach. Plastic upcycling (S4) is the opposite: the obstacles are catalysts and economics, and nothing designed to obey a model is involved, so I recorded it as weak. On directed self-assembly (S5 and held V-048): the page I read did not say why chip makers did not adopt it; I believe defect density was the reason but I did not verify this, so I made no leaf. Partly confirmed expectation: kinetic trapping is the central failure in programmed colloids, as I thought; partly new: the "fewest component types" problem is a clean combinatorial question I had not thought of.

## Not covered
Gels, foams and emulsions (no page read); sequence-exact polymer synthesis at scale (only a search summary, nothing opened); polymer degradation lifetimes; suspension formulation and rheology of dense colloids; block-copolymer phase prediction for rare phases; liquid crystal defect layouts. I did not open the proofreading paper (2312.08619), the magic-size shell paper (2411.03720) or the recyclable-polymer database paper, which are only search summaries here. S3 is from 2015 and may be out of date on shear-banding and model advances.
