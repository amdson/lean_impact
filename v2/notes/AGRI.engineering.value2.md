# AGRI.engineering: Agricultural engineering (value pass)

## Before reading
Agricultural engineering designs the machines, sensors and control systems of farming: tractors and implements that apply seed, fertiliser and spray at rates that vary across a field, robots that weed and pick, satellite and drone imaging that estimates crop condition and yield, greenhouses and indoor farms whose climate is computer controlled, and the planning of what to plant and sell. Money lies in labour (harvest labour is the largest cost of many fruit and vegetable crops and workers are scarce), in inputs (fertiliser and chemical use that is wasted by uniform application) and in yield lost to weather and disease. Stalled or laboratory-only capabilities I can think of, topic by topic. Robotics: a picking robot that is as fast and gentle as a person on unmodified commercial crops; a fleet of small autonomous machines that coordinate across a farm and across makers. Precision application: spraying and fertilising by the plant, with a rule telling what rate to apply that is shown to pay back. Remote sensing: a yield or stress model trained in one region that works in another and in a new year. Controlled environments: indoor farms that are profitable (many failed on energy cost), greenhouse control that beats expert growers reliably across crops. Farm planning: planting and contracting plans that stay good under weather and price risk. What the field has given up on: general-purpose harvesting robots (it is building single-crop machines), lights-only vertical farming of staple crops, and universal yield models. What it would build if a design could be guaranteed correct beforehand: robot fleets and greenhouse controllers whose behaviour is known in advance, rather than found by months of trial. What only works when an expert tunes it: greenhouse climate setpoints, variable-rate prescriptions (zone maps), and yield-model calibration per region.

IMPORTANT NOTE ON METHOD: every web page fetch was blocked in this run (the network permits searches only). No page was opened. Claims come from search summaries and my knowledge, which is weaker than the brief asks for.

## Sources
- S1 | https://arxiv.org/pdf/2207.10457 (A Survey of Robotic Harvesting Systems and Enabling Technologies) and a Springer review (https://link.springer.com/article/10.1007/s11119-022-09913-3) | read in full: no (search summary only) | across 50 robots average success about 66 percent and about 33 seconds per fruit; success drops from 61 to 18 percent between best and commercial conditions in one case; perception under changing light, wind and overlapping fruit; crops are unstructured; mix of design and perception | new leaves: 1
- S2 | Fortune, Agritecture, Fast Company, Farmers Journal pages on vertical farm failures | read in full: no (search summary only; trade press, some authors are consultants) | energy and labour are 50 to 65 percent of operating cost; lettuce grown in California and trucked to New York cost half of vertical-farm lettuce (Cornell study cited); building cost $100 to $300+ per square foot; AeroFarms bankrupt, AppHarvest down 99 percent; mostly economics and physics of light, with some design | new leaves: 1
- S3 | https://arxiv.org/pdf/2503.21640 (Towards fully automated decision-making systems for greenhouse control), Autonomous Greenhouse Challenge reports | read in full: no (search summary only) | the first challenge's winning algorithm beat expert growers (6 percent more production, 17 percent more profit); most growers still rely on rule-based setpoints and fragmented sensor data; no study found of why uptake lags; design and data | new leaves: 1
- S4 | USDA ERS pages and Australian VRT case studies (Carberry et al. 2009), Bullock et al. 2002 | read in full: no (search summary only) | benefit not guaranteed: about 1.1 percent profit rise on corn farms in one USDA study, 1 to 22 dollars per hectare in six Australian farms, spread from loss to gain; adoption limited by uncertain returns, complexity, need to combine tools; need for reliable input-crop response models; model question | new leaves: 1
- S5 | https://arxiv.org/abs/2510.07350, https://arxiv.org/html/2604.00940v1, openreview paper on distribution shift in yield models | read in full: no (search summary only) | yield models fail on unseen years and regions (soybean error under 10 bushels per acre in some regions, over 20 in one); phenology, climate and sensor differences; ground-truth data is costly; design/data question | new leaves: 1
- S6 | https://core.ac.uk/download/373294239.pdf (Lujak, Sklar, Semet on agri-robot fleets) and Promwad article on fleet coordination | read in full: no (search summary only) | little work on scalable real-time coordination of farm robot fleets; no common protocol across makers breaks coordination | new leaves: 1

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
- practice: one operator supervising a few machines (Monarch), human-driven tractors with guidance
- math: field-coverage and task-allocation plans for many unreliable robots with bounded completion time and proved safe separation
- mark: in source
- source: S6

