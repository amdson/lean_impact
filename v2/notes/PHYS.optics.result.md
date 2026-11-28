# PHYS.optics: Optics and photonics (result pass)

## Before reading
Optics produces three kinds of result useful to us. (1) Exact structure theorems for designed light-handling systems: any unitary transformation can be built from a mesh of two-port interferometers; reflector shapes for a prescribed light pattern are optimal transport maps; light concentrators reach the conservation-of-etendue limit. (2) Conservation laws and bounds that no design can beat: delay-bandwidth limits, limits on achromatic flat lenses, amplifier noise floors, the detailed-balance limit of solar cells, the count of independent degrees of freedom of an image or hologram. (3) Quantum-optical statements about what measurement or computation is possible: boson sampling, loss thresholds for photonic quantum computing, quantum limits to resolving two close sources, transduction limits. Open problems here sit where a bound exists but no design reaches it, or where a design exists but its error or yield is only simulated: error-tolerant meshes, certified lens optimality, fabrication-robust inverse design, optical neural network accuracy per photon. I did not repeat leaves already held: photonic design optimality (PHY-071), scattering and Fano-Bode limits (RP-232), photonic band gap existence (RP-233), compressed sensing, phase retrieval and super-resolution thresholds (RP-124 to RP-126), sphere packing, Lieb-Robinson.

## Sources
- S1 | https://arxiv.org/abs/2106.04363 and ar5iv version (Hamerly, Bandyopadhyay, Englund, stability of self-configuring multiport interferometers) | read in full: no | read abstract, introduction, error model and error scaling, conclusion and reference list; the middle algorithm sections only skimmed | new leaves: 3
- S2 | https://ar5iv.labs.arxiv.org/html/1812.07614 (Hamerly et al., large-scale optical neural networks by photoelectric multiplication) | read in full: no | read abstract, introduction, device model and the whole standard-quantum-limit section; supplement not read | new leaves: 2
- S3 | https://ar5iv.labs.arxiv.org/html/1511.00552 (Tsang, Nair, Lu, quantum theory of superresolution) | read in full: no | read abstract, introduction and setup; proofs not read | new leaves: 1
- S4 | search summaries on error tolerance of Reck and Clements meshes | read in full: no | summaries only | new leaves: 1
- S5 | search summaries on achromatic metalens limits (Shastri and Monticone; later papers) | read in full: no | summaries only | new leaves: 1
- S6 | search summaries on fusion-based photonic quantum computing and bosonic code thresholds (Bartolucci et al.; Melkozerov et al.; Fukui) | read in full: no | summaries only | new leaves: 2
- S7 | search summaries on holographic display etendue limits | read in full: no | summaries only | new leaves: 1
- S8 | search summaries on quantum transduction limits | read in full: no | summaries only | new leaves: 1
- S9 | search summaries on light trapping limits (Yu, Raman, Fan) | read in full: no | summaries only | new leaves: 1

## Result leaves
### R: Universal linear optics: every N by N unitary matrix can be realised exactly by a mesh of N(N-1)/2 two-port tunable interferometers (Mach-Zehnder units with two phase settings) in a triangular layout (Reck, Zeilinger, Bernstein, Bertani 1994) or a rectangular layout of depth N with balanced loss (Clements et al. 2016), with the settings found by a sequence of two-by-two rotations.
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- status: proven
- detail: exact for perfect components; the counting is optimal for the number of tunable units needed by dimension count.
- type: universality theorem with explicit construction
- used: programmable photonic processors and photonic quantum chips
- mark: in source
- source: S1

### R: Error scaling of unitary meshes: with independent random errors of root-mean-square size sigma in each coupler angle, the relative error of the realised matrix grows like sqrt(2(N-1)) times sigma to first order, because every coupler contributes equally; so required component precision tightens as meshes grow. Local correction of each unit is possible when the coupler errors keep the splitting range within [2|alpha+beta|, pi - 2|alpha-beta|], but applies only to meshes without redundant units.
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- status: proven
- detail: first-order estimate under an uncorrelated error model (Hamerly, Bandyopadhyay, Englund 2022); simulations elsewhere find the share of reachable unitaries falls sharply with size at fixed errors (about 1 percent coverage at sigma 0.02 for 32 by 32 in one report seen in search summary).
- type: error accumulation law
- used: guides precision targets for photonic neural networks
- mark: in source
- source: S1

