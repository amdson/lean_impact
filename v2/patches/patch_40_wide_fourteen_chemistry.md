# Patch 40 (random wide): fourteen leaves drawn at random from the materials, soft-matter and nanoscience notes

Written 28 November 2026 by patch worker J (Opus), in the form of patch 3.

**Draw:** all 798 leaf headings (value and result) in `v2/notes/CHEM.materials.*`, `CHEM.soft.*` and `CHEM.nano.*`, sampled with Python `random.seed(40)` then `random.sample(leaves, 14)`. The fourteen, with the note and line:

1. Signal-passing (allosteric) patchy particles reduce the number of species (programmable-colloids result, line 59; RP-1416)
2. Mean settling speed of a sedimenting suspension is well defined (colloids result, line 13)
3. Designed flat bands from line-graph lattices (two-dimensional-materials result, line 175; RP-2294)
4. Inverse design of an alloy for a target property list (alloys value, line 125)
5. Crystallisation is unproved for realistic pair potentials (materials result, line 19; RP-758)
6. Designed lattices with a short printing path (materials value, line 147)
7. A nonlinear flow law for branched chains built from topology (polymer-physics value, line 27)
8. Devices from the ferroelectric nematic fluid (liquid-crystals value, line 78)
9. Open: a regret guarantee for choosing synthesis experiments (materials-discovery result, line 97)
10. No first-principles fatigue life for composites (composites result, line 160)
11. Programmable multi-step self-assembly with provable yield (soft value, line 87; V-051)
12. Flux control summation for molecular machines (molecular-machines result, line 23)
13. Ply-angle designs with a certificate of global optimality (materials value, line 75)
14. Directed self-assembly with a guarantee (soft result, line 145; already behind L-123)

**What was read in full:** all fourteen sections. **Method:** two web searches, summaries only. Nothing is verified. Worth statements are guesses.

**Yield:** two candidates, one of them weak. Most pairs among these fourteen have nothing to say to each other: four of the leaves are fitted-model leaves whose obstacle is data or experiment (alloys, fatigue, branched flow laws, ferroelectric nematics), two are proved results with no capability waiting (settling speed, crystallisation), and one is already linked.

## Candidates

### J-13. Particles that switch their own patches: how many fewer species a one-shot internal signal buys, and a construction that achieves it

- **Where it came from:** leaves 1, 11 and 12. Leaf 1 (Evans and Šulc, arXiv 2312.13479) says patchy particles whose patches are switched on or off irreversibly when another patch of the same particle binds can forbid mis-assembled states, raise yield and lower the fewest species needed; the comparison is by computer search, with no theorem. Leaf 11 asks for multi-step assembly of finite structures with provable yield and trap-free pathways. Leaf 12 supplies the reason an internal switch is a strong tool: in a cycle network, node energies cannot change flux ratios, only barriers can; a patch that is off until a neighbour binds is a barrier controlled by the assembly state, which is exactly the knob that equilibrium design lacks. Tile assembly has the same question settled for signal-passing tiles (from memory: the signal-passing tile model of Padilla, Patitz and others, where signals give large savings in tile types).
- **Capability:** finite three-dimensional structures (shells, frames, devices) built from a handful of particle species at full yield, and one pot that stores several targets and builds the one a trigger selects (multifarious assembly).
- **Model:** designed (patchy-particle model with a stated activation rule per particle; realisable in principle with DNA strand displacement on the particle, as the paper sketches).
- **Failure:** inside the model: without internal switching, unique assembly of a large finite target needs many species, and fewer species open wrong assembly routes; whether one-shot switching gives a fundamental saving, and how large, is not known.
- **Target:** for finite target graphs, upper and lower bounds on the minimum number of species with and without one-shot patch activation, a separation family (targets where switching saves a factor that grows with size), a construction that achieves the bound with a proof that every assembly order reaches only the target (a sequential, trap-free guarantee), and the same for a multifarious pot with k targets.
- **Search result:** one search. The 2024 paper (Journal of Chemical Physics) defines complexity by species and colour count and finds minimal sets with a satisfiability solver; I found no bound or separation theorem.
- **Worth:** speculative, mid by my guess; it is a new axis for the fewest-species questions the tree already holds.
- **Weak point:** close to L-004 (fewest particle and patch types for a unique product) and L-078 (one pot for many structures); the owner may see it as a variant. Making particles with internal switches is laboratory work.
- **Kin:** L-004, L-078, L-124, RP-1416, V-051.

