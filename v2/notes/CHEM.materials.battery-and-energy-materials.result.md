# CHEM.materials.battery-and-energy-materials: Battery and energy materials (result pass)

## Before reading
Battery materials theory comes in six groups. (1) Interface stability: whether a lithium metal surface against a solid electrolyte stays flat or roughens; linear stability analyses give exact conditions inside reduced models. (2) Thermal safety: ignition criteria for a self-heating cell (Semenov for a uniform body, Frank-Kamenetskii when the temperature varies inside) and the propagation of a reaction front along a stack of cells. (3) Thermodynamics of electrodes and electrolytes: voltage curves from the lower convex hull of formation energies, stability windows from grand-potential hulls, cluster-expansion models of ordering with exact ground states by integer programming. (4) Ageing laws: film growth that follows a linear-then-square-root law. (5) Ion transport in solids and glasses: correlation factors, activation energies and their statistical uncertainty. (6) Model reduction: porous electrode theory against microstructure. The parent note CHEM.materials.result.md already holds: the Frank-Kamenetskii critical size for thermal runaway (RP-770), Sand's time and the Monroe-Newman modulus criterion for dendrites (RP-771), and the single-particle-model observers (RP-772). The electrochemistry note holds the generalised Butler-Volmer rate theory, Marcus-Hush-Chidsey, Newman's concentrated-solution transport and phase-separating particles; the battery management note holds the monotone fast-charging result. None of those is repeated. Method note: five pages were read for this unit (see Sources); several classical statements are from memory and marked so.

## Sources
- S1 | https://arxiv.org/html/2408.03175v1 (Mosleh, Annevelink, Viswanathan, "Controlling moving interfaces in solid state batteries", 2024) | read in full: mostly. Read: abstract, introduction, dimensional analysis, the stability analysis section with the growth rate formulas, the feedback control section with the kernels and the long-range condition, the section on dependence on material properties, the discussion. Skipped: the model equations 1 to 9 in detail and the supplementary information | linear stability of a lithium solid-electrolyte interface and what feedback can stabilise it | new leaves: 4
- S2 | https://arxiv.org/pdf/1712.07427 (Larsen, Jacobsen, Schiotz, "Rich Ground State Chemical Ordering in Nanoparticles: Exact Solution of a Model for Ag-Au Clusters", 2018) | read in full: mostly. Read: abstract, introduction, results, the cluster-expansion and mixed integer programming method description, the start of the fitting section. Skipped: supplementary equations | exact ground states of a cluster-expansion energy model | new leaves: 2
- S3 | https://arxiv.org/pdf/2204.05118 (Xu and Xia, "Progress, challenges and perspectives of computational studies on glassy superionic conductors for solid-state batteries", 2022) | read in full: partly. Read: abstract, introduction, section 6 on the challenges of glass simulation (empirical potentials, cooling rate, cell size) and the conclusion. Skipped: the method surveys and the review of individual glass systems | statistical and methodological limits on computed conductivities | new leaves: 3
- S4 | https://www.osti.gov/servlets/purl/1424870 (Shurtz and Hewson, "Modeling Thermal Runaway in Lithium-ion Packs as a Function of Scale and Heat Source", Sandia, 2017 conference paper) | read in full: yes | single-cell ignition by Semenov's approach and pulsating propagation along a stack of cells | new leaves: 3
- S5 | https://arxiv.org/pdf/2108.07833 (Mohtat, Pannala, Sulzer, Siegel, Stefanopoulou, "An Algorithmic Safety VEST For Li-ion Batteries During Fast Charging", 2021) | read in full: no. Read: abstract and introduction. Not read: the method, simulations and conclusion | plating potential and mechanical stress cannot be measured; the constant-current constant-voltage rule is the fastest for charge time alone under current and voltage limits | new leaves: 0 (used in a leaf detail)
- S6 | search summaries only (two searches): on solid-state battery challenges, on thermal runaway propagation criteria (OSTI records including 1420927 "Understanding the limits of thermal runaway in lithium-ion battery systems", which I did not open) | read in full: no (search summary) | background | new leaves: 0

