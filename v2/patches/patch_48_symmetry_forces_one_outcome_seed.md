# Patch 48 (seeded wide): symmetry and shape that leave only one outcome

Written 28 November 2026 by patch worker L (Opus), in the form of patch 5.

**Seed:** a symmetry, or a shape, as a constraint that does design work: it decides how many variants of a structure can form, and a designer who breaks it (or exploits it) on purpose can leave exactly one. Leaves read in full: RP-312 (the "hat" and "spectre" tiles: a single shape that can tile the plane only non-periodically), RP-313 (Wang tiles: tiling is undecidable because tilings simulate computation), RP-1422 (lowering the symmetry of patchy particles removes competing structures and raises yield, simulation only), the symmetry rule for unidirectional epitaxy in `CHEM.nano.two-dimensional-materials.result.md` (a substrate whose symmetry is lowered by steps leaves one orientation of a growing monolayer, giving wafer-scale single crystals), the leaf "symmetry labels constrain but do not determine a structure" in `CHEM.materials.crystal-structure-prediction.result.md`, and the leaf on symmetry match in coupled rotary motors in `CHEM.nano.molecular-machines-and-motors.result.md`.

**Values read in full (ten, from five subfields):** the icosahedral quasicrystal from programmed particles (V-816); colloidal assemblies that compute while they grow; patchy particles with exact patch number made by the gram (V-819); the design method returning particle, recipe and cooling protocol together (V-813); magic-angle twisted devices made on demand; a computable test of whether a predicted 2D crystal can be grown; choosing an additive, template or surface that forces one crystal form; synthesis recipes that transfer between laboratories (V-578); nanotube logic from four-nines-pure tubes; the 3D photonic crystal with a complete band gap (V-342).

**Method:** one web search and four arXiv queries (abstracts only, no page opened). Nothing is verified. Worth statements are guesses.

**Yield:** low. Two candidates, both mid at best. The epitaxy idea, which looked like the strongest at the start, turned out to be largely done (see "considered").

## Candidates, in my order

### L-4. A set of programmable particles and a seed from which an icosahedral quasicrystal grows by local attachment with no errors, with a proved error rate under thermal mistakes

- **Where it came from:** RP-312 and RP-313 read against V-816. A quasicrystal is the extreme case of "shape decides the outcome": matching rules on a few tile shapes force a structure with no repeating unit. The classical obstacle is that matching rules guarantee that a *finished* tiling is perfect, not that *growth* reaches one: a locally legal attachment can lead into a dead end found only much later. For the two-dimensional Penrose tiling, Onoda and Steinhardt (1988, from memory) found growth rules that work from a special seed defect; the search found a 2007 paper (Jeong, Phys. Rev. Lett.) growing a perfect *decagonal* quasicrystal (periodic in one direction) layer by layer with local rules. The value leaf says no three-dimensional icosahedral quasicrystal has been assembled from programmed particles; a 2024 preprint (Pinto, Šulc and coauthors) gives automated designs for icosahedral DNA-origami building blocks that assemble the target in simulation.
- **Capability:** a material aperiodic in all three directions, built by self-assembly from a small number of designed particle types, with the near-isotropic band gaps that aperiodic photonic structures can have.
- **Model:** designed: particle types, which faces bind which, binding strengths, temperature and a seed. The same abstraction as algorithmic tile assembly, which the owner grades highest.
- **Failure:** inside the model: dead-end attachments and competing periodic approximants; the value leaf says the current satisfiability design gives candidates, not a proof of the whole growth.
- **Target:** (a) a finite set of particle types with face-matching rules and a seed such that every sequence of locally legal attachments yields the perfect icosahedral structure (deterministic local growth in three dimensions); (b) the fewest types for which this holds; (c) under a kinetic model with attachment error rate e, a proofreading construction (in the spirit of tile proofreading) with error per particle falling exponentially in a redundancy parameter. Or a proof that no finite local rule set grows an icosahedral quasicrystal deterministically, which would explain why nature's quasicrystals carry phason defects.
- **Search result:** decagonal local growth is done (2007); icosahedral DNA-origami designs exist in simulation (2024); I found no deterministic local growth rule for the icosahedral case and no error-rate result. Openness needs a dated check, because tile assembly is a field where machine-found results are appearing.
- **Worth:** speculative. The application (isotropic band gaps) needs high refractive-index contrast that DNA and polymer structures lack, so the use would be as a template. The mathematical object is clean and is the owner's model case (self-assembly with a proved error rate) asked of the hardest known target.
- **Weak point:** the value of an icosahedral quasicrystal is unpriced and mainly scientific; it may read as "very similar to prior ideas" (tile assembly).
- **Kin:** L-001, L-086, L-175 (tile assembly with error rates and compilation to slats), RP-312, RP-313, V-816.

