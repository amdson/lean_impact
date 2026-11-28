# CHEM.materials.alloys-and-metallurgy: Alloys and metallurgy (value pass)

## Before reading
This topic designs metal compositions and the heating, melting, solidifying and forming routes that turn them into parts: steels, aluminium, titanium and nickel superalloys, shape memory alloys, magnets, and the newer multi-element ("high-entropy") alloys. The money is in structural metal (a very large tonnage industry), in turbine and aerospace parts, and in the metals that are now being printed layer by layer with lasers. The design tools are thermodynamic databases (CALPHAD: calculation of phase diagrams, which predicts which crystal phases appear at a given composition and temperature), solidification models, crystallographic compatibility theory and, lately, machine learning on small data sets. Already held in the tree: V-029 (heat-treatment schedules with a phase-mix guarantee) and V-581 (a new alloy on a new printer reaching defect-free parts without a technician campaign). Before searching, the stalled, abandoned or laboratory-only capabilities I could think of, by theme: (a) printing: crack-free printing of the strongest superalloys and aluminium grades; joining dissimilar metals by printing a gradual composition change; single-crystal printed blades; (b) magnets: a rare-earth-free permanent magnet from ordered iron-nickel, known since meteorites were studied and still not made in bulk; (c) shape memory and elastocaloric cooling: alloys that survive millions of cycles, and a design theory (the cofactor conditions) that predicts low hysteresis; (d) recycling: alloys that accept dirty scrap instead of being diluted with new metal, which has been the main limit on recycled aluminium and steel; (e) metallic glasses, which were promised 40 years ago and remain niche; (f) hydrogen-resistant high-strength steel; (g) alloy databases that experts still assemble by hand. The owner's steer is to ignore market size and look for a missing idea inside the design; so the leaves below are ranked by how much the obstacle looks like a design idea, and I say plainly where it is physics or experiment.

