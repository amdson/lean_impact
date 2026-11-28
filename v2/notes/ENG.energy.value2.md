# ENG.energy: Energy resources and nuclear engineering (value pass)

## Before reading
This subfield designs, builds and runs the machines and networks that turn primary resources into delivered energy: nuclear reactors and their fuel cycle, wind and solar plants, dams, hydrogen plants, mines, oil and gas fields and pipelines, and the planning models that decide what to build. Money lies in capital cost and construction time (reactors, offshore wind), in energy lost to avoidable interactions (wake losses between wind turbines, mismatch in solar arrays), in licensing time, in plant availability, and in the quality of investment decisions worth trillions over decades. Stalled or laboratory-only capabilities I could think of before searching, by topic: (nuclear reactor design) licensing a new reactor from a computed safety case instead of years of test campaigns; molten salt and other liquid-fuel reactors whose fuel chemistry makes licensing hard; fusion plants, where the coil, plasma, blanket and fuel-breeding design interact; load-following reactors paired with renewables; small modular reactors whose cost promise has not been met; (fuel cycle and waste) a repository whose long-term safety is shown by model rather than by argument; (wind) farms steered as one machine so downstream turbines are not starved, floating farm layouts; airborne and other novel wind concepts; (solar) perovskite and tandem modules that fail in the field; solar thermal plants with storage that underperformed; (hydropower) coordinated operation of whole river basins; (hydrogen) electrolyzers that survive intermittent renewable power, hydrogen networks, hydrogen storage in rock; (mining) fully autonomous underground fleets, ore-body models that pick the extraction sequence with a guarantee; (energy system planning) planning models that treat uncertainty, storage, gas and hydrogen coupling honestly rather than by scenarios, and coordinated gas and electricity operation.

## Sources
- S1 | https://wes.copernicus.org/articles/7/2271/2022/ (Meyers et al. 2022, wind farm flow control review) | read in full: yes (all but the last ~33,000 characters, which are references) | Gains are smaller than first predicted and depend on atmosphere; models of wake response to steering are uncertain; field gains are hard to show as statistically significant; full-scale testing "is simply not possible"; control is still open-loop on offline-calibrated steady models; farm layout and control are not designed together. Mostly modelling and validation (design question), plus atmospheric physics. | new leaves: 2
- S2 | https://ar5iv.labs.arxiv.org/html/2006.07598 (expert elicitation on wind farm control, 50+ stakeholders) | read in full: yes | Lack of validation is the main barrier (78% agree there are no standard validation tools); only 21% think control theory is mature; 1% annual energy gain is the threshold to justify use; load evaluation tools lacking. Mostly design and methodology, not physics. | new leaves: 1
- S3 | https://www.nationalacademies.org/read/29142/chapter/4 (National Academies workshop, new nuclear development) | read in full: yes | Slow licensing with repeated requests for information, crowded field with uncertainty about which designs succeed, untested fuels, no high-assay low-enriched uranium supply, high costs, inexperienced construction vendors. The speakers did not discuss modelling. Mixed: licensing process and fuel qualification are largely design-and-evidence questions; supply chain is not. | new leaves: 2
- S4 | https://arxiv.org/html/2604.10795v1 (Khorramfar et al. 2026 survey, optimization under uncertainty for energy planning) | read in full: yes (all but ~22,000 trailing characters, references) | Models large and non-convex; many tools still deterministic with scenario enumeration; endogenous uncertainty, tail risk and cascading failure, storage, gas and hydrogen coupling, construction delays are poorly modelled; "systematic evidence" that added fidelity improves decisions is scarce. Design and algorithm questions. | new leaves: 2
- S5 | https://hatch.com/About-Us/Publications/Blogs/2024/07/Challenges-and-opportunities-for-the-adoption-of-autonomous-hauling-trucks-in-mining | read in full: yes | Autonomous haul trucks stop when people or equipment enter a safety zone, stop for unmapped boulders, run slower than manned trucks, retrofits are hard, plus costs and culture. Part software and design, part organisation. | new leaves: 1
- S6 | web search summaries only (fusion roadmap commentary, MSR licensing, electrolyzer degradation reviews, geothermal and storage) | read in full: no | Fusion: plasma stability, materials, tritium, plant integration; electrolyzers: performance, durability and cost interlinked, intermittent-operation data missing; enhanced geothermal: subsurface uncertainty and water loss deter financing. | new leaves: 3

