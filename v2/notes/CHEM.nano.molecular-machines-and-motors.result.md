# CHEM.nano.molecular-machines-and-motors: Molecular machines and motors (result pass)

## Before reading
The theory of molecular machines is the statistical physics of small systems driven by a chemical fuel or light. Results come in these kinds. (1) Bounds on what a machine can achieve: efficiency, speed, precision, and the thermodynamic uncertainty relation (a lower bound on dissipation for a given precision). (2) Mechanisms: which designs can rectify random motion (Brownian ratchets) and whether they work by an energy bias or by an information mechanism. (3) Design principles from Markov network models: which rates to tune to speed up a cycle or reduce backsteps. (4) Coupled machines: gearing, symmetry match, synchronisation. My held leaves are a universal bound on efficiency in terms of speed and diffusion and a bound on a designed walker's run length per fuel cost (see CHEM.nano.result.md). From memory I expected here: the thermodynamic uncertainty relation, Astumian's information-ratchet analysis, kinetic proofreading bounds, and the second-law limit for tightly coupled motors. I wanted to know what is newly proved in 2025 and 2026 and what is stated as open.

## Sources
- S1 | https://arxiv.org/pdf/2605.09105 (Yang and Dill, "Nonequilibrium theory for molecular machine design", May 2026) | read in full: no (abstract, introduction, framework, the section on motor speed-up, the section on kinetic proofreading with its figure captions; about 4,500 of 15,500 words; the enzyme-inhibitor section, conclusion and supplement not read) | design rules for flow networks of molecular machines | new leaves: 5
- S2 | https://arxiv.org/pdf/2405.17960 (Bilancioni and Esposito, "Gears in chemical reaction networks: optimizing energy transduction efficiency", 2024, v4 July 2025) | read in full: no (abstract, introduction and the opening of results; about 1,600 of 9,800 words; proofs and the motor analysis not read) | efficiency limits of chemical machines from network structure | new leaves: 3
- S3 | https://arxiv.org/pdf/2507.08453 (Avanzini, Esposito, Penocchio, "Coarse graining photo-isomerization reactions: thermodynamic consistency and implications for molecular ratchets", 2025) | read in full: no (abstract, introduction, end of results on the ratchet mechanism, discussion; about 1,800 of 16,300 words) | whether light-driven ratchets work by an information mechanism | new leaves: 2
- S4 | https://arxiv.org/pdf/2610.39121 (Iranbakhsh and Sivak, "Two faces of symmetry match in gear-like coupled rotary motors", Oct 2026) | read in full: no (abstract, introduction, model start; about 1,000 of 7,500 words) | coupled rotary motors | new leaves: 2
- S5 | https://export.arxiv.org/api/query (abstracts only: arXiv 2508.03869, 2401.09952, 2512.17087, 2503.08818, 2607.18905, 2503.15670, 2407.01754) | read in full: no (abstract only) | further model results | new leaves: 6

## Result leaves
### R: Equal Traffic Principle: for a molecular machine modelled as a unicircular Markov jump process (one cycle of states, rates obeying local detailed balance so the cycle's thermodynamic force is fixed by the fuel and load), the steady cycle flux is maximal, for a fixed total traffic (sum of forward plus backward transition flux over all steps), when the traffic is equal on every step; consequently the processive efficiency (net flux over total traffic) of a two-step cycle is at most one half times the hyperbolic tangent of half the cycle force.
- topic: CHEM.nano.molecular-machines-and-motors
- status: proven
- detail: Caliber Force Theory (Dill and collaborators), as used in S1 section 1; the exact form of the inequality should be rechecked against the paper, I read it from a PDF text extraction. Applied to the F1 rotary motor in vitro, which operates far below the bound because of futile backstepping (traffic on the catalysis step far exceeds the binding step).
- type: optimal flux allocation under a budget
- used: not used outside the field
- mark: in source
- source: S1

