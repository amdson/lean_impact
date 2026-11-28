# CHEM.analytical.chemical-sensors: Chemical sensors (result pass)

## Before reading
A chemical sensor turns the presence of a molecule into a signal. The theory that belongs to the topic is of five kinds. (1) Physical limits on how precisely a concentration can be read from random molecular arrivals and binding events (the Berg-Purcell limit and its refinements), and, newly, limits stated in bits. (2) Design rules for arrays of broadly responding ("cross-reactive") receptors that must tell many substances apart with few receptors: information-theoretic optimality, partition problems, and the mathematics of sparse recovery and one-bit measurements. (3) Screening and relaxation laws of the electrical double layer that decide whether an electronic sensor can feel a charged target at all (Debye length, Debye volume, charge relaxation time). (4) Calibration and drift: what can be learned about unknown per-unit gains from the signal itself (blind calibration), and when the parameters of a nonlinear sensor model are identifiable from the input waveform. (5) Selectivity limits of a single receptor at equilibrium and what a driven (energy-consuming) receptor can beat. Constructions and impossibility statements are wanted most. Before reading I recalled: Berg-Purcell 1977; Hopfield and Ninio proofreading; Candes-Tao and Donoho sparse recovery; one-bit compressed sensing (Plan and Vershynin); blind calibration (Gribonval and co-workers; Ling and Strohmer); structural identifiability by differential algebra (Ljung and Glad); the 81-fold dynamic range of a one-site binder. The parent subfield note already holds Kruskal uniqueness for three-way data and partial least squares consistency, and the value pass holds the array-identification leaf T-P70; none of those is repeated.

## Sources
- S1 | https://arxiv.org/pdf/2204.07793 (Jamali, Loos, Buettner, Schober, Poor, Compressive sensing based recovery of molecular mixtures with cross-reactive receptor arrays, 2022) | read in full: no (read the abstract, introduction, the channel model with its six olfaction properties, the affinity matrix construction and the whole recovery problem formulation up to the mixture-alphabet version; skipped the simulation results and conclusion) | a simulated nonlinear, thresholded, noisy array model and the convex recovery problem; no recovery guarantee is proved | new leaves: 2
- S2 | https://arxiv.org/pdf/1602.02974 (Zwicker, Murugan, Brenner, Receptor arrays optimized for natural odor statistics, 2016) | read in full: no (read the abstract, the whole introduction, the model, the whole section on optimal arrays and on random sensitivity matrices including both concentration regimes; skipped the later comparison with measured receptors and the supplement) | information-optimal receptor arrays, partition problem, optimal sparsity, optimal log-normal sensitivity | new leaves: 4
- S3 | https://arxiv.org/pdf/2007.13201 (Kesler, Murmann, Soh, Going beyond the Debye length, 2020) | read in full: yes, except the reference list and the box on the Poisson-Boltzmann derivation | double-layer screening, Debye volume, polymer coatings, high-frequency and driven measurement | new leaves: 4
- S4 | https://arxiv.org/pdf/2607.21249 (Komorowski, From Berg-Purcell precision bounds to clock-limited information capacity, 23 July 2026) | read in full: no (read the abstract, the introduction, the model and the derivation of the closed form up to the start of the finite-timing section; skipped the clock-limited section, supplement and conclusion) | information capacity in bits of a two-state receptor from Fisher information | new leaves: 2
- S5 | https://arxiv.org/pdf/1707.01962 (Krishnamurthy, Hermundstad, Mora, Walczak, Balasubramanian, Disorder and the neural representation of complex odors, 2017) | read in full: no (read the abstract, the introduction and the first results section on diffuse receptor responses and sparse decoding; skipped the later stages of neural processing and the discussion) | random diffuse affinities with about K sensors compress K-sparse mixtures | new leaves: 1
- S6 | https://arxiv.org/pdf/2510.04940 (Surface acoustic wave gas sensors review, 2025) | read in full: no (read the section on fluctuation-based kinetic fingerprints, the whole machine learning section, the recommendations and the start of the conclusion; skipped materials sections) | practice and stated obstacles: selectivity, drift, lab-only validation, kinetic signatures unproven | new leaves: 2
- S7 | https://arxiv.org/abs/0909.4710 (Endres and Wingreen, Maximum likelihood and the single receptor, 2009) | read in full: no (abstract page only) | maximum likelihood beats the Berg-Purcell limit | new leaves: 1