### L-5. How much symmetry a finite self-assembled target can keep: a trade-off between the number of part types and the number of competing structures, with a construction at the optimum

- **Where it came from:** RP-1422 read against V-819 and V-813. Symmetry cuts the number of distinct parts (a virus shell of 60 identical units is the classical case), but it also multiplies the wrong structures the same parts can form, which is why lowering the patch symmetry raised yield in simulation. The leaf names what is missing: "a count of competing structures as a function of symmetry that could be proved".
- **Capability:** shells, cages and finite clusters from the fewest particle or protein types that still form only the target.
- **Model:** designed: particle types, patch positions and specificities, target structure and its symmetry group.
- **Failure:** inside the model: competing closed structures built from the same bonds.
- **Target:** for a target with symmetry group G built from parts on k orbits, a lower bound on the number of part types (or bond colours) needed for the target to be the unique structure that satisfies every bond, as a function of G and the target's graph, and a construction that breaks the symmetry at minimal cost (for example, one chiral or polar patch per part). A clean first case: polyhedral shells with icosahedral, octahedral and tetrahedral symmetry.
- **Search result:** no search of its own. The leaf's source (arXiv 2304.06390) is simulation evidence; L-004 holds the general "fewest types for a unique product" question.
- **Worth:** modest; it sharpens L-004 rather than opening a new capability.
- **Weak point:** close to L-004, which the owner graded "interesting"; may be undone work.
- **Kin:** L-004, L-124, RP-1422.

## Considered and not written up

- **A rule that picks, for any film material, the substrate cut and step direction that leave one orientation (twin-free single-crystal wafers of any 2D or polar material):** largely done. The search found a 2020 framework (Dong, Zhang, Dai, Ding) stating that islands can all align only if the substrate's symmetry group is a subgroup of the film's, a step-edge theory that predicted all measured hexagonal boron nitride alignments on eight high-index copper surfaces, and a 2023 rule about the timing of nucleation and step formation that extends across several dichalcogenides. What remains is screening, which is routine work.
- **Twist angles locked by symmetry instead of set by hand:** angles fixed by symmetry (0 and 30 degrees) are stationary points of the interlayer energy and so can be locked, and lattice mismatch at a locked angle already gives moiré flat bands in aligned dichalcogenide heterobilayers. Practice has this.
- **Chirality-pure nanotubes from templates whose symmetry admits one tube type:** the stops named in the value leaf are purity economics and placement; template growth is laboratory chemistry.
- **Disordered "hyperuniform" templates made by cyclically shearing a suspension** (the open random-organisation leaf in `CHEM.soft.colloids-and-suspensions.result.md`), as templates for isotropic band-gap materials: the band gap needs high contrast, and the seed is a time programme, already used in patch 37.
- **Quasisymmetric stellarators ("a hidden symmetry that does the confining"):** the open existence question RP-1299 (can a non-axisymmetric field be exactly quasisymmetric in a volume?) is in the tree with no link, as far as `links.csv` shows. It is outside my territory and in a field the owner may count as a big-industry control system, so I leave it to the coordinator.

## What I noticed

- Symmetry rules are well absorbed into practice wherever a product exists (epitaxy, twisted heterobilayers). What is left is where growth, not the final structure, is the problem: L-4 asks whether local growth can respect a global constraint that has no repeating unit.
- This seed was weaker than "a defect as a carrier" in patch 47. A symmetry argument says what is allowed, not what happens, so it rarely becomes the missing piece by itself.

## Sources for the searches

- arXiv abstracts: "Growing perfect decagonal quasicrystals by local rules" (Jeong, Phys. Rev. Lett. 98, 135501, 2007); "Automating blueprints for colloidal quasicrystal assembly" (2024)
- https://arxiv.org/pdf/2512.21833v1 , https://pmc.ncbi.nlm.nih.gov/articles/PMC9898269 , https://www.nature.com/articles/s41467-022-29451-w.pdf , https://www.nature.com/articles/s41467-023-36286-6.pdf , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7672100/ , https://www.ornl.gov/publication/step-engineering-nucleation-and-domain-orientation-control-wse2-epitaxy-c-plane (search summaries on unidirectional epitaxy)
