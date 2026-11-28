# EARTH.geo: Geophysics and the subsurface (result pass)

## Before reading
Geophysics produces four kinds of result that a prover could check. (1) Inverse problems: what data from the surface determine about the interior (uniqueness theorems for the wave equation and for gravity, trade-off between resolution and variance in Backus-Gilbert theory, which parts of an image are recoverable), and algorithms for them (waveform inversion and its reformulations, with the central open question of convergence from a rough starting model). (2) Models of flow and deformation: Stokes flow with extreme viscosity contrasts in the mantle, Rayleigh-Benard convection and rigorous upper bounds on heat transport, two-phase Darcy flow in porous rock with the Buckley-Leverett solution, entropy solutions and homogenisation. (3) Stability and nucleation: rate-and-state friction gives sharp conditions for the onset of slip. (4) Statistical models of seismicity (Omori, Gutenberg-Richter, ETAS: epidemic-type aftershock sequence) with information-theoretic limits on predictability, and decision problems such as drilling and survey design with approximation guarantees. Before searching I could list from memory: Backus-Gilbert resolution trade-off; the rate-and-state stability criterion and nucleation length; Novikov's uniqueness for star-shaped homogeneous bodies in gravity; Buckley-Leverett with Welge construction; the Constantin-Doering background method and the Ra to the one third bound for infinite Prandtl convection; the rigorous upper bound for porous convection; submodular near-optimal design for Gaussian process sampling (Krause and others); homogenisation of Darcy's law from Stokes. The searches added the current statement of what FWI formulations have and have not proved, an information-theoretic definition of earthquake predictability with entropy rates for the Poisson and ETAS models, the open questions of the thermodynamic upscaling programme for two-phase flow, and a spectral equivalence theorem for a preconditioner for mantle-type Stokes problems.

## Sources
- S1 | https://arxiv.org/html/2212.10141v2 | read in full: no (abstract, introduction with the survey of cycle-skipping cures, section 4.1 on convexity, and conclusion read in full; the theory sections 2.1 to 2.10 only skimmed by headings) | Operto, Gholami and others 2023: tutorial review of extended-space full waveform inversion | new leaves: 4
- S2 | https://arxiv.org/pdf/2607.26918 | read in full: no (abstract, introduction, the summary of predictability in time, space and magnitude, and the conclusion read; derivations of entropy rates and the ETAS sections skimmed) | Zhuang and Sornette 2026: information-theoretic framework for earthquake predictability | new leaves: 4
- S3 | https://arxiv.org/pdf/2510.19582 | read in full: no (abstract, the first pages of the introduction, and the open-questions sections 4.4, 5.3, 6.10 read; the remaining 40 pages not read) | Berg, Armstrong, Rucker, Hansen, Kjelstrup, Bedeaux 2025: review of upscaling two-phase flow from pore to Darcy scale | new leaves: 4
- S4 | https://arxiv.org/html/1607.03936v1 | read in full: no (abstract, introduction, statement of Theorem 4.1 and the conclusions read; proofs and numerical sections not read) | Rudi, Stadler, Ghattas 2016: weighted BFBT preconditioner for Stokes flow with highly heterogeneous viscosity | new leaves: 2
- S5 | search summaries only (arxiv 2108.03961, 2605.09564, 2302.04326, 2003.12539, cond-mat/0208597, 2502.05451, 2608.08959, 1702.05075, 2506.04157) | read in full: no (search summary) | cycle-skipping misfits, Omori-law validity and ETAS memory, potential-field inversion with learned priors, mantle convection solvers | new leaves: 3

What pages overturned: I believed the extended-space waveform inversion methods (which avoid cycle skipping) came with convexity proofs; S1 section 4.1 says there is no mathematical proof of convexity for the extended-space objective and that a numerical experiment can trap it in a spurious minimum, so convexity "cannot be proved in situations met in exploration geophysics" (only shown to be more convex than classical FWI on examples). Also, I believed the weighted BFBT theorem (S4) gave solver convergence independent of viscosity contrast; the constant in Theorem 4.1 contains the maximum of the viscosity gradient and weighted Poincare and Korn constants, so the contrast-independent robustness shown in the experiments (up to ten orders of magnitude) is not proved. A search summary (S5, 2302.04326) also says the Omori-Utsu aftershock law fails for most mainshocks in the catalogs tested, which I did not know and did not verify.

