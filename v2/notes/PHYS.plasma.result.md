# PHYS.plasma: Plasma physics and fusion (result pass)

## Before reading
This subfield produces results of five kinds. (1) Design-by-construction results for confinement devices: expansions about the magnetic axis that give magnetic fields with a hidden symmetry (quasisymmetry, omnigeneity) to a stated order, with proved or demonstrated scaling of the leftover error. (2) Threshold and scaling laws for failure: the field above which electrons run away, the shortest safe shutdown time set by coil voltage and enclosed flux, the growth rate of the Rayleigh-Taylor instability that limits implosions. (3) Exact or closed-form relations for plasma accelerators: the fundamental theorem of beam loading, the transformer ratio limit, the depletion length and efficiency. (4) Rates and scalings in reconnection (Sweet-Parker, plasmoid regime, the 0.1 rate) with no first-principles derivation of the 0.1. (5) Low-temperature plasma: classical sheath and breakdown laws, and the unsolved problem that reaction data have large uncertainty. From memory before searching: Garren-Boozer near-axis quasisymmetry and its overdetermination; omnigeneity; the energy principle of ideal magnetohydrodynamics; Connor-Hastie critical field; Rayleigh-Taylor with ablative stabilisation and Layzer's bubble speed; the transformer ratio bound of 2; Bohm criterion and Child-Langmuir law; Paschen similarity.

## Sources
- S1 | https://ar5iv.labs.arxiv.org/html/1908.10253 | read in full: no (abstract, introduction, and the whole closing section "Discussion and conclusions"; not sections 2 to 5 with the equations and examples) | Landreman and Sengupta, constructing stellarators with quasisymmetry to high order | new leaves: 4
- S2 | https://ar5iv.labs.arxiv.org/html/2101.10138 | read in full: no (abstract and the argument through the runaway-electron seed discussion; not the final paragraphs and references) | Boozer, plasma steering to avoid disruptions in ITER and tokamak power plants | new leaves: 5
- S3 | https://arxiv.org/html/2504.05558v1 | read in full: no (introduction with the list of theoretical limits; section on driver-energy depletion efficiency; section on beam loading, optimal loading and energy spread; headings of the rest) | Lindstrom and Corde, review of beam-driven plasma-wakefield acceleration (2025) | new leaves: 7
- S4 | https://ar5iv.labs.arxiv.org/html/1708.03449 | read in full: no (abstract, the Sweet-Parker discussion, the summary of the 0.1 rate across models, section 4 on recent insights and all of section 5 on open questions) | Cassak, Liu, Shay, review of the 0.1 reconnection rate problem | new leaves: 4
- S5 | search summaries only: quasi-isodynamic and omnigenous stellarators (Plunk, Landreman, Helander; Dudt and co-workers; Wikipedia); Thomas et al. 2024 on Rayleigh-Taylor models of direct-drive ignition; the 2022 Plasma Roadmap and a Sandia report on low-temperature plasma modelling uncertainty; Cao et al. 2024 positron review | read in full: no (search summary) | omnigeneity near the axis; ignition metric; cross-section data uncertainty; positron acceleration status | new leaves: 8
- Note: the search for existence of nested-flux-surface equilibria and the Grad conjecture returned nothing, so that leaf is marked from memory only. The page for the Landreman-Sengupta paper contradicts my belief that quasisymmetry cannot be reached to useful accuracy outside the core: it can be reached to arbitrary precision at high enough aspect ratio, though not at reactor-relevant low aspect ratio.

