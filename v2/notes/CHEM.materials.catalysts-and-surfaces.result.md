# CHEM.materials.catalysts-and-surfaces: Catalysts and surfaces (result pass)

## Before reading
Solid catalysts speed up reactions on a surface. The theory that is stated precisely enough to check comes in four families. (1) Energy-based design rules: the Sabatier principle (best catalysts bind reaction intermediates neither too strongly nor too weakly), the scaling relations that tie the binding energies of different intermediates to one another, and the Brønsted-Evans-Polanyi relation that ties barriers to reaction energies; together they reduce a catalyst to one or two numbers and produce the "volcano" curve of activity. (2) Kinetic sensitivity: the degree of rate control, a derivative that says which energy matters most for the rate. (3) Dynamic or programmed catalysis: forcing the binding energies up and down in time, which can beat the static Sabatier maximum; this is a designed system whose periodic steady state can be written in closed form. (4) Shape and structure: equilibrium crystal shape (already held in the parent note as the Wulff theorem). The parent note CHEM.materials.result.md holds the Wulff theorem, so it is not repeated. The homogeneous-catalysis note holds the catalytic cycle determinant, the energetic span, the Marcus relation, thermodynamic consistency of rate constants and screening statistics; those are not repeated either. Method note: four pages were read for this unit (see Sources); a few classical statements are from memory and marked so.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11024910/fullTextXML (Foley and Razdan, "Clarifying mechanisms and kinetics of programmable catalysis", iScience 2024, open access) | read in full: mostly. Read: summary, introduction, the analytical limit-cycle section, the matrix method, the A to B worked example and optimal waveform, the section on scaling relations for quasi-static and stepwise programs, the CO oxidation example, conclusions and limitations. Skipped: the supplementary derivations (not on the page) and the figure details | closed-form theory of programmed catalysis | new leaves: 8
- S2 | https://www.osti.gov/servlets/purl/1349301 (Abild-Pedersen, "Computational catalyst screening: Scaling, bond-order and catalysis", Catalysis Today 2015, accepted manuscript) | read in full: mostly. Read: abstract, introduction, sections 2.1 and 2.2 (bond-order derivation of the slope, transition state scaling, the two-regime slope), and the conclusions. Skipped: the energy-resolved extension in the last part of section 2.3 and the figures | where scaling relations come from and where they fail | new leaves: 4
- S3 | https://arxiv.org/pdf/0805.4356 (Meskine, Matera, Scheffler, Reuter, Metiu, "Examination of the concept of degree of rate control by first-principles kinetic Monte Carlo simulations", 2008) | read in full: partly. Read: abstract, introduction, model description, section III on the definitions of the degree of rate control, the figure captions and the reference list. Skipped: the results discussion and conclusions | definitions of degree of rate control and what simulations show | new leaves: 2
- S4 | https://arxiv.org/pdf/2511.16701 (Dauenhauer, "Catalytic Resonance Theory: Kinetics and Frequency Response of Light-Promoted Catalysis", November 2025) | read in full: partly. Read: abstract, the introduction, the conclusions and limitations. Skipped: methods and results sections | resonance frequency for photon-promoted desorption | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Catalytic_resonance_theory | read in full: partly. Read: history and theory sections | the "resonance" picture and its equations | new leaves: 0 (used as a contrast to S1)
- S6 | https://arxiv.org/pdf/1902.07495 (Andersen, Levchenko, Scheffler, Reuter, "Beyond scaling relations for the description of catalytic materials", 2019) | read in full: partly. Read: abstract, introduction, computational details and compressed-sensing method. Skipped: results | what scaling relations assume and the data-driven alternative | new leaves: 1
- S7 | search summaries only: a search on limits of linear scaling relations (a Nature Catalysis perspective by Perez-Ramirez and Lopez, "Strategies to break linear scaling relationships", 2019; Bligaard and co-workers 2004 on the Brønsted-Evans-Polanyi relation and the volcano) | read in full: no (search summary) | existence of the Sabatier-maximum limit from scaling relations | new leaves: 0 (cited in a leaf as prior)