Overturned by pages: (a) I believed, from the parent note, that suppressing dendrites at a solid electrolyte is a question of a modulus threshold (Monroe-Newman). S1's reduced model says the uncontrolled flat interface is unstable at long wavelengths for every current whatever the mechanical constants, because of two independent mechanisms, and that stack pressure does not enter the growth rate at linear order; this is a different type of criterion (feedback needed, not a threshold). It is a model result, not an experiment, and the authors work with a reduced order model. (b) I assumed that the cell-to-cell spread of runaway would move at a roughly steady speed; S4's simulation of 128 cells shows pulsating propagation with the rate changing by several orders of magnitude, which they relate to the theory of pulsating fronts in solid fuels. (c) S3 states that a 60 millielectronvolt scatter in the computed activation energy between repeats corresponds to a factor of 1 to 2 orders of magnitude in room-temperature conductivity. My own arithmetic gives a factor of about 10 (exp(0.060 over 0.0257) at 298 kelvin) from the exponential alone, so the larger range must include the prefactor scatter; I did not resolve that.

## Result leaves
### R: The flat interface between lithium metal and a solid electrolyte is linearly unstable at long wavelengths for every current: in a reduced model with mechanical force balance, growth kinetics with a curvature-dependent overpotential and a heat balance, the growth rate sigma(q) of a sinusoidal perturbation of wavenumber q is, for small q, proportional to q times the current times [alpha_C + mu (V minus 1)] divided by (1 + mu), where V is the ratio of molar volumes (greater than one for lithium against typical electrolytes), mu a ratio of elastic moduli and alpha_C the strength of the coupling of curvature to the local current. Both terms are positive: a mechanical term (bumps pressurise the interface and drive more lithium to them) and an electrochemical term (bumps concentrate the electric field).
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: Mosleh, Annevelink and Viswanathan 2024 (S1, equations 13 and 14), proven inside a linearised reduced-order model with a flat base state; the paper does not claim experimental validation. Missing: a nonlinear analysis (void formation and loss of contact), validated parameter values, and a version with plastic flow of lithium, which the authors mention only as a higher-order effect.
- type: linear stability result in a reduced model
- used: used as a design guide in a simulation study; not validated in a device
- mark: in source
- source: S1

### R: Local stabilisers cannot restore stability: in the same model, increasing the surface diffusion of lithium, the surface tension or the bending rigidity of an interlayer lowers the maximum growth rate over wavenumbers but leaves the slope of the growth rate at zero wavenumber unchanged, so the long-wavelength instability remains whatever the values; applied stack pressure drops out of the growth rate at linear order because only changes in pressure relative to the flat state enter. This is the model's statement that stack pressure, interlayers and faster surface diffusion slow the roughening but cannot stop it.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: S1, section on dependence on material properties and the dimensional analysis (length scale surface tension over 2 pi times the lithium shear modulus). Experimental papers cited in S1 report that pressure alone does not stabilise deposition and in some cases worsens it, in line with the model. Missing: higher-order effects (plastic deformation, creep) that the paper expects to make pressure helpful.
- type: negative result for a class of remedies
- used: not used
- mark: in source
- source: S1

### R: A long-range feedback law is necessary and sufficient (in the model) to stabilise the interface: if an interlayer changes its natural curvature or conductance in response to the interface curvature through a kernel that includes a long-range part, namely the steady state of a diffusing signal from a point source (the logarithm of distance, with a decay in time e to the minus Gamma t), the growth rate at small q becomes minus (i Gamma over 2) times (1 minus the square root of (1 minus 4 B i Lambda_C divided by ((1 + mu) Gamma))), negative whenever the long-range electrochemical feedback strength Lambda_C is positive. In Fourier space stability at q tending to zero needs the electrochemical kernel to blow up like 1/q to the power p with p at least 1 and the mechanical kernel with p at least 3; feedback that is local in space and time always leaves a rough interface eventually.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: S1, equations 15 to 19 and the sentence stating the condition on p; a linear result for a thin interlayer that is translation and rotation invariant (curvature enters only through the Laplacian of the displacement). Missing: a physical interlayer that implements a diffusing signal with sources and sinks (the paper suggests inclusions that change phase under compression and release a species X), nonlinear stability, and a bound on how much lithium can be cycled before roughness grows.
- type: feedback design condition
- used: not used; proposed for materials discovery
- mark: in source
- source: S1

