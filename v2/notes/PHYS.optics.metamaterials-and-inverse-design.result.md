# PHYS.optics.metamaterials-and-inverse-design: Metamaterials and inverse design (result pass)

## Before reading
This topic produces four kinds of result. (1) Upper limits on what any structure can do: sum rules, bandwidth limits, and bounds on effective properties of mixtures. (2) Computed bounds: since about 2018 a family of methods turns "how good could any design be" into a convex optimisation problem, giving a certificate that no design in a region can beat a stated number. (3) Exact constructions: coordinate-transformation cloaks, laminates that attain composite bounds, structures designed by adjoint gradients. (4) Open questions about robustness and size: designs that survive fabrication spread, bounds for large apertures, bounds that include a smallest feature. The parent note already holds delay-bandwidth for slow light, optimal transport for reflectors, etendue, perfect imaging, degrees of freedom of images, bandwidth limits of flat lenses, the impossibility of local passive metasurfaces redirecting to large angles, and the existence theory with a perimeter penalty. I do not repeat those. One thing the reading changed: I thought bounds of the duality kind could include any fabrication rule; the pages say the framework needs the constraint to be linear or quadratic in the field, so a minimum feature size or an etching tolerance cannot simply be added. I also had not known that a numerical search for the largest photonic band gap, without any fabrication rule, found no gap above about 30 percent for index contrast below 3.6, and that no proof of such a limit exists.

## Sources
- S1 | https://arxiv.org/pdf/1811.12936 | read in full: yes for sections 1 to 3 and the conclusion (the duality derivation and numerical example sections 4 to 6 skimmed) | Lagrange duality lower bound on any physical design objective, bi-convex structure, Boolean versus continuous design | new leaves: 3
- S2 | https://arxiv.org/html/2410.20375v1 | read in full: no (abstract, introduction, conclusions and the four-question outlook read; the numerical sections not read) | extension of duality bounds to topology optimisation, finite elements, vector fields, elastic plates; list of open questions | new leaves: 3
- S3 | https://arxiv.org/pdf/1801.06715 | read in full: no (abstract, introduction, the bandgap and transformation optics paragraphs, experimental challenges section and the summary outlook read; application sections on nonlinear and topological optics skimmed) | review of inverse design in nanophotonics with open questions | new leaves: 3
- S4 | https://arxiv.org/pdf/2008.13325 | read in full: no (abstract, introduction, local conservation laws section, S-matrix feasibility section, bandwidth section and conclusions read; supplement not read) | semidefinite bounds from local conservation laws: minimum size of a scatterer implementing a discrete Fourier transform, far-field extinction over any bandwidth | new leaves: 3

## Result leaves
### R: Weak duality certificate for design (Angeris, Vuckovic, Boyd 2019): for the problem of choosing a material value at each grid cell (between zero and a maximum) so the field of a linear wave equation is closest to a target field, every value of a dual variable gives a lower bound on the best achievable error over all designs, the best bound is the optimum of a convex problem (a quadratic program with quadratic constraints after rewriting), and the bound also holds for the harder two-material (silicon or air in each cell) version.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: The design problem is bi-convex (convex in the field for fixed structure and in the structure for fixed field); the lower bound is computed by Lagrange duality. In a two-dimensional multimode resonator example the bound is close to the error of a design found by ADMM (an alternating optimisation method), so those designs are near global optimum. Missing: a guarantee that the bound is tight.
- type: certificate of optimality gap
- used: used in research on photonic design; not in commercial tools
- mark: in source
- source: S1

