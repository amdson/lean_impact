# CHEM.soft.polymer-synthesis-and-sequence-control: Polymer synthesis and sequence control (result pass)

## Before reading
Making a polymer to a plan involves four questions that each have a theory. How long are the chains and how widely do lengths spread (chain-length statistics: Carothers, Flory, Poisson, Gold, dispersity of controlled radical routes)? What order of units runs along the chain (copolymerisation statistics, stereosequence statistics, and for exact sequences, the combinatorics of building a string from smaller pieces)? How accurately can a chain be built or copied (thermodynamic and kinetic limits on copying and proofreading, per-step yield arithmetic)? How can the reactor be arranged so that the result is the designed one (Taylor dispersion and residence-time theory for flow reactors, feed programmes)? The parent note (CHEM.soft.result.md) already holds the first-order Markov living copolymerisation result, any-order terminal models, Skeist drift and azeotropes, Flory-Schulz and Poisson length laws, ceiling temperature, and random scission. Those are not repeated. What is new here are designed-system results: the equivalence of "fewest synthesis operations to build a sequence" with the smallest grammar problem, lower bounds on the cost of making accurate copies, the exact reactor theory behind programmable chain-length distributions, and the classical formulas that tell a polymer chemist which parameter must be tightened to reach a given dispersity.

## Sources
- S1 | https://arxiv.org/pdf/2604.16302 (Masierak, IPI Letters, January 2026, Computational complexity of determining the assembly index) | read in full: yes (a four-page letter: abstract, introduction, definitions, Lemma 1, Lemma 2, Theorem 1; the optimisation-version proof at the end only skimmed) | proves that the fewest joining steps to build a word equals the size of the smallest straight-line program, hence NP-complete to decide | new leaves: 3
- S2 | https://arxiv.org/pdf/2608.19228 (Bieniawski, July 2026, Assembly theory and the smallest grammar problem) | read in full: no (read abstract, the whole introduction and contributions list; skipped the experimental tables and the rest) | tests eight grammar and dictionary compressors as estimators of the minimal step count on 408 strings, finds Re-Pair with tie resolution tightest | new leaves: 1
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10472507/fullTextXML (Yin, Choi, Pyle, Guest, Dong, J. Am. Chem. Soc. 2023, integrated iterative binomial synthesis of monodisperse conjugated polymers) | read in full: no (read abstract, whole introduction, the heterojunction result and the conclusion; skipped scope tables and experimental detail) | route that doubles chain length per iteration and mixes in single additions; 112-unit sequence-defined polymer with dispersity 1.06 | new leaves: 2
- S4 | https://arxiv.org/pdf/1609.05554 (Ouldridge and ten Wolde, 2017, fundamental costs in producing and destroying persistent polymer copies) | read in full: no (read abstract, introduction, the reversible-work derivation and the multiple-template discussion, and the closing discussion of autonomous systems; skipped the supplementary models) | thermodynamic limits on copying a sequence into a separate polymer | new leaves: 2
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7303143/fullTextXML (Walsh, Schinski, Schneider, Guironnet, Nature Communications 2020, general route to design polymer molecular weight distributions through flow chemistry) | read in full: no (read abstract, whole introduction, the fluid-mechanics section with the Taylor dispersion formula, the model of the limit of precision, and the discussion; skipped supplementary data and per-polymer synthesis details) | any target molecular weight distribution produced in a computer-controlled tubular reactor by accumulating narrow fractions | new leaves: 2
- S6 | https://arxiv.org/pdf/2011.00508 (Polymer informatics: current status and critical next steps, 2021) | read in full: no (read the whole of section 7 on next steps, 7.1 to 7.5; skipped sections 1 to 6) | states that no retrosynthesis method for polymers exists and no library of polymerisation reaction templates | new leaves: 1
- S7 | web search summary only (one search on programmed monomer feed and flow reactors; it led to S5 and to a Springer Nature blog post and patents that were not opened) | read in full: no (search summary) | pointer to S5 and prior art on metered initiator addition | new leaves: 0
- S8 | arXiv query interface listings only (searches on sequence-defined polymers, copolymer sequence kinetics, RAFT dispersity; results were titles) | read in full: no (titles only) | found the S1, S2 and S4 papers; the RAFT and flow searches returned almost nothing | new leaves: 0