### R: Open: a mesh architecture for programmable unitaries whose output error is bounded independent of size (or grows slower than the square root of the number of ports) from imperfect couplers, without doubling chip area and without per-chip calibration.
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- status: open
- detail: known partial remedies are pairing units (Miller 2015, doubles loss and area), redundant layers (Fldzhyan, Saygin, Kulik 2020; Saygin et al. 2020), local correction, in-situ training; none comes with a proved size-independent bound.
- type: robust architecture with guarantee
- used: not used
- mark: in source
- source: S1

### R: Stable self-configuration of a mesh: setting phases by matching sequential matrix elements is numerically unstable for large imperfect meshes, while schemes based on power ratios and orthogonality converge even with large errors and need only detectors at the outputs for a triangular mesh (plus one diagonal row of monitors for a rectangular mesh), without knowing the imperfections.
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- status: partial
- detail: stability shown by analysis and simulation; a proof of convergence rate with a bound on residual error versus mesh size and noise is not given.
- type: algorithm with stability analysis
- used: research prototypes
- mark: in source
- source: S1

### R: Open: a photonic circuit design for a given response with a proved bound on the response error under all allowed width, thickness and index variations of the fabrication process, with no per-chip heater tuning.
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- status: open
- detail: robust-optimisation formulations exist for small devices (worst-case over sampled variations); a guarantee over the continuous variation set for full circuits, and a statement of when it is impossible, are not known.
- type: robust design certificate
- used: not used
- mark: own
- source: prior

### R: Delay-bandwidth limit for slow light (Miller 2007): in a linear one-dimensional structure, the product of achievable delay and bandwidth is bounded by roughly the index change times the length divided by the wavelength, so storing or delaying many bits needs size proportional to the number of bits.
- topic: PHYS.optics.integrated-photonics-and-photonic-device
- status: proven
- detail: derived from causality and the limit on index change; the same logic bounds resonator chains and underlies bandwidth limits for dispersion-engineered devices.
- type: fundamental limit
- used: design benchmark for optical buffers
- mark: own
- source: prior

### R: Far-field reflector and lens design as optimal transport: finding a surface that turns a source with a given intensity pattern into a prescribed far-field pattern is an optimal transport problem with a logarithmic cost; solutions exist and are unique under mass-balance and regularity conditions (Wang 1996; Oliker, Glimm; Gutierrez), and numerical algorithms converge.
- topic: PHYS.optics.optical-design-and-imaging-systems
- status: proven
- detail: point sources and prescribed far-field patterns are solved; near-field targets, extended sources and several surfaces are only partly covered.
- type: exact design by transport theory
- used: freeform illumination optics for lamps and headlights
- mark: own
- source: prior

### R: Non-imaging optics at the etendue limit: a concentrator accepting light within half-angle theta in a medium of index n cannot exceed concentration n squared over sin squared theta in two dimensions (and its square in three), and the compound parabolic concentrator reaches it (Winston); the simultaneous multiple surface method (Minano and Benitez) designs several surfaces that couple prescribed bundles of rays exactly.
- topic: PHYS.optics.optical-design-and-imaging-systems
- status: proven
- detail: limit follows from conservation of etendue; designs reaching it exist in two dimensions; three-dimensional freeform with the same exactness is partial.
- type: conservation-law bound with matching construction
- used: solar concentrators, lamp optics
- mark: own
- source: prior

### R: Perfect imaging in ray optics: the Luneburg and Maxwell fisheye refractive-index profiles image certain surfaces or points exactly; "absolute instruments" (Maxwell) are the class where every point has an exactly conjugate point, and they are shown to be the only ray-optics devices with perfect imaging (Minano 2006; Tyc, Herzog, Leonhardt and others 2011).
- topic: PHYS.optics.optical-design-and-imaging-systems
- status: partial
- detail: classification is for ray optics; the wave-optics resolution of such devices (whether they beat the diffraction limit) has been debated; practical lenses with non-ideal profiles are not covered.
- type: classification of perfect designs
- used: microwave Luneburg lenses
- mark: own
- source: prior

