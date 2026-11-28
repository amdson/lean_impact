# MED.radiotherapy: Radiotherapy and medical physics (result pass)

## Before reading
Radiotherapy planning is applied optimisation: choose beam directions, beam shapes and intensities (or radioactive source positions and dwell times) so that a computed dose map meets prescriptions on the tumour and limits on healthy organs. The mathematics it produces falls into four kinds. (1) Optimisation theory: which planning problems are convex and solved exactly (fluence maps with mean-dose and maximum-dose limits, dwell times for a fixed set of needles), which are provably hard (choice of beam angles, dose-volume limits that count how much of an organ may exceed a dose, minimum number of aperture shapes, choice of needles), and what algorithms with proofs exist for the hard ones. (2) Robust and adaptive planning under uncertainty (worst case over range and set-up errors, sets of K pre-computed plans, optimal fractionation and adaptive fractionation as dynamic programming). (3) Dose calculation: the linear Boltzmann transport equation for particles, its forward-peaked limit (Fokker-Planck, Fermi-Eyges), Monte Carlo with variance bounds, and deterministic solvers. (4) Delivery: converting a fluence map into leaf motions of a multileaf collimator, where the single-row case with fast leaves is solved and the general case is not. From memory before searching: Bortfeld's sliding-window optimality; NP-hardness of minimising the number of aperture shapes; Pareto-surface navigation with bounded approximation error; minimax robust planning as a convex program; Nemhauser's greedy bound for coverage; the adjoint (importance) function giving zero-variance Monte Carlo; the Fermi-Eyges lateral spread; energy-mass-congruent dose mapping; optimal fractionation theory. The searches added the current statements on dose-volume constraints, K-adaptability for proton planning, the open delivery problem for finite leaf speed and for VMAT, brachytherapy needle placement models, and deterministic proton transport solvers.

## Sources
- S1 | https://arxiv.org/pdf/1608.02842 | read in full: no (abstract, introduction, discussion and conclusions read; methods and numerical sections only skimmed) | Craft and Balvert 2016: delivery of a fluence map by a multileaf collimator with finite leaf speed, stated as an unsolved non-convex problem; sequencing for rotating-arc delivery is the open sequel | new leaves: 4
- S2 | https://arxiv.org/html/1907.10712v5 | read in full: no (abstract, introduction, the complexity discussion on cardinality constraints, and the conclusions read; algorithm proofs and experiments not read) | Maass, Kim, Aravkin 2021: fluence map optimisation with dose-volume constraints, NP-hardness, an algorithm proved to converge to a stationary point | new leaves: 3
- S3 | https://arxiv.org/pdf/2307.14317 | read in full: no (abstract, the beam-orientation and fluence-map sections, the conclusion read; a survey of modest rigour) | Moslemi and Khaledi 2023: survey of four-pi non-coplanar planning; beam choice and fluence optimisation as a coupled combinatorial problem (14 beams out of 1000 is about 10^30 choices) | new leaves: 1
- S4 | https://arxiv.org/html/2508.07368 | read in full: no (abstract, introduction with the literature on K-adaptability, the discussion and conclusion read; results tables skimmed) | Qiu, Ajdari, Bobic, Bortfeld, den Hertog, Kurtz 2025: K-adaptability for proton robust planning, proof of NP-hardness with continuous variables, heuristic | new leaves: 3
- S5 | https://arxiv.org/html/2503.06000 | read in full: no (abstract, introduction, the model comparison discussion and conclusion read; model formulations not read in detail) | Boroujeni, Richard, Sterling, Wilke 2025: optimisation models for needle placement in 3D-printed masks for HDR brachytherapy | new leaves: 2
- S6 | https://arxiv.org/html/2504.00340 | read in full: no (abstract, introduction, conclusion and discussion read; scheme derivation and tests skimmed) | Zhang and Tang 2025: deterministic solver for the 6-dimensional linear Boltzmann model of a proton beam, second-order convergence in depth and energy | new leaves: 2
- S7 | search summaries only (arxiv 1809.06308, 1408.2746, 1012.0048, PMC3771252) | read in full: no (search summary) | beam-angle optimisation by standard quadratic optimisation, mixed-integer programming for HDR brachytherapy, grid-based Boltzmann solvers review | new leaves: 1