## Value leaves
### V: Wind farms that run as one controlled machine, steering wakes so downstream turbines gain more than upstream ones lose, with gains that reliably appear in the field
- topic: ENG.energy.wind-energy
- wants: wind farm owners and operators, grid operators
- state: works at toy scale
- worth: wake losses are typically 10 to 20 percent of annual output of large farms (Meyers et al., S1, order of magnitude); 1% energy gain is the stated threshold for adoption (S2); across a global installed base near 1 terawatt this is tens of billions of dollars of electricity per year (speculative on the global total).
- model: fitted (wake models are calibrated to data and break under changing atmosphere)
- obstacles: authors of S1 attribute failure to the wake-model fidelity and to the lack of a closed-loop controller built on a dynamic farm model (design question); S2 respondents attribute it to missing validation standards (methodology); atmospheric stratification and veer effects are physics but are named as "much less studied" in S1. Receding-horizon control on high-fidelity flow models is "too large for practical application" (S1, design/algorithm).
- practice: wake steering sold commercially as an open-loop add-on; field trials show gains and losses depending on inflow; statistical significance hard to show.
- math: a reduced wake model with proved error bounds under varying inflow, plus a feedback controller with a stability and no-loss guarantee, would remove the need for per-site tuning.
- mark: in source
- source: S1, S2

### V: Wind farm layout and control designed together so turbines can be packed densely, rather than spaced widely and tuned afterward
- topic: ENG.energy.wind-energy
- wants: developers of offshore wind, where seabed and grid connection cost dominate
- state: works at toy scale
- worth: speculative: if denser layouts cut cable and foundation cost per megawatt by even a few percent on a market of roughly 100 billion dollars per year of new offshore wind investment, that is billions per year.
- model: designed
- obstacles: each optimization step of joint layout-and-control design is "computationally intensive" (S1, design/algorithm); structural load effects of steering are not validated (S1, S2; experiment and design).
- practice: layouts optimized assuming no control; control tuned later.
- math: a design-time calculus of wake interaction that makes joint layout and control a tractable (convex or decomposable) problem.
- mark: in source
- source: S1

### V: A new reactor design licensed from a computed, checked safety case instead of years of test campaigns and rounds of regulator questions
- topic: REG-03
- wants: reactor vendors, regulators, utilities
- state: stalled
- worth: new-build nuclear costs run in the billions of dollars per gigawatt and delays cost on the order of a million dollars per day per large plant in financing alone (rough, common estimate, unsourced here); a shorter licensing path is speculative but potentially tens of billions across a fleet programme.
- model: designed (reactor physics and thermal-hydraulic codes are design models, but the safety case rests on test evidence and judgment)
- obstacles: S3 speakers: licensing "will still take years", slowed by "Requests for Additional Information", novel designs have "construction, licensing, and regulatory hurdles", fuels "not fully tested or approved" (process and evidence: design question about what counts as proof). NRC issued a gaps-and-challenges report on molten salt fuel qualification in 2024 (S6 search).
- practice: test reactors, long qualification campaigns, expert review.
- math: error-certified multi-physics reactor simulation, with verified bounds on the quantities regulators ask about, tied to a formal safety argument.
- mark: in source
- source: S3, S6

