# ENG.civil: Civil and structural engineering (value pass)

## Before reading
Civil and structural engineering designs and runs the built environment: bridges and long-span structures, foundations and soil, earthquake-resistant buildings, construction projects and their schedules, roads and traffic signals, building heating and cooling, cities, offshore structures, and the digital models (building information models) that describe all of these. Its money lies in three places: the cost of building (construction is roughly 13 percent of world output and is famously slow to raise productivity), the cost of failure and deferred maintenance (bridges, levees, earthquakes), and operating cost and emissions (buildings use about 40 percent of final energy). Welfare lies in time lost in traffic, safety, and housing cost. Capabilities that were promised and stalled, topic by topic: bridges (structural health monitoring that tells an owner reliably which bridge to repair; it has been installed on showcase bridges for 30 years and almost never drives decisions); geotechnical (liquefaction and settlement prediction that improves on the standard penetration-test charts; the authors of a 2024 keynote say accuracy has "hardly improved in recent decades"); earthquake engineering (whole-building and whole-city loss prediction trusted enough to replace prescriptive code rules); construction planning (robots and automation on site, which work in factories but not in the unstructured site); transport (adaptive traffic signals whose network-wide behaviour is proven; the field has many stability proofs and almost no field tests); building energy (predictive control of heating and cooling, abandoned by Siemens and Johnson Controls); urban planning (design of a city's street and land-use pattern with guaranteed performance); offshore (floating wind foundations whose fatigue life can be certified without thousands of simulations); building information modelling (models that move between tools without losing meaning, and design automation of the kind chip design has had since the 1980s). Things done by an expert's hand: tuning HVAC control, exporting building models, reading code clauses into rules, picking reinforcement for printed concrete.

## Sources
- S1 | https://arxiv.org/pdf/2305.06380 (Lin, Tang, Sangiovanni-Vincentelli, Schiavon, Spanos, "From Electronic Design Automation to Building Design Automation") | read in full: yes | no standard input-output interfaces for building components, incompatible tools, no common performance-quantification framework, no risk assessment of "no guarantee that desired outcomes will be achieved during construction"; mostly a design (representation and standards) question, with site-specificity and one-off products as structural features | new leaves: 2
- S2 | https://arxiv.org/pdf/2411.06204 (Henze, Braun et al., "Why Has Advanced Commercial HVAC Control Not Yet Achieved Its Promise?") | read in full: yes | deployment cost (10 person-months for two floors), no proven business case, fragile savings when a data link fails, broken promises of earlier vendors, savings confused with re-commissioning; they say algorithms are not the bottleneck; mostly deployment-design and economics, not physics | new leaves: 1
- S3 | https://arxiv.org/pdf/2211.14426 (critical review of adaptive traffic signal control, reinforcement learning and predictive control) | read in full: no (read abstract, introduction, history, and the review of methods; skimmed the rest) | model-based methods "none of them has been tested in the field"; learned controllers lose guarantees when traffic shifts away from training; Markov and stationarity assumptions fail; hard to benchmark; design/modelling question | new leaves: 1
- S4 | https://www.frontiersin.org/journals/built-environment/articles/10.3389/fbuil.2022.1034020 (Raphael et al., review of concrete 3D printed structural members) | read in full: yes (all main text, reference list skipped) | tension and bending strength cannot easily be introduced in printing; reinforcement bonding failure "highly unpredictable"; models cannot capture layer pattern or defects; reinforcement choice "subjective"; complex optimised shapes hard to reinforce; mixed design and experiment | new leaves: 1
- S5 | https://www.jstage.jst.go.jp/article/jgssp/10/4/10_v10.KL-1-02/_article/-char/ja (2024 keynote on liquefaction) | read in full: no (abstract only) | "accuracy of liquefaction prediction has hardly improved in recent decades"; challenges "just beginning and yet to be resolved" | new leaves: 1
- S6 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8271940/ (Rizzo and Enshaeian, bridge health monitoring challenges) | read in full: no (blocked; search summary only) | sensor drift, link from measured quantity to damage, data interpretation; cost; mix of experiment and design | new leaves: 1
- S7 | https://www.repository.cam.ac.uk/items/a7a8a4a8-1682-40b0-96ad-8991410f1036 and search results on automated code checking | read in full: no (abstract and summaries) | only 14.75 percent regularly use IFC (the open building-data format); over half see lost attributes; rework 10 to 30 percent of coordinator effort; rule sets cannot be fully automated; permits still decided from 2D drawings | new leaves: 1
- S8 | search results on generative design and construction robotics (Journal of Building Engineering review; Davila Delgado et al. 2019) | read in full: no | design automation "primarily present in research"; optimised shapes not manufacturable; robots limited by cost, unstructured sites | new leaves: 2

## Value leaves
### V: Whole buildings designed as assemblies of components with standard interfaces and checked end to end by software before construction, as chips have been since the 1980s
- topic: ENG.civil.building-information-modelling
- wants: architects, engineers, contractors, owners; building authorities
- state: stalled
- worth: speculative: construction is about 13 percent of world output with flat productivity; any share of design rework (10 to 30 percent of coordinator effort per S7) times that base is very large
- model: designed
- obstacles: authors of S1 attribute the failure to the absence of standard input-output relationships between components, incompatible tools, no common performance metrics, and no way to bound risk that the built result matches the design (design question); site-specificity and one-off products (partly structural)
- practice: manual coordination between tools and clash detection; expert judgement; 2D drawings still decide permits
- math: a typed composition calculus for building subsystems (interface contracts with proved preservation of structural, thermal and fire properties when parts are combined)
- mark: in source
- source: S1

### V: Heating and cooling control for large buildings that saves 15 to 25 percent of energy and costs little engineering to install
- topic: ENG.civil.building-energy-and-climate-control
- wants: building owners and operators; grid operators; cities with emissions laws
- state: abandoned
- worth: 13 to 22 billion dollars per year of operating savings in the United States and 1 to 2 percent of its greenhouse emissions (S2)
- model: fitted
- obstacles: Siemens (2016) and Johnson Controls (2019) ended their efforts; the authors of S2 attribute this to unclear deployment cost (10 person-months for two floors), fragile savings when a data link fails, and savings mis-credited from re-commissioning; modelling effort named as a "well-established hurdle" (mostly design and economics, not physics)
- practice: Lawrence Berkeley engineers wrote simple reset schedules that copied much of the predictive controller's saving; re-commissioning (fixing stuck dampers, filters) gets a large share
- math: controllers with a proved fall-back guarantee when sensors or links fail; extraction of simple rules from predictive control with proved performance gap; data-driven control (DeePC) with guarantees for nonlinear equipment; generation of the model automatically from the building design model
- mark: in source
- source: S2

### V: City traffic signals that adapt to demand across a whole network, with stability proved and held when demand shifts
- topic: ENG.civil.transport-infrastructure-and-traffic-eng
- wants: city traffic departments, drivers
- state: stalled
- worth: speculative: congestion costs of order 100 billion dollars per year in the United States; adaptive control typically claims delay cuts of 10 to 25 percent where deployed
- model: designed
- obstacles: authors of S3 say predictive controllers with stability proofs "none of them has been tested in the field" because models and sensing were weak; learned controllers lose guarantees under demand shift and non-stationarity; benchmarks are not comparable (design and modelling questions); installation cost
- practice: SCOOT and SCATS (1970s designs) remain the widely deployed systems; timing plans retuned by engineers every few years; Pittsburgh's SURTRAC is a rare modern field deployment
- math: stability and delay guarantees for decentralised controllers that hold under unknown demand shift and partial sensing; certified fallback from a learned policy to max-pressure
- mark: in source
- source: S3

### V: Three-dimensionally printed concrete walls, beams and columns that carry bending and tension, designed to code
- topic: ENG.civil.construction-planning-and-scheduling
- wants: housing builders, contractors, governments facing housing shortages
- state: works at toy scale
- worth: speculative: if printing cut cost or time of structure materially, it would affect a large share of housing; today most printed work is walls or compression members only
- model: fitted
- obstacles: S4 authors say reinforcement cannot easily enter the printing process, bond failure is "highly unpredictable", models cannot capture the layered pattern and defects, and optimised shapes are hard to reinforce (a mix of design question and experiment)
- practice: post-printing rebar in hollow walls; hand-chosen reinforcement per project; load tests
- math: joint design of print path, reinforcement layout and shape with a proved strength bound that accounts for layer anisotropy; code-checkable abstraction of printed members
- mark: in source
- source: S4

### V: Predicting which soils will liquefy, and how much the ground and buildings will move, better than the standard charts
- topic: ENG.civil.geotechnical-engineering-and-foundations
- wants: owners and insurers in earthquake zones; port and lifeline operators
- state: stalled
- worth: speculative: liquefaction caused much of the damage in Christchurch (2011) and Kobe; better prediction would cut over-design and retrofit cost
- model: fitted
- obstacles: authors of S5 say standard penetration and cone tests have not improved accuracy "in recent decades" and need "fundamental change in thinking"; sparse event data (about one earthquake per year); mostly experiment and data, partly model form
- practice: empirical charts calibrated on case histories; machine-learning fits to sparse inventories
- math: constitutive models with proved well-posedness and identifiable parameters from a cheap test; or inference of liquefaction from seismic records with error bounds
- mark: in source
- source: S5

### V: Bridge monitoring that reliably says which bridge is damaged and how badly, without a person inspecting
- topic: ENG.civil.bridges-and-long-span-structures
- wants: highway agencies, rail operators
- state: stalled
- worth: speculative: tens of thousands of aging bridges per large country; inspection and unplanned closure costs are large
- model: fitted
- obstacles: S6 reviewers cite sensor drift, weak link between measured quantities and damage, data interpretation, cost (mixed physics and design of the inference); thirty years of showcase installations
- practice: visual inspection about every two years; load ratings by calculation; a few instrumented landmarks
- math: damage identifiability and sensor-placement guarantees with proved false-alarm and miss rates under environmental drift
- mark: in source
- source: S6

### V: Building permit approval by computer checking the design model against the code, instead of people reading 2D drawings
- topic: ENG.civil.building-information-modelling
- wants: building departments, designers, builders
- state: stalled
- worth: speculative: permitting delays add months to projects; saving a fraction of that is large for housing supply
- model: designed
- obstacles: S7 sources: rule sets cannot be generated fully automatically, only 14.75 percent of firms use the open data format regularly, over half see lost attributes, submitted models have no effect on approval (design of representation and rules; plus institutional inertia)
- practice: manual plan review; research prototypes in Singapore, Norway, New Zealand
- math: a formal specification of code clauses with proved faithful encoding and conflict detection among clauses; model exchange that provably preserves attributes
- mark: in source
- source: S7

### V: Optimised structural shapes that engineers can approve and a builder can make
- topic: ENG.civil.building-information-modelling
- wants: structural designers, fabricators, owners
- state: works at toy scale
- worth: speculative: material saving of 20 to 40 percent in individual studies; embodied carbon of structures is a large emission source
- model: designed
- obstacles: S8 sources: optimised free-form output hard to manufacture and to check against Eurocode member rules; small geometry changes cause large response changes; trust (design question)
- practice: engineers redraw an optimiser's output with standard sections by hand
- math: optimisation that outputs designs in a code-checkable member class with a built-in proof of capacity
- mark: in source
- source: S8

### V: Construction robots that work on unstructured sites and are safe to put beside workers
- topic: ENG.civil.construction-planning-and-scheduling
- wants: contractors; labour-short markets
- state: works at toy scale
- worth: speculative: construction labour is a large share of project cost
- model: designed
- obstacles: S8 surveys rank cost, return-on-investment doubt, unstructured sites, limited design input; mostly economics and environment, with a planning question: tasks must be re-sequenced as the as-built state differs from the model
- practice: bricklaying and rebar-tying robots in pilots; human crews
- math: task and motion planning on a changing as-built model with schedule and safety guarantees
- mark: in source
- source: S8

### V: Floating offshore wind foundations whose fatigue life is certified from few simulations
- topic: ENG.civil.offshore-and-coastal-structures
- wants: wind developers, regulators
- state: works at cost
- worth: speculative: the floating-to-fixed cost gap limits the deep-water resource, which is most of the world's offshore wind
- model: fitted
- obstacles: coupled wind, wave and platform motion make fatigue loads high; thousands of long simulations (fidelity versus cost trade-off); searched reviews, not read in full
- practice: many time-domain simulations with safety factors; conservative designs
- math: reduced models with proved error bounds on fatigue damage; reliability-based design with certified sampling
- mark: in source
- source: S8

### V: A city's street and land-use pattern designed so that traffic, evacuation times and emissions meet stated limits, as proved properties of the plan
- topic: ENG.civil.urban-planning
- wants: city planners, residents
- state: stalled
- worth: speculative: urban form is locked in for centuries; a plan with guarantees would steer large investments
- model: designed
- obstacles: planning uses simulation and judgement; no proved link from plan to equilibrium behaviour (design question, but behaviour of residents is outside any model)
- practice: scenario modelling, expert workshops
- math: equilibrium and robustness bounds for network design under uncertain demand
- mark: own
- source: prior

## Impressions
The strongest pattern, shared by S1, S2 and S3, is that the design side is blamed first: missing interface standards in buildings, stability proofs never carried into the field in traffic, and, for HVAC, deployment effort and fragility rather than control theory. S2 is the most candid: algorithms are not the bottleneck, deployment cost is, so a mathematical result helps only if it removes engineering effort (automatic model building, guaranteed fall-back, simple rules extracted from optimal controllers). Where the cause is economics or institutions (permits from 2D drawings, owner trust, robots on messy sites), a math result would not be decisive. Geotechnical and structural monitoring are mostly data and experiment limits, so they are weak for a mathematical object. The best match for the brief is the building design-automation leaf (typed composition with proved preserved properties), since it is a pure design-model question that chips solved with standard cells and formal verification. Surprise: practice sometimes captures most of the benefit (Berkeley engineers' reset schedules), which caps the HVAC leaf.

## Not covered
Pass-through of earthquake engineering (no stalled-capability source read), material science of concrete, tunnels, water and flood infrastructure, structural fire safety, autonomous vehicle roads, digital twins of cities. Four sources were read in full or nearly so (S1, S2, S4 in full; S3 partially); the others are abstracts and search summaries only, as marked. The ASCE and Frontiers worth numbers come from the sources named; the rest are marked speculative.