### R: Number of degrees of freedom of an image: a diffraction-limited system with aperture area A, numerical aperture NA, at wavelength lambda transmits about 2 A NA squared over lambda squared independent samples (times two for polarisation), the space-bandwidth product (Toraldo di Francia 1955; Gori and Guattari; Bertero and Boccacci), with the spectrum of the imaging operator dropping sharply beyond that count.
- topic: PHYS.optics.optical-design-and-imaging-systems
- status: proven
- detail: sharp transition holds for band-limited models; with noise, usable count depends on signal-to-noise ratio (super-resolution thresholds are RP-125).
- type: counting theorem
- used: sets pixel-count and information-capacity limits for cameras and displays
- mark: own
- source: prior

### R: Open: a certificate that no lens system in a stated family (number of elements, surface types, glass catalogue) has a lower merit function value than the one found, as a mathematical proof checkable by machine.
- topic: PHYS.optics.optical-design-and-imaging-systems
- status: open
- detail: lens design is non-convex with many local minima; branch-and-bound or sum-of-squares relaxations exist only for one or two surfaces.
- type: global optimality certificate
- used: not used
- mark: own
- source: prior

### R: Open: a method that returns, for a lens design and stated manufacturing error distributions, a proved lower bound on the fraction of units that meet specification, in place of Monte Carlo sampling with safety margins.
- topic: PHYS.optics.optical-design-and-imaging-systems
- status: open
- detail: first-order sensitivity analysis gives approximate yield; a rigorous bound for large tolerance ranges is not known.
- type: yield bound
- used: not used
- mark: own
- source: prior

### R: Quasi-phase-matching design by Fourier analysis: in the weak-conversion regime the generated nonlinear wave is the Fourier transform of the domain pattern of the poled crystal, so any desired conversion spectrum can be approximated by a designed domain sequence (Imeshev, Fejer 2000); outside the weak regime (depleted pump, cascaded steps) the design problem is non-convex with no known global optimum.
- topic: PHYS.optics.lasers-and-nonlinear-optics
- status: partial
- detail: exact in the undepleted limit; strongly nonlinear designs found by optimisation without guarantees.
- type: exact design in a linear regime
- used: tailored frequency conversion devices
- mark: own
- source: prior

### R: Kerr frequency comb as a driven damped nonlinear Schrodinger equation (Lugiato-Lefever): localised bright soliton solutions exist in a window of detuning and drive, and their bifurcation structure has been analysed (partly rigorously, partly numerically); a classification of all stable states for a given resonator, with proof of which hold for given dispersion, is open.
- topic: PHYS.optics.lasers-and-nonlinear-optics
- status: partial
- detail: details here come from prior knowledge and should be checked; I did not find a source.
- type: model with partial rigorous analysis
- used: microresonator comb design by simulation
- mark: own
- source: prior

### R: Noise floor of optical amplifiers (Caves 1982): any phase-insensitive linear amplifier adds noise equivalent to at least half a photon at the input per unit gain beyond one, so the noise figure is at least 3 decibels at high gain, while phase-sensitive amplifiers can in principle have a noise figure of 0 decibels.
- topic: PHYS.optics.fibre-and-optical-communications-physics
- status: proven
- detail: follows from preservation of commutation relations; phase-sensitive amplifiers have been demonstrated in fibre links with lower noise.
- type: fundamental limit with an evading construction
- used: sets link-budget limits; phase-sensitive amplification in experiments
- mark: own
- source: prior

