# AGRI.engineering: Agricultural engineering (value pass)

## Before reading
Agricultural engineering designs the machines, sensors and control systems of farming: tractors and implements that apply seed, fertiliser and spray at rates that vary across a field, robots that weed and pick, satellite and drone imaging that estimates crop condition and yield, greenhouses and indoor farms whose climate is computer controlled, and the planning of what to plant and sell. Money lies in labour (harvest labour is the largest cost of many fruit and vegetable crops and workers are scarce), in inputs (fertiliser and chemical use that is wasted by uniform application) and in yield lost to weather and disease. Stalled or laboratory-only capabilities I can think of, topic by topic. Robotics: a picking robot that is as fast and gentle as a person on unmodified commercial crops; a fleet of small autonomous machines that coordinate across a farm and across makers. Precision application: spraying and fertilising by the plant, with a rule telling what rate to apply that is shown to pay back. Remote sensing: a yield or stress model trained in one region that works in another and in a new year. Controlled environments: indoor farms that are profitable (many failed on energy cost), greenhouse control that beats expert growers reliably across crops. Farm planning: planting and contracting plans that stay good under weather and price risk. What the field has given up on: general-purpose harvesting robots (it is building single-crop machines), lights-only vertical farming of staple crops, and universal yield models. What it would build if a design could be guaranteed correct beforehand: robot fleets and greenhouse controllers whose behaviour is known in advance, rather than found by months of trial. What only works when an expert tunes it: greenhouse climate setpoints, variable-rate prescriptions (zone maps), and yield-model calibration per region.

NOTE ON METHOD: the first version of this note was written with page downloads blocked (search summaries only). In a second step pages were opened with curl (arxiv, and PubMed Central full text through Europe PMC) and read (S7 to S10 below, part read stated); leaves were revised and four added. MDPI, Springer, Frontiers and Nature pages are blocked or returned nothing and were not read.

## Sources
- S1 | https://arxiv.org/pdf/2207.10457 (A Survey of Robotic Harvesting Systems and Enabling Technologies) and a Springer review (https://link.springer.com/article/10.1007/s11119-022-09913-3) | read in full: no (search summary only) | across 50 robots average success about 66 percent and about 33 seconds per fruit; success drops from 61 to 18 percent between best and commercial conditions in one case; perception under changing light, wind and overlapping fruit; crops are unstructured; mix of design and perception | new leaves: 1
- S2 | Fortune, Agritecture, Fast Company, Farmers Journal pages on vertical farm failures | read in full: no (search summary only; trade press, some authors are consultants) | energy and labour are 50 to 65 percent of operating cost; lettuce grown in California and trucked to New York cost half of vertical-farm lettuce (Cornell study cited); building cost $100 to $300+ per square foot; AeroFarms bankrupt, AppHarvest down 99 percent; mostly economics and physics of light, with some design | new leaves: 1
- S3 | https://arxiv.org/pdf/2503.21640 (Towards fully automated decision-making systems for greenhouse control), Autonomous Greenhouse Challenge reports | read in full: no (search summary only) | the first challenge's winning algorithm beat expert growers (6 percent more production, 17 percent more profit); most growers still rely on rule-based setpoints and fragmented sensor data; no study found of why uptake lags; design and data | new leaves: 1
- S4 | USDA ERS pages and Australian VRT case studies (Carberry et al. 2009), Bullock et al. 2002 | read in full: no (search summary only) | benefit not guaranteed: about 1.1 percent profit rise on corn farms in one USDA study, 1 to 22 dollars per hectare in six Australian farms, spread from loss to gain; adoption limited by uncertain returns, complexity, need to combine tools; need for reliable input-crop response models; model question | new leaves: 1
- S5 | https://arxiv.org/abs/2510.07350, https://arxiv.org/html/2604.00940v1, openreview paper on distribution shift in yield models | read in full: no (search summary only) | yield models fail on unseen years and regions (soybean error under 10 bushels per acre in some regions, over 20 in one); phenology, climate and sensor differences; ground-truth data is costly; design/data question | new leaves: 1
- S6 | https://core.ac.uk/download/373294239.pdf (Lujak, Sklar, Semet on agri-robot fleets) and Promwad article on fleet coordination | read in full: no (search summary only) | little work on scalable real-time coordination of farm robot fleets; no common protocol across makers breaks coordination | new leaves: 1
- S7 | https://pmc.ncbi.nlm.nih.gov/articles/PMC13568411 (read through Europe PMC full text; Zhang et al., Sensors 2026, agricultural cyber-physical systems, multi-robot coordination and logistics) | read in full: partly (abstract and the challenges and conclusions section in full; earlier sections not read) | economics, edge computing, sim-to-real not quantified, data ownership | new leaves: 1
- S8 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9220163 (read through Europe PMC; de Carbonnel et al. 2022) | read in full: partly (abstract and conclusions) | electricity use; plant biology could allow load shifting | new leaves: 1
- S9 | https://arxiv.org/html/2503.21640 (Liu, Choi, Liu, greenhouse control survey) | read in full: partly (abstract, introduction, challenges and opportunities, conclusion) | slow growth cycles, little data, safety constraints | new leaves: 1
- S10 | https://arxiv.org/abs/2606.31661 (nitrogen recommendations with sequential screening) plus search summaries of Frontiers and Nature Communications nitrogen-uncertainty papers | read in full: abstract only (the Nature and Frontiers pages could not be fetched) | variability across sites; recommendations unverified for accuracy | new leaves: 1