What a page overturned: I believed that dose-volume constraints were handled well by convex relaxations. S2 says relaxations are approximations that change the problem and that even certifying a local minimum of a nonconvex function is NP-hard, so what can be proved is convergence to a stationary point only. I also believed finite-leaf-speed delivery was a solved textbook problem; S1 states its general solution "has not been addressed in the literature" (as of 2016; I did not check whether the second paper in that series, or later work, closed it).

## Result leaves
### R: Fluence map delivery with a multileaf collimator when leaves move at infinite speed and can close fully: the sliding-window algorithm at maximum dose rate delivers any fluence map in the shortest possible beam-on time. For finite leaf speed the optimal delivery generally does not sweep all leaves across the whole field, and for a given allotted time the best set of leaf trajectories and dose-rate profile reproducing a map as closely as possible is a non-convex problem with no known general solution method that has a guarantee.
- topic: MED.radiotherapy.treatment-planning-optimisation
- status: partial
- detail: Bortfeld and others 1994 (and Spirou and Chui) for the infinite-speed optimum; S1 (Craft and Balvert 2016) solves instances numerically by random-start interior point and finds the solution plateaus, with no optimality certificate. Missing: a global algorithm or lower bound on delivery error versus time for finite leaf speed, the coupling of rows through the shared dose rate being the obstruction.
- type: exact solution in an idealised case; open for the realistic machine model
- used: sliding window is used in clinics; the finite-speed optimisation is research
- mark: in source
- source: S1

### R: Open: sequencing the fluence maps of rotating-arc therapy (VMAT) so that the leaf positions at the end of one map are the starting positions of the next, with total delivery time minimised and a guarantee of the resulting dose error. Sequencing each map independently makes leaf repositioning dominate the time.
- topic: MED.radiotherapy.treatment-planning-optimisation
- status: open
- detail: S1 discussion says the multi-map coupled problem is "imperative" to solve and is the subject of a second paper. Missing: an algorithm with a bound, even for one leaf pair across a sequence of maps.
- type: open problem (coupled sequencing with a guarantee)
- used: heuristic direct aperture optimisation is used in clinical planning systems
- mark: in source
- source: S1

### R: Minimising the number of aperture shapes (segments) needed to deliver a given integer-valued fluence map with a multileaf collimator is NP-hard, even for a single row of the map; minimising total beam-on time (the sum of segment weights) is solvable in polynomial time, and for a single row equals the sum of the positive increments along the row.
- topic: MED.radiotherapy.treatment-planning-optimisation
- status: proven
- detail: Baatar, Hamacher, Ehrgott, Woeginger 2005 and Engel 2005 (from memory, not verified here). Missing: approximation algorithms with provable ratios for the number of segments under real leaf constraints (interdigitation, minimum gap).
- type: complexity classification with an exact algorithm for one objective
- used: segment-reduction heuristics are standard in planning systems
- mark: own
- source: prior

### R: Fluence-map optimisation with convex objectives, mean-dose limits and maximum-dose limits is a convex quadratic or linear program that can be solved to global optimality. Dose-volume constraints (no more than a given fraction of an organ may receive more than a given dose) are nonconvex and combinatorial (a cardinality constraint on voxels): the feasibility problem is NP-complete and the optimisation problem NP-hard in general, so solving treatment plans exactly with dose-volume constraints is NP-hard.
- topic: MED.radiotherapy.treatment-planning-optimisation
- status: proven
- detail: Complexity statements as quoted in S2 (via cardinality-constrained optimisation, with the further fact that certifying a local minimum of a nonlinear function is NP-hard); S2 gives a relaxation and a partial-minimisation algorithm provably convergent to a stationary point, not a global optimum. Missing: an efficient algorithm with a provable approximation ratio on the dose-volume problem, or identification of tractable special cases (S2 cites cardinality-problem special cases).
- type: classification of a design problem into easy and hard parts
- used: all clinical optimisers solve the convex core; dose-volume limits are treated by heuristics or relaxations
- mark: in source
- source: S2