Something a page contradicted: my own value-pass note (v2/notes/CHEM.soft.polymer-synthesis-and-sequence-control.value2.md) held as open "a flow-reactor feed programme that produces a specified full chain-length distribution (for example two peaks)". S5 shows this is already done for living polymerisations of lactide, styrene and ring-opening metathesis, with square and triangle distributions spanning 2 to 400 kilograms per mole, by accumulating narrow fractions from a computer-controlled tubular reactor. What remains open is the limit of resolution and the case of non-living chemistry, not existence. Also, the S3 route is no longer limited to 2^n lengths or regular sequences, which the earlier note said was unclear; S3 reports a 112-unit block copolymer with six building-block types and dispersity 1.06 (by gel permeation chromatography). Finally S4 and S1 changed how I read "sequence-defined synthesis cost": it is exactly a string-compression problem.

## Result leaves
### R: Fewest joining steps to build a sequence equals the smallest grammar: if a target sequence (a word over an alphabet of building blocks) is built by joining two existing pieces at a time, with any intermediate reusable any number of times, the minimum number of joins equals the size of the smallest straight-line program (a grammar with one rule per join) generating that word. Deciding whether k joins suffice is NP-complete, and finding the minimum is NP-hard and hard to approximate within some constant factor (APX-hard), inherited from the smallest grammar problem (Charikar and co-authors 2005; Masierak 2026).
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Proof is a identity reduction (S1, Lemma 1 and Theorem 1) for binary concatenation with free reuse. Best known polynomial approximation of the smallest grammar is a logarithmic factor (Charikar et al.; recalled, not read here). Missing for chemistry: real convergent synthesis needs protecting-group states on both ends, purification between stages and one physical batch per intermediate, so the grammar size is a lower bound on the number of batches, not the true cost.
- type: complexity of constructing a string by composition, with a compression equivalent
- used: used in data compression (Re-Pair, Sequitur); not used in polymer or oligomer synthesis planning
- mark: in source
- source: S1

### R: Open: a cost model and exact or approximate planner for convergent synthesis of a sequence-defined polymer that charges for orthogonal end-protection states, purification losses and the need to make a fresh amount of each intermediate every time it is reused. The unit-cost smallest-grammar plan is NP-hard to find, but S2 shows that compression heuristics (Re-Pair with branch-and-bound tie resolution) track the optimum closely on strings of length about 30 over alphabets of two to four letters; no one has asked whether they stay close under chemistry-shaped cost.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: open
- detail: What is missing is the formal cost function (end-state alphabet of size at least three, step yields below one, a purification charge) and the approximation guarantee under it. The divergence point of S2 is the string length at which a compressor can first deviate from the optimum; it grows with alphabet size.
- type: constructive-complexity problem with side costs
- used: not used outside the field
- mark: own
- source: S2

### R: Depth, not number of steps, drives overall yield in iterative synthesis: in a linear one-unit-at-a-time build of n units every unit is exposed to up to n minus 1 coupling events, so with per-step yield y the share of full-length chains is y to the power (n minus 1) (for example 0.99 to the 99 is 37 percent); in a balanced convergent plan the longest chain of couplings on any path has length the integer ceiling of log base 2 of n (7 for n of 100), and the iterative binomial route of S3 doubles length per iteration.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Elementary counting on the build graph; the 37 percent figure is arithmetic of mine, not from a page. The trade is that convergent plans need an orthogonally protected end at each stage and chromatographic purification (S3 names late-stage gel permeation chromatography as the bottleneck). Missing: a result giving the minimum number of purification stages for a target yield.
- type: yield bound from graph depth
- used: used implicitly in convergent peptide and oligosaccharide synthesis
- mark: own
- source: S3

### R: Doubling schedules and the addition-chain problem: to build a homopolymer of exactly n units using only joins of two already built oligomers (length reuse allowed), the fewest joins is the addition-chain length l(n), which is at least log base 2 of n and at most log base 2 of n plus order log n over log log n (Brauer; Erdos); pure doubling gives only n equal to a power of two, and the Scholz-Brauer conjecture, that l(2^n minus 1) is at most n minus 1 plus l(n), is open. S3 reports that mixing doubling with single additions in the integrated route reaches lengths other than powers of two and irregular sequences.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: partial
- detail: Addition-chain bounds are classical number theory (recalled, not read here); S3 supplies the chemistry that makes mixed schedules usable. Open parts: the Scholz-Brauer conjecture itself, and the fewest steps for irregular sequences under the end-protection constraint above.
- type: scheduling bounds from number theory
- used: addition chains are used in exponentiation algorithms; not used in polymer synthesis
- mark: own
- source: S3

