# CHEM.synthesis.green-chemistry-and-route-selection: Green chemistry and route selection (value pass)

## Before reading
This topic is about choosing how to make a chemical so that the route wastes little, uses safe and recoverable materials and has a low environmental footprint over its whole supply chain, not only at the factory. Its tools are simple mass metrics (process mass intensity: kilograms of everything used per kilogram of product; E-factor: kilograms of waste per kilogram of product; atom economy), solvent guides, and life cycle assessment (LCA: adding up resource use, emissions and harm from raw material to product). The money is in pharmaceuticals and fine chemicals (very wasteful per kilogram) and in bulk chemicals (very large in total tonnage and carbon dioxide emissions). Nothing was held in values.csv under this topic, but neighbours hold: whole-route optimisation (V-1112), telescoped route design (V-1131), purification planning, electrochemical paired electrolysis (V-1155), a false-signal-proof nitrogen and carbon dioxide electrolysis protocol (V-1158), a solubility predictor (V-1184). I tried not to repeat them. Before searching, the stalled or laboratory-only capabilities I could think of: (a) route planners that score a whole route by its life-cycle footprint, not by steps or cost (nobody has one that works on real fine-chemical routes); (b) footprint numbers for molecules that are not made yet (no data exist for most chemicals); (c) solvent-free mechanical (ball mill) synthesis, shown for hundreds of reactions at milligram scale and not scaled; (d) electrochemical and photochemical direct synthesis replacing multi-step routes, which has worked for only a few molecules; (e) ammonia without the Haber-Bosch process, a field with a history of false positives; (f) enzyme routes, where the library of reactions an enzyme can do is limited; (g) catalyst and solvent recovery; (h) late-stage change of a registered drug route, blocked by regulation (not a mathematical matter). The owner's steer is to look for a missing idea inside the design; the pages below were read before the leaves were fixed.

