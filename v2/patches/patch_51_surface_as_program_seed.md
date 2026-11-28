# Patch 51 (seeded wide): a surface as a program

Written 28 November 2026 by patch worker L (Opus), in the form of patch 5.

**Seed:** in bottom-up fabrication the pattern already on a surface decides what binds, grows or is removed next, so a process is a program that the surface runs, and a pattern of binding sites is a code that the arriving parts read. The question asked of each value: where does a capability fail because the surface's "program" or "code" is too weak, and what object (a code, a compiler, a dosing rule) would make it strong enough? Leaves read in full: RP-180 (Costas arrays: grids in which every displacement between marked points is distinct, so the pattern matches itself at only one offset; used in sonar), the binary sequences with ideal correlation leaf of `MATH.discrete.result.md` (no Barker sequence beyond length 13), RP-313 (Wang tiles), the kinetic proofreading leaf RP-2380, and the symmetry rule for unidirectional epitaxy (read for patch 48).

**Values read in full (eight, from four topics):** area-selective deposition with selectivity worked out from the inhibitor design (V-804); a multi-step patterning plan with bounded edge-placement error (V-811); DNA origami and molecular components placed on a chip at scale with positions checked by design (V-193); compiling a nanoscale layout into a fabrication sequence (V-194); atom-scale circuits laid out around surface defects; cheap pattern copying by nanoimprint; a guide pattern and anneal plan for block copolymers in which every defect can anneal out; self-replicating colloidal structures.

**Method:** three web searches and four arXiv queries, summaries only. Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine.

## Candidates, in my order

### L-11. Shape codes: one-step placement of many different molecular parts on a chip, each into its own site, by a family of site shapes that each part fits in only one way

- **Where it came from:** V-193 read against RP-180. DNA origami placement (Kershner and coauthors, 2009; Gopinath and coauthors, 2016 and 2021) puts a flat DNA shape onto a lithographically drawn site of the same shape; the binding is non-specific (the origami sticks to treated silicon oxide wherever it touches), so position and rotation come from shape alone, and shapes with a single best fit give absolute orientation within about 3 degrees. Every placement step so far uses one origami type, because a site cannot tell two shapes apart except by geometry. That is exactly the setting of codes with ideal correlation: a Costas array is a pattern that overlaps itself fully at one offset and little at every other; what is needed is a *family* of shapes, each overlapping its own site fully at one placement and every other site (and every other placement) by a stated smaller amount.
- **Capability:** many different molecular devices (emitters, sensors, DNA-templated circuits, later perhaps qubit hosts) placed on a wafer in one deposition, each at its own site and orientation, with no serial steps. Today heterogeneous placement means repeated lithography and deposition rounds, each with a yield loss.
- **Model:** designed: the shapes (polygons at the resolution of DNA origami, a few nanometres), the site shapes, and an energy proportional to contact area; tolerance from lithography (site edge roughness) and from origami flexibility.
- **Failure:** inside the model: with naive shapes, a small part fits inside a big site, a rotated part fits partly in a wrong site, and a part can straddle two sites. The search found no attempt at more than one type in one step.
- **Target:** (a) a family of k shapes of bounded size, with sites, such that for every i ≠ j and every rigid placement the overlap of shape i with site j is at most (1 − m) of shape i's area, and shape i's best overlap with its own site is unique up to the stated tolerance; (b) the largest k achievable for a given site size, feature resolution and margin m (upper bound by a packing or volume argument, lower bound by an explicit construction, for instance from Costas-type or algebraic designs on a grid); (c) the resulting placement yield under a binding model, using the margin m as the energy gap. The object is a new kind of code in which the alphabet is shapes and the distance is non-overlap.
- **Search result:** single-type placement with unique orientation is mature (95 percent single occupancy in 2009; absolute orientation 2018 to 2021); upright placement of several 3D shapes was reported in 2023, and up to seven origami of one type were placed in one cavity (2016). I found nothing on one-step placement of several distinct types and nothing treating site shapes as a code.
- **Worth:** speculative. It turns DNA origami placement from a one-component technique into a heterogeneous integration method, which is what makes it a chip technology. The owner's strong grade for programmed assembly from parts needing one bond (L-086) is the closest precedent; here the "bond" is shape.
- **Weak point:** large-scale origami placement is limited today by cost and wafer-level process maturity (source of V-193), and a shape code may need sites larger than the parts' useful area. Partial binding and kinetic trapping in wrong sites are physics that the overlap model only approximates.
- **Kin:** V-193, RP-180, L-086, L-077 (many different parts with high yield), L-004.

### L-12. A compiler for self-aligned fabrication: which multi-material patterns can be made from one lithographic pattern by a sequence of selective deposition, conformal coating and directional etch, and the shortest sequence

