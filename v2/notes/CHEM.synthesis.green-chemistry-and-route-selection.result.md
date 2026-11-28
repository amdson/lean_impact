# CHEM.synthesis.green-chemistry-and-route-selection: Green chemistry and route selection (result pass)

## Before reading
Green chemistry has few theorems of its own; its results are of four kinds. (1) Thermodynamic floors and exact identities that bound any route (the Gibbs energy of a net conversion does not depend on the route, a catalyst cannot move an equilibrium, polymers have a ceiling temperature, azeotropes cannot be crossed by simple distillation). (2) Linear-algebra results about footprints (the life-cycle inventory recursion, the effect of co-products, hub sensitivities). (3) Solvable or convex design problems for cascades, such as maximising the minimum driving force of a pathway as a linear programme. (4) Open predictive problems where the obstacle is a missing model: predicting a footprint from structure with a stated error, predicting a reaction in a new solvent, transferring a ball-mill recipe between mills, bypassing the scaling limit on nitrogen reduction. Already held: second-law minimum separation work (RP-830), mass-conserving routes, retrosynthesis search and its multi-objective version, tree cost versus shared-intermediate cost, smallest set of starting materials, equilibrium as a convex problem, optimal convergent coupling order, and in the engineering topic the tangent-plane criterion and flowsheet synthesis. I do not repeat those. Unaided list before reading: Hess floor; Leontief recursion; allocation of co-products; structure-based footprint prediction; hub chemicals; max-min driving force; ball-mill scale-up; solvent effects and transfer; Gibbs-Konovalov; catalyst turnover and loss; E-factor floor; nitrogen scaling limit; ceiling temperature; Pareto front by weighted sums.

## Sources
- S1 | https://arxiv.org/pdf/2603.15686 (Chen, Langhorst, Noehl, Oberschelp, Pillich, Schilling, Bardow, Life cycle assessment for all organic chemicals, March 2026) | read in full: no (abstract, introduction, method summary, section 3 validation, hub chemicals section, closing section; supplement and the figures not read) | automatic life-cycle inventories for 70,000 organic chemicals from retrosynthesis and machine learning, validated against three databases | new leaves: 4
- S2 | https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003483 (Noor and others, pathway thermodynamics highlights kinetic obstacles in central metabolism) | read in full: no (abstract, introduction, the flux-force and max-min driving force methods text, shadow prices, first discussion paragraph; the pathway-by-pathway results not read) | linear programme for pathway driving force | new leaves: 1
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12910137/fullTextXML (Templ and Borchardt, isolating single impact, cumulative energy, aging and liquid-assisted grinding effects in mechanochemical reactions, Angewandte Chemie 2026) | read in full: no (abstract, introduction, conclusion; experimental sections not read) | impact-driven versus aging reactions in a single-ball mill | new leaves: 2
- S4 | https://arxiv.org/pdf/2506.07619 (Boyne and others, the Catechol benchmark, time-series solvent selection data) | read in full: no (abstract, introduction, conclusions and limitations; model comparisons not read) | why yield in unseen solvents is hard to predict | new leaves: 1
- S5 | https://arxiv.org/pdf/2605.07521 (Hastedt, Zhang, del Rio Chanona, Pareto-optimal synthesis planning, May 2026) | read in full: no (abstract and introduction) | multi-objective planning; already held as a leaf in the retrosynthesis note | new leaves: 0 (feeds the weighted-sum leaf)
- Search summaries only: (a) web search on life-cycle assessment data gaps (CRYSTAL; AuLCA, a Green Chemistry 2026 paper combining reaction networks, first-principles energy estimates and mass-based propagation; a graph neural network study that says structure-only prediction of impacts "remains a rough approximation") | read in full: no (search summary); (b) web search on mechanochemistry scale-up (reviews that call for reporting standards; a 2025 vibratory-mill paper reporting that the Hertz contact model becomes unreliable above about 10 metres per second; scale-up not linear in mill size) | read in full: no (search summary) | new leaves: 0
- Contradicted belief: I expected structure-based footprint prediction to be limited mainly by the ability to find the real industrial route. S1 reports that when the predicted last step matches the reference route the prediction is good (Pearson 0.9, mean absolute relative error 19 percent) and the main error comes from route mismatch, but also that the two reference databases disagree with each other by about as much as the method differs from them, so "ground truth" is itself uncertain.

