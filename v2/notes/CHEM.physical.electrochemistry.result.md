# CHEM.physical.electrochemistry: Electrochemistry (result pass)

## Before reading
Electrochemical theory produces results of four kinds. (1) Thermodynamic and measurement constraints: what can and cannot be defined or measured (the potential of one electrode, the activity of a single ion), and how equilibrium is organised (Pourbaix diagrams, already held). (2) Kinetic laws for charge transfer: Butler-Volmer, Marcus, Marcus-Hush-Chidsey, and their generalisations to concentrated solutions and solids, where the form of the rate law is a theorem given its assumptions. (3) Continuum theories of the electrolyte and double layer: Poisson-Boltzmann, Poisson-Nernst-Planck and their modified, size-aware and correlation-aware versions, with mathematical results on existence, convergence to equilibrium and structure-preserving numerics. (4) Constructions for simulation: how to hold an electrode at a chosen potential in a computer, and what ensemble such a scheme samples. Designed-system content is thinner than in other topics; the nearest to design are the bounds that a reaction scheme puts on the best overpotential, and the numerical schemes that keep physical laws exact. Already held (not repeated): Stillinger-Lovett sum rule and Debye screening, Pourbaix convex hull, Marcus theory, impedance realisability (RP-801), Sand-time onset of dendrites (RP-771), Poisson-Nernst-Planck for ion channels (RP-1126), no like-charge attraction in mean field (RP-1452), the controlled-potential simulation rule (T-M06), the Sabatier principle (RP-817).

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/2308.01740 (Andersson and Zhang, "Molecular dynamics simulations of metal-electrolyte interfaces under potential control", short review, 2023) | read in full: partly. Read: abstract, introduction, section 2.1 and 2.2 (Fermi level, work function, Volta potential), section 3.1 (grand canonical density functional theory and the fictitious-electron potentiostat), and section 5 (summary and outlook). Not read: sections 3.2 and 3.3 and section 4 | how to hold an electrode at a potential in simulation | new leaves: 3
- S2 | https://arxiv.org/pdf/2409.16704 (Chaudhuri and Maurer, "Challenges in the theory and atomistic simulation of metal electrodeposition", review, 2025) | read in full: partly. Read: abstract, introduction, the section "Open questions driving the need for new simulation methods" and the conclusions and outlook. Not read: the methods sections | what is missing between atoms and measured currents in electrodeposition | new leaves: 3
- S3 | https://arxiv.org/pdf/1208.1587 (Bazant, "Theory of chemical kinetics and charge transfer based on nonequilibrium thermodynamics", Accounts of Chemical Research, 2013) | read in full: partly. Read: abstract, introduction, the conclusion with its list of predictions. Not read: the derivations (equations 7 to 56) | generalised Butler-Volmer and Marcus kinetics, phase-separating battery particles | new leaves: 3
- S4 | https://arxiv.org/pdf/1010.3490 (Bazant, Storey, Kornyshev, "Double layer in ionic liquids: overscreening versus crowding", 2011) | read in full: yes for the main text up to the discussion of the free energy functional and the figures, and the supplement on the correlation term; the final results section on capacitance fits only skimmed | a continuum theory of the ionic-liquid double layer | new leaves: 2
- S5 | arXiv abstract pages via the arXiv query interface: 1503.04029 (Poisson-Nernst-Planck with nonlinear diffusion), 2309.03459 (energy-dissipative scheme for modified Poisson-Nernst-Planck), 2611.16615 (optimal control of Stokes-Nernst-Planck-Poisson) | read in full: no (abstract only) | recent mathematical results on ion transport | new leaves: 3
- S6 | WebSearch result summaries (two queries): equivalence of grand-canonical and capacitor models (ChemRxiv), Hormann comparison of constant-potential and constant-charge, a 2026 perspective on machine-learned potentials under applied potential, the Bai-Bazant curved Tafel result in LiFePO4 | read in full: no (search summary) | statements about constant charge versus constant potential and about Marcus-Hush-Chidsey | new leaves: 2
- S7 | no page (from memory, marked own) | read in full: not applicable | remaining leaves | new leaves: 4

