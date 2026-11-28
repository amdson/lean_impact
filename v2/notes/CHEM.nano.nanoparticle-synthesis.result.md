# CHEM.nano.nanoparticle-synthesis: Nanoparticle synthesis (result pass)

## Before reading
The theory of nanoparticle synthesis produces: (1) rate-equation and population-balance solutions for how a size distribution evolves under nucleation, monomer capture, ripening and coalescence (Becker-Doring, Lifshitz-Slyozov-Wagner, Smoluchowski, Reiss's diffusion-limited focusing, Privman's burst-nucleation model); (2) thermodynamic constructions for equilibrium shape and structure (Wulff, Winterbottom, magic-number clusters); (3) the mathematics of how little a measurement says about the structure made (the pair distribution function from scattering is a histogram of distances, which does not determine a structure); (4) design results about reactors and control loops (Taylor-Aris dispersion for flow reactors, Bayesian optimisation regret bounds for self-driving laboratories, optimal monomer feed profiles); (5) honest open problems: the free energy of a few-nanometre particle, the rates at which small aggregates merge, shape selection, scale-up invariance. Existing leaves already cover Wulff, nucleation-and-growth guarantees (partly), Becker-Doring and Johnson-Mehl-Avrami kinetics, so I add what those leave out. Unaided I listed: Reiss focusing, LSW family and its selection problem, Winterbottom, homometric structures, Taylor-Aris, Brus quantum-dot formula and linewidth, Gaussian-process bandit regret, magic-number clusters, Lennard-Jones cluster global minima. The reading added Privman's exact non-diffusive growth solution, the Dubrovskii analytic ripening spectra for size-linear capture, the non-monotonic particle chemical potential, and the Bayesian-optimisation structure-targeted synthesis.

## Sources
- S1 | https://arxiv.org/pdf/0806.4644 | read in full: no (abstract, sections 1 to 4 covering size selection, singlet-driven growth and burst nucleation, and section 6 open problems; section 5 on aggregation skimmed) | Privman 2008 review of diffusional nucleation, uniform colloid formation and open problems | new leaves: 5
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12655161/fullTextXML | read in full: no (abstract, introduction and conclusions; derivations and the gold-nanodroplet fit skimmed) | Dubrovskii and Leshchenko 2025 analytic Ostwald-ripening spectra for size-linear capture coefficients | new leaves: 2
- S3 | https://www.osti.gov/servlets/purl/2571827 | read in full: no (abstract, significance, introduction and discussion; methods and supplement not read) | Kim et al 2025 PNAS liquid-phase electron microscopy and theory of size-dependent growth, non-monotonic chemical potential | new leaves: 3
- S4 | https://arxiv.org/pdf/2505.13571 | read in full: no (abstract, introduction and discussion; methods overview and robotic hardware skimmed) | Anker et al 2025 autonomous structure-targeted synthesis of gold nanoparticles by matching pair distribution function to a simulated target | new leaves: 2
- S5 | https://arxiv.org/pdf/2409.06825 | read in full: no (abstract and the first half of results; an experimental paper, used only for the observation that size focusing can come from oriented attachment plus ripening) | Ali and Gates 2024 lithium tantalate nanoparticles by size focusing | new leaves: 0
- Seen only as a search summary: the Gorshkov-Privman companion paper arXiv 1006.0533 (opened but only the abstract and introduction read, same content as S1) and the 2025 nanoprecipitation review arXiv 2511.14627 (read in full: no (search summary)).

## Result leaves
### R: Singlet-driven growth in the non-diffusive approximation is exactly solvable by characteristics: for monomer capture rate Gamma(s) per aggregate of s units (proportional to s to the one third for diffusion), the size distribution at time t is the initial distribution transported along characteristics, N(s,t) equals N(u,0) times Gamma(u) over Gamma(s) with u set by the integral of ds over Gamma, driven by a single clock tau(t) equal to the time integral of the monomer concentration; the absolute width of the peak never decreases, so narrow relative width comes only from fast growth of the mean size before diffusive broadening acts
- topic: CHEM.nano.nanoparticle-synthesis
- status: proven
- detail: Privman and co-workers (S1, equations 7 to 21); proved within the approximation that neglects the second-derivative (diffusive) term and takes new small aggregates as inhibited; the author warns that this underestimates the width when the initial peak is sharp.
- type: exact transport solution
- used: models of uniform colloid and metal nanoparticle synthesis
- mark: in source
- source: S1

