# ECON.markets: Economics and market design (value pass)

## Before reading
Market design is the engineering of the rules by which goods are priced and allocated: auctions (spectrum licences, advertising slots, procurement), matching markets (school places, medical residencies, kidney exchange), electricity and commodity markets run by a system operator who solves a scheduling problem and then must set prices, pricing algorithms for airlines, retailers and platforms, and mechanism design, the theory of rules under which people report truthfully. A second branch builds models of whole economies (equilibrium models and agent-based simulations) and econometrics (estimating cause and effect). The money is large and concrete: spectrum auctions raise billions per sale, electricity markets move hundreds of billions a year, and organ exchange decides who lives. Everything here is designed to obey a written rule, so exact results about the rule carry over to the market, but the participants are people who respond to the rule, which is where designs fail. Before searching, this is what I thought was promised and stalled. Auctions: combinatorial auctions for very many items where bidders cannot state all their values; auctions that are truthful, efficient and budget-balanced at once (known impossible). Matching: markets with couples (a stable matching may not exist); organ exchange that hospitals have no reason to game. Electricity: prices that support a schedule when plants have start-up costs (non-convex costs); markets that give the right long-run investment signal. Mechanism design: rules that ordinary people can play without reasoning about others. Pricing: learning pricing algorithms that do not drift into collusion. Macro: agent-based models that central banks trust. Econometrics: I could think of nothing with a design obstacle. The note rests on five pages I opened and partly read (S1 to S5) and three search summaries (S6 to S8).

## Sources
- S1 | https://arxiv.org/html/2212.10234 (Byers and Eldridge, "Auction designs to increase incentive compatibility and reduce self-scheduling in electricity markets") | read in full: abstract, introduction, conclusion; sections 2 to 5 (pricing models, methods, test cases) not read | authors say the operator's scheduling problem (unit commitment) is non-convex, so ordinary marginal pricing theory fails and no uniform price may support the schedule; no market mechanism has efficiency, cost recovery, revenue adequacy and incentive compatibility together; in simulation with about 1000 generators and learning bidders, about 40 percent of thermal capacity learned to self-commit or self-schedule under one pricing rule, strategic bidding raised producer profit by 2.9 to 4.4 percent, and convex hull pricing gave minimal incentive to deviate but costs consumers more at the competitive solution; they warn it could bias long-run investment. A design question; results are simulation | new leaves: 2
- S2 | https://arxiv.org/html/1911.08042v1 (Brero, Lubin, Seuken, "Machine Learning-powered Iterative Combinatorial Auctions") | read in full: abstract, introduction, section 1.2 overview of contributions, conclusion; theory and experiment sections not read | authors say bundle space grows exponentially so bidders cannot report full values; practical auctions cap bids (the 2014 Canadian auction capped bids at 500 of about 2 to the power 98 bundles, and several bidders hit the cap); the combinatorial clock auction has raised about 20 billion dollars in ten countries 2012 to 2014 but bidders search a limited set of bundles, costing 4 to 11 percent efficiency in experiments; the new design is not incentive-compatible (only "welfare aligned") and was tested on simulated bidders only. Design question | new leaves: 1
- S3 | https://arxiv.org/html/2412.16591v1 (Pangallo and del Rio-Chanona, "Data-Driven Economic Agent-Based Models") | read in full: abstract, introduction, start of section 3 (calibration), section 5.3 and conclusion; challenges 5.1 and 5.2 read in part; success stories section skimmed | authors say agent-based models lose tractability and can look ad hoc; challenges are adjusting all micro-variables in large models so they track long time series, slow data initialisation, and the lack of a general bounded-rationality framework to replace utility maximisation (they note it as a current limitation); they argue models that track time series and forecast, even after COVID-19, are becoming credible. Mix of design and data | new leaves: 1
- S4 | https://arxiv.org/html/2504.04091 (Barkel, Colley, Delorme, Manlove, Pettersson, survey of kidney exchange optimisation) | read in full: introduction and section 5 (conclusions and future directions); literature survey sections skimmed in part (2.4 on dynamic pools); integer-programming sections 3 and 4 not read | authors say 673.7 million people had chronic kidney disease in 2021 with 1.5 million deaths; long cycles fail when one pair drops out, so programmes cap cycle length; hospitals may hold back patients from national and international programmes; Ashlagi and Roth proved lower bounds for mechanisms that are individually rational and incentive-compatible and it remains open whether they can be met; failed transplants after matching are a main obstacle; matching more now can thin the pool for hard-to-match patients later; conclusions of simulation studies "highly dependent on modelling assumptions". Design question (computation and mechanism), with an institutional part | new leaves: 3
- S5 | https://arxiv.org/pdf/1812.00849 (Börgers and Li, "Strategically Simple Mechanisms") and its abstract page | read in full: abstract, introduction, discussion section; sections 2 to 7 and appendices not read | authors say dominant-strategy (strategy-proof) mechanisms are a small class which for many problems excludes attractive mechanisms (for bilateral trade only posted prices satisfy budget balance and individual rationality, per Hagerty and Rogerson), so they define a larger class needing only first-order beliefs; the paper is theory with no tests and leaves refinements open. Design/theory question | new leaves: 1
- S6 | search summaries only (kidney exchange and school choice: arXiv 1606.03626, 1606.01623, 1809.06824; the summary said nothing on school choice) | read in full: no (search summary) | summaries say chains raise transplants but raise clearing difficulty, and a single failed donation breaks a chain | new leaves: 0
- S7 | search summaries only (matching with couples: arXiv 2304.12276, 2507.07490, 1104.0052, 2501.13043) | read in full: no (search summary) | summaries say Roth showed stable matchings may not exist with couples, restrictions (responsive preferences) restore existence, finding a stable matching may be NP-hard, and in real daycare markets with siblings stable matchings are consistently observed and in large random markets exist with probability tending to one | new leaves: 1
- S8 | search summaries only (obviously strategy-proof mechanisms: arXiv 1804.10512, 1805.04190, 2202.06660) | read in full: no (search summary) | summaries say obvious strategy-proofness is stronger than strategy-proofness, its approximation guarantees are worse in some settings, and lab experiments show people misreport in a second-price auction even though truth-telling is proved best | new leaves: 0 (supports the strategically simple leaf)
- One leaf (pricing algorithms and collusion) is my own with no search.