## Value leaves
### V: A harvesting robot as fast and gentle as a person on unmodified commercial crops
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- wants: fruit, vegetable and berry growers facing labour shortage
- state: works at toy scale
- worth: speculative: labour is 40 to 60 percent of production cost in some regions (S1 summary); harvest labour is the largest cost of many crops
- model: fitted
- obstacles: seeing fruit under changing light, wind and overlap (S1, perception, design plus data); handling damage near 5 percent (S1); a machine that works on a modified crop falls from 76.5 to 47 percent on an unmodified one (S1); speed and success trade off across multi-arm designs
- practice: trained field crews; prototypes with 80 to 90 percent success in trials and 6 to 16 seconds per fruit (S1)
- math: none seen directly; maybe a plan for arm motion and grasp with guaranteed success given a stated bound on perception error
- mark: in source
- source: S1

### V: A fleet of small autonomous farm machines that divide up fieldwork across a farm, across brands, with no human in the field
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- wants: small and mid-size farms; contractors
- state: stalled
- worth: speculative: small robots could replace heavy tractors, reduce soil compaction and fuel; Monarch-style fleets sell at about 50,000 dollars per unit (2020 figure from my search, dated)
- model: designed
- obstacles: little work on scalable real-time coordination (Lujak, Sklar, Semet, S6; design question); no common protocol across manufacturers (S6, industry standards question); safety around people and animals
- practice: one operator supervising a few machines (Monarch), human-driven tractors with guidance. CORRECTION from S7 (Zhang et al. 2026, Sensors review of agricultural multi-robot coordination, read: the whole 'Challenges, future prospects and conclusions' section and the abstract): coordination methods exist and have been tried on farms; the authors put the blockers in (1) economics (without a closed cost-benefit loop 'even the most exquisite scheduling algorithms become castles in the air'), (2) models too big for the low-power computers on machines, and (3) no quantified measurement of how much a policy degrades from simulation to a real farm. Search summary of other reviews (not read): farms prefer loosely coupled division of labour to tight formations because of connectivity and safety, fixed zoning cannot adapt, and a formation can deadlock when its leader fails. So the obstacle is less 'no coordination theory' than missing guarantees under limited computing, weak networks and failures
- math: field-coverage and task-allocation plans for many unreliable robots with bounded completion time and proved safe separation
- mark: in source
- source: S6, S7