## Result leaves
### R: Route-independent thermodynamic floor: the minimum work (more precisely the minimum exergy input) to convert a given feedstock mixture into a given product mixture under given ambient conditions depends only on the initial and final states, so every route, however many steps, has the same floor, equal to the Gibbs energy change of the net conversion plus the minimum separation work of the product and by-product mixtures (RP-830); a certified lower bound on the footprint of a route that exists only as a laboratory procedure therefore follows from tabulated thermodynamic data, while an upper bound (the "ceiling") needs the mass and energy balances of a specific plant design and is not provided by theory.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: Hess's law and the second law (a state function argument), from memory. Missing: a computed ceiling in the sense of V-1304: an upper bound on energy and material use for any design that realises a stated procedure at scale, which would have to include heat recovery, solvent recovery and yield losses with stated assumptions; no result gives it. Gap between floor and the real footprint is typically one to two orders of magnitude for fine chemicals (from memory, not checked here).
- type: state-function lower bound
- used: used implicitly in exergy analysis
- mark: own
- source: prior

### R: Life-cycle inventory is a linear system: if A is the matrix of inputs of each process per unit output and B the matrix of emissions per unit output, the total emissions to make a demand vector y are B (I - A)^(-1) y, and the series for (I - A)^(-1) converges (all entries nonnegative) exactly when the spectral radius of A is below 1 (the Hawkins-Simon condition, a productive economy), with the error from truncating the supply chain after k tiers at most of order the spectral radius to the power k over (1 minus it); the sensitivity of the footprint of product j to the footprint of chemical i is an entry of this inverse, so hub chemicals can be ranked exactly by sums of entries.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: Leontief and the input-output form of life-cycle assessment (Heijungs and Suh; from memory, not read). Missing: a version for networks whose inputs themselves have to be predicted (as in S1), with an error bound on the footprints that propagates the prediction error of each node through the inverse; recycling loops of solvent and catalyst make the spectral radius close to 1 in some designs.
- type: exact linear model with convergence condition
- used: yes, in life-cycle assessment software
- mark: own
- source: prior

### R: Co-products make the footprint of a single product ambiguous: when a process makes several products, the technology matrix has more columns than rows or is singular unless extra information is added, so the footprint per product is not determined by mass and energy balances alone; allocation rules (by mass, energy or price), or system expansion (crediting avoided production), each give a different answer, and there is no allocation rule that is both forced by physics and valid for all cases.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: A linear-algebra fact (non-square system), from memory, with the attribution to Heijungs not checked. Consequence for route scoring: a score computed "from the route graph alone" (V-1303) is defined only after a rule is fixed; a certified bracket (V-1304) can use the range over all admissible allocations rather than one number.
- type: non-uniqueness result
- used: yes, standards fix a hierarchy of allocation choices
- mark: own
- source: prior

### R: Structure-only footprint prediction has an empirical error but no guarantee: a framework that finds retrosynthetic routes for an organic chemical, balances the reaction equations, predicts yield, energy and auxiliary demand with decision trees trained on industrial data, and takes the best route through a combined reaction network, gave life-cycle inventories for about 70,000 organic chemicals (110,000 datasets), 40 times the largest existing database, which holds fewer than 2,000 chemicals among 40,000 to 60,000 traded; in leave-one-out tests on three databases more than 73 percent of climate impact predictions fall within a factor of 2 (the cost-engineering class 5 range), which is as good as the agreement between two existing databases; when the last predicted reaction step equals the reference route the Pearson correlation is 0.9 and mean absolute relative error 19 percent; the error grows with the number of predicted steps.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: partial
- detail: From S1. What is missing: a route score with a stated, proven or calibrated error that holds for new chemistries outside the databases (the authors say "all models are wrong", that LCA lacks a definitive ground truth, and that the pathways found are environmentally optimised, not necessarily those used industrially); and a rule that stops the error compounding with the number of steps (a bound on error in terms of the error per step).
- type: empirical predictor without a bound
- used: published as an open database
- mark: in source
- source: S1