### V: Indoor farms that make money growing food crops without relying on cheap power
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- wants: city food supply, regions with no arable land or water
- state: stalled
- worth: speculative: indoor farming attracted billions of dollars of investment; AeroFarms, Bowery and Plenty failed on cost (S2)
- model: designed
- obstacles: electricity for lights is the largest cost (S2; physics of photosynthesis and light conversion, partly design of light recipes and layout); building cost $100 to $300+ per square foot versus $30 to $80 for greenhouses (S2); growth pursued faster than the economics allowed (S2, business)
- practice: lettuce and herbs only; hybrid greenhouses using sunlight; subsidies
- math: control policies that shape light intensity and timing to minimise energy per unit of harvested mass given a crop growth model and a power price curve, with proved gap to the best
- mark: in source
- source: S2

### V: Greenhouse control that reliably beats expert growers on any crop and any greenhouse, with no tuning
- topic: AGRI.engineering.greenhouse-and-vertical-farm-control
- wants: greenhouse growers (tomato, cucumber, pepper, flowers)
- state: works at toy scale
- worth: speculative: the 2018 challenge winner got 6 percent more production and 17 percent more profit than expert growers (S3); the crop value of high-tech greenhouses is many billions of dollars
- model: fitted
- obstacles: controllers need a crop model calibrated per greenhouse and per cultivar (S3, design and data); most growers keep rule-based setpoints and fragmented data (S3); few real-world tests exist (S3)
- practice: expert grower setpoints; competition entries using learned controllers
- math: robust control with a crop model whose error is bounded, showing a profit within a stated margin of the best for any parameter in the allowed set
- mark: in source
- source: S3

### V: Telling a farmer, field by field, what input rate to apply, with a result that is shown to pay back
- topic: AGRI.engineering.precision-agriculture-and-variable-rate
- wants: grain farmers; fertiliser and seed suppliers
- state: works at cost
- worth: speculative: gains in studies are small and uncertain (about 1.1 percent profit on corn in one USDA study; 1 to 22 dollars per hectare on Australian farms, S4); a decision rule that avoids the loss cases would raise the average
- model: fitted
- obstacles: crop response to inputs is not known well enough at the within-field scale (S4, Bullock; model question); farmers face uncertain returns and complexity (S4)
- practice: zone maps from yield monitors and soil sampling, expert agronomist tuning
- math: a decision rule for rates under uncertain response curves with proved bounds on regret (loss compared with the best rate), learned from on-farm trials that are themselves designed experiments
- mark: in source
- source: S4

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

## Impressions
Two kinds of failure appear. Where the system is a designed machine (fleets, greenhouse and light control) the stated obstacles are coordination, calibration and economics, and a guarantee about designed behaviour could matter. Where the model is fitted to biology (yield, response curves, crop models), the obstacle is the world's variability and mathematics helps only through robustness bounds. The most attractive for the owner's taste is the farm robot fleet (little work on coordination is stated in S6, a design gap) and the indoor-farm light policy, though energy cost there is mostly physics and mathematics cannot remove it. The leaf on harvesting is perception-limited, not obviously a mathematical target. The last leaf was not researched.

## Not covered
No page was opened (all downloads blocked), so the four required full reads did not happen. Six searches run (the brief allows up to eight; two left unused). Not searched: farm planning and supply contracts, irrigation, livestock systems, soil sensing, pesticide drift, and drone spraying rules.
