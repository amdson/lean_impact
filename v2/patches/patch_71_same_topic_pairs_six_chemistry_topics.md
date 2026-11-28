# Patch 71 (same-topic pairs): open results and the capabilities they would unlock, in six chemistry topics not paired before

Written 28 November 2026 by patch worker R (Opus), form (P), in the form of patch 30.

**Form:** for six topics that have both a single-topic result note and a value note and were not used by patches 30, 34, 39 or 45 (porous materials and membranes; programmable colloids and patchy particles; polymer synthesis and sequence control; nanofabrication beyond lithography; nuclear magnetic resonance spectroscopy; electronic and semiconductor materials), I listed every result leaf that is open or partial (66) and every value leaf (73) from the csv files, marked those already used in a link, and paired an open result with a value where the open result is what the capability lacks. Programmable colloids turned out to be mostly used already (most of its open leaves and values are already in links from earlier patches), so it gave only a low pair.

**What was read in full:** the csv rows of all listed leaves; for every pair kept, the full result section and the full value section in the notes: RP-1900 with V-1078, RP-1406 with V-810, RP-2130 with V-1294, RP-1883 with V-1079, RP-2390 with V-047, RP-2115 with V-1277, RP-1413 with V-817. **Not read:** the papers behind the leaves.

**Method:** three web searches (one for each pair rated mid or above) and one free arXiv query, plus one reused from patch 70; summaries only, no page opened. Each "open" is on the word of the worker who wrote the leaf plus one search. Nothing is verified. Ratings are mine. Machine-found mathematics is appearing quickly in 2026, so openness should be re-checked at the date of any claim.

## Pairs written up, in my order

### R-13. Pulsed polarisation transfer at the fields of research NMR: a ceiling on transfer bandwidth for a given microwave amplitude and electron line, and sequences that reach it

- **Value leaf:** V-1078, pulsed dynamic nuclear polarisation (transfer of the large electron polarisation to nuclei by microwave pulses) at the magnetic fields of research NMR, with the microwave power that exists there; works at toy scale (0.35 tesla). **Result leaf:** RP-1900, open: a bound on the bandwidth of microwave pulse polarisation transfer in terms of peak microwave amplitude and electron line shape, with sequences reaching it.
- **Capability:** sensitivity gains of orders of magnitude (signal-to-noise gain squared in time saved) for solid-state NMR at 9 tesla and above, where continuous-microwave methods lose efficiency and microwave sources give little field amplitude while the electron line is very broad.
- **Model:** designed and exactly known: electron and nuclear spins under a spin Hamiltonian with controlled microwave fields. This is the "spin control works because the model is known" class that did well in earlier patches.
- **Failure:** inside the model: sequences are found by optimal control that reach about 100 megahertz bandwidth at about 25 to 32 megahertz amplitude at 0.35 tesla, but nobody knows whether high-field targets (electron lines of hundreds of megahertz to gigahertz, amplitudes of a few megahertz) are reachable at all, so the field does not know whether to wait for better sources or design better sequences.
- **Target:** a quantum speed limit type bound: for an electron line of width B and peak amplitude A, the largest bandwidth (or fraction of the line) over which a sequence of duration T can transfer polarisation with efficiency at least eta, with a construction that attains it up to a constant; and the scaling with field, which answers whether pulsed transfer can work at 9 to 30 tesla with given sources.
- **Search result:** one search. Three 2025 to 2026 preprints design broadband sequences by optimal control and effective-Hamiltonian methods (about 100 megahertz at 25 to 32 megahertz amplitude, 0.35 tesla), and a 2026 paper says high-field work up to 30 tesla awaits sources and optimal control; a 2018 bound exists for enhancement in swept-frequency methods, not for bandwidth against amplitude. No bandwidth ceiling found.
- **Rating:** mid-high. The bound decides whether a capability is possible and the sequence is a new object; weak point: robust-control bounds over an ensemble of offsets may be loose, and the source hardware is the obstacle the note names first.
- **Kin:** RP-1898 (ensemble controllability of the Bloch equations), RP-1897 (composite pulses), L-178 (whole NMR experiments with a proof of fidelity).