### R: Thermodynamic limits on copying a sequence into a separate polymer (Ouldridge and ten Wolde 2017): when a copy B of a template polymer A must persist after separating from A, (i) the copy-template binding energy cannot contribute to the net free-energy change of the process, so it cannot drive copying; (ii) the equilibrium state of B is independent of A, so work must be supplied to make B sequence-specific; (iii) a more accurate copy has higher free energy, so the reversible work rises as the copy's conditional sequence entropy given the template falls to zero; (iv) once copies of many templates are mixed, copy-template correlations can no longer be turned into work, so the stored free energy of a mixed ensemble is no more than that of a non-specific one.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Proved for a reversible copying protocol with idealised single-position coupling (S4); autonomous finite-speed operation requires entropy production for finite accuracy, claimed in the text but with the general proof deferred to the supplement and non-autonomous cases (not read in full). Missing: sharp rate-accuracy-dissipation bounds for a concrete enzyme-free or catalyst-based copier.
- type: lower bound on work for accurate copying
- used: used in theory of biological replication; not used to design synthetic copiers
- mark: in source
- source: S4

### R: Open: a designed enzyme-free system that makes persistent, separated copies of a polymer template with a stated accuracy, together with a proof that its dissipation reaches the bound of the previous leaf up to a constant. Templated self-assembly has been realised in artificial systems, but S4 states that separation of the copies without external manipulation has not, and that template-bound copying has blocked generalisation of autocatalytic dimerisation to polymers.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: open
- detail: S4 gives the limits and design principles (a seed that nucleates growth, buffers that shift monomer chemical potential, a catalyst making only the desired reactions fast) but no construction with proofs. Missing: a catalytic cycle that separates copy from template at finite speed with provable error.
- type: open construction of a self-separating copier
- used: not used outside the field
- mark: in source
- source: S4

### R: Kinetic proofreading limits (Hopfield 1974; Ninio 1975): a copying step that distinguishes the right unit from a wrong unit by one free-energy difference has error at best the Boltzmann factor of that difference; adding an irreversible energy-consuming proofreading step makes the error approach the square of that factor, and further stages multiply it, at the price of dissipated energy and of discarded correct units.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Derived from a Markov model of the copy step; later work (Murugan, Huse and Leibler 2012 and others) gives general speed-accuracy-energy trade-offs. All recalled from memory, not read in this pass. Missing: the corresponding statement for artificial sequence-defined polymer synthesis with competing wrong units.
- type: accuracy bound from stacked discrimination steps
- used: used in biochemistry (ribosome, DNA polymerase, tRNA charging)
- mark: own
- source: prior

### R: Parabolic growth of template replicators and the strand-separation problem: for a self-replicating template that makes a copy as a stable duplex, the rate of new template formation is proportional to the square root of the template concentration, so growth is parabolic rather than exponential (von Kiedrowski 1986; Szathmary and Gladstone 1989); with parabolic growth, competing replicators coexist instead of the fittest taking over. Exponential growth needs the duplex to separate fast, which is the open problem for enzyme-free copying of information-bearing polymers.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: The parabolic law follows from the ODE with a duplex-binding equilibrium; the experiments for short oligonucleotides agree. Missing: a chemistry (heat cycling, a strand-displacement fuel, or a changing environment) with a proved route to exponential growth with controlled error for long chains. Recalled from memory.
- type: growth law with consequence for competition
- used: used in origin-of-life modelling and in reasoning about enzyme-free copying
- mark: own
- source: prior

