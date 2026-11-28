# PHYS.condensed: Condensed matter and statistical physics (result pass)

## Before reading
Condensed matter theory produces mathematical results of these kinds. (1) Exact or rigorous results about models of materials: ground-state theorems (Lieb, Nagaoka, Tasaki), no-go theorems (Mermin-Wagner, Lieb-Schultz-Mattis), and rigorous derivations of effective theories from microscopic ones (Ginzburg-Landau from the BCS model of superconductors). (2) Classification theorems: which gapped phases exist, with what invariants (ten-fold way, symmetry-protected phases in one dimension, quantisation of Hall conductance). (3) Complexity and algorithm results: which models are easy or hard to simulate or optimise (sign problem, planar versus non-planar Ising, spin-glass optimisation, quantum Gibbs sampling). (4) Designed-system results: quantum codes with finite-temperature memory, models built to have a chosen ground state. (5) Analysis of continuum models: micromagnetic energies, skyrmion existence, drift-diffusion equations for semiconductors. Existing leaves already cover: area law in one dimension, Lieb-Robinson bound, undecidable gap and Knabe criterion, Pirogov-Sinai theory, critical temperature of the two-dimensional Ising model, percolation leaves, Glauber dynamics speed (hard-core), Fibonacci anyon universality, homotopy classification of defects, the Hubbard ground state question (RP-240) and the sign problem cure class (D-D5). I do not repeat those.

## Sources
S1 to S8 are web-search summaries only (page reads were blocked then). After page access opened I read the abstract pages S9 to S12 and corrected four leaves; no page was read in full. Statements marked "from memory" were not checked.
- S1 | search: rigorous BCS theory | read in full: no | critical temperature criterion, weak coupling, Ginzburg-Landau derivation, review (Hainzl and Seiringer 2015) | new leaves: 2
- S2 | search: Hall conductance quantisation | read in full: no | Hastings-Michalakis, Bachmann et al., invertible phases (Kapustin-Sopenko) | new leaves: 2
- S3 | search: sign problem complexity | read in full: no | stoquastic Hamiltonians, curing the sign problem is NP-complete in simple classes (Marvian, Lidar, Hen) | new leaves: 1
- S4 | search: quantum Gibbs sampling at high temperature | read in full: no | Rouzé, França, Alhambra; Bakshi et al.; Ramkumar et al.; Chen, Kastoryano, Brandão, Gilyén | new leaves: 2
- S5 | search: Parisi formula | read in full: no | Talagrand 2006, Panchenko, ultrametricity | new leaves: 1
- S6 | search: ten-fold way and K-theory | read in full: no | Kitaev periodic table, Thiang, disordered classification, Graf-Porta | new leaves: 1
- S7 | search: bounds on superconducting critical temperature | read in full: no | rigorous Eliashberg bounds (Kiessling and collaborators), explicit bounds, violation of old heuristic | new leaves: 1
- S8 | search: chiral skyrmion existence | read in full: no | Muratov and collaborators on minimisers, 2025 threshold preprint | new leaves: 1
- S9 | https://arxiv.org/abs/2409.00532 (Kiessling, Altshuler, Yuzbashyan) | read in full: abstract only | rigorous Eliashberg Tc bounds | new leaves: 0 (corrects a leaf)
- S10 | https://arxiv.org/abs/1306.1258 (Hastings and Michalakis) | read in full: abstract only | Hall conductance quantisation | new leaves: 0 (corrects a leaf)
- S11 | https://arxiv.org/abs/1802.03408 (Marvian, Lidar, Hen) | read in full: abstract only | complexity of curing the sign problem | new leaves: 0 (corrects a leaf)
- S12 | https://arxiv.org/abs/2411.04885 (Rouzé, França, Alhambra) | read in full: abstract only | rapid mixing of high-temperature quantum Gibbs samplers | new leaves: 0 (corrects a leaf)