## Sources
- S1 | https://arxiv.org/pdf/2411.09429 | read in full: no (read the abstract, introduction, section 2.8 on high-entropy alloys, the porous-material section and the "Future directions" section; skipped the rest, about two thirds of the paper) | Review of artificial-intelligence-driven inverse design of materials. On alloys, it says conventional design (phase diagrams, density functional theory) "hit a major roadblock" for multi-element alloys because the composition space is huge; that data for complex materials such as high-entropy alloys are lacking; that many computer-proposed materials may never be made and "the progress of experiments is often not enough". It also says that configurational entropy was later found to be "not as important as first assumed" in stabilising these alloys, which overturns the name's premise (I knew this; the page confirms it). Mostly data and experiment | new leaves: 1
- S2 | https://arxiv.org/pdf/2303.11849 | read in full: no (read the abstract, the whole introduction, the opening of the thermodynamic methods and the whole conclusions; skipped the results sections for the four graded alloy systems) | Yang, Sun, Liu and Beese (Pennsylvania State University): printed functionally graded metals (one metal fading into another, for example stainless steel into titanium alloy) often crack, through brittle intermetallic phases, solidification cracking or thermal stress. Avoiding brittle phases "is not sufficient for crack-free" parts; cracks also appeared where deleterious phases were low or zero. Of five solidification-cracking criteria, only three (Kou, improved Clyne-Davies, simplified Rappaz-Drezet-Gremaud) located observed cracks; the freezing-range criterion overestimated and the plain Clyne-Davies criterion put the region in the wrong place. Their path-design method uses equilibrium and Scheil (no diffusion in the solid) simulations and has no kinetics. Design question (a path-planning and criterion question), tested on four published builds | new leaves: 2
- S3 | https://arxiv.org/pdf/2109.15274 | read in full: no (read the abstract, the introduction, the table of alloys, the printing method, and the whole summary and conclusions; skipped the cracking-model derivations and the figures) | Ghoussoub, Reed and co-authors (Oxford, with the company Alloyed): of twelve nickel superalloys printed with identical settings, half cracked, in two different ways (cracks while freezing, and cracks in the solid at 700 to 900 degrees Celsius where ductility dips). "A dependence of alloy composition on processability has been proven"; at any given strength "it appears to be possible to find alloys which are processable, and others which are not"; existing solidification-crack criteria "have some predictive power" but miss the near-solidus mechanical behaviour; their own stress-relaxation explanation for solid-state cracking was not supported (creep relaxation "does not seem to play a role"). They state the field's dilemma: tune the process for old alloys, or design alloys for the process. Design question | new leaves: 2
- S4 | https://arxiv.org/pdf/2304.04149 | read in full: no (read the abstract, the introduction, and the whole conclusion; skipped the thermal-model and defect-criterion sections) | Sheikh, Arroyave and co-authors (Texas A&M): "design for AM is expensive due to the large material composition and processing space"; most designs are trial and error; alloy chemistry and process window "must be designed simultaneously". Their screening of the Co-Cr-Fe-Mn-Ni family used a thermal-model surrogate 1000 times faster, but the best defect-criterion combination matched experiment only about 76 percent of the time, and criteria were taken from literature. Design question with fitted pieces | new leaves: 1
- S5 | https://arxiv.org/pdf/2307.15470 | read in full: no (read the abstract, the introduction, the table of earlier measurements and the whole conclusions; skipped the method) | Woodgate, Patrick, Lewis and Staunton (Warwick, Oxford, Northeastern): ordered iron-nickel (tetrataenite) is a candidate rare-earth-free "gap magnet" but there are "significant challenges associated with its formation that arise from a low atomic ordering temperature and sluggish kinetics"; many laboratory attempts exist; measured anisotropy values disagree by a factor of two or more, and they argue this comes from the nanoscale, multi-variant (many differently oriented ordered domains) nature of real samples. Physics and kinetics, plus uncertainty about what is even measured | new leaves: 1
- S6 | https://arxiv.org/pdf/1908.07900 | read in full: no (read the abstract, the whole introduction and the opening of the results; did not find or read a separate discussion section) | Hou, Takeuchi and co-authors (Maryland, Ames, Colorado School of Mines): elastocaloric cooling works as prototypes (more than 100 watts of cooling, temperature span above 19 kelvin), but "thermomechanical hysteresis that limits the efficiency ... as well as their fatigue behaviors remains a concern"; hysteresis is the "Achilles heel". Their printed titanium-nickel with more than 50 percent intermetallic phase gave a five-fold efficiency gain and stability over a million cycles, "contrary to established knowledge" that intermetallic phases are harmful. Where I believed second phases hurt reversibility, this page overturns it | new leaves: 1
- S7 | https://arxiv.org/pdf/2503.24224 | read in full: no (read the abstract, the whole introduction and the tail of the supplementary proofs; skipped the main derivations) | Gu and Feng (Peking University): "the practical implementation of martensitic materials is often limited by functional degradation during repeated ... cycling"; the cofactor conditions of James and Zhang (a geometric condition on lattice parameters for a compatible austenite/twinned-martensite interface) have produced two alloys with extraordinary low hysteresis, but the tensorial form "obscures" which lattice parameters to tune; cubic-to-tetragonal transformations cannot exactly meet them, cubic-to-monoclinic give extra freedom, compound twins give finite design windows. Design question (a closed-form theory), with composition-to-lattice-parameter link left to experiment | new leaves: 1
- S8 | search summary only (one web search): Raabe-group pages on "science of dirty alloys" and a Nature 2019 review of sustainability of structural metals, a Swansea thesis and a Brunel thesis on tramp elements in steel | read in full: no (search summary) | the summaries say: about 35 percent of aluminium comes from scrap (projected above 50 percent by 2050); iron, silicon and copper in secondary aluminium form brittle coarse intermetallics and cannot be removed once in the melt; in steel arsenic, copper, tin, phosphorus and sulphur limit scrap share; two strategies, avoid tramp elements or design alloys that tolerate them. The Raabe pages are partly promotional; publisher and thesis sites were not openable | new leaves: 1

## Value leaves
### V: A printable version of any high-strength nickel superalloy or aluminium grade: given a target strength and temperature rating, a composition that prints crack-free on a standard laser powder bed machine, with the guarantee computed before printing
- topic: CHEM.materials.alloys-and-metallurgy
- wants: makers of turbine, rocket and hypersonic parts, whose best alloys cannot be printed
- state: works at toy scale
- worth: speculative: the strongest heat-resistant alloys are the ones that crack when printed, so complex cooled shapes cannot yet be made in them
- model: fitted
- obstacles: half of twelve superalloys cracked under identical settings, by two different mechanisms (freezing cracks and solid-state ductility-dip cracks); existing freezing-crack criteria "have some predictive power" but ignore the strength and ductility of the metal just below its melting point; the authors' own first explanation of solid-state cracking (creep relaxation) was not supported. The people who did the work attribute it to composition and to an incomplete model, so this is a design question; the single-quantity criteria are fitted, not derived (S3, S4)
- practice: twelve-alloy printing campaigns with microscope counts of cracks; screening by freezing range; about 76 percent agreement of the best defect-criterion set with experiment on the Cantor alloy family (S4)
- math: a crack criterion that is derived rather than fitted, joining the solidification path (from thermodynamic databases) with a bound on the stress the semi-solid and just-solid metal can relax before it tears, with proved ordering of alloys by crack risk
- mark: in source
- source: S3