### R: Principal modes of fibres: for any fibre with mode and polarisation coupling there are input states (principal states of polarisation, Poole and Wagner 1986; principal modes of multimode fibre, Fan and Kahn 2005) to first order free of dispersion in their output, given by eigenvectors of the group delay operator; the capacity of multi-mode links grows with the number of modes if mode-dependent loss is small, and falls with it (Ho and Kahn).
- topic: PHYS.optics.fibre-and-optical-communications-physics
- status: proven
- detail: first-order theory; higher-order and nonlinear effects limit the bandwidth over which principal modes are stable.
- type: structure theorem
- used: polarisation mode dispersion compensation; multi-mode research links
- mark: own
- source: prior

### R: Gaussian noise model of fibre nonlinearity: to first order in the nonlinearity, nonlinear distortion of dispersive uncompensated links acts as additional Gaussian noise whose power grows as the cube of launch power and has a closed form in the signal spectrum (Mecozzi and Essiambre; Poggiolini; Dar et al.).
- topic: PHYS.optics.fibre-and-optical-communications-physics
- status: partial
- detail: perturbative result; corrections for non-Gaussian signals and for strong nonlinearity are known to matter.
- type: perturbative performance law
- used: network planning tools
- mark: own
- source: prior

### R: Bandwidth limits of achromatic flat lenses: the group delay a thin flat lens must supply across the aperture, multiplied by bandwidth, is bounded for any linear passive structure, so the achievable bandwidth falls as lens diameter and numerical aperture grow (and with field of view); published achromatic metalenses obey the bound, with sizes of order hundreds of micrometres at numerical aperture 0.1 or more in the visible (Shastri and Monticone; Presutti and Monticone).
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: partial
- detail: closed-form relation reported for the perfectly achromatic regime (not checked); bound for multilayer or non-local metasurfaces and for partial correction is incomplete.
- type: delay-bandwidth bound for a design class
- used: guides metalens design
- mark: in source
- source: S5

### R: Local passive metasurfaces cannot perfectly redirect a plane wave to a large angle: power-flow conservation requires the surface response to be non-local (or to use auxiliary evanescent waves) for unit efficiency (Asadchy et al.; Ra'di, Sounas, Alu 2017), and designs of meta-gratings with several elements per period achieve near-unit efficiency.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: for lossless passive surfaces under the stated model; efficiency limits for finite size and bandwidth are partial.
- type: impossibility with a repairing construction
- used: metasurface beam deflectors
- mark: own
- source: prior

### R: Minimum feature size in inverse design: shape and topology optimisation with a perimeter penalty is well posed (existence of optimal designs, Ambrosio and Buttazzo 1993), and density filtering plus projection gives designs with a controlled length scale in practice, but a design guaranteed to remain near its optimum under over- and under-etching is only obtained by robust formulations without a global guarantee.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: partial
- detail: existence is a theorem for scalar models; for Maxwell problems with fabricated constraints, guarantees on robustness are missing.
- type: well-posedness result with heuristic practice
- used: topology optimisation of photonic devices
- mark: own
- source: prior

### R: Standard quantum limit for optical neural networks: with matrix products done by homodyne detection, shot noise adds to each layer's output a term of relative size 1 over the square root of the number of photons per multiply-accumulate, so layer signal-to-noise ratio is proportional to photon count per operation; simulations of digit-recognition networks keep near full accuracy down to about 50 to 100 zeptojoules per operation (0.5 to 1 photon) for a large layer and 5 to 10 photons for a small layer; an experiment reached 98 percent accuracy at about 0.038 photons per operation.
- topic: PHYS.optics.optical-computing
- status: partial
- detail: the noise law is derived; the energy minimum is empirical for specific networks. A theorem bounding accuracy loss in terms of photons per operation for a class of networks is not known.
- type: noise-energy trade-off
- used: guides design of optical accelerators
- mark: in source
- source: S2

### R: Open: a whole-system bound on energy per operation for an optical or analog-optical computer that counts conversion between electrical and optical signals, modulators, detectors and the precision needed for a stated task, with a design that reaches it.
- topic: PHYS.optics.optical-computing
- status: open
- detail: optical-domain bound is quantum noise; electrical weight generation is reported near femtojoules per operation, far above it; no combined theorem.
- type: system-level bound
- used: not used
- mark: own
- source: S2

