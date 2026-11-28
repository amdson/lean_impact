# CHEM.materials.electronic-and-semiconductor-materials: Electronic and semiconductor materials (result pass)

## Before reading
The mathematics of electronic materials that is stated precisely enough to check falls in five groups. (1) Optimal transport properties: variational problems that say which electronic structure would give the best thermoelectric figure of merit or power factor, with and without a cap on how large the transport can be. (2) Device limits: the unipolar limit of a power switch (Baliga), the ideal diode and the recombination statistics of defects (Shockley-Read-Hall). (3) Defect thermodynamics and doping: formation energies that depend linearly on the electron chemical potential, charge neutrality fixing that potential, doping asymmetry in wide-gap materials, compensation, and the ways that growth under a controlled Fermi level can beat equilibrium. (4) Dopant ionisation energies (the hydrogen-like model and where it fails). (5) Designed redundancy for defective components: exact trade-offs between spare components and wiring for circuits whose parts fail. The parent note CHEM.materials.result.md holds the Kohn-Sham gap discontinuity, the Shockley-Queisser limit and Migdal-Eliashberg theory; the physics notes hold Anderson localisation (RP-638), flat-band ferromagnets (RP-636) and photonic band gaps, and the 2D-materials value pass holds the 2D transistor capabilities. None of these is repeated. Method note: four pages were read for this unit (see Sources); several classical statements are from memory and marked so.

## Sources
- S1 | https://arxiv.org/pdf/2209.04666 (Maassen, "The Limits of Thermoelectric Performance with a Bounded Transport Distribution", 2022) | read in full: mostly. Read: abstract, introduction, theoretical approach (transport integrals, the discretised variational problem), the first results paragraph, the discussion and the whole conclusion. Skipped: the derivation of the boxcar edges in the middle of the results | optimal transport distributions and limits on ZT | new leaves: 3
- S2 | https://arxiv.org/pdf/2105.07117 (Chae, Mengle, Bushick, Lee, Sanders, Deng, Mi, Poudeu, Paik, Heron, Kioupakis, "Perspective: Towards the predictive discovery of ambipolarly dopable ultra-wide-band-gap semiconductors: the case of rutile GeO2", 2021) | read in full: partly. Read: abstract, introduction through the table of figures of merit, the whole section "Perspectives on doping", the conclusion's first paragraph. Skipped: the sections on growth, thermal conductivity and transport of GeO2 | doping asymmetry, compensation, defect engineering | new leaves: 6
- S3 | https://www.osti.gov/pages/servlets/purl/2578865 (Woo, Bian, Noshin, Perez Martinez, Malakoutian, Shankar, Chowdhury, "From wide to ultrawide-bandgap semiconductors for high power and high frequency electronic devices", J. Phys. Mater. 2024, open access) | read in full: partly. Read: abstract, the part of section 5 on AlN doping (self-compensation, the compensation knee), the whole section 6 (conclusion and research directions). Skipped: the device sections for GaN, diamond and gallium oxide and the reference list | what experts say remains unsolved in doping and breakdown | new leaves: 2
- S4 | https://arxiv.org/pdf/1610.02578 (Tang, Wang, Polyanskiy, Wornell, "Defect tolerance: fundamental limits and examples", IEEE Transactions on Information Theory 2017) | read in full: partly. Read: abstract, contents, introduction, section II-B (preview of the main results, theorems 3 and 4), section III opening (complete and repetition designs), the discussion VI-A, VI-B, and the list of open problems. Skipped: proofs in sections IV and V and the appendix | exact trade-off of redundancy against wiring for circuits with defective cells | new leaves: 3
- S5 | search summary only: a web search on doping asymmetry and native defects in ultrawide-gap semiconductors (summaries of an arXiv review of gallium oxide p-type conductivity, a contact-resistance review, a 2023 arXiv paper on native-defect association) | read in full: no (search summary) | background; nothing used beyond a pointer to S2 and S3 | new leaves: 0