## Value leaves
### V: Electricity markets that set prices supporting the operator's schedule when power plants have start-up and minimum-output costs, so that no plant gains by self-scheduling or by misreporting
- topic: ECON.markets.commodity-and-electricity-market-design
- wants: system operators and regulators of wholesale power markets (day-ahead markets in the United States and block-order markets in Europe); generators and consumers
- state: works at cost
- worth: speculative: S1 gives no total; wholesale electricity markets are worth hundreds of billions a year (my general knowledge, not from S1), so even a small gain in efficiency or fewer strategic losses is large
- model: designed
- obstacles: S1: the scheduling problem is non-convex, so marginal-cost pricing does not exist as a clean theory; it says no mechanism achieves efficiency, cost recovery, revenue adequacy and incentive compatibility together; the Vickrey-Clarke-Groves mechanism is truthful but can run at a deficit; convex hull pricing reduces incentives to deviate but costs consumers more at competitive outcomes. A search result summary (arXiv 1605.05002 and 2012.13331, not opened) said the exact convex hull price is expensive to compute and that more efficient formulations exist. All are design and mathematical questions, not physics.
- practice: operators use side payments to cover losses of plants following the schedule and let plants self-schedule; S1 simulated about 40 percent of thermal capacity self-committing, "similar to the levels in markets today"
- math: a pricing rule for mixed-integer markets with a theorem trading off the four properties exactly (a characterisation of the best achievable compromise) and a polynomial-time algorithm for it
- mark: in source
- source: S1

### V: Electricity market rules whose prices lead investors to build the socially best mix of plants even when running costs are non-convex
- topic: ECON.markets.commodity-and-electricity-market-design
- wants: regulators planning decarbonised grids; investors in generation and storage
- state: works at toy scale
- worth: speculative: S1 warns that strategic bidding helps already-profitable generators and "could bias investment decisions" away from the welfare-maximising mix, but gives no figure
- model: designed
- obstacles: S1 names the problem as future work (resource mix, transmission constraints and reserve requirements not studied, and other pricing methods used by US operators not examined). This is a design and modelling question.
- practice: capacity markets and out-of-market payments patch the shortfall; I did not verify details here
- math: a theorem linking the pricing rule to the long-run equilibrium investment, with bounds on distortion from non-convexity
- mark: in source
- source: S1