### R: Boson sampling (Aaronson and Arkhipov 2011): sampling the output photon pattern of a random linear-optical unitary with single photons input is hard for classical computers, unless the polynomial hierarchy collapses, under two conjectures about permanents of Gaussian random matrices.
- topic: PHYS.optics.quantum-optics
- status: partial
- detail: hardness for exact sampling proven under standard assumptions; for approximate sampling with photon loss it depends on unproven conjectures; classical algorithms for lossy cases were later found (Oszmaniec, Brod; Garcia-Patron et al.).
- type: conditional hardness
- used: photonic quantum advantage experiments
- mark: own
- source: prior

### R: Loss thresholds for photonic fusion-based quantum computing (Bartolucci et al. 2023): a scheme with small entangled resource states and probabilistic two-photon measurements tolerates 10.4 percent photon loss per fusion, equal to 2.7 percent loss per photon; in integrated implementations, fault tolerance needs single-photon generation and detection efficiency above about 0.973 (Melkozerov et al.); failed fusions set a noise floor even at zero loss.
- topic: PHYS.optics.quantum-optics
- status: partial
- detail: thresholds from numerical simulation of decoders on error models, not proofs; a proof of threshold for the whole architecture with realistic imperfections is open.
- type: threshold
- used: roadmaps of photonic quantum computing companies
- mark: in source
- source: S6

### R: Bosonic codes: Gaussian operations (beam splitters, squeezers, homodyne detection) cannot correct Gaussian noise (Niset, Fiurasek, Cerf 2009), so non-Gaussian resources such as Gottesman-Kitaev-Preskill (GKP) states are needed; the squeezing required for fault tolerance is estimated at 7.4 and 8.4 decibels in one hybrid scheme with 1 and 5 percent photon loss respectively, and as little as 3.8 decibels at very low loss.
- topic: PHYS.optics.quantum-optics
- status: partial
- detail: no-go is a theorem; squeezing thresholds are from numerical models (Fukui 2024 for the hybrid scheme); the best achievable threshold with realistic non-Gaussian state preparation is open.
- type: no-go with threshold estimates
- used: bosonic quantum computing research
- mark: in source
- source: S6

### R: Quantum limit to resolving two incoherent point sources (Tsang, Nair, Lu 2016): the quantum Fisher information for estimating their separation stays constant as the separation goes to zero, whereas direct intensity imaging has Fisher information vanishing like the square of separation (Rayleigh's curse); spatial-mode demultiplexing (sorting the field into Hermite-Gauss modes before photon counting) attains the quantum bound in ideal conditions, in one and two dimensions.
- topic: PHYS.optics.quantum-optics
- status: proven
- detail: assumes known, equal source brightness and weak thermal sources; unknown or unequal brightness can bring precision back to zero (Li and Pang 2024); full treatments are being extended (2025).
- type: quantum bound with matching measurement
- used: laboratory demonstrations
- mark: in source
- source: S3

### R: Metrology limits with loss: phase estimation with N photons can reach error of order 1/N (Heisenberg scaling) for ideal states, but with any constant loss the best scaling returns to 1/sqrt(N) with a constant improvement limited by the loss (Escher et al. 2011; Demkowicz-Dobrzanski, Kolodynski, Guta 2012).
- topic: PHYS.optics.quantum-optics
- status: proven
- detail: tight bounds known for loss and dephasing models; for correlated or non-Markovian noise the achievable gain is partial.
- type: bound with matching states
- used: guides squeezed-light interferometers
- mark: own
- source: prior

### R: Limits of microwave-to-optical quantum transduction: with cooperativity C = 4 g n_p / (kappa_o kappa_m) (coupling rate g, pump photon number n_p, optical and microwave loss rates), near-unit efficiency needs C near one and matched extraction; unit efficiency and zero added noise cannot be reached together in practice, though efficiency above one half with added noise below one photon is possible; the efficiency-bandwidth product of cavity electro-optic or electro-optomechanical converters is capped by pump power and nonlinear coupling (Shi and Zhuang), with intraband entanglement proposed to go around the cap.
- topic: PHYS.optics.quantum-optics
- status: partial
- detail: statements from reviews and model analyses; a closed-form minimum added noise as a function of cooperativity was not found; lab devices report about 0.16 added photons at low efficiency.
- type: efficiency-noise trade-off
- used: guides transducer research
- mark: in source
- source: S8