### R: Hub chemicals depend on the impact category: a chemical is a "hub" for climate impact if a 10 percent cut of its footprint cuts the climate impact of more than 2 percent of the downstream chemicals computed from the combined reaction network; 52 hubs were found, switching from fossil to bio-based ethanol lowers climate impact for more than 2,000 downstream products, nitric acid acts on more than 2,800 chemicals for ozone depletion (through nitrous oxide) but little for other categories, and ozone depletion and marine eutrophication correlate least with climate change.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: partial
- detail: Empirical result from S1 (hub section read). Missing: a prediction of which chemical is a hub from a theorem about the network (the sensitivity identity above gives it exactly once the network and its inventories are known, so the open part is the data); a choice of a hub-chemical replacement that is improved in all categories simultaneously (a multi-objective statement with no known guarantee).
- type: sensitivity ranking on a computed network
- used: not used outside the field
- mark: in source
- source: S1

### R: Weighted sums miss routes: if a route is chosen by minimising a weighted sum of cost, footprint and other objectives, only points on the convex hull of the Pareto front can be found (the supported solutions); a route that is Pareto optimal but lies in a dent of the front is never selected by any choice of weights, and the number of Pareto-optimal routes can grow exponentially with route length in a graph.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: Standard multi-objective optimisation (Geoffrion 1968, from memory). Connection: a planner that generates a Pareto front by weighted scalarisation (S5, abstract read) finds supported points exactly; a guarantee covering unsupported points needs a non-scalarising search; the gap for synthesis is a tight lower-bound estimate for each objective (held leaf).
- type: limit of scalarisation
- used: yes, in multi-objective optimisation
- mark: own
- source: S5

### R: Max-min driving force: for a pathway of reactions with standard Gibbs energies and metabolite (or reagent) concentrations bounded between minimum and maximum, the largest B such that every step has driving force at least B is the optimum of a linear programme in the logarithms of the concentrations (Gibbs energy of each step is linear in the log concentrations), the maximum is a tight bound (no concentrations inside the bounds do better), its dual variables (shadow prices) say which step or concentration limits it, and for a linear pathway with equal enzyme activities it equals the solution that minimises total enzyme mass; the ratio of forward to backward flux of a step is exp(-ΔG/RT) exactly, so a driving force of 7.3 kilojoules per mole means a net flux fraction (flux-force efficacy) of 0.90.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: Noor, Bar-Even, Flamholz and coauthors 2014 (methods text read; the proof of equivalence with enzyme mass is in the supplement, not read). Inputs are estimated by a group contribution method, so the answer is only as good as those Gibbs energies; kinetic constants are not included. Missing: the extension to cascades of mixed chemical and enzymatic steps with solvent-dependent equilibria and incompatibility constraints (V-1308), and a convex enzyme-cost version with full rate laws and bounds on error (from memory, a related convex formulation exists).
- type: convex design criterion for a cascade
- used: yes, to rank metabolic pathways and engineered routes
- mark: in source
- source: S2

### R: Impact-complete mechanochemical reactions are linear in cumulative energy: in a single-ball mixer mill with controlled ball mass and frequency, the Wittig olefination (solid reactants) reaches yields that rise almost linearly with cumulative impact energy (number of impacts times energy per impact) and conversion occurs only during milling, whereas the Finkelstein halogen exchange continues to react after milling stops (aging) with an extent that correlates with the single-impact energy; liquid-assisted grinding additives modulate but do not replace the impact-driven regime.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: partial
- detail: Experimental findings for two reactions (S3, abstract and conclusion read); a classification into two types. Missing: a theory that predicts which type a reaction belongs to from its reagents and a kinetic law for the aging type; whether the linear law holds in other mills is not shown.
- type: empirical law for a model reaction
- used: proposed as a calibration benchmark between mills
- mark: in source
- source: S3

### R: Transfer of a mechanochemical recipe between mills has no law: the same reaction run in a planetary mill, a mixer mill, a resonant acoustic mixer and a twin-screw extruder deposits energy in different forms (impacts of different energy and frequency, shear), and the cumulative-energy correlation of S3 holds for one reaction in one mill; what is missing is a rule, even approximate, that maps mill type, jar size, ball mass, filling and frequency to a dose that predicts yield, with a stated range of validity (Hertz contact estimates of impact force are reported unreliable above about 10 metres per second).
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: open
- detail: S3 states the aim in its introduction (predict outcome, ensure reproducibility, transfer between devices) and offers the single-ball isolation protocol as the first step; the Hertz remark is from a search summary. A candidate approach is dimensional analysis with two or three dimensionless groups; nothing proves they suffice.
- type: missing similarity law
- used: not used
- mark: in source
- source: S3

