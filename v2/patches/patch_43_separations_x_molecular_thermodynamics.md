# Patch 43 (two-note): chemical process engineering against the thermodynamics of molecular machines

Written 28 November 2026 by patch worker K (Opus), in the two-note form.

**Notes read in full:** `ENG.chemical.value.md` (all fourteen value leaves, sources, impressions) and `LIFE.biophysics.result.md` (all twenty-six result leaves, sources and the "overturned by pages" paragraph). The two fields are far apart: plant-scale separation and reaction engineering, and the stochastic thermodynamics of single molecular machines.

**The question that drove it:** what does biology do that chemical engineering never does? Industry separates close mixtures by repeating an equilibrium step (a distillation tray, an extraction stage, a membrane pass) many times, and pays mostly in heat; the second-law efficiency of adsorption capture, for instance, is reported at 10 to 20 percent. A cell separates at a single site by spending chemical fuel to recheck each molecule (kinetic proofreading), and the result note holds exact laws for how much accuracy a given amount of fuel can buy.

**Method:** three web searches and one free arXiv query, summaries only, no page opened. Nothing is verified by one search. Worth statements are guesses. Statements marked "from memory" are mine and unchecked.

## Candidates, in my order

### K-5. Separation by proofreading: a fuel-driven carrier that rechecks each molecule, giving selectivity beyond the equilibrium binding ratio in one pass, with the fuel-for-selectivity law and a design that meets it