### R: Open: a specified interlayer material (composition, thickness, inclusion fraction) whose thermodynamics and transport give a long-range feedback of the form required by the stability condition, together with a nonlinear bound on the number of charge cycles at which the interface stays flat. S1 supplies the requirement (a diffusing signal species and an inclusion that switches phase under compression), not a material, and says its model is a benchmark for future studies.
- topic: CHEM.materials.battery-and-energy-materials
- status: open
- detail: S1 discussion. Missing: a map from the interlayer's measurable properties (diffusivity of the signal species, phase-transition pressure, conductance change) to the kernel exponents and strength, and a proof that the nonlinear system with feedback stays bounded for a stated number of cycles.
- type: design problem with a stated target condition
- used: not used
- mark: in source
- source: S1

### R: Current constriction at a void edge: if a lithium-electrolyte interface loses contact over a circular patch (a void) the current must squeeze through the remaining contact, and for a circular contact of radius a on a half space the current density diverges toward the edge like one over the square root of (a squared minus r squared) (the classical contact-resistance result), with spreading resistance resistivity over 4a. So local current at the edges of voids grows without bound in the continuum model and drives filament growth, which is the mechanism S1 names as exacerbating instability at void edges.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: The edge singularity and the 1/(4a) resistance are classical results of electrostatic potential theory (Maxwell, Holm), from memory, not read on the pages; S1 states only the qualitative fact that current density is enhanced at void edges. Missing: a dynamic law for void growth including the singularity (regularised by kinetics) with a proof of runaway versus self-limited growth.
- type: edge singularity in potential theory
- used: yes, in contact mechanics and electrodes
- mark: own
- source: S1

### R: Semenov ignition criterion for a uniform cell: if the cell temperature is uniform (small Biot number, as assumed for a single cell in S4), heat release by one Arrhenius reaction is balanced against heat loss, and a stable steady state exists if and only if the dimensionless group (release rate at ambient temperature times activation energy over R T_ambient squared, divided by the loss coefficient per unit heat capacity) is below 1 over e. Above it no steady state exists and the cell runs away. For first-order cell chemistry the critical oven temperature is therefore a computable number; S4's simulations give about 150 C for a cobalt-oxide cathode and about 220 C for a manganese-oxide cathode under their parameters.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: Semenov's theory is stated as the basis of single-cell ignition in S4; the critical value 1/e is the standard result for the lumped model with the exponential linearisation (my statement, not on the page). The oven-test temperatures are model outputs of S4 with a calorimetry-derived mechanism (table 1 of S4), not measurements. Missing: certificates for multi-reaction kinetics with consumption of reactants and radiation, and a statement of how conservative the 1/e rule is when the temperature is not uniform (Frank-Kamenetskii regime, held in the parent note).
- type: exact ignition criterion for a lumped model
- used: yes, for abuse-test interpretation
- mark: in source
- source: S4

### R: Pulsating propagation of runaway along a cell stack: in a simulation of 128 pouch cells with a single-temperature-per-cell model and a hot end, the reaction front does not move at a steady speed; its speed varies by several orders of magnitude, because conduction ahead of the front lowers the total enthalpy and the peak temperature at the front, and the speed depends exponentially on the peak temperature (speed roughly A exp(-E over R T_peak)), after which the front enters preheated material and accelerates. This matches the pulsating-front instability of solid fuel combustion (Matkowsky and Sivashinsky 1978, as cited by S4).
- topic: CHEM.materials.battery-and-energy-materials
- status: partial
- detail: S4 section 4 (figures 2 and 3) and conclusions. The simulation is one-dimensional with homogenised cells; S4 says further work is needed to understand the multi-stage mechanism. From memory, the steady front becomes unstable when the Zeldovich number (activation energy times temperature rise over R T_b squared) exceeds a critical value of about 2 plus the square root of 5 in the simplest solid-fuel model; I have not checked that value against the page. Missing: a proof of the instability for the cell-stack model with two reactions, and a bound on the time-averaged speed.
- type: front instability in a reaction-conduction model
- used: not used
- mark: in source
- source: S4

