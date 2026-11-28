# CHEM.materials.ceramics-and-glasses: Ceramics and glasses (result pass)

## Before reading
Results about ceramics and glasses come in five kinds. (1) Exact laws inside a stated model: Griffith strength from flaw size, the thermal-shock parameter, the channel-cracking critical thickness, the ion-exchange stress profile, the master sintering curve. (2) Theorems about the amorphous state: constraint counting and its exact algorithm (already held), exact results for glassy dynamics in solvable models (kinetically constrained models, the infinite-dimension hard-sphere solution). (3) Runaway and stability results for processing: thermal runaway in flash sintering. (4) Open design questions with only correlations behind them: glass-forming ability, the onset of fast dissolution of waste glass, the mixed alkali effect, the mechanism of ultrafast sintering, sintering-distortion compensation. (5) Small solvable models of composition rules, such as the regular-solution threshold for entropy-stabilised oxides. Already held for this topic: Weibull weakest-link statistics with proof testing (RP-767), variational fracture (RP-768), rigidity theory of glass networks including the molecular-conjecture algorithm (RP-769), the sintering laws of Herring, Jander and the parabolic growth law, Brouwer defect diagrams, the Kepler conjecture, the cluster-expansion hardness result and the error budget of computed glass conductivity (RP-2087, RP-2088). I do not repeat those. Unaided list before reading: Griffith and Inglis; flaw tolerance at small size; thermal shock; channel cracking of films; transformation toughening; master sintering curve; Hopper's exact coalescence; reachability of shapes by viscous sintering; flash-sintering runaway; ion-exchange stress; East model and glassy dynamics; the infinite-dimension glass solution; ideal glass question; nucleation and glass stability; waste-glass Stage III; mixed alkali effect; constraint theory and viscosity; regular-solution threshold for high-entropy oxides.

## Sources
- S1 | https://arxiv.org/pdf/2603.23423 (Luo, Ultrafast Sintering, a 2026 perspective) | read in full: no (abstract, introduction, sections 2.2 and 2.3 on electric field effects, section 5 mechanisms and outlook, conclusions) | ultrafast sintering routes, mechanism hypotheses, open questions | new leaves: 2
- S2 | https://arxiv.org/pdf/1512.04307 (a mathematical model for flash sintering by Joule heating) | read in full: no (abstract, introduction, conclusions with the criterion; model derivation and reductions not read) | thermal runaway criterion as blow-up of a reaction-diffusion problem | new leaves: 1
- S3 | https://arxiv.org/pdf/1212.2956 (Chleboun, Faggionato, Martinelli, time scale separation in the low temperature East model: rigorous results) | read in full: yes (about 10 pages, short note) | rigorous results on a kinetically constrained model of glass | new leaves: 1
- S4 | https://www.osti.gov/servlets/purl/1396058 (Trivelpiece, Rice, Pantano, Pennsylvania State University final report 2017, glass composition and solution speciation effects on Stage III dissolution) | read in full: no (summary and section 5 conclusions; experimental sections not read) | what is and is not known about the onset of Stage III | new leaves: 1
- S5 | https://arxiv.org/pdf/1605.03008 (Charbonneau, Kurchan, Parisi, Urbani, Zamponi, glass and jamming transitions from exact results) | read in full: no (abstract, contents, section 5.2 equilibrium sampling and 5.3 the Gardner line) | exact solution of hard spheres in infinite dimension | new leaves: 2
- S6 | https://arxiv.org/pdf/1505.07880 (Wang and Bauchy, ion-exchange strengthening of glasses: atomic topology matters) | read in full: yes (short, about 5 pages) | stress profile formula, anomaly of the dilation coefficient, isostatic networks expand most | new leaves: 1
- Search summary only: one web search on Stage III glass dissolution (journal articles, PNNL and CEA reports; results contrasted on whether seeding with zeolite changes durability; Stage III seen at temperatures as low as 22 degrees Celsius) | read in full: no (search summary) | | new leaves: 0
- Contradicted belief: the physics literature, based on simulations, had assumed time-scale separation continues up to the equilibrium length scale in the East model (the Evans-Sollich super-domain picture); S3 proves the ratio of relaxation times stays bounded there. Also I had assumed flash sintering needed a special field effect; S1 reports that comparable densification occurs with intense infrared heating alone at about 200 degrees Celsius per second, so heating rate and temperature, not the field, are the main driver.