### V: A solid joint between two metals that cannot be welded (stainless steel to titanium, steel to nickel alloy), made by printing a gradual composition change that is crack-free and free of brittle phases, with the path computed in advance
- topic: CHEM.materials.alloys-and-metallurgy
- wants: makers of nuclear, marine and aerospace parts that need one metal at the hot or wet end and another elsewhere
- state: stalled
- worth: speculative: dissimilar-metal joints are bolted or brazed today with weight and leak penalties; a printed graded part would remove interfaces
- model: designed
- obstacles: all four published graded builds the authors tested cracked somewhere on the gradient, even where brittle phases were absent or small (S2). Yang and co-authors blame cracking by solidification, intermetallic phases and thermal expansion mismatch, and that earlier path-finding only handled equilibrium phases; their new maps matched the cracked regions of all four builds but contain no kinetics and no stress model, and dilution in the melt pool lets cracks reappear when a bad composition range is "jumped over". This is a design question (route planning in composition space under three constraints), not physics
- practice: a few cases printed one at a time and examined; trial and error is "cost-prohibitive" for the number of metal pairs (S2)
- math: path planning through a multi-element composition space with feasibility given by phase fractions, a crack-susceptibility function and a thermal-expansion mismatch bound, with proof that the path stays feasible under melt-pool mixing (a bounded blur of the path)
- mark: in source
- source: S2

### V: A printed single-crystal turbine blade or repair of any shape, because the scan path is chosen by a model of competing grain growth so that no high-angle grain boundaries (where hot cracks form) appear
- topic: CHEM.materials.alloys-and-metallurgy
- wants: gas turbine makers and repair shops
- state: works at toy scale
- worth: speculative: single-crystal blades are the highest-value cast part and cannot be freely shaped or repaired in complex geometry
- model: designed
- obstacles: S3 cites work that hot cracks in printing form only on high-angle grain boundaries; the idea that grain boundaries could be avoided by scan strategy is my own extension, not stated in the pages I read. Whether a general scan-path law exists for non-cast-like shapes is a modelling (design) question; the physics of nucleation of stray grains may set a limit
- practice: laboratory demonstrations of single-crystal-like growth on simple shapes (from memory, not verified here); texture set by trial of scan patterns
- math: a growth-competition model on a moving melt pool turned into a covering or scheduling problem: a scan path for which every point of the part inherits the seed orientation, with a worst-case bound on stray grains
- mark: own
- source: S3

### V: Shape memory alloys chosen from a closed-form theory so that the transformation is reversible for ten million cycles or more, using only cheap, ductile elements (no gold or platinum)
- topic: CHEM.materials.alloys-and-metallurgy
- wants: elastocaloric cooling, medical devices, actuators
- state: works at toy scale
- worth: speculative: elastocaloric cooling is one of the few solid-state ways to replace vapour-compression refrigeration
- model: designed
- obstacles: the cofactor conditions give a geometric rule for low hysteresis; two alloys meeting them fully have been found (the zinc-gold-copper family is one; the pages I read name it) but they use costly elements; Gu and Feng show cubic-to-tetragonal transformations cannot exactly meet the conditions, cubic-to-monoclinic give more freedom, and compound twins give finite design windows rather than isolated curves (S7). Mapping the required lattice parameters back to cheap compositions is not in that paper and rests on experiment and first-principles calculation (physics/experiment); the forward rule is a design result
- practice: composition-spread thin films scanned for low hysteresis, as for nickel-titanium-copper (S7)
- math: an inverse design theorem: the set of lattice parameters meeting the compatibility conditions (now explicit in eigenvalue space) intersected with the lattice parameters reachable by a given alloy family, with a certificate that the intersection is empty or not
- mark: in source
- source: S7

