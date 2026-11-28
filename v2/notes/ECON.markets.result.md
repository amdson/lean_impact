# ECON.markets: Economics and market design (result pass)

## Before reading
This subfield produces results of five kinds. (1) Impossibility theorems about designed institutions: no trading mechanism can be efficient, budget balanced, voluntary and truthful at once (Myerson-Satterthwaite); no non-dictatorial voting rule is strategy-proof for three or more outcomes (Gibbard-Satterthwaite); no uniform linear price may support an efficient outcome when costs are non-convex. (2) Constructions with proved properties: deferred acceptance (stable and truthful for one side), second-price and virtual-value auctions, Vickrey-Clarke-Groves payments, marginal-cost tolls, simple approximately optimal mechanisms. (3) Complexity statements: winner determination in combinatorial auctions is NP-hard, counting stable matchings is #P-complete, matching with couples is NP-complete. (4) Estimation guarantees in econometrics: Neyman-orthogonal scores with cross-fitting, bias results for two-way fixed effects. (5) "Anything goes" theorems showing a fitted model puts little restriction on data (Sonnenschein-Mantel-Debreu). From memory before searching: Myerson 1981; Bulow-Klemperer; Kelso-Crawford and gross substitutes; Gale-Shapley and the rural hospitals theorem; Kojima-Pathak-Roth on couples; Shapley-Shubik assignment game; Littlewood's rule; Kleinberg-Leighton pricing regret; Roughgarden-Tardos price of anarchy; Lavaei-Low exactness of semidefinite relaxations; Gribik-Hogan-Pope convex hull pricing; Goodman-Bacon on staggered difference in differences.

## Sources
- S1 | https://arxiv.org/html/1706.03459 | read in full: no (abstract, introduction, contribution statement and the whole conclusion; not the network architectures, theorems in the appendix or the experiments) | Dutting, Feng, Narasimhan, Parkes, Ravindranath, optimal auctions through deep learning | new leaves: 3
- S2 | https://en.wikipedia.org/wiki/Myerson%E2%80%93Satterthwaite_theorem | read in full: yes | statement and extensions of the bilateral-trade impossibility theorem | new leaves: 1
- S3 | https://en.wikipedia.org/wiki/Combinatorial_auction | read in full: yes (the text part) | winner determination, VCG, combinatorial clock auction | new leaves: 2
- S4 | https://en.wikipedia.org/wiki/Locational_marginal_pricing | read in full: no (sections on shadow prices, non-convexities and uplift, the AC versus DC model note, missing money, day-ahead clearing; not the market-by-market descriptions) | locational marginal pricing | new leaves: 3
- S5 | https://en.wikipedia.org/wiki/Stable_marriage_problem | read in full: no (the instance example, complexity statements, truthfulness of deferred acceptance, rural hospitals theorem, related problems; not the history section) | stable matching | new leaves: 4
- S6 | https://en.wikipedia.org/wiki/Sonnenschein%E2%80%93Mantel%E2%80%93Debreu_theorem | read in full: no (statement, versions, implications for tatonnement, extensions to market demand and incomplete markets) | Sonnenschein-Mantel-Debreu theorem | new leaves: 1
- S7 | https://arxiv.org/html/1608.00060 | read in full: no (abstract, introduction through Neyman orthogonality and cross-fitting; not the theorems or applications) | Chernozhukov et al., double/debiased machine learning | new leaves: 2
- Note: WebSearch stopped working for this unit (the shared search budget was exhausted after the first query was refused), so no search was run for ECON.markets. The sources above were chosen from memory and fetched directly; no surveys of open problems were found in the way the earlier units did, and the open leaves are accordingly few and mostly marked own. Wikipedia returned "too many requests" on bursts; each page was then fetched alone.