## Result leaves
### R: Cycle skipping in full waveform inversion: gradient-based inversion of oscillatory data converges to the right model only if the simulated data predict the recorded data to within half a period (the Born-approximation condition), otherwise it is trapped in a spurious minimum of the least-squares misfit; low-frequency sources (1.5 hertz and below) are a physical remedy.
- topic: EARTH.geo.seismic-imaging-and-inversion
- status: partial
- detail: Rule stated in S1 introduction citing Virieux and Operto 2009; it is derived from the weak-scattering (Born) linearisation, not a theorem with a stated constant for general media. Missing: a theorem giving the basin of attraction of the true model in terms of starting-model error and frequency band, for a stated acquisition geometry.
- type: local convergence condition for a non-convex inverse problem
- used: used as the working rule for multi-scale frequency continuation
- mark: in source
- source: S1

### R: Extended-space reformulations of waveform inversion (extended-Born with subsurface offsets, wavefield reconstruction inversion, contrast-source, extended-source) add degrees of freedom so that data are matched from a wrong velocity model, and give an objective that is more convex than least squares on examples (a two-parameter test with velocity gradient shows several local minima for classical inversion and none for the extended one); however there is no mathematical proof of convexity of the extended-space objective, and the conditions under which the iteration converges to an accurate model from a crude starting model remain unclear.
- topic: EARTH.geo.seismic-imaging-and-inversion
- status: open
- detail: S1 section 4.1 and conclusion (Lee and Pyun 2020 are listed there for a mathematical analysis of convexity of wavefield reconstruction inversion; I did not read it). Missing: a convexity or global convergence theorem for a stated medium class, or a counterexample class; low-rank approximation of the data-domain Hessian with controlled accuracy is stated as ongoing work.
- type: open problem (global convergence guarantee for an inverse scattering formulation)
- used: used in research and some field studies
- mark: in source
- source: S1

### R: Open: global convergence of waveform inversion with unknown low-frequency content: a method (or proof that none exists) that recovers the velocity model to a stated accuracy from data whose frequency band starts above the cycle-skipping threshold for the true model error, with a guarantee in terms of band, aperture and noise. Practical cures include optimal transport misfits, envelope misfits, matching filters, dynamic warping, source sketching; the recurring trade-off is between convexity and resolution (smooth results lacking fine detail).
- topic: EARTH.geo.seismic-imaging-and-inversion
- status: open
- detail: From S1 and the search summaries in S5 (convexity of envelope and Fourier-based misfits compared on examples; optimal transport helps but gives smooth models). An optimal-transport misfit being convex with respect to time shifts and dilations is already held in the project (RP-129). Missing: convexity for general velocity perturbations, with a resolution statement.
- type: open problem (convexity-resolution trade-off)
- used: not used outside the field
- mark: in source
- source: S5

### R: Backus-Gilbert theory of resolution: for a linear inverse problem with a finite set of linear data, the best averaging kernel (localisation of the estimate at a point) achievable for a given variance of the estimate is found by a quadratic program; resolution and variance trade off along a curve, and no estimator achieves both.
- topic: EARTH.geo.seismic-imaging-and-inversion
- status: proven
- detail: Backus and Gilbert 1968 (from memory, not verified here). Missing: a corresponding statement for the nonlinear waveform inversion, where the notion of averaging kernel changes with the model; a computable resolution certificate for tomographic models is not routine.
- type: optimal trade-off for a linear estimator
- used: used in seismic tomography, helioseismology and geomagnetism
- mark: own
- source: prior

### R: Jittered random subsampling of seismic acquisition (random shifts within a regular grid of receivers or sources) turns coherent aliasing into incoherent noise that sparse reconstruction removes, so that sampling at a fraction of the Nyquist number recovers the wavefield when it is sparse in a curvelet or similar frame; the jitter controls the largest gap and gives better recovery than purely random subsampling.
- topic: EARTH.geo.seismic-imaging-and-inversion
- status: partial
- detail: Hennenfent and Herrmann 2008 (from memory). Guarantees follow the general compressed-sensing pattern and assume ideal sampling; the project already holds compressed sensing recovery results (RP-124, RP-201). Missing: a recovery guarantee for jittered sampling with the real propagation operator and positioning errors.
- type: sampling design with recovery guarantee (partly empirical)
- used: used in acquisition design and survey interpolation
- mark: own
- source: prior

