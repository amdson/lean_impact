# PHYS.comp: Computational physics (result pass)

## Before reading
This subfield produces results of five kinds. (1) Error and stability theorems for designed simulation algorithms: how the bias of a molecular-dynamics integrator depends on the time step, step-size limits, stability of wave solvers and absorbing boundaries, the pollution effect for high-frequency waves. (2) Complexity statements for Monte Carlo: when the sign problem is hard, which models are provably sign-free, how step size must scale with dimension for gradient-based samplers. (3) Scaling and impossibility statements for model reduction: grid-point counts for wall-resolved versus wall-modelled turbulence simulation, the exactness of the Mori-Zwanzig projection and the open closure problem, limits of neural surrogates. (4) Design guarantees by construction: models that conserve energy or symmetry exactly. (5) A large group of "no error bound exists yet" problems on learned force fields and learned wall models. From memory before searching: Leimkuhler-Matthews BAOAB; Eyring-Kramers formula; Ewald summation error estimates; Troyer-Wiese sign problem hardness; Majorana positivity; Roberts-Rosenthal and Beskos et al. optimal scaling of Metropolis-type samplers; Yee scheme stability; Berenger perfectly matched layers; Babuska-Sauter pollution; Mori-Zwanzig; neural-operator approximation results.

## Sources
- S1 | https://arxiv.org/pdf/2503.09814 | read in full: no (via pdftotext: introduction and the summary of challenges in section 3, section 9.1 on long-range interactions in full, and the first half of section 10 on the future; not the catalogue of potentials) | Jacobs, Morgan and others, practical guide to machine-learning interatomic potentials | new leaves: 5
- S2 | https://arxiv.org/html/2204.08777 | read in full: no (introduction, the discussion of NP-hardness, section 5.2 on split orthogonal group and Majorana positivity, and the conclusion; not the details of each Monte Carlo method) | Pan and Meng, sign problem in quantum Monte Carlo (2022 review) | new leaves: 4
- S3 | https://ar5iv.labs.arxiv.org/html/cond-mat/0408370 | read in full: no (abstract and introduction only) | Troyer and Wiese, NP-hardness of the sign problem | new leaves: 1
- S4 | https://arxiv.org/pdf/2211.03614 | read in full: no (via pdftotext: abstract and introduction to the end of the review of earlier models; not the numerical experiments) | Vadrot, Yang, Abkar, machine-learning wall models for large-eddy simulation | new leaves: 3
- S5 | https://arxiv.org/pdf/1304.3269 | read in full: no (abstract, introduction, and the harmonic oscillator results; not the alanine dipeptide experiments) | Leimkuhler and Matthews, configurational sampling by Langevin integrators | new leaves: 2
- S6 | search summaries only: Fass et al. 2018 on sampling error; Klassen et al. and later "easing the sign problem"; Bose and Park, Larsson et al. reviews of wall models | read in full: no (search summary) | complexity of curing the sign problem; wall-modelling status | new leaves: 1
- Note: the search for MLIP error bounds returned no source addressing a bound on simulated observables, so the corresponding leaf is marked open from absence of evidence, not from a source stating it. S3's NP-hardness claim was criticised in S2, which says it covers only a special spin-glass case.