Overturned by pages: S3 corrected a view I had that Butler-Volmer is only wrong for curved Tafel plots: the Account states Butler-Volmer rests on a dilute-solution approximation and that rate laws for phase-separating solids need variational chemical potentials; the reaction rate at a surface undergoing a phase transformation was a real open question. S1 stated the electrode potential and the Fermi level are exactly related only at zero surface charge, and that experimental potentials change by the same amount as the double-layer potential but "have nothing to do with the actual electric potential drop" (quoting Trasatti); I had treated the absolute scale as a matter of convention only. The Landau-Ginzburg theory in S4 contradicted my belief that overscreening was beyond continuum theory: a fourth-order Poisson equation with one correlation length reproduces it.

## Result leaves
### R: Constant-potential molecular simulation can be realised in two routes that are conceptually the same: (a) a grand canonical half-cell, in which the number of electrons is a dynamical variable driven by the force equal to the electrode electrochemical potential minus the target value, so that the average electrochemical potential equals the target; and (b) a canonical full cell in which the same potential difference is produced by charge transfer inside the system (counter-ions with a different work function, or an applied finite field), because two metals in contact have a Volta potential difference equal to the difference of work functions.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: S1 gives the derivation (the electron-number equations of motion, and the Volta potential equality from equality of electrochemical potentials). Missing: a proof of equivalence of the ensembles for finite electrolytes with periodic cells (the review lists the relation between schemes only as conceptual).
- type: simulation construction with stated invariant
- used: used in density functional molecular dynamics of electrified interfaces
- mark: in source
- source: S1

### R: Open: a constant-potential simulation method that works for an open system with moving ions, solvent and electrons, long enough to yield reaction rates, with pH control and a single agreed definition of the control variable. Present methods differ in the variable held fixed (Fermi level, inner potential, charge, electric displacement) and need electrostatic corrections for the homogeneous background charge in periodic cells; the machine-learned versions need long-range electrostatics that finite-cutoff models lack.
- topic: CHEM.physical.electrochemistry
- status: open
- detail: S1 section 5 (finite-field methods still being applied to metal-electrolyte interfaces; machine-learned potentials expected to be needed beyond slabs and short dynamics); S6 (a 2026 perspective names scarcity of training data and the small size and short time of grand-canonical density functional theory). Missing: an algorithm with a proved correct ensemble and an error bound, usable with learned potentials. Related held leaf: T-M06.
- type: missing algorithm with correctness proof
- used: not used outside the field
- mark: in source
- source: S1

### R: Impossibility of a thermodynamic absolute electrode potential: the potential difference between two phases of different composition (metal and solution) and the activity of a single ionic species cannot be measured by any thermodynamic experiment, because only electrochemically neutral combinations of ions enter the equilibrium conditions; only changes of the Galvani potential difference are accessible, and the work function at zero surface charge links the scale to vacuum by convention.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: Guggenheim 1929 (from memory); S1 quotes Trasatti saying the measured potential "has nothing to do with the actual electric potential drop across the interface", though they change by the same amount when the electrode is polarised. Missing: nothing in thermodynamics; what is missing is a simulation reference scale whose error is bounded.
- type: impossibility of measurement
- used: used in choosing reference electrodes
- mark: own
- source: S1

### R: Generalised Butler-Volmer kinetics: for a reaction at a concentrated or solid interface the rate is a function of the free energy of reaction expressed through variational chemical potentials (derivatives of the Gibbs free energy functional, defined also out of equilibrium), with a transition state free energy that depends on activities; this gives a reaction rate that vanishes at equilibrium and generalises the Cahn-Hilliard and Allen-Cahn equations, the Poisson-Nernst-Planck equations and Butler-Volmer.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: Bazant and coauthors 2009 and the 2013 Account (S3; derivations not read). Derived under transition-state assumptions, not proved from molecular dynamics. Missing: a derivation from a microscopic model of a phase-separating solid with a bound on the error.
- type: thermodynamically consistent rate law
- used: used in battery models of phase-separating electrodes
- mark: in source
- source: S3