### R: Open: optimal monomer feed profile: given the exact transport solution (single clock tau equal to the integral of monomer concentration), choose the supply rate rho(t) of monomers to minimise the final relative width subject to a mass budget and a nucleation barrier that must stay high; the paper reports that slowly decaying supply protocols give peaked distributions but poses no optimality proof
- topic: CHEM.nano.nanoparticle-synthesis
- status: open
- detail: S1 states that protocols of slowly decaying supply exist that give peaked distributions; the control problem (minimise relative width, with the diffusion correction included) is a one-dimensional optimal control problem that is not solved. Missing: existence of an optimum, its form, and a bound on the narrowest reachable relative width.
- type: optimal control
- used: not used outside the field
- mark: own
- source: S1

### R: Burst nucleation model: with monomer concentration c over equilibrium c0, the critical cluster size is n_c equal to the cube of (8 pi a squared sigma over 3 kT ln(c over c0)), the supercritical production rate is K_n n_c c squared times the exponential of minus the barrier over kT, subcritical embryos thermalise to a Boltzmann distribution, and at large times the supercritical distribution is a truncated Gaussian with maximum at n_c, with n_c growing asymptotically linearly in time
- topic: CHEM.nano.nanoparticle-synthesis
- status: partial
- detail: Privman and co-workers (S1 section 4). Valid as a model; the author states it is at best approximately valid for real syntheses (surface tension treated as the bulk value or fitted; shape and restructuring of small clusters neglected).
- type: kinetic model with closed form
- used: fitting of CdS and gold colloid data
- mark: in source
- source: S1

### R: Open: the rate at which very small aggregates merge in solution: two-stage models of colloid formation fit data only when the merging rate of two single particles is multiplied by a bottleneck factor of order one thousandth or smaller, which the author calls too drastic, or when merging is allowed up to a cutoff size of 15 (gold) to 25 (cadmium sulfide); a derivation of small-aggregate merging and restructuring rates from the particle physics is missing
- topic: CHEM.nano.nanoparticle-synthesis
- status: open
- detail: S1 section 6. The cutoffs agree in magnitude with the size (about 18 molecules) beyond which a silver bromide cluster develops a bulk-like core in the only available simulation. Missing: a first-principles rate for small-aggregate compaction and merging.
- type: missing rate
- used: not used outside the field
- mark: in source
- source: S1

### R: Open: quantitative prediction of the shape distribution of nanoparticles and colloids: shape results from the balance of interior restructuring, surface monomer transport and detachment of attached units, which are neither quantified nor easy to measure and would need very large simulations
- topic: CHEM.nano.nanoparticle-synthesis
- status: open
- detail: S1 states this is an important open challenge; size distributions are modelled with shape set to compact spheres. Missing: a model whose shape-distribution output can be compared to data.
- type: missing model
- used: not used outside the field
- mark: in source
- source: S1

### R: Lifshitz-Slyozov-Wagner coarsening has a family of scaled solutions: the late-stage size distribution, written in terms of size over critical size, is universal but is indexed by a constant c, and mass conservation holds only for c up to a maximum; the classic choice c equal to its maximum is correct for infinite initial spectra, while finite spectra with a largest nucleus select other values of c, so the selection depends on the earlier growth history; solutions are not all attracted to the classical one
- topic: CHEM.nano.nanoparticle-synthesis
- status: proven
- detail: S2 states the family and the dependence on prehistory; the rigorous statement that convergence to the classical self-similar profile occurs only for initial data with a specific behaviour at the maximum size is due to Niethammer and Pego (1999 to 2001), from memory. Missing: a way to predict c from the nucleation stage of a synthesis.
- type: universality with history-dependent selection
- used: ripening models in catalysts and quantum dots
- mark: in source
- source: S2

### R: Ostwald ripening with capture coefficients linear in size (surface islands competing for diffusing adatoms, vapour-liquid-solid droplets after the flux is switched off) has analytic scaled size distributions: for dimension d of 3 or 2 the distribution over size is monotonically decreasing, discontinuous at zero, satisfies the mass sum rule for every Lifshitz-Slyozov constant c between 0 and d plus 1, is infinite at the origin for c at most 1 and finite beyond with blocking point at (c over c minus 1) to the power 1 over d, and the scaled spectra take the Family-Vicsek scaling form
- topic: CHEM.nano.nanoparticle-synthesis
- status: proven
- detail: Dubrovskii and Leshchenko 2025 (S2), validated by fitting gold droplets catalysing nanowire growth on silicon; the choice of c for the physical problem and the case where capture coefficient grows linearly only asymptotically (very large diffusion-to-flux ratio) are left to future work.
- type: exact scaling solutions
- used: modelling of catalyst droplets for nanowire growth
- mark: in source
- source: S2