## Result leaves
### R: For Langevin molecular dynamics, the splitting schemes BAOAB and ABOBA (half-steps of force kick, drift and Ornstein-Uhlenbeck thermostat in a symmetric order) give exactly the right configurational average for a harmonic oscillator for all step sizes below the stability limit of the Verlet method, 2 times the square root of mass over stiffness, independent of friction, and in the high-friction limit the leading error term of the configurational average vanishes ("superconvergence"); in general the error of configurational averages is second order in the step size.
- topic: PHYS.comp.molecular-dynamics-methods
- status: proven
- detail: Leimkuhler and Matthews (S5), using a Baker-Campbell-Hausdorff expansion of the invariant measure. The expansion says nothing about the stability threshold in general nor about the effect of friction on diffusion rates.
- type: bias expansion with an optimal scheme
- used: default thermostat integrators in several molecular dynamics packages
- mark: in source
- source: S5
### R: A bound on the stability threshold of splitting integrators for general (non-harmonic, high-dimensional) potentials, and a proof that the configurational bias stays small at large time steps in the regime used in practice (not only in the limit of small steps).
- topic: PHYS.comp.molecular-dynamics-methods
- status: open
- detail: S5 states that the asymptotic expansion gives information only for small steps and cannot settle the stability threshold or overall efficiency; the superconvergence property was studied only for simple model problems. What is missing: a non-asymptotic bias and stability theorem for realistic force fields.
- type: non-asymptotic error bound
- used: not used
- mark: in source
- source: S5
### R: Impulse multiple-time-step integrators (slow forces applied as kicks every few fast steps) become unstable by resonance when the outer step approaches a multiple of half the period of the fastest vibration, so the usable outer step is bounded by the fastest mode; modified schemes (mollified impulse, constraint of the fastest modes) raise the limit.
- topic: PHYS.comp.molecular-dynamics-methods
- status: partial
- detail: Biesiadecki and Skeel 1993, Schlick and co-workers (own, from memory, not checked). Proven for linear model problems; no general guarantee for nonlinear stiff systems.
- type: instability theorem with remedies
- used: step-size choices in biomolecular simulation
- mark: own
- source: prior
### R: Eyring-Kramers law: for a reversible diffusion in a double-well potential at low temperature, the mean transition time between wells is the exponential of the barrier height over temperature times a prefactor given by the Hessian eigenvalues at the minimum and the saddle point, proved rigorously including the prefactor.
- topic: PHYS.comp.molecular-dynamics-methods
- status: proven
- detail: Bovier, Eckhoff, Gayrard, Klein 2004; Helffer, Klein, Nier 2004 (own, from memory, not checked). What is missing: results for entropic barriers, flat saddles and high dimension with many competing paths, which is where accelerated simulation methods lack guarantees.
- type: rate formula
- used: justifies reaction-rate estimates from saddle points
- mark: own
- source: prior
### R: Ewald and particle-mesh Ewald summation of long-range Coulomb forces have explicit a priori error estimates in the real-space cutoff, splitting parameter and mesh spacing, which allow the parameters to be chosen for a target force accuracy at cost of order N log N.
- topic: PHYS.comp.molecular-dynamics-methods
- status: proven
- detail: Kolafa and Perram 1992 for Ewald, Deserno and Holm 1998 for particle-mesh variants (own, from memory, not checked). The related sharp bound on Verlet pair-list buffering is held as PHY-037.
- type: error estimates for a designed algorithm
- used: every biomolecular and electrolyte simulation code
- mark: own
- source: prior
### R: Machine-learned interatomic potentials with a finite cutoff of 5 to 10 angstrom cannot represent long-range electrostatics and dispersion; they succeed for ionic liquids and molten salts because local charge neutrality screens the long-range part, but this holds for low-energy near-equilibrium states and fails for states without strong local charge neutrality.
- topic: PHYS.comp.machine-learned-surrogate-models
- status: partial
- detail: S1 section 9.1, citing Ceder and co-workers for the screening argument. The remedies (explicit Coulomb terms with charges learned from local environments, learned Ewald sums, dispersion corrections, global descriptors for small systems) are empirical; there is no theorem giving the accuracy lost at a given cutoff.
- type: locality limit
- used: informs choice of potential for electrolytes
- mark: in source
- source: S1
### R: A rigorous bound on the error of a computed observable (free energy, reaction rate, diffusion constant, phase boundary) in a simulation driven by a machine-learned potential, in terms of the potential's error measured on held-out configurations and the state sampled.
- topic: PHYS.comp.machine-learned-surrogate-models
- status: open
- detail: The search for such bounds returned only qualitative results (compensation of missing long-range terms by over-strong short-range ones, from search summaries of Sanocki and Zavadlav 2026). S1 describes validation by held-out error and benchmark property prediction. What is missing: a perturbation theory linking force-error norms to the error in the sampled distribution and in rates, including the effect of sampling states outside the training data.
- type: error propagation bound
- used: not used
- mark: own
- source: S6
### R: A single machine-learned potential that is accurate across the periodic table, including charged, long-range, magnetic and bond-breaking cases, with calibrated uncertainty and a stated domain of validity.
- topic: PHYS.comp.machine-learned-surrogate-models
- status: open
- detail: S1 states the explicit atomic-environment-function models (ACE) and equivariant graph networks appear close to optimal within present understanding, that long-range forces and excited states remain known limitations, and expects magnetic-state models within years. Pre-trained universal potentials exist at the 45 to 90 element scale (reported in S1) but are validated on benchmarks only. What is missing: certified coverage claims and uncertainty that holds out of distribution.
- type: universal model with coverage statement
- used: screening of materials; fine-tuned universal potentials
- mark: in source
- source: S1
### R: Descriptors built from body-ordered expansions of atomic environments (atomic cluster expansion) are complete, in that environments with different geometry get different descriptors once the body order is high enough, whereas descriptors based only on distances and angles to neighbours (three-body) fail to distinguish some different environments.
- topic: PHYS.comp.machine-learned-surrogate-models
- status: proven
- detail: Drautz 2019, Dusson et al. 2022 (completeness); Pozdnyakov et al. 2020 (degenerate environments for three-body features) (own, from memory, not checked). What is missing: a bound on the body order and basis size needed for a stated accuracy as a function of chemical complexity.
- type: completeness of a representation
- used: design rationale of ACE, MACE-type models
- mark: own
- source: prior
### R: The fermionic sign problem (negative or complex weights that make the statistical error grow exponentially with system size) is NP-hard in a general formulation: a polynomial-time method for all instances would solve all problems in NP; the proof uses the ground-state problem of the Ising spin glass.
- topic: PHYS.comp.monte-carlo-methods-in-physics
- status: partial
- detail: Troyer and Wiese 2005 (S3: abstract and introduction read). S2 reports the proof covers only a special spin-glass case, so it does not imply that the doped Hubbard model or frustrated SU(2) spin models are hard; what is missing is a hardness proof for a model people care about, or a polynomial method for one. Held leaf RP-644 states the NP-completeness of finding a sign-removing basis change.
- type: hardness with a stated scope limit
- used: explains why exact methods for correlated fermions stay out of reach
- mark: in source
- source: S3
### R: Determinant quantum Monte Carlo is free of the sign problem for any model whose decoupled Hamiltonian is Majorana reflection positive or has Majorana time-reversal symmetry, because the determinant of the identity plus the evolution matrix is non-negative for matrices in one component of the split orthogonal group O(n,n).
- topic: PHYS.comp.monte-carlo-methods-in-physics
- status: proven
- detail: Split-orthogonal-group theorem (S2 section 5.2 states it) and the Majorana positivity criteria of Li, Jiang, Yao, Wei and others (S2). Applies to specific symmetry classes; does not cover generic repulsive Hubbard models away from half filling.
- type: sign-free class by symmetry
- used: large-scale simulations of Majorana-positive Hubbard-type and Moire models
- mark: in source
- source: S2
### R: Sign-bound theory: for fermionic models the average sign at low temperature either decays exponentially or only algebraically in the inverse temperature, which can be decided from properties of the finite-size partition functions; algebraic cases (extended Hubbard-type and Moire lattice models) have been simulated successfully.
- topic: PHYS.comp.monte-carlo-methods-in-physics
- status: partial
- detail: Reported in the conclusion of S2 (Pan, Meng and co-workers). What is missing: a classification of which physical models fall in the algebraic case, and a method to turn an exponential case into an algebraic one.
- type: classification by scaling of the sign
- used: guides which models can be simulated at low temperature
- mark: in source
- source: S2
### R: A sign-free or polynomially signed Monte Carlo (or other exact-error) method for the doped two-dimensional Hubbard model at low temperature and realistic size.
- topic: PHYS.comp.monte-carlo-methods-in-physics
- status: open
- detail: No sign-free representation is known; S2 and S3 together say the problem is basis-dependent and hard in general but not proven hard here. Curing non-stoquastic Hamiltonians by single-qubit rotations is NP-complete (Klassen et al., from a search summary). What is missing: a proof either way for this model.
- type: model-specific hardness or algorithm
- used: not used
- mark: own
- source: S2
### R: Hybrid Monte Carlo and gradient-based Metropolis samplers have proved optimal step-size scaling in dimension N for product-form targets: random-walk Metropolis needs step of order N^(-1/2) (cost of order N per independent sample, optimal acceptance 0.234), Langevin-based Metropolis N^(-1/3) (cost N^(4/3), acceptance 0.574), and Hybrid Monte Carlo with leapfrog N^(-1/4) (cost N^(5/4), acceptance 0.651).
- topic: PHYS.comp.monte-carlo-methods-in-physics
- status: proven
- detail: Roberts, Gelman, Gilks 1997; Roberts and Rosenthal 1998; Beskos, Pillai, Roberts, Sanz-Serna, Stuart 2013 (own, from memory, not checked). Holds for product targets; for realistic correlated targets such as lattice gauge theories the scaling is empirical.
- type: scaling theorem
- used: step-size tuning in lattice field theory
- mark: own
- source: prior
### R: Mixing of cluster algorithms (Swendsen-Wang, Wolff) near the critical point: for the Potts model with three or more states on the complete graph, Swendsen-Wang mixes exponentially slowly at the critical temperature, while for the Ising model critical slowing is mild; for lattices at criticality rigorous polynomial bounds are known only in special cases.
- topic: PHYS.comp.monte-carlo-methods-in-physics
- status: partial
- detail: Gore and Jerrum 1999 for the exponential lower bound (own, from memory, not checked). What is missing: rigorous mixing times on physical lattices at criticality, which would give stopping rules with guarantees.
- type: mixing-time dichotomy
- used: critical-point simulations use these algorithms without a proved bound
- mark: own
- source: prior
### R: Wall-resolved large-eddy simulation of a flat-plate boundary layer needs a number of grid points growing as Re^1.86 in the plate-length Reynolds number, wall-modelled simulation only as Re^1.0, so wall modelling is necessary at practical Reynolds numbers.
- topic: PHYS.comp.turbulence-and-fluid-simulation
- status: partial
- detail: Yang and co-workers' estimate, reported in S4 (scaling-argument estimate, not a theorem). The equilibrium wall model, based on the law of the wall, has a known 15 percent error in wall shear stress from the log-layer mismatch and fails in non-equilibrium flow.
- type: cost scaling
- used: justifies wall-modelled design simulations
- mark: in source
- source: S4
### R: A wall model for large-eddy simulation with a stated error bound for separated, high-speed and strongly heated flows, valid at Reynolds numbers outside its calibration range.
- topic: PHYS.comp.turbulence-and-fluid-simulation
- status: open
- detail: S4: empirical models fall short in separated and high-speed flows; machine-learned models reproduce the law of the wall at unseen Reynolds numbers in channel flow, but one needs retraining and predicts a smaller von Karman constant, and the reinforcement-learning model errs below Re_tau of 1000 and above 10^6. Rumsey et al. found machine-learned gains in some flows degrade others, and a classifier that flags out-of-range inputs is one route. S4 also cites an extrapolation theorem for networks (asymptotic behaviour set by the activation function). What is missing: a certified error statement.
- type: model error bound
- used: not used
- mark: in source
- source: S4
### R: Least-squares shadowing computes the sensitivity of long-time averages of a chaotic system to a parameter when the system is uniformly hyperbolic, avoiding the exponential blow-up of the ordinary adjoint; for realistic turbulent flow, whether the long-time averages respond smoothly and whether the shadowing sensitivity converges is unproved.
- topic: PHYS.comp.turbulence-and-fluid-simulation
- status: partial
- detail: Wang, Blonigan, Qiqi and co-workers 2014 (own, from memory, not checked); the related open problems are held as PDE-040 and R2-ENG-030.
- type: sensitivity method with a validity gap
- used: research adjoint codes for turbulent flow
- mark: own
- source: prior
### R: The Yee finite-difference time-domain scheme for Maxwell's equations is second-order accurate, stable under the condition that the time step is below the grid spacing divided by the speed of light times the square root of the dimension, preserves the divergence constraint exactly in the discrete sense, and has a discrete energy; its numerical phase velocity depends on direction and frequency (numerical dispersion).
- topic: PHYS.comp.electromagnetic-simulation
- status: proven
- detail: Yee 1966; Taflove (own, from memory, not checked). What is missing: error bounds for realistic material interfaces and curved geometry that do not need a staircase approximation.
- type: stability and conservation of a designed scheme
- used: standard electromagnetic solvers
- mark: own
- source: prior
### R: The continuous perfectly matched layer absorbs waves of every angle and frequency without reflection, and the reflection from a layer of finite thickness decays exponentially with thickness; but in anisotropic media with backward-propagating waves the standard layer is unstable, and discretisation creates reflection.
- topic: PHYS.comp.electromagnetic-simulation
- status: proven
- detail: Berenger 1994 and the complex-coordinate-stretching formulation (Chew and Weedon); Becache, Fauqueux, Joly 2003 for the instability (own, from memory, not checked). What is missing: absorbing boundaries with a proved reflection bound for general media.
- type: boundary condition with a guarantee and a counterexample
- used: all open-region electromagnetic and acoustic solvers
- mark: own
- source: prior
### R: Pollution effect: for the Helmholtz equation at wavenumber k in two or more dimensions, the finite element error cannot be kept bounded by a fixed number of points per wavelength as k grows; the best fixed-order methods need the mesh size to shrink faster than 1/k, so large-aperture problems on a fixed mesh density lose accuracy.
- topic: PHYS.comp.electromagnetic-simulation
- status: proven
- detail: Babuska and Sauter 1997 (own, from memory, not checked). High-order and hp methods reduce but do not remove it. What is missing: a method with cost proportional to the number of wavelengths for general geometry without a priori knowledge of the solution.
- type: lower bound on discretisation cost
- used: explains cost of full-wave design of large metasurfaces and lenses
- mark: own
- source: prior
### R: Heterogeneous multiscale methods for problems with scale separation have error bounded by the sum of the macroscopic discretisation error, the microscopic sampling error and a modelling error that depends on the ratio of microscopic cell size to the scale of the fluctuations, with a resonance error when the cell size is not matched; the bound is proved for periodic and some random coefficients.
- topic: PHYS.comp.multiscale-methods
- status: partial
- detail: E and Engquist, Abdulle (own, from memory, not checked). Related quantitative homogenisation is held as RP-223 and RP-225. What is missing: error bounds when there is no scale separation or when passing information between scales is nonlinear.
- type: multiscale error estimate
- used: homogenisation-based material models
- mark: own
- source: prior
### R: The Mori-Zwanzig projection gives an exact equation for a reduced set of variables (generalised Langevin equation with a memory kernel and orthogonal noise), but the memory kernel is not computable without solving the full system, and closure by a Markovian or finite-memory approximation has no general error bound.
- topic: PHYS.comp.multiscale-methods
- status: partial
- detail: Mori 1965, Zwanzig 1973; closures reviewed by Stinis and others (own, from memory, not checked). What is missing: a bound on the error of the reduced model for a stated class of systems and a stated truncation of memory, in the way molecular dynamics coarse-graining needs.
- type: exact reduction with open closure
- used: coarse-grained models of polymers and fluids
- mark: own
- source: prior
### R: Neural operators and operator-learning networks approximating Lipschitz or smooth maps between function spaces require a number of parameters that grows exponentially in the inverse accuracy in general (curse of parametric complexity), while for operators with extra structure (holomorphic dependence on parameters, solution operators of some elliptic problems) algebraic rates are possible.
- topic: PHYS.comp.machine-learned-surrogate-models
- status: proven
- detail: Lanthaler and Stuart 2023 (own, from memory, not checked); universal approximation results for operators by Chen and Chen 1995. Held leaf PDE-010 asks for error certificates of such solvers; this leaf says what accuracy cannot be reached by size alone.
- type: lower bound on surrogate size
- used: cautions on neural surrogates for high-dimensional parametric problems
- mark: own
- source: prior
### R: Error estimates for physics-informed neural networks: the generalisation error is bounded by the training residual plus a quadrature error provided the underlying partial differential equation has a stability estimate; but training can fail for convection-dominated and high-wavenumber problems because the loss landscape is hard to optimise.
- topic: PHYS.comp.machine-learned-surrogate-models
- status: partial
- detail: Mishra and Molinaro 2022; Krishnapriyan et al. 2021 for failure modes (own, from memory, not checked). What is missing: a computable certificate on the error of the trained network.
- type: a posteriori style bound with a stability assumption
- used: research solvers for inverse problems
- mark: own
- source: prior
### R: Symplectic and structure-preserving neural networks and learned potentials conserve energy, momentum and symmetry exactly by construction: forces taken as the gradient of a learned scalar energy are conservative, and equivariant layers respect rotations and permutations exactly.
- topic: PHYS.comp.machine-learned-surrogate-models
- status: proven
- detail: A design property rather than a hard theorem; S1 describes this in explicit-function and equivariant graph models. It does not make the energy surface accurate. What is missing: a way to guarantee accuracy of the conserved quantity relative to the true physics.
- type: conservation by construction
- used: energy-conserving molecular dynamics with learned potentials
- mark: in source
- source: S1