### R: Unique determination of a mass distribution from its external gravity field fails in general (infinitely many densities, such as an equivalent surface layer, give the same exterior field), but holds for homogeneous bodies of constant density that are star-shaped with respect to a ball (Novikov 1938) or convex in one direction (Isakov), so sparse or shape-constrained recoveries from gravity data are unique within such classes.
- topic: EARTH.geo.mineral-exploration
- status: partial
- detail: Novikov 1938, Isakov's inverse source theory (from memory, not verified here). Missing: uniqueness in a class that contains realistic ore bodies (non-convex, multiple bodies, unknown density contrast), and a stability estimate in terms of data noise and depth of burial.
- type: uniqueness within a class; non-uniqueness in general
- used: used qualitatively in gravity interpretation
- mark: own
- source: prior

### R: Open: depth of investigation guarantee for potential-field inversion with sparsity: the gravity and magnetic kernels decay with depth (inverse square for gravity), are highly coherent and strongly ill-conditioned, so the usual restricted isometry conditions do not hold and sparse recovery has no guarantee at depth; the depth ambiguity is handled by depth weighting and learned priors (dictionaries, implicit neural representations, joint gravity and magnetic inversion) that reduce ambiguity empirically.
- topic: EARTH.geo.mineral-exploration
- status: open
- detail: The search summaries (S5: 2502.05451, 2608.08959, 2603.06829) report empirical gains and no theorem; the observation about the failure of restricted isometry is my own reasoning, not checked against a source. Missing: a recovery theorem in terms of minimal separation (super-resolution theory) and depth, and a computable depth of investigation with a proof.
- type: open problem (recovery guarantee for a coherent operator)
- used: not used outside the field
- mark: own
- source: S5

### R: Drilling and sampling design as submodular optimisation: for a Gaussian process model of an ore grade or water table, selecting k sampling locations to maximise the mutual information between sampled and unsampled locations is achieved by greedy selection within a factor of 1 minus 1/e (up to a small error) of the best set, under a mild condition on the discretisation (the locations are sufficiently separated that the noise is not negligible).
- topic: EARTH.geo.mineral-exploration
- status: proven
- detail: Krause, Singh, Guestrin 2008 (from memory, not verified here). Missing: guarantees when drilling costs vary with depth and sequence (adaptive decisions with budget), and when the covariance is itself estimated.
- type: approximation guarantee for a design problem
- used: used in sensor placement; not routine in exploration drilling
- mark: own
- source: prior

### R: Rate-and-state friction stability: a spring-slider with rate-and-state friction (velocity-weakening with parameters a minus b negative, normal stress sigma, characteristic slip distance Dc) is linearly unstable to slip when the spring stiffness is below a critical value of order (b minus a) sigma over Dc, and a fault with velocity-weakening friction nucleates slip over a length of order shear modulus times Dc divided by (b minus a) squared times sigma; steady sliding with a minus b positive is stable.
- topic: EARTH.geo.seismology-and-earthquake-physics
- status: proven
- detail: Ruina 1983, Rice and Ruina 1983 (spring-slider), Rubin and Ampuero 2005 (nucleation length), from memory and not verified here. Missing: nonlinear stability and nucleation for heterogeneous faults with fluid pressure; the link between the model's parameters and measurements on real faults (not mathematical).
- type: stability criterion and length scale for a physical model
- used: used in earthquake cycle simulation
- mark: own
- source: prior