### R: Predicted consequences of the generalised theory for phase-separating battery particles (as listed in S3): intercalation waves at low current; quasi-solid solutions with suppressed phase separation at high current; relaxation to striped phases in partially filled particles; size-dependent nucleation by surface wetting; and a mosaic instability in which particles of a porous electrode switch one by one rather than together because each is bistable.
- topic: CHEM.physical.electrochemistry
- status: partial
- detail: S3 lists these as predictions of the theory and as agreeing with lithium iron phosphate experiments; the proof status of each (stability of the mosaic state, existence of the waves) was not read. Missing: theorems on the stability of mosaic and wave solutions and the conditions on current at which phase separation is suppressed.
- type: dynamical predictions for a phase-field reaction model
- used: used to design particle size, coating and current in battery electrodes
- mark: in source
- source: S3

### R: Marcus-Hush-Chidsey kinetics: for a metal electrode the rate of electron transfer is the Marcus rate integrated over the Fermi distribution of electron energies; unlike Butler-Volmer it saturates at large overpotential (the Tafel plot curves and the current does not grow without bound), with a symmetric transfer coefficient that decreases with overpotential.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: Chidsey 1991 for the integrated form (from memory); S6 summary reports curved Tafel plots matching it in carbon-coated lithium iron phosphate electrodes over a range of temperatures (Bai and Bazant 2014). Missing: the theory for coupled ion-electron transfer and for porous electrodes with concentrated ions (S3 says the generalisation to concentrated solutions exists but is not tested widely).
- type: rate law beyond Butler-Volmer
- used: used in modelling of outer-sphere electron transfer and battery electrodes
- mark: own
- source: S6

### R: Open: a theory that connects atomistic quantities (reaction free energy, overpotential-dependent activation energy, exchange current density) to measured Tafel slopes, transfer coefficients and voltammograms, including solvent reorganisation, ion pairing and coupled ion-electron transfer. At present the simulations give the overpotential, exchange current and reaction free energies but linking them to the measured Tafel slope on a realistic electrode is described as still problematic.
- topic: CHEM.physical.electrochemistry
- status: open
- detail: S2 conclusions: unusually high or potential-dependent Tafel slopes in electrodeposition suggest solvent dynamics and ion rearrangement matter; coupled ion-electron transfer theories need parametrisation from ab initio data. Missing: a calculation that predicts the Tafel slope with a stated uncertainty for one non-trivial system.
- type: missing derivation chain from atoms to current
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: a rate theory of electronucleation that outputs the current transient and growth mode of electrodeposition from atomistic parameters without fitted input. Atomistic simulation can describe local adsorption and nucleus formation, continuum models can describe extended growth with parameters that lack atomic-scale links, and no framework joins femtosecond electron transfer to macroscopic growth.
- topic: CHEM.physical.electrochemistry
- status: open
- detail: S2, "open questions" and "conclusions". Missing: an upscaling theorem or algorithm with a bound; benchmarks (S2 asks for standard benchmarks on overpotential, exchange current density, nucleation rate and morphology).
- type: missing multiscale link
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: ab initio simulation of the coupling between interfacial ion and electron transfer and mass transport in the electrolyte, in one predictive framework. S2 states this coupling is still not developed in a predictive manner, even though mass transport, double-layer formation and potential gradients are separately captured by continuum simulation.
- topic: CHEM.physical.electrochemistry
- status: open
- detail: S2 conclusions. Missing: a coupling scheme with an error bound between atomistic reaction rates and continuum transport.
- type: missing coupling scheme
- used: not used outside the field
- mark: in source
- source: S2