### R: Open: a design rule with a proof for pack safety: given only bounds on the heat released per cell and the heat capacity, the minimum thermal resistance (insulation thickness) between cells such that a runaway in one cell cannot ignite a neighbour, independent of the cell chemistry. S4 presents a chemistry-independent framework and says its authors know of no system-level tool that predicts the range of processes in runaway, but gives no sufficiency theorem for a barrier.
- topic: CHEM.materials.battery-and-energy-materials
- status: open
- detail: S4 introduction and conclusions. The lumped energy balance with a conduction path, the Semenov group of the neighbour and the released heat of the hot cell could give such a bound for the first neighbour; missing is the proof that covers multi-step kinetics, radiation and venting, and the spreading over many cells (for which the pulsating front must be handled).
- type: missing safety certificate
- used: not used; the current approach is test-based (S4)
- mark: in source
- source: S4

### R: Voltage curve from the convex hull: the average voltage of a lithium electrode between two compositions Li x1 and Li x2 of a host is minus [E(Li x2 host) minus E(Li x1 host) minus (x2 minus x1) E(Li metal)] divided by ((x2 minus x1) times the electron charge), and the equilibrium voltage curve of a host is piecewise: constant in every two-phase region (by the Gibbs phase rule the chemical potential of lithium is fixed while two phases coexist) with steps at the vertices of the lower convex hull of formation energies, smooth in single-phase solid solutions.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: From memory (Aydinol, Kohan, Ceder and co-workers 1997; Gibbs phase rule). Not on the pages read. Missing: entropy (configurational and vibrational) in the solid-solution regions, which needs a cluster expansion and Monte Carlo, and kinetic effects that make the observed curve differ from equilibrium.
- type: thermodynamic identity
- used: yes, to compute voltage profiles from first-principles energies
- mark: own
- source: prior

### R: Exact ground states of a cluster expansion by integer programming: an energy model with pair and higher interactions between occupation variables on a fixed lattice (a cluster expansion, complete as a basis for any function of the configuration) becomes a mixed integer program by adding one binary variable per cluster with linear constraints, and a solver then returns the provably lowest-energy ordering. This was done for every composition of a 309-atom Mackay icosahedral Ag-Au nanoparticle (4.7 times 10 to the 91 orderings for Ag154Au155), giving 99 compositions on the lowest convex hull, with strongly ordered onion-like and facet-patterned ground states that are not core-shell, Janus or mixed, and with no shell showing monotonic Au content. Excited states are obtained by adding a constraint that forbids the previous solution.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: Larsen, Jacobsen and Schiotz 2018 (S2). The energies came from a cluster expansion fitted to the effective-medium potential (not first-principles), so the ordering is exact for the model only; the authors note that stochastic methods cannot say how close to optimal they are. A pseudo-Boolean approach for bulk alloys is cited as parallel work. The same cluster-expansion machinery describes lithium-vacancy ordering in intercalation hosts. Missing: bounds on how a truncation or fitting error in the expansion coefficients moves the ground state, and a certified answer for first-principles energies.
- type: certified optimum for a lattice model
- used: research use for alloy and nanoparticle ordering
- mark: in source
- source: S2

### R: Ground states of general cluster expansions are hard in the worst case: with unrestricted pair interactions of both signs on a three-dimensional lattice the problem contains the Ising spin glass ground state problem, which is NP-hard (Barahona 1982), while for planar lattices it is polynomial; so the integer-programming solution of the 309-atom instance rests on the structure of the interaction set, not a general guarantee.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: From memory (Barahona 1982 for the three-dimensional spin glass and the planar polynomial case). S2 uses mixed integer programming without a complexity statement. Missing: a characterisation of the interaction sets for which the program solves in polynomial time or with a small gap, and bounds on solve time versus system size for lattices relevant to batteries.
- type: worst-case hardness with practical exact method
- used: not used
- mark: own
- source: prior