### R: Predictability of earthquakes in information terms: predictability is the entropy gap between complete randomness (a Poisson process) and the true process; entropy rates have been derived for the Poisson process and for ETAS (the epidemic-type aftershock sequence model with Omori-law triggering and Gutenberg-Richter magnitudes), the intrinsic predictability rate is an information-gain functional of the conditional intensity, and adding pre-event observations raises predictability by their mutual information with future seismicity.
- topic: EARTH.geo.seismology-and-earthquake-physics
- status: proven
- detail: Zhuang and Sornette 2026 (S2, derivations skimmed, not checked). The conclusions state that calibration gives only incremental gains within a model class and that a model that forecasts the data better than it forecasts synthetic data from itself has not reached the limit of predictability. Missing: a bound on the information gain from a stated class of precursor observations.
- type: information-theoretic bound on forecast skill
- used: used to compare forecast models in testing centres
- mark: in source
- source: S2

### R: Open: magnitude predictability. The Gutenberg-Richter law gives the marginal distribution of magnitudes (an exponential law) but is silent on whether magnitudes of successive events are dependent; whether there is genuine inter-event magnitude dependence, once catalogue incompleteness is handled conservatively, is unresolved, with independent studies finding little robust evidence of it.
- topic: EARTH.geo.seismology-and-earthquake-physics
- status: open
- detail: S2 (conclusion item (e) and the section on magnitude predictability). Missing: a statistical test with proved level and power for magnitude dependence that is valid under incomplete catalogues, and a model class with a stated mutual information between past and future magnitudes.
- type: open problem (identifiability of a dependence structure)
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: validity of the Omori-Utsu law and ETAS as the standard null model. A study in the search results (arXiv 2302.04326) reports that the Omori-Utsu law does not hold for the vast majority of mainshocks in the catalogues examined, and another (2003.12539) that standard ETAS lacks the long-term memory seen in real catalogues; ETAS nevertheless remains the null model against which alternative forecasts are tested.
- topic: EARTH.geo.seismology-and-earthquake-physics
- status: open
- detail: Search summaries only (S5); I did not read these papers and do not know how their tests handle catalogue incompleteness. Missing: a goodness-of-fit test for point-process models with proved size, and a model class that nests ETAS and fits catalogue memory.
- type: open problem (model validity)
- used: ETAS is used in operational forecasts in Japan and California
- mark: in source
- source: S5

### R: Maximum-likelihood estimation of the Gutenberg-Richter b-value (Aki-Utsu): for magnitudes above a completeness threshold, the estimator b equals log10 of e divided by the mean excess magnitude (with a half-bin correction for discretisation), is consistent and asymptotically normal, with standard error b over square root of the number of events; the choice of the completeness threshold biases it if wrong.
- topic: EARTH.geo.seismology-and-earthquake-physics
- status: proven
- detail: Aki 1965, Utsu 1966 (from memory). Missing: joint estimation of completeness and b with proved error, relevant to the magnitude-dependence question.
- type: estimator with asymptotic guarantee
- used: standard in seismology
- mark: own
- source: prior

### R: Preconditioning Stokes flow with highly heterogeneous viscosity (mantle convection with plate boundaries, six orders of magnitude drop within about 5 kilometres): the weighted BFBT approximation to the inverse Schur complement, with weights equal to the inverse square root of the viscosity, is spectrally equivalent to the exact Schur complement, with a constant that depends on the maximum viscosity gradient and on weighted Poincare and Korn constants; numerical experiments show robust fast convergence up to ten orders of magnitude of viscosity contrast, optimal in mesh refinement, 90 percent parallel efficiency on 30,000 cores.
- topic: EARTH.geo.geodynamics
- status: partial
- detail: S4 (Rudi, Stadler, Ghattas 2016), Theorem 4.1 stated, proofs not read. Missing: a bound on the condition number of the preconditioned system that does not grow with the viscosity contrast or its gradient, and a fix at Dirichlet boundaries that has a proof (the authors dampen boundary elements by a modification they say needs a better remedy).
- type: preconditioner with spectral equivalence bound
- used: used in large mantle convection codes
- mark: in source
- source: S4