## Sources
- S1 | https://arxiv.org/pdf/2603.15686 | read in full: no (read the abstract, the whole introduction, the method overview, the validation section, the hotspot and hub-chemical sections and the opening of the closing section; skipped the last paragraph, the supplementary text and the figure details) | Chen, Langhorst, Noehl, Oberschelp, Pillich, Schilling and Bardow (ETH Zurich), March 2026: life cycle inventory data exist for fewer than 2,000 of 40,000 to 60,000 traded chemicals; their framework CRYSTAL builds an inventory from the molecule alone (machine-learned retrosynthesis, balanced reactions, decision trees trained on industrial data, a graph search for the best pathway) for about 70,000 organic chemicals "in a matter of hours". Validation: more than 73 percent of climate predictions fall within a factor of 2 of reference databases, comparable to the spread between the databases themselves (Pearson correlation 0.81 to 0.91); errors grow with the number of predicted steps; the authors say it gives "an optimistic estimate" because it picks the most favourable route currently modelled and the retrosynthesis tool "was not designed to predict environmentally optimal reaction pathways"; they propose coupling it with retrosynthesis planning "toward inherently greener routes". Findings: two reactants (chromium trioxide, anthraquinone) drive human toxicity for 1,616 chemicals; chloroform and dichloromethane drive ozone depletion; tetrahydrofuran affects 17,500 downstream chemicals; moving ozone depletion down 50 percent costs 19 percent more climate impact. Data and design, mostly data | new leaves: 4
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12593353/fullTextXML | read in full: no (read the abstract, the whole introduction, the section comparing process mass intensity with life cycle impact, and the whole conclusion; skipped the experimental chemistry and supplementary tables) | Folkerts, Hoepfner, Guillen-Gosalbez, Perez-Ramirez and Carreira (ETH Zurich), Journal of the American Chemical Society, October 2025: life cycle assessment of a multistep synthesis of the antiviral letermovir, compared with the published Merck route, using retrosynthesis to fill missing data. Process mass intensity "does not sufficiently capture the high impact" of a palladium catalyst or a chiral phosphorus catalyst used in tiny amounts, and misses the effect of catalyst recovery; the two metrics agree better for steps dominated by solvent. "Synthetic routes should be designed to incorporate impact-heavy steps as late in the synthesis as possible", because yield loss in a high-impact step costs more footprint than yield loss in a solvent step. Both routes "suffered from the need for large solvent volumes for purification". LCA "hinges on the quality of the underlying data"; for fine chemicals, evaluations "tend to rely largely on traditional green chemistry metrics". Swapping lithium aluminium hydride and meta-chloroperbenzoic acid for borane and a magnesium peroxy salt cut footprint. Mixed data and design | new leaves: 2
- S3 | https://arxiv.org/pdf/2501.10382 | read in full: no (read the abstract, the whole introduction and the conclusion; skipped the six workshop sections on use, uncertainty, scale-up, comparison, standards and stakeholders) | Woods-Robinson, Bergerson and 15 co-authors (a research network of more than 100 people since 2017): early-stage LCA is unsettled; recurring problems are data scarcity, scale-up uncertainty, no incumbent to compare with; conference polling split nearly evenly on all six debate topics; "disagreements persisted on when to formalize standards and how extensively uncertainty can/should be treated for low-maturity technologies"; results "should be considered provisional insights that help guide R&D, rather than definitive predictions" | new leaves: 1
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12573735/fullTextXML | read in full: no (read the abstract, the whole introduction and the whole conclusions; skipped the method and the test-case tables) | De Armas, Temprado and Frutos (Alcala), Journal of Chemical Theory and Computation 2025: bulk mechanochemistry (ball milling) is "inherently challenging" to model; "to date, no mechanochemical models have been developed permitting the quantification of the mechanical work exerted during ball milling and its effect on the activation energy"; their model applies isotropic compression to reaction geometries, matched the main trends for two Diels-Alder reactions and a cycloaddition, and "identifies whether a reaction is likely to be promoted by ball milling"; forces act differently on forward and reverse directions. Model is simple and screening only | new leaves: 1
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12684371/fullTextXML | read in full: no (read the abstract-level introduction, the opening of the results and the whole conclusions; skipped the figure details) | Motion matters: the role of milling ball trajectories in mechanochemical reactions (2025). The ball trajectory is "an often-overlooked parameter"; a standard 10 millimetre ball at 35 hertz follows a figure-eight path and gave higher efficiency than larger, heavier balls; simplified energy models "fail to capture the true dynamics of energy input, often under- or overestimating"; the authors raise "important questions for reproducibility, scalability, and method standardization across different laboratories and setups". Experiment-based, one mill type | new leaves: 0 (supports leaf 4)
- S6 | https://arxiv.org/pdf/2205.01077 | read in full: no (read the abstract, the whole introduction and the whole conclusions; skipped the technology sections) | Papanikolaou, Centi, Perathoner and Lanzafame (Messina), ACS Catalysis 2022, on electricity-driven chemistry: most work "focused on only few molecules (CO2, N2, H2O, and few biobased chemicals)"; "developing an effective theory of selectivity in electrocatalysis is still at the infancy"; it was "scarcely attempted to make a rational approach to catalysis complexity" for complex direct syntheses; assessments "not properly addressing" what is needed. Design theory missing, plus system questions | new leaves: 1
- S7 | https://www.osti.gov/servlets/purl/1481881 | read in full: no (read the abstract, the introduction and the outlook; skipped the enzyme and molecular catalyst sections) | Foster, Perez Bakovic, Janik, Renner, Minteer, Greenlee and co-authors (Utah, Penn State, Case Western, Arkansas), review of nitrogen reduction to ammonia: the Haber-Bosch process makes 500 million tonnes a year, about 1 percent of world energy and 1.87 tonnes of carbon dioxide per tonne of ammonia; "limited progress has been made, as most electrocatalyst surfaces lack specificity towards nitrogen fixation" because hydrogen evolution "dominates all metal-based catalyst surfaces"; "simple metal-based heterogeneous catalyst surfaces are highly unlikely to promote N2 reduction to NH3 at high Faradaic efficiency", so insight from nitrogenase and molecular catalysts "must be used to innovatively design" heterogeneous ones; ammonia contamination causes false positives. The review is from about 2018 and later results were not checked | new leaves: 1
- S8 | search summaries only (three web searches; pages on PubMed Central, RSC, Springer and patents not opened) | read in full: no (search summary) | the summaries say: early-stage LCAs often borrow values from other sources and lab-scale data probably overstate impacts relative to optimised full-scale systems (a rare-earth review); scale-up of a nanocorundum mechanochemical synthesis from 1 gram to 1 kilogram needed a different device because "scale-up in shaker or planetary mills is not possible"; the energy transfer in milling is "poorly understood"; a typical biocatalytic reaction mixture contains more auxiliary reagent than product; the number of reactions with known enzymatic routes is limited (a patent statement) | new leaves: 1