### V: Auctions for very many related items (spectrum, airport slots, transport routes) in which bidders can truthfully and cheaply express complex preferences
- topic: ECON.markets.auction-design
- wants: governments selling spectrum and rights; telecom operators; any seller of items that are complements
- state: works at cost
- worth: S2: the combinatorial clock auction raised about 20 billion dollars in ten countries in 2012 to 2014, with one Canadian sale above 5 billion; the lost efficiency in experiments was 4 to 11 percent, which on sales of this size is large (my arithmetic, assuming the experimental loss carried over, which I do not know)
- model: designed
- obstacles: S2: the bundle space is exponential so bids are capped (500 of about 2 to the 98 bundles in Canada); bidders cannot answer demand queries accurately and explore a limited set (4 to 11 percent efficiency loss); the best practical designs are not incentive-compatible; no succinct bidding language fits spectrum valuations and any chosen language may favour some bidder; communication is exponential in the worst case if full efficiency is demanded. The machine-learning design in S2 beats the clock auction on simulated bidders only. Design question.
- practice: iterative clock auctions with a capped final round, widely used
- math: an elicitation mechanism with a proved bound on efficiency loss as a function of the number of queries and with approximate incentive-compatibility for realistic bidders (S2 proves the efficiency bound in terms of learning error but not incentive-compatibility)
- mark: in source
- source: S2

### V: Kidney exchange across hospitals and countries in which every hospital gains by contributing all its hard-to-match patients and the exchange still gets near the maximum number of transplants
- topic: ECON.markets.mechanism-design
- wants: national and international kidney exchange programmes; patients with end-stage kidney failure
- state: works at cost
- worth: S4: 673.7 million people with chronic kidney disease in 2021 and 1.5 million deaths; the number of extra transplants from full participation is not given by S4
- model: designed
- obstacles: S4: hospitals may withhold pairs from a national or international pool; Ashlagi and Roth proved lower bounds for rules that are individually rational and incentive-compatible, and "it remains open" whether any rule meets them, for single or repeated matching runs. This is a mathematical design question. Legal and ethical hurdles also exist (S4) and are not design questions.
- practice: programmes match within a pool and rely on goodwill and agreements between hospitals
- math: a mechanism with a proof that it is individually rational and incentive-compatible and attains the known lower-bound fraction of the maximum matching (or a proof that no such mechanism exists)
- mark: in source
- source: S4

### V: Kidney exchange policies that handle failed transplants, drop-outs and waiting, with long cycles and chains and proved long-term fairness for hard-to-match patients
- topic: ECON.markets.matching-markets
- wants: kidney exchange programmes; hard-to-match (highly sensitised) patients
- state: works at cost
- worth: speculative: S4 gives no figure; the stake is more transplants and fewer deaths on dialysis
- model: designed
- obstacles: S4: failure of one transplant breaks a cycle or chain so programmes cap cycle length; recourse and robust models exist but solving large instances to optimality is open; the best strategy over many runs is not the largest match now (matching more now can leave hard cases stranded); conclusions of dynamic studies depend heavily on modelling assumptions and studies disagree on whether waiting helps (S4 section 2.4, skimmed). Design and computation question; a part is empirical (departure rates).
- practice: integer-programming solvers run each matching run with hierarchical objectives; recourse policies tested in simulation
- math: an online matching policy with a proof of near-optimal long-run transplants and a bound on harm to hard-to-match patients under stated failure and arrival models; a solver for the robust two-stage problem at national size
- mark: in source
- source: S4

### V: Stable matching in markets with couples or other complementary preferences, with a guarantee that a stable outcome exists or is found
- topic: ECON.markets.matching-markets
- wants: medical residency matches, school and daycare systems with siblings, two-body academic hiring
- state: works at cost
- worth: speculative: no figure; weak because practice already works (see practice)
- model: designed
- obstacles: search summaries (S7, not opened) say Roth showed a stable matching may fail to exist with couples, finding one may be NP-hard, and restrictions such as responsive couple preferences restore existence. The summaries also say real daycare markets with siblings consistently have stable matchings and large random markets have them with probability tending to one. So the design gap is a worst-case gap, not a gap seen in use.
- practice: the residency match and daycare systems run heuristically and produce stable or near-stable results in practice
- math: a characterisation of the preference structures that guarantee existence and a polynomial algorithm there; already partially held in the literature
- mark: in source
- source: S7

### V: Allocation and trading rules that ordinary people can use well without reasoning about what others think, and that still reach good welfare or revenue
- topic: ECON.markets.mechanism-design
- wants: designers of school-choice, public-procurement, spectrum and bilateral-trade rules; people who cannot afford advisers
- state: works at toy scale
- worth: speculative: S5 gives no figure; the benefit is outcomes that do not depend on how sophisticated bidders are
- model: designed
- obstacles: S5: strategy-proof (dominant-strategy) rules are a small class that excludes attractive rules (for bilateral trade only posted prices meet budget balance and individual rationality), so designers must pick between rules that are easy to play and rules with good outcomes; S5 proposes a wider class (strategically simple) and leaves refinements open; S8 summaries say obviously strategy-proof rules have worse approximation guarantees in some settings and that people misreport in second-price auctions in lab tests. The theory has not been tested on real participants in anything I read. Design and mathematical question.
- practice: posted prices, serial dictatorship and deferred acceptance are used because they are easy to play; their limits on welfare are accepted
- math: a characterisation of the best welfare or revenue achievable under each notion of strategic simplicity, with an open refinement noted by S5
- mark: in source
- source: S5