### R: Open: a Stokes solver for geodynamics whose iteration count is provably independent of mesh size and of the viscosity contrast (including discontinuous and anisotropic viscosity), for non-Newtonian power-law rheology after linearisation. Block preconditioners and multigrid slow down for strongly heterogeneous viscosity; algebraic multigrid is less robust than geometric multigrid at large core counts; meshes of about a billion unknowns are reached.
- topic: EARTH.geo.geodynamics
- status: open
- detail: Search summaries in S5 (weighted BFBT, matrix-free geometric multigrid for non-isothermal high-contrast flow, a Python solver reporting stable convergence at contrast 10^8 on one test); S4 conclusion. Missing: a proof of contrast-independent convergence; the held project leaf on Helmholtz preconditioners (RP-248) is a separate problem.
- type: open problem (preconditioner with robust proof)
- used: not used outside the field
- mark: in source
- source: S4

### R: Upper bounds on heat transport in infinite-Prandtl-number convection (the mantle regime): the Nusselt number (heat flux relative to conduction) is bounded by a constant times Ra to the one third times a logarithmic power of Ra, for Rayleigh number Ra, by the background method of Constantin and Doering; whether the true scaling is Ra to the one third is not proved.
- topic: EARTH.geo.geodynamics
- status: partial
- detail: Doering, Otto, Reznikoff 2006 for infinite Prandtl number, Constantin and Doering 1996 for the Ra to the one half bound at finite Prandtl number (from memory, not verified here). Missing: a matching lower bound or a proof that the exponent is sharp, and bounds with temperature-dependent viscosity that are relevant for plate tectonics.
- type: rigorous upper bound with a gap to numerical scaling
- used: used as a check on scaling laws for thermal evolution models
- mark: own
- source: prior

### R: Buckley-Leverett solution of two-phase flow in porous media: for one-dimensional immiscible displacement without capillarity or gravity, the saturation obeys a scalar conservation law with a non-convex (S-shaped) flux, whose unique entropy solution is the rarefaction wave capped by a shock at the saturation given by the Welge tangent construction; with capillary diffusion the solutions converge to it as the diffusion tends to zero.
- topic: EARTH.geo.flow-in-porous-media-and-reservoirs
- status: proven
- detail: Buckley and Leverett 1942, Welge 1952, uniqueness by Oleinik and Kruzhkov entropy theory (from memory). Missing: multi-dimensional unconditional uniqueness and stability with gravity and capillarity in heterogeneous media, and a rigorous upscaled model for pore-scale regimes with moving interfaces.
- type: exact solution with an entropy uniqueness theorem
- used: used in reservoir engineering for breakthrough estimates
- mark: own
- source: prior

### R: Open: a rigorous upscaling of two-phase flow from pore scale to the Darcy scale in all three regimes (capillary-dominated, nonlinear with ganglion dynamics and intermittency, viscous drop traffic). The extended Darcy law covers only connected-pathway flow in the capillary-dominated regime rigorously; non-equilibrium thermodynamics (Onsager reciprocity, fluctuation-dissipation theorem) gives linear laws in the first and third regimes; a statistical-thermodynamics approach with the pressure gradient as an emergent temperature-like variable (the agiture) is proposed for the middle regime.
- topic: EARTH.geo.flow-in-porous-media-and-reservoirs
- status: open
- detail: S3 (abstract and open-questions sections read). Missing as stated by S3: a stylised model of fluid configurations (in the spirit of the Ising model) whose partition function can be computed; an order parameter for glassy flow analogous to the Edwards-Anderson parameter; consequences of the dependence among the four Minkowski functionals used as state variables; use of the fluctuation-dissipation theorem for porous media, which is in its infancy.
- type: open problem (derivation of a macroscopic law from pore-scale physics)
- used: not used outside the field
- mark: in source
- source: S3