### R-14. Curved masks a mask shop can write: which target patterns are printable with a mask obeying minimum-radius rules, and inverse lithography with a global or approximation guarantee under those rules

- **Value leaf:** V-810, full-chip curved-mask design that returns masks a mask shop can write, checked against mask rules before writing (works at toy scale; rule checking for curved shapes "under development"). **Result leaf:** RP-1406, open: for which target patterns does a mask with every boundary point having inner and outer touching discs of radii r0 and r1 (an (r0, r1)-regular mask) exist whose print, under the optical model, matches the target within tolerance and process variation; and can the nonconvex problem be solved globally or approximated with a bound.
- **Capability:** curvilinear masks for advanced chips that are correct by construction for the writer's rules, so the gain of free-form masks (wider process windows) is not lost to post-hoc approximation by rectangles.
- **Model:** designed: an optical imaging model (approximate) and geometric mask rules (exact).
- **Failure:** inside the model: pixel optimisation followed by approximation, with rules checked after; a 2026 photonics paper says post-processing does not guarantee removal of rule violations.
- **Target:** a characterisation of printable targets in terms of the optical transfer function and the radii (a target is printable within tolerance iff a stated smoothness condition at the scale of the optical cutoff and r0, r1 holds); a convex or mixed-integer relaxation with a bound on the gap; a constructive algorithm that outputs a regular mask.
- **Search result:** one search. Inverse lithography is described as ill-posed and solved by local gradient methods; a patent checks printability by testing the feasibility of a system of inequalities; recent full-chip work reports speed, not optimality; a 2026 paper names rule-checking inside the loop as future work. No characterisation or bound found.
- **Rating:** mid. A guarantee on a process that already works in part (optical proximity correction works), which the owner marks down; but the characterisation is a new object and the rule-correct construction is what the capability lacks.
- **Kin:** RP-1409 (source-mask optimisation robust over pitches), L-238, L-242.

### R-15. Specifying an open crystal and receiving the interactions that make it the unique lowest-energy and kinetically reachable state, with no seed

- **Value leaf:** V-1294, specifying a porous crystal and getting back the particle interactions that self-assemble it, without a seed crystal and without hand tuning. **Result leaf:** RP-2130, open: for rigid building blocks of stated shape and a stated bond-bending energy, which net minimises the energy, and is it unique.
- **Capability:** programmed self-assembly of open frameworks (zeolite-like, diamond-like, clathrate) from designed particles or molecules, chosen from the hundreds of thousands of predicted frameworks.
- **Model:** designed (particle shape, patches, pair and three-body interactions).
- **Failure:** inside the model: the best inverse design for zeolite frameworks (Wang, Perez de Alba Ortiz and Dijkstra, 2024) uses an evolutionary search with a seeding method, and found clathrate and unknown frameworks instead of targets in some runs; ground-state methods exist for two-dimensional open lattices only.
- **Target:** within a stated model class (rigid blocks with edge-length and angle penalties), an algorithm that computes the energy-minimising net among all nets with the given vertex symmetry, with a margin over the next-best net; the inverse: interactions for which a given net is the unique minimiser with a stated margin, or a certificate that none exist in the class.
- **Search result:** one search. The 2024 enhanced-sampling inverse design (seeded, evolutionary) and 2017 ground-state design for truncated square and hexagonal lattices; on-the-fly design for two-dimensional lattices. Nothing with a certificate over competing nets in three dimensions.
- **Rating:** mid. Close to L-004 and L-030 (unique-product certificates) and T-P88; the net-selection model is the distinct part.
- **Kin:** L-004, L-030, L-185, T-P88, RP-2129 (symmetry-and-connectivity filter).

### R-16. A ceiling on signal for any pulse sequence with relaxation and several spins, so that designed NMR experiments are known to be optimal or how far from optimal