- **Where it came from:** V-811 and V-194 read against the seed. A conformal coating of thickness t grows every surface outwards by t (in geometry, a dilation); a directional etch removes material straight down (an erosion along one axis); a selective deposition or etch acts on only one material. Self-aligned double and quadruple patterning, which chips use today, are short programs in this instruction set; each new self-aligned flow is designed by hand (V-811 says "each is custom").
- **Capability:** turning a target device layout (for example a gate-all-around transistor stack or a 3D memory cell) into a fabrication sequence with one lithography step and all later layers aligned by chemistry, with the edge-placement error of the result bounded from per-step tolerances.
- **Model:** designed: an instruction set of geometric operations on labelled regions, each with a tolerance.
- **Failure:** inside the model: no general method says whether a target is reachable from a given starting pattern, or with how few steps; error bounds are worked out per flow.
- **Target:** (a) a characterisation of the patterns reachable from a given initial pattern by the instruction set (at least in two dimensions and for layered three-dimensional stacks); (b) a compiler that finds a shortest sequence when one exists, with a hardness result if the general problem is hard; (c) an error calculus in which each operation's tolerance propagates to a worst-case edge-placement error, so the compiler can minimise error rather than step count.
- **Search result:** nothing on arXiv for self-aligned process synthesis. From memory: layout decomposition for self-aligned double patterning is an established electronic-design topic (with hardness results), voxel-based process emulators simulate flows forward, and automatic synthesis of micro-electromechanical fabrication processes was studied in the 1990s (Hasanuzzaman and Mastrangelo). The inverse problem with selective operations and an error calculus I did not find.
- **Worth:** speculative. Fewer lithography steps at sub-10-nanometre dimensions is the stated motive for area-selective deposition (V-804).
- **Weak point:** patch 18 set aside the error half of this (V-811) because process engineers control error by monitoring; the compiler half may be considered undone engineering work.
- **Kin:** V-811, V-194, V-804, L-151 and L-153 (support-free printing, also a reachability question for a fabrication instruction set).

### L-13. An inhibitor recipe (a mixture of molecule sizes and a dosing order) that provably leaves no gap a precursor can land in, for area-selective deposition

- **Where it came from:** V-804's math line (a bound on the fraction of unprotected sites, hence on mis-nucleation per area) read against the seed. Inhibitor molecules land at random and stay where they land, the process mathematicians call random sequential adsorption: it stops at a "jammed" coverage that always leaves gaps (for equal disks, about 55 percent coverage, a classical number from memory). A gap larger than a precursor molecule is a nucleation site on the surface meant to stay bare. A second, smaller inhibitor dosed afterwards fills the gaps the first left; repeated deposition-and-etch cycles then remove what nucleates anyway, which is kinetic proofreading (RP-2380) in a deposition tool.
- **Capability:** layers that grow only where intended with defect densities low enough for chip patterning, from an inhibitor design worked out on paper.
- **Model:** designed in part: molecule footprints, dosing order and doses, cycle schedule; the surface's site distribution is fitted (amorphous oxide).
- **Failure:** inside the model: the jammed packing of one inhibitor leaves gaps of a definite size distribution, so a single-molecule recipe has a floor on mis-nucleation.
- **Target:** for a stated surface site model and precursor size, the smallest set of inhibitor sizes and a dosing order for which the expected area of gaps larger than the precursor falls below a target, with a proof from random-sequential-adsorption theory; and the number of deposition-etch cycles needed for a final defect density, given nucleation delay statistics.
- **Search result:** partly done as analysis. A 2022 study uses random sequential adsorption to relate inhibitor size, shape and diffusion to a gap-size statistic and validated it on silica; other work reports gaps up to about 0.45 nanometre in radius for one inhibitor, and denser layers from two coexisting adsorption configurations; a 2026 preprint adds reaction energetics with machine learning. I found no design of mixtures or dosing sequences with a proved gap bound.
- **Worth:** modest; a design rule inside a chemistry that also depends on reaction energetics the model does not cover.
- **Weak point:** the value leaf's source names "minimal differences in reaction mechanisms" between surfaces as the main stop, which is chemistry; and the "spend energy to buy accuracy" part repeats an earlier seed.
- **Kin:** V-804, RP-2380, L-179 (selectivity beyond the energy-gap limit), L-180.

## Considered and not written up

- **Atom-scale circuits laid out around the defects of the starting surface:** the same object as compiling around a defect map (L-037, L-064, L-079).
- **Nanoimprint copies whose defects do not accumulate over generations of masks:** the sources blame particles and mask life (patch 18 reached the same verdict).
- **Self-replicating colloidal patterns (a surface pattern that copies itself):** the copier with a proved error rate is L-118's object.
- **Block copolymer guide patterns in which every defect can anneal out:** held as L-123.
- **Placement codes using DNA sequence instead of shape (sites carrying specific single strands):** possible in principle and would make the code much larger, but surface chemistry for sequence-specific sites at wafer scale is laboratory work; the shape code is the version that runs on the existing process.

## What I noticed

- The seed worked best where the surface really is the only carrier of information (non-specific origami binding), which made a coding question appear (L-11). Where chemistry also carries information (inhibitors, reaction selectivity), the candidates are weaker because a fitted model sits in the middle.
- L-11 needed a mathematics leaf from sonar (Costas arrays); the repeated lesson of earlier patches holds.
- V-811 and V-194, two value leaves about compiling fabrication flows, have no link; L-12 now joins them.

## Sources for the searches

- https://pmc.ncbi.nlm.nih.gov/articles/PMC7616159 , https://resolver.caltech.edu/CaltechAUTHORS:20091030-134732940 , https://arxiv.org/pdf/1808.04544 , https://pubmed.ncbi.nlm.nih.gov/27398616/ , https://www.researchsquare.com/article/rs-2471674/latest.pdf , https://authors.library.caltech.edu/records/5fh7j-w1y48/preview/abd6179_Gopinath_SM.pdf , https://www2.eecs.berkeley.edu/Pubs/TechRpts/2025/EECS-2025-76.html (DNA origami placement; search summary)
- https://research.tue.nl/en/publications/packing-of-inhibitor-molecules-during-area-selective-atomic-layer/ , https://pmc.ncbi.nlm.nih.gov/articles/PMC8935369 , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10061919/ , https://arxiv.org/pdf/2610.22911 , https://arxiv.org/pdf/1901.02963 (inhibitor packing and random sequential adsorption; search summary)
- arXiv queries on self-aligned patterning synthesis and process morphology (no relevant hits)