### V: Elastocaloric cooling alloys whose microstructure, not the composition, is designed: a hard second phase placed so that load transfer removes hysteresis and fatigue, with a model that says how much and where
- topic: CHEM.materials.alloys-and-metallurgy
- wants: makers of solid-state refrigerators and heat pumps
- state: works at toy scale
- worth: speculative: the printed material reached five-fold efficiency gain and a million cycles (S6); cooling prototypes of more than 100 watts exist but no product
- model: designed
- obstacles: hysteresis and fatigue (S6 authors); the established view was that intermetallic phases in nickel-titanium harm reversibility, and the page says the opposite when the phase forms a nanocomposite with the transforming phase. The authors explain it by a constitutive model and in situ diffraction of load transfer, so there is a model, but it explains one printed family after the fact; whether the effect can be specified from the two-phase geometry in advance is open. Design question with some experiment
- practice: print, then cycle a million times and examine; one family demonstrated (S6)
- math: a homogenisation bound for a two-phase composite with a transforming phase, giving the hysteresis loop as a function of phase geometry and a proof that a stated geometry yields at most a stated hysteresis
- mark: in source
- source: S6

### V: A rare-earth-free permanent magnet from ordered iron-nickel (tetrataenite), made in bulk by a route that orders the atoms in hours, not millions of years
- topic: CHEM.materials.alloys-and-metallurgy
- wants: electric motor and generator makers who want a magnet between ferrite and neodymium strength without rare earths
- state: stalled
- worth: speculative: a magnet in the gap between ferrite and rare-earth magnets in strength, made from iron and nickel
- model: fitted
- obstacles: the ordered phase is thermodynamically stable but its ordering temperature is low and its kinetics sluggish; it is found in meteorites cooled over geological time (S5). Woodgate and co-authors give physics and kinetics as the barrier and add that even the intrinsic anisotropy is uncertain because real samples are mixtures of oriented domains. Whether a designed pathway (for example through a nitrogen-containing intermediate or by driving vacancies) can order it fast is not in S5; the leaf is partly physics. I found no page that proves such a route is impossible
- practice: many laboratory attempts at thin films and powders (S5 cites about a dozen); anisotropy measurements range from about 0.2 to 0.9 megajoule per cubic metre (S5, table)
- math: a kinetic model of vacancy-mediated ordering with a computed lower bound on ordering time at a given temperature and vacancy supply, to decide whether any route can work
- mark: in source
- source: S5

### V: Wrought aluminium or steel alloys that accept contaminated scrap: a designed composition window such that melts made mostly from mixed post-consumer scrap still meet the property specification, cycle after cycle, with no dilution by new metal
- topic: CHEM.materials.alloys-and-metallurgy
- wants: metal recyclers and sheet makers (aluminium is about 35 percent scrap-derived and rising, per S8)
- state: works at toy scale
- worth: speculative: the share of scrap that can be used is capped by the impurity that accumulates, not by supply
- model: designed
- obstacles: iron, silicon and copper in aluminium melts form brittle coarse intermetallics and cannot be removed once in the melt; in steel copper, tin, arsenic limit scrap use. The search summaries say the field has two strategies, avoid or tolerate, and call the second "science of dirty alloys" (S8, summary only, not read). Whether a tolerant alloy family exists for a given scrap mix is a design question; the removal of impurities is physics and cost
- practice: dilution with virgin metal and sorting by alloy series; standards set maximum impurity levels
- math: treat the alloy system as a closed loop: a set of compositions such that mixing any admissible scrap into any member and adding a bounded amount of corrective alloying returns a member (an invariant set under a mixing map), with the property specification certified over the whole set
- mark: in source
- source: S8

### V: A printed or cast high-strength alloy whose composition and process window are chosen together by one search, rather than the process being tuned for an alloy designed for casting
- topic: CHEM.materials.alloys-and-metallurgy
- wants: metal printing service companies and aerospace buyers
- state: works at toy scale
- worth: speculative: avoids per-alloy process campaigns (compare V-581, which is about transfer across machines)
- model: fitted
- obstacles: "design for AM is expensive due to the large material composition and processing space"; the authors' framework builds composition-and-process printability maps with a surrogate model but matched experiment at about 76 percent and relies on literature criteria; for the high-entropy test family the low-entropy alloy had a much higher printability index than the high-entropy one (21.5 percent against 9.2 percent), a hint that the fashionable class is not the printable one (S4). Design question with fitted criteria
- practice: hand-made printability maps and technician campaigns
- math: a joint feasibility region in composition and process space with error bars, from which a certified-safe operating point can be extracted
- mark: in source
- source: S4