Overturned by pages: (a) The value-pass note for this unit said that the choice of waveform for a reaction network "is a design question that nobody has solved in general". S1 does not solve it for all networks but gives exact solutions for the two-state case, a general matrix procedure for any number of steps, a classification of reactions by scaling parameters into promotable by stepwise programs, promotable by quasi-static programs, or not promotable, and a conjecture that the optimal program uses at most as many states as the network has steps. So a large part is solved in the linear-scaling model class. (b) I expected the "resonance" language (a frequency matched to a natural frequency of the catalyst) to be the standard account. S1 states the opposite: the system has no natural frequency, the optimal frequency band exists only when one state of the program must do two elementary steps, and for a simple network there is no optimal frequency at all, only a requirement that switching be fast. S4, on the other hand, finds a true resonance frequency (photon arrival rate equal to the surface reaction rate constant) for photon-promoted desorption. (c) I believed scaling relations were purely empirical fits. S2 derives the slope from bond counting (effective-medium argument), though not as a theorem, and says the relations hold only for adsorbates bound mainly by electronic (covalent) interactions, not van der Waals or electrostatic ones.

## Result leaves
### R: Exact limit cycle of a two-state programmed catalyst: for the sequence A + site to I on site to B + site with rate constants switched between two states (state 1 has only step 1 on, state 2 only step 2 on) for times dt1 and dt2, the periodic steady state of the coverage of I and the time-averaged rate are given in closed form, rate = (1 - exp(-k1 aA dt1)) (1 - exp(-k2 dt2)) divided by ((dt1 + dt2) (1 - exp(-k1 aA dt1 - k2 dt2))), where aA is the activity of A. The static rate is zero in either state alone, so the program makes a nonzero rate from two states that each give none.
- topic: CHEM.materials.catalysts-and-surfaces
- status: proven
- detail: Foley and Razdan 2024 (S1, equations 1 to 3, solved piecewise with continuity and periodicity). For piecewise-constant forcing of any network that is linear in the surface coverages the limit cycle is found by linear algebra (eigen-decomposition of each state's matrix, equations 5 to 7); nonlinear steps are handled by Carleman linearisation. Missing: error control for the Carleman truncation, and a proof of when the limit cycle is unique and attracting (the paper notes floating point sensitivity).
- type: closed-form periodic steady state
- used: used in research simulations of programmable catalysis; the method cuts computing cost of finding the limit cycle by a factor stated as over 100 million
- mark: in source
- source: S1

### R: Quasi-static programmed catalysis: when forcing is much faster than the coverage dynamics (k1 aA dt1 and k2 dt2 both much less than one) the coverages are constant in time, the program acts only through the time-averaged rate constants, order of instructions is irrelevant, and for the two-state example the optimum duty ratio dt2 over dt1 equals k1 of state 1 over k2 of state 2. The effective equilibrium constant of the program is the product of averaged forward rate constants over the product of averaged backward ones; if it exceeds the true equilibrium constant, a positive net rate exists even when reactant and product are at thermodynamic equilibrium ratio (supra-equilibrium conversion).
- topic: CHEM.materials.catalysts-and-surfaces
- status: proven
- detail: S1, equations 4, 12 and 13. The programmed-to-true equilibrium constant ratio is a product of four factors of the form (1 + duty ratio times exp(-omega times binding-energy swing over RT)), with omega the scaling parameters; the two iso-equilibrium lines are omega(-1) equal to 1 and omega(-1) equal to omega(2). S1 notes the formula resembles that of Astumian for enzymes driving reactions against gradients. Missing: the energy that must be supplied per turnover (see the open leaf below) and any treatment of reactions with surface-surface steps, where quasi-static averaging is not exact.
- type: averaged-rate-constant limit with thermodynamic consequence
- used: research use
- mark: in source
- source: S1

### R: Classification of reactions for programmed catalysis by scaling parameters: in the model of a three-step reaction A to B with linear scaling between the binding energies of A and B (omega(-1), the ratio of their swings) and between the barrier of step 2 and the binding energy of B (omega(2)), the plane of the two parameters splits into regions: one promotable only by stepwise programs (an optimal intermediate frequency band), regions promotable by quasi-static programs with a symmetric or asymmetric square wave (asymmetric when omega(2) is positive), a region promotable by both, and a region where programming cannot raise the rate by either mechanism.
- topic: CHEM.materials.catalysts-and-surfaces
- status: proven
- detail: S1 section on scaling relations and figure 7 (Regions I to V), derived for one three-step model with linear scaling and a bounded binding-energy swing. Missing: the classification for networks with branching, bimolecular surface steps or several independent scaling parameters, and for scaling that is not linear (S4 notes real scaling bends at extreme binding energies).
- type: classification of design space
- used: research use
- mark: in source
- source: S1

### R: Stepwise programs remain subject to a Sabatier limit: in a stepwise program the time-averaged rate is, to good approximation, the rate of the slow state, a function of that state's rate and equilibrium constants alone (rate approximately k2 K1 aA over (1 + K1 aA) plus corrections), so as a function of that state's binding energy it still has a volcano shape with a peak at K1 aA equal to 1 when the barrier and binding energy are positively correlated, and at a change of rate-controlling step when negatively correlated. Programmed rates can exceed the static maximum, but only the quasi-static mechanism with switching between extreme binding energies circumvents the Sabatier limit altogether.
- topic: CHEM.materials.catalysts-and-surfaces
- status: proven
- detail: S1 equations 15 and 16 and the region analysis (Ia, Ib). Proven inside the model; the approximation delta t2 much larger than delta t1 is assumed. Missing: a general upper bound, valid for any network and any periodic program with bounded swing, on the best time-averaged rate (see next leaf).
- type: limit on rate enhancement
- used: research use
- mark: in source
- source: S1

### R: Open: the best time-averaged turnover rate over all periodic programs of the binding energies, subject to a bounded swing in binding energy and the scaling relations, is a periodic optimal control problem. For one three-step reaction a numerical search gave a global optimum of 382 per second with swing from 0.1 to 0.9 eV and a duty ratio of 10 to the 4, at 6.1 MHz, confirmed against an unrestrained 20-step waveform; S1 conjectures that the optimal program for any network uses at most as many distinct kinetic states as the network has steps (square waves are enough). Neither the conjecture nor a general upper bound on the rate is proved.
- topic: CHEM.materials.catalysts-and-surfaces
- status: open
- detail: S1 section on optimal programs. Missing: a proof of the bang-bang (square wave) form and of the bound on the number of states, via a maximum principle for linear periodic systems; a bound on enhancement in terms of the swing and the scaling parameters, valid for any network.
- type: periodic optimal control conjecture
- used: not used; experimental programmed catalysis uses sinusoidal or square waves chosen by trial
- mark: in source
- source: S1

### R: Open: the minimum work per turnover needed to drive a reaction past its equilibrium conversion by programmed catalysis. S1 and S4 show enhanced rates and supra-equilibrium conversion but give no bound on the energy that the stimulus (voltage swing, strain, light) must deliver per molecule, so it is not known how close any program can come to a thermodynamic limit or whether a given program is a true ratchet or just heating.
- topic: CHEM.materials.catalysts-and-surfaces
- status: open
- detail: S1 introduction compares the effect with molecular motors and ratchets in biology; S4 defines a "turnover efficiency" for the energy input. Missing: a stochastic-thermodynamics bound for driven reaction networks on a surface (entropy production in the limit cycle), and a check that the model's work input equals the work extracted.
- type: thermodynamic bound for driven networks
- used: not used
- mark: in source
- source: S1, S4

### R: Photon-promoted desorption has a true resonance: for an A to B surface reaction where independent photons (arriving at random, Poisson) promote desorption of the product, the time-averaged rate rises to a maximum at an arrival frequency equal to the forward surface reaction rate constant k1, orders of magnitude above the static Sabatier maximum; three regimes occur (thermal desorption control, surface reaction control, and an intermediate regime with zero-slope Arrhenius plot where rate follows photon arrival); perfectly spaced photons give only a minor improvement and chopping or pulsing the source gives negligible benefit over steady illumination.
- topic: CHEM.materials.catalysts-and-surfaces
- status: partial
- detail: Dauenhauer 2025 (S4): microkinetic model with analytical solution, checked by kinetic Monte Carlo, for a single model reaction; the abstract states these results. Missing: a proof or general statement beyond the single model (the paper states its model was deliberately simplified and that real scaling bends at extreme binding energies), and an experiment on a real reaction.
- type: resonance result in a model
- used: research use
- mark: in source
- source: S4

### R: Bond-order slope of scaling relations: for hydrogen-containing adsorbates AHx bound to a transition metal surface through the atom A, the adsorption energy scales linearly with that of the atom A, with slope gamma equal to (x_max minus x) over x_max, where x_max is the number of bonds A can form (4 for carbon, 3 for nitrogen, 2 for oxygen, 1 for hydrogen); the intercept does not depend on the metal. For adsorbates bound through several atoms the slopes add as a sum over the surface-bonded atoms.
- topic: CHEM.materials.catalysts-and-surfaces
- status: partial
- detail: Abild-Pedersen and co-workers 2007; derivation in S2 section 2.1 by an effective-medium argument (the surface must supply the electron density that the missing bonds would have supplied). Not a theorem: it assumes the adsorbate keeps its internal bonding, and S2 shows two slope regimes for CHx species (noble metals cannot break the intrinsic C-C bond, a different slope above a carbon binding energy of about minus 5 eV). Missing: a derivation from a stated electronic-structure model (for example Newns-Anderson or tight binding) with an error bound on the slope and intercept.
- type: counting rule from bond-order conservation
- used: yes, the basis of volcano-plot catalyst screening
- mark: in source
- source: S2

### R: Transition-state scaling follows from adsorption scaling: if the binding energy of a molecule distorted to any fixed geometry scales linearly with the binding energy of its anchoring atom, then along a reaction path the energy of the transition state is linear in surface reactivity to first order, with the correction term vanishing at the saddle point (a statement that strain and reactivity change compensate, equivalent to bond-order conservation); the curvature of the transition state energy as a function of reactivity is small over the relevant range, which is why linear Brønsted-Evans-Polanyi fits work, and the slopes are bounded between a minimum and maximum slope.
- topic: CHEM.materials.catalysts-and-surfaces
- status: partial
- detail: S2 section 2.2 and equations 7 to 10, with the explicit functional form of the transition state energy derived by splitting the energy into hybridisation and distortion terms (reference given in S2, not opened). The transition state geometry is not fixed in reality; the argument is first order. Missing: a rigorous bound on the curvature, and the case of reactions on stepped or alloyed sites.
- type: derivation of a correlation from first-order argument
- used: yes
- mark: in source
- source: S2

### R: Scaling relations cap the best catalyst: when two intermediates bind through the same atom their energies move together with fixed slope and offset, so the difference of their binding energies is nearly constant across metals (for the oxygen-bound intermediates OH and OOH in water oxidation and oxygen reduction about 3.2 electronvolts, from memory), and the lowest possible overpotential for a one-site catalyst is set by that offset, about 0.37 volt above the equilibrium potential, whatever metal is chosen. Getting below the limit needs a site or mechanism for which the energies decouple.
- topic: CHEM.materials.catalysts-and-surfaces
- status: partial
- detail: From memory (Man, Su, Rossmeisl, Norskov and co-workers 2011, which S2 cites as reference 30; the summary of S7 states the general point that the best activity is capped by the coupling). S2 says scaling "defines limitations set by the surface electronic structure" and that perturbing it "will require a whole new set of paradigms". Missing: a classification of which site geometries, supports, fields or dual-site mechanisms break the coupling, with a proof for a model class; this is the target of the value leaf on designing sites that break scaling.
- type: limit from correlation of intermediates
- used: yes, as the standard benchmark for electrocatalyst screening
- mark: own
- source: S2, S7

### R: Open: a rigorous theory of scaling and barrier relations for a model of surface bonding: starting from a solvable model of adsorption (the Newns-Anderson model, a localised adsorbate level coupled to a metal band; solvable in closed form for a flat band), show that adsorption energies of different adsorbates on different metals lie on lines with slopes counted by bonds, with explicit error, and say when the slope changes (bond breaking). Present justifications (S2) are effective-medium and d-band arguments.
- topic: CHEM.materials.catalysts-and-surfaces
- status: open
- detail: S2 gives the heuristic; S6 states that data-driven descriptors beat scaling for alloys, so the question of what the relations say exactly is not closed. The Newns-Anderson model itself is from memory. Missing: a theorem with hypotheses, error bound and a statement of failure modes; useful because it would say which descriptors are enough.
- type: missing derivation
- used: not used
- mark: own
- source: S2, S6

### R: Degree of rate control, definitions: for a steady-state kinetic model, the degree of rate control of step i is the dimensionless derivative x_i = (k_i/TOF) times the partial derivative of turnover frequency with respect to the forward rate constant k_i, holding all equilibrium constants and all other forward constants fixed (Campbell 1994; this changes only the barrier of step i). A second version varies the forward constant alone with all other rate constants fixed (changes the reactant minimum), and a third the backward constant. All three can be estimated from a kinetic Monte Carlo simulation, and first-principles simulation of CO oxidation on RuO2(110) shows the result is non-trivial: it could not be guessed from the mechanism and the size of the rate constants alone.
- topic: CHEM.materials.catalysts-and-surfaces
- status: proven
- detail: S3, section III (definitions) and abstract; results not read. Missing: from the page, interpretation when a surface has several site types (S3 says changing the binding energy at one site type alone cannot be realised physically, so a derivative with respect to one parameter is not always an experiment).
- type: sensitivity definition
- used: yes, to decide which energies must be computed accurately
- mark: in source
- source: S3

### R: Sum rule for the degree of rate control: because multiplying every rate constant of a steady-state mass-action model by one factor just rescales time, the turnover frequency is homogeneous of degree one in the set of all rate constants (with activities fixed), so by Euler's theorem the sum over all steps of the forward and backward degrees of rate control (version two of the definition) equals one, and the sum of the barrier-only degrees of rate control over all steps with equilibrium constants fixed also equals one. So the control that sits on one step is always paid for by control elsewhere.
- topic: CHEM.materials.catalysts-and-surfaces
- status: proven
- detail: Own derivation, consistent with the Campbell summation rules as I remember them (not on the S3 page). Missing: the corresponding statement for lattice models in which rates also depend on neighbour occupation (the derivation still holds if all rates scale together), and tests of which steps hold the control when the value is spread.
- type: conservation identity for sensitivities
- used: used in analysis of microkinetic models
- mark: own
- source: S3

### R: Lattice gas of adsorbates with nearest-neighbour repulsion on a square lattice has an exact order-disorder transition at half coverage at temperature 2J over (k ln(1 + square root of 2)), with J the pair energy (Onsager, by the Ising mapping), so ordered c(2x2) overlayers have an exactly known stability limit in that model; no exact solution is known with reaction steps, with several adsorbate species with reactions, or out of equilibrium.
- topic: CHEM.materials.catalysts-and-surfaces
- status: proven
- detail: From memory (Onsager 1944; mapping from lattice gas to spin model). Not on pages read. S3's kinetic Monte Carlo work treats the reactive lattice gas numerically because no exact solution exists. Missing: exact or bounded results for reactive lattice gases, which is where mean-field rate laws fail.
- type: exact solution in a model, with an unsolved reactive extension
- used: yes, in interpreting overlayer phases
- mark: own
- source: prior

### R: Open: a closure or moment approximation for reactive lattice-gas kinetics with a proved error bound against the exact master equation, replacing mean-field (Langmuir-Hinshelwood) rate laws on crowded surfaces. Kinetic Monte Carlo is exact for the lattice model up to sampling error but costly and noisy for derivatives (S3 uses it for degree of rate control); mean-field rate laws are exact only under fast diffusion or at low coverage, with no stated error otherwise.
- topic: CHEM.materials.catalysts-and-surfaces
- status: open
- detail: S3 uses kinetic Monte Carlo because the mean-field description of CO oxidation on RuO2(110) with its several processes and site types is not trusted (page statement); the closure question is my formulation, with no page stating it as a theorem to prove. Missing: pair-approximation or cluster-closure error bounds for reactive systems, or a variance-reduced estimator of sensitivities.
- type: missing approximation guarantee
- used: mean-field microkinetics used everywhere
- mark: own
- source: S3

### R: Open: for a catalyst that is a random alloy, a distribution-free bound on the average activity of the surface in terms of a finite number of calculations of local site environments. S6 shows that adsorption energies on alloy surfaces can be predicted by learned descriptors of the clean surface that are trained on pure metals, with an error about 0.15 to 0.18 eV on alloys, improved by adding alloy data, and that the descriptors work only for site types that resemble the training data. Because the rate depends exponentially on energy, an error of that size changes the predicted rate by orders of magnitude at room temperature, and no statement turns a sample of sites into a guaranteed activity range.
- topic: CHEM.materials.catalysts-and-surfaces
- status: open
- detail: S6 for the error sizes and the training-range caveat (from the abstract and the end of the results as excerpted); the bound on rate error is a consequence of the Arrhenius form (a 0.15 eV error is a factor of about 300 at 300 kelvin, a calculation of mine). Missing: concentration inequalities for site-averaged rates and a conformal or similar coverage guarantee over site types.
- type: missing guarantee for learned adsorption energies
- used: not used
- mark: in source
- source: S6

## Link hints
- Closed-form limit cycle and region classification of programmed catalysis with V-204 and V-214: choosing which reactions are worth forcing in time, before building a dynamic reactor.
- Quasi-static equilibrium-constant formula with V-296 and V-163: electrolysers that run on variable power could use the on-off operation as a designed program, with a rate rule that depends only on duty cycle and averaged constants.
- Periodic optimal control conjecture (at most one state per step) with V-675 and V-678: operating plants periodically rather than at steady state, with a proved form of the best schedule.
- Minimum-work bound (open) with V-034 and V-525: ratchet-like driven reaction networks and motors need the same thermodynamic accounting of work per cycle.
- Bond-order slope of scaling relations with V-204: a computer-found catalyst starts from knowing which intermediates are tied together and which are free.
- Offset of OH and OOH energies with V-296 and V-163: an electrolyser catalyst that beats the single-site overpotential floor needs a site that decouples the two intermediates.
- Degree-of-rate-control sum rule with V-195 and V-542: deciding which rate constants of an automatically mapped reaction network must be measured or computed accurately, with an identity that bounds how control is shared.
- Degree of rate control from kinetic Monte Carlo with V-519 and V-515: error propagation from atomic energies to the process outcome in plasma-surface models.
- Reactive lattice-gas closure (open) with V-631 and V-584: crowded surfaces in plastics-conversion catalysts or humid framework materials behave outside mean-field laws.
- Photon-promoted resonance with V-532 and V-598: light-driven systems have an exact rule linking photon arrival rate to the surface rate constant, which sets the useful light intensity.

## Impressions
The most transferable result is the programmed-catalysis theory of S1: a periodic steady state of piecewise-constant forcing in closed form, plus a clean classification of which reactions can be accelerated and by which mechanism. It is an exact theory of a designed, time-varying system with an open conjecture (the number of kinetic states) that is a precise optimal control question; that makes it a good target. The classical scaling relations are mostly heuristics with a clear counting rule; making them into theorems from a solvable bonding model is open and would tell designers which catalysts can in principle escape the Sabatier cap. The degree-of-rate-control identity is elementary but not always stated and ties several leaves in other notes (error amplification from energy to rate) to a conservation statement. Surface kinetics beyond mean-field has no error theory and relies on kinetic Monte Carlo.

## Not covered
Equilibrium crystal shape (Wulff; held in parent note); microkinetic models for specific reactions; electrochemical double-layer and constant-potential methods (CHEM.physical.electrochemistry); single-atom and high-entropy catalyst design as data problems; sintering and deactivation kinetics; catalytic cycles and energetic span (homogeneous note); the energy-resolved extension of scaling in the last part of S2; the Nature Catalysis perspective on breaking scaling (publisher page, seen only as a search summary).