### R: Eigen error threshold: in the quasispecies model of replication with per-unit copying fidelity q and a master sequence with selective advantage sigma, the master sequence is maintained only if the chain length L is below about the natural logarithm of sigma divided by the natural logarithm of 1 over q (roughly ln sigma over 1 minus q); above it the population drifts away to a spread of sequences.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Exact for the single-peak fitness model; for general fitness landscapes the threshold is a phase transition whose location depends on the landscape. Not read in this pass. Missing: its analogue for polymers made in bulk by catalysed copying with a sequence-dependent property target rather than a replication fitness.
- type: length limit from per-unit error
- used: used in virology and origin-of-life theory
- mark: own
- source: prior

### R: Taylor-Aris dispersion makes a laminar tubular reactor behave as plug flow in a stated regime: a solute pulse in laminar pipe flow of radius R and mean speed v spreads axially as a Gaussian with apparent dispersion coefficient D_app equal to R squared times v squared over 48 times the molecular diffusivity (Taylor 1953; Aris 1956), so the plug volume grows as R squared times the square root of length times the square root of flow rate (S5, Eq. 1 and 2) and the regime of validity is explicit.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Asymptotic result for long tubes and times (radial diffusion time short against residence time); S5 states the applicability condition as a supplementary equation, not read. Missing: the same dispersion law when viscosity rises along the tube because chains are growing (non-Newtonian, concentration-dependent diffusivity).
- type: effective-dispersion formula with validity condition
- used: used in flow chemistry and chromatography
- mark: in source
- source: S5

### R: Any molecular weight distribution can be built from narrow fractions: S5 shows that in a computer-controlled tubular reactor running a living polymerisation, fractions of narrow dispersity made at a programmed sequence of flow rates and accumulated in a vessel produce a chosen distribution; the achieved shape matches a mixture-of-log-normals model (square, triangle and a two-plateau shape from 2 to 400 kilograms per mole by ring-opening metathesis). The model states the resolution limit: detail finer than the dispersity of the narrow fractions is lost.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: partial
- detail: Experiment plus a log-normal mixture model; the precision limit is argued from the model, not proved as a bound over all feed programmes. S7 (search summary) lists earlier routes: blending, multisite catalysts, metered initiator addition, none with a priori design. Missing: a theorem on which distributions are reachable to within an error in a given metric (a non-negative deconvolution with a kernel of width fixed by dispersity), and the extension to non-living chemistries, where termination and transfer broaden each fraction.
- type: design-to-synthesis construction with a resolution limit
- used: used in the 2020 demonstration only
- mark: in source
- source: S5

### R: Open: reachable set of chain-length distributions under a continuous (not accumulated-fractions) feed programme in an ideal living polymerisation: characterise exactly which distributions can be produced in one reactor by varying initiator and monomer feed in time, and compute the feed that gives a chosen one. S5 says prior metered-initiator work made skewed profiles but "it is difficult to design the molecular weight distribution a priori because of the constant variation in concentration of growing chain and monomer".
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: open
- detail: In the ideal case the problem is a linear-in-the-feed integral equation (a chain started at time s has length set by monomer fed since), so the reachable set is a convex cone and a clean theorem is plausible; none is stated on the page. Missing: the cone's description and a stability bound for the inverse.
- type: control reachability for an ideal kinetic model
- used: not used outside the field
- mark: in source
- source: S5

### R: Dispersity formulas for controlled routes: for living polymerisation with all chains started together the chain length is Poisson distributed with dispersity 1 plus 1 over the mean chain length (already held); with slow initiation relative to growth the Gold distribution (1958) gives a larger, explicit dispersity; and for degenerative chain-transfer routes such as RAFT and iodine transfer, the dispersity is approximately 1 plus 1 over the mean chain length plus (growth rate constant over exchange rate constant) times (2 over conversion minus 1) (Mueller, Matyjaszewski and co-workers 1995), so dispersity near one requires the exchange to be much faster than growth.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Derived from the kinetic equations with chain-length-independent rates and negligible termination; the Gold and exchange formulas are recalled from memory and not read in this pass. Missing: valid versions when termination and chain-length-dependent rates are included, with error bounds.
- type: dispersity as function of rate-constant ratios
- used: used by polymer chemists to choose chain-transfer agents
- mark: own
- source: prior