### R: Yield in an unseen solvent is not predicted: in a flow dataset of over 1,200 process conditions for the rearrangement of allyl-substituted catechol in many solvents, regression and transfer learning models struggled because of non-stationarity, noise that varies with conditions and, most of all, the lack of a good solvent description (featurisation); a solvent such as acetic acid can open side reactions even at trace concentration; the authors conclude that lack of data, not of algorithms, is the first obstacle and that models should predict the probability that the reaction happens at all, not only the yield.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: open
- detail: From S4 (conclusions and limitations read; the data covers two reactions). What is missing: a solvent representation, or a physical model, with a stated accuracy for predicted yield in a solvent that was not in the training data, which a green solvent replacement needs (V-1309).
- type: out-of-distribution prediction gap
- used: not used
- mark: in source
- source: S4

### R: Accuracy needed to predict a solvent effect from first principles: by transition-state theory the ratio of rate constants in two solvents is exp(-(difference of the activation free energies)/RT) and the activation free energy changes by the difference between the solvation free energies of the transition state and of the reactants, so an error of 1 kilocalorie per mole in the solvation free-energy difference gives a factor of about 5.4 in rate at room temperature and 1.4 kilocalories per mole a factor of 10; a prediction good to better than a factor of 2 needs the difference to about 0.4 kilocalorie per mole, finer than implicit solvent models achieve for charged transition states (from memory, typical errors for charged species several kilocalories per mole).
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: partial
- detail: The identity is exact within transition-state theory (Eyring); the error figures are from memory, not checked. Missing: a solvation model with proven or calibrated accuracy of 0.4 kilocalorie per mole for transition states, or an argument that error cancels in the solvent-to-solvent difference.
- type: required accuracy from an exact identity
- used: used to interpret solvent screens
- mark: own
- source: prior

### R: Azeotropes limit solvent recovery by distillation: at an azeotrope at fixed temperature the vapour and liquid compositions coincide and the total pressure is stationary with respect to composition (Gibbs-Konovalov theorem), so simple distillation of a mixture on one side of the azeotrope cannot cross it; recovery of a solvent from a reaction mixture that forms an azeotrope needs a second separation principle (pressure swing, entrainer, membrane, extraction), which adds work above the ideal floor of RP-830.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: A thermodynamic theorem (Gibbs 1876, Konovalov 1881; from memory). Missing: for a solvent choice, a computed bound on the extra separation work caused by non-ideal behaviour of the mixture (a lower bound over all separation sequences for non-ideal mixtures is open in the engineering topic) and so a recovery term for the footprint (V-1309).
- type: thermodynamic limit
- used: yes, in solvent selection for recoverability
- mark: own
- source: prior

### R: Catalyst loss amortisation: for a catalyst that deactivates by first-order loss at rate k_d while turning over at rate k per active site (independent of substrate level), the total number of turnovers per site is at most k / k_d however much catalyst is used, and for a recovered catalyst that loses a fraction l per cycle the total turnovers over many cycles is at most the turnovers per cycle divided by l; hence the catalyst footprint per batch of product cannot be below l times the footprint of one catalyst load, and recovery pays back only when l is much smaller than 1.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: Elementary geometric series (from memory); holds for first-order loss. Missing: recovery with product inhibition or a loss that depends on recycling steps (leaching, fouling) with a stated rate; and a measured loss per cycle for expensive homogeneous catalysts (V-1310), which is a data question not a theory one.
- type: amortisation bound
- used: yes, as a turnover number target
- mark: own
- source: prior

### R: Floor on the E-factor from atom economy and yield: for a single reaction without solvents or work-up, the mass of waste per mass of desired product is at least 1/(atom economy times yield) minus 1, where atom economy is the molar mass of the product over the sum of molar masses of the stoichiometric reactants; so a stoichiometric reaction with atom economy 40 percent and 90 percent yield produces at least 1.8 kilograms of waste per kilogram, and the major source of waste in practice is solvent and work-up, not stoichiometry (S4 introduction says solvents are often the main source of waste).
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: Algebra from the definitions of E-factor (Sheldon) and atom economy (Trost); from memory. Missing: nothing mathematical, but for a multistep route the floor is the sum over steps of waste per unit of final product with yields compounding (held leaves on route cost).
- type: definitional inequality
- used: yes, as a first screen of routes
- mark: own
- source: S4