### R: Flux control summation: in a unicircular network the sensitivities of the cycle flux to the kinetic barriers of the steps sum to minus one (the analogue of the flux control summation theorem of metabolic control analysis); node energies scale every flux by the steady-state occupation of that node and cannot change flux ratios; so with fixed cycle force only barriers can change a flux ratio, and an edge with zero net flux (a dead end) affects only its own traffic.
- topic: CHEM.nano.molecular-machines-and-motors
- status: proven
- detail: S1 equations 4, 5 and 8; derived from the conjugate-force structure of the theory. For the F1 motor model, the barrier derivatives of the log flux are minus the share of each step's rate sum.
- type: response relations for network design
- used: not used
- mark: in source
- source: S1

### R: Speed, accuracy and cost of kinetic proofreading are decoupled in the interior: for kinetic proofreading networks (as in T7 DNA polymerase and the E. coli ribosome), performance (incorporation speed, error, power cost) maps exactly onto transition rates, and the familiar three-way trade-off holds only at the boundary where the traffic bandwidth of an edge is saturated; inside that boundary speed can be raised, error lowered and cost lowered together by tuning barriers; and node energies (binding affinities) alone cannot change the error, only barrier asymmetry can.
- topic: CHEM.nano.molecular-machines-and-motors
- status: partial
- detail: S1 section on proofreading; algebraic within Markov network models, numerically illustrated by a designed path for T7 polymerase. Whether the bound can be proved to be the only trade-off for any network topology is not stated. Compare RP-1116 (Hopfield-Ninio bound).
- type: removal of an assumed trade-off
- used: not used
- mark: in source
- source: S1

### R: Open: optimal rates for several-cycle machines under a traffic or free-energy budget in closed form. The one-cycle optimum is the Equal Traffic Principle; for networks with several cycles and futile branches the paper's inverse design proceeds by iterative relaxation of the traffic constraints on saturated edges, with no proved optimality or convergence statement.
- topic: CHEM.nano.molecular-machines-and-motors
- status: open
- detail: S1 describes the algorithm (by description in the figure caption and main text) and refers to the supplement, which I did not read. A theorem on the optimum would turn it into a design guarantee.
- type: optimal design of a flow network
- used: not used
- mark: own
- source: S1

### R: Gears: in a chemical reaction network with some species held at fixed concentration (chemostats), the net effect of each external elementary flux mode (a minimal closed sequence of reactions that leaves internal species unchanged but consumes or produces fuel and output species) is a "gear" with a transduction efficiency fixed by the network topology and the chemical potentials alone; the maximum efficiency of the whole network is the efficiency of its best available gear, which refines the second law; the network can achieve it only if its kinetics concentrate flux on that gear.
- topic: CHEM.nano.molecular-machines-and-motors
- status: proven
- detail: S2 (abstract and introduction; proofs not read). The first autonomous chemically driven molecular motor has 20 gears of which 15 hinder transduction, and its gearing is far from optimally regulated; a biologically inspired network with enzymes as gear shifters adapts to near-optimal efficiency across conditions.
- type: efficiency bound from network structure
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: kinetics that make a machine select its best gear under all operating conditions with a proved efficiency guarantee, together with the trade-off between power and efficiency at the optimal gear; for synthetic motors, whose efficiencies are very low, a design rule that removes counterproductive gears (as 15 of the 20 in the first autonomous motor) is not known.
- topic: CHEM.nano.molecular-machines-and-motors
- status: open
- detail: S2 states the self-regulating example and that power-efficiency trade-offs are explored, but the general design theorem is not stated in the pages I read.
- type: design of regulation
- used: not used
- mark: own
- source: S2

### R: Photo-driven molecular ratchets are information ratchets: starting from elementary vibronic transitions and coarse-graining to effective photo-isomerization reactions between ground-state species while keeping local detailed balance, an autonomous ratchet driven by a constant light source works exclusively by an information ratchet mechanism (directionality set by the difference between the fluxes of the free-energy-harnessing reactions, the ratcheting constant), as chemically driven ratchets do, not by an energy ratchet (a bias in the energies of intermediates); so design should maximise the differentiation of reaction fluxes rather than energy differences.
- topic: CHEM.nano.molecular-machines-and-motors
- status: proven
- detail: Avanzini, Esposito and Penocchio 2025 (S3). Limits: derived for the network of S3's figure 7b with unimolecular transitions; ratchets without photo-isomerization and multimolecular excited-state steps (quenching, photo-addition, photo-dissociation) are not covered; the exact ratcheting constant must be used since the usual approximation hides the conclusion.
- type: classification of mechanism, with design consequence
- used: not used
- mark: in source
- source: S3