### R: Open: conditions under which the duality bound for physical design has no gap, that is, the best design meets the bound; or a bound on the gap in terms of the grid size, material contrast and number of modes.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: open
- detail: S1 and S2 both say tightness cannot be guaranteed and numerical inconsistencies appear (worse for elasticity, because of large contrasts in the matrices). Missing: a theorem giving zero gap for a nontrivial class (for example single-frequency scattering with enough design freedom) or a computable gap certificate.
- type: tightness of a relaxation
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: extend the computational bound to design problems whose design variable sits in the differential operator (stiffness-like, static problems) rather than as a diagonal term, to arbitrary constraints on the design (minimum feature size, curvature, etching tolerance), and to nonlinear optics where conservation laws are no longer quadratic.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: open
- detail: S2 outlook items 1 and 2 and S4's conclusion list these gaps: the framework needs constraints linear or quadratic in the field and a design that acts locally on one degree of freedom. S2 suggests a mixed first-order formulation to restore locality for elasticity, untried. Missing: any bound that keeps a minimum feature size, which is the constraint fabrication imposes.
- type: scope of a bounding method
- used: not used outside the field
- mark: in source
- source: S2

### R: Local conservation laws give computable bounds (Kuang and Miller 2020): for any structure inside a designable region with given material, the complex Poynting theorem holds not only over the whole scatterer but over any subregion; written in terms of polarisation currents these are an infinite family of quadratic constraints, and a semidefinite relaxation that iteratively imposes only the maximally violated ones gives a global bound on any linear figure of merit, such as the maximum extinction averaged over any bandwidth (which previous bounds failed to bound, since they diverged) with a cylinder shown nearly optimal.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: The relaxation is valid in general; tightness is only seen numerically in two-dimensional examples of size about one wavelength. Missing: the same for three dimensions and for large regions (cost of semidefinite programming, S4 conclusion).
- type: bound by relaxation
- used: used in research on meta-optics
- mark: in source
- source: S4

### R: Minimum size of an optical computer: using the local conservation bounds, for a nonmagnetic two-dimensional scatterer of refractive index sqrt(12) there is a computable smallest diameter (relative to wavelength) below which no pattern of any kind can realise a target scattering matrix equal to a three-channel discrete Fourier transform to 99 percent fidelity, and for a splitter into 2M+1 channels the bound grows with the number of channels (where the bound with global constraints only falsely stays at wavelength scale).
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: Computed numerically over a grid of Fourier matrices (sample-point parameters t2, t3). Missing: scaling law of minimum size with number of channels and a matching design that reaches it for large channel number.
- type: size lower bound for a function
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: the Pareto frontier of diameter, bandwidth and efficiency for a metalens (large-area, broadband), and the optimal architecture and form factor.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: open
- detail: S4's conclusion says trade-offs are clear but the frontier unknown, and that its bounds may resolve it, but that semidefinite relaxations cost too much beyond wavelength-scale structures. Missing: a fast solver for the bound (fast solvers or chordal sparsity named) or an analytic scaling theorem.
- type: bound at large scale
- used: not used outside the field
- mark: in source
- source: S4

### R: Open: a proof that the relative photonic band gap of any periodic dielectric structure with refractive index contrast below 1 to 3.6 is below about 30 percent (the largest found by a numerical inverse design search over many starting points, only slightly above the hand-designed face-centred-cubic crystals).
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: open
- detail: S3 states the numerical evidence (Men and others) and says no argument proving a bound set by material constraints exists. Missing: any rigorous upper bound on the gap size as a function of contrast, dimension and polarisation (trivial bounds exist; sharp ones do not).
- type: upper bound for a design target
- used: not used outside the field
- mark: in source
- source: S3

### R: Open: the breadth of phase and polarisation control per unit thickness: how much independent control of phase and polarisation of transmitted light a layer of thickness t can provide as a function of index contrast, number of channels and bandwidth.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: open
- detail: S3 poses it after reviewing inverse designed metasurfaces for diffraction and polarisation control; local conservation bounds (S4) are a possible tool; the parent note's result that local passive metasurfaces cannot redirect at large angle is one slice.
- type: control capacity of a layer
- used: not used outside the field
- mark: in source
- source: S3

### R: Open: a design method that is robust to photolithography process variation (defocus, exposure dose) with a proved bound on performance change; current minimum-feature filters work for electron-beam writing and, in simulation, with optical proximity correction, but are not robust to those variations.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: open
- detail: S3 lists this as the top improvement needed, because inverse designed devices have not entered industry since nearly all were written by electron beam. Missing: a worst-case-over-process model with a certificate; the density filter and projection method gives no guarantee beyond the filter radius.
- type: robustness guarantee
- used: not used outside the field
- mark: in source
- source: S3