### R: Electrochemical stability window and interface reactions from a grand-potential hull: for an electrolyte or electrode held at lithium chemical potential mu (the electrode potential), the equilibrium decomposition products are the phases on the lower convex hull of the grand potential (energy minus mu times the number of lithium atoms) over the elements present, so the window of stability is the interval of mu in which the compound itself stays on the hull; for an interface between two materials the reaction energy per atom as a function of the mixing ratio is the minimum over the hull of the combined composition. This is a linear programme and gives the thermodynamic limits of interfaces such as sulfide electrolytes against lithium metal.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: From memory (Ceder, Ong, Mo, Richards and co-workers 2010 to 2016; the same hull structure as the Pourbaix leaf in the parent note). Not on the pages read. Missing: a criterion for when a thermodynamically unstable electrolyte is kinetically stabilised by a passivating layer (the film that forms must be electronically insulating and ionically conducting and keep its thickness), which S1 and the battery literature treat only case by case.
- type: convex hull as certificate
- used: yes, in high-throughput electrolyte screening
- mark: own
- source: prior

### R: Linear-parabolic law for film growth on the anode: if a film of thickness x grows by a reaction at the film-lithium interface with rate constant k and the reactant crosses the film with diffusivity D (steady diffusion), then x squared over D plus x over k equals 2 times the reactant concentration times molar volume times time (the Deal-Grove structure), so capacity loss grows linearly in time while reaction-limited and as the square root of time when diffusion-limited. The square-root shape is what is usually seen for solid electrolyte interphase growth on graphite in storage.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: From memory (the Deal-Grove model of oxidation applied by analogy to battery ageing; S5 lists solid electrolyte interphase growth at elevated temperature as a cause of capacity fade and says temperature plays a significant role, without stating this law). Missing: a growth law under cycling, with volume change cracking the film, and a rule that predicts its parameters from the electrolyte composition.
- type: moving-boundary growth law
- used: yes, in capacity fade models
- mark: own
- source: S5

### R: Statistical limit of computed ionic conductivities of glasses: in the melt-quench simulation of Li3PS4 glass, repeated ab initio runs started from the same glass structure gave activation energies that differ by up to 60 millielectronvolts, and since conductivity depends on the activation energy through exp(minus E over kT), the spread at room temperature (about a factor of 10 from the exponential alone, by my arithmetic; S3 says 1 to 2 orders of magnitude) is as large as the difference between candidate compositions; crystalline Li3PS4 phases gave repeatable barriers. Simulated cooling rates (about a kelvin per picosecond) are many orders of magnitude above laboratory rates (1 to 100 kelvin per second), and calculated densities and diffusivities depend on cell size.
- topic: CHEM.materials.battery-and-energy-materials
- status: partial
- detail: S3 section 6 (the 60 meV spread, cooling-rate gap and cell-size dependence); the error propagation through the exponential is my own calculation. Missing: a confidence statement (how many independent glass samples of what size give the activation energy to within 10 meV; with a spread of 60 meV between runs, the standard error falls as one over the square root of the number of samples, so about 36 samples for 10 meV), and a theorem or empirical law relating properties at fast cooling to those at slow cooling.
- type: error budget for a simulated property
- used: not used
- mark: in source
- source: S3

### R: Open: certified prediction of a transport coefficient of a glass from simulation, with error bars that cover the structural randomness of the quench: an estimator of the ionic conductivity of a composition from an ensemble of simulated glasses whose confidence interval is justified, including the effect of cooling rate and cell size. S3 lists the three limits (potentials, cooling rate, cell size) as unresolved and sees machine-learned potentials as the remedy for the cost, not for the cooling rate gap.
- topic: CHEM.materials.battery-and-energy-materials
- status: open
- detail: S3 section 6 and conclusions; the formulation as an estimator with a confidence interval is mine. Missing: a theory of how the transport coefficient varies with cooling rate (for example through the fictive temperature) with a bound for extrapolation.
- type: missing uncertainty quantification
- used: not used
- mark: in source
- source: S3

### R: Tracer and vacancy diffusion correlations: for diffusion of an ion by a single vacancy on a lattice, the tracer diffusion coefficient equals the random-walk value times a correlation factor f below one because a jumped ion tends to jump back; f is known exactly in one dimension (zero for single-file) and numerically exact in higher dimensions (about 0.78 for face-centred cubic, 0.73 for diamond, from memory); the Haven ratio, the ratio of tracer to charge diffusion coefficient, equals f for an uncorrelated vacancy mechanism and departs from it when ions move together, and values below one are used as evidence of concerted migration in fast ion conductors.
- topic: CHEM.materials.battery-and-energy-materials
- status: proven
- detail: From memory (Bardeen and Herring 1951, Compaan and Haven; used in S3-type simulation analysis, where S3 mentions the Haven ratio). Missing: exact results for concerted migration in the structures of fast conductors, and a way to infer the migration mechanism from conductivity data alone with a proved identifiability statement.
- type: exact correlation factors
- used: yes, in interpreting ionic conductors
- mark: own
- source: S3

