# CHEM.nano.dna-nanotechnology-and-algorithmic-self: DNA nanotechnology and algorithmic self-assembly (value pass)

## Before reading
This topic builds structures and small computers out of DNA strands that find each other by base pairing. Three families matter. (1) DNA origami: one long scaffold strand folded into a shape by hundreds of short staple strands; shapes are fixed by design, with nanometre accuracy. (2) Tile and slat assembly: small rigid DNA units (tiles) or long units that cross in two layers (slats) with sticky ends that follow a written program, so that a crystal grows from a seed and carries out an algorithm (a binary counter, a Sierpinski triangle pattern). (3) Dynamic devices: walkers, switches and rotors that move on origami. The money, where there is any, lies in drug and vaccine carriers, in positioning light emitters and sensors with nanometre spacing, and speculatively in a cheap bulk way to build arbitrary nanostructures. The two earlier notes on this topic (V-033 cheap staples, V-044 single stable fold, V-188 metal wires on DNA, V-193 origami placement on chips) cover cost, folding, wiring and placement. Capabilities I could think of before reading, topic by topic: (a) algorithmic tile growth that runs a long program with fewer than one error in many thousands of tiles (theory says possible, labs report percent-level errors); (b) a general rule for turning any tile program into a slat program that keeps slats' resistance to unwanted starts; (c) large aperiodic origami arrays tens of micrometres wide (optical metasurfaces); (d) many-species assemblies with spatially varying curvature (toroids, triply periodic surfaces) at good yield; (e) Seeman's original goal, DNA crystals that hold proteins so that X-ray crystallography can be done on them (stalled, replaced by cryo-electron microscopy); (f) structures that fold or assemble inside living cells to a designed geometry; (g) design software that predicts yield and pathway, not only the final shape; (h) dynamic structures that reconfigure in seconds, not hours; (i) molecular computation whose equilibrium, and not a kinetic path, is the answer. The test throughout is whether the people building these blame the design or the physics.

## Sources
- S1 | https://arxiv.org/pdf/2506.11505 (Recent advances in DNA origami-engineered nanomaterials and applications, 2025 review) | read in full: no (read abstract and introduction, section 2.7 on DNA crystals, the ssOrigami passage, and the whole of section 9 Conclusions and outlook, about 15 pages of 140) | authors say: cost of DNA still higher than for conventional nanomaterials; "current DNA origami design schemes still largely rely on researchers' intuition", and for complicated 3D origami "minor design differences often lead to large variations in the assembly yield"; origami size is limited by scaffold length and "superorigami" still has restricted geometry, symmetry and size; dynamic reconfiguration typically below 1 nm per minute; RNA nanomachines few because of design tools and RNA instability; in-body behaviour poorly characterised. Mostly design and tool questions, plus chemistry for large metal particles | new leaves: 5
- S2 | https://arxiv.org/pdf/2502.05388 (Modular programming of interaction and geometric specificity enables assembly of complex DNA origami nanostructures, Brandeis, 2025) | read in full: no (read abstract, introduction, modular design concept, the toroid section and conclusions; skipped the supporting information) | authors say: structures with spatially varying curvature are a "significant challenge"; their toroid (96 triangles, 12 species, 36 interactions, 7 binding angles) formed in "relatively small" numbers, which they attribute to kinetic deadlock and competing polymorphic structures; staples for the toroid cost about 8,000 US dollars with the modular design, about 36,000 with one scaffold routing per species. Design question | new leaves: 2
- S3 | https://arxiv.org/pdf/2405.06205 (Simulation of the abstract Tile Assembly Model using crisscross slats, Drake, Hader, Patitz, 2024) | read in full: no (read abstract, introduction, results and table 1, and a sample of the construction; the proofs in sections 3 to 7 were not read) | authors say: tile-based algorithmic assembly "encounter[s] formidable error rates and undesired nucleation that stifle this theoretical potential"; slats, which bind dozens of others, resist both; but slat systems are harder to design and simulate and it was unknown whether they can do all that tiles can. They prove they can, at a scale of 2c by 2c up to 5c by 5c slats per tile, where c is the number of redundant attachments per slat. Design question | new leaves: 2
- S4 | https://arxiv.org/pdf/2409.13206 (How we simulate DNA origami, tutorial, 2024) | read in full: no (read abstract and introduction only) | authors say: the oxDNA coarse-grained model is fast enough to follow the shape and flexibility of a finished origami but "not efficient enough to simulate the entire assembly process from single strands" without costly special techniques | new leaves: 1 (with S1)
- S5 | https://arxiv.org/pdf/1709.07922 (Thermodynamic binding networks, Doty, Rogers, Soloveichik, Thachuk, Woods, 2017) | read in full: no (read abstract, introduction, the open-questions passage at the end of section 2 and the start of section 3) | authors say: kinetic designs such as strand displacement and tile assembly have equilibria that favour the wrong answer, so leak and unseeded growth are unavoidable "errors"; they build a model where the desired state is the equilibrium, prove AND/OR trees and a counter in it, and list open questions (arbitrary circuits, many copies of each monomer, designs with a real kinetic path) | new leaves: 1
- S6 | https://arxiv.org/pdf/2311.01383 (Economical routes to size-specific assembly of self-closing structures, Videbaek et al., 2024) | read in full: no (read abstract, introduction start and the whole conclusions section) | authors say: tubule assembly is plagued by off-target widths and twists from thermal fluctuation of curvature; more distinct components cure it, but growth slows as the number of colours rises, and cross-talk between components can stabilise wrong contacts | new leaves: 1
- S7 | https://arxiv.org/abs/1706.06965 (3D DNA origami crystals, Zhang et al., 2017) | read in full: no (abstract only) | open crystal of origami tensegrity triangles with gold particles of 20 nm placed inside | new leaves: 0 (supports leaf on DNA crystals)
- S8 | search summary only (bioRxiv: Robust nucleation control via crisscross polymerization of DNA slats; Multi-micron crisscross structures from combinatorially assembled DNA-origami slats; A computational framework for designing micron-scale crisscross DNA megastructures, 2026) | read in full: no (search summary) | summary says that as slat structures grow, parasitic interactions among slats can limit yield or cause aggregates; 7-nucleotide handles were needed on origami slats because 8 to 10 nucleotide handles gave unseeded assembly | new leaves: 1