### R: A decoupled method for beam angle selection followed by fluence optimisation cannot reach the joint optimum, and the joint problem is combinatorial (choosing 14 beams out of about 1000 non-coplanar candidates gives about 10^30 subsets). Greedy column-generation and metaheuristics (genetic, particle swarm, ant colony) are used, with no approximation guarantee reported.
- topic: MED.radiotherapy.treatment-planning-optimisation
- status: open
- detail: S3 survey statement, S7 summaries (a standard-quadratic-optimisation formulation, a quantum-hybrid method with convex relaxation as a classical subroutine, deep reinforcement learning methods that state they cannot guarantee global optimality). Missing: a proof of approximation ratio for greedy beam selection (for example submodularity of the selected objective), or a certificate of the gap to the best possible angles; it is not known whether the beam-selection objective for a standard dose model is submodular.
- type: open problem (approximation guarantee for a combinatorial design step)
- used: not used outside the field
- mark: in source
- source: S3

### R: Greedy selection of a set of k items to maximise a monotone submodular coverage function achieves at least 1 minus 1/e (about 63 percent) of the best possible value, and no polynomial-time algorithm does better unless P equals NP (maximum coverage). Where a brachytherapy needle or beam-angle objective is a coverage count, this gives an approximation guarantee.
- topic: MED.radiotherapy.brachytherapy
- status: proven
- detail: Nemhauser, Wolsey, Fisher 1978 and Feige 1998 (from memory). Missing: a proof that any clinically used needle-layout or beam-orientation objective has the submodular structure; the maximum-coverage needle model in S5 is a heuristic with no ratio stated in the parts I read.
- type: approximation algorithm with matching hardness
- used: widely used outside radiotherapy (sensor placement, selection); not used for plan guarantees
- mark: own
- source: prior

### R: Pareto-surface navigation: for convex planning problems with several competing objectives, a set of pre-computed plans that approximates the Pareto surface within a prescribed error can be generated by an algorithm whose number of plans grows with the dimension and the error, and the planner can then slide among them in real time; the approximation error can be bounded using the inner and outer hull of the points computed.
- topic: MED.radiotherapy.treatment-planning-optimisation
- status: proven
- detail: Craft, Halabi, Shih, Bortfeld 2006; Rennen, Ruzika and others on approximation error (from memory, not verified here). Missing: the same for nonconvex objectives (dose-volume) with a certificate.
- type: algorithm with approximation error bound
- used: used in clinical systems (multicriteria planning in commercial planners)
- mark: own
- source: prior

### R: Minimax robust planning over a finite set of set-up and range error scenarios is a convex program (second-order cone or linear) when dose is linear in beamlet weights and each objective is convex; its solution can be overly conservative since one plan covers every scenario.
- topic: MED.radiotherapy.proton-and-particle-therapy
- status: proven
- detail: Chan and others 2006, Fredriksson and others 2011, Unkelbach and others 2009 (as cited in S4). Missing: a bound on how conservative the minimax solution is compared with the best adaptive policy.
- type: convex formulation of a design problem under uncertainty
- used: standard in proton planning systems
- mark: in source
- source: S4

### R: K-adaptability (choose K plans before the uncertainty is revealed; the best of the K is used on the day) reduces conservativeness; the min-max-min problem is NP-hard for small fixed K even for a polyhedral uncertainty set or a finite scenario set with binary variables, and the 2025 paper proves NP-hardness also for the continuous-variable problem arising in proton planning. Approximation quality improves with K, with fast approximation algorithms known when uncertainty is only in the objective, and bounds on the K that guarantee optimality exist.
- topic: MED.radiotherapy.proton-and-particle-therapy
- status: proven
- detail: Buchheim and Kurtz 2016 to 2018; Kurtz 2021 and 2024 for approximation and optimality bounds; S4 for the continuous-variable hardness proof. Missing: fast heuristics with proved guarantees for general finite scenario sets (S4 says missing); S4's heuristic needs about 15 plans for a 57-scenario set (about a quarter of the set size).
- type: hardness result plus approximation bounds for an adaptive robust design
- used: the idea (a library of plans selected per day) is used in "plan of the day" adaptive radiotherapy for bladder and cervix; not with guarantees
- mark: in source
- source: S4

