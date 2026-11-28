# Patch 61 (random wide): fourteen leaves drawn at random from today's chemistry single-topic notes

Written 28 November 2026 by patch worker N (Opus), in the form of patch 5.

**Draw:** all `### V:` and `### R:` headings in the 88 single-topic chemistry notes (`v2/notes/CHEM.<subfield>.<topic>.value2.md` and `.result.md`, all written 28 November), 1,220 leaves in all; `random.seed(61)` then `random.sample(leaves, 14)` in Python. Every drawn section was read in full.

**The fourteen:**
1. R: parabolic growth of template replicators and the strand-separation problem (RP-2381, polymer sequence control).
2. V: designing a molecule so its crystal packs in a wanted way, by running structure prediction backwards (crystal structure prediction).
3. V: a table of how every pair of solid precursors reacts, built by autonomous labs (inorganic synthesis).
4. V: a reasoned decision whether a predicted zeolite framework can be made at all (porous materials).
5. R: Mullins-Sekerka instability of diffusion-limited growth fronts, applied to 2D islands (RP-2288, 2D materials).
6. R: a structure-targeted synthesis loop for gold nanoparticles scored by scattering (nanoparticle synthesis).
7. R, open: a transfer or stacking process with a guarantee on interface cleanliness and twist homogeneity (RP-2289, 2D materials).
8. V: a validation protocol for spectral models that predicts performance on a new instrument or batch (chemometrics).
9. R: polyolefin depolymerisation yields and the thermodynamic ceiling (polymer recycling).
10. R: geometric expressivity of message-passing networks for interatomic potentials (machine-learned potentials).
11. R, open: a theory of scaling laws for interatomic potentials (machine-learned potentials).
12. R, open: the best estimator and array design for single-particle nanomechanical mass sensing (mass spectrometry).
13. V: an experimental phase-diagram map that stops with a stated chance of having missed no region (thermodynamics).
14. R: the Zimm model with preaveraged hydrodynamics and the missing error bound (polymer physics).

**Method:** one web search and one free arXiv query, summaries and titles only. Nothing is verified by one search. Worth statements are guesses. Statements marked "from memory" are mine.

**Yield:** two candidates from fourteen leaves, both modest. Nine leaves gave nothing (organisational, estimation-theoretic, or theory of machine learning with no designed object in view). The one real coincidence in the draw is two leaves from the same 2D-materials note that fit together (5 and 7).

## Candidates, in my order

### N-13. Clean van der Waals stacks by a front that stays straight: a lamination speed law from the Mullins-Sekerka criterion, under which the advancing contact line sweeps every contaminant out

- **Where it came from:** leaves 5 and 7 together. Leaf 7 says trapped contaminants segregate into bubbles, clean regions are tens of micrometres at most in a three-layer stack and shrink with every added layer, and that what is missing is a quantitative model giving the stack size above which the clean fraction is guaranteed. The search found that practice already uses a slowly advancing contact front at about 110 degrees Celsius, so that mobile contaminants (likely water) diffuse ahead of the front, and inclined or lens-shaped stamps that sweep in one direction. Leaf 5 supplies the missing physics: a front that pushes a diffusing species ahead of it is exactly the setting of the Mullins-Sekerka instability (and of constitutional supercooling in directional solidification, from memory): above a critical speed, or above a critical front width, a flat front breaks into fingers, and fingers close around pockets, which become trapped bubbles.
- **Capability:** many-layer van der Waals stacks (heterostructure devices, moiré stacks) with clean interfaces over whole devices or wafers, instead of tens of micrometres.
- **Model:** designed process: front speed, temperature, stamp geometry; with measured inputs: contaminant diffusivity along the interface, adhesion energy (which acts as the line tension of the front), and the amount of contaminant per area.
- **Failure:** inside the model. The swept contaminant piles up ahead of the front; the pile grows with distance swept; a fast or wide front becomes unstable and traps pockets. Today the speed is chosen by experience.
- **Target:** (a) the linear stability threshold of the contact front as a function of speed, front curvature, diffusivity, adhesion energy and accumulated contaminant (a Mullins-Sekerka-type dispersion relation for a peeling front); (b) a schedule (speed decreasing as the pile grows, or periodic "venting" edges) that keeps the front stable over a stated sweep length, giving the guaranteed clean area per stack and how it shrinks with layer count; (c) the stamp shape (front curvature) that maximises clean area for a given time.
- **Search result:** the front-sweeping practice is published (2016 hot pick-up; 2019 lens-shaped stamps; 2023 polymer-free membranes; 2026 mica-based assembly); I found no stability analysis of the contact front.
- **Worth:** speculative. The leaf calls interface cleanliness and twist homogeneity the open manufacturing problems of the field.
- **Weak point:** practitioners already get clean areas by slow sweeping, so testing may deliver much of the benefit; contaminant pinning at surface steps (leaf 7 says pinning replaces segregation on a non-flat surface) is outside the model.
- **Kin:** RP-2288, RP-2289, V-622, N-10 (twist fixed by topology, the other half of leaf 7).