### R: Carothers equation with imbalance: in step-growth polymerisation of equal-functionality monomers with stoichiometric ratio r (at most one) of the two functional groups, the number-average degree of polymerisation at conversion p of the limiting groups is (1 plus r) over (1 plus r minus 2 r p), reaching at most (1 plus r) over (1 minus r) at full conversion; the distribution is the most probable (Flory) one. A one percent excess of one group caps the chain at about 200 units.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Exact for random reaction without loops or side reactions (Carothers 1936, Flory 1936); the 200-unit figure is arithmetic from the formula. Missing: designs that self-correct imbalance (A-B monomers and 1:1 salts do it chemically), with a proved bound for given feed error and side-reaction rate.
- type: closed-form limit on chain length from feed accuracy
- used: used in every step-growth process (polyester, nylon)
- mark: own
- source: prior

### R: Jacobson-Stockmayer ring-chain equilibrium: in reversible polymerisation (ring-opening, transesterification, equilibrating polycondensation) the equilibrium concentration of a ring of n units falls as n to the power minus 5/2 for Gaussian chains, and below a critical monomer concentration only rings exist; above it the extra monomer forms linear chains and the ring concentrations are pinned at their critical values.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Derived from the Gaussian end-to-end distribution (Jacobson and Stockmayer 1950); real stiff short rings deviate (strain). Not read in this pass. Missing: a rigorous version for excluded-volume chains, and a design rule for suppressing cyclics in reversible routes at given monomer concentration.
- type: equilibrium distribution of rings and chains
- used: used in design of equilibrium ring-opening and in recycling by ring-closing depolymerisation
- mark: own
- source: prior

### R: Stockmayer composition distribution: in terminal-model copolymerisation at fixed instantaneous feed, the composition of a chain of N units is nearly Gaussian about the instantaneous mean F with variance F times (1 minus F) times K over N, where K depends on the reactivity ratios and feed (K equals 1 for ideal random Bernoulli sequences, below 1 for alternating tendency); chains therefore differ in composition by a spread that shrinks only as one over the square root of chain length, even with zero drift in the feed.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Stockmayer 1945; recalled, not read here. Combines with the Skeist drift result already held to give the full bivariate distribution. Missing: the analogue for programmed (time-varying) feeds, giving the composition spread of a gradient copolymer.
- type: composition spread as function of chain length
- used: used in copolymer characterisation
- mark: own
- source: prior

### R: Open: reachable sequence ensembles of a one-pot copolymerisation with a programmed monomer feed. In the terminal model with ideal living growth, a chain begun at time s receives its k-th unit from the feed at time s plus k over growth rate, so the ensemble of sequences is a family of Markov chains with time-varying transition matrices indexed by start time. The question is which target ensembles (for example a gradient with a stated composition profile and spread, or a periodic block pattern) are reachable, and what is the feed that reaches them; no source read states a characterisation.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: open
- detail: The statement of the model is mine (from the held first-order-Markov leaf and the kinetics above); the question is precise enough for a prover: given a target law on sequences of length n, decide whether a feed schedule exists within a tolerance. Missing: the necessary conditions from the Markov structure and any converse.
- type: reachability of sequence statistics by feed control
- used: not used outside the field
- mark: own
- source: prior

### R: Stereosequence statistics as a test of mechanism: in vinyl polymerisation the proportions of meso and racemo dyad, triad and pentad sequences follow Bernoulli statistics for chain-end control with independent choices (dyad probability P_m: [mm] equals P_m squared, [rr] equals (1 minus P_m) squared, [mr] equals twice P_m times (1 minus P_m), so 4 [mm][rr] over [mr] squared equals 1); first-order Markov statistics for penultimate-unit control; and a different two-parameter form for enantiomorphic-site control, so measured triad and pentad ratios discriminate mechanisms and give catalyst error rates.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: proven
- detail: Classical (Coleman and Fox; Bovey). The test is necessary, not sufficient: two mechanisms can give the same triad ratios. Not read in this pass. Missing: a design theory that gives, from a catalyst's per-step stereo-error, the stereoblock length distribution and its dependence on conversion and temperature.
- type: statistical test of mechanism from sequence data
- used: used for polypropylene and polylactide catalyst characterisation
- mark: own
- source: prior