### R: Small-particle chemical potential is non-monotonic: for few-nanometre particles the chemical potential deviates strongly from the Gibbs-Thomson equation, because ligands bind more strongly at edges and vertices than on faces (together with translational, rotational and configurational contributions); the formation free energy of an n-mer then has a minimum at a finite radius r* and a barrier at a larger radius r**, and under supersaturation the growth rate is negative between r* and r** ("anti-Ostwald" dynamics); the theory reproduces the mean and variance of size and size-dependent growth profiles of platinum nanoparticles tracked by liquid-phase electron microscopy
- topic: CHEM.nano.nanoparticle-synthesis
- status: partial
- detail: Kim et al 2025 (S3). The paper contradicts the classical single-barrier nucleation picture that I held; it says classical theory cannot explain monodisperse formation (Frenkel's earlier argument that colloid monodispersity is inconsistent with the classical equilibrium size distribution). The theory needs the size-dependent chemical potential and the diffusion-influenced association rate as inputs.
- type: model with fitted inputs
- used: in-situ electron microscopy interpretation
- mark: in source
- source: S3

### R: Open: compute the size-dependent chemical potential and the monomer association rate of a ligand-covered nanoparticle from first principles (statistical thermodynamics of mesoscopic systems combined with computation), so that the size distribution at any monomer supply rate and temperature can be predicted without fitting
- topic: CHEM.nano.nanoparticle-synthesis
- status: open
- detail: S3 states the theory needs these two quantities and suggests statistical thermodynamics plus machine learning; facet-dependent rates for cube formation are named as a further extension. Missing: a calculation with error bounds.
- type: missing input
- used: not used outside the field
- mark: in source
- source: S3

### R: General relation among the time-dependent mean, variance and size-dependent growth rate of a growing nanoparticle ensemble, consistent with the chemical fluctuation theorem known from gene expression; it explains why faster monomer supply gives stronger size focusing and why particles that grow only by monomer addition are narrower than those that also coalesce
- topic: CHEM.nano.nanoparticle-synthesis
- status: partial
- detail: S3 gives the relation in the supplementary material (not read); the physical reading is in the discussion. Missing: a proof of a bound on variance in terms of growth-rate gradient and supply rate for general size-dependent chemical potential.
- type: fluctuation relation
- used: not used outside the field
- mark: in source
- source: S3

### R: Reiss growth focusing: for diffusion-limited growth the radius obeys d(r squared)/dt equal to the same function of time for every particle, so the width of the distribution in r squared stays constant while its mean grows and the relative width falls; for reaction-limited growth at constant rate the width in r stays constant; with Gibbs-Thomson dissolution, focusing holds only when the supersaturation keeps the critical radius below the smaller particles
- topic: CHEM.nano.nanoparticle-synthesis
- status: proven
- detail: Reiss 1951 for the diffusion-limited result and later work (Sugimoto; Talapin and co-workers; Rempel) for the competition with dissolution. S1 states the same fact in the general form that growth mechanisms by diffusion broaden the distribution in absolute terms. Missing: a precise criterion for the supersaturation window that guarantees narrowing at all later times.
- type: focusing law
- used: hot-injection quantum dot syntheses
- mark: own
- source: prior

### R: Open: a control law for a batch or flow reactor with proved narrowing: choose temperature and precursor addition schedules (nucleation burst, then diffusion-limited growth with supersaturation held above a size-dependent threshold, then stop before ripening) such that the final relative width is bounded by a stated function of mixing time, nucleation time and reaction rate
- topic: CHEM.nano.nanoparticle-synthesis
- status: open
- detail: The ingredients are proved separately (burst nucleation separates in time; Reiss focusing; ripening broadens late), but no theorem joins them with mixing; S1 notes that other coarsening processes broaden the distribution after the burst. Missing: the composed bound, including finite mixing time.
- type: control guarantee
- used: not used outside the field
- mark: own
- source: S1

### R: Homometric structures: the pair distribution function of a nanoparticle is the histogram of all interatomic distances, and non-congruent finite point sets with identical distance multisets exist (for example the sets {0,1,4,10,12,17} and {0,1,8,11,13,17} on a line, Bloom 1977; general homometric pairs by Rosenblatt and Seymour from polynomial factorisation), so a measured scattering pattern need not identify a structure uniquely; for generic points in three dimensions whether the distance multiset determines the set up to congruence is not fully settled
- topic: CHEM.nano.nanoparticle-synthesis
- status: partial
- detail: Classical crystallography (Patterson 1939 and later); the generic-uniqueness question for finite sets is the turnpike and beltway problem family. S4 states that multiple decahedral models fit equally well and that multi-modal data would help tell structurally degenerate cases apart. Missing: a classification of which target structures are uniquely recoverable from the pair distribution function.
- type: non-identifiability result
- used: structure refinement of nanoparticles from total scattering
- mark: own
- source: S4

### R: Structure-targeted synthesis loop: Bayesian optimisation of reagent amounts and illumination, scored by agreement of measured pair distribution function and total scattering with a simulated target pattern, reached a target 5 nanometre decahedral gold nanoparticle in 41 experiments and a face-centred cubic one in 9 further runs using prior data, at a cycle of about 17 minutes and gold concentration of 3.5 millimolar (above the usual 1 millimolar limit)
- topic: CHEM.nano.nanoparticle-synthesis
- status: partial
- detail: Anker et al 2025 (S4). Reproducible patterns at repeated conditions; the product was 7.5 nm rather than 10 nm; stability of the product and completeness of the reaction not guaranteed under 5-minute illumination. Missing: a guarantee of convergence for structure targets and an identifiability criterion (see homometric leaf).
- type: closed-loop design with empirical result
- used: synchrotron autonomous experiment
- mark: in source
- source: S4

### R: Gaussian-process bandit regret: for upper-confidence-bound optimisation of an unknown function with Gaussian-process prior and noisy evaluations, cumulative regret after T evaluations is at most of order the square root of T times beta_T times the maximum information gain gamma_T, with gamma_T growing only polylogarithmically for squared-exponential kernels, so the number of experiments to find a near-optimal recipe is bounded in terms of kernel smoothness and dimension; no such bound is known for categorical variables such as order of additions or choice of reagent
- topic: CHEM.nano.nanoparticle-synthesis
- status: partial
- detail: Srinivas, Krause, Kakade and Seeger 2010 for continuous parameters; the autonomous-synthesis literature uses these optimisers (S4) without the bound being checked for reaction recipes. Missing: regret bounds covering mixed continuous and sequence-valued recipes, and for objectives that are scattering patterns.
- type: sample-complexity bound
- used: self-driving laboratories
- mark: own
- source: prior

### R: Winterbottom construction: the equilibrium shape of a crystal on a substrate is the Wulff shape truncated by a plane at a height set by the adhesion energy (Young-Dupre relation), existing and unique for convex surface-energy data; for nanoparticles in ligand solution the surface energies depend on ligand coverage so the equilibrium shape depends on ligand chemical potential
- topic: CHEM.nano.nanoparticle-synthesis
- status: proven
- detail: Winterbottom 1967; existence and uniqueness by the same minimisation as Wulff (an existing leaf). Missing for design: the shape-selecting ligand effect as a computable function of ligand binding energies, and the kinetic shape (not equilibrium), which S1 names as unsolved.
- type: shape construction
- used: supported catalyst particle models
- mark: own
- source: prior

### R: Open: certified global minimum energy of a many-atom Lennard-Jones cluster (and other pair potentials): numerical searches (basin hopping, genetic algorithms) find the icosahedral, decahedral and fcc minima and the magic numbers 13, 55 and 147 for the Mackay icosahedron, with the 38-atom truncated octahedron as the famous hard case, but no proof of global optimality exists for sizes beyond a handful of atoms
- topic: CHEM.nano.nanoparticle-synthesis
- status: open
- detail: Records of Wales and Doye (Cambridge Cluster Database) up to a few hundred atoms; a certificate would need a global lower bound on the energy over all configurations. Relevant to which structure (decahedral or fcc) is thermodynamically preferred at a given size.
- type: global optimisation certificate
- used: structure assignment of metal clusters
- mark: own
- source: prior

### R: Brus formula and linewidth budget for quantum dots: the band gap of a semiconductor dot is the bulk gap plus a confinement term proportional to one over the radius squared minus a Coulomb term proportional to one over the radius, so the relative size dispersion needed for an emission linewidth is the linewidth divided by the product of the radius and the derivative of the gap with respect to radius; a 5 percent radius dispersion gives an inhomogeneous width of about ten percent of the confinement energy
- topic: CHEM.nano.nanoparticle-synthesis
- status: partial
- detail: Brus 1984 effective-mass formula (approximate for small dots); the budget calculation is my own arithmetic from it. It turns a spectral target into a distribution target, which is the specification a synthesis must meet.
- type: specification translation
- used: display and lighting quantum dots
- mark: own
- source: prior

### R: Taylor-Aris dispersion for flow synthesis: in laminar flow through a tube of radius a at mean speed u, solute spreads along the tube with effective diffusivity D plus u squared a squared over 48 D after times longer than a squared over D, so residence times in a plain tube are far broader than plug flow, and segmented (gas-liquid) flow with recirculation in the liquid slugs restores narrow residence time distributions; narrow residence time distribution is a precondition for narrow size distribution in continuous nanoparticle synthesis
- topic: CHEM.nano.nanoparticle-synthesis
- status: proven
- detail: Taylor 1953 and Aris 1956 for tubes; the connection between residence time distribution and product size distribution is by convolution of the single-residence-time size law with the residence time distribution. Missing: a design bound combining dispersion, nucleation time and growth, for reactors with solids that foul.
- type: exact transport law
- used: flow reactors for quantum dots and gold nanoparticles
- mark: own
- source: prior

### R: Open: scale-up invariance: a synthesis protocol with a guarantee that the size distribution is unchanged when volume is multiplied by a large factor, as a function of the ratio of mixing time to nucleation time (a Damkohler-type criterion) and of heat-transfer scaling; at present scale-up changes particle size by amounts that are found by experiment
- topic: CHEM.nano.nanoparticle-synthesis
- status: open
- detail: The mixing-time condition is known qualitatively (nucleation must be much faster than mixing is uniform, or mixing much faster than nucleation) but there is no theorem for a population balance coupled to a flow field. S1 notes monomer production kinetics are poorly known, which blocks a complete model.
- type: invariance guarantee
- used: not used outside the field
- mark: own
- source: S1

### R: Size focusing can arise from oriented attachment followed by ripening: in a solvothermal lithium tantalate synthesis the 3 to 4 day product is a bimodal mixture of agglomerated sub-10 nanometre particles and 200 to 300 nanometre particles, and after 5 to 7 days the product is 200 to 500 nanometre particles with 200 plus or minus 5 nanometre width at 5 days, tunable by time, which departs from a pure-ripening unimodal broadening
- topic: CHEM.nano.nanoparticle-synthesis
- status: partial
- detail: Ali and Gates 2024 (S5), experimental evidence only, with a mechanism proposed from time-series electron microscopy. Missing: a quantitative model reproducing the bimodal-to-unimodal sequence; it is a data point for what any growth theory must explain.
- type: observation
- used: tunable nonlinear optical nanoparticles
- mark: in source
- source: S5

## Link hints
- Exact transport solution and the feed-profile control problem with V-039: narrowing guarantee for nanoparticle recipes is exactly a control law for monomer supply
- Reaction control bound (open) with V-039: composed bound joining burst nucleation, focusing and mixing
- Small-particle chemical potential (open input) with V-039: predicting size and shape distribution without fitting
- Homometric structures with V-212: identification of what was made from a scattering pattern is limited by non-identifiability
- Homometric structures with V-580: honest error rates require knowing when patterns cannot distinguish structures
- Structure-targeted synthesis loop with V-578: a recipe that works in another laboratory needs a convergence and identifiability guarantee
- Taylor-Aris dispersion with V-205: flow reactors for solids and the residence-time requirement
- Scale-up invariance with V-207: a continuous line assembled from reactors checked on paper needs size-distribution invariance across scale
- Bayesian optimisation regret with V-211: autonomous laboratory choosing precursors and heating schedules needs sample-complexity bounds for categorical choices
- Lennard-Jones cluster certificate with V-005: the guarantee-of-no-missed-structure problem in crystal structure prediction is the large-cluster version
- Brus linewidth budget with V-039: the narrow-distribution target is set by an emission linewidth
- LSW family selection with V-012: designed particle ensembles that must not coarsen need the selection of the scaled solution

## Impressions
The cleanest new objects are the exact solutions (characteristics for singlet capture, Dubrovskii spectra) and the non-identifiability of structure from the pair distribution function: the last is a statement about what a closed loop can ever know, and it has not been put into the autonomous-laboratory literature in this form. The open leaves are control and input problems (feed profile, merging rates, small-particle free energy) where a missing idea, not effort, stands between the theory and a recipe with a guarantee. A page overturned my belief that classical nucleation with a single barrier is adequate for few-nanometre particles: the 2025 liquid-phase microscopy result says it is not.

## Not covered
Plasmonic and shape-controlled synthesis (seeded growth, etching), core-shell and alloy segregation, atomic layer and gas-phase routes, mechanisms of ligand exchange, nanoparticle self-assembly (held elsewhere), colloidal stability and DLVO theory, and the machine-learning literature on synthesis prediction (seen as search summaries in the value pass only).