### R: Open: a proof or counter-example that the K plans needed for the best worst-case target coverage across a scenario set saturate at a fraction of the scenario count in general, and a rule that gives the number of plans needed to reach a stated coverage with provable accuracy, for uncertainty arising from anatomical change, not only synthetic range and set-up scenarios.
- topic: MED.radiotherapy.adaptive-and-image-guided-radiotherapy
- status: open
- detail: S4 reports numerically a saturation near one quarter of the scenario number for five head and neck cases and lists evaluation on real daily images as future work. Missing: a general theorem.
- type: open problem with numerical evidence
- used: not used outside the field
- mark: in source
- source: S4

### R: Optimal fractionation with the linear-quadratic cell-survival model: for a spatially uniform dose the optimal schedule depends only on the ratio of the tissue sensitivity parameters of tumour and healthy tissue; when dose to the healthy organ is spatially non-uniform, the optimal schedule can use fewer, larger fractions for the high-dose part of the organ, and the optimum can be found by a convex or dynamic-programming problem under the model.
- topic: MED.radiotherapy.adaptive-and-image-guided-radiotherapy
- status: partial
- detail: Unkelbach, Craft, Salari, Ramakrishnan, Bortfeld 2013 and related (from memory, not verified here). The results depend on the model; missing: a validated model of organ tolerance (S3 of a value leaf says existing dose limits were set on static anatomy) and an accepted criterion for a constant side-effect risk per fraction, which isotoxic adaptive treatment would need.
- type: optimisation theory under a biological model
- used: informs hypofractionation research; not directly used to set clinical doses
- mark: own
- source: prior

### R: Adaptive fractionation (changing the dose of each fraction according to the anatomy seen on that day) is a stochastic dynamic programming problem whose optimal policy has threshold structure under the linear-quadratic model: deliver more dose on days when the organ at risk is favourably placed, less otherwise.
- topic: MED.radiotherapy.adaptive-and-image-guided-radiotherapy
- status: partial
- detail: From memory (adaptive fractionation work by Ruth, Bortfeld and others); I did not verify the statement of the theorem or its assumptions here. Missing: robustness of the policy to errors in the model of organ tolerance, and in the daily dose estimate.
- type: optimal policy for a sequential decision design
- used: investigated in pancreas and prostate planning studies
- mark: own
- source: prior

### R: Dose accumulation across deformed anatomy: mapping dose from a daily image to a reference image by an energy- and mass-conserving transfer (rather than interpolation of dose values) conserves total energy, and the accumulated-dose error is bounded by the registration error times the local dose gradient; deformable registration is ill-posed (not unique) so the bound is only as good as an independently known registration error.
- topic: MED.radiotherapy.adaptive-and-image-guided-radiotherapy
- status: partial
- detail: Zhong and Siebers 2009 (energy-mass congruent mapping, from memory, not verified here); the gradient bound is elementary. Missing: a computable registration error certificate per voxel, which is the stated stopping point for accurate accumulation (value V-502).
- type: conservation result and error bound for a mapping step
- used: energy-conserving mapping is in research and some planning software
- mark: own
- source: prior

### R: Deterministic dose calculation by solving the linear Boltzmann transport equation for protons: scattering decomposition into primary and scattered protons by source iteration, with Strang depth splitting and a Crank-Nicolson scheme per sub-operator, gives numerical convergence of second order in depth and energy and dose within the accuracy of Monte Carlo for tested materials and heterogeneous cases; the output has no statistical noise.
- topic: MED.radiotherapy.dose-calculation
- status: partial
- detail: S6 (Zhang and Tang 2025): convergence order shown numerically; the full efficiency comparison with Monte Carlo, the proof of convergence and stability of the scheme, and extension to many beams and clinical geometry are not done in the paper. A mature photon version exists in a commercial system (Acuros), whose accuracy claims in search summaries are empirical benchmarks against Monte Carlo (within 2 percent or 1 millimetre).
- type: algorithm with numerical convergence, proof missing
- used: photon Boltzmann solvers are in clinics; the proton version is research
- mark: in source
- source: S6