Overturned by pages: (a) I believed the Mahan-Sofo result (a delta-function transport distribution is optimal for the thermoelectric figure of merit) was the working design target. S1 says real materials have bounded transport distributions, that for a bounded one the optimum is a boxcar for the figure of merit and a step (Heaviside function) for the power factor, and that the maximum figure of merit has no upper limit but grows without bound as one dimensionless group (lattice thermal conductivity over the product of the maximum transport and Boltzmann constant squared and temperature) goes to zero; the delta function and the boxcar give nearly equal figures of merit once their prefactors are matched. (b) I assumed that p-type doping in wide-gap nitrides and oxides fails because compensation is thermodynamically unavoidable. S2 says growth with the Fermi level held away from the band edge (a Schottky junction at the growth front, or illumination) changes the formation energies so that hole concentrations of about 4.5 times 10 to the 17 per cubic centimetre were reached in Al0.9Ga0.1N, and ultraviolet illumination raised free electron density by an order of magnitude and mobility by a factor of 3 in Si-doped AlGaN; compensation is a feature of growth under equilibrium neutrality, not of the material alone. (c) S3 states that the identity of the compensating defects behind the "compensation knee" in AlN is not conclusively determined, which I had assumed was settled.

## Result leaves
### R: Mahan-Sofo optimum: if electrical and heat transport are described by the Boltzmann equation in the relaxation time approximation, the thermoelectric figure of merit ZT = S squared sigma T over (kappa_e + kappa_l) is maximised, for a given integral of the transport distribution, by a transport distribution that is a delta function at energy x0 = 2.40 (in units of Boltzmann constant times temperature, measured from the chemical potential). Then the electronic thermal conductivity vanishes and ZT depends only on the delta function strength and the lattice thermal conductivity. The delta function is not physical (it needs a diverging transport at one energy).
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: Mahan and Sofo 1996 (statement in S1 introduction); Fan and co-workers found that for a transport distribution with fixed integral the delta function gives the highest ZT and that for a bounded one a finite boxcar does better; Zhou and co-workers showed that a vanishing bandwidth gives zero ZT because the transport distribution itself shrinks with the bandwidth. Missing: the same optimisation under mixed phonon and electron constraints, beyond the relaxation time approximation.
- type: variational optimum
- used: used as a design target (narrow bands, resonant levels)
- mark: in source
- source: S1

### R: Optimal bounded transport distribution: if the transport distribution (the energy-resolved quantity sum of velocity squared times scattering time over states, equal to (2 over h) times mode count times backscattering mean free path) is capped at a value Sigma_max, the distribution that maximises ZT is a boxcar function (equal to the cap on a finite energy interval, zero elsewhere) and the one that maximises power factor is a Heaviside step (the cap above an edge energy, zero below). The power factor then has a maximum fixed by Sigma_max; the maximum ZT increases without limit as the dimensionless group kappa_l over (Sigma_max times Boltzmann constant squared times temperature) tends to zero; the edges of the boxcar depend on that group; and a boxcar is the same shape as the optimal transmission function for quantum thermoelectrics.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: Maassen 2022 (S1, abstract, sections II and III, conclusion), derived by Lagrange multipliers for the discretised problem in the limit of fine energy spacing; valid for a uniform material, near equilibrium, in the relaxation time approximation, with constant lattice thermal conductivity. For tin selenide (ZT of about 2.8) S1 estimates the cap Sigma_max of order 2 times 10 to the 44 per joule per metre per second. Missing: whether any real band structure and scattering profile approaches the boxcar; the paper calls this the larger part of the challenge.
- type: exact bound with explicit optimiser
- used: used to set targets in band engineering
- mark: in source
- source: S1