### R: Open: a formal grammar of polymerisation reactions (reaction templates for addition, ring-opening, condensation, coordination and so on, each with its predicted chain-length and sequence statistics) with a search procedure that returns monomers, mechanism and conditions that reach a target polymer with a guarantee of reachability. S6 (section 7.4) states no retrosynthesis method for polymers exists and there is "no library of reaction templates for polymerization", although experimental synthesis data is plentiful.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: open
- detail: A result would be a formal system in which each template carries a computable output distribution and a decidable applicability condition, so that "this polymer is reachable by this route" is a checkable statement. Missing: the template language and the semantics of an output distribution.
- type: formalisation problem for a synthesis planner
- used: not used outside the field
- mark: in source
- source: S6

### R: Open: certified numerical solution of polymerisation population balances with chain-length-dependent rate constants (diffusion-controlled termination, for example). With chain-length-independent rates the generating-function and moment equations close; with chain-length dependence the full distribution must be discretised (the discrete Galerkin approach of Wulkow and the Predici software are standard), and I know of no a posteriori error bound that a prover could check.
- topic: CHEM.soft.polymer-synthesis-and-sequence-control
- status: open
- detail: Statement from memory of the field; not verified against a page. The precise open question is a rigorous error estimate for a discretised infinite system of coupled equations with polymer-specific rate laws.
- type: verified numerics for infinite reaction systems
- used: standard software, uncertified
- mark: own
- source: prior

## Link hints
- Assembly index equals smallest grammar with V-837: the fewest-steps-and-separations question for any length and irregular sequence is this problem
- Assembly index equals smallest grammar with V-844: planning of any sequence-defined build uses it
- Assembly index equals smallest grammar with V-038: reliable build sequence for atomically precise manufacture has the same constructive-complexity structure
- Depth of the build graph with V-838: a no-protecting-group one-unit-at-a-time route has depth n; convergent routes cut it
- Persistent-copy thermodynamic limits with V-565: sets the work needed for enzyme-free copying of master templates
- Persistent-copy thermodynamic limits with V-592: a track-reading chain builder is a copier and obeys the same cost bound
- Parabolic growth and strand separation with V-565: names the obstacle to exponential template copying
- Kinetic proofreading limits with V-604: accuracy of a programmed track assembler bounded by stacked discrimination
- Eigen error threshold with V-565: length limit for bulk copying by a designed copier
- Taylor-Aris dispersion with V-839: reactor theory behind a programmed distribution
- Reachability of chain-length distributions with V-839: the open continuous-feed version
- Dispersity formulas with V-047: tells which rate ratio to tighten for narrow chains; sequence-drift bound needs the same kinetic input
- Programmed-feed sequence reachability with V-047: sequence drift in one pot is the failure of this question
- Stockmayer composition spread with V-047: the unavoidable composition spread of finite chains
- Polymerisation grammar with V-836: the planner leaf in formal form
- Polymerisation grammar with V-842: an autonomous synthesiser needs the same templates
- Carothers imbalance with V-058: tracking chain-length distribution in recycling needs the same closed forms
- Jacobson-Stockmayer rings with V-056: ring-chain equilibrium governs clean depolymerisation to monomer
- Population-balance certification with V-058: guaranteed product spec needs verified chain-length tracking

## Impressions
Two results look most transferable. The assembly-index equivalence is a one-page proof that connects the question "how few synthesis operations build this sequence" to a mature field (grammar compression); the steps now missing are the chemistry-shaped cost terms. The flow-reactor result shows that a designed distribution can be built from a simple reactor plus a mixture model, and its open mathematical core is a deconvolution with a positivity constraint and a stated resolution limit. The copying bounds (S4) and proofreading limits are precise and unused by synthetic chemists; they are the natural statements for a machine-checked proof about a sequence-defined copier. The classical formulas (Carothers, Gold, Stockmayer, Jacobson-Stockmayer) are proven and short but I recalled them, so a checking pass should read the originals before any is used in a link.

## Not covered
Sequence-property prediction with neural networks and its data requirement (arXiv 2507.21902, read only in the value pass); catalyst design for stereocontrol; metathesis and coordination-insertion kinetics beyond tacticity; solid-phase and electrochemical per-step chemistry (PMC7242481); branching and gelation statistics beyond Flory-Stockmayer (held in the parent note); controlled radical polymerisation kinetic simulation (a 2021 three-dimensional RAFT simulation paper was listed but not read); quantum-computer simulation of polymerisation kinetics (arXiv 2609.08432, listed, not read).