## Value leaves
### V: A route planner that scores whole multistep routes by life-cycle footprint (catalysts, solvents, recovery, yield losses) as it searches, and returns the lowest-footprint route that a chemist can run
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: pharmaceutical and fine-chemical process teams; regulators who ask for sustainable-by-design chemistry
- state: works at toy scale
- worth: speculative: the letermovir study found large footprint swings from single reagent swaps (S2), and the footprint is decided early because "adopted production setups tend to constrain modification possibilities"
- model: fitted
- obstacles: LCA data for most intermediates, catalysts and reagents do not exist (S1, S2); the retrosynthesis tool in S1 "was not designed to predict environmentally optimal reaction pathways", S1's own predictions are optimistic and degrade with route length; S2 did the integration by hand for one drug. People blame data first, but the search itself (what to optimise while planning) is a design question
- practice: hand-built LCA after route choice (S2); mass-based scores in planning tools (S2)
- math: a search over routes with an objective that multiplies each step's burden by the inverse of the product of later yields, with a proved optimal step order for steps that commute (S2 states the rule 'put impact-heavy steps late' without proof) and a bound on how far the data uncertainty can move the ranking
- mark: in source
- source: S2

### V: A route score computed from the route graph alone (reagents, amounts, yields) that ranks routes the way full life-cycle assessment does, with a stated error, so that planners do not need an inventory for every intermediate
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: chemists choosing between routes early, and planners that must score millions of candidates
- state: works at toy scale
- worth: speculative: process mass intensity is the standard score and S2 shows it misses catalysts and recovery
- model: fitted
- obstacles: S2 reports that process mass intensity tracks footprint only for solvent-dominated steps and fails for steps with an expensive catalyst used in small amounts; no replacement is proposed on the page; S1 shows structure-only inventories can reach about 73 percent within a factor of two. A design question: which few numbers per reagent are enough
- practice: process mass intensity and E-factor; full LCA for a handful of drugs (S2)
- math: a reduced score with a proved bound on rank inversions against full LCA over a stated class of routes, and a characterisation of which reagent classes need an individual inventory
- mark: own
- source: S2

### V: A certified bracket (floor and ceiling) on the full-scale footprint of a route that exists only as a laboratory procedure, from mass and energy balances and thermodynamic minima
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: developers and funders of new routes before scale-up; policy analysts
- state: works at toy scale
- worth: speculative: S3 says early LCA results are 'provisional insights' because scale-up is uncertain; S8 summary says lab-scale data probably overstate impacts
- model: designed
- obstacles: scale-up uncertainty is the stated unsettled issue (S3); the experts disagree on how far uncertainty can be treated for low-maturity technologies (S3). That a first-principles floor (stoichiometry, reaction free energy, minimum separation work) and a ceiling (known engineering factors) could bracket the answer is my own idea, not stated on a page; whether the bracket is tight enough to rank routes is open. Design question with data inputs
- practice: scenario-based projections of scale-up with stated limits of transferability (S3)
- math: lower bounds from the second law and stoichiometry on energy and material use per kilogram of product, with a proved upper bound under a class of process designs
- mark: own
- source: S3