### R: Adjoint gradient: the derivative of any figure of merit of a linear wave solution with respect to all N design parameters (one per grid cell) is obtained from just two field solutions, the forward one and one with the adjoint source, at cost independent of N.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: Standard linear algebra identity applied to Maxwell finite-difference or finite-element systems (Lalau-Keraly and others 2013). Missing: for problems with many frequencies or large domains the two solves are still too expensive for three-dimensional large devices (S3: dozens to hundreds of solves per device).
- type: exact gradient at constant cost
- used: used in all current photonic inverse design
- mark: in source
- source: S3

### R: Sum rule for extinction (Purcell 1969; Sohl, Gustafsson, Kristensson 2007): for any passive linear scatterer the integral of its extinction cross section over all wavelengths equals pi squared times the static polarisability (for each polarisation, in the long wavelength dipole case), so extinction cannot be raised at some wavelengths without lowering it elsewhere, and bandwidth-limited scattering is bounded by static material properties.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: Follows from causality and analyticity of the response in the upper half of the complex frequency plane. Cited as the all-frequency sum rule in S4. Missing: sharp finite-bandwidth versions (S4 supplies computational ones).
- type: sum rule
- used: used in antenna and scattering theory; rarely in metamaterial design
- mark: own
- source: S4

### R: Absorber limits by causality: a metal-backed absorbing layer with permeability and thickness d reflects with coefficient rho over a wavelength band such that the integral over wavelength of the log of 1 over the magnitude of rho is at most 2 pi squared times the static permeability times thickness (Rozanov 2000); the Bode-Fano limit gives a matching bound for a load with reactive part (integral of log of 1 over reflection coefficient over frequency at most pi over the product of resistance and capacitance).
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: Recalled from memory (forms are standard; constants should be checked before use). Missing: matching constructions for the generalised cases and for non-metal-backed absorbers.
- type: causality bandwidth limit
- used: used in absorber and antenna matching design
- mark: own
- source: prior

### R: Temporal coupled-mode theory constraints: a single resonance coupled to two ports with a symmetric structure cannot absorb more than half of incident power (a one-port or an asymmetric two-port resonator can reach full absorption at critical coupling, where radiative and absorptive loss rates are equal), and energy conservation plus time reversal fix the phase relations of the background scattering matrix (Suh, Wang, Fan 2004).
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: Recalled from memory. Missing: bounds for multi-resonance structures from coupled-mode theory without introducing the full conservation-law relaxation.
- type: constraint on a resonator class
- used: used in absorber and filter design
- mark: own
- source: prior

### R: Composite bounds are attained: the set of all effective conductivity (or permittivity) tensors of mixtures of two isotropic phases at fixed volume fraction is exactly characterised by the Hashin-Shtrikman, Murat-Tartar and Lurie-Cherkaev inequalities, and every point is attained by a laminate of finite rank (layers within layers); the analogous characterisation for elasticity is only partly known (extremal bulk modulus attained by coated spheres; negative Poisson ratio by constructions of Milton).
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: partial
- detail: Complete for two-phase conductivity; for three or more phases and for full elasticity the exact set (G-closure) is not known. Recalled from memory; the introduction of S2 cites Hashin-Shtrikman as the analytical bound used in topology optimisation.
- type: attainable-set characterisation
- used: used in topology optimisation of structures and composites
- mark: own
- source: S2

### R: Cloaks and approximate cloaking: coordinate transformations of the conductivity (or permittivity and permeability) equation give anisotropic profiles that make an inclusion invisible to boundary measurements (Greenleaf, Lassas, Uhlmann 2003, Pendry et al. 2006), but ideal profiles are singular at the cloak's inner boundary; regularised versions give cloaking error of order epsilon in the regularisation (Kohn, Shen, Vogelius, Weinstein 2008), with resonant behaviour of the lossless case limiting how small error can be pushed.
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: Recalled from memory. Missing: a bound that includes bandwidth (a causality limit on cloaking bandwidth exists, Hashemi and others 2010) and realisability with a finite number of layers.
- type: exact transformation with regularised error
- used: used in theory and experiments in microwave cloaks
- mark: own
- source: prior

