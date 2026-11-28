# AGRI.engineering: Agricultural engineering and precision farming (result pass)

## Before reading
Agricultural engineering has little theory of its own; it borrows. Its results are mostly statements from statistics, operations research, control and robotics, applied to fields, crops and farm machines. The useful ones fall into these groups. Exact identities about the value of information (what variable-rate application can possibly gain over a uniform rate, in terms of the spread of the best rate across the field). Algorithms with proved guarantees that a farm uses without knowing it (sensor placement by greedy submodular selection, partition of a field among a fleet of robots with a 4-approximation, newsvendor and supply-contract formulas, constrained decision processes for safe learning). Constructions for machines (shortest paths for car-like vehicles, flat trailer systems, grasp closure counts). Physical floors on cost (minimum photons per unit of plant mass, hence a floor on indoor-farm electricity). And open guarantee gaps that are the same shape as in other fields: a crop model that holds in a new region or year, a greenhouse controller that keeps constraints while it learns from few seasons, a multi-robot fleet that finishes in provable time. Before reading I wrote the leaves I could think of from memory by topic. Note on method: the shared web-search budget ran out before this unit, so I could not search. I read pages whose addresses I already had from the earlier value pass on this subfield (notes/AGRI.engineering.value2.md) and from the reference lists of pages that opened, so the sources are fewer and more tied to the earlier pass than in the first units. Leaves marked "own" are recollection and unverified.

## Sources
- S1 | https://arxiv.org/html/2503.21640 | read in full: no (abstract, introduction, section 4 "Practical Challenges" in full, section 7 conclusion; skipped the survey of methods and the competition write-up) | survey of learning-based decision systems for greenhouse control, Liu, Choi and Liu | new leaves: 3
- S2 | https://arxiv.org/pdf/2207.10457 | read in full: no (abstract, the section roadmap and the conclusions; skipped the technical sections on detection, navigation and manipulation) | review of ground agricultural robots with a focus on harvesting | new leaves: 2
- S3 | https://arxiv.org/html/2606.31661 | read in full: no (abstract, the first paragraphs of the introduction, and the discussion and conclusion; skipped methods and proofs) | sequential screening with hierarchical refinement for nitrogen fertilizer recommendations in multi-site trials | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13568411/fullTextXML | read in full: no (abstract and the first part of section 6 on challenges, including the first two of three barriers; skipped sections 2 to 5) | review of perception-driven multi-robot coordination and logistics in unstructured farm settings (Zhang et al., 2026) | new leaves: 2
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8388655/fullTextXML | read in full: no (abstract and conclusions only) | brief review of precision agriculture for crops and livestock | new leaves: 0
- S6 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12154566/fullTextXML | read in full: no (abstract and introduction) | spectral light treatments in a vertical hydroponic-aeroponic system for radishes and turnips, powered by agrivoltaics | new leaves: 1
- S7 | the source list of notes/AGRI.engineering.value2.md (yield model failures on unseen years, greenhouse challenge reports, variable-rate benefit studies) | read in full: no (not re-opened; used only as the record of what the earlier pass found) | context for the leaves on distribution shift and paying back | new leaves: 1

## Result leaves
### R: Exact value of variable-rate application: if the profit response at each location is quadratic in the applied rate with the same curvature c at every location, then the profit lost by applying the best uniform rate rather than each location's own best rate equals (c/2) times the variance of the locally optimal rates across the field; a variable-rate recommendation with estimation error variance s squared in the local optimum recovers the gain only if s squared is below that variance, and in general the net gain is (c/2) times (variance of local optima minus s squared)
- topic: AGRI.engineering.precision-agriculture-and-variable-rate
- status: proven
- detail: Derived by me from the quadratic profit function pi_i(x) = pi_i* minus (c/2)(x minus x_i*)^2; elementary, not found in a page. It states exactly what V-366 asks to be shown ("a result shown to pay back"): variable rate pays only when the spatial spread of optimal rates exceeds the error of estimating them. Missing: the version for unequal curvature, for plateau (not quadratic) responses, and with the cost of the machinery. The value-pass record (S7) says that one USDA study found about 1.1 percent profit gain.
- type: exact identity for the value of information
- used: not used in this form
- mark: own
- source: S7