### N-14. Exponential copying without enzymes for synthetic sequence polymers: a drive protocol and block design that beat parabolic growth with a stated error per position

- **Where it came from:** leaf 1. A template that copies itself as a stable duplex grows parabolically (rate proportional to the square root of concentration), because the duplex does not separate; the leaf says exponential growth with controlled error for long chains needs a chemistry with a proved route to strand separation. Read with N-1 (patch 57), which designs the register of block binding: the same block design has to bind strongly enough to copy correctly and weakly enough that the finished copy lets go. Ligation joins blocks into one strand and so makes the product duplex more stable than the block complex, which is the root of the problem (product inhibition, from memory).
- **Capability:** enzyme-free replication of synthetic information polymers (the step after N-1's template copying), giving amplification of a sequence-defined material from one template.
- **Model:** designed: block length, contact energies, number of blocks per template, and a driven environment (temperature cycling or a strand-displacement fuel).
- **Failure:** inside the model: strong binding gives fidelity and parabolic growth; weak binding gives separation and errors.
- **Target:** for templates of n blocks with m contacts each, under a periodic temperature drive, the best achievable trade-off between growth rate per cycle and error per position, a block design and drive that reach it, and a proof that exponential growth is reached above a stated drive amplitude.
- **Search result:** origin-of-life modelling of templated ligation is active (cooperative ligation 2018; kinetic proofreading inherited in ligation-based replication, experimental, 2025; onset of autocatalysis 2014), for nucleic acids. Nothing found for synthetic two-letter polymers, but the nucleic-acid theory may carry over directly, so the missing part may be modest.
- **Worth and weak point:** speculative and partly in print; the chemistry of fast, clean ligation for synthetic blocks is laboratory work.
- **Kin:** RP-2381, V-838, N-1, L-118, L-125.

## Considered and not written up

- **Inverse crystal packing (leaf 2) with a certified count of competing packings:** the target is close to the held certified floor under all packings (L-190) and the unique-product certificates (L-030).
- **Zeolite synthesisability (leaf 4):** a computable obstruction would be welcome, but no leaf in the draw suggested one; L-196 (reaching a hard crystal through an easy parent) is the nearest held idea.
- **Phase-diagram stopping rule (leaf 13):** a guarantee needs an assumption on region size; thermodynamic topology (adjacent regions differ by one phase) constrains but does not rule out a missed narrow region.
- **Nanomechanical mass-sensing arrays (leaf 12):** a Cramér-Rao bound for a working instrument; estimation theory, not a new object.
- **Scaling laws and expressivity of interatomic potentials (leaves 10, 11):** theory of machine learning, outside the designed-system test.
- **Leaves 3, 6, 8, 9, 14:** organisational (3, 8), already closed-loop empirical (6), a thermodynamic bound that is textbook (9), an approximation error bound (14).

## What I noticed

- The random draw gave the usual low yield (two modest candidates from fourteen). The only productive coincidence was two leaves from one note that the note's author had not linked: a known instability and an open manufacturing problem that is that instability in disguise.
- Three of fourteen leaves were open results with a named missing object, all in topics written in the last pass, so the single-topic notes are rich in open statements; but most are estimation or validation questions rather than constructions.

## Sources for the searches

- https://arxiv.org/pdf/2308.13484 (ultra-clean assembly of van der Waals heterostructures), https://doi.org/10.1038/s41928-023-01075-y , https://arxiv.org/pdf/1605.02334 (hot pick-up), https://arxiv.org/pdf/1904.13047 (lens-shaped stamps, bubble-free), https://arxiv.org/pdf/2604.12264 (mica-based assembly), https://arxiv.org/pdf/1712.04035 (review); search summary only
- arXiv titles: "Cooperative ligation breaks sequence symmetry and stabilizes early molecular replication" (2018), "Experimental demonstration of kinetic proofreading inherited in ligation-based information replication" (2025), "Onset of autocatalysis of information-coding polymers" (2014)