## Link hints
- BAOAB sampling bias with V-544: a worked example of an error bound for a reduced simulation scheme; the open leaf asks for the non-asymptotic version.
- Eyring-Kramers law with V-544: rate formula that a bound on millisecond simulation would have to reproduce.
- Machine-learned potential error propagation (open) with V-538: the missing link between force error and observable error.
- Machine-learned potential error propagation (open) with V-196: certified trust across the periodic table.
- Long-range limit of finite-cutoff potentials with V-198: electrolyte design needs the long-range part that cutoffs cannot see.
- Long-range limit with V-197: electrode simulation with ions and solvent needs explicit electrostatics.
- Majorana-positive sign-free class with V-325: the proved sign-free models and the gap to the doped Hubbard model.
- Sign bound theory with V-325: algebraic versus exponential sign scaling decides feasibility.
- Pollution effect with V-176: lower bound on cost of full-wave simulation of large metasurface lenses.
- Perfectly matched layer instability with V-175: absorbing boundaries in inverse-designed photonic devices.
- Wall-model error (open) with V-142: needed for flow simulation of separated flow with a proved error bound.
- Wall-resolved versus wall-modelled grid scaling with V-142: cost background.
- Mori-Zwanzig closure with V-089: error control when passing between scales.
- Heterogeneous multiscale error estimate with V-089: partial template.
- Hybrid Monte Carlo scaling with V-251: step-size theory for gradient-based inference on simulators.
- Neural operator parametric-complexity lower bound with V-196: limits on learned stand-ins by size alone.

## Impressions
The cleanest transferable results are the no-go and scaling theorems (pollution effect, optimal scaling of Metropolis samplers, sign-free classes by symmetry, exact configurational averaging for a harmonic oscillator). The weakest part of the field is error propagation from a learned model to a computed observable, where the search found no theorem at all; that is a precise, checkable gap if a perturbation model (force error to sampled-distribution error) is fixed. The sign-problem results are a good case of a classification (sign-free by symmetry, algebraic versus exponential sign, hard in the general case) that could serve a design rule.

## Not covered
Lattice quantum chromodynamics algorithms in detail, tensor-network and variational Monte Carlo methods, density functional theory numerics (held under chemistry), particle-in-cell methods, smoothed-particle hydrodynamics, lattice Boltzmann stability theory, and free-energy estimator bias results (Jarzynski, Crooks estimators).