### R: Sequential screening with a safety guarantee for fertiliser recommendations: in multi-site trials with several nitrogen regimes, first screen out clearly inferior regimes at the state level with a guarantee that a near-optimal regime is not discarded (screening safety), then pick among survivors at each site by empirical mean yield; the estimators have proved asymptotic properties
- topic: AGRI.engineering.precision-agriculture-and-variable-rate
- status: partial
- detail: S3 (2026). On 49 site-years of corn data, no single regime is best within a state; the most common recommendation covers only a third to a half of decision units; the method gives lower nitrogen with competitive yield. The authors state limits: only three seasons of temporal information, weather and soil not used in the procedure, and economics not included in the screening criterion. A page overturned a belief of mine: I had assumed one regional recommendation was near-optimal for most sites; S3's data say not. Missing: finite-sample guarantees (the stated ones are asymptotic) and covariate-dependent guarantees.
- type: selection procedure with a guarantee
- used: research
- mark: in source
- source: S3

### R: Near-flat optimum: for typical nitrogen response curves (quadratic or quadratic-plateau) the response is flat near the optimum, so many fertiliser choices are statistically indistinguishable from the best; any procedure that returns a single best estimate therefore returns a noisy choice, and a set-valued recommendation (all choices within a tolerance of the best) is the right output
- topic: AGRI.engineering.precision-agriculture-and-variable-rate
- status: partial
- detail: Stated in S3's abstract and introduction (flat response; economic optimum rate defined where marginal yield value equals marginal cost). The statistical statement (confidence set for the economic optimum rate with proved coverage when the model is a quadratic-plateau with a kink) is a gap I believe exists; I did not verify it in a source.
- type: structure of an estimation problem
- used: used implicitly
- mark: in source
- source: S3

### R: Sensor placement for field sampling: for a Gaussian-process model of a soil or crop variable, choosing k locations to maximise the mutual information with the unmeasured locations is NP-hard, but the greedy algorithm achieves at least 1 minus 1/e of the optimum (the objective is monotone submodular under a mild condition on the discretisation)
- topic: AGRI.engineering.precision-agriculture-and-variable-rate
- status: proven
- detail: Krause, Singh and Guestrin (2008), from memory. Missing: guarantees when the covariance model is learnt from the same data, for nonstationary fields and for robots that must travel between sampling points (path constraints).
- type: approximation guarantee for a sensing design
- used: used in environmental monitoring research
- mark: own
- source: prior

### R: Domain shift in yield and stress models: if a model trained at source locations and years is applied to a new region or year, its target error is bounded by its source error plus a divergence between the input distributions of source and target plus the error of the best single model for both; without a bound on that divergence no guarantee transfers
- topic: AGRI.engineering.remote-sensing-for-agriculture
- status: partial
- detail: Ben-David, Blitzer, Crammer, Kulesza, Pereira and Vaughan (2010), from memory. Conformal prediction with reweighting handles covariate shift when the likelihood ratio is known (Tibshirani and colleagues, 2019); the general method is held as RP-355. S7 records that yield models fail on unseen years and regions (not re-read). Missing: a certified bound for crop models on weather-year shift, where the shift is in the relation between inputs and yield, not only in the inputs.
- type: transfer bound with divergence term
- used: not used for crops
- mark: own
- source: S7

### R: Linear spectral unmixing is identifiable: if each material (crop, soil, residue) has a pure pixel in the image, or the abundances are sufficiently scattered in the simplex, then the endmember spectra and abundances are recovered exactly from noise-free mixed pixels by minimum-volume simplex methods
- topic: AGRI.engineering.remote-sensing-for-agriculture
- status: proven
- detail: Craig (1994) and the pure-pixel family; Lin, Chi, Ma and Li (2015) for the identifiability condition, from memory. Missing: error bounds with noise and with non-linear mixing (leaf canopy multiple scattering), which is the case in crops.
- type: identifiability under a geometric condition
- used: used in hyperspectral analysis
- mark: own
- source: prior