### R: Zero-variance Monte Carlo for linear transport: if the importance function (the solution of the adjoint transport equation for the detector, here the dose in a voxel) is known exactly, a Monte Carlo estimator that samples according to it has zero variance; approximating the adjoint reduces variance in practice but there is no general bound on the remaining variance for an approximate adjoint.
- topic: MED.radiotherapy.dose-calculation
- status: partial
- detail: Standard result in neutron and photon transport (weight windows and importance sampling driven by a deterministic adjoint); from memory. Missing: a bound on the variance of dose estimates in patient geometry as a function of the quality of a deterministic pre-solve, which is the natural route to "Monte Carlo accuracy in seconds" for plan updates (value V-497).
- type: exact existence result and approximation gap
- used: used in shielding and reactor physics; not routine in radiotherapy dose engines
- mark: own
- source: prior

### R: Forward-peaked limits of transport: in the limit where scattering becomes strongly forward-peaked with small energy loss, the linear Boltzmann equation converges to a Fokker-Planck equation (diffusion on the sphere of directions), and for a thin homogeneous slab this gives the Fermi-Eyges Gaussian lateral spread used in pencil-beam dose algorithms; in heterogeneous media the Fermi-Eyges approximation loses accuracy.
- topic: MED.radiotherapy.dose-calculation
- status: proven
- detail: Pomraning and Larsen asymptotics (from memory); the heterogeneity error is described in S6's introduction (pencil beam is "computationally efficient, but the accuracy is low" with heterogeneity). Missing: an error bound for the forward-peaked approximation in layered, strongly heterogeneous anatomy (lung, bone, air).
- type: asymptotic limit theorem
- used: the basis of pencil-beam dose algorithms in proton planning
- mark: own
- source: prior

### R: Brachytherapy dwell-time optimisation for a fixed set of catheters or needles is a linear program that is solved to optimality in seconds; joint optimisation of catheter positions and dwell times for the prostate is a mixed-integer linear or quadratic program that modern solvers solve to proven optimality in minutes for the tested sizes, and gives a guarantee of meeting the dosimetric criteria if any plan can.
- topic: MED.radiotherapy.brachytherapy
- status: proven
- detail: Gorissen, Hammer and others 2014 (search summary of 1408.2746, S7), Alterovitz and others 2006 linear programming with penalty costs (as cited in S5). Missing: scaling guarantees to larger implants and the use of tissue-aware dose kernels, whose computation time is the limit for brachytherapy plans.
- type: exact algorithm (linear and mixed-integer programs)
- used: used in clinical HDR prostate planning systems
- mark: in source
- source: S7

### R: Needle placement for HDR skin brachytherapy with free (non-parallel) needles in a 3D-printed mask is a mixed-integer nonlinear problem; the fixed-needle model is solved to global optimality but is slower and gives average plans, while the free-needle maximum-coverage and clustering models are heuristic, produce more homogeneous plans than the clinical plan on one case, and the fastest (clustering) has no stated guarantee.
- topic: MED.radiotherapy.brachytherapy
- status: open
- detail: S5 (2025), one case study, formulations read only in outline. Missing: an algorithm with a proved bound on dose homogeneity versus the best possible needle layout, run on more than one case.
- type: open problem (design with a proof of near-optimality)
- used: not used outside the field
- mark: in source
- source: S5

### R: Tissue-aware brachytherapy dose in the time of the water-only formula: the standard AAPM TG-43 formalism assumes a homogeneous water medium and a pointwise superposition of source kernels; model-based algorithms (Monte Carlo, grid-based Boltzmann solvers) account for tissue and applicators but take hours in some cases. A guaranteed fast correction (a provable bound on the error between the water-only dose and the heterogeneous dose from source and tissue geometry) is not known.
- topic: MED.radiotherapy.dose-calculation
- status: open
- detail: From memory of Task Group 186 and the discussion in S5's reference list (TG-186 report is cited there); no result checked. Missing: an error bound or a fast corrected superposition with provable accuracy.
- type: open problem (error bound for a fast approximation)
- used: not used outside the field
- mark: own
- source: S5