## Result leaves
### R: Berg-Purcell limit: a sensor that estimates a concentration c from the fraction of time Y that a single two-state receptor is bound, over a long window of length T, has fractional error squared (delta c over c) squared approximately 2 / (k_off T p), where p = c/(c + K_d) is the occupancy and k_off the unbinding rate; for a perfectly absorbing sphere of radius a in a medium of diffusion constant D the error squared is about 1 / (pi D a c T)
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Berg and Purcell 1977; refined by Bialek and Setayeshgar 2005 and by Kaizu et al. 2014. The limit applies to estimators that average occupancy over time. It is a precision limit, not a statement about how many concentration levels can be told apart.
- type: precision limit on a concentration reading
- used: biochemical signalling theory; hardly used in the design of chemical sensors for gases or electrodes
- mark: in source
- source: S4

### R: Maximum likelihood on the receptor's full occupancy time series gives a smaller concentration error than the Berg-Purcell limit, because only the unbound intervals carry information about concentration; receptors that minimise bound time (by releasing or degrading bound molecules quickly) reach the best accuracy
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Endres and Wingreen 2009 derive a lower limit by maximum likelihood; the paper says this lowers the commonly cited limit. I read the abstract only and did not check the size of the gain. This overturns my belief that the Berg-Purcell bound was the final precision limit for a single receptor.
- type: improved precision bound; design rule for the receptor
- used: not used in sensor design outside theory of cell sensing
- mark: in source
- source: S7

### R: Information capacity of identical two-state receptors: for N independent identical receptors observed for time T with unbinding rate k_off, the asymptotic information capacity in bits is one half of log2(k_off T N) plus a constant plus a dynamic-range term that grows only like log2 of ln(sqrt(c_max / K_d)); so doubling the observation time or the receptor number adds half a bit, and each extra bit costs a fourfold increase
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Komorowski, July 2026 preprint, closed form from the Fisher information of the occupancy model and the asymptotic capacity formula; I did not check the supplement, and the exact constants in the dynamic-range term should be re-derived before use. Capacity is unbounded in the ideal fixed-window model and becomes finite only when timing precision of the downstream clock is limited (the clock-limited bound, which I did not read).
- type: bits-per-receptor bound
- used: not used outside signalling theory
- mark: in source
- source: S4

### R: Open: information capacity in closed form of an array of receptors with different dissociation constants K_d (staggered to cover a wide concentration range) read for a fixed time, and the optimal spacing of the K_d values for a given noise level and range
- topic: CHEM.analytical.chemical-sensors
- status: open
- detail: A single one-site binder covers only about an 81-fold concentration range between 10 percent and 90 percent occupancy; practical designs add receptors with shifted affinity to widen the range. S4 treats N identical receptors only. Missing: the optimal tiling (spacing and weights of K_d) and a capacity formula for the mixed array, including receptors that share the same ligand supply and compete.
- type: array design for dynamic range
- used: dynamic range extension is done by trial in biosensor design
- mark: own
- source: S4

### R: Information-optimal receptor arrays: for an array of N_r threshold receptors reading odours drawn from a given statistics, the information transmitted is maximal (N_r bits) exactly when each receptor is active half the time and every pair of receptors is uncorrelated; to second order the information is the sum of single-receptor entropies minus (8 / ln 2) times the sum of squared pairwise covariances
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Zwicker, Murugan and Brenner 2016. The second-order formula is an expansion; the two conditions follow exactly for the maximum. The two conditions often cannot hold together, and the cost of violating each is given by the expansion.
- type: optimal design principle (histogram equalisation in many dimensions)
- used: used to explain measured olfactory receptor statistics; not used to design artificial arrays
- mark: in source
- source: S2

### R: For rare ligands (each present in a given odour with probability well below one half), choosing which ligands each receptor responds to is a partition problem: split the ligand occurrence probabilities into N_r groups, each summing to about one half, with as few ligands as possible shared between groups; random sparse binary sensitivity matrices with a fraction of non-zero entries about ln 2 divided by the mean mixture size s are near-optimal
- topic: CHEM.analytical.chemical-sensors
- status: partial
- detail: Zwicker et al. derive the optimal sparsity and confirm it by numerical optimisation over all binary matrices for small sizes; for small s the optimal matrix is sparser than the formula because of correlations. Number partitioning is NP-hard in general, so exact optimal arrays are hard; missing: a proof of how close random sparse matrices come to the optimum, and exact or approximation algorithms with guarantees for correlated ligand statistics.
- type: array design reduced to a known hard problem with a good random construction
- used: not used in the design of artificial sensor arrays
- mark: in source
- source: S2