### R: Open: the inverse problem from the optimal transport distribution to a material: given the boxcar or step target with its edge energies, which band dispersion, dimensionality and scattering profile produce a transport distribution equal to it (or within a stated distance), and are there materials that do? S1 says this is the part of the challenge still open, and that its bounds apply only to uniform materials in the relaxation time approximation near equilibrium.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: open
- detail: S1 conclusion. Missing: a map from band structure (mode count as a function of energy) and mean free path to the transport distribution that shows which shapes are reachable under physical constraints (positivity, sum rules on the density of states), and analogous bounds outside the relaxation time approximation (energy filtering, non-equilibrium, nonuniform materials).
- type: inverse design problem for a stated target
- used: not used
- mark: in source
- source: S1

### R: Unipolar limit of a power switch (Baliga): for an ideal one-dimensional parallel-plane abrupt junction in which breakdown occurs at a critical field E_c, the lowest on-resistance per unit area of a unipolar device with breakdown voltage V_B is 4 V_B squared over (epsilon mu E_c cubed), where epsilon is the permittivity and mu the carrier mobility, so the figure of merit epsilon mu E_c cubed over 4 (Baliga's figure of merit) orders materials for power devices and depends on the cube of the breakdown field.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: Baliga 1982 (from memory); S2 gives the figure of merit and its cubic dependence on the breakdown field as the reason for the interest in gaps above 3.4 eV, and tabulates it for silicon, silicon carbide, gallium nitride, gallium oxide and aluminium nitride (S2 table I; breakdown fields there come from an empirical relation between breakdown field and band gap, not a calculation). Missing: a proved limit that includes bipolar and super-junction structures, and a calculation of the critical field itself.
- type: device limit from a model
- used: yes, as the standard benchmark for power semiconductors
- mark: in source
- source: S2

### R: Open: a first-principles upper bound for the breakdown field of a semiconductor. The unipolar limit above depends on E_c cubed, but E_c is taken from an empirical relation with the band gap (S2), and S3 says reliable observation and generation of avalanche breakdown in ultrawide-gap materials remain elusive and the physics governing avalanche there still needs developing.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: open
- detail: S3 section 6 and S2. Missing: a calculable criterion (impact ionisation rate from band structure, with phonon scattering) giving E_c within a stated error, and a proof of its dependence on the gap.
- type: missing material-property bound
- used: not used
- mark: in source
- source: S2, S3

### R: The Fermi level is uniquely fixed by charge neutrality: in equilibrium the concentrations of each charged defect are c_i proportional to exp(minus (E_f,i(0) plus q_i times E_F) over k T), the free-electron and hole concentrations are monotone in E_F, and so the net charge (holes minus electrons plus the sum of q_i c_i) is a strictly decreasing function of E_F; the neutrality condition therefore has exactly one root E_F for given formation energies and temperature, which can be found by bisection. The formation energy of a defect is linear in E_F with slope equal to its charge, so defects of charge opposite to the dopant become cheaper as doping moves E_F towards a band edge, until they cancel the dopant's carriers.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: Own derivation from the standard defect thermodynamics (from memory for the form of the formation energy); S2 states the linear dependence on the Fermi level in its discussion of passivation of dopants by native defects. Missing: the extension with several coupled defects (complexes, association) and with frozen-in defects (defect concentrations fixed at the growth temperature while carriers equilibrate at room temperature), where uniqueness fails.
- type: uniqueness of the equilibrium solution
- used: used in all first-principles doping calculations
- mark: own
- source: S2

### R: Doping asymmetry in wide-gap materials follows from this thermodynamics: in nitrides and oxides such as AlGaN and beta gallium oxide compensating anion vacancies form easily under p-type conditions, which degrades doping efficiency; in diamond and boron nitride a high conduction band edge makes donor ionisation energies large; rutile GeO2 is predicted to dope n-type and p-type but with a deep acceptor level at 0.45 eV (from the low-lying valence bands) and unavoidable compensating oxygen vacancies under p-type conditions. In AlN doped with Si, the free electron density first rises, then falls at higher Si content (the "compensation knee"), and Mg-doped AlN becomes highly resistive above 2 times 10 to the 20 per cubic centimetre by self-compensation; the compensating defects behind the knee have not been identified conclusively.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: partial
- detail: S2 section "Perspectives on doping" and S3 section 5 on AlN. Missing: identification of the compensating defects of the compensation knee, and a calculation that predicts from the band structure alone whether a host can be doped n-type and p-type (a rule that would replace case-by-case first-principles studies).
- type: thermodynamic limit with open mechanism
- used: yes, to choose host materials
- mark: in source
- source: S2, S3

