# Patch 66 (two-note): catalysts and surfaces against optimisation and mathematical programming

Written 28 November 2026 by patch worker O, in the form of patch 5.

**Notes read in full:** `CHEM.materials.catalysts-and-surfaces.value2.md` (10 value leaves, V-1222 to V-1231, with its six sources' obstacles) and `MATH.optim.result.md` (28 result leaves). **Caution:** the optimisation note was written entirely from memory with no search; I lean on three of its leaves (the sum-of-squares hierarchy, duality certificates, Wasserstein distributionally robust optimisation), all standard results I also know independently. Existing links on these values checked for overlap: L-193 (ratchet compiler and best waveform for V-1222) and L-219 (work bounds beyond equilibrium for V-1223); dynamic catalysis is therefore taken. Patches 46, 51 and 52 (structure over rates, surface as program, energy for accuracy) were skimmed by title.

**Method:** two web searches, summaries only, no page opened. Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine.

## Candidates, in my order

### O-13. Certified rate intervals for crowded surfaces: two-sided bounds on the turnover of a lattice surface reaction from a semidefinite hierarchy over local correlations, replacing mean-field microkinetics

- **Where it came from:** V-1230 (a rate model for crowded, non-uniform surfaces provably close to exact lattice kinetics; mean-field models "can break down" at high coverage and kinetic Monte Carlo is exact but costly), read against the sum-of-squares hierarchy (Lasserre: global optimum of polynomial problems by a sequence of semidefinite programs with certificates) and duality certificates in the optimisation note. The bridge is a known idea in a neighbouring setting: stationary moments of a well-mixed stochastic reaction network can be bounded above and below by semidefinite programs built from the truncated moment equations plus positivity (Kuntz, Barahona, Stan and others; Dowdy and Barton; from memory and confirmed by the search).
- **Capability:** catalyst screening that ranks candidates by a rate with an error bar that is a proof, not an estimate: for each candidate surface and condition, an interval guaranteed to contain the exact turnover of the lattice model, cheap enough to run on thousands of candidates, and tight where mean-field fails (high coverage, adsorbate repulsion, islands).
- **Model:** designed in the sense that matters: the lattice kinetic model (sites, neighbour interactions, elementary steps with rates) is the stated model, and the bounds are exact statements about it. Its parameters are computed (fitted), but the gap the value names is between the lattice model and its approximations, which is inside the model.
- **Failure:** inside the model. Mean-field and pair closures have no error control and fail exactly in the crowded regime that matters for real catalysts; kinetic Monte Carlo is exact but slow, noisy for rare steps, and gives no bound.
- **Target:** unknowns are the stationary probabilities of local configurations (clusters of up to k sites); constraints are the stationarity equations of the lattice master equation projected on those clusters, marginal consistency between overlapping clusters, and positive semidefiniteness of local moment matrices; the turnover is a linear function of them, so minimising and maximising it gives a certified interval at each level k. Wanted: (a) proof that the interval shrinks to the exact value as k grows, for translation-invariant lattice models with a unique stationary state; (b) a rate of convergence or a stated regime (coverage, interaction strength) where small k already gives a tight interval; (c) an exploitation of translation and point symmetry so that cost grows slowly with k.
- **Search result:** one search. Semidefinite moment bounds for the chemical master equation of well-mixed networks are established (2017 to 2019 papers, a 2026 preprint on sparsity to fight the growth in size); no application to lattice kinetic Monte Carlo, surface reactions or turnover found. From memory, similar "bootstrap" bounds have been applied to equilibrium lattice models in physics in the 2020s, so the method is in reach; the non-equilibrium surface version appears new.
- **Worth:** speculative. Ranking by a certified interval would expose where screening conclusions depend on the closure. Guess: largest value for reactions with strong lateral interactions (carbon monoxide oxidation, ammonia synthesis at high coverage).
- **Weak point:** the lattice model's own parameters come from computed energies with errors of 0.1 to 0.2 electron-volts, which move rates by orders of magnitude; a certified interval on a fitted model may be an over-precise answer to the wrong question. Non-equilibrium lattice gases can have long-range correlations, where small k fails.
- **Kin:** V-1230, V-1229, RP-281 (sum-of-squares hierarchy), L-045 (sampling rule for electrodes at fixed voltage).

### O-14. The scaling-relation ceiling as a dual certificate: a proof, within a stated site model, that no single-site catalyst beats a given overpotential, and the smallest structural addition that removes the certificate

- **Where it came from:** V-1224 (a procedure to design sites that break the scaling relations on purpose; breaking happens "only sporadically by chance" in search; the leaf's own math line asks for "a theorem saying which topologies escape"), read against duality certificates and relaxation-exactness results: an optimisation lens reads the volcano peak as the optimal value of a design problem over the set of binding-energy vectors that sites can realise, and the scaling relation as the reason that set is nearly one-dimensional. A dual solution bounding the overpotential over all sites of a class is the precise form of "the scaling limit"; the escape is any structural change that enlarges the realisable set past the bound.
- **Capability:** electrocatalysts for oxygen evolution and reduction, carbon dioxide reduction and nitrogen reduction designed below the overpotential floor by rule rather than by sporadic discovery, with a proof that the rule is needed (the floor holds for every site lacking it).
- **Model:** a stated site model: an adsorbate-surface model of the Newns-Anderson-Grimley type or a bond-counting (bond-order conservation) model, in which each intermediate's binding energy is a function of site parameters (coordination, d-band position and width, number of binding atoms). Exact statements are about the model; the model is fitted to quantum calculations, which is its weak point.
- **Failure:** inside the model, as an open question: the standard argument (OOH binds about 3.2 electron-volts above OH whatever the site, giving a floor near 0.37 volts) is a correlation, not a theorem, and known escapes (a second site as proton acceptor, dual-atom sites that change shape, unconventional intermediates) are found case by case.
- **Target:** (a) for the site model and a class of site geometries, the realisable set of binding-energy vectors and a dual certificate that the overpotential is at least a stated value over the whole class; (b) a classification of the minimal structural features (a second binding atom, an adjacent proton acceptor, a field, a geometry change during the cycle) whose addition invalidates the certificate, with the best overpotential each one admits; (c) a design procedure that returns a site with the escape feature and its predicted overpotential.
- **Search result:** one search. No formal proof that the relation cannot be broken by single sites was found; the floor is presented as a standard argument. A two-parameter analysis argues that breaking the relation is "not an infallible recipe" for lower overpotential, which is part (b)'s question; dual-site, shape-changing dual-atom and unconventional-intermediate escapes are reported in computations.
- **Worth:** speculative. The ceiling governs a family of reactions central to electrolysers and electrochemical fuel production; converting "sporadic by chance" into a classified list of escapes is an idea, not data. Guess only.
- **Weak point:** the site model is fitted; a certificate in it may not bind real materials, and real sites rebuild under reaction (V-1226). The O-7 pattern (impossibility certificate plus smallest addition) is shared, which may make it feel familiar.
- **Kin:** V-1224, V-1225 (one site type by construction), L-193, L-219, patch 64 O-7 (same certificate-plus-escape form).

### O-15. Alloy catalysts designed against the worst case: a certified activity from a finite sample of local environments, and the composition that maximises it over all environment distributions near the sample

- **Where it came from:** V-1229 (predicting average activity of a random multi-metal surface from a limited number of calculations, with an error bound; one catalyst may need 355,000 calculations), read against Wasserstein distributionally robust optimisation (finite-sample certificates for expectations).
- **Capability:** high-entropy alloy catalysts chosen with a guarantee that the activity holds for every short-range order the synthesis may produce near the sampled one.
- **Model:** fitted (computed adsorption energies, an activity function of the local environment).
- **Failure:** partly inside the model: current practice estimates the average from a sample with no guarantee and no handling of composition-dependent ordering.
- **Target:** a bound on expected activity valid with stated probability over environment distributions within a Wasserstein ball of the sample, as a finite convex program, and composition design that maximises it.
- **Search result:** no search run.
- **Worth:** speculative; low. The source names data and computation cost as the limit.
- **Weak point:** standard machinery applied to a fitted model; close to undone work.
- **Kin:** V-1229, RP-296 (Wasserstein distributionally robust optimisation), O-13.

## Considered and not written up

- **Waveform design for dynamic catalysis (V-1222):** held by L-193; one refinement noted: whether aperiodic schedules can beat every periodic one at bounded swing and switching rate, as non-constant step-size schedules beat constant ones in gradient descent. A sub-question of L-193, not a separate candidate.
- **Rate constants from periodic response (V-1228):** an identifiability question; nonlinear frequency response analysis already discriminates kinetic mechanisms in adsorption (from memory), and patch 62 set the same idea aside.
- **Global optimum of the volcano for multistep networks by branch and bound:** routine once the model is written down.
- **Lifetime extrapolation from accelerated tests (V-1231):** slow physics; robust optimisation over degradation models adds little.
- **Benchmarks for electrified interfaces (V-1227):** coordination and method development, not an optimisation result.
- **Working-surface prediction (V-1226):** rare-event physics.

## What I noticed

- With dynamic catalysis already linked, the optimisation note's most useful contribution was its certificates: a semidefinite hierarchy that turns an approximate rate model into an interval (O-13), and a dual bound that turns a correlation into a statement about all sites (O-14).
- The optimisation note's own link hints point at plant and grid design; none touched catalysis, so the pairing was distant as intended.
- Yield: three candidates; O-13 mid to mid-high, O-14 mid, O-15 low.

## Sources for the searches

- https://arxiv.org/pdf/1702.05468 , https://ar5iv.arxiv.org/html/1802.04409 , https://arxiv.org/pdf/2604.03791 , https://gstan.bg-research.cc.ic.ac.uk/SIAM_SISC_2016.pdf (semidefinite moment bounds for stochastic reaction networks)
- https://scholarlypublications.universiteitleiden.nl/access/item%3A3188863/view , https://pubs.rsc.org/en/content/articlepdf/2024/sc/d3sc05891c , https://pubs.rsc.org/en/content/articlepdf/2023/sc/d2sc06832j (scaling relations and their escapes)