### R: For mixtures with a wide concentration range, receptors with log-normally distributed sensitivities transmit information about both composition and concentration when the mean sensitivity is set (closed form, their Eq. 9, from the mean and variance of total concentration and the width lambda of the log-normal) so that each receptor is active half the time; narrow distributions (small lambda) perform badly because receptors become correlated
- topic: CHEM.analytical.chemical-sensors
- status: partial
- detail: Zwicker et al. give the optimal mean sensitivity in closed form (their Eq. 9, which I read but did not re-derive here) and check it by Monte Carlo over arrays of 8 receptors and 16 ligands. Statement is for the model with binary readout; no guarantee for graded readout or for response curves with saturation.
- type: closed-form optimum within a random-matrix model
- used: not used outside olfaction theory
- mark: in source
- source: S2

### R: Open: a generalisation of Laughlin's principle (all outputs equally likely) to reading the concentrations of several ligands at once, so that a receptor array with graded readout is provably optimal for a given joint distribution of concentrations
- topic: CHEM.analytical.chemical-sensors
- status: open
- detail: Zwicker et al. state that for one ligand the optimum is that the inverse sensitivities follow the concentration distribution, but that it is not clear how this generalises to several ligands. Missing: a theorem giving the optimal sensitivity matrix, or a bound on the loss of a random one, for graded readout.
- type: optimal coding for a multi-ligand sensor
- used: no
- mark: in source
- source: S2

### R: Sparse recovery from few diffuse sensors: if a mixture has at most K non-zero components among N possible substances and the sensor affinities are drawn at random (Gaussian or Bernoulli), then of order K log(N/K) linear sensors determine the mixture exactly and a convex program (minimising the sum of absolute concentrations) recovers it, robustly to noise
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Candes, Romberg, Tao 2006; Donoho 2006; Baraniuk and co-workers on the restricted isometry property. Applied to olfaction by S5 (about K sensors for K-sparse odours, tested on 24 fly receptor types and 110 odorants). The guarantee is for linear, noise-free-or-bounded, signed and unsaturated responses with random matrices; real films are none of these.
- type: measurement-count theorem for sparse signals
- used: widely in imaging and signal processing; in chemical sensing only in simulations and in the olfaction literature
- mark: in source
- source: S5

### R: Open: a recovery guarantee for a thresholded, saturating, non-negative response with Poisson baseline noise and some inhibitory affinities (the response is y = f(Ax + n) with f a rectifier, entries of A allowed negative), stating how many receptors R are needed to recover every K-sparse non-negative mixture of Q substances, as a function of the affinity matrix's mutual coherence
- topic: CHEM.analytical.chemical-sensors
- status: open
- detail: S1 poses exactly this model, designs affinity matrices with a coherence threshold, and solves a convex relaxation in simulation, but proves no recovery condition. Related: sparse recovery from clipped signals (convex reformulation of Weiss et al. type). Missing: a theorem with an explicit measurement bound for this model.
- type: recovery guarantee for a nonlinear array model
- used: no
- mark: in source
- source: S1

### R: One-bit compressed sensing: if each receptor reports only whether its excitation exceeds a threshold, then about s log(n/s) over epsilon such binary measurements with random Gaussian affinities recover the direction of any s-sparse mixture to accuracy epsilon, by an efficient convex or greedy algorithm; the magnitude is lost unless thresholds are dithered
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Jacques, Laska, Boufounos and Baraniuk 2013; Plan and Vershynin 2013 (robust one-bit recovery by linear programming, with noise flipping a fraction of bits). Matches the binary threshold receptor of S2. Missing for sensors: the case of non-Gaussian, structured, non-negative affinity rows, and thresholds that vary from unit to unit.
- type: measurement-count theorem for binary readout
- used: signal processing and quantised sensing; not in chemical sensors
- mark: own
- source: prior

### R: Blind calibration: unknown per-sensor gains (and offsets) can be recovered from the sensors' own readings of several unknown sparse signals, by a convex or biconvex program, once the number of snapshots times the number of sensors exceeds about the sparsity-times-log factor plus the number of unknown gains; the signals themselves are recovered at the same time
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Gribonval, Chardon and Daudet 2012 (blind calibration for compressed sensing by convex optimisation); Bilen, Puy, Gribonval and Daudet 2014; Ling and Strohmer 2015 (self-calibration as a biconvex problem solved by lifting, with a proved sample complexity). Assumptions: gains multiply the measurement of each sensor; the mixing matrix is known and random. Missing for chemical sensors: calibration of nonlinear and drifting responses whose matrix itself changes per unit.
- type: self-calibration guarantee
- used: array signal processing, camera arrays; not used in chemical sensors
- mark: own
- source: prior