### V: Indoor farms that make money growing food crops without relying on cheap power
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- wants: city food supply, regions with no arable land or water
- state: stalled
- worth: speculative: indoor farming attracted billions of dollars of investment; AeroFarms, Bowery and Plenty failed on cost (S2)
- model: designed
- obstacles: electricity for lights is the largest cost (S2; physics of photosynthesis and light conversion, partly design of light recipes and layout); building cost $100 to $300+ per square foot versus $30 to $80 for greenhouses (S2); growth pursued faster than the economics allowed (S2, business)
- practice: lettuce and herbs only; hybrid greenhouses using sunlight; subsidies. S8 (de Carbonnel et al. 2022, photobiology review, read: abstract and conclusions) says LED lighting made vertical farms 'a commercial reality' but high electricity use remains, and proposes using plant biology to vary light with electricity availability. Search summaries (not read): lighting is 42 to 80 percent of energy; about 5.4 kilowatt-hours per kilogram of lettuce in greenhouses against about 0.35 in the open field
- math: control policies that shape light intensity and timing to minimise energy per unit of harvested mass given a crop growth model and a power price curve, with proved gap to the best
- mark: in source
- source: S2, S8

### V: Greenhouse control that reliably beats expert growers on any crop and any greenhouse, with no tuning
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- wants: greenhouse growers (tomato, cucumber, pepper, flowers)
- state: works at toy scale
- worth: speculative: the 2018 challenge winner got 6 percent more production and 17 percent more profit than expert growers (S3); the crop value of high-tech greenhouses is many billions of dollars
- model: fitted
- obstacles: controllers need a crop model calibrated per greenhouse and per cultivar (S3, design and data); most growers keep rule-based setpoints and fragmented data (S3); few real-world tests exist (S3)
- practice: expert grower setpoints; competition entries using learned controllers. S9 (Liu, Choi, Liu 2025, survey and second-place entry, read: introduction, challenges table, opportunities on sampling, conclusion) names the challenges as complex systems, slow growth (little data), safety, and need for human interaction, and proposes Bayesian optimisation, safe and model-based reinforcement learning, transfer; it gives no guarantees
- math: robust control with a crop model whose error is bounded, showing a profit within a stated margin of the best for any parameter in the allowed set
- mark: in source
- source: S3, S9

### V: Telling a farmer, field by field, what input rate to apply, with a result that is shown to pay back
- topic: AGRI.engineering.precision-agriculture-and-variable-rate
- wants: grain farmers; fertiliser and seed suppliers
- state: works at cost
- worth: speculative: gains in studies are small and uncertain (about 1.1 percent profit on corn in one USDA study; 1 to 22 dollars per hectare on Australian farms, S4); a decision rule that avoids the loss cases would raise the average
- model: fitted
- obstacles: crop response to inputs is not known well enough at the within-field scale (S4, Bullock; model question); farmers face uncertain returns and complexity (S4)
- practice: zone maps from yield monitors and soil sampling, expert agronomist tuning. S10 (arXiv 2606.31661, abstract only read) reports in a multi-state corn trial that no single nitrogen regime is uniformly best within a state and the most common recommendation covers only a third to a half of decision units, and offers a screening method with a stated safety guarantee for multi-site trials; this partly answers the math line
- math: a decision rule for rates under uncertain response curves with proved bounds on regret (loss compared with the best rate), learned from on-farm trials that are themselves designed experiments
- mark: in source
- source: S4, S10

### V: A yield or crop-stress model trained in a few places that works in new regions and new years
- topic: AGRI.engineering.remote-sensing-for-agriculture
- wants: insurers, commodity traders, governments forecasting food supply, farmers
- state: works at toy scale
- worth: speculative: global yield forecasts guide food policy and trade; crop insurance is a very large market
- model: fitted
- obstacles: models fail on unseen years and regions (S5; data and model); plant growth stage timing, climate and sensor response differ across regions (S5); ground-truth yield data is expensive (S5)
- practice: models retrained per region and year, calibration by agronomists, transfer learning and domain adaptation (S5)
- math: a bound on error under a change of region or year, given measurable features of the shift
- mark: in source
- source: S5

### V: A planting and contracting plan for a farm that stays near the best under weather and price risk, computed in advance
- topic: AGRI.engineering.farm-planning-and-supply-contracts
- wants: farmers, cooperatives, buyers contracting supply
- state: works at cost
- worth: speculative: farm income varies widely year to year; none of my searches covered this topic
- model: fitted
- obstacles: not searched; weather and price models are fitted
- practice: adviser judgement, spreadsheets, crop insurance
- math: a robust optimisation plan with a stated bound on shortfall across a defined set of weather and price scenarios
- mark: own
- source: prior