### J-14. Framework materials with flat electronic bands by design: lattices whose flatness survives every hopping up to a stated range

- **Where it came from:** leaf 3 (flat bands on line graphs and Lieb lattices are exact only for nearest-neighbour hopping; "missing: design rules that keep exact flatness under realistic longer-range hopping") with leaf 8 (a new fluid ferroelectric whose patterns can be written and moved) prompting the thought that two-dimensional metal-organic frameworks are crystals built from a designed graph, so a flat band could be designed into them rather than found by twisting graphene sheets.
- **Capability:** correlated electronic states (ferromagnetism, superconductivity) in a synthesised framework crystal, set by the chosen lattice graph instead of a hand-stacked twist angle.
- **Model:** a tight-binding model is designed at the graph level but fitted in its hopping values.
- **Failure:** flatness is destroyed by longer-range hopping and by disorder; the chemistry of making a two-dimensional framework of a chosen graph is the larger obstacle.
- **Target:** a construction of lattice graphs (with decorating sites) for which a band is exactly flat for all hopping matrices of range at most r that respect stated symmetries, or a no-go showing r cannot exceed a bound for a given unit-cell size.
- **Search result:** one search, restricted to arXiv. Largely in progress elsewhere: a model of copper frameworks finds kagome-type flat bands survive direct metal-metal hopping and argues large cells keep long-range hopping small (arXiv 2209.10673); third-neighbour hoppings can be tuned to make single or degenerate flat bands (arXiv 2407.16415); a 2026 acoustic-metamaterial preprint cancels successive shells of hopping with added sites and finds the band narrows nearly exponentially (arXiv 2609.24721). A full "any range up to r" construction was not found, but the shell-cancellation preprint is close to it.
- **Worth:** low as a target here: the binding obstacle is synthesis, and the model is partly fitted.
- **Kin:** RP-2294, V-042, RP-380.

## Considered and not written up

- **Short printing paths for lattices (leaf 6) with certified ply design (leaf 13):** a lattice printed in one continuous stroke needs an Eulerian path in its strut graph, which is classical; the open part (defect versus speed) is process physics.
- **Regret guarantee for synthesis campaigns (leaf 9) with alloy inverse design (leaf 4):** a guarantee for an experiment-selection policy, where testing already gets most of the benefit and the data are the obstacle.
- **Crystallisation unproved (leaf 5):** a deep open problem, but no capability waits on a proof that Lennard-Jones minimisers are periodic.
- **Flux control summation (leaf 12) as a design rule for ratchets:** it is the same principle as the stochastic-pump theorems in J-2 of patch 37, so I folded it there in spirit rather than writing it twice.

## What I noticed

- Random draws in chemistry hit fitted-model leaves often (about four in fourteen), which the owner's test removes at once.
- The one useful combination (J-13) came from a result leaf whose "missing" line already named the theorem, plus a general principle from molecular machines that explains why the switch matters.

## Sources for the searches

- https://arxiv.org/abs/2312.13479 , https://asu.elsevierpure.com/en/publications/designing-3d-multicomponent-self-assembling-systems-with-signal-p (signal-passing particles)
- https://arxiv.org/abs/2209.10673 , https://arxiv.org/abs/2407.16415 , https://arxiv.org/abs/2609.24721 (flat bands with longer-range hopping)