### R: Open: a response model of a cheap gas sensor in which unit-to-unit variation and ageing enter through a few parameters that are identifiable from a small designed set of reference exposures, and a proved bound on the concentration error for mixtures outside the calibration set
- topic: CHEM.analytical.chemical-sensors
- status: open
- detail: S6 and the review literature report that every unit is calibrated by many gas mixtures and that machine learning models are tested mostly in the laboratory on chosen analytes; no source gives a bound for new mixtures. The blind-calibration result above covers linear gains only. Missing: the structure of the nonlinearity (a physical model of film variation) and the theorem.
- type: identifiability and transfer bound
- used: no; practice is retraining per unit
- mark: in source
- source: S6

### R: Structural identifiability of a nonlinear dynamic model can be decided algorithmically by differential algebra: for a model with states, unknown parameters, known inputs and outputs, the question whether the parameters are determined by the input-output map is decided by computing characteristic sets (Ljung and Glad 1994), and for a one-state adsorption model with temperature-dependent rate constants this tells which input waveforms make the rates identifiable
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Ljung and Glad 1994; Pohjanpalo 1978 (series method); Walter and Pronzato. The tests apply to rational models and are worst-case expensive in the number of states. Missing for sensors: application to heated metal-oxide films with temperature cycling, where the model must include the Arrhenius form and several surface species; practical identifiability under noise is a separate and harder question.
- type: decision procedure for parameter identifiability
- used: systems biology, pharmacokinetics; not in gas sensing
- mark: own
- source: prior

### R: Equilibrium selectivity limit and its dynamic exception: a receptor that discriminates two ligands by binding energy alone has a discrimination factor at most exp(difference of binding free energy over kT); a driven receptor with proofreading steps can reach the product of the factors of its steps, at an energy cost per rejected wrong ligand
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Hopfield 1974 and Ninio 1975 for the single proofreading step; Murugan, Huse and Leibler 2012 for general non-equilibrium specificity. Statement is for model receptors with known rate constants. Missing: a synthetic sensor that uses a driven cycle, and a design rule for the cheapest drive that gives a stated selectivity.
- type: selectivity bound and its non-equilibrium relaxation
- used: cell biology; no sensor is built this way
- mark: own
- source: prior

### R: Screening law: in linearised Poisson-Boltzmann theory the potential of a charge in an electrolyte decays over the Debye length, which is below 1 nanometre at physiological ionic strength, whereas an antibody is 10 to 15 nanometres and a 30-base aptamer up to about 10 nanometres long, so equilibrium potential-sensing signals from binding at such distances are exponentially small
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Classical (Debye and Huckel); S3 states the mismatch and says that this simple model has "reached the limits of its utility" because it misses several effects. The linearised law holds for small potentials in dilute point-ion electrolytes; physiological electrolyte is outside its range of validity.
- type: attenuation law
- used: field-effect transistor sensor design
- mark: in source
- source: S3

### R: Open: a predictive theory, with a proved bound, of screening length and sensitivity in sensing layers that confine ions (polymer coatings such as polyethylene glycol, polyelectrolyte multilayers, concave electrode geometries), replacing the present mixture of Donnan potential theory (accurate but judged too complicated) and capacitor models (too simple)
- topic: CHEM.analytical.chemical-sensors
- status: open
- detail: S3 reports sensitivity gains of three to five times from polymer coatings and a thermodynamic theory in which the screening length grows with polymer volume fraction (an order of magnitude at fraction 0.68 compared with 0.2), but detection performance was not validated for the multilayers. The concept of Debye volume (ratio of the volume within one Debye length to the electrode area) is heuristic. Missing: a theorem or an accurate reduced model giving signal versus distance, coating fraction and salt concentration.
- type: design theory for a sensing interface
- used: designs are found by trial
- mark: in source
- source: S3

### R: Open: for frequency-driven and current-driven electronic detection beyond the Debye length, an analytical solution of the coupled Poisson-Nernst-Planck equations giving the signal from a charge or dipole at distance d from the electrode as a function of drive frequency or current, and the best drive for a stated target
- topic: CHEM.analytical.chemical-sensors
- status: open
- detail: S3 describes measured high-frequency detection (up to 50 megahertz capacitance arrays; heterodyne nanotube transistors to 30 megahertz) and a simulated electro-diffusion current that gave an order of magnitude gain, with no experiment yet; all treatment is by finite element solution. Ion relaxation sets a minimum time (the Debye time). Missing: closed-form or certified-numerical signal versus distance, and an optimal-drive theorem.
- type: non-equilibrium electrode theory
- used: simulations only
- mark: in source
- source: S3