- **Where it came from:** the minimum-energy separation leaf (V-088: tight lower bounds for multi-component separations are "unknown", practice is heuristic sequences), read against kinetic proofreading (RP-1116: with n fuel-consuming recheck stages the error can fall to about the equilibrium error to the power n plus one) and the thermodynamics of copying (RP-1115: the reduction below equilibrium error is limited by the fuel's driving force, about a factor 10^-9 for one 20 k_B T fuel unit). A carrier in a membrane or a solvent that binds a target ion, then undergoes a fuel-driven irreversible step, and offers the bound molecule a second chance to fall off before release, is a separation stage folded into one molecule. The industry never does this: its carriers (extractants, sorbents) work at equilibrium, so the separation factor per contact is fixed by binding energies, and close mixtures need hundreds of stages.
- **Capability:** one-pass or few-pass separation of mixtures whose components differ only slightly: neighbouring rare-earth elements (which need long cascades of solvent-extraction stages, from memory), isotopes, lithium from sodium-rich brines, close-boiling organics. A molecule-scale analogue of the cascade, powered by chemical fuel or by an electrode instead of heat.
- **Model:** designed. The carrier's kinetic scheme (binding, fuel coupling, release and discard steps) is a finite Markov chain whose steady state is given exactly by the spanning-tree formula held in the same note (King-Altman and Hill). Rate constants are chemistry, but the scheme's shape, and so the reachable selectivity, is design.
- **Failure:** inside the model. An equilibrium carrier cannot exceed the binding ratio per contact, so separation work goes into repetition; a proofreading carrier with a badly shaped scheme wastes fuel on correct molecules or lets wrong ones through, and the search found that even the biological transporter models show regimes where the gain disappears.
- **Target:** (a) for a carrier with n discard steps per cycle and fuel driving force mu per step, the largest achievable separation factor in terms of the equilibrium factor, n and mu, with a matching scheme (the separation analogue of the copying bound); (b) the fuel spent per purified molecule at that factor, compared with the reversible minimum (the entropy of mixing) and with an equilibrium cascade reaching the same purity, giving a sharp condition on the mixture (separation factor near one, low feed concentration) under which proofreading beats staging in total energy; (c) the scheme that maximises throughput per unit of dissipation at a stated purity, using the uncertainty relation (RP-1113) to bound the spread of output purity.
- **Search result:** one search. Proofreading in membrane transport has been modelled for biological transporters only: a 2020 study proposes that a transporter with a slip pathway can raise selectivity sharply and reports a regime of unbounded selectivity; a companion paper says the extra selectivity is paid by leak of the driving ion; a 2021 preprint models the trade-off between fuel and error. Nothing found applies it to a man-made separation membrane or extractant, and no comparison with staged separation was found.
- **Worth:** speculative. Separation is roughly 10 to 15 percent of world energy use according to the value note (not verified here), but the owner asks not to weigh by industry size; the case here is that it is a new object (a carrier designed as a proofreading machine) for close mixtures where staging is the only tool, and the proof would say when the object is worth building.
- **Weak point:** making a synthetic carrier with a clean fuel-coupled discard step is laboratory chemistry, and the fuel itself costs money and must be removed from the product; the theorem cannot remove that. Electrochemically driven carriers may be the practical route.
- **Kin:** L-179 (catalytic cycle with selectivity squared, the same idea for reactions), V-603 (molecular pump in a membrane), RP-1115, RP-1116, L-181 (deracemisation plants).

### K-6. Swing-adsorption cycles run along thermodynamic geodesics: a lower bound on excess energy against cycle time, and the schedule that attains it

- **Where it came from:** the carbon-capture contactor and cycle leaf (V-096: cycles "designed for provably minimal pressure drop and energy"), read against the thermodynamic length bound (RP-1118: driving a system through a path of control parameters in time tau dissipates at least L squared over tau, where L is the length of the path in a metric fixed by the system's fluctuations; the best schedules follow shortest paths in that metric). A temperature and vacuum swing cycle is exactly a driven path in (temperature, pressure, purge) space, run fast because productivity matters.
- **Capability:** sorbent-based capture of carbon dioxide from air or flue gas with energy per tonne closer to the minimum at a stated productivity, and a known curve of energy against cycle time for choosing the operating point.
- **Model:** designed for the cycle schedule; fitted for the sorbent's isotherm and heat transfer.
- **Failure:** inside the model in part: schedules are chosen from a few standard step shapes and optimised by simulation, with second-law efficiency reported at 10 to 20 percent.
- **Target:** for a sorbent bed with stated isotherm and heat-transfer model, the metric in which excess dissipation is measured, a bound "excess energy at least L squared over cycle time" for any schedule, and the geodesic schedule that attains it; then the same beyond the slow-driving approximation.
- **Search result:** one search. Entropy-generation analyses of three- and four-step temperature swing cycles exist (2019), and a 2026 study maps an optimal geometric region for direct air capture beds; the "equal thermodynamic distance" idea was applied to distillation decades ago (Salamon and Andresen, from memory). No geodesic-schedule result for swing adsorption was found.
- **Worth:** modest guess. Much of the loss is sensible heat of the bed and heat-exchange limits, which the schedule only partly controls.
- **Weak point:** a guarantee and schedule for a process that already works; close to the control-guarantee class the owner rates low.
- **Kin:** V-096, RP-1118.

### K-7. How many reactors a network needs: the attainable region for first-order chemistry as a problem about phase-type distributions

- **Where it came from:** the reactor-network leaf (V-090: global certificates for reactor network synthesis, "attainable-region constructions beyond two dimensions") read against the statistical-kinetics bound (RP-1114: the waiting-time spread of any chain of n states is at least 1/n of its mean squared). For first-order reactions the outlet of any network of stirred tanks and recycles depends only on its residence-time distribution, and the distributions realisable with n tanks are exactly the phase-type distributions of order n, a class with a known theory and a famous open question (the minimal order of a representation, from memory).
- **Capability:** reactor networks for series-parallel chemistry (wanted intermediate in A to B to C) with the fewest units for a stated selectivity, and a certificate that no network of that size does better.
- **Model:** designed (network of units), fitted (rate laws).
- **Target:** the attainable selectivities with n units for first-order networks, and the smallest n reaching a target, from phase-type theory; then which parts survive for nonlinear rate laws, where mixing on small scales matters.
- **Search result:** one arXiv query. A recent mathematical paper titled "Attainable Regions of Dynamical Systems" exists (title only, not read), so the attainable region is receiving mathematical attention; the phase-type link was not found in this one query.
- **Worth:** small guess; a certificate for a design that is already done by engineers.
- **Weak point:** first-order chemistry is the easy case; real selectivity problems are nonlinear. Probably undone work more than a missing idea.
- **Kin:** V-090, RP-1114.

## Considered and not written up

- **Narrow escape and sparse catalyst sites:** the rigorous Berg-Purcell law says a few small sites capture nearly as well as a full surface; it suggests precious-metal catalysts as sparse islands, but in fuel cells low platinum loading brings a known extra transport resistance set by ionomer physics, which is outside any clean model.
- **Single-file diffusion and hierarchical zeolites:** the design formula for channels mixing single-file and open stretches is real but close to published "Murray's law" rules for hierarchical pores (from memory).
- **Cryo-electron microscopy and phase retrieval results:** nothing in process engineering waits on them.
- **Uncertainty relation and continuous drug plants:** plant quality spread is set by disturbances, not by molecular noise.
- **Vesicle shape theorems and emulsions:** no emulsion value in this value note; emulsions are held elsewhere.

## What I noticed

- The neighbouring-field question worked again. K-5 is the only candidate here I would defend, and it came straight from "biology spends energy to buy accuracy, chemical engineering spends heat to buy repetition".
- The chemical engineering value note is thin and mostly from memory (only three searches in its making), and its leaves are mostly optimisation certificates of the kind the owner rates low. A two-note patch inherits the weakness of its value note.
- The proofreading idea has now produced links in synthesis (patch 33), catalysis (L-179) and separation (K-5); the coordinator may want to group them as one family with three applications.

## Sources for the searches

- https://pmc.ncbi.nlm.nih.gov/articles/PMC7331977 , https://par.nsf.gov/servlets/purl/10249431 , https://dx.doi.org/10.1371/journal.pcbi.1007884 , https://arxiv.org/pdf/2111.01189 (proofreading in membrane transport and its fuel cost)
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7514765/ , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6851139/ , https://pubs.rsc.org/en/content/articlehtml/2026/ya/d5ya00336a (entropy generation and efficiency of swing adsorption)
- https://export.arxiv.org/api/query?search_query=all:%22attainable+region%22 (titles only)