### R: Continuum double layer of ionic liquids with overscreening and crowding: a free energy with a negative squared-curvature term in the electrostatic potential (correlation length of the order of the ion size) and a lattice-gas entropy of ions and holes gives a fourth-order modified Poisson equation with a flat mean-field charge density at the surface; it predicts overscreening (more counter-charge in the first layer than on the electrode, then alternating layers) at low voltage and crowding of counter-ions at high voltage, with capacitance falling with voltage like the inverse square root.
- topic: CHEM.physical.electrochemistry
- status: partial
- detail: Bazant, Storey, Kornyshev 2011 (S4). The model is phenomenological; the supplement notes that the same fourth-order equation is exact for point charges at weak and strong coupling (Santangelo 2006) and a good approximation at intermediate coupling. Missing: a systematic derivation of the correlation length from the molecular model and a statement of validity range at high concentration.
- type: continuum theory with two competing mechanisms
- used: used in supercapacitor modelling
- mark: in source
- source: S4

### R: Newman's concentrated-solution transport: a binary electrolyte at finite concentration needs three independent transport coefficients (conductivity, the transference number and the salt diffusion coefficient), not the two of dilute theory, because Onsager reciprocity and the Gibbs-Duhem relation leave three of the six pairwise ion-solvent coefficients free; a predictive electrolyte design must supply all three from molecular structure.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: Newman and coworkers 1960s to 1990s (from memory, not read). Missing: calculation of the three coefficients from the molecular composition of a concentrated or ionic-liquid electrolyte (V-198 says first-principles electrolyte prediction remains unsolved).
- type: exact transport structure
- used: used in battery models
- mark: own
- source: prior

### R: Poisson-Nernst-Planck systems with nonlinear diffusion have a unique steady state when the drift potentials are uniformly convex, and for a sufficiently small drift strength the solutions converge to it at an exponential rate, proved by entropy-dissipation methods, building on global existence via the Wasserstein gradient-flow structure (Kinderlehrer, Monsaingeon, Xu).
- topic: CHEM.physical.electrochemistry
- status: partial
- detail: abstract of arXiv 1503.04029 (S5, abstract only). Missing: convergence for strong drift and for realistic models with size effects and reactions at electrodes.
- type: convergence to equilibrium with rate
- used: not used outside the field
- mark: in source
- source: S5

### R: Structure-preserving numerics for modified Poisson-Nernst-Planck equations (steric and dielectric effects): a second-order in time, finite-volume scheme exists that proves existence of positive numerical solutions, original energy dissipation, mass conservation and preservation of steady states at the discrete level, unconditionally in the time step.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: abstract of arXiv 2309.03459 (S5, abstract only). Missing: coupling to reacting boundaries, to flow, and to the fourth-order correlation terms of S4.
- type: algorithm with proved invariants
- used: not used outside the field
- mark: in source
- source: S5

### R: Limiting potential from a reaction cycle: for an electrocatalytic cycle of n proton-electron steps with free-energy changes that depend on potential in a known way (computational hydrogen electrode), the lowest potential at which all steps are downhill is the largest step free energy over the elementary charge; the minimum overpotential over all spacings is reached when all steps are equal, and any linear correlation between the binding energies of intermediates fixes the spacing and sets a floor on the overpotential.
- topic: CHEM.physical.electrochemistry
- status: partial
- detail: Norskov and coworkers 2004 (computational hydrogen electrode) and Man, Koper, Rossmeisl and coworkers 2011 (scaling floor for oxygen evolution about 0.37 volt), from memory, not read. The floor is a consequence of empirical scaling relations, not a theorem; held leaves RP-1774 and RP-817 cover scaling and the Sabatier principle. Missing: a theorem about which structural classes of catalyst must obey the scaling, or a certified design that breaks it.
- type: design bound for multistep catalysis
- used: used in screening of electrocatalysts
- mark: own
- source: prior