### R: Radiative-transfer inversion is ill-posed: retrieving leaf area index and chlorophyll content from canopy reflectance by inverting a model such as PROSAIL has many parameter sets that give near-identical spectra, so estimates need regularisation by priors, and the resulting error depends on the prior
- topic: AGRI.engineering.remote-sensing-for-agriculture
- status: partial
- detail: Combal and colleagues (2003), from memory. Missing: an identifiability result for the canopy model and a bound on the retrieval error given the sensor's band set.
- type: ill-posedness with unknown error bound
- used: used in operational retrievals
- mark: own
- source: prior

### R: Min-max tree cover: partitioning the edges of a graph into k trees (tours after doubling) to minimise the longest tour has a polynomial-time 4-approximation (Even, Garg, Koenemann, Ravi and Sinha, 2004), usable to divide a field graph among k machines so that the longest route is within a constant of the best
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- status: proven
- detail: From memory. Missing: a guarantee with machine capacities (tank, battery, load), with turning cost and non-uniform speeds, with online arrival of obstacles, and no common protocol across brands (the gap named for V-363); S4 reports that research is shifting from centralised operations research to decentralised multi-agent learning without such guarantees.
- type: approximation guarantee for fleet partition
- used: used in coverage planning research
- mark: own
- source: S4

### R: Decentralised fleet allocation with a proved bound: a rule that assigns rows or picking tasks to many machines using only local information, finishes the field within a stated factor of the optimum, and never produces deadlock or collision at headlands and gates
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- status: open
- detail: S4 states that scheduling research has moved to multi-agent reinforcement learning, that the "sim-to-real" gap is rarely quantified (the reviews "systematically fail to provide strict quantitative analyses"), and that models are too heavy for edge computing. Missing: the rule and the proof; related held leaves cover local rules for coverage or gathering (RP-084) but not harvest-and-transport with unloading.
- type: decentralised guarantee gap
- used: not used
- mark: in source
- source: S4

### R: Shortest paths for car-like vehicles: the shortest path between two poses for a vehicle with a minimum turning radius that moves only forward is one of six words of arcs and straight lines (Dubins, 1957); with reversing the shortest paths are one of a list of 48 types (Reeds and Shepp, 1990)
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- status: proven
- detail: Dubins (1957), Reeds and Shepp (1990), from memory (the counts are as I remember them). Missing: shortest or provably near-shortest headland turns for a tractor pulling an implement, where the constraint set is larger.
- type: closed-form shortest paths
- used: used in field-turn planning
- mark: own
- source: prior

### R: Differential flatness of trailer systems: a vehicle pulling n trailers hitched at the axle centres is differentially flat with flat output the position of the last trailer, so any smooth trajectory of the last trailer can be followed exactly by computing the inputs from derivatives; with off-axle hitches the system is not flat in general
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- status: proven
- detail: Rouchon, Fliess, Levine and Martin (1993) and Sordalen (1993), from memory; the off-axle statement is my understanding and unverified. Missing: planning with the hitch offset and slip on soil, as in real implements.
- type: exact trajectory design
- used: used in articulated vehicle control research
- mark: own
- source: prior

### R: Form closure and force closure: a planar object can be immobilised by form closure with 4 contacts and a spatial object with 7 (Mishra, Schwartz and Sharir 1987), and with frictional contacts force closure needs 3 contacts in the plane and 4 in space; force-closure grasps can be computed by a linear program on the contact wrenches
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- status: proven
- detail: From memory. S2 notes that nearly all harvesting robots use a single arm that both grasps and detaches, and that a bimanual approach (one arm grasps, one cuts the stem) is explored only in one project. Missing: a grasp guarantee for deformable, occluded, bruise-prone fruit under visual uncertainty (V-362 and V-126 ask for a known failure rate).
- type: counting and computation result for grasps
- used: used in grasp planning
- mark: own
- source: S2