### V: Solvent-free ball-mill synthesis whose outcome is predicted from the reaction and the mill, so a recipe found at milligram scale carries over to another mill and to kilogram scale
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: makers of pharmaceuticals, catalysts and battery materials who would remove solvent
- state: works at toy scale
- worth: speculative: removes the solvent that dominates waste (S2: solvent dominates mass intensity in many steps) and can switch selectivity (S4)
- model: fitted
- obstacles: no model quantified the mechanical work of milling on a reaction until S4, which is a screening model for isotropic compression; S5 shows the ball path (figure-eight or impact) changes efficiency more than kinetic energy does, simple energy models "fail to capture the true dynamics", and reproducibility across laboratory setups is open; a scale-up study in the search summaries (S8) says shaker and planetary mills cannot be scaled and needed a different device. Design question (a description of the mill in terms that carry over) plus physics
- practice: trial-and-error on frequency, ball mass and time; high-speed video of one mill (S5)
- math: a mill-independent description of the load on a powder (distribution of impact energy, contact time and shear per unit powder) with a proof that two mills with the same distribution give the same conversion, and a way to compute that distribution
- mark: in source
- source: S4

### V: Direct electrochemical synthesis of a complex molecule (several electrons and protons, several bonds in one step) chosen by a computed selectivity rule, replacing a multistep fossil-driven route
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: chemical makers moving to electricity and away from fossil carbon
- state: works at toy scale
- worth: speculative: the authors of S6 claim up to 90 percent lower carbon footprint for such routes (a claim, not verified by me)
- model: fitted
- obstacles: S6 says research covers only a few molecules, "an effective theory of selectivity in electrocatalysis is still at the infancy", and a rational approach to the complexity "was scarcely attempted"; they describe the field as needing a different approach from thermal catalysis. Design theory missing, so a design question; plus system and cost questions the authors stress
- practice: trial on a few small molecules (carbon dioxide to carbon monoxide, hydrogen evolution) (S6)
- math: a selectivity theory for multi-step electrode reactions: a rule from adsorbate energies, potential and local concentrations to which product forms, with a proof of what mixtures are unavoidable
- mark: in source
- source: S6

### V: Ammonia made without Haber-Bosch, at low temperature and pressure and at high current efficiency, by a catalyst whose nitrogen-binding site is designed after nitrogenase
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: fertiliser makers and countries without cheap natural gas; Haber-Bosch is about 1 percent of world energy (S7)
- state: stalled
- worth: speculative: S7 says the electrochemical path is thermodynamically about 20 percent more efficient and could use water and air; the market is 500 million tonnes a year
- model: designed
- obstacles: S7's authors say simple metal surfaces are "highly unlikely" to give high efficiency because hydrogen evolution dominates; the design must come from nitrogenase and molecular catalyst knowledge; measurement of ammonia is contaminated by false positives; and the work lacks a stable hydroxide membrane. Attributed to catalyst design and measurement, with the underlying scaling-relation physics. Overlap: V-1158 covers the measurement protocol. I know from memory that a lithium-mediated route has since given reproducible ammonia (not checked on a page)
- practice: many catalysts tested at low current efficiency, with nitrogen-isotope controls demanded (S7)
- math: a design theorem for a site that binds nitrogen strongly while avoiding hydrogen binding, linking binding-energy scaling to site geometry (cf. V-1224 on breaking scaling relations)
- mark: in source
- source: S7

### V: Biocatalytic routes designed in advance: for a chosen bond-forming step, an enzyme (or a cascade) is chosen and made to work without a library screen, with solvent and auxiliary-reagent use accounted for
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: pharmaceutical process teams that want aqueous, low-waste steps
- state: works at toy scale
- worth: speculative: no figure
- model: fitted
- obstacles: only search-summary evidence: the number of reactions with known enzymatic routes is limited, and a typical biocatalytic reaction mixture contains more auxiliary reagent than product, so 'green' needs checking (S8). Directed evolution is experiment-heavy, so most of the obstacle is laboratory effort
- practice: library screening and directed evolution
- math: none seen
- mark: in source
- source: S8