### R: Open: an a priori error bound between the pseudo-two-dimensional porous electrode model used in battery design (concentration in spherical particles coupled to electrolyte transport across the electrode) and a simulation resolving the microstructure of the electrode, as a function of the microstructure statistics (tortuosity, particle size distribution, contact area). Rigorous homogenisation exists for periodic and statistically stationary media (held in the mathematics notes) but not for the full nonlinear electrochemical system with phase change and mechanics.
- topic: CHEM.materials.battery-and-energy-materials
- status: open
- detail: Own; not found on any page read. Missing: a homogenisation theorem for the Poisson-Nernst-Planck type system with intercalation boundary conditions and a quantitative error estimate in the scale ratio.
- type: model reduction error bound
- used: the reduced model is used for design without a bound
- mark: own
- source: prior

## Link hints
- Interface instability and long-range feedback condition with V-577 and V-026: a lithium-metal solid-state cell whose interface regulates itself needs an interlayer that supplies the diffusing-signal feedback; the model gives the exponents required.
- Local stabilisers cannot restore stability, pressure drops out at linear order, with V-026: contact kept intact at low pressure cannot rely on pressure and rigid coatings alone.
- Current constriction at a void edge with V-577 and V-026: cell cycle life limited by void growth, where a bounded edge model is missing.
- Semenov criterion and the open pack-safety certificate with V-154: a temperature limit that is guaranteed for a pack, from heat bounds and barrier resistance, independent of chemistry.
- Pulsating propagation with V-154 and V-300: heat spread behaviour of a pack and of any reacting stack; a worst-case speed bound would support design of barriers.
- Voltage curve from convex hull and grand-potential interface hull with V-198 and V-028: electrolytes designed by computer to stability targets, and a rule on which computed interfaces can exist.
- Cluster expansion exact ground state with V-005 and V-200: a certificate that no more stable ordering was missed for a stated lattice model, and phase diagrams computed from the chemistry.
- Cluster expansion hardness with V-005: a bound on what an integer-programming certificate can promise for lattice models.
- Film growth law and ageing laws with V-163 and V-296: electrolyser and battery lifetime from a design model needs growth laws under cycling.
- Glass conductivity uncertainty with V-198 and V-577: electrolytes selected by computed conductivity need the spread of the simulation reported as a confidence interval.
- Porous electrode model error (open) with V-089: multiscale models with controlled error from molecules to equipment scale.

## Impressions
The most transferable object is S1's stability analysis: it turns the folk question "will pressure or a coating stop dendrites" into an exact statement in a model (growth rate for small wavenumbers is fixed by two positive terms that no local change can remove) and gives a precise condition on the feedback kernel (power p at least 1 and at least 3) that a materials designer could aim at. That is a design problem with a stated target, and a nonlinear version would be a new theorem. The other strong leaf is the exact ground state of a cluster-expansion model by integer programming, which is the one case here of a certificate in a materials model; its hardness caveat is a clean open question. Thermal-safety theory is old (Semenov, Frank-Kamenetskii) and covers single bodies; the stack propagation result shows that the interesting dynamics are of a pulsating front, for which no safety bound exists. Statistics of simulated transport properties of glasses are the weakest area: conclusions about which composition conducts better are within the noise of the method.

## Not covered
Intercalation phase-separation theory (held in the electrochemistry note); lithium plating kinetics and fast-charge optimal control (battery management note); sodium-ion and other chemistries (an arXiv review of sodium solid-state batteries appeared in the search and was not opened); fuel cell and electrolyser materials; photovoltaic materials (see electronic materials unit); mechanical degradation of particles (diffusion-induced stress) and fracture; the supplementary derivations of S1; first-principles methods for transition-metal oxide cathodes.