Something a page overturned: I believed algorithmic DNA tile assembly had stalled at error rates of one to ten percent per tile. The search summary of a Caltech thesis says counters reaching 5 bits were built with much improved accuracy (not read in full; the host does not open). S3 says the stall is nucleation and growth errors at large scale, and that slats are the fix in the lab, but that no slat system has yet been shown to run a general program. So the open item is not "reduce tile errors" but "put real algorithms on the error-resistant slat platform".

## Value leaves
### V: Any program written for algorithmic tile assembly, compiled mechanically into slats so that it runs in the laboratory with the slats' resistance to unwanted starts and wrong attachments
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: nanofabrication researchers who want an assembly that carries out an algorithm (a counter, a pattern generator, a shape built from few part types) and a manufacturer who wants a few hundred part types to build a large patterned object
- state: stalled (tiles compute in principle and in toy experiments; large slat structures have been made, but only for simple patterns, never for a general program)
- worth: speculative: if a few hundred strands could grow any prescribed micrometre-scale pattern, it would be a universal nanopatterning method; unpriced
- model: designed (the abstract Tile Assembly Model and the abstract Slat Assembly Model are exact; kinetics are modelled)
- obstacles: tiles suffer unwanted starts and locked-in wrong attachments (S3, a physics-plus-design problem the authors treat as a design problem); slat systems are "more difficult to design and simulate" (S3, design); the new simulation proofs need 2c by 2c to 5c by 5c scale factors, which may be too many strands to build (design); parasitic slat interactions grow with size (S8, design, search summary)
- practice: crisscross slats grown from a seed give ribbons of several micrometres with almost no unseeded growth; patterns are drawn by choosing which slats to leave out, not by running a program
- math: a proved simulation with a small scale factor and a proved bound on the error rate per simulated tile as a function of c; the paper gives the first half
- mark: in source
- source: S3

### V: Molecular computation whose correct answer is the equilibrium state, so that no leak, no unseeded growth and no delicate timing are needed
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: builders of DNA circuits and tile systems who today fight leak and unwanted nucleation
- state: works at toy scale (single AND gates and trees of them on paper, a thermodynamic counter on paper; no laboratory demonstration of the full model)
- worth: speculative: removes the leading cause of error in both strand-displacement circuits and tile growth; unpriced
- model: designed (an exact combinatorial model with the strong-binding, dilute limit)
- obstacles: the proofs cover only trees of AND gates with exactly one copy of each part, not arbitrary circuits or realistic concentrations (S5, design, open); no known way to give such gates a kinetic path that also works in a test tube (S5, design); real strands have geometry the model ignores (S5, the authors chose this on purpose to get a stronger guarantee)
- practice: kinetic circuits are tuned by trial and error with long clamps on strands to cut leak; none carries a proof
- math: a theory of which monomer sets have a unique stable configuration, closed under composition; one result already says composition is open
- mark: in source
- source: S5