## Result leaves
### R: BCS gap equation criterion: for a pair interaction the nonlinear BCS gap equation has a nonzero solution exactly when a certain linear operator, depending on temperature, has a negative eigenvalue; this defines a critical temperature, which for weak attractive coupling is nonzero and exponentially small in the coupling.
- topic: PHYS.condensed.superconductivity
- status: proven
- detail: Hainzl, Hamza, Seiringer, Solovej (2007-08); Frank, Hainzl, Naboko, Seiringer (2007) for necessary and sufficient conditions on the potential for a superfluid phase at every weak coupling. Review: Hainzl and Seiringer (2015).
- type: criterion that turns a hard nonlinear question into an eigenvalue test
- used: not used outside the field
- mark: in source
- source: S1

### R: Ginzburg-Landau theory is derived from the microscopic BCS model: near the critical temperature, with weak external fields varying on a large scale, the BCS free energy reduces to the Ginzburg-Landau functional with explicit coefficients.
- topic: PHYS.condensed.superconductivity
- status: proven
- detail: Frank, Hainzl, Seiringer, Solovej (J. Amer. Math. Soc. 2012). Only near the critical temperature; low temperature and strong coupling are not covered.
- type: rigorous effective-theory derivation
- used: justifies Ginzburg-Landau models used in magnet design
- mark: in source
- source: S1

### R: Upper bounds on the superconducting critical temperature: in Eliashberg theory (electrons coupled to bosons) a critical temperature exists at large coupling and rigorous upper and lower bounds with the known large-coupling scaling are proven; explicit bounds such as Tc below 0.18 times the square root of coupling times mean squared phonon frequency are stated, and a long-used heuristic limit is violated by a hydride at 190 kelvin.
- topic: PHYS.condensed.superconductivity
- status: partial
- detail: Kiessling, Altshuler, Yuzbashyan (2024, arXiv 2409.00532, abstract read): the stability boundary is given by a variational principle, coupling equals one over the largest eigenvalue of a compact self-adjoint operator; for large coupling a critical temperature exists, a sequence of lower bounds converges to it, and an upper bound matches the known asymptotic form; bounds are not optimal; explicit bounds from a 2024 preprint rest on modelling choices. A sharp provable limit on Tc for phonon pairing in terms of material parameters is open.
- type: universal bound
- used: screening of candidate hydrides
- mark: in source
- source: S9

### R: Critical-state (Bean) model of hard superconductors: the magnetisation of a superconductor with a current density capped at the critical value is the solution of a variational inequality, which is well posed with a unique solution and computable by methods with convergence proofs; a guarantee of the peak temperature reached in a quench (sudden loss of superconductivity) in a wound coil is not known.
- topic: PHYS.condensed.superconductivity
- status: partial
- detail: Prigozhin (1996) and Barrett and Prigozhin for the critical-state problem (from memory). Quench: coupled nonlinear heat and current-sharing equations; no a priori bound known to me. Statement of the open part is my own.
- type: well-posedness with open safety bound
- used: magnet and cable simulation
- mark: own
- source: prior

### R: Stoner-Wohlfarth and Néel-Brown laws: a single-domain magnetic particle switches at a field given exactly by an astroid curve of field angle; at nonzero temperature the retention time grows as the exponential of barrier energy over thermal energy times an attempt time, with a computable prefactor (Kramers theory).
- topic: PHYS.condensed.magnetism-and-spintronics
- status: proven
- detail: Stoner and Wohlfarth (1948); Néel (1949), Brown (1963). An open design question (my own formulation): is there a proved lower bound on the write current needed for a bit of given retention barrier under spin-torque switching, and a bit design achieving it?
- type: closed-form switching law plus open trade-off bound
- used: memory bit design (STT-MRAM)
- mark: own
- source: prior

### R: Micromagnetics as a limit: the Brown micromagnetic energy of thin films and wires converges (Gamma-convergence) to reduced energies with wall and vortex structures; Néel and Bloch walls and their profiles are explicitly known in the reduced models.
- topic: PHYS.condensed.magnetism-and-spintronics
- status: proven
- detail: Gioia and James (1997), DeSimone, Kohn, Müller, Otto (2006) for thin films; precise dimensions and regimes from memory. Domain patterns for arbitrary shaped elements are not classified.
- type: reduced model with convergence
- used: simulation of magnetic memory elements
- mark: own
- source: prior