### R: Nitrogen reduction at an electrode has a scaling-relation overpotential floor: the reaction N2 + 6 H+ + 6 e- giving 2 NH3 has a standard potential of about +0.06 volt against the hydrogen electrode, so thermodynamics permits it near zero overpotential, but on metal surfaces the binding energies of the nitrogen-hydrogen intermediates are linearly related (scaling relations), which sets a minimum overpotential of about 0.4 volt for the best surfaces (Skulason and coworkers 2012; Montoya and coworkers 2015), at which hydrogen evolution outcompetes ammonia formation; the lithium-mediated route works by a different mechanism at very negative potential with a sacrificial lithium cycle.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: partial
- detail: From memory, not read; the scaling relations are computed (density functional theory) not proved, and a model of surface bonding that derives them is open (held RP-2101). Missing: a class of sites or a mechanism (not a metal surface) that avoids the relation at neutral pH with a rate and selectivity given by a model, which is the design question V-1307 asks.
- type: limit from a model relation
- used: used to screen nitrogen reduction catalysts
- mark: own
- source: prior

### R: Ceiling temperature of polymers: for chain-growth polymerisation, the free-energy change is dH minus T dS, so the polymer is thermodynamically stable against depolymerisation only below a ceiling temperature T_c equal to the polymerisation enthalpy over (the entropy plus R times the logarithm of the monomer concentration at equilibrium) (the Dainton-Ivin equation), and above T_c the polymer falls back to monomer; monomers with a low ceiling temperature (strained rings with small enthalpy, for example) give polymers that are chemically recyclable to monomer under mild heating or dilution, at the cost of lower thermal stability in use.
- topic: CHEM.synthesis.green-chemistry-and-route-selection
- status: proven
- detail: Dainton and Ivin 1948 (from memory, not read). Missing: a rule that gives, from monomer structure, both a ceiling temperature high enough for use and a depolymerisation route that closes the loop to full-quality monomer; the trade-off between thermodynamic recyclability and stability is the open design question behind recyclable plastics and recycled composite matrices (V-1269).
- type: thermodynamic threshold
- used: yes, to design recyclable polymers
- mark: own
- source: prior

## Link hints
- Route-independent thermodynamic floor with V-1304: the floor half of the bracket; the ceiling is missing.
- Co-products make the footprint ambiguous with V-1303 and V-1304: the range over allocations is the honest bracket.
- Life-cycle inventory is a linear system with V-1302: a planner that scores whole routes as it searches needs the recursion with propagated errors.
- Structure-only footprint prediction has an empirical error with V-1303: the leaf is the state of the art and its gap.
- Hub chemicals depend on the impact category with V-1311: the capability is the switch of hubs; the leaf shows what the network says.
- Max-min driving force with V-1308: biocatalytic cascades designed in advance; the linear programme is a ready criterion.
- Weighted sums miss routes with V-1302: scalarised planners cannot return unsupported Pareto routes.
- Impact-complete mechanochemical reactions are linear in cumulative energy with V-1305: the benchmark for calibrating mills.
- Transfer of a mechanochemical recipe between mills has no law with V-1305: the leaf is the capability.
- Yield in an unseen solvent is not predicted with V-1309: the same gap.
- Accuracy needed to predict a solvent effect with V-1309: a required accuracy from an exact identity.
- Azeotropes limit solvent recovery with V-1309: recovery term for a joint solvent choice.
- Catalyst loss amortisation with V-1310: a loss per cycle target.
- Nitrogen reduction scaling-relation floor with V-1307: the missing idea is a way around the relation.
- Ceiling temperature of polymers with V-1269: recyclable matrices; thermodynamic trade-off.
- Floor on the E-factor with V-1305: solvent-free synthesis removes the dominant waste term.

## Impressions
The strongest items for the owner's interest are those where a missing idea sits inside a designed system: the way around the scaling relation for nitrogen reduction, a similarity law for ball mills, and a solvation accuracy requirement derived from an exact identity. The linear-programme criterion for cascades and the Leontief form of life-cycle inventory are clean results that have not been brought together with synthesis planning (propagating the error of each predicted step through the inverse). Items marked "from memory" were not verified; many leaves in this unit are classical identities rather than recent theorems because green chemistry's own literature is mostly empirical.

## Not covered
Biomass and CO2 feedstock chemistry, plastics recycling kinetics, safety and toxicity prediction, catalysis by enzymes beyond pathway thermodynamics, green metrics beyond mass (energy, water, land), techno-economic analysis.