### V: Many-species assembly of shells, tubes and toroids with spatially varying curvature, at good yield without seeds or very slow cooling
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: makers of virus-like carriers and of photonic or mechanical metamaterials made from curved sheets
- state: works at toy scale (spheres, non-Platonic shells and a tubule shown; the toroid was observed but at low yield)
- worth: speculative: self-closing carriers of chosen size are what a vaccine or gene-delivery shell needs; unpriced
- model: designed (a graph of which parts bind plus binding angles; coarse-grained simulation checks angles)
- obstacles: kinetic deadlock and competing wrong polymorphs, named by the authors as the likely reasons for low toroid yield (S2, design); more part types slow growth, so the cure for polymorphs costs time (S6, design); cross-talk between species (S6, design); cost of staples, 8,000 to 36,000 US dollars for the toroid (S2, cost, partly design through reuse)
- practice: raise concentration about four times and cool half as fast (S2); seeded or staged assembly suggested but not done
- math: a theorem giving, for a target surface, the minimum number of species and an assembly order that cannot deadlock; S6 gives the minimum-species count for tubules only
- mark: in source
- source: S2, S6

### V: A design tool that predicts the folding yield and the dominant wrong products of a DNA origami before any strand is bought
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: every group that makes complex 3D origami; drug-carrier developers who need a reproducible product
- state: stalled (shape can be checked after folding by simulation; the folding process cannot be simulated from single strands)
- worth: speculative: each failed design costs a staple order and weeks; a yield predictor would make origami an engineering material; unpriced
- model: designed (strand sequences and crossover map); the energy model is fitted, so the prediction would be partly fitted
- obstacles: "minor design differences often lead to large variations in the assembly yield" and design "relies on researchers' intuition" (S1, design); the best model "is not efficient enough to simulate the entire assembly process from single strands" (S4, a computational design question); folding order and knots (S1, design)
- practice: trial and error with annealing ramps, gel and electron microscope checks
- math: a provable or well-approximated bound on yield from the crossover graph and the scaffold routing; a pathway model with a proved error bound against the fine model
- mark: in source
- source: S1, S4

### V: Large origami lattices tens of micrometres wide in which every unit cell holds a different, individually oriented set of parts (optical metasurfaces built by self-assembly)
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: optics and sensing makers; metasurfaces are now made by lithography, which cannot reconfigure single antennas
- state: works at toy scale (small lattices of repeated units; gold rods up to 50 nm, spheres up to 150 nm)
- worth: speculative: reconfigurable metasurfaces at visible light with addressability of single antennas; unpriced
- model: designed
- obstacles: a single scaffold limits size, and superorigami still has "restricted geometry, symmetry and size" (S1, design); super-cells need many distinct tiles that bind with high specificity yet form a lattice of tens of micrometres (S1, design); large metal particles do not hold well in the salt needed (S1, chemistry)
- practice: lattice of identical units by blunt-end, sticky-end or shape-complementary linking
- math: a lattice-with-decoration design rule that guarantees one global arrangement and bounds the defect rate; see also the slat leaf above
- mark: in source
- source: S1

### V: Single-strand and RNA nanostructures that fold as they are made inside living cells into a designed shape, including with proteins attached
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: cell and synthetic-biology labs wanting scaffolds, sensors and actuators built in the cell rather than added to it; speculative
- state: works at toy scale (single-strand origami folds in test tube and cell for small designs; protein-RNA hybrids not general)
- worth: speculative: genetically encoded nanomachines, a way to organise enzymes in cells; unpriced
- model: designed for shape; folding kinetics partly fitted
- obstacles: topological knots and wrong secondary structure of long single strands, handled by hand rules (parallel crossovers, 10-base domains, split into two halves) (S1, design); co-transcriptional folding order (S1, design and experiment); RNA is chemically unstable (S1, chemistry); protein folding is more complex than DNA assembly and needs cellular machinery (S1, physics/biology)
- practice: the three hand rules; screening by gel and microscopy
- math: a design procedure that guarantees a knot-free folding order for a target shape, in the time order in which the strand is made
- mark: in source
- source: S1