### V: Liquid-fuel (molten salt) reactors whose fuel chemistry, corrosion and heat behaviour are predicted by model well enough to license
- topic: ENG.energy.nuclear-reactor-physics-and-design
- wants: reactor vendors, industrial heat users
- state: stalled
- worth: speculative: high-temperature heat for industry and passive safety are the selling points; one expert estimate that fewer than 20 people in North America have deep experience with the technology (S6) shows how little accumulated test evidence exists, so predictive models would substitute for decades of experience.
- model: fitted (salt thermochemistry and corrosion are fitted to few experiments)
- obstacles: MSRs are "even less mature" than other novel designs (Union of Concerned Scientists, via S6); regulators note missing precedent and fuel qualification gaps (S3, S6); mostly experiment and evidence, with a design component in coupled neutronics-flow-chemistry models.
- practice: small research reactors (a construction permit issued 2024), pre-licensing reviews; much stays at vendor design review stage.
- math: coupled multi-physics models with proved convergence and error control across fuel flow, neutronics and chemistry.
- mark: in source
- source: S3, S6

### V: A fusion power plant design in which the coils, plasma, breeding blanket, heat extraction and maintenance are shown consistent before building
- topic: ENG.energy.nuclear-reactor-physics-and-design
- wants: fusion developers, public funders, future grid
- state: stalled
- worth: speculative: success would supply firm carbon-free power at global scale; private developers have raised on the order of ten billion dollars.
- model: designed (plant systems codes) with fitted plasma components
- obstacles: commentators list plasma stability, materials under radiation, tritium supply and breeding, and the integration of many subsystems (S6 search, journalism and a DOE roadmap I did not read in full); plasma instability is physics, tritium breeding balance and subsystem integration are design.
- practice: systems codes with margins, then experiments; each device is a one-off.
- math: stellarator coil and field design (finding coils that produce a given confining field at buildable complexity) and tritium-balance feasibility proofs are concrete targets.
- mark: own
- source: S6

### V: Hydrogen plants whose electrolyzers survive wind and solar power's on-off operation for the planned lifetime
- topic: ENG.energy.hydrogen-production-and-storage
- wants: green hydrogen producers, fertilizer and steel makers
- state: works at toy scale
- worth: Hydrogen Europe target to cut hydrogen from 5 to 8 down to under 3 per kilogram by 2030 (S6 search); global hydrogen demand is about 100 million tonnes per year, so one dollar per kilogram is on the order of 100 billion dollars per year.
- model: fitted
- obstacles: reviews cite a "trio" of performance, durability and cost; degradation under changing voltage and temperature; "more long-term testing is needed, especially in intermittent operation" (EPRI, via S6). Largely materials physics and experiment; operating-schedule design is a design question.
- practice: accelerated tests, derating, over-sizing.
- math: control laws for load schedules with a proved wear bound; unlikely to help the materials physics.
- mark: in source
- source: S6

### V: Planning models that give investment advice trusted under uncertainty, covering storage, gas and hydrogen coupling, build delays and rare cascading failures
- topic: ENG.energy.energy-system-planning
- wants: utilities, regulators, transmission planners, treasuries
- state: works at cost (usable but simplified); the full capability is stalled
- worth: grid and generation investment is on the order of a trillion dollars per year globally (order of magnitude); a few percent better decisions is tens of billions per year (speculative on percentage).
- model: designed (optimization models are exact for the model; the gap is what is left out)
- obstacles: S4: models are large and non-convex; endogenous uncertainty and tail risk "unresolved"; gas and hydrogen features "none of these aspects has been considered in the literature"; fewer than a third of surveyed studies include storage; evidence that extra fidelity improves decisions "is scarce". Authors treat these as modelling and algorithm questions.
- practice: deterministic runs with scenario sensitivities, commercial tools with licences, trajectory cases.
- math: decomposition with optimality gap bounds for large non-convex stochastic investment problems; bounds on the value of added model detail.
- mark: in source
- source: S4

### V: Fully autonomous haul trucks that keep moving in mixed traffic with people and manned machines, at least as fast as human drivers
- topic: ENG.energy.mining-engineering
- wants: mine operators
- state: works at cost (surface, greenfield); underground and brownfield stalled
- worth: haulage is a large share of mine operating cost; order of 183 fleets had been installed by 2022 (S5-related search); speculative on dollars: percent-level productivity gains on a multi-hundred-billion-dollar industry.
- model: designed
- obstacles: S5: trucks stop when people or equipment enter the safety zone, stop for unmapped boulders, run slower than manned trucks; retrofits are hard. Earlier search sources add underground communication and localisation limits. Design and software questions, plus organisation.
- practice: restricted work zones, separating manned and unmanned traffic, human supervisors.
- math: a provably safe, minimally conservative interaction rule (when to stop, slow or yield) for vehicles with uncertain perception.
- mark: in source
- source: S5