### R: Co-moving velocity: the two-phase Darcy equations have an inherent symmetry that gives a co-moving velocity, a relation between the relative permeabilities and the saturation that constrains the admissible pairs of relative permeability curves; it can be used to validate relative permeability data or simplify their measurement, and, with the chosen state variables, to replace empirical hysteresis models.
- topic: EARTH.geo.flow-in-porous-media-and-reservoirs
- status: partial
- detail: Stated in S3 abstract and introduction (the concept's derivation is in the cited papers, not read). Missing: a general theorem in the form of a constraint that holds for all admissible pairs, and experimental tests that exclude alternatives.
- type: symmetry-derived constraint on constitutive laws
- used: not used outside the field
- mark: in source
- source: S3

### R: Upper bound for convection in a fluid-saturated porous layer (the setting of dissolution of carbon dioxide into brine): the Nusselt number is bounded by a constant times the Rayleigh number (the background method gives linear scaling with a small rigorous constant), while numerical simulations and experiments show a linear scaling with a smaller constant (about a quarter of the bound's constant); the dissolution flux in a storage aquifer follows the same scaling.
- topic: EARTH.geo.flow-in-porous-media-and-reservoirs
- status: partial
- detail: Otero, Dontcheva, Johnston, Worthing, Davis, Doering 2004 (from memory; constants not verified). The porous medium used is homogeneous; real aquifers are heterogeneous and have capillary trapping and hysteresis (S3 describes the hysteresis issue). Missing: a sharp constant and a bound for heterogeneous permeability with a stated correlation structure.
- type: rigorous upper bound with a gap to measured scaling
- used: used in estimating storage dissolution rates
- mark: own
- source: prior

### R: Monotone finite-volume schemes for anisotropic diffusion: linear finite-volume schemes cannot be both consistent and satisfy a discrete maximum principle on general meshes with strongly anisotropic permeability, while nonlinear monotone schemes (with convergence proofs in several cases) preserve positivity of concentrations and saturations.
- topic: EARTH.geo.flow-in-porous-media-and-reservoirs
- status: partial
- detail: From memory (Le Potier, Droniou and others); the impossibility for linear schemes is stated for stencils with a certain structure and I did not verify its generality. Missing: nonlinear monotone schemes for coupled two-phase flow with a proof of convergence on general anisotropic grids that is efficient in three dimensions.
- type: possibility and impossibility results for numerical schemes
- used: nonlinear schemes are used in research reservoir codes
- mark: own
- source: prior

## Link hints
- Convexity-resolution trade-off in waveform inversion with V-481 and V-489: the sound-speed breast imaging problem is waveform inversion on a ring with the same cycle-skipping issue.
- Extended-space waveform inversion open convergence with V-299: reservoir parameters for enhanced geothermal plants rely on imaging with unknown starting models.
- Backus-Gilbert resolution with V-485: a stated resolution-variance trade-off for diffuse optical tomography.
- Potential-field recovery guarantee with V-114: sparse recovery with guarantees that survive hardware (coherent operator).
- Submodular sampling design with V-366 and V-501: sampling plans with near-optimal guarantee for fields and implants (the same selection structure as in the radiotherapy note).
- Rate-and-state nucleation length with V-273: soil and fault instability criteria for ground motion and liquefaction predictions.
- Information-theoretic predictability with V-297: forecast value bounded by entropy for rare cascading events.
- Weighted BFBT bound with V-255: coupled physics codes need stable preconditioners with a stated bound.
- Contrast-independent Stokes solver with V-089: multiscale separation in porous or polymer-containing systems needs error-controlled flow solvers.
- Pore-to-Darcy upscaling with V-089 and V-301: a validated model for long-term waste storage needs rigorous upscaling.
- Porous convection bound with V-299: dissolution and heat extraction rates in reservoirs.
- Jittered sampling with V-114: recovery with imperfect sampling.
- Co-moving velocity constraint with V-299: validation of relative permeability data for reservoir models.

## Impressions
The most transferable are the two "gap to proof" patterns: methods that work and are more convex on examples while a convexity or convergence theorem is missing (extended-space waveform inversion; contrast-independent Stokes preconditioners). Each is a precisely stateable theorem that a prover could be asked for. The rigorous upper bounds on convection heat transport are proven pieces with a known gap to measured scaling, relevant both to mantle and to storage. The information-theoretic definition of earthquake predictability is a clean framework, and its open parts are statistical identifiability questions. Most of this subfield's literature is numerical; I found few theorems in the pages read, and several statements here rest on memory.

## Not covered
Seismic source inversion and moment tensors, tsunami and wave propagation, mantle rheology and geochemistry, glacier and ice-sheet flow, geomagnetism and the dynamo, hydrogeology (aquifer inverse problems), well testing, geothermal heat extraction models, rock mechanics and fracture, induced seismicity, landslides, time-lapse monitoring, machine-learned surrogate models.