### V: A thermodynamic database for multi-element alloys that is built automatically from first-principles calculation and a few measurements, extrapolates to unmeasured compositions, and returns error bars that propagate into every downstream prediction
- topic: CHEM.materials.alloys-and-metallurgy
- wants: alloy designers, printing companies, recyclers (every leaf above uses these predictions)
- state: works at cost
- worth: speculative: every crack, phase and path prediction above rests on these databases; today each system is assessed by hand by experts
- model: fitted
- obstacles: S2 uses databases and Scheil simulations that assume no diffusion in the solid and no kinetics, and says the simulations "may not match the heat-treated" sample; S1 says phase diagrams and density functional calculations struggle in the multi-element space. Missing data is experiment; error propagation and extrapolation form are design questions. I did not read a page that says what fraction of expert time is manual (own judgement)
- practice: expert-built assessments, patched when a new alloy family appears
- math: a probabilistic energy model with symmetry and stability constraints, with proof that phase-boundary predictions carry the stated confidence
- mark: own
- source: S2

### V: Inverse design of an alloy for a target list of properties (strength, ductility, density, cost) that returns compositions meeting the list at a stated hit rate, in families where little data exist
- topic: CHEM.materials.alloys-and-metallurgy
- wants: alloy developers
- state: works at toy scale
- worth: speculative: collapses a decade-long alloy development time
- model: fitted
- obstacles: machine learning models find alloys better than the training data in small tests, but data for high-entropy alloys are lacking and many proposals are not made or tested (S1); configurational entropy was found not to be the stabiliser it was thought to be (S1), so early design rules were wrong. Mostly data and experiment; weak as a target
- practice: simple neural networks, support vector machines with random search; two improved alloys reported in a cited study (S1)
- math: none seen
- mark: in source
- source: S1

### V: Bulk metallic glasses of useful size and toughness, predicted from composition with a rule that says which compositions form glass in a given thickness
- topic: CHEM.materials.alloys-and-metallurgy
- wants: makers of springs, casings, transformer cores, who were promised these decades ago
- state: stalled
- worth: speculative: remains a niche material
- model: fitted
- obstacles: none of the pages I read treat metallic glass, so this leaf is from memory: glass-forming ability is set by competition with crystal nucleation and growth (physics), and glass fails by sudden shear banding (brittleness). A rule predicting thickness from composition is a modelling gap; toughness is a physics limit. Weak leaf
- practice: composition search by casting wedge-shaped samples
- math: a nucleation-competition model from the thermodynamic database giving a lower bound on critical cooling rate
- mark: own
- source: prior

### V: A high-strength steel designed to be immune to hydrogen embrittlement, with the immunity predicted from composition and microstructure rather than by months-long tests
- topic: CHEM.materials.alloys-and-metallurgy
- wants: makers of car bodies, bolts, pipelines and hydrogen storage
- state: stalled
- worth: speculative: the strongest steels are the ones that crack in hydrogen, which limits weight saving and hydrogen use
- model: fitted
- obstacles: none of the pages I read treat hydrogen embrittlement; this is from memory. Mechanisms (hydrogen at traps and grain boundaries) are partly physics; a design rule for trap-based immunity is the missing idea. Weak leaf for lack of reading
- practice: slow strain rate tests and charged-sample bending that take weeks
- math: a transport and trapping model with a guarantee on hydrogen concentration at critical sites after a stated exposure
- mark: own
- source: prior

## Impressions
The strongest material here is the printing cluster. All three papers (S2, S3, S4) say the field has been tuning the process for alloys designed for casting, and that the real step is designing alloy and path together; and all three report that the available crack criteria are only partly right. That is a missing idea inside the design, which is what the owner asked for. A mathematical result that would be decisive: a derived crack criterion that includes the mechanics of the nearly-solid metal; a proof that a composition path stays feasible under melt-pool mixing; a closed-loop condition for scrap. A result would clearly not help the permanent magnet or glass leaves, where the obstacle is kinetics and physics. Two pages overturned something: S6 shows intermetallics can help in titanium-nickel cooling alloys, and S3 shows the stress-relaxation explanation for solid-state cracking was not supported. The fashionable high-entropy alloys looked worse than a low-entropy alloy on printability in S4.

## Not covered
Hydrogen embrittlement and metallic glass were not read at all (leaves flagged). Not covered: welding of steels, corrosion and passivation, casting defect prediction (held under engineering topics), creep life prediction, grain-boundary engineering, high-temperature coatings, magnesium and titanium specifics. I used one of four web searches and found the open hosts blocked the publisher and thesis pages it returned; the shape memory and tetrataenite pages came from the arXiv query interface.
