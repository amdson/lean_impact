# Patch 39 (same-topic pairs): open results that are what a chemistry capability lacks

Written 28 November 2026 by patch worker J (Opus), in the form of patch 30.

**Form:** for six topics that have both a single-topic result note and a value note (crystal-structure prediction, block copolymers, nanoparticle synthesis, molecular programming, polymer recycling, two-dimensional materials), I listed every open or partial result leaf (about 75) and every value leaf (about 75) from the csv files, and paired those where the open result is what the capability lacks. For every pair kept I read the full value section in the note and the full result row (statement, detail, source). I added one pair across topics (molecular programming results with a DNA-nanotechnology value) because the fit was exact.

**What was read in full:** the leaf rows listed above; the value sections of V-795, V-1356, V-1355, V-1323, V-1366, V-613 and V-1195; the result rows RP-1357, RP-373, RP-1383, RP-1384, RP-2314, RP-2309, RP-2256, RP-2266, RP-1436, RP-1437, RP-1396 and RP-2073. **Not read:** the papers behind them, except arXiv abstracts for three thermodynamic-binding-network papers.

**Method:** one web search and three arXiv queries (one returned nothing). Each "open" is on the word of the worker who wrote the leaf. Nothing is verified. Ratings are mine.

## Pairs, in my order

### J-8. Molecular computation whose answer is the equilibrium: a composition theorem for thermodynamic binding networks with a margin, and a kinetic route that reaches it