### V: Agent-based simulations of a national economy that central banks and finance ministries use for forecasts and policy tests
- topic: ECON.markets.macroeconomic-and-agent-based-models
- wants: central banks, finance ministries, financial stability regulators
- state: works at toy scale
- worth: speculative: S3 gives no figure; the stakes are the cost of crises and of wrong interest-rate and fiscal choices
- model: fitted
- obstacles: S3: adjusting every agent's hidden variable so a large model tracks long time series is hard; initialisation needs scarce, incompatible micro-data; there is no general bounded-rationality framework to replace optimisation, so critics call the models ad hoc; external validity beyond the modelled region is argued, not shown. Some data-driven models forecast after shocks such as COVID-19 (S3, authors' own field). Mixed design, data and estimation question.
- practice: the dominant equilibrium models (DSGE) are calibrated to aggregate data and used by central banks; agent-based models are used in some housing and bank-stability studies (S3 and a search summary of the Bank of Italy and IMF work)
- math: estimation theory for simulation models: when the hidden micro-state and parameters are identifiable from aggregate and micro data, and an inference algorithm with a consistency proof that scales to millions of agents
- mark: in source
- source: S3

### V: A usable general theory of boundedly rational choice that replaces utility maximisation in economic models
- topic: ECON.markets.macroeconomic-and-agent-based-models
- wants: economists building models of households and firms; policy modellers
- state: stalled
- worth: speculative: if it existed, every model of behaviour (markets, macro, mechanism design) could predict people instead of idealising them
- model: fitted
- obstacles: S3's authors say "we currently lack an alternative general bounded rationality framework" and cite the one-size-fits-all convenience of optimisation as why it persists; they suggest comparing behavioural rules by out-of-sample forecasting. This is a modelling question, not a mechanical design one, so a result of the kind this project hunts is unlikely; recorded as a weak leaf.
- practice: ad hoc heuristics per application, tested by forecasting
- math: none seen
- mark: in source
- source: S3

### V: Dynamic pricing algorithms that learn from market feedback and provably cannot settle into tacit collusion
- topic: ECON.markets.pricing-and-revenue-management
- wants: competition authorities; retailers and platforms using automated prices; consumers
- state: works at toy scale
- worth: speculative: if learning pricers can raise prices above competitive levels without any agreement, the cost falls on consumers across online retail and travel; I have no figure
- model: designed
- obstacles: from my own knowledge, not from any page read in this pass: experimental studies of reinforcement-learning pricers (Calvano and co-authors, 2020) report supra-competitive prices in simulation; I did not open a page. Whether this occurs in real markets is empirical and unsettled, and the legal side is a regulation question. The design side is whether a pricing rule can be shown not to collude.
- practice: authorities audit by monitoring prices; no design standard exists to my knowledge
- math: a convergence theorem for learning pricers to competitive prices, or a certification test for a given algorithm
- mark: own
- source: prior

## Impressions
- The strongest leaves share the pattern "the rule works, but one clean property is missing, and a missing proof leaves a participant a reason to game it": electricity pricing with start-up costs (S1), kidney exchange that hospitals have no reason to game (S4), auctions that bidders can play well (S2). In each the authors blame the design of the rule and the mathematics, not physics.
- Surprise against my belief: combinatorial auctions are not a stalled technology; they have raised about 20 billion dollars (S2). The gap is efficiency and incentives at large scale, not adoption. Matching with couples is also weaker than I believed: real markets with couples or siblings show stable outcomes in practice (S7, summary only), so a theorem would add little.
- A mathematical result looks decisive for: the open question of incentive-compatible, individually rational kidney exchange (S4 says it is open); an exact trade-off for non-convex electricity pricing. It looks irrelevant or weak for: bounded rationality in macro models, estimation of agent-based models (data is the limit), and the collusion leaf (empirical).
- All simulations I read used learning or simulated bidders, not real ones; no page showed field evidence for the proposed fixes.

## Not covered
Econometrics (causal inference, weak instruments), platform economics, matching in school choice (the search returned nothing on it), commodity markets other than power, revenue management for airlines and hotels, central-bank digital markets, voting and fair division. I did not read the technical sections of S1, S2, S4 or S5.