### R: Existence of chiral skyrmions: in the thin-film model with Dzyaloshinskii-Moriya interaction, energy minimisers of each given positive degree (skyrmion number) exist on bounded domains and, for degree one, on the whole plane; in the Bogomol'nyi regime the minimal energy for every degree and non-existence of minimisers for most degrees are determined (2025 preprint).
- topic: PHYS.condensed.magnetism-and-spintronics
- status: partial
- detail: Muratov and collaborators (2020-24); 2025 preprint on thresholds, not yet peer reviewed. Missing: a rigorous lower bound on the energy barrier that protects a skyrmion from collapse, and with it a lifetime estimate at nonzero temperature.
- type: existence of topologically protected objects with open stability bound
- used: not used outside the field
- mark: in source
- source: S8

### R: Rigorous ferromagnets by design: for a class of Hubbard models on lattices with a flat lowest band (Mielke, Tasaki) the ground state is provably ferromagnetic; for infinite repulsion with one hole on certain lattices the ground state is ferromagnetic (Nagaoka, Thouless).
- topic: PHYS.condensed.magnetism-and-spintronics
- status: proven
- detail: Nagaoka (1966), Thouless (1965), Mielke (1991), Tasaki (1992). Stability for finite repulsion and finite density of holes is open or partial.
- type: constructed model with proved ground state
- used: guides search for itinerant magnets
- mark: own
- source: prior

### R: Drift-diffusion equations for semiconductors are well posed (global existence, bounds, uniqueness for small bias), the Scharfetter-Gummel discretisation preserves positivity and thermodynamic structure, and large bias can have several solutions (latch-up).
- topic: PHYS.condensed.semiconductor-physics
- status: partial
- detail: Mock, Gajewski and Gröger for existence and stability; Farrell, Patriarca and others for discretisation (attributions from memory). A criterion that tells when the steady state is unique for given doping is missing.
- type: existence and structure-preserving numerics
- used: device simulation software
- mark: own
- source: prior

### R: Anderson localisation: in one dimension every eigenstate is localised for any random disorder; in higher dimensions localisation is proven at strong disorder and at band edges, while the existence of extended states in three dimensions at weak disorder (the mobility edge) is not proven for lattices, only on tree-like graphs.
- topic: PHYS.condensed.semiconductor-physics
- status: partial
- detail: Gold'sheid, Molchanov, Pastur (1977); Fröhlich and Spencer (1983) and Aizenman and Molchanov (1993) for strong disorder; Klein (1998) for extended states on a Bethe lattice. Open: three-dimensional weak disorder.
- type: dichotomy with unproved half
- used: conductivity of disordered semiconductors
- mark: own
- source: prior

### R: Quantisation of Hall conductance: for a gapped interacting electron system on a two-dimensional lattice the Hall conductance is an integer multiple of e squared over h, up to exponentially small corrections; the same method proves anyonic excitations in states with fractional conductance.
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- status: proven
- detail: Hastings and Michalakis (2015, arXiv 1306.1258, abstract read): unique ground state on a torus with conserved local charge, quasi-adiabatic flux insertion, no averaging assumption; the fractional case needs an extra topological-order assumption on the degenerate ground space; short proof by Bachmann, Bols, De Roeck, Fraas (2018) assuming gap under flux threading; extension to any invertible gapped phase is suggested by Kapustin and Sopenko (2020) and not complete.
- type: integrality theorem
- used: resistance standards
- mark: in source
- source: S10

### R: Ten-fold way: gapped phases of non-interacting fermions in the ten symmetry classes are classified by K-theory groups with period-eight dependence on dimension; bulk-edge correspondence is proven in several classes (for example two-dimensional time-reversal class by Graf and Porta) but not in all ten, and not with disorder in general.
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- status: partial
- detail: Kitaev (2009); Ryu, Schnyder, Furusaki, Ludwig (2010); Thiang (2016); classification with disorder in 2019 paper. Gap: complete rigorous bulk-boundary proof for all classes.
- type: classification by invariants
- used: search for topological materials
- mark: in source
- source: S6