### R: Charge relaxation at a blocking electrode: for a thin double layer on a planar blocking electrode of separation L, the double layer charges with time constant about lambda_D L / D (geometric mean of the Debye time lambda_D squared over D and the diffusion time L squared over D), so the highest drive frequency at which ions still screen follows from the Debye length, the cell size and the ion diffusion constant
- topic: CHEM.analytical.chemical-sensors
- status: proven
- detail: Bazant, Thornton and Ajdari 2004 (diffuse-charge dynamics in electrochemical systems), from the Poisson-Nernst-Planck equations in the thin-layer limit. This is the quantity behind the "Debye time" lower bound on screening adjustment in S3; I recalled the formula and did not check it against S3, which gives no number. Large voltages and finite ion size change it.
- type: relaxation time law
- used: impedance spectroscopy
- mark: own
- source: prior

### R: Open: whether adsorption-desorption fluctuations of a nanoporous sensing film (millisecond-scale noise in acoustic-wave sensor output) carry analyte-specific information that identifies a gas beyond its equilibrium response, with a bound on the number of analytes separable by the fluctuation spectrum
- topic: CHEM.analytical.chemical-sensors
- status: open
- detail: S6 proposes this as a route to selectivity (fluctuational kinetics in metal-organic frameworks, cited device results with sub-ppm detection) but gives no theory of how much information the noise spectrum carries. Missing: a fluctuation-dissipation style model of the film with identifiable rate constants and a sample-size bound for telling two analytes apart from the noise.
- type: information in fluctuations
- used: not established
- mark: in source
- source: S6

### R: Open: identifiability of a competitive-binding array: for N sensor films with different affinities for M analytes that compete for sites (response of film n is the sum over analytes of S_ni K_ni c_i divided by 1 plus the sum of K_nj c_j), whether N greater than or equal to M (or 2K for K-sparse mixtures) with generic affinities makes the map from concentrations to responses one-to-one, and how the condition number grows near saturation
- topic: CHEM.analytical.chemical-sensors
- status: open
- detail: The linear regime reduces to Kruskal-type conditions already held. The saturating competitive regime is where real sensors work and I know of no proof; this is my own formulation, unchecked, and may be false for special affinity tables.
- type: injectivity of a rational map
- used: no
- mark: own
- source: prior

## Link hints
- Berg-Purcell limit and capacity per receptor with V-969: the cell-free sensor's sensitivity floor may be a counting limit that these formulas state
- Information-optimal array and partition result with V-574: a sensor array that identifies mixtures needs a stated rule for which receptor responds to what
- Sparse recovery from diffuse sensors and the thresholded-model open problem with V-574: guarantees for mixtures of few components among many candidates
- One-bit compressed sensing with V-114: sparse recovery that survives crude (quantised) hardware
- Blind calibration with V-570: spectral models that transfer between instruments could use self-calibration instead of reference runs
- Blind calibration with V-134: per-unit drift cancelled by what the unit itself reads
- Debye volume and driven-detection theory with V-265: electronic diagnostics in blood-like salt without a laboratory
- Screening and relaxation theory with V-969: reaching clinically useful sensitivity without a separate amplification step
- Structural identifiability by differential algebra with V-535: a design rule that pins down model parameters before the experiment
- Proofreading specificity with V-607: a driven receptor mechanism for low leak in strand-displacement circuits
- Staggered-affinity array capacity with V-035: molecular classifiers that read many concentrations with a stated error bound

## Impressions
The strongest material is the information-theoretic body: Berg-Purcell and its refinements, bits per receptor, and optimal receptor statistics. It is all stated for cells or abstract receptors and has not reached the design of gas, electrode or acoustic sensors. The sparse and one-bit recovery theorems are the natural bridge, and the missing piece is a guarantee for saturating, non-negative, drifting responses; that is a precise open problem, not undone engineering. On the electronic side the obstacle really is a missing idea: the Poisson-Boltzmann picture is known to be too crude and no reduced model predicts the coated and driven interfaces. I found a page (S7) that overturns the belief that Berg-Purcell is the last word. Reviews of real sensors (S6) describe obstacles as materials and data problems, but the calibration-transfer obstacle has a mathematical core (identifiability of unit variation).

## Not covered
Sensor electronics noise laws (Johnson, flicker noise) and their optimisation; optical and plasmonic sensors; electrochemical amperometric sensor theory (Cottrell, Randles-Sevcik); response models of metal-oxide films (Wolkenstein theory); aptamer switch thermodynamics beyond the dynamic range remark; sensor fusion and Kalman estimation. The clock-limited section of S4 and the later neural stages of S5 were not read.