### V: DNA crystals that hold proteins at known positions so that X-ray diffraction gives their structures (Seeman's original goal, 1982)
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: structural biologists, in principle; speculative
- state: stalled (first crystal 2009, at 4 angstroms resolution; larger cavities gave 5.5 and 10 to 14 angstroms; origami crystals hosting 20 nanometre gold particles shown in 2017)
- worth: speculative: modest, since cryo-electron microscopy now solves most protein structures without crystals; unpriced
- model: designed
- obstacles: resolution falls as cavities grow, because the lattice is less rigid or less uniform (S1, design of rigid, porous, uniform lattices); no guest protein structure has been solved this way according to S1 (S1 does not say so outright; I infer this from its text and have not checked); a competing method now fills the need (S1 implicit; practice below)
- practice: cryo-electron microscopy and conventional crystallisation
- math: none seen
- mark: in source
- source: S1, S7

### V: Orthogonal sequence sets for thousands of origami slats or tiles in one pot, with proved worst-case cross-talk
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: builders of micrometre-scale DNA structures; also data-storage and sorting uses
- state: works at toy scale (hundreds of slats; 2026 preprint on design, known only from a search summary)
- worth: speculative: yield of any large structure is set by unwanted pairings; unpriced
- model: designed (sequence design against an energy model, which is fitted)
- obstacles: parasitic interactions grow with the number of components and can stop assembly or make aggregates (S8, summary, design); cross-talk in many-species systems (S6, design)
- practice: computer-screened sequence libraries and weak handles (7 nucleotides) tuned by experiment
- math: a code construction for strand sets with a provable minimum distance in the thermodynamic sense for hundreds to thousands of members, with limits on how many can exist
- mark: in source
- source: S8, S6

### V: Dynamic origami structures that switch or reconfigure in seconds, so that they can act as devices, not as slow demonstrations
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: nanophotonic and sensing makers; speculative
- state: works at toy scale (usual rate below 1 nanometre per minute; a chemically fuelled gold-particle walker 50 nm per second and an electrically driven rotor at up to 250 revolutions per minute were shown)
- worth: speculative: fast reconfigurable optics; unpriced
- model: designed for the states; fitted for the rates
- obstacles: strand-displacement kinetics set the rate (S1, chemistry, partly design); electrical and light drives work only for special designs (S1)
- practice: field, light and fuel drives chosen case by case
- math: none seen; the obstacle is rate constants, which a proof cannot change
- mark: in source
- source: S1

### V: A reproducible, characterised product: DNA carriers whose behaviour in blood, uptake and clearance can be predicted from the design
- topic: CHEM.nano.dna-nanotechnology-and-algorithmic-self
- wants: drug-delivery companies
- state: works at toy scale
- worth: speculative: pharmaceuticals; unpriced
- model: fitted
- obstacles: pharmacokinetics, distribution and clearance "need to be better characterized" (S1, experiment); cost and good-manufacturing-practice production (S1, cost). I record this to say plainly that it is mostly an experiment and cost problem, not a design problem
- practice: coatings (PEG-oligolysine) and cross-linking help stability
- math: none seen
- mark: in source
- source: S1

## Impressions
- The best new item is the slat compiler: theory has just shown that slats can do everything tiles can, and the laboratory has shown slats are robust, but nobody has put a general program on a slat system. This is a named gap between the model and what is built, and the model (aTAM and aSAM) is exact. A result that shrinks the scale factor and bounds error per simulated tile would be directly useful.
- The second is yield prediction for origami. Both S1 and S4 say outright that design is done by intuition and that the assembly process cannot be simulated at the fine level. A coarse model with a proved bound relative to the fine one is a mathematical object, and its absence stops everyone.
- The thermodynamic binding network is a design philosophy rather than a capability, and its proofs are still on paper. I include it because its authors give a sharp open list.
- The DNA crystal programme is a real stalled programme but its worth is low because cryo-electron microscopy took over; a result would not change that.
- Several leaves (dynamic speed, carrier pharmacology) are experiments or chemistry, not design; recorded plainly.
- My expectation that tile errors are the stopping problem was partly wrong; the field has moved to slats (S3).

## Not covered
DNA data storage and molecular computing circuits (other topics and notes); DNA brick structures and 3D brick assembly; the Caltech tile-assembly proofreading literature, whose host does not open; sensing and diagnostics with origami; folding-pathway experiments (the 2025 bioRxiv paper on origami folding dynamics, seen only as a title). I read no page in full; each is partly read as listed.