### R: Light trapping in solar cells: the classical Yablonovitch limit says path-length enhancement is at most 4 n squared (n the refractive index) for a thick weakly absorbing cell with isotropic emission; for structures thinner than the wavelength, coupled-mode theory shows absorption can go far beyond it (Yu, Raman, Fan 2010: a design with 12 times the limit over broad bandwidth, theoretical), and a broader thermodynamic bound on broadband light coupling exists (Yu, Raman, Fan, later work).
- topic: PHYS.optics.displays-lighting-and-photovoltaic-optic
- status: proven
- detail: the 4n squared limit holds for bulk; nanophotonic bounds hold under stated coupling assumptions; designs reaching the nanophotonic bound over the full solar spectrum are open.
- type: bound with regime of validity
- used: texturing of solar cells
- mark: in source
- source: S9

### R: Detailed-balance limits of solar conversion: a single band-gap cell under unconcentrated sunlight cannot exceed about 33 percent (Shockley and Queisser 1961); stacks of infinitely many junctions reach about 68 percent unconcentrated and about 87 percent at full concentration (De Vos 1980).
- topic: PHYS.optics.displays-lighting-and-photovoltaic-optic
- status: proven
- detail: the limits assume ideal emission and absorption; limits for hot-carrier, intermediate-band and spectrum-splitting schemes are model-dependent.
- type: thermodynamic bound
- used: benchmark for all photovoltaics
- mark: own
- source: prior

### R: Etendue and degree-of-freedom limit for holographic displays: a phase-only light modulator with P pixels controls about P independent wavefront values, so the product of field of view and eye-box is bounded by pixel count; for example a 1080p modulator supports about 80 degrees of field of view with an eye-box under one millimetre, or the reverse; etendue expanders and waveguide pupil expansion trade this off but do not remove it for a single modulator.
- topic: PHYS.optics.displays-lighting-and-photovoltaic-optic
- status: partial
- detail: counting argument is sound; whether any passive element can expand etendue without losing the information needed for full 3D reconstruction is not settled.
- type: counting bound
- used: guides holographic display architecture
- mark: in source
- source: S7

### R: Optimal colour solid (Schroedinger 1920; MacAdam 1935; Rosch): the set of all colours produced by reflectance spectra between zero and one is bounded by spectra that switch between zero and one at most twice (optimal colours); this fixes the largest possible gamut and the best efficacy for lamps with a stated colour rendering requirement.
- topic: PHYS.optics.displays-lighting-and-photovoltaic-optic
- status: proven
- detail: classical; extensions to lamps with spectra of prescribed colour rendering metrics are numerical.
- type: extremal structure theorem
- used: colour science, lamp spectrum design
- mark: own
- source: prior

### R: Coded apertures with flat correlation: uniformly redundant arrays (Fenimore and Cannon 1978; modified arrays of Gottesman and Fenimore 1989), built from quadratic residues or difference sets, have perfectly flat periodic autocorrelation sidelobes, so an image can be decoded from a mask-coded shadow without artefacts in the ideal model.
- topic: PHYS.optics.computational-imaging-and-microscopy
- status: proven
- detail: exact for noiseless periodic models; noise amplification of decoding for large open fractions is a trade-off known only in special cases.
- type: algebraic construction
- used: x-ray and gamma-ray astronomy, lensless imaging
- mark: own
- source: prior

### R: Wavefront shaping through scattering media: controlling N independent modes of the input with phase-only modulation, the intensity enhancement at a target spot is about (pi/4) N relative to the average speckle (Vellekoop and Mosk 2007), and the transmission matrix of a scattering medium has the same universal singular value distribution (bimodal law) as a random matrix, allowing near-perfect transmission channels.
- topic: PHYS.optics.computational-imaging-and-microscopy
- status: proven
- detail: for ideal control and stationary media; limits for moving or thick tissue with partial control are open.
- type: enhancement law
- used: focusing through diffusers in the lab
- mark: own
- source: prior