### R: Homogenisation error: for periodic structures of period epsilon with smooth coefficients the solution of the wave or conduction equation differs from the effective-medium solution by order epsilon in operator norm (Birman and Suslina; Allaire), with boundary layers reducing the rate in the pointwise sense; for high contrast inclusions (the resonant case giving negative effective permeability) homogenisation holds with a modified, frequency-dependent effective medium (Zhikov; Bouchitte and Felbacq).
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: proven
- detail: Recalled from memory. Missing: rates at the actual sizes of experiments (tens of cells), which is where the effective-medium design fails; a design rule that guarantees a finite sample behaves as the infinite one up to stated error.
- type: error estimate for effective medium
- used: used in homogenisation of composites; rarely cited in photonics
- mark: own
- source: prior

### R: Superlens limit with loss: a slab with permittivity minus one plus loss imaginary part delta images near-field detail with resolution of order the wavelength times 1 over the logarithm of 1 over delta (not infinite), so resolution grows only logarithmically as loss falls (Pendry 2000 with later corrections).
- topic: PHYS.optics.metamaterials-and-inverse-design
- status: partial
- detail: Recalled from memory; the exact constant depends on slab thickness and on whether one keeps the asymptotic regime. Missing: a general bound across all passive structures on near-field resolution (extremely small features need extremely low loss).
- type: loss-limited resolution
- used: used to argue that plasmonic superlenses stay near-field and thin
- mark: own
- source: prior

## Link hints
- Weak duality certificate with V-022: a proved floor on the objective is what a "performance floor" capability needs, but only for the nominal design, not over fabrication error.
- Open extension to constraints with V-175: guaranteed fabricable inverse design needs a bound that keeps minimum feature size.
- Open robustness to lithography variation with V-139: photonic chips that work despite variation.
- Open robustness to lithography variation with V-170: same capability, process-variation form.
- Local conservation bounds with V-176: bounds for large-aperture metalenses, where full-wave design is too costly.
- Open Pareto frontier of a metalens with V-340: the aperture-bandwidth-efficiency trade-off behind achromatic flat lenses.
- Minimum size of an optical computer with V-174: size lower bound for a function belongs in a whole-system accounting.
- Minimum size of an optical computer with V-173: connects to bounds on optical neural network components.
- Open band gap bound with V-342: whether wafer-scale 3D crystals with complete gap can exist at low index contrast.
- Open band gap bound with V-037: self-assembled crystals, which usually have low contrast.
- Weak duality certificate with V-177: a lens-design analog (certificate that no better design exists) uses the same bounding idea.
- Homogenisation error estimate with V-021: design rule so finite samples follow the unit cell.
- Composite bounds attained with V-356: certified stiffness retention of lattices.
- Composite bounds attained with V-087: lattice design with proved stiffness and buckling margins.
- Extinction sum rule and absorber limit with V-341: loss limits bound what plasmonic devices can do at given loss.
- Cloak error estimate with V-183: dispersion-robust designs need a causality bandwidth limit.

## Impressions
The most transferable idea is the computable-bound pattern: write the design problem as a quadratic problem in the field, relax, get a certificate. It moves between photonics, acoustics and elasticity (S2 does an elastic plate) and between figures of merit (extinction, size of a function, mode conversion). The matching missing piece is a version that carries a fabrication rule; that is both the main open problem in the pages read and the value-list item (V-175). The classical bounds (sum rules, Rozanov, composite attainability) are under-used by photonic designers and are inexpensive to check by machine. I read only introductions and conclusions of S2, S3 and S4; the derivations in S4 and S2 were not checked.

## Not covered
Nonlinear and topological photonic design results (in S3, skimmed only), time-varying and non-reciprocal metamaterials, acoustic and mechanical metamaterial theory (held elsewhere), machine-learning surrogate models for inverse design (no theorem), and the minimax-theorem paper on compact quadratic programs and wave scattering (found by search summary only: arXiv 2105.02154).