### V: A solvent chosen jointly for reaction performance and life-cycle impact (including recovery), with the reaction outcome in a new solvent predicted rather than screened
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: process chemists; ozone-depleting and toxic solvents are hotspots in S1
- state: works at toy scale
- worth: speculative: S1 finds tetrahydrofuran and dimethylformamide act as hubs (17,500 and 7,000 downstream chemicals affected) and chloroform and dichloromethane drive ozone depletion; both routes in S2 needed large solvent volumes
- model: fitted
- obstacles: S1 treats solvents as inventory items, not as variables that change yield; predicting how a solvent changes yield and selectivity of a new reaction is not addressed on the pages read. Neighbouring leaf V-1184 (solubility) covers one input. Design/fitting question
- practice: solvent selection guides and screening
- math: none seen
- mark: own
- source: S1

### V: Expensive homogeneous catalysts (palladium, chiral organic acids) recovered and reused with a stated loss per cycle, so their footprint is paid once and not per batch
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: drug and fine-chemical makers whose route footprint is dominated by a catalyst used in tiny amounts
- state: works at toy scale
- worth: speculative: S2 shows catalyst footprint is large relative to mass and that recovery rate changes route footprint, without giving a number I read
- model: designed
- obstacles: S2 analyses the effect of recovery rates but offers no recovery method; the technical route (nanofiltration, immobilisation) is from my memory, not the pages. Chemistry and separation design with loss in activity, so partly experiment
- practice: single-use catalysts in most fine-chemical routes (S2, inferred)
- math: a recovery-loop model giving footprint per kilogram as a function of recovery per cycle and deactivation, with the break-even recovery computed
- mark: own
- source: S2

### V: Switching the hub chemicals of the chemical industry (tetrahydrofuran, dimethylformamide, ethanol, phosgene, hydrogen) to lower-impact production, chosen by a network optimisation across several impact categories at once so that no category gets worse
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- wants: policy makers and large chemical producers
- state: works at cost
- worth: moderate: S1 reports a 10 percent cut in a hub chemical's impact lowers more than 2 percent of the impact of more than 10 downstream chemicals for 52 hubs; bio-based ethanol cuts climate impact by about 6 kilograms of carbon dioxide equivalent per kilogram for 2,047 downstream chemicals but raises land and water use
- model: fitted
- obstacles: S1 says the optimal pathways "may not reflect real-world economically optimized industrial practice"; the obstacle is more cost, regulation and engineering than a missing idea. I record it because S1 shows that the best category-specific pathways differ (ozone depletion down 50 percent costs 19 percent more climate impact)
- practice: industry-by-industry decarbonisation plans
- math: Pareto-optimal flows on a chemical reaction network with proved bounds on trade-offs between impact categories
- mark: in source
- source: S1

## Impressions
The pages show a field in which the central difficulty is data, not mathematics: inventories exist for under 2,000 of about 50,000 chemicals (S1). The one automated answer so far (S1) is already good enough to rank in a factor of two for most organic chemicals; it is explicit that it takes the most favourable known route and that errors grow with route length. So leaves that only improve its accuracy are guarantees on something that works and I rated them weakly. The strongest design leaf is a planner that optimises footprint while it searches; it needs the data S1 produces and a rule that S2 states without proof (impact-heavy steps late). The second strongest is the mill-independent description for solvent-free synthesis: S5 shows the ball path matters more than energy, which suggests the field has the wrong state variables. The ammonia leaf is the oldest stalled programme; S7 blames catalyst design and false positives, and I did not check what came after 2018. I was surprised that the pharmaceutical route in S2 won a green chemistry award and still had a large footprint from a single catalyst; mass-based scores hid it. Mathematics would be decisive for the step-order and rank-bound leaves, and clearly not for the hub-chemical leaf, which is cost-limited.

## Not covered
Photochemistry in flow, plasma chemistry, ionic-liquid and supercritical solvents, hazard and toxicity prediction for new molecules (safe-and-sustainable-by-design), chemical recycling of plastics (held under soft matter), inorganic reagent footprints (S1 covers organic chemicals only), regulatory re-filing of a registered route (the obstacle there is regulation), and enzyme design in detail. I used three of four web searches; the PubMed Central results were reached through Europe PMC instead.