## Result leaves
### R: Griffith strength: a brittle plate with a through crack of length 2a under tension fails at stress sqrt(2 E' gamma / (pi a)) (E' the plane modulus, gamma the surface energy per area, so the toughness is 2 gamma), and an elliptical hole of semi-axes a and b multiplies the nominal stress at its end by 1 + 2a/b (Inglis 1913); the strength of a ceramic or glass part is therefore set by its largest crack, and sharp cracks at fixed length are far more dangerous than rounded holes.
- topic: CHEM.materials.ceramics-and-glasses
- status: proven
- detail: Exact within linear elasticity (Griffith 1921, Inglis 1913, from memory). The measured toughness of glass is a few times the surface energy bound because of bond-rupture and relaxation at the tip.
- type: exact law inside model
- used: yes, to size inspection and proof tests
- mark: own
- source: prior

### R: Flaw tolerance at small size: a brittle plate of thickness below a critical size of order (toughness squared) divided by (modulus times theoretical strength squared), roughly tens of nanometres for typical mineral, does not break from a crack at all but fails at the ideal strength with the flaw having no effect; this explains why bone mineral platelets and nanowires reach their theoretical strength (Gao, Ji, Jaeger, Arzt, Fratzl 2003).
- topic: CHEM.materials.ceramics-and-glasses
- status: proven
- detail: Derived in a cohesive-zone model (from memory, not read). Missing: a version for three-dimensional bodies of any shape with a stated defect distribution, and the extension to glass fibres with surface chemistry.
- type: critical size for flaw insensitivity
- used: used as a design principle for nanostructured composites
- mark: own
- source: prior