### R: Spatially fractionated (lattice or grid) radiotherapy asks for the placement of high-dose vertices in a tumour so that peak and valley doses meet targets; as a geometric design problem it resembles packing spheres of a given radius within a region with a minimum spacing, for which exact optima are known only in a few dimensions and for regions that are lattice-shaped, and general region-shaped packings are solved by heuristics.
- topic: MED.radiotherapy.treatment-planning-optimisation
- status: open
- detail: From memory; the connection to packing is my own (value V-493 lists an alternating direction method of multipliers approach for vertex placement). Missing: a guarantee on peak-to-valley ratio for a vertex placement in an arbitrary tumour shape.
- type: open problem (geometric design)
- used: not used outside the field
- mark: own
- source: prior

### R: Ordering energy layers in scanned proton therapy so as to minimise total energy-switching time is a travelling-salesman-like sequencing problem on layers (with the constraint of switching up faster than down on many machines), and for arcs the problem couples layer order with gantry angle; heuristics reduce delivery time, exact or approximation guarantees under realistic switching costs are not known.
- topic: MED.radiotherapy.proton-and-particle-therapy
- status: open
- detail: From memory; the machine switching-time constraint (about 100 milliseconds per layer) is quoted in the value list for dynamic arcs (V-504). Missing: an algorithm with a proved ratio for arc sequencing.
- type: open problem (sequencing with a bound)
- used: heuristics are in planning research
- mark: own
- source: prior

## Link hints
- Zero-variance Monte Carlo with V-497: adjoint-driven variance reduction from a deterministic proton transport solve is the route to Monte Carlo accuracy in seconds; the missing piece is a variance bound.
- Deterministic Boltzmann proton solver with V-497: noise-free dose with convergence proof is what real-time adaptive replanning needs.
- Dose-volume NP-hardness and stationarity with V-492: a plan whose beam angles and dose-volume limits are optimised jointly needs an approximation ratio that is not known.
- Greedy submodular selection with V-501: automatic needle layout would have a 63 percent guarantee if its objective is submodular, which is not checked.
- Joint catheter and dwell MILP with V-498: exact optimisation exists for dwell times, the speed limit is the tissue-aware dose kernel.
- Heterogeneity error bound with V-498: fast corrected TG-43 with provable error.
- K-adaptability bounds with V-503: a small library of plans for isotoxic daily adaptation, with a proven number of plans.
- Energy-mass conserving mapping with V-502: registration error certificate would make accumulation accurate.
- Optimal and adaptive fractionation with V-503: gives the policy structure for a constant side-effect risk per day.
- Energy layer sequencing with V-504: arcs need layer ordering with a bound on switching time.
- Packing view of vertex placement with V-493: geometric guarantees on peak to valley.
- Finite-speed leaf trajectories with V-504: delivery time for arcs depends on the same coupled problem.
- Hallucination ceiling for tomography (from MED.imaging note) with V-480: few-view CT with a provable no-invention bound uses the kernel-diameter statement.

## Impressions
The most transferable are the hardness classifications (dose-volume constraints and number of segments), because they tell a worker which part of a planning pipeline can ever have a global guarantee, and the structure "fix the discrete choice, then solve a convex program" (needles then dwell times; angles then fluence), which has a clean open question: when does the greedy choice have an approximation ratio. The adjoint zero-variance fact is a proven result not used in radiotherapy dose engines. Delivery with finite leaf speed and arc sequencing look genuinely open and are the kind of statement a prover could be asked for (a bound on delivery error as a function of time). Most of this unit's papers are numerical; proofs are scarce, and most of my best statements are from memory and not checked.

## Not covered
Radiobiology models beyond the linear-quadratic, FLASH mechanism, treatment verification and quality assurance (gamma index theory), image-guidance geometry, motion management and tracking, machine-learning dose prediction, magnetic-resonance-guided planning, shielding and accelerator design (see PHYS.particle).