### R: Growth under a controlled Fermi level beats equilibrium doping: if the Fermi level is not set by neutrality but held by an external condition during growth, defect concentrations follow the same exponential in the formation energy but with E_F as a controlled variable. For p-type Al0.9Ga0.1N, growth under slightly gallium-rich conditions forms a Schottky junction at the growth front that pins the Fermi level near mid-gap, lowering the formation energy of Mg acceptors and raising that of the compensating nitrogen vacancy, giving a hole concentration of about 4.5 times 10 to the 17 per cubic centimetre; for Si-doped AlGaN, above-gap ultraviolet light during growth shifts the Fermi level away from the conduction band edge and raised free electron density tenfold and mobility threefold.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: partial
- detail: S2, section "Perspectives on doping" (experimental results from references 100 and 101 there; I did not read the originals). Missing: a statement of how much net doping can be reached by any Fermi-level protocol (next leaf), and whether the gain survives cooling, when defects can anneal.
- type: non-equilibrium design principle
- used: used in growth of Al-rich AlGaN; applicable in principle to other hosts
- mark: in source
- source: S2

### R: Open: the optimal growth Fermi-level protocol: given formation energies of a dopant and of each compensating defect as functions of the Fermi level, find E_F (possibly varying in time) that maximises the net active dopant concentration after cooling, together with a proved bound on that maximum. Since concentrations are exponentials of linear functions of E_F, the best static choice is the solution of a one-dimensional optimisation (each defect contributes exp(minus q E_F over kT)), but the dynamic case with annealing during cooling, where defects migrate and complexes form, has no bound.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: open
- detail: My formulation built on S2's Fermi-level engineering; the static optimisation is elementary, not stated on the page. Missing: a kinetic model of freezing (defect migration barriers, complex binding) with an upper bound on net doping that holds for all cooling protocols.
- type: optimisation with a missing kinetic bound
- used: not used
- mark: own
- source: S2

### R: Co-doping with hydrogen raises solubility and suppresses compensation: an amphoteric hydrogen interstitial binds to shallow dopants as a neutral complex whose formation is aided by Coulomb attraction, increasing dopant solubility, and since hydrogen diffuses fast it can be removed afterwards by annealing in a hydrogen-poor atmosphere, reactivating carriers (the route to p-type Mg-doped GaN, the basis of blue LEDs); deuteration of boron-doped diamond gives an H-B-H complex that is a shallower and more efficient donor than phosphorus at room temperature. Aluminium acceptors in rutile GeO2 are predicted to reach about 10 to the 20 per cubic centimetre this way, with the Al-H complex dissociating by annealing at about 700 C (dissociation energy 0.96 eV, calculated).
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: partial
- detail: S2 section "Perspectives on doping". The GeO2 numbers are calculations. Missing: a design rule that says which co-dopant and which complex works for a given host and dopant without trial calculations, and the activation conditions for each host.
- type: defect-engineering design rule from examples
- used: yes in GaN LEDs
- mark: in source
- source: S2

### R: Prediction before experiment of ambipolar doping in rutile GeO2: first-principles calculations of formation energies of dopants and native defects as functions of the Fermi level, with hybrid functionals, predicted an ultra-wide gap together with n-type doping (donors such as Sb on the Ge site) under O-poor and Ge-rich growth, p-type doping with a deep acceptor, high calculated phonon-limited mobilities and thermal conductivity higher than beta gallium oxide; single-crystalline films were then grown by molecular beam epitaxy. The doping itself has so far been predicted and not shown.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: partial
- detail: S2 abstract, section on doping and conclusion. Missing: experimental n-type and p-type doping of the films and a measured carrier mobility; the prediction is an example of a predictive pipeline whose last step is not yet closed.
- type: prediction awaiting confirmation
- used: used as a case study of a predictive design pipeline
- mark: in source
- source: S2