### R: Thermal shock parameter: when a brittle plate at uniform temperature is suddenly cooled at its surface by an amount delta T, the largest tensile stress at the surface is E alpha delta T / (1 - nu) times a factor between 0 and 1 that depends on the Biot number (heat transfer coefficient times thickness over conductivity); crack initiation therefore needs delta T above sigma_f (1 - nu)/(E alpha) for the sudden quench, and resistance for finite heat transfer is sigma_f (1 - nu) k / (E alpha) (Kingery, Hasselman).
- topic: CHEM.materials.ceramics-and-glasses
- status: proven
- detail: Exact thermoelastic solution for the plate (Biot-number dependence given by series), from memory. Missing: a proved design rule for complex shapes and for crack arrest after initiation (Hasselman's second parameter).
- type: exact model plus parameter
- used: yes, in ranking refractories and glass cookware
- mark: own
- source: prior

### R: Channel cracking of a film: a thin brittle film of thickness h under tensile misfit stress sigma on a substrate (as in drying coatings, sintered layers and glaze) cracks in channels when the steady-state energy release rate Z sigma^2 h / E' reaches its toughness Gamma, with Z about 1.976 for a film and substrate of equal stiffness and tabulated for other stiffness ratios (Beuth 1992; Hutchinson and Suo 1992), so the critical crack-free thickness is Gamma E' / (Z sigma^2) and it falls as the square of the stress.
- topic: CHEM.materials.ceramics-and-glasses
- status: proven
- detail: Exact steady-state result with numerically evaluated constants (from memory, not read). Missing: cracking when stress varies through the thickness, as in drying fronts, with a proved critical drying rate; this is the gap behind crack-free printing and drying of ceramics.
- type: critical thickness
- used: yes, for coatings and thin-film devices
- mark: own
- source: prior

### R: Transformation toughening: when zirconia particles of volume fraction f transform with dilatational strain epsilon_T in a stress zone around a crack, the steady-state toughness increase is proportional to E f epsilon_T times the square root of the zone height (Budiansky, Hutchinson and Lambropoulos 1983, with a constant near 0.2 for dilatation), and a rising resistance curve results; the shielding saturates once the zone is fully developed.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: Continuum result derived under a stated transformation criterion (from memory, not read). Missing: a prediction of zone height from the chemistry of the stabiliser, grain size and temperature that does not need a fitted critical stress, and a bound on the cost to strength.
- type: toughening increment
- used: yes, for zirconia ceramics
- mark: own
- source: prior

### R: Master sintering curve: if densification is limited by one thermally activated mechanism with fixed activation energy Q and the microstructure (grain size) depends only on density, then density depends on the temperature history T(t) only through the single number Theta = integral of exp(-Q/(R T(t))) / T(t) dt, so any heating profile with the same Theta gives the same density; Q is fitted from several heating rates, and a profile can be designed by choosing Theta.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: Su and Johnson 1996 (from memory, not read); it is exact only under the stated conditions, which ultrafast heating may violate (S1 hypotheses of non-equilibrium grain boundaries and of suppressed coarsening, both of which change the grain-size to density relation). Missing: a condition under which the curve still holds with two competing mechanisms and a bound on the error when it does not. A relative of the Scheil additivity rule for kinetics under a temperature programme.
- type: history-collapse law with validity condition
- used: yes, to predict sintering profiles for conventional firing
- mark: own
- source: S1

### R: Flash sintering as thermal runaway: for a ceramic with Arrhenius electrical conductivity sigma(T) heated by Joule heating and cooled by radiation, the reduced reaction-diffusion model blows up (the temperature runs away) exactly when a dimensionless heating parameter lambda exceeds a critical value lambda_c(beta) that depends on a dimensionless cooling parameter beta (case of thermally insulating electrodes), which converts to a critical electric field versus furnace temperature curve that matches the experimental flash region apart from a systematic overestimate of the critical field at low temperature; the model says that under current control the temperature goes to a stable steady state, and that the temperature is nearly uniform before the flash but not near blow-up, where it concentrates at the centre.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: Proven for the reduced models by known blow-up results; the conductivity is held fixed (sintering changes it), geometry is a cylinder and the criterion is a one-dimensional reduction. Missing: a control law that keeps a large, thick part at one temperature during the flash (the capability V-1252): the paper states that non-uniform cross-section and the near-blow-up asymptotics are future work.
- type: critical condition for runaway
- used: used to predict flash onset (a second, independent coupled thermal-electric model also agrees, per S1)
- mark: in source
- source: S2, S1

### R: Mechanism of ultrafast sintering is not settled: intense infrared heating alone at about 200 degrees Celsius per second gives densification curves comparable to flash sintering, so heating rate is a primary driver; three hypotheses remain (ultrahigh heating suppresses surface-diffusion coarsening at intermediate temperature and keeps the driving force high; heating creates non-equilibrium grain boundaries of high diffusivity; high temperature for short times creates premelted disordered boundaries, grain-boundary complexions), with reduced apparent activation energies and a pre-sintering experiment as indirect evidence, and none has a quantitative model predicting density and grain size from the heating profile, particle size and composition.
- topic: CHEM.materials.ceramics-and-glasses
- status: open
- detail: What is missing: a kinetic model, with one or two measurable parameters per material, that reproduces density and grain size over the range of heating rates from one kelvin per second to thousands, and that can be falsified between the three hypotheses; S1 asks for study of kinetics versus initial particle size and heating rate.
- type: missing kinetic law
- used: not used outside the field
- mark: in source
- source: S1

### R: Exact coalescence of viscous cylinders and the reachability of shapes: the surface-tension-driven Stokes flow by which two touching equal viscous cylinders coalesce has an exact solution by conformal map (Hopper 1984, from memory), giving the neck growth and the time to full coalescence in terms of surface tension over viscosity times radius; the flow smooths curvature, so the time-reversed problem (finding a start shape that sinters into a given target) is ill-posed in general and some target shapes are reached from no start shape.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: Hopper's solution is proven for the two-dimensional model; the statement about backward ill-posedness is by analogy with other smoothing flows and is not proven for the full free-boundary Stokes problem with densification. Missing: a characterisation of the set of shapes reachable by sintering from some pre-form with stated shrinkage and gravity, and an algorithm that returns a pre-form when the target is reachable (the capability V-1260 is that algorithm).
- type: exact solution plus open reachability question
- used: not used outside the field
- mark: own
- source: prior

### R: Ion-exchange stress profile: when smaller ions in a glass plate are replaced by larger ions at depth-dependent concentration C(z), and relaxation is neglected, the stress at depth z is minus (B E / (1 - nu)) times (C(z) minus the average of C over the plate), with B the linear network dilation coefficient (Cooper coefficient) defined from the change of molar volume with concentration, so the compressive stress profile is a linear image of the concentration profile and a given depth of compression is a diffusion-design problem; B is observed to be lower than the value from the density difference of the end-member glasses, and molecular dynamics shows isostatic (rigid but stress-free) networks show the largest expansion.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: Formula and observation from the page; the anomaly in B has no accepted explanation (page: "remains poorly understood"). Missing: a rule predicting B from composition; the inverse problem of choosing a time-dependent bath (single or two-step exchange) to reach a target stress profile, subject to the central-tension limit above which glass fragments, has no stated optimality result.
- type: exact linear relation plus unexplained coefficient
- used: yes, in cover glass for phones (Gorilla-type glass)
- mark: in source
- source: S6

### R: Rigorous glassy dynamics: in the East model (a chain of 0-1 spins in which a spin may flip only if its left neighbour is 0, with density q of zeros), the relaxation time diverges faster than any power of 1/q as q goes to 0 (super-Arrhenius, of order exp(beta^2 / (2 log 2)) at inverse temperature beta, from memory), relaxation times at length scales L and L' that do not depend on q are separated by a power of 1/q exactly when ceiling(log2 L) differs from ceiling(log2 L'), mesoscopic domains relax on time scales depending sharply on their size (dynamic heterogeneity), and, contrary to what simulations had suggested, there is no time-scale separation at the equilibrium length scale 1/q.
- topic: CHEM.materials.ceramics-and-glasses
- status: proven
- detail: Chleboun, Faggionato and Martinelli 2012 (read in full); the leading relaxation-time formula is from Aldous-Diaconis 2002 (from memory). Open from the page: whether time-scale separation is continuous at mesoscopic scales (ratio d'/d any above 1) is not settled; the East model is one-dimensional and has no known three-dimensional glass analogue with comparable theorems.
- type: rigorous results for a solvable glass model
- used: not used outside the field
- mark: in source
- source: S3

### R: Exact solution of glass and jamming in infinite dimensions: the hard-sphere fluid in the mean-field limit of infinite spatial dimension has an exact solution (Kurchan, Parisi, Zamponi and coworkers) showing a dynamical transition (mode-coupling type), an exponentially large number of metastable glassy states, a Gardner transition at which glasses fragment into marginally stable sub-basins, and critical jamming with exponents that simulations in three dimensions reproduce for several quantities.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: The solution is by the replica method (physics-level exactness), not a theorem; finite-dimensional robustness is shown numerically for some predictions and not for others (S5 separates robust and sensitive features).
- type: exact solution of a limit model
- used: not used outside the field
- mark: in source
- source: S5

### R: Ideal glass question: in the infinite-dimension solution the configurational entropy of equilibrium glassy states vanishes at a finite density (phi_K of order log d), a Kauzmann transition with a thermodynamic signature; whether such a thermodynamic ideal-glass transition exists in finite dimension, in particular in three, is open, and is a separate matter from whether metastable states exist.
- topic: CHEM.materials.ceramics-and-glasses
- status: open
- detail: S5 section 5.2 states this is "an open question". What is missing: a proof of existence or absence of a phase transition at finite density for a finite-dimensional hard-sphere or Lennard-Jones glass former; a rigorous bound would give a floor on achievable stability and on the possible age-free glass state (relevant to V-1257).
- type: existence of a phase transition
- used: not used outside the field
- mark: in source
- source: S5

### R: Nucleation and glass stability: the Becker-Doering equations of cluster growth give a metastable regime lasting a time exponential in the barrier, a critical nucleus size and a nucleation rate, and their long-time limit for large clusters is the Lifshitz-Slyozov-Wagner coarsening law (Ball, Carr and Penrose 1986, Penrose 1997, from memory); for glass-forming alloys and melts, no result converts a composition into a proven bound on the crystal nucleation rate at a given supercooling, and the Turnbull rule (reduced glass-transition temperature near 2/3) is empirical.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: Missing: a model whose parameters are measurable and which proves a lower bound on the time to first crystallisation from composition, which would turn glass-forming ability into a computed bound.
- type: metastability time bound
- used: yes, nucleation theory is used to interpret crystallisation
- mark: own
- source: prior

### R: Onset of fast dissolution of waste glass (Stage III) has no predictive rule: the rate of dissolution of borosilicate waste glass in water falls to a low residual rate (Stage II) and can later jump back to a high rate when secondary crystals (zeolites, calcium silicates) form, enhanced by high pH, high ratio of glass surface to solution volume and higher aluminium content; in a controlled series of five compositions the three blends with about 2.5 percent excess alumina went to Stage III within three years at surface-to-volume ratio 25,000 per metre, at an aluminium concentration of 50 to 60 parts per million, after 420, 778 and 905 days as the fraction of the more durable SON68 glass went from 25 to 75 percent; the trigger (supersaturation and nucleation in solution, crystallisation of the altered layer, or a layer-solution reaction) remains unidentified.
- topic: CHEM.materials.ceramics-and-glasses
- status: open
- detail: From S4 (a 2017 report): the authors write that information is lacking on the structure of the altered layer, on speciation in solution and on thermodynamic data of metastable hydrated phases. Missing: a model that, from composition and conditions, decides whether Stage III occurs within a stated time, with its error and a rule that excludes it.
- type: onset criterion
- used: not used; durability is tested over years
- mark: in source
- source: S4

### R: Constraint theory and viscosity: with counting of bond-stretching and bond-bending constraints per atom in a glass (RP-769) one obtains the isostatic composition, and models that join constraint counting with Adam-Gibbs relaxation give viscosity as a function of temperature and composition (the MYEGA equation of Mauro and coworkers, 2009: log viscosity = log viscosity at infinite temperature + (12 - that) (Tg/T) exp[(m/(12 - that) - 1)(Tg/T - 1)], with Tg the temperature of viscosity 10^12 pascal-seconds and m fragility); the temperature dependence of constraints makes Tg and m computable from a composition in several families, but the constraint counting is not derived from first principles and fails for modified or crystal-like regions.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: Formula from memory, not read. Missing: an error bound; a proof that glass relaxation, ageing and creep vanish exactly at the isostatic composition (the capability V-1257), which is observed as an intermediate reversibility window rather than a single point.
- type: model with fitted constraint counts
- used: yes, in glass design (display and cover glass)
- mark: own
- source: prior

### R: Mixed alkali effect: in a glass with two kinds of alkali ion the ionic conductivity falls by orders of magnitude at intermediate mixing while it is smooth in other properties, and the same occurs for diffusion, internal friction and chemical durability; no theory derives its depth and position from the glass structure, though the dynamic structure model (mismatch memory of sites) and percolation-channel pictures describe it.
- topic: CHEM.materials.ceramics-and-glasses
- status: open
- detail: From memory, not read. Missing: a model with measurable inputs predicting the conductivity minimum for a given pair of ions and glass family; the effect works against fast-ion glass electrolytes unless a mixed composition is avoided by design.
- type: unexplained effect
- used: not used outside the field
- mark: own
- source: prior

### R: Regular-solution threshold for entropy-stabilised oxides: in a model where n cations of equal fraction mix on one sublattice with a single mixing enthalpy per pair interaction scale delta H_mix (regular solution), the single phase is stable against separation into two phases above a temperature of order delta H_mix over (R times the logarithm of n) (the ideal mixing entropy R ln n is the largest possible); with competing compounds of fixed structure, a convex-hull test over all phases decides stability, and a single-phase rule that is correct for new compositions needs the lowest-energy competitors to be known.
- topic: CHEM.materials.ceramics-and-glasses
- status: partial
- detail: The first half is a textbook consequence of the regular solution model; the second half is the hard part (as for alloys: computing equilibria with a guarantee). Missing: a computable certificate that a multi-cation oxide is single phase at a stated temperature, including all competing phases and the oxygen atmosphere (capability V-1255).
- type: threshold in a simple model plus certificate gap
- used: used as a design heuristic for high-entropy ceramics
- mark: own
- source: prior

## Link hints
- Flash sintering as thermal runaway with V-1252: the runaway criterion is the base; the missing control law for uniform heating of a thick part is the capability.
- Mechanism of ultrafast sintering is not settled with V-1253: the capability needs the missing kinetic law.
- Master sintering curve with V-1253: history-collapse law gives a designed profile if its validity condition can be proved for fast heating.
- Master sintering curve with V-1260: a proved shape-evolution law including shrinkage is what compensation needs.
- Exact coalescence of viscous cylinders and the reachability of shapes with V-1260 and V-1259: pre-deformed printing needs a characterisation of reachable shapes.
- Channel cracking of a film with V-232: critical crack-free thickness gives the drying and layer-thickness limits in clay and ceramic printing.
- Griffith strength and flaw tolerance with V-030: strength from the worst flaw, with the small-size limit where flaws do not matter (use with the held weakest-link leaf).
- Thermal shock parameter with V-1259: hypersonic ceramic parts face thermal shock; the parameter bounds design.
- Ion-exchange stress profile with V-1256: the profile and the unexplained dilation coefficient are the chemical-strengthening part of computer-designed glass.
- Constraint theory and viscosity with V-1257: glass that does not age rests on the isostatic point and the ideal-glass question.
- Ideal glass question with V-1257: a proved floor on stability would settle whether ageing-free glass exists.
- Onset of fast dissolution of waste glass with V-1258: the capability is exactly an onset rule with proof.
- Regular-solution threshold for entropy-stabilised oxides with V-1255: certificate of single-phase stability.
- Nucleation and glass stability with V-1256 and V-1242 (bulk metallic glass, from the alloys note): glass-forming ability as a computed bound.
- Rigorous glassy dynamics (East model) with V-333: a rigorously analysed slow-dynamics model for disordered magnet-like problems; transfer is of method, not result.

## Impressions
The most transferable are the runaway criterion (any Joule-heated or exothermic self-heating process: batteries, reactors, sintering), the master-curve idea (a function of history that collapses protocols: also Scheil additivity in alloys), and the exact glass-dynamics results, whose proof tools (time-scale separation, hierarchical coalescence) are not used in materials design. The unit has strong exact laws on fracture but few theorems that connect composition to a guaranteed property; the waste-glass onset and ideal-glass questions are the two places where a missing idea (not effort) holds up a capability. Items marked "from memory" were not verified.

## Not covered
Optical glass design and dispersion limits, glass-ceramics and nucleation agents, ferroelectric domain theory and lead-free piezoelectrics (only a value, no leaf), ionic conductors in the solid state, refractories, cement and concrete, ceramic matrix composites.