- **Value leaf:** V-795 (molecular computation whose correct answer is the equilibrium state, so no leak, no unseeded growth and no delicate timing). **Result leaves:** RP-1357 (proven: AND and OR formulas and a binary counter whose favoured states are exactly the outputs, in the thermodynamic binding network model, where only the number of bonds and the number of separate complexes count), RP-373 (universal but costly encodings), RP-1384 (open: a model of computation where reverse reactions always occur and the right answer is merely favoured), RP-1383 (open: the trap-reaction conjecture for reverse-robust networks).
- **Capability:** molecular circuits and assemblies that cannot leak, because the wrong answer is not where the system wants to go: diagnostics that work at room temperature without timing, and computation by assembly that tolerates any order of mixing.
- **Model:** designed (an exact combinatorial model in the strong-binding, dilute limit; the owner's favoured kind).
- **Failure:** inside the model. The proofs cover trees of AND gates with one copy of each part; the value note says "one result already says composition is open"; no gate has a kinetic path that also works in a test tube; the stable configuration is hard to compute (integer programming is used, arXiv 2011.10677).
- **Target:** a construction of arbitrary Boolean circuits (with fan-out) from monomers whose unique stable configuration encodes the output, with an energy-entropy gap to every wrong configuration that grows with a design parameter (so that the wrong answer is exponentially rare at realistic concentrations, the "favourability" notion of RP-1384), monomer count polynomial in circuit size, and a stated kinetic path (for example by the programmable barriers of Breik and co-workers) along which no trap forms.
- **Search result:** one arXiv query plus abstracts. The line is active and small: programmable kinetic barriers from the model's own driving forces (arXiv 1810.12889, 2018); a thermodynamic amplifier with exactly one stable state before and after adding one analyte molecule, and a doubly exponential upper bound on amplification (arXiv 2307.01550, 2023); scalable enumeration of the polymers that matter for equilibrium concentrations (arXiv 2608.21370, June 2026). I found no composition theorem for general circuits with a margin.
- **My rating:** mid-high. A designed model, a missing construction, and a capability (leak-free molecular logic) that does not work; the weak point is that real strands have geometry the model ignores on purpose, and the field is small enough that a 2026 result may already exist (openness needs re-checking).
- **Kin:** L-003 (leak trade-off for strand-displacement circuits), J-1 (a temperature program could serve as the kinetic route), L-175.

### J-9. A building-block library for plastics such that any mixed bale can be taken apart: the fewest block types and cleavage chemistries, with a purity bound from per-catalyst selectivity

- **Value leaf:** V-1356 (a small library of building blocks from which many plastic products are made, so any mixed bale can be separated and rebuilt; shown at gram scale for two block types, 91.7 and 92 percent). **Result leaf:** RP-2314 (open: for k polymer types depolymerised by selective catalysts in sequence, a bound relating per-catalyst selectivity to the purity of every monomer stream, and the library needed so any mixture can be separated), with RP-422 (cascades of imperfect separators reach any purity with bounded flow).
- **Capability:** recycling in which mixing does no harm, by design rather than sorting.
- **Model:** designed (which blocks, which cleavable links, which catalysts cut which links with stated selectivity).
- **Failure:** inside the model for the design half: nobody knows how many block types and orthogonal cleavage chemistries a library needs, or how the purity of each recovered block falls as the number of products grows. The chemistry half (catalyst sensitivity to additives) is outside.
- **Target:** a combinatorial design: a set of b block types and c cleavage chemistries with stated cross-selectivity, such that any mixture of products built from them is resolved into b streams each of purity at least a stated function of the selectivity and the cascade depth; the smallest c for a given b, and the property range the library can span.
- **Search result:** none run (I spent the search on J-10 and J-8).
- **My rating:** mid-low. A real design object in a designed system, but the value depends on many manufacturers adopting one library, which the owner marks down.
- **Kin:** RP-422, V-1355 (weak links in polyolefins), L-101 (one plumbing fabric for many flowsheets, the same "universal library" shape).

### J-10. The reachable size distributions of a single-clock growth model, and the feed that reaches each one

- **Value leaf:** V-1323 (a monomer feed schedule, computed from the growth model, that gives a chosen size distribution narrower than burst nucleation gives). **Result leaves:** RP-2256 (open: optimal feed given the exact transport solution with a single clock, the integral of monomer concentration), RP-2266 (open: a reactor control law with proved narrowing including mixing time).
- **Capability:** nanoparticles of a chosen size distribution, including shapes no constant feed gives.
- **Model:** fitted growth model; the feed is designed.
- **Failure:** inside the model the problem is a one-dimensional control problem; the note says existence, form and the narrowest reachable width are unknown.
- **Target:** because every particle grows on the same clock, the final distribution is fixed by the nucleation history measured on that clock; so the reachable set should be characterisable exactly (which nucleation histories the monomer balance allows), with the feed obtained by inversion and the narrowest width as a closed-form bound. My reasoning, unchecked.
- **Search result:** one web search. Largely done numerically: a 2026 open-access paper (Reaction Chemistry and Engineering, Gilch and co-workers) optimises the time-varying precursor inflow against a population balance model with the exact method of moments and reports about 99 percent of particles within 10 percent of the target size against about 77 percent for the best constant feed. Periodic monomer injection was reported in 2005. The exact reachable-set statement was not found.
- **My rating:** low. The benefit is mostly delivered by numerical optimisation already, on a fitted model, and the shape is close to L-167 (feed programme for a chain-length distribution).
- **Kin:** L-167, RP-2264.

### J-11. A certified blend window where the Laves C15 phase of block copolymer domains is stable, as a route to diamond-lattice photonic crystals

- **Value leaf:** V-1366 (a self-assembled diamond-lattice photonic crystal from the Laves C15 packing of block copolymer domains; stalled). **Result leaves:** RP-1437 (open: a rigorous ordering of the free energies of competing network and sphere phases, or a computer-assisted proof of the stable one), with RP-408 (partial: minimisers in a prescribed symmetry class can be computed with rigorous error bounds) and RP-1436 (the medial strong-segregation theory explains why gyroid beats diamond).
- **Capability:** cheap, large-area photonic crystals with a complete band gap from a polymer melt.
- **Model:** self-consistent field theory is a fitted mean-field model of a designed molecule (architecture, blend ratio).
- **Failure:** the source says C14 and C15 can be stabilised in blends in calculation but have not been found stable in diblock melts; the calculation compares a finite list of candidates, so a phase not on the list can win.
- **Target:** a computer-assisted proof, within self-consistent field theory for a stated blend, that C15 is the global minimiser over a window of composition, with margin against every candidate in a complete list of sphere packings, and the window's location as a design rule.
- **Search result:** none run.
- **My rating:** low-mid. It certifies a prediction rather than making something new; the material route is limited by kinetic access and by weak optical contrast (from memory), both outside the theorem.
- **Kin:** L-169 (global-minimum certificate for a target morphology, same family), RP-1439.

### J-12. Chemical networks that learn in the test tube: a bound on what a driven, thermodynamically consistent network of n reactions can compute, and a learning rule that reaches it

- **Value leaf:** V-613 (chemical neural networks trained in the test tube; today weights are computed on a computer and loaded as concentrations). **Result leaf:** RP-1396 (open: an upper bound on the polynomial degree a network of ligation and cleavage steps with n reactions and a given drive computes at steady state; training found expressivity growing only logarithmically, with nonequilibrium drive the most effective resource).
- **Capability:** molecular classifiers that adapt to the sample without a computer.
- **Model:** designed (mass-action networks with detailed-balance violation as a stated resource).
- **Failure:** inside the model: no learning rule with conserved fuel and leak has a convergence proof; the expressivity limit is numerical.
- **Target:** a theorem bounding steady-state expressivity by reactions and drive (degree at most a function of n times the thermodynamic force), a construction attaining it, and a chemical learning rule with a convergence rate and a leak bound.
- **Search result:** none run.
- **My rating:** low-mid. A guarantee-and-construction pair, but the capability's value is unclear and the paper behind RP-1396 was read as an abstract only.
- **Kin:** L-003, V-035.

## Considered and not paired

- **Generator with an exact coverage property (RP-2073) for generators that find new structure types (V-1195):** a coverage guarantee does not make a generator extrapolate, and classical search already produced most confirmed predictions.
- **Minimal weak-link density (RP-2309) for polyolefins cut to oligomers (V-1355):** the crystallinity model is fitted and sequence-controlled placement would make the cut length exact without a theorem; laboratory-limited.
- **Robust guide design (RP-1429) for blends tolerant to template error (V-1369):** close to L-123 and L-169.
- **Synthesisability of predicted 2D crystals (RP-2291, V-621) and clean stacking with uniform twist (RP-2289, V-620):** both named obstacles are growth and transfer experiments.
- **Grid certificates and stopping rules for structure search (RP-2057, RP-2058, RP-2071) with the drug-polymorph certificate (V-582):** the stopping rule would be welcome, but the dominant failure is the energy model, which is fitted.
- **Ceiling-temperature estimator (RP-2305, V-1354):** a fitted regression, not a missing idea.

## What I noticed

- In these six topics the open result leaves are mostly certificates and bounds written by workers from reviews, so the form again leans toward guarantees, as patch 30 found. The one pair with a construction at its centre (J-8) is in molecular programming, where the open problems are posed by theorists.
- The search for J-10 showed that a feed programme for a chosen size distribution has already been optimised numerically in 2026; the value leaf V-1323 and the result leaf RP-2256 should note it.
- J-8 and J-1 (patch 37) fit together: equilibrium computation needs a route to equilibrium, and a temperature program with a proved error rate is one.

## Sources for the searches

- https://export.arxiv.org/api/query?search_query=all:%22thermodynamic+binding+networks%22 (arXiv 1709.07922, 1709.08731, 1810.12889, 2011.10677, 2307.01550, 2507.12699, 2608.21370)
- https://pubs.rsc.org/en/content/articlehtml/2026/re/d5re00333d , https://proceedings.aiche.org/conferences/aiche-annual-meeting/2005/proceeding/paper/498b-liquid-phase-synthesis-nanoparticles-particle-size-distribution-dynamics-and-control-0 , https://skoge.folk.ntnu.no/prost/proceedings/aiche-2006/data/papers/P58890.pdf (feed control of size distributions)