### R: Hydrogen-like donor model and its failure: in effective mass theory a shallow donor in a semiconductor with relative dielectric constant epsilon_r and electron effective mass m* has binding energy 13.6 eV times (m*/m0)/epsilon_r squared and Bohr radius scaled up by epsilon_r times (m0/m*), which is small (a few to tens of millielectronvolts) for silicon and GaAs; the model fails when the radius becomes comparable to the lattice constant (central-cell corrections dominate) or the effective mass is large, which is why donors in diamond and boron nitride and acceptors in AlN, gallium oxide and GeO2 are deep (S2 reports acceptor ionisation energies of 0.45 eV and larger and describes the large donor energy in diamond and BN as due to the high conduction band edge).
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: The formula is from memory (Kohn and Luttinger 1955); the failure for wide-gap hosts is described in S2 qualitatively. Missing: a controlled approximation for dopant ionisation energies in wide-gap hosts that is cheaper than hybrid-functional supercell calculations and has a stated error.
- type: closed-form model with a stated range of validity
- used: used as the first estimate of dopant level
- mark: own
- source: S2

### R: Shockley-Read-Hall recombination: for a single trap level at energy E_t, the net recombination rate under steady state is U = (n p minus n_i squared) divided by (tau_p (n + n_1) + tau_n (p + p_1)), where n_1 and p_1 are the electron and hole densities that would be present if the Fermi level were at the trap; for fixed carrier lifetimes it is largest, and the trap most harmful, when E_t is near mid-gap, so only levels deep in the gap are efficient recombination centres and defects whose levels lie in the bands (shallow or resonant) are harmless. This is the quantitative content of "defect tolerance".
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: Shockley and Read 1952, Hall 1952 (from memory, not on pages read; S5's search summaries mention defect tolerance only as a concept). Missing: first-principles prediction of defect levels and of the capture cross sections (non-radiative multiphonon capture), which fix tau_n and tau_p, with a stated error; levels depend on the functional to a few tenths of an electronvolt, comparable to the width of the dangerous window.
- type: exact rate law for one level
- used: yes, universal in device modelling
- mark: own
- source: prior

### R: Designed redundancy for defective components, small number of defects: model a cell with k primary elements, each of one of q types (logic functions), and m redundant elements wired to primary elements by a bipartite graph, so that after any t primary elements fail, each can be replaced by a connected redundant element of its type; the labels of the redundant elements are chosen after seeing the primary labels. For binary types (q equal to 2) and t equal to 1 or 2 the achievable region of wiring complexity epsilon (edges per primary element per defect) and redundancy rho (redundant elements per primary element per defect) is exactly {epsilon at least 1, rho at least 0, epsilon at least 2 minus rho}. The two basic designs (repetition: each primary element has t private spares, epsilon = rho = 1; complete: k primary elements share q times t spares, rho tends to 0) are the corners, simple modular redundancy is in general suboptimal, and for finite k slightly fewer edges suffice than the complete design uses.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: Tang, Wang, Polyanskiy and Wornell (S4, theorem 3 and sections III and VI-A; the proof is in section IV-D, not read). The setting is exact copies of physical objects, not coding, so the problem is a graph-colouring-type question. Missing: nothing for t equal 1 or 2 and q equal 2 in the limit of large k; finite k only partly.
- type: exact trade-off region for a designed system
- used: motivated by reconfigurable circuits and defective nanoscale parts; not used in current design flows
- mark: in source
- source: S4

### R: Designed redundancy, many defects: for q equal to 2 and the number of correctable defects t tending to infinity, the region of achievable (epsilon, rho) pairs is the closure of the pairs (1/F(P_S), E[S]/F(P_S)) over all distributions P_S on the positive integers with finite support, where F is the value of a minimax problem over a split of S spares into a binomial number of each of the two types and a (randomised) assignment rule; all regions R_t lie between R_1 and this limit. The best designs are "subset designs" with regular primary degree and redundant nodes of only two or three degrees near the mean. It is more efficient to correct more defects (the per-defect cost falls with t).
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: proven
- detail: S4 theorem 4 (q equal 2) and theorem 12 for general alphabets; numerical evaluation of the boundary is non-trivial (appendix E). Missing: the proof was not read here.
- type: asymptotic fundamental limit with matching constructions
- used: not used
- mark: in source
- source: S4

### R: Open: the exact trade-off region of redundancy against wiring for t greater than 2 with two types, for t greater than 1 with three or more types, and the smallest t for which R_t differs from the t equal 1 region; also how the costs scale with the number of types q, and stochastic (random) defects, which the paper names as future work.
- topic: CHEM.materials.electronic-and-semiconductor-materials
- status: open
- detail: S4 section VI-F ("Regions which are still to be determined include R_t for t greater than 2 and q equal 2; R_t for t greater than 1 and q at least 3"). Missing: the regions themselves, matching converses, and results for random defect models with a tolerated failure probability.
- type: precisely stated open problem
- used: not used
- mark: in source
- source: S4

## Link hints
- Optimal bounded transport distribution with V-327 and V-308: a figure-of-merit limit for energy-conversion materials, as a target the band structure can be designed to.
- Fermi-level engineering of growth and the open optimal protocol with V-332: doping rules for ultrawide-gap semiconductors predicted by computation need defect energies as functions of the Fermi level and a kinetic freeze-out bound.
- Doping asymmetry and compensation knee with V-617 and V-332: complementary logic from one 2D material needs n-type and p-type doping, where the asymmetry rule is the missing piece.
- Hydrogen-like donor model failure with V-594 and V-331: dopant-atom devices and spin qubits depend on ionisation energies and valley splitting that this model gets wrong at small scale.
- Shockley-Read-Hall defect-level rule with V-353 and V-331: sensor-grade material specification and device-to-device variability depend on which defects sit near mid-gap.
- Designed redundancy region (t equal 1, 2) with V-133 and V-615: printed or 2D circuits that work despite defect rates need a spare-and-wiring plan with a known optimum.
- Designed redundancy, asymptotic limit with V-185 and V-284: a computer built from randomly flawed switches, or a wafer-scale processor, with the number of spares and wires at the best possible trade-off.
- Open exact regions for many defects with V-287 and V-010: nanotube or self-assembled circuits whose part failures are counted in dozens rather than one or two.
- Baliga unipolar limit and the open breakdown-field bound with V-332 and V-296: power-switch materials ranked by a model limit whose critical input is not calculable.

## Impressions
The most transferable cluster is the pair of results on bounded optimisation (Mahan-Sofo and the bounded transport optimum): exact variational answers with explicit optimisers that say what shape the band structure should have, and the cost of the missing step (mapping that shape to a real material). The defect-thermodynamics group has one strong, simple structure (uniqueness of the neutral Fermi level, linear dependence of formation energy on it) and one place where design beats nature: controlling the Fermi level during growth. That is the closest analogue to a designed system in this unit, and its optimum under kinetic freezing is an open problem that looks approachable. The redundancy theorem is the clearest "clean result that has not travelled": it comes from information theory, gives exact regions, and says modular redundancy is not optimal for defective hardware, yet it is not used in nanoscale-circuit proposals I have seen (no evidence read for or against its use).

## Not covered
Solar cell limits and tandem theory (parent note); superconductors beyond Migdal-Eliashberg; topological insulators (held elsewhere); organic semiconductors and charge hopping (Marcus, Miller-Abrahams); transistor scaling limits and tunnelling; ferroelectrics and memory materials; the proofs inside S1 and S4; wide-gap device sections of S3; piezoelectrics and magnetic semiconductors.