- **Value leaf:** V-1079. **Result leaf:** RP-1883, open: the maximum transfer efficiency under relaxation for more than two spins, for general relaxation and arbitrary start and target operators, with controls that reach it.
- **Capability:** experiment design for large proteins and weak samples that stops searching when it reaches a proved ceiling.
- **Model:** designed and exact (spin Hamiltonian plus a relaxation superoperator).
- **Target:** an upper bound on transfer efficiency as an optimisation over the completely positive maps the controls can generate (a convex outer relaxation), with attaining controls for chains and small clusters, or a hardness result.
- **Search result:** one free arXiv query: the two-spin optimum (2002) has been extended to Ising spin chains ("relaxation-optimised transfer of spin order in Ising spin chains", 2005) and broadband versions exist; general relaxation and arbitrary operators were not found. No web search spent on this pair.
- **Rating:** low-mid. A guarantee about design that already works by numerical optimal control.
- **Kin:** R-13, L-178.

### R-17. One-pot sequence control by feed programme: which sequence ensembles a programmed feed can reach, and the feed that reaches one

- **Value leaf:** V-047, sequence-controlled copolymers with a proved bound on sequence drift in one-pot reactions. **Result leaf:** RP-2390, open: reachable sequence ensembles of one-pot living copolymerisation with a programmed monomer feed (in the terminal model, a family of Markov chains with time-varying transition matrices indexed by start time).
- **Capability:** gradient and blocky copolymers with a specified composition profile along the chain made in one pot, without step-by-step synthesis.
- **Model:** designed feed; fitted reactivity ratios.
- **Target:** necessary and sufficient conditions on a target sequence law for reachability by some feed within a tolerance; the feed; and the irreducible spread caused by different chain start times.
- **Search result:** one free arXiv query (titles only) found nothing on feed-programmed sequence ensembles; no web search. The chain-length version is already held as L-167 and L-201.
- **Rating:** low-mid; close to L-167 and L-201 one statistic along, and the reactivity ratios are fitted.
- **Kin:** L-167, L-201, RP-2384, RP-2385.

## Considered and not paired

- RP-2115 (optimal growth Fermi-level protocol) with V-1277 (p-type transparent conductor): the value's source blames physical trade-offs among transparency, doping and mobility; the protocol would not remove them.
- RP-1413 (assembly time grows with species count) with V-817 (colloidal assemblies that compute while growing): a real trade-off, but the stated obstacles are narrow temperature windows and missing orthogonal DNA sets.
- RP-1415 (certificate for multifarious mixtures) with V-360: already the substance of L-078.
- RP-1401 (inverse design of 3D light fields for two-photon resists): no value leaf in the topic matches (V-808 is electron-beam deposition); a capability in no note (one-shot volumetric nano-printing) would fit, but L-182 and L-242 sit nearby.
- RP-2133 (certified mixture adsorption from single-component data) with V-027: a fitted model.
- RP-1889 (recovery guarantee for non-uniform sampling in multidimensional NMR) with V-1082: compressed-sensing guarantees exist in general form; a guarantee on a working method.
- RP-1892 (identifiability of a coupled spin system from its spectrum) with V-1075: plausible, low priority.
- RP-783 (permeability-selectivity upper bound) with V-1296: the bound is empirical and the owner's rule marks material limits down.

## What I noticed

- The NMR topic gave the best pairs, because both its value and result leaves are about controlling an exactly known model under a resource limit; the bound in R-13 decides whether a capability exists.
- Programmable colloids is saturated: almost every open leaf and value is already linked. Future same-topic passes should check usage first, as I did here.
- Three of five pairs are guarantees on processes that already partly work; the form leans that way, as the ROOT remark on patch forms says.

## Sources for the searches

- https://arxiv.org/abs/2511.19244 , https://arxiv.org/pdf/2601.03004 , https://arxiv.org/pdf/2506.18101 , https://arxiv.org/pdf/2606.15383 , https://arxiv.org/pdf/1807.07664 (pulsed dynamic nuclear polarisation)
- https://past.date-conference.com/proceedings-archive/2026/DATA/531.pdf , https://patents.google.com/patent/US7568174 , https://arxiv.org/pdf/2602.15762 , https://www.cse.cuhk.edu.hk/~byu/papers/C65-ICCAD2017-MPL-OPC.pdf (inverse lithography and printability)
- https://arxiv.org/abs/2410.22111 , https://arxiv.org/pdf/1703.08615 , https://arxiv.org/html/1609.00851 (inverse design of open crystals)
- arXiv query interface: "gradient copolymer" with "feed" (one unrelated title); "relaxation-optimized" (from patch 70)