### R: Monroe-Newman criterion for lithium dendrite suppression by a solid separator: in the linear stability analysis of a lithium electrode pressed on an elastic solid electrolyte, perturbations of the interface are suppressed if the shear modulus of the separator exceeds about twice the shear modulus of lithium, for a given current density and with exchange kinetics included.
- topic: CHEM.physical.electrochemistry
- status: partial
- detail: Monroe and Newman 2005 (from memory, not read). Linear theory only; experiments with solid electrolytes show growth along cracks and grain boundaries that the criterion ignores. Missing: a criterion that includes defects in the electrolyte; see V-026.
- type: stability criterion for a designed interface
- used: used as a design rule for solid electrolytes
- mark: own
- source: prior

### R: Equivalent circuits for impedance are not unique and the distribution of relaxation times is not recoverable stably: any positive-real rational impedance can be realised by many different networks of resistors, capacitors and inductors (Foster, Cauer, Brune), and recovering the distribution of relaxation times from the measured impedance is a first-kind integral equation, ill-posed without regularisation.
- topic: CHEM.physical.electrochemistry
- status: proven
- detail: from memory. Complements RP-801 (realisability). Missing: a measurement protocol or regularisation with a proved bound that makes the distribution of relaxation times identifiable for battery cells with several overlapping processes.
- type: non-uniqueness and ill-posedness
- used: used in battery diagnostics
- mark: own
- source: prior

## Link hints
- Open constant-potential method with V-197: the single stated obstacle there (no standard potential-control method for an open system) is this leaf.
- Newman's three transport coefficients with V-198: any computer-designed electrolyte target must be written as three coefficients; the missing step is computing them.
- Monroe-Newman criterion with V-026: solid-state layers whose contact stays intact; the criterion is the design rule whose defect-aware version is missing.
- Structure-preserving Poisson-Nernst-Planck scheme with V-309: a flow-battery stack computed to uniform performance needs schemes that keep positivity and energy dissipation exactly.
- Limiting potential and scaling floor with V-163 and V-296: electrolysers surviving varying power rely on catalysts whose overpotential floor is known.
- Marcus-Hush-Chidsey saturation with V-160: fast charging with guaranteed lifetime depends on the correct rate at high overpotential, where Butler-Volmer overpredicts the current.
- Electronucleation open problem with V-039: nanoparticle recipes with narrow size distributions are electronucleation problems when made electrochemically.
- Atoms-to-Tafel chain with V-204: a computer-found catalyst for electrochemical reactions needs the link from computed barrier to measured current.
- Generalised Butler-Volmer with V-026: phase-field reaction rates give reaction boundaries of particles that change phase during cycling.
- Equivalent circuit non-uniqueness with V-160: lifetime-guaranteed charging needs state identification that is not fooled by non-unique circuits.
- Overscreening theory with V-198: electrolyte design for ionic liquids needs a continuum double-layer model with predicted capacitance.

## Impressions
Of everything here, what looks most transferable is the structure-preserving numerics (schemes that prove positivity and energy decay) and the few exact structural statements (Guggenheim's impossibility, Newman's three coefficients, Volta-potential equality) because they define what a designed simulator or a designed electrolyte must output. The kinetic laws are the best-defined bridge to battery and electrolyser design. This topic has few clean open problems with a precise mathematical statement; most open items are statements that a simulation or theory chain is missing, which an automated prover could not target without first turning each into a precise claim. The cleanest candidates for a precise target are the open-system constant-potential ensemble with a correctness proof and the upscaling from atomistic to continuum rates.

## Not covered
Fuel-cell membrane transport, corrosion theory (passive film models), photoelectrochemistry, bioelectrochemistry, electroanalytical methods (voltammetry inversion theory beyond the impedance remark), electrokinetics and electro-osmosis, and the theory of supercapacitor porous electrodes (transmission-line models).