### V: Enhanced geothermal plants whose reservoir behaviour and water loss are predicted well enough to finance
- topic: ENG.energy.energy-system-planning
- wants: geothermal developers, lenders, grid planners needing firm clean power
- state: works at toy scale
- worth: speculative: firm clean power in most locations; large-scale studies (Princeton, via S6) assume it could reach very large deployment if costs fall.
- model: fitted
- obstacles: subsurface uncertainty and water loss "frequently deter investment" (industry source via S6). Mostly physics and measurement; a design question in how to plan wells and stimulation under uncertainty.
- practice: pilot wells, seismic and flow testing.
- math: robust well-placement and stimulation design under uncertain fracture networks.
- mark: in source
- source: S6

### V: A nuclear plant that follows wind and solar output, ramping up and down without wearing out
- topic: ENG.energy.nuclear-reactor-physics-and-design
- wants: grid operators, nuclear plant owners
- state: works at toy scale
- worth: speculative: when renewables are abundant, baseload nuclear sells at low or negative prices; flexible operation could raise revenue several percent of a plant worth billions.
- model: designed
- obstacles: not in my sources; I believe fuel cladding stress, xenon oscillation and control-rod wear limit ramping (physics inside a design model), and licences are written for steady operation.
- practice: some European plants load-follow with operating limits set by experience.
- math: optimal control with a proved fuel-stress and xenon-stability constraint.
- mark: own
- source: prior

### V: A repository or waste-storage design whose safety over many thousands of years is shown by a validated model rather than by argument and analogy
- topic: ENG.energy.nuclear-fuel-cycle-and-waste
- wants: governments, utilities, public
- state: stalled
- worth: speculative: several countries have spent decades and tens of billions on repository programmes (US programme is unresolved); unlocking siting would remove a major barrier to nuclear.
- model: fitted
- obstacles: not read in any source; I believe the barrier is political and long-term-extrapolation (physics and social), so a mathematical result likely helps little.
- practice: performance assessment with scenario analysis; natural analogues.
- math: bounds on long-term release under parameter uncertainty; none seen decisive.
- mark: own
- source: prior

## Impressions
The strongest picture comes from wind farm control: three independent sources (a field review, an expert survey, field-trial reports) say gains were promised, shrank in the field, and that the missing piece is a controller built on a model whose error is known, plus validation methodology. It is the clearest case where the practitioners blame design and modelling rather than physics, and the object (a reduced model with a controller and a no-loss guarantee, or a joint layout-and-control design method) is something mathematics can deliver. Nuclear licensing is the highest dollar value, but its obstacles are partly institutional and supply-chain (uranium enrichment, workforce), which mathematics does not address; only the "what counts as a verified computed safety case" part is a mathematical object. Planning models are valuable and honestly algorithmic, but "better decisions" is hard to measure, which the survey itself says. Hydrogen, geothermal and waste are mostly materials, subsurface or political problems: a mathematical result would clearly not be decisive there. Surprise: in mining autonomy the named blockers are interaction rules (stopping for people and boulders) that are control-design questions with a safety guarantee.

What has the field given up on? Closed-loop dynamic wake control on high-fidelity flow models ("too large for practical application"); fully modelled uncertainty in planning. What would it build if designs could be guaranteed correct? Dense wind farms, new reactor types licensed on computed evidence. What works only with expert tuning? Wake steering per site, planning by hand-built scenarios, autonomous haulage separated from people.

## Not covered
Oil and gas fields and pipelines (IND-10, IND-19), solar thermal and photovoltaic systems, hydropower and dams, and hydrogen storage were thought about but not searched. Fusion, electrolyzer, geothermal and molten salt claims rest on search summaries, not full pages. The load-following and repository leaves are my own, with no source read. Page reads in S1 and S4 omit trailing reference text only.