### R: Fisher-information limit for single-molecule localisation: the best precision of position estimation from N detected photons is about s over the square root of N (s the width of the point spread function), with corrections for pixelation and background (Thompson 2002; Mortensen 2010); stimulated emission depletion microscopy resolution scales as wavelength over (2 NA times the square root of 1 plus saturation ratio).
- topic: PHYS.optics.computational-imaging-and-microscopy
- status: proven
- detail: bound for known point spread function; designs of point spread functions reaching the bound in three dimensions for a given photon budget are studied by optimisation.
- type: estimation bound
- used: standard in super-resolution microscopy
- mark: own
- source: prior

### R: Ptychography uniqueness: with sufficiently overlapping illumination positions, the object is determined up to a global phase from the measured diffraction magnitudes (Fannjiang and others); convergence of the standard alternating-projection algorithms from arbitrary starts is not proven.
- topic: PHYS.optics.computational-imaging-and-microscopy
- status: partial
- detail: uniqueness results for generic probes; algorithms with proved convergence (convex lifting) exist at high cost; practical reconstruction relies on heuristics.
- type: identifiability with algorithm gap
- used: x-ray and electron microscopy
- mark: own
- source: prior

## Link hints
- Universal linear optics and error scaling with V-173: meshes whose output error is bounded as size grows.
- Error-tolerant mesh open problem with V-173: direct statement of the missing result.
- Stable self-configuration with V-139: tuning-free operation despite fabrication variation.
- Robust photonic design open problem with V-139 and V-170: yield and variation guarantees for photonic chips.
- Robust design with V-171: end-to-end yield bounds for multi-die packages.
- Minimum feature size well-posedness with V-175: inverse designs guaranteed fabricable.
- Optimal transport reflector design with V-181: waveguide display uniformity by transport-based design.
- Etendue limit and perfect imaging with V-177: certificates in lens design start from such extremal designs.
- Lens certificate and yield open problems with V-177 and V-178: direct statements.
- Degrees of freedom of images with V-182: camera optics and decoder designed together with reconstruction guarantee.
- Coded apertures with V-182: algebraic masks with exact decoding.
- Metalens bandwidth limits with V-176: large-aperture high-NA metasurface lenses.
- Quasi-phase-matching Fourier design with V-183: dispersion-engineered nonlinear devices.
- Standard quantum limit of optical networks with V-174: full-system energy and precision accounting.
- Standard quantum limit with V-220: analog in-memory style inference energy claims.
- Fusion loss thresholds with V-184: loss budget derived by proof of fault tolerance.
- Bosonic code no-go with V-184: why non-Gaussian states are required.
- Transduction limits with V-351: converter between microwave and light keeping quantum information.
- Holographic display counting bound with V-234: real-time true 3D displays.

## Impressions
The most transferable pieces are the conservation and counting bounds (etendue, degrees of freedom, delay-bandwidth), which apply to any system that moves information through a limited aperture: displays, cameras, metalenses, delay lines and wireless arrays. The mesh error-scaling analysis is a clean template for any cascaded analog computation, linking to analog in-memory arrays. The optimal transport reformulation of freeform optics is a rare case where a design problem is solved exactly and might extend to other illumination and radiation-pattern design. Open problems with the clearest statement: error-bounded programmable meshes, whole-system energy bounds for optical computing, and a certificate for lens optimality.

## Not covered
Page reading was only partly available: three pages were read in part (intro, key sections, conclusions) and the rest of the sources are search summaries, so numbers such as threshold values and the closed-form achromatic relation are unchecked. Eight searches were used. Not covered: lasers (mode locking, linewidth), most of nonlinear optics theory, photonic crystal fibre theory, adaptive optics, optical coherence tomography theory, structured light and orbital angular momentum, thermal radiation engineering, non-reciprocal optics, and quantum memories. The Kerr comb leaf rests on memory with no source.