### V: A vertical farm that earns money as a flexible electricity customer, shifting its lights to when power is cheap or green, without losing yield
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- wants: vertical farm operators; grid operators with surplus wind and solar
- state: works at toy scale
- worth: speculative: lighting is a large share of vertical-farm energy (42 to 80 percent in one review summary, not read); selling flexibility could cut the largest cost, but I have no measured figure
- model: designed
- obstacles: crops have day-length and circadian responses, so light cannot simply be moved (S8, biology and design); no field proof that yield and quality hold under shifted lighting (S8 proposes it)
- practice: fixed photoperiods; simulations of load shifting (search summary)
- math: an optimal control rule for light timing and intensity under a crop response model and a power price series, with proved cost within a stated gap of the best
- mark: in source
- source: S8

### V: A learning controller for a greenhouse that never harms the crop while it learns
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- wants: greenhouse growers
- state: works at toy scale
- worth: speculative: crops grow over months, so each trial is slow and costly (S9); safe learning would let controllers be tuned on a real greenhouse
- model: fitted
- obstacles: slow growth means little data (S9, physics of growth, so partly not design); safety constraints on cumulative harm; constrained reinforcement learning is data hungry (S9, design); a robust model-based controller reduced yield through conservatism (search summary, not read)
- practice: Bayesian optimisation over a few set-points, grower oversight; challenge entries
- math: safe-exploration methods with a proved bound on crop damage during learning, and a bound on regret
- mark: in source
- source: S9

### V: A farm robot control policy trained in simulation with a measured, bounded loss when it goes to the field
- topic: AGRI.engineering.agricultural-robotics-and-autonomous-mac
- wants: makers and users of field robots and robot fleets
- state: stalled
- worth: speculative: simulation is the only cheap way to test fleets; without a bound each farm becomes its own test
- model: designed
- obstacles: literature rarely quantifies how much collision rate or tracking error worsens between simulator and farm (S7, authors name it a glaring gap; design and measurement)
- practice: field trials; domain randomisation
- math: a bound on the performance gap given a stated mismatch between simulator and real dynamics
- mark: in source
- source: S7

### V: Fertiliser advice with an honest error bar that withholds a recommendation when the data cannot support it
- topic: AGRI.engineering.precision-agriculture-and-variable-rate
- wants: farmers, agronomy advisers, fertiliser regulators
- state: works at toy scale
- worth: one search summary (Nature Communications 2026, not read) estimates fertiliser nitrogen could fall by 12 to 16 percent in the US Corn Belt with negligible yield loss if uncertainty were handled; unverified
- model: fitted
- obstacles: in a summary of an earlier review none of the reviewed studies measured the accuracy of the nitrogen recommendation; local models trained on one field are unreliable on another (search summary, not read; fitted-model question)
- practice: abstention rules and conformal prediction intervals in a 2026 paper (search summary); screening methods (S10)
- math: coverage guarantees for recommendation intervals across fields and years under a stated shift
- mark: in source
- source: S10

## Impressions
Two kinds of failure appear. Where the system is a designed machine (fleets, greenhouse and light control) the stated obstacles are coordination, calibration and economics, and a guarantee about designed behaviour could matter. Where the model is fitted to biology (yield, response curves, crop models), the obstacle is the world's variability and mathematics helps only through robustness bounds. The most attractive for the owner's taste is the farm robot fleet (little work on coordination is stated in S6, a design gap) and the indoor-farm light policy, though energy cost there is mostly physics and mathematics cannot remove it. The leaf on harvesting is perception-limited, not obviously a mathematical target. The last leaf was not researched.

## Not covered
In the first step no page was opened. In the second step four pages were opened but only partly read (S7 to S10, parts stated); no page was read in full. MDPI, Springer and Frontiers pages (including the robotics review and the vertical-farming reviews) were blocked and not read. Six searches in the first step plus four in the second. Not searched: farm planning and supply contracts, irrigation, livestock systems, soil sensing, pesticide drift, and drone spraying rules.