### R: Open: extend the thermodynamically consistent theory of photo-driven machines to multimolecular excited-state steps, polychromatic light, and combined light plus chemical drive (photon-to-chemical-energy gears, a route to the efficiency of photosynthetic systems).
- topic: CHEM.nano.molecular-machines-and-motors
- status: open
- detail: listed as limitations in the discussion of S3.
- type: extension of a mechanism theorem
- used: not used
- mark: in source
- source: S3

### R: Symmetry match in coupled rotary motors is not simply good: for two barrierless stochastic rotors coupled directly like gear teeth (as in the bacterial flagellar motor, whose rotor-ring symmetry varies from 32-fold to 36-fold), the gear ratio that maximises output power under tight coupling is also the ratio needing the strongest coupling to stay locked, so weakening the coupling turns a power maximum at symmetry match into a local minimum; at strong driving both the power-optimal and the most slip-prone ratios approach symmetry match; power peaks at intermediate coupling; with a driving force that scales with subunit number, power is insensitive to symmetry; and driving the upstream motor too hard can disconnect the two ("disruption").
- topic: CHEM.nano.molecular-machines-and-motors
- status: partial
- detail: Iranbakhsh and Sivak 2026 and the earlier arXiv 2508.03869 (S4 and S5): analytic for barrierless rotors, numerical Fokker-Planck solutions for finite barriers. Missing: a general theorem for arbitrary coupling and energy landscape.
- type: design rule for coupled motors
- used: not used
- mark: in source
- source: S4

### R: Precision of a chain of coupled motors: for a chain of N nearest-neighbour-coupled oscillators with noisy driving, the precision of the phase (a Fano-factor-like quantity) lies between that of one uncoupled oscillator and N times that, the maximum saturating the thermodynamic uncertainty relation bound; spatially correlated driving noise lowers the attainable precision to an effective number of motors smaller than N that decreases with the noise correlation length.
- topic: CHEM.nano.molecular-machines-and-motors
- status: partial
- detail: arXiv 2401.09952 (S5 abstract only): Kuramoto-chain model. Open: a bound for non-nearest-neighbour coupling and for chemically specified (not phase) models.
- type: collective precision bound
- used: not used
- mark: in source
- source: S5

### R: Optimal protocols for finite-time engines: for nonconservative overdamped Langevin systems, finite-time work extraction can be written as a Lorentz-force-type action in thermodynamic state space, so optimal protocols satisfy a Lorentz force law; housekeeping heat can be made arbitrarily close to zero by minimising nonequilibrium fluctuations; hence a constant-velocity angle-clamp protocol applied to the F1 motor is globally optimal, producing zero housekeeping heat while minimising dissipation and maximising work.
- topic: CHEM.nano.molecular-machines-and-motors
- status: proven
- detail: arXiv 2512.17087 (S5 abstract only); applied to an experiment on F1-ATPase (Mishima and others 2025). The statement concerns externally controlled protocols, not autonomous motors.
- type: optimal control of a molecular engine
- used: not used
- mark: in source
- source: S5

### R: Kinesin is not optimised for the thermodynamic efficiencies considered: in a thermodynamically consistent two-state kinesin-cargo model with separated time scales, closed forms for the thermodynamic efficiency, information-thermodynamic efficiency, and efficiencies based on the thermodynamic uncertainty relation (and its bipartite version) are derived and all remain low.
- topic: CHEM.nano.molecular-machines-and-motors
- status: partial
- detail: arXiv 2607.18905 (S5 abstract only). Open: which performance functional a transport motor actually optimises, if any (the authors suggest kinetic measures).
- type: negative result on a performance measure
- used: not used
- mark: in source
- source: S5