## Result leaves
### R: Myerson's theorem: for selling one item to bidders with independent private values, the revenue-maximising auction allocates to the bidder with the highest non-negative virtual value (value minus the inverse hazard rate) and for regular distributions equals a second-price auction with a reserve price.
- topic: ECON.markets.auction-design
- status: proven
- detail: Myerson 1981; S1 calls it the seminal resolution of the single-item case. Extends to correlated values only under additional assumptions.
- type: optimal mechanism characterisation
- used: reserve prices in online advertising and procurement
- mark: in source
- source: S1
### R: The revenue-optimal auction for two or more items (even two bidders and two items) is not analytically understood; only partial characterisations exist (Manelli-Vincent, Pavlov, Haghpanah-Hartline, Daskalakis et al., Giannakopoulos-Koutsoupias, Yao).
- topic: ECON.markets.auction-design
- status: open
- detail: S1 introduction. Algorithmic advances (Cai, Daskalakis and Weinberg; Hart and Nisan; Babaioff et al.) apply mostly to the weaker Bayesian incentive compatibility, not dominant-strategy.
- type: characterisation
- used: not used
- mark: in source
- source: S1
### R: Auctions designed by neural networks (RegretNet, RochetNet) recover essentially all known optimal auctions and find new mechanisms for settings where the optimum is unknown, with generalisation bounds on revenue and on expected ex post regret (a measure of how much a bidder can gain by lying); approximate, not exact, dominant-strategy incentive compatibility.
- topic: ECON.markets.auction-design
- status: partial
- detail: Dutting et al. (S1). Open challenges listed in S1: interpretability of learned mechanisms, building in structure from economic theory, scaling to large systems, and robustness certificates for economic properties (a proof that the learned rule is truthful within a stated bound). An error in the combinatorial-feasibility definition of an earlier version was corrected.
- type: computed design with statistical guarantee
- used: research; follow-on work in ad auctions
- mark: in source
- source: S1
### R: Winner determination in a combinatorial auction (choose the revenue- or value-maximising allocation of bundles to bidders) is NP-hard, as it is equivalent to weighted set packing, and cannot be approximated well in general; the Vickrey-Clarke-Groves payment rule makes truthful bidding dominant for efficiency but can give low revenue and be vulnerable to collusion, and the combinatorial clock auction is prone to raising rivals' costs.
- topic: ECON.markets.auction-design
- status: proven
- detail: S3 states NP-hardness, the set-packing formulation, VCG and the clock auction weaknesses; the inapproximability exponent (square root of the number of items) is from memory (Lehmann, O'Callaghan, Shoham 2002, not checked).
- type: complexity plus incentive weakness
- used: spectrum auctions, truckload and procurement auctions
- mark: in source
- source: S3
### R: Design a combinatorial auction that is efficient, revenue-sound, collusion-resistant and computable at scale, with stated incentive properties.
- topic: ECON.markets.auction-design
- status: open
- detail: S1 conclusion: concerns about low revenue and vulnerability to collusion mean there is no complete understanding even for efficient combinatorial auctions, let alone revenue-optimal ones. What is missing: a mechanism class with a proof of all four properties, or an impossibility theorem.
- type: mechanism design problem
- used: not used
- mark: in source
- source: S1
### R: One public price per good (competitive or Walrasian equilibrium) clears a market where participants have values for bundles only for restricted valuation classes: it exists whenever all valuations satisfy gross substitutes (Kelso-Crawford) and exactly when a certain linear relaxation of the allocation problem has an integral solution; for general bundle valuations it can fail to exist, and then no uniform linear price supports the efficient allocation.
- topic: ECON.markets.auction-design
- status: proven
- detail: Kelso and Crawford 1982; Gul and Stacchetti 1999; Bikhchandani and Mamer 1997 (own, from memory, not checked). What is missing: a pricing rule for bundle markets with a stated, bounded departure from one price per good, with proved incentive and budget properties; such markets are wanted for local energy trading.
- type: existence theorem with failure boundary
- used: matching-market and ascending-auction design
- mark: own
- source: prior
### R: Bulow-Klemperer theorem: an efficient second-price auction with one more bidder earns at least as much revenue as the optimal auction with the original number of bidders, for independent identically distributed regular values, without knowing the distribution.
- topic: ECON.markets.auction-design
- status: proven
- detail: Bulow and Klemperer 1996 (own, from memory, not checked). Says attracting entry beats fine-tuning the reserve.
- type: prior-free robustness
- used: justifies simple auctions
- mark: own
- source: prior
### R: Simple mechanisms are within a constant factor of optimal revenue for selling many items: for an additive buyer with independent item values, the better of selling items separately and selling the grand bundle earns at least a constant (one sixth) of the optimal revenue; for several buyers, sequential posted prices and similar simple rules give constant approximations.
- topic: ECON.markets.mechanism-design
- status: proven
- detail: Babaioff, Immorlica, Lucier, Weinberg 2014; Chawla, Hartline, Malec, Sivan 2010 (own, from memory, not checked). The exact best constants and settings with complementarities remain open.
- type: approximation by simple designs
- used: practice of posted prices and bundling
- mark: own
- source: prior
### R: Myerson-Satterthwaite theorem: when a buyer and a seller each hold a private value for an item and the value ranges overlap in more than one point with strictly positive densities, no mechanism is simultaneously individually rational, weakly budget balanced, incentive compatible in Nash equilibrium and ex post efficient; with many buyers and sellers the inefficiency vanishes asymptotically for private goods (but is aggravated for public goods), and efficiency is attainable if initial ownership is split 50-50.
- topic: ECON.markets.mechanism-design
- status: proven
- detail: Myerson and Satterthwaite 1983, extensions as listed in S2 (read in full). Not about repeated or networked trade.
- type: impossibility with escape routes
- used: explains why bilateral negotiation loses gains from trade
- mark: in source
- source: S2
### R: Approximately efficient bilateral trade: some budget-balanced, individually rational, Bayesian incentive-compatible mechanism achieves a constant fraction of the first-best gains from trade for every pair of value distributions, a constant of about 1/8 proved in 2022 and improved since; the best achievable constant is not settled.
- topic: ECON.markets.mechanism-design
- status: partial
- detail: Deng, Mao, Sivan, Wang 2022 and later improvements (own, from memory, not checked; I am unsure of the exact constants). What is missing: the tight constant and extensions to many traders with network constraints.
- type: approximation of an impossible ideal
- used: not used
- mark: own
- source: prior
### R: Gibbard-Satterthwaite and Arrow: any voting or choice rule over three or more outcomes with unrestricted preferences that is onto is either dictatorial or manipulable; no ranked voting rule satisfies unanimity, independence of irrelevant alternatives and non-dictatorship; the revelation principle shows that restricting attention to truthful direct mechanisms loses nothing.
- topic: MSC-91
- status: proven
- detail: Gibbard 1973, Satterthwaite 1975, Arrow 1951, Myerson and Gibbard revelation principle (S2 cites the revelation principle in passing; the rest from memory, not checked). Restricted domains (single-peaked preferences, quasi-linear utilities) escape the theorem.
- type: impossibility theorems
- used: guides rule design where payments are allowed
- mark: own
- source: prior
### R: Envy-free division of a cake among any number of agents with a bounded number of cuts and queries exists as a finite protocol (Aziz-Mackenzie 2016), though with an enormous bound.
- topic: MSC-91
- status: partial
- detail: Aziz and Mackenzie 2016 (own, from memory, not checked). What is missing: a protocol with a practical bound, and the matching lower bound.
- type: construction with a bound
- used: not used
- mark: own
- source: prior
### R: Gale-Shapley deferred acceptance always finds a stable matching (no pair prefers each other to their partners) in at most n^2 proposals, giving the proposing side its best stable partner; it is truthful, and even group strategy-proof, for the proposing side but not for the other side.
- topic: ECON.markets.matching-markets
- status: proven
- detail: Gale and Shapley 1962; Dubins-Freedman and Roth for the incentive properties; S5 states them. There can be many stable matchings (the S5 three-by-three example has three).
- type: algorithm with truthfulness property
- used: US hospital-residency matching, school choice, content delivery assignment
- mark: in source
- source: S5
### R: Rural hospitals theorem: in the hospitals and residents problem, the set of assigned doctors and the number of filled positions at each hospital are the same in every stable matching, and a hospital with an empty position receives the same doctors in all stable matchings.
- topic: ECON.markets.matching-markets
- status: proven
- detail: Roth 1984-1986; stated in S5. Fails with couples.
- type: invariant over all solutions
- used: shows rural hospital shortages cannot be fixed by choosing among stable matchings
- mark: in source
- source: S5
### R: Counting the stable matchings of an instance is #P-complete; the hospitals and residents problem with couples is NP-complete (a stable matching may not exist); deciding whether a popular matching exists in the roommates setting is NP-complete.
- topic: ECON.markets.matching-markets
- status: proven
- detail: Irving and Leather 1986; Ronn 1990; Gupta, Misra, Saurabh, Zehavi 2021 (S5 reference list and text). Kojima, Pathak, Roth 2013 show a stable matching with couples exists with high probability in large markets when couples are few (own, from memory, not checked). What is missing: a mechanism for couples with a worst-case guarantee.
- type: complexity classification with an average-case escape
- used: the resident match handles couples heuristically
- mark: in source
- source: S5
### R: In the assignment game (matching with transferable utility), the set of stable outcomes (the core) is non-empty, equals the set of optimal solutions of the dual linear program together with an optimal matching, and an ascending auction finds the minimum market-clearing prices.
- topic: ECON.markets.matching-markets
- status: proven
- detail: Shapley and Shubik 1971; Demange, Gale, Sotomayor 1986 (own, from memory, not checked). Applies to unit-demand agents; beyond that see the gross-substitutes leaf.
- type: price existence with a constructive method
- used: assignment and ad-slot auctions
- mark: own
- source: prior
### R: Maximising the number of transplants in kidney exchange with cycles capped at length three is NP-hard, while with unbounded cycle length it is a polynomial matching problem; integer-programming formulations with a cycle-size cap solve national-scale instances in practice.
- topic: ECON.markets.matching-markets
- status: proven
- detail: Abraham, Blum, Sandholm 2007 (own, from memory, not checked). The cap is set by the need to carry out all operations simultaneously.
- type: complexity with a practical algorithm
- used: national kidney exchange programmes
- mark: own
- source: prior
### R: Locational marginal prices (the shadow price of the power-balance constraint at each node of the optimal dispatch problem with transmission limits) support the efficient dispatch when costs are convex, give a non-negative congestion rent to the network operator, and separate across a congested line.
- topic: ECON.markets.commodity-and-electricity-market-design
- status: proven
- detail: Schweppe and co-workers 1988, as described in S4: the price is the incremental cost to the system of one more kilowatt-hour at the node after optimal redispatch. Most systems use a DC (linear) network model, so constraints from reactive power are not priced (S4).
- type: duality-based pricing
- used: PJM, MISO, ERCOT, New York, New England, New Zealand, Singapore
- mark: in source
- source: S4
### R: With non-convex costs (start-up, no-load costs, minimum output, ramp limits, indivisibilities) there are instances in which no uniform per-megawatt-hour prices make the efficient commitment a profit-maximising choice for every generator, so marginal-cost prices cause losses and require make-whole (uplift) payments; no single pricing scheme is known that is efficient, revenue-adequate, cost-covering and incentive-compatible.
- topic: ECON.markets.commodity-and-electricity-market-design
- status: partial
- detail: S4 states that start-up and no-load costs are not in the price, that make-whole payments are standard, and that Liberopoulos and Andrianesis (2016) compare several schemes by price, uplift and profit; convex-hull pricing (Gribik, Hogan, Pope 2007, from memory) minimises uplift but is not incentive compatible in general. What is missing: a pricing rule with proved bounds on uplift and on strategic gain, or an impossibility theorem covering the combination.
- type: no-uniform-price result with competing schemes
- used: uplift in all unit-commitment markets
- mark: in source
- source: S4
### R: Clearing an electricity market on the exact alternating-current network (non-convex power flow) together with yes/no commitment decisions, in the time the market allows, with prices that have a meaning; exactness of convex (semidefinite or second-order cone) relaxations is proved only for restricted cases such as radial (tree) networks under conditions on the data.
- topic: ECON.markets.commodity-and-electricity-market-design
- status: open
- detail: Lavaei and Low 2012 and Farivar and Low 2013 for the tree-network exactness (own, from memory, not checked); S4 notes DC models used in practice miss reactive-power effects. What is missing: relaxation quality bounds for meshed networks with integer decisions and a definition of prices from them.
- type: relaxation exactness and pricing
- used: not used
- mark: own
- source: S4
### R: Market rules for millions of small distributed resources (home batteries, vehicles, heaters) with provable feeder limits, budget balance and truthful reporting.
- topic: ECON.markets.commodity-and-electricity-market-design
- status: open
- detail: Myerson-Satterthwaite (S2) says exact efficiency with truthful, voluntary, budget-balanced trade is impossible for two parties but that inefficiency vanishes asymptotically with many buyers and sellers of private goods; network constraints (a public good aspect) break this. What is missing: a mechanism with a quantified loss and a proof of feeder feasibility.
- type: mechanism for many agents under network constraints
- used: not used
- mark: own
- source: S2
### R: Littlewood's rule: for two fare classes and a capacity, protect for the high fare the number of seats y at which the probability that high-fare demand exceeds y equals the ratio of low fare to high fare; this is optimal for the static two-class problem, and the nested multi-class problem has an optimal nested policy (Brumelle-McGill).
- topic: ECON.markets.pricing-and-revenue-management
- status: proven
- detail: Littlewood 1972; Brumelle and McGill 1993 (own, from memory, not checked). Heuristics (expected marginal seat revenue) are widely used for more classes.
- type: optimal threshold
- used: airline and hotel revenue management
- mark: own
- source: prior
### R: Learning to price with unknown demand has regret of order log log T against a single buyer with a fixed unknown value, order sqrt(T) when values are drawn independently from an unknown regular distribution, and order T^(2/3) against adversarial values, all tight.
- topic: ECON.markets.pricing-and-revenue-management
- status: proven
- detail: Kleinberg and Leighton 2003 (own, from memory, not checked). What is missing: tight rates with inventory constraints and strategic buyers.
- type: tight regret bounds
- used: informs dynamic pricing algorithms
- mark: own
- source: prior
### R: Selfish routing: with linear latency functions the cost of the equilibrium traffic pattern is at most 4/3 of the optimum, and marginal-cost tolls make the equilibrium optimal; Braess's paradox shows adding capacity can raise equilibrium cost.
- topic: ECON.markets.platform-and-network-economics
- status: proven
- detail: Roughgarden and Tardos 2002; Beckmann, McGuire, Winsten 1956 for tolls (own, from memory, not checked). The bounds for higher-degree latency are larger; congestion-pricing designs for city networks are not covered.
- type: price-of-anarchy bound with a corrective rule
- used: congestion pricing designs
- mark: own
- source: prior
### R: Sonnenschein-Mantel-Debreu theorem: for an exchange economy of rational utility-maximising agents, the aggregate excess demand function can be any continuous function that is homogeneous of degree zero and satisfies Walras's law (even with homothetic preferences, and extended to market demand and to incomplete markets); hence individual rationality does not imply a unique equilibrium, downward-sloping demand or convergence of price adjustment (tatonnement).
- topic: ECON.markets.macroeconomic-and-agent-based-models
- status: proven
- detail: Sonnenschein 1973, Mantel 1974 and 1976, Debreu 1974; Andreu 1982 and Chiappori-Ekeland 1999 for market demand (S6). Raises the question whether general-equilibrium models make testable predictions; Solow draws a parallel conclusion for macro models.
- type: anything-goes theorem
- used: caution in using representative-agent microfoundations
- mark: in source
- source: S6
### R: Double/debiased machine learning: using a Neyman-orthogonal score (insensitive to first-order errors in nuisance estimates) together with cross-fitting (estimating nuisances on one part of the data and evaluating on another), a low-dimensional causal parameter is estimated at the root-N rate with valid confidence intervals even when the nuisance functions are estimated by machine learning at slower-than-root-N rates, provided the product of the nuisance estimation errors converges fast enough.
- topic: ECON.markets.econometrics
- status: proven
- detail: Chernozhukov, Chetverikov, Demirer, Duflo, Hansen, Newey, Robins (S7, abstract and introduction read; the theorems were not). Naive plug-in of machine learning estimators is biased by regularisation and by overfitting, which orthogonalisation and sample splitting remove respectively.
- type: estimation guarantee under high-dimensional nuisance
- used: widely used in applied causal inference
- mark: in source
- source: S7
### R: Valid inference when the nuisance estimators do not meet the rate condition above (for example under strong dependence, weak identification or very high-dimensional nuisance), with a statement of what the data cannot determine.
- topic: ECON.markets.econometrics
- status: open
- detail: The rate condition is stated in S7; settings outside it are not covered by its theorems. What is missing: guarantees with honest uncertainty where identification is weak, relevant to advice that must withhold a recommendation when data cannot support it.
- type: inference beyond a rate condition
- used: not used
- mark: own
- source: S7
### R: In a difference-in-differences design with staggered treatment timing and heterogeneous effects, the common two-way fixed effects estimator can put negative weights on some group-time effects and be biased even in sign; estimators that compare only to not-yet-treated or never-treated groups are consistent under parallel trends.
- topic: ECON.markets.econometrics
- status: proven
- detail: Goodman-Bacon 2021; de Chaisemartin and D'Haultfoeuille 2020; Callaway and Sant'Anna 2021 (own, from memory, not checked). Parallel trends itself is an untestable assumption in the post-treatment period.
- type: bias characterisation with corrected estimators
- used: applied policy evaluation
- mark: own
- source: prior

## Link hints
- Walrasian price existence and failure with V-017: states exactly the classes where one public price per good exists and the proved failure for general bundles.
- Combinatorial auction NP-hardness and VCG weaknesses with V-017: computational and incentive obstacles to bundle bidding with clean prices.
- RegretNet learned auctions with V-017: computed mechanisms with approximate incentive guarantees for bundle bidding, awaiting certificates.
- LMP as dual variables with V-159: the convex-case pricing result that the true AC market would have to generalise.
- Non-uniform-price result for non-convex costs with V-159: why commitment decisions break prices.
- AC relaxation exactness (open) with V-159: the exactness conditions needed for a priced AC market.
- Myerson-Satterthwaite and many-trader efficiency with V-161: impossibility for few traders, escape with many; network constraints missing.
- Approximately efficient bilateral trade with V-161: constant-fraction efficiency as a design target for small-agent markets.
- Selfish routing price of anarchy and tolls with V-279: designed city networks with proved equilibrium cost bounds.
- Double machine learning with V-366: field-by-field input rates whose payback is shown by valid inference.
- Double machine learning (open beyond the rate) with V-372: honest error bars and withholding recommendations.
- Staggered difference-in-differences bias with V-366: shows when a payback claim is biased.
- Stable matching and assignment-game prices with V-561: matching of shippers to hub capacity with price and stability guarantees.
- Learning-to-price regret with V-297: tight regret bounds as a model for investment signals under uncertainty (loose link).

## Impressions
This subfield is the opposite of the others in this pass: its most transferable results are proved impossibility and no-uniform-price theorems, each of which tells a market designer which combination of properties cannot be had, together with escape routes (many agents, restricted valuations, partial ownership). The open items most amenable to machine checking are the pricing-with-non-convexities question (V-017, V-159) and the combinatorial auction design problem; both are stated precisely enough to prove or refute. Learned mechanisms (S1) show a route to computed designs whose certificates are the missing part.

## Not covered
Because search failed, nothing from the platform-economics, macroeconomic and agent-based literatures beyond one theorem each. Not covered at all: social choice beyond one leaf, fair division beyond one leaf, contract theory, financial market microstructure, option pricing and incomplete markets in finance, game-theoretic learning dynamics (some in COMP.ai), network formation games, and macro identification (Lucas critique, DSGE estimation).