### R: Occlusion-aware perception for harvesting: a planner that chooses camera or arm poses (next best view) to maximise the information gained about hidden fruit, with a provable fraction of the optimal information by greedy selection when the information measure is submodular
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- status: open
- detail: S2 lists crop occlusion by leaves and branches, colour blending with background and changing light as the reported open perception problems. The submodular greedy guarantee is known for the abstract selection problem (see the sensor placement leaf); whether next-best-view for fruit meets the condition, and with what error, is my own hypothesis.
- type: approximation guarantee for active perception
- used: not used
- mark: in source
- source: S2

### R: Constrained decision processes: for a Markov decision process with expected-cost constraints, an optimal policy exists among stationary randomised policies and is found by a linear program over occupation measures; learning algorithms with approximate monotone improvement under constraints exist, but violation during exploration is not excluded
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- status: partial
- detail: Altman (1999) for the linear program and structure; trust-region constrained policy optimisation (Achiam and colleagues, 2017), from memory. S1 section 4.2 says safety constraints (irreversible crop damage, facility destruction) must be built in as constrained optimisation, and section 4.3 notes that slow growth gives delayed rewards and scarce data. Missing: a safe-learning method with a proved bound on the number of constraint violations over a season for a greenhouse with a slowly varying plant state.
- type: structure of constrained optimal policies, gap in safe learning
- used: used in research controllers
- mark: in source
- source: S1

### R: Greenhouse control with a crop model has structure given by optimal control theory: with a photosynthesis response that saturates in light and CO2 and a cost of heating and enrichment, the optimal policy on a season horizon follows a rule of switching between full and no enrichment with possible singular arcs; it depends on the crop model's parameters, which S1 says cannot be learnt exactly because the state space of real greenhouses is too large and simulators differ from reality (the sim-to-real gap)
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- status: partial
- detail: From memory of van Straten and colleagues (book on optimal control of greenhouse cultivation, 2010) for the optimal-control structure; the sim-to-real and state-space statements are from S1 section 4.1. Missing: a controller whose performance relative to the best expert grower is bounded for a crop model that is only approximately known, since V-365 asks for no per-greenhouse tuning.
- type: structure of the optimal policy, with gap
- used: used in research and in the Autonomous Greenhouse Challenge
- mark: in source
- source: S1

### R: Photon floor for indoor farming: if plants need at least about 8 to 10 photons of photosynthetically active radiation per carbon dioxide molecule fixed (the quantum requirement), then 1 kilogram of dry plant matter (about 33 moles of carbon as carbohydrate) needs at least about 270 to 330 moles of photons; at an efficacy of 2.5 to 3 micromoles per joule this is about 25 to 35 kilowatt-hours per kilogram of dry matter, or about 1.3 to 1.8 kilowatt-hours per kilogram of fresh lettuce at 95 percent water, as a floor with no losses
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- status: proven
- detail: My own calculation from the Emerson quantum requirement (from memory) and typical light-emitting-diode efficacy; the arithmetic and the quantum requirement are not verified in a page. S6 states that reduction of LED energy use is the main concern in an agrivoltaic indoor farm and that light recipes (red, white, full spectrum) change normalised yield, and that red light was preferred by both radish and turnip cultivars. Missing: the real total (heating, cooling, pumping, imperfect canopy absorption) and a bound that includes the daily light integral response.
- type: physical lower bound on cost
- used: not used in this form
- mark: own
- source: S6

### R: Load shifting of lighting: if growth depends on the daily integral of light (with saturation above a limit on instantaneous light), then minimum-cost lighting schedules are linear programs whose optimum fills the cheapest hours up to the saturation limit, and the electricity bill can be reduced without yield loss within the range where the integral model holds
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- status: partial
- detail: My own statement; the daily-integral response is widely used in the greenhouse literature (from memory). The earlier pass cites a paper on shifting plant lighting load. Missing: where the daily-integral model fails (photoperiod-sensitive crops, light-dark cycle effects) and a proof of a bound with stochastic electricity prices.
- type: structure of optimal lighting schedule
- used: used in some commercial schedules
- mark: own
- source: S7