## Result leaves
### R: Near-axis theory of quasisymmetric stellarator fields: quasisymmetry (the field strength depending on only one combination of the two angles in magnetic coordinates, which gives tokamak-like confinement) can be built into a three-dimensional equilibrium order by order in distance from the magnetic axis; at first order the solutions are parameterised by the axis shape and three numbers with elliptical cross sections, at second order they have triangularity and Shafranov shift, and exact quasisymmetry cannot be reached at third order without axisymmetry, so the symmetry-breaking part scales as the cube of inverse aspect ratio.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: partial
- detail: Garren and Boozer 1991 (analytic expansion, third-order obstruction); Landreman, Sengupta, Plunk 2019 (first order); Landreman and Sengupta 2019 (second order, first numerical demonstration of the cube scaling; symmetry-breaking amplitudes below 2 times 10^-7 achieved for a strongly non-axisymmetric configuration, S1). Given any axis shape with non-vanishing curvature and any tolerance, some aspect ratio gives quasisymmetry to that tolerance. The configurations that reach the tolerance have aspect ratio about 80, far above a reactor's.
- type: construction with scaling law
- used: seeds equilibrium and optimisation codes for stellarator design
- mark: in source
- source: S1
### R: Extend the near-axis construction to lower aspect ratio with a proof or numerical method that keeps quasisymmetry to reactor-grade tolerance, including: characterising the full solution space at second order, finding the parameters that make the second-order field strength independent of the angle, and off-axis optimisation.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: open
- detail: S1's list of open directions: the solution space at second order is not understood (the first-order space is); an efficient procedure for the angle-independence condition is missing; the effect of allowing small toroidal variation is unexamined; global magnetic shear first appears at third order. Four suggested routes (more Fourier modes in the axis, extrapolation outward from a high-aspect-ratio core, initialising conventional optimisation, including aspect ratio in the objective) are untested.
- type: low-aspect-ratio extension
- used: not used
- mark: in source
- source: S1
### R: Whether a three-dimensional magnetic equilibrium (not axisymmetric) can be exactly quasisymmetric throughout a finite volume; and what the exact obstruction is.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: open
- detail: From the search summaries of Jorge, Sengupta and Landreman: the near-axis expansion does not prohibit exact quasisymmetry on a single flux surface; most axis shapes are inconsistent with quasisymmetry at third order because the expansion is constrained by ten extra equations, which was handled by allowing breaking at second order in field strength. What is missing: either a construction or a proof of non-existence on a volume.
- type: existence question
- used: not used
- mark: in source
- source: S5
### R: Omnigeneity and quasi-isodynamic fields: near the magnetic axis, apart from quasisymmetric solutions, only quasi-isodynamic fields (omnigenous with poloidally closed contours of constant field strength) can be satisfied at first order in distance from the axis, and quasisymmetry must be broken to get this; perfectly quasi-isodynamic fields have no toroidal bootstrap current and minimal collisionless neoclassical transport; exactly quasi-isodynamic fields on flux surfaces cannot be written analytically.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: partial
- detail: Plunk, Landreman, Helander 2019 (near-axis), Cary and Shasharina 1997 (omnigeneity and orbit closure, from memory), Helander's 2023 slides, all from search summaries only. Three classes exist (contours closing poloidally, helically, toroidally); the term quasi-isodynamic is used inconsistently in the literature. What is missing: higher-order theory beyond the first, and a constructive existence proof at finite radius.
- type: classification of confinement-optimal fields
- used: design basis of Wendelstein 7-X and similar designs
- mark: in source
- source: S5
### R: Coil design from a target plasma boundary: given the normal field required on a plasma surface, a surface current on a winding surface that produces it exists in a regularised sense, but the problem is ill-posed (the required current complexity grows rapidly as the winding surface moves away from the plasma and as the error target falls), so no coil set with a stated complexity and distance is guaranteed to reproduce a given quasisymmetric target.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: partial
- detail: Merkel 1987 (NESCOIL) and later regularised formulations (own, from memory, not checked here); the value list calls the design problem ill-posed and nonconvex. What is missing: a bound on the best achievable field error as a function of coil-plasma distance, current and curvature limits, usable as a design rule.
- type: ill-posed inverse problem with regularisation
- used: coil design codes
- mark: own
- source: prior
### R: Energy principle of ideal magnetohydrodynamics: an equilibrium of a perfectly conducting plasma is linearly stable if and only if a quadratic form of the displacement (the change in potential energy) is non-negative for all admissible displacements; for axisymmetric systems this reduces to a sign test on a family of one-dimensional eigenvalue problems.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: proven
- detail: Bernstein, Frieman, Kruskal, Kulsrud 1958 (own, from memory, not checked). It makes stability a certificate-friendly statement: a negative direction proves instability; stability needs non-negativity over an infinite-dimensional space. What is missing: a certificate that a configuration is stable across its whole operating range, including resistive and kinetic modes the ideal model omits.
- type: stability criterion
- used: all ideal-stability codes
- mark: own
- source: prior
### R: Whether three-dimensional magnetic fields (stellarator vacuum fields or equilibria with pressure) have nested flux surfaces, and how far the surfaces survive; for small non-axisymmetric perturbations of an integrable field, Kolmogorov-Arnold-Moser theory gives surviving surfaces whose measure goes to the full volume as the perturbation goes to zero, but a general existence theorem for designed fields (Grad's conjecture) is missing.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: open
- detail: From memory; the search found no source. What is missing: a computable certificate that a designed field has nested surfaces over a stated volume fraction, in place of tracing field lines numerically.
- type: existence and certificate
- used: not used
- mark: own
- source: prior
### R: A tokamak plasma carrying 15 million amperes cannot be shut down without a disruption faster than about 60 seconds under ideal conditions, because the external loop voltage on the vessel is limited to about 12 volts and the enclosed poloidal flux of up to 75 volt-seconds needs more than 6 seconds to remove, because resistive removal takes about 1000 seconds, and because the density must fall in step with current to stay under the Greenwald limit; and fusion power falls as the fourth power of current at fixed pressure scaling.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: partial
- detail: Boozer (S2), citing a review of ITER shutdown strategies; an order-of-magnitude argument with numbers rather than a theorem. A fast shutdown of order 30 milliseconds would need a reliable benign disruption (mitigation). What is missing: the optimal control problem (shortest safe path given voltage limits, vertical-position control and peaking of the current profile) solved with a proved bound.
- type: lower bound on shutdown time from actuator limits
- used: sets ITER shutdown planning
- mark: in source
- source: S2
### R: Runaway electron threshold: electrons run away when the ohmic electric field exceeds the Connor-Hastie critical field, which for the standard ITER density needs the electron temperature to fall below about 550 electron-volts; the seed population is the Maxwellian tail formed before cooling, so the temperature must drop in less than the Connor-Hastie collision time of about 20 milliseconds; a drop of the plasma current by one megaampere amplifies the number of energetic electrons by a factor of ten (more with impurities); in a burning plasma, tritium decay and Compton scattering from wall gamma rays are steady seeds.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: proven
- detail: Theory (Connor and Hastie 1975, avalanche theory) as reported in S2. The risk of disruption and runaways must not be conflated: avoiding magnetic-surface breakup can raise the risk of runaways. Unacceptable melting is predicted for 1.9 megaamperes of relativistic electrons over a broad area or 300 kiloamperes concentrated.
- type: threshold with timescale
- used: sets the design of disruption mitigation
- mark: in source
- source: S2
### R: A mitigation scheme that provably prevents damaging runaway electron currents in a full-current deuterium-tritium plasma.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: open
- detail: S2 quotes a 2019 statement that reliable runaway mitigation for ITER is yet to be developed, and says avoiding runaways in the nuclear phase is far harder than before it. The value list reports a 2024 paper overturning part of this for the non-nuclear case. What is missing: a model-based guarantee that includes the seeds above and the avalanche, at full scale.
- type: protection guarantee
- used: not used
- mark: in source
- source: S2
### R: Disruption prediction that is reliable enough to steer a power plant: predictors on tokamak data reach about 95 percent reliability only milliseconds ahead, falling quickly with horizon, while the requirement is that fewer than about one pulse in ten thousand ends in an unmitigated disruption; and no accepted integration of predictors with the six available actuators exists.
- topic: PHYS.plasma.magnetic-confinement-fusion
- status: open
- detail: S2 (DIII-D figures) plus the search summary of the 2025 review (Nuclear Fusion, ITPA chapter) that machine-learned prediction has progressed significantly. What is missing: a controller with a proved safe set, given actuator timescales of seconds against dangers visible only tens of milliseconds ahead.
- type: safe control with delayed actuators
- used: research predictors on several tokamaks
- mark: in source
- source: S2
### R: Linear growth of the Rayleigh-Taylor instability in implosions: the classical rate is the square root of Atwood number times wavenumber times acceleration; ablation stabilises it by the Takabe formula (growth rate falls with wavenumber and ablation velocity); the nonlinear single-mode bubble rises at a terminal speed of the square root of g over 3k for Atwood number one (three dimensions); and the number of growth factors a shell survives limits the allowed in-flight aspect ratio.
- topic: PHYS.plasma.inertial-fusion-and-high-energy-density
- status: partial
- detail: Rayleigh, Taylor, Takabe 1985, Layzer 1955, Goncharov 2002 (own, from memory, not checked). The empirical stability rule used in design is not derived; the value list reports that reducing fuel entropy improves compression but raises growth.
- type: instability growth laws
- used: implosion design rules
- mark: own
- source: prior
### R: A direct-drive ignition model in which hydrodynamic instability is the main degradation from one-dimensional performance gives a Lawson-type ignition metric of about 0.24 reachable at laser energies of 2 megajoules or less.
- topic: PHYS.plasma.inertial-fusion-and-high-energy-density
- status: partial
- detail: Thomas et al., Physical Review E 2024 (search summary only; the authors' own result, not independently confirmed). What is missing: a design in which the stability margin is certified by computation before shots.
- type: scaling result from a model
- used: not used
- mark: in source
- source: S5
### R: An implosion design for which the stability and symmetry margins are checked by design (a computed certificate over the unstable mode spectrum) before any shot.
- topic: PHYS.plasma.inertial-fusion-and-high-energy-density
- status: open
- detail: The deceleration-phase instability can quench the hot spot even when the shell stays intact during acceleration (LLE work, from a search summary), and laser speckle seeds modes. What is missing: error-bounded multi-mode nonlinear simulation or a proved bound on mode growth through the full implosion.
- type: certified stability
- used: not used
- mark: own
- source: S5
### R: Fundamental theorem of beam loading: a point charge experiences exactly half of its own wakefield; consequently the energy-transfer efficiency from plasma wake to a trailing bunch in the one-dimensional linear regime is (N_t/N_d)(2 - N_t/N_d), with N_t and N_d the trailing and driver charges in a cross section, reaching a maximum of one when the trailing charge equals the driver charge.
- topic: PHYS.plasma.plasma-accelerators-and-beams
- status: proven
- detail: Wilson 1987 for the theorem, as stated in S3; the efficiency formula holds in three dimensions when both bunches have the same density profile. The nonlinear case of positively charged bunches does not reduce to superposition.
- type: exact relation
- used: design of two-bunch plasma accelerator stages
- mark: in source
- source: S3
### R: Driver depletion: a drive beam of initial Lorentz factor gamma_0 is depleted over the length gamma_0 m c^2 over (e E_dec), with E_dec the peak decelerating field, and driver-to-plasma efficiency at depletion equals the average decelerating field over the peak decelerating field; shaping the driver current profile makes the field uniform and gives more than 90 percent efficiency in theory, while Gaussian drivers already give more than 50 percent and more than 50 percent has been demonstrated in experiment.
- topic: PHYS.plasma.plasma-accelerators-and-beams
- status: proven
- detail: S3 section on driver-energy depletion efficiency (formulas read); the 90 percent figure is a cited theory result. What is missing: the same efficiency while the beam quality is preserved over many stages.
- type: closed-form efficiency
- used: efficiency planning for plasma accelerators and plasma beam dumps
- mark: in source
- source: S3
### R: In the blowout regime the focusing field is constant along the bunch, so the accelerating field is constant across the radius (by the Panofsky-Wenzel theorem), which preserves the uncorrelated energy spread and the emittance of an electron bunch; optimal beam loading flattens the accelerating field to give simultaneously high energy-transfer efficiency and low energy spread, shown in theory and in experiments for electrons.
- topic: PHYS.plasma.plasma-accelerators-and-beams
- status: proven
- detail: S3 (Tzoufras 2008 and Katsouleas 1987 cited for optimal loading; first experimental demonstration in plasma wake accelerators cited). Does not apply to positrons, whose wakes lack these properties.
- type: design-by-construction property
- used: electron stages in plasma accelerator experiments
- mark: in source
- source: S3
### R: The transformer ratio (energy gain of the trailing bunch over energy loss of the driver) is at most 2 for a longitudinally symmetric driver in a linear wake and can exceed 2 with a ramped, asymmetric driver profile.
- topic: PHYS.plasma.plasma-accelerators-and-beams
- status: proven
- detail: Bane, Chen, Wilson 1985 (own, from memory; S3 has a section on transformer ratio which I only saw the opening of). Finite for shaped drivers because of head erosion and instabilities.
- type: bound with a way around
- used: driver shaping
- mark: own
- source: S3
### R: Hosing (beam-centroid) instability of a drive beam or trailing bunch in a plasma wake: growth formulas exist including energy evolution and finite bunch length, and the instability is largely mitigated in a decelerating field for realistic beams, by energy spread, and by tailored plasma ramps; but a stage with both high efficiency and a proved bound on hosing growth for collider-grade beams is not shown.
- topic: PHYS.plasma.plasma-accelerators-and-beams
- status: partial
- detail: S3 section on hosing (formalism by Huang et al. and later work, short-beam and energy extensions). The review lists efficient operation with suppressed transverse instabilities as one of six theoretical frontiers.
- type: stability formula with partial mitigation
- used: parameter choices in experiments
- mark: in source
- source: S3
### R: A viable scheme for accelerating positrons in a plasma with collider-quality beams and high efficiency simultaneously.
- topic: PHYS.plasma.plasma-accelerators-and-beams
- status: open
- detail: S3 lists identifying a viable positron scheme as the first theoretical frontier with numerous proposals; the search summary of Cao et al. 2024 reports all schemes fall below the collider requirement on a luminosity-per-beam-power metric: homogeneous plasma gives emittance about 100 micrometres, hollow channels suffer beam break-up. Plasma electrons are mobile and produce non-uniform fields across the bunch. What is missing: a configuration with proved emittance and efficiency.
- type: existence of a scheme
- used: not used
- mark: in source
- source: S3
### R: Staging of plasma accelerator stages, repetition rate and heating limits: a proof or calculation that compact staging can keep emittance growth below a stated bound, and a bound on the rate at which a plasma recovers (cools and refills) between shots.
- topic: PHYS.plasma.plasma-accelerators-and-beams
- status: open
- detail: S3 lists staging without emittance growth and plasma recovery as frontiers three and five of six; achievable stage repetition rates are far below collider needs (value list). What is missing: scheme and bound.
- type: stage coupling and recovery
- used: not used
- mark: in source
- source: S3
### R: Sweet-Parker reconnection with uniform resistivity has a normalised rate of order S^(-1/2) with S the Lundquist number; this layer breaks up into plasmoids for S above about 10^4, giving a rate of about 0.01 that is nearly independent of S; collisionless and anomalous-resistivity reconnection proceed at about 0.1 across many models.
- topic: PHYS.plasma.space-and-astrophysical-plasmas
- status: partial
- detail: Sweet and Parker (mass, energy, flux conservation), plasmoid scalings of Bhattacharjee, Huang, Cassak and others, as in S4. The 0.01 versus 0.1 difference is itself unexplained. Heavily numerical beyond Sweet-Parker.
- type: rate scalings
- used: solar flare and magnetospheric substorm models
- mark: in source
- source: S4
### R: Explain, by a derivation from the large-scale magnetohydrodynamic constraints, why the global reconnection rate is about 0.1 in so many systems and models: a maximum rate between the Sweet-Parker value and one, because opening the exhaust to 90 degrees makes the free energy available vanish and the rate go to zero rather than one.
- topic: PHYS.plasma.space-and-astrophysical-plasmas
- status: open
- detail: S4 section 4 gives the opening-angle argument (partial explanation: a maximum below one exists) but no value; S4 section 5 lists unresolved questions: why Sweet-Parker reconnection does not run at the maximum rate, why plasmoid reconnection stops at 0.01, whether resistive reconnection is ever valid beyond a transient, how diamagnetic effects and flows prevent reconnection, how micro and macro scales connect.
- type: derivation of a constant
- used: not used
- mark: in source
- source: S4
### R: A criterion for reconnection onset and for the three-dimensional rate: why stored free energy in coronal and magnetotail current sheets does not release at the maximum rate, and whether the two-dimensional rate holds in three dimensions (where the ends of the X-line are energy sinks and 3D structures appear in satellite data).
- topic: PHYS.plasma.space-and-astrophysical-plasmas
- status: open
- detail: S4 section 5. If current sheets always reconnected at 0.1 large energy could not be stored. What is missing: an onset threshold and a three-dimensional rate law, both checkable in simulation.
- type: threshold and rate law
- used: not used
- mark: in source
- source: S4
### R: Reaction and collision cross-section data for low-temperature plasma modelling carry large uncertainty (several datasets per gas differ; comprehensive sets for excited states and near-neutral species are missing), and simulation output variability under resampling depends strongly on gas type, spatio-temporal conditions and magnetic field; a standard set of cross sections with uncertainty tags and a method of propagating them to predicted etch or deposition outcome do not exist.
- topic: PHYS.plasma.low-temperature-plasmas-and-processing
- status: open
- detail: Search summaries only: a 2019 Sandia report calling uncertainty perhaps the greatest barrier to predictive understanding and noting that modelers can calibrate within the data uncertainty; a 2025 poster bootstrapping LXCat datasets; a 2022 abstract on missing comprehensive electron-collision sets. What is missing: certified uncertainty propagation.
- type: data uncertainty propagation
- used: not used
- mark: in source
- source: S5
### R: Classical sheath and discharge laws: ions enter a sheath at at least the ion-acoustic speed (Bohm criterion); the space-charge-limited current across a planar sheath is (4 epsilon_0 / 9) sqrt(2e/m) V^(3/2) / d^2 (Child-Langmuir law); the breakdown voltage of a gas is a function of pressure times gap only (Paschen) and discharges at different sizes behave alike when the similarity parameters are matched.
- topic: PHYS.plasma.low-temperature-plasmas-and-processing
- status: proven
- detail: Bohm 1949, Child 1911, Langmuir 1913, Paschen 1889 (own, from memory, not checked). Similarity breaks when nonlocal kinetics or surface effects enter, and none of these gives surface reaction rates. A chip-etch reactor and recipe designed from a model without per-tool calibration needs the surface part as well.
- type: scaling laws for design
- used: standard in reactor design
- mark: own
- source: prior
### R: A multiscale plasma-surface model that predicts etch and deposition rates from atomic interaction data with a certified error, connecting plasma scales (millimetres, nanoseconds) to atomic scales (angstroms, femtoseconds).
- topic: PHYS.plasma.low-temperature-plasmas-and-processing
- status: open
- detail: The value list notes information is lost in multiscale coupling and that basic inputs such as secondary-electron emission coefficients are scarce. No theorem is known to me bounding the error of such a coupling. What is missing: a coupling method with an error bound and a data-uncertainty bound.
- type: multiscale error bound
- used: not used
- mark: own
- source: prior

## Link hints
- Near-axis quasisymmetry scaling with V-506: shows precise quasisymmetry exists at high aspect ratio and what is left open at low aspect ratio.
- Near-axis quasisymmetry scaling with V-516: a fusion plant without induced plasma current needs exactly this design route.
- Omnigeneity near axis with V-516: quasi-isodynamic fields with no bootstrap current are the other route to no net current.
- Coil design ill-posedness with V-506: the missing bound on field error versus coil-plasma distance.
- Energy principle with V-507: stability certificate form for a control law that steers away from unstable regions.
- Shutdown-time lower bound with V-517: the actuator-limit calculation a proved safe path must respect.
- Runaway threshold with V-508: temperature and time thresholds a mitigation proof must handle.
- Disruption predictor reliability with V-507: the gap between 95 percent and 99.99 percent.
- Rayleigh-Taylor growth laws with V-510: the growth model that a design certificate would bound.
- Beam-loading theorem and efficiency formula with V-512: exact efficiency in chained stages.
- Driver depletion efficiency with V-513: efficiency limit alongside the plasma-recovery limit.
- Open positron acceleration with V-518: the stated frontier.
- Hosing growth formulas with V-512: stability condition for the beam in a chained stage.
- Reconnection rate derivation with V-514: global forecasts need the rate and onset law.
- Cross-section uncertainty with V-515 and V-519: the data gap for model-designed etch reactors.

## Impressions
The most transferable pieces are the exact relations for plasma accelerators (beam loading, depletion, blowout properties) and the near-axis expansions for stellarator design: both give closed-form design rules that a proof assistant could check. The reconnection results are rates with no first-principles derivation. The disruption results are mostly engineering estimates rather than theorems, so they would need a control-theory formulation (reachable shutdown set under voltage limits) before they become checkable statements. Plasma-surface and low-temperature work lacks theorems at the level needed for certified etch recipes.

## Not covered
Gyrokinetic turbulence theory and the Landau-damping results (held as RP-216), neoclassical transport details, fusion blanket neutronics, tritium breeding, laser-plasma instabilities (stimulated Raman and Brillouin scattering), laser-driven wakefield stages, plasma propulsion, dusty plasmas, and magnetospheric substorm theory beyond reconnection.