### R: Inference of motor thermodynamics from little data: using martingale theory, the integral fluctuation theorem at stopping times and bounds on the maximal excursion of entropy production give estimates of the rotational work, applied force and effective temperature of an F1-ATPase model from limited trajectories.
- topic: CHEM.nano.molecular-machines-and-motors
- status: proven
- detail: arXiv 2503.08818 (S5 abstract only).
- type: inference bound
- used: not used
- mark: in source
- source: S5

### R: Noise as control: in the weak-noise limit the most probable trajectory of a Langevin system or of a chemical network between two states minimises an action and equals an optimal control strategy in which the response (momentum) field plays the role of the control; illustrated for stochastic resonance and Brownian ratchets.
- topic: CHEM.nano.molecular-machines-and-motors
- status: proven
- detail: arXiv 2503.15670 (S5 abstract only). Gives a route to compute the best rare-event path for a ratchet.
- type: variational principle
- used: not used
- mark: in source
- source: S5

### R: Error floor in motor-driven computation: in network-based biocomputation, where filaments propelled by molecular motors explore a nanofabricated network of channels, the pass-junction geometry was optimised from an error rate of 2 to 4 percent per junction to under 1 percent for actin-myosin, but the authors conclude that much further reduction in two-dimensional junctions is unlikely, so three-dimensional junctions (bridges or tunnels) are needed for complete mitigation. A lower bound on the error of any planar junction geometry is not proved.
- topic: CHEM.nano.molecular-machines-and-motors
- status: open
- detail: arXiv 2407.01754 (S5 abstract only): experimental and simulation optimisation. The lower-bound formulation is mine.
- type: error bound for a geometric design
- used: not used
- mark: own
- source: S5

## Link hints
- Gears with V-525: man-made motors that work against a load need to avoid counterproductive pathways; the gear count (15 of 20 hinder) quantifies that for the first autonomous motor.
- Equal Traffic Principle with V-040: walkers that follow a designed cycle without stalling, via flux allocation.
- Flux control summation with V-040: which barrier to change to reduce futile steps.
- Information-ratchet theorem for light with V-532: light-driven shape-changing materials built from molecular switches.
- Information-ratchet theorem for light with V-525: a design principle for synthetic motors.
- Coupled-rotor symmetry results with V-530: switches and motors in solution that move in step.
- Proofreading decoupling with V-565: copying networks, with speed, accuracy and cost decoupled in the interior.
- Proofreading decoupling with V-526: DNA machines that assemble correctly and cheaply need the error bound.
- Gears (self-selecting) with V-041: robots that sort cargo by a stated rule, at a stated energy efficiency.
- Error floor in motor-driven biocomputation with V-041: proved correctness of motor-based computing needs an error bound for junctions.
- Optimal protocols (Lorentz force law) with V-525: pumps and ratchets driven by designed external protocols.
- Noise-as-control with V-040: optimal control language for walkers moving through noise.

## Impressions
The strongest finding is that several well-known "trade-offs" for molecular machines (speed versus accuracy versus cost) are shown to be boundary effects within a model, which makes them targets for design rather than laws; the proofs live in Markov network models and are algebraic, so they would be checkable. Two clean, checkable theorems are the flux-control summation relation and the Equal Traffic Principle. The gear results turn the second law into a statement about network topology, which is a combinatorial object (elementary flux modes are the closed paths of a hypergraph), a good fit for machine proof. Nearly all pages model biological motors (F1, kinesin, flagellar motor) rather than synthetic ones; the one synthetic motor discussed is analysed by gears only.

## Not covered
Mechanical models of walker gaits and cargo-sorting robots made of DNA, the second-law limits for tightly coupled motors from the literature on the thermodynamic uncertainty relation proper (I did not read a page on the relation's proof), and synthetic rotaxane and catenane motors' structures. The conclusion and supplement of S1, the proofs of S2, and the numerical sections of S3 and S4 were not read.