### R: Single-period crop planning: with uncertain demand or price, the planted quantity maximising expected profit is the quantile of the demand distribution at the critical ratio (p minus c) divided by (p minus s) (newsvendor result); a buyback or revenue-sharing contract between grower and buyer can make the two parties' joint optimum coincide with the planting quantity, and any split of the profit
- topic: AGRI.engineering.farm-planning-and-supply-contracts
- status: proven
- detail: Arrow, Harris and Marschak (1951) for the quantile result; Cachon (2003) for coordination by buyback and revenue-sharing contracts, from memory. Missing: multi-crop, multi-period plans with weather-driven yield risk correlated across crops, and contracts with partial information, which is V-368's setting.
- type: closed-form optimum and coordination result
- used: textbook
- mark: own
- source: prior

### R: Crop portfolio under risk: the mean-variance efficient frontier for the acreage shares of several crops with correlated yields and prices is computed by quadratic programming, and minimising conditional value at risk (the average of the worst tail) is a linear program with a convex dual certificate
- topic: AGRI.engineering.farm-planning-and-supply-contracts
- status: proven
- detail: Markowitz (1952); Rockafellar and Uryasev (2000), from memory. Missing: an a priori guarantee that the computed plan is near-best for the true unknown joint distribution of weather and price (the held leaf RP-296 gives a guarantee for Wasserstein ambiguity sets, not tied to crop data), and a model of weather dependence over years.
- type: convex optimisation structure
- used: used in agricultural economics
- mark: own
- source: prior

## Link hints
- Value-of-information identity with V-366: tells a farmer, field by field, when a variable rate pays back, in terms of spread of optimal rates against estimation error.
- Sequential screening and near-flat optimum with V-366: recommendations as sets with guarantees.
- Domain-shift transfer bound with V-367: a yield model trained in few places that works in new regions and years needs a bound on shift.
- Spectral unmixing identifiability with V-367: crop-type mixtures in remote sensing.
- Sensor placement greedy bound with V-366: where to sample the field.
- Tree cover 4-approximation with V-363: a fleet of small farm machines dividing field work across brands.
- Decentralised fleet allocation gap with V-124: teams of simple robots with a proved completion time.
- Grasp closure results and occlusion-aware planning with V-362: harvesting robot as fast and gentle as a person on unmodified crops; V-126: manipulation with known failure rate.
- Constrained decision processes with V-365: greenhouse controller that beats expert growers without tuning, with constraints held while learning.
- Constrained decision processes with V-225: fleets of learning agents with hard safety constraints.
- Photon floor with V-364: indoor farms that pay without cheap power.
- Load-shifting of lighting with V-364: indoor farms relying less on cheap power.
- Newsvendor coordination with V-368: a planting and contracting plan near-best under weather and price risk.
- Crop portfolio with V-368 and V-162: planning under uncertainty with computed risk bounds.
- Flat trailer systems and shortest paths with V-363: headland turns for autonomous implements.

## Impressions
The most transferable pieces are exact identities and bounds about value of information (the variable-rate identity) and about physical floors (photons per kilogram), because they tell a builder what is worth attempting before any field trial. Everything about learning in farms (greenhouse policies, yield models, fleets) hits the same missing item: a guarantee in a setting with few samples, slow feedback and a shift between years. I did not find any theorem that is specific to farms; the field imports. A page overturned my belief on regional nitrogen recommendations. The sources for this unit are the weakest because search was unavailable.

## Not covered
Irrigation hydraulics and scheduling, soil mechanics and tillage, grain storage and drying, livestock engineering, agricultural drones for spraying (spray drift), phenotyping, post-harvest cold chain, agrivoltaics layout, biogas and farm energy, animal welfare sensing.