### R: Classification of gapped phases of one-dimensional quantum spin chains with symmetry: with a symmetry group G the phases without symmetry breaking are classified by the second cohomology group of G with values in the circle group; proved with an index for chains of finite spin.
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- status: proven
- detail: Pollmann, Turner, Berg, Oshikawa and Chen, Gu, Wen (2011) as physics results; rigorous index by Ogata (2020-21) for on-site symmetry and time reversal. In two dimensions the classification is conjectural (Kitaev's proposal that invertible phases form a spectrum) and no rigorous classification exists.
- type: classification of phases
- used: not used outside the field
- mark: own
- source: prior

### R: Lieb-Schultz-Mattis theorem: a translation-invariant chain of half-odd-integer spin per unit cell with local interactions and a continuous or time-reversal symmetry cannot have a unique gapped ground state; extended to higher dimensions with a filling condition (Hastings 2004, Oshikawa 2000).
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- status: proven
- detail: Lieb, Schultz, Mattis (1961); Affleck and Lieb (1986); Hastings (2004) for the general proof; two-dimensional rigorous version for lattice with filling condition. Used to rule out simple gapped candidates for spin liquids.
- type: no-go from symmetry and filling
- used: constrains models of spin liquids
- mark: own
- source: prior

### R: Haldane gap: the spin-one Heisenberg chain has a gap; proved for the AKLT chain (Affleck, Kennedy, Lieb, Tasaki 1987) which has an exact ground state, but not for the Heisenberg chain itself.
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- status: partial
- detail: Numerics strongly support the gap. A rigorous proof for the Heisenberg point is open; computer-assisted finite-size methods (see Knabe-type criteria) have not closed it.
- type: gap statement with computer-assisted route
- used: not used outside the field
- mark: own
- source: prior

### R: Complexity of the sign problem: finding a basis change that removes the sign problem is NP-complete even for simple classes of transformations; the stoquastic local Hamiltonian problem is complete for a class (StoqMA) between classical randomised and quantum verification; stoquasticity is not necessary for avoiding the sign problem.
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- status: proven
- detail: Marvian, Lidar, Hen (2019, abstract read: NP-complete when the basis change is a single-qubit Clifford element or a single-qubit orthogonal matrix); Bravyi, Divincenzo, Oliveira, Terhal (2008) for StoqMA. The fermionic Hubbard model at finite doping is not known to be stoquastic in any basis; no hardness proof for it either.
- type: hardness boundary
- used: decides which Monte Carlo methods are worth trying
- mark: in source
- source: S11

### R: Quantum Gibbs sampling at high temperature: above a constant temperature the Gibbs state of a local Hamiltonian on a lattice is separable (unentangled mixture) and a local dissipative evolution reaches it in time logarithmic in system size, giving efficient preparation; for fermions with bounded interaction degree the Gibbs state is a mixture of Gaussian states, which gives classical sampling.
- topic: PHYS.condensed.statistical-mechanics-and-phase-transiti
- status: proven
- detail: Rouzé, França, Alhambra (arXiv 2411.04885, abstract read; published Phys. Rev. Lett. 2026): the dissipative evolution reaches the Gibbs state in time logarithmic in system size for any Hamiltonian obeying a Lieb-Robinson bound, including long-range, and improves partition-function estimation at high temperature; Bakshi et al. (2024, author list from memory); Hahn et al. (2025) for local circuits; Ramkumar et al. (2025) for fermionic Gaussian mixtures. Low-temperature rapid mixing is open and is expected to fail for topologically ordered phases.
- type: threshold temperature for efficient simulation
- used: quantum simulation algorithms
- mark: in source
- source: S12

### R: Parisi formula: the free energy per spin of the Sherrington-Kirkpatrick spin glass equals the variational Parisi formula; ultrametric structure of overlaps is proven; there are polynomial-time algorithms reaching the optimum of the model's energy, up to a small error, assuming the model has full replica symmetry breaking, and optimisation beyond a threshold is blocked by the overlap gap property for stable algorithms.
- topic: PHYS.condensed.statistical-mechanics-and-phase-transiti
- status: partial
- detail: Talagrand (2006), Panchenko (2013-14); Montanari (2019) for the algorithm; Gamarnik and collaborators for overlap gap barriers (those two from memory). Whether any polynomial algorithm beats the overlap-gap threshold for sparse or mixed models remains open.
- type: exact free energy with algorithmic limit
- used: models of optimisation and machine learning
- mark: in source
- source: S5

### R: Tractability boundary of Ising models: the partition function of the Ising model on a planar graph is computable in polynomial time (Kasteleyn, Fisher, via Pfaffians), whereas finding the ground state of a spin glass on a three-dimensional grid is NP-hard (Barahona 1982) and the partition function on general graphs is hard to compute exactly.
- topic: PHYS.condensed.statistical-mechanics-and-phase-transiti
- status: proven
- detail: Kasteleyn (1961), Fisher (1966), Barahona (1982). Random-field and ferromagnetic cases can be easier (ferromagnetic Ising partition function has a polynomial approximation scheme by Jerrum and Sinclair 1993).
- type: tractability boundary
- used: limits of analogue and quantum annealing machines
- mark: own
- source: prior

### R: Zero-free regions give algorithms: if the partition function of a spin system, as a polynomial in a field or temperature parameter, has no zeros in a complex region around the real interval of interest, then it can be approximated in polynomial time; the Lee-Yang circle theorem puts all zeros of the ferromagnetic Ising partition function on the unit circle.
- topic: PHYS.condensed.statistical-mechanics-and-phase-transiti
- status: proven
- detail: Lee and Yang (1952); Barvinok (2016); Patel and Regts (2017); Liu, Sinclair, Srivastava (2019). Open: zero-free regions that match the sampling threshold for more models.
- type: analytic property gives algorithm
- used: approximate counting algorithms
- mark: own
- source: prior

### R: Mermin-Wagner and Kosterlitz-Thouless: for short-range two-dimensional models a continuous symmetry cannot be spontaneously broken at nonzero temperature, yet the plane rotator model has a transition with power-law correlations at low temperature; in three dimensions the classical Heisenberg model has long-range order at low temperature (infrared bounds), proved by Fröhlich, Simon, Spencer; for the quantum spin-one-half Heisenberg antiferromagnet in three dimensions order is not proved.
- topic: PHYS.condensed.statistical-mechanics-and-phase-transiti
- status: partial
- detail: Mermin and Wagner (1966); Fröhlich and Spencer (1981) for the Kosterlitz-Thouless transition; Fröhlich, Simon, Spencer (1976); Dyson, Lieb, Simon (1978) for quantum models of higher spin (from memory).
- type: dimension-dependent symmetry breaking
- used: not used outside the field
- mark: own
- source: prior

### R: Self-correcting quantum memory: for a commuting-Pauli stabiliser code with local checks in D dimensions the distance is at most of order L to the D minus 1 power (Bravyi and Terhal 2009), and the two-dimensional and three-dimensional toric codes have no finite-temperature memory; the four-dimensional toric code does; whether any three-dimensional local code is self-correcting is open (Haah's code has energy barrier only logarithmic in size).
- topic: PHYS.condensed.statistical-mechanics-and-phase-transiti
- status: open
- detail: Bravyi and Terhal (2009); Alicki, Horodecki and others for four dimensions; Haah (2011) for the cubic code. The question is a precise statement about local codes that could be settled by construction or proof.
- type: bound with an open construction
- used: not used outside the field
- mark: own
- source: prior

### R: Surface code threshold: with independent errors on each qubit, minimum-weight matching decoding of the surface code corrects errors up to a threshold error rate, which equals the critical point of a random-bond Ising model (about 10.3 percent for independent bit-flips with perfect measurement); the proved lower bound on the threshold is far below this numerical value.
- topic: PHYS.condensed.statistical-mechanics-and-phase-transiti
- status: partial
- detail: Dennis, Kitaev, Landahl, Preskill (2002); proof of a positive threshold by counting arguments. Rigorous threshold close to the Nishimori-line value is open.
- type: threshold below which random defects are tolerated
- used: planned fault-tolerant quantum computers
- mark: own
- source: prior

### R: No low-energy trivial states: there are local Hamiltonians whose low-energy states cannot all be prepared by constant-depth circuits (NLTS theorem), which answers part of the quantum PCP conjecture's easier counterpart; the full quantum PCP conjecture is open.
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- status: partial
- detail: Anshu, Breuckmann, Nirkhe (2022), using good quantum low-density parity-check codes (see existing leaf RP-194).
- type: robust-entanglement theorem
- used: not used outside the field
- mark: own
- source: prior

### R: Certifying a topological phase in a finite wire: a protocol, from conductance data at nonzero temperature, that proves a finite superconductor-semiconductor wire is in the topological phase (not a look-alike with trivial states) with a stated false-positive bound does not exist; the Kitaev-chain model has an index (Pfaffian sign, a Z2 invariant) that is stable against gap-preserving disorder in the ideal model.
- topic: PHYS.condensed.topological-and-strongly-correlated-matt
- status: open
- detail: Kitaev (2001) for the chain and its invariant; the test question is my own formulation from the value list (V-324, V-347). The mathematical task: bound, over all disordered models consistent with the measured data, the chance of a false positive.
- type: certification of a topological invariant from partial data
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- BCS criterion and Ginzburg-Landau derivation with V-326: predicting superconducting temperature from structure.
- Tc upper bounds with V-326: provable ceiling for a compound's transition temperature.
- Critical-state model and quench open part with V-328: large high-temperature superconducting magnet guaranteed safe in a quench.
- Critical-state model with V-308 and V-311: superconducting cables and machines designed as a system.
- Skyrmion existence with V-329: racetrack memory with moving magnetic textures.
- Stoner-Wohlfarth and Néel-Brown with V-330: magnetic memory replacing cache.
- Sign problem hardness with V-325: exact simulation of doped Hubbard model.
- Quantum Gibbs sampling with V-350: chemistry calculation on a quantum computer (state preparation at temperature).
- Parisi formula and overlap gap with V-333: guaranteed sampling and optimisation on spin glasses.
- Tractability of Ising models with V-333: where classical or analogue hardware can have a guarantee.
- Anderson localisation with V-332: doping and disorder in wide-gap semiconductors.
- Drift-diffusion theory with V-139 and V-337: device design with controlled variation (loosely).
- Topological qubit certification leaf with V-324 and V-347: test that a quantum device is topological.
- Hall quantisation with V-346: certificate of what an analogue quantum simulator computes (loosely).
- Surface code threshold and self-correcting memory with V-354 and V-348: control with bounded crosstalk and errors not tuned device by device.
- Zero-free regions with V-346: certification by approximate counting (loosely).

## Impressions
Most transferable are the types: "analytic property gives algorithm" (zero-free regions), "tractability boundary" (planar versus non-planar, sign-curing hardness) and "threshold temperature below which random errors are tolerated" (surface code, random-bond Ising). The rigorous results on high-temperature quantum Gibbs states are recent and sharp and may reach quantum simulation of materials. Open and precisely stated targets: skyrmion energy barrier, finite-temperature quantum memory in three dimensions, a certified topological-phase test, and a proved Tc ceiling.

## Not covered
No leaf was checked against a full text (four abstracts only). Not searched: semiconductor physics beyond one memory-based leaf (no search was made on it), spintronics devices (spin transport theory), strongly correlated simulation methods such as tensor networks beyond the one-dimensional area law (MSC-82 and QMS-02 are not visited), fractional quantum Hall state rigorous results (Laughlin state proofs), and Eliashberg theory beyond bounds. Eight searches made.
