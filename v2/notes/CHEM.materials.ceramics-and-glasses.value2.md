# CHEM.materials.ceramics-and-glasses: Ceramics and glasses (value pass)

## Before reading
This topic makes and designs hard, brittle, heat-resistant solids that are not metals: oxide, carbide, nitride and boride ceramics, and glasses. Ceramics are made by pressing powder into a shape and firing it (sintering) at 800 to 2000 degrees Celsius for hours; glasses are made by melting and cooling. The money is in electronics (capacitors, sensors, piezoelectric parts), engine and turbine parts, hypersonic and nuclear materials, display glass, optical fibre, and waste immobilisation. Already held: V-030 (ceramic and glass strength guaranteed by a design that limits stress at the worst flaw). Before searching, the stalled or laboratory-only capabilities I could think of: (a) firing: flash sintering (a ceramic densified in seconds by an electric current), cold sintering (densified below 300 degrees by water), both promised since 2010 and 2016 and not in factories; (b) printing ceramics: dense, crack-free, complex ceramic parts by 3D printing, which remains far behind metals and plastics; (c) glass design: designing a glass on a computer before melting anything (done once, for a smartphone glass); (d) waste glass: certifying that nuclear waste glass lasts 10,000 years or more; (e) lead-free piezoelectric ceramics that match lead zirconate titanate, wanted since about 2003 and still not matched; (f) ceramic matrix composites for engines, whose cost is dominated by slow vapour infiltration; (g) high-entropy (many-cation) ceramics, where which compositions form one phase is not predicted. The owner's steer is to look for a missing idea inside a design, not for lab effort, so I ask for each leaf whether people in the field blame the design or the physics. Sources were read before the leaves were fixed.

## Sources
- S1 | https://arxiv.org/pdf/2603.23423 | read in full: yes (the whole body, all six sections; skipped the reference list) | Jian Luo, University of California San Diego, a 2026 perspective on ultrafast sintering. Mechanism studies show a flash "initiates as a coupled thermal and electrical runaway", and rapid densification comes from "ultrahigh heating rates and elevated sintering temperatures", not from the electric field; this overturns the original explanation (an avalanche of point defects) that I believed was the main account. Mechanisms "warrant further investigation"; "scaling up pressureless ultrafast sintering to produce large or complex-shaped components remains a significant technological challenge"; temperature gradients arise in thick specimens heated at the surface and homogeneity "must be better managed" even in volumetric flash heating; pressure-assisted versions add cost. He proposes scaling first for membranes or coatings. Mix of design (heating protocol, heater layout) and unknown physics | new leaves: 4
- S2 | https://arxiv.org/pdf/1702.05565 | read in full: yes (the whole note, about 1800 words) | Yanhao Dong, University of Pennsylvania: a perturbation analysis of a ceramic held at fixed voltage with an Arrhenius conductivity finds a critical length above which a small temperature bump grows into a hotspot; for yttria-stabilised zirconia the critical length is about 0.8 to 1.6 millimetres, so the sample size suitable for flash sintering "could be limited [to] a few mm" without further measures. A model with a stated formula, not an experiment; the inner core is hotter than the surface so the true limit is smaller. Design/control question | new leaves: 1
- S3 | https://arxiv.org/pdf/2005.04603 | read in full: no (read the abstract, the whole introduction, section 5.5 on dissolution kinetics, section 5.6 on other properties and the conclusion; skipped sections 2 to 4 and 5.1 to 5.4 on the constraint-counting scheme and models of hardness, toughness and viscosity) | Mathieu Bauchy, University of California Los Angeles, on topological constraint theory (counting the atomic bonds and angles that must hold the network rigid). About 10 to the 52 glass compositions are possible and only about 200,000 have been made; trial and error is "largely inefficient". Corning Gorilla Glass 3 was "designed in silico through the optimization of its atomic network topology before anything was actually melted". The dissolution rate of silicates in dilute conditions (far from saturation) follows the number of constraints per atom over four orders of magnitude. Isostatic glasses (just rigid enough) show minimal relaxation, aging and creep and optimal ion-exchange strengthening. Limitation stated: the models need accurate knowledge of the atomic structure from experiment or simulation. Design question with structural data as input | new leaves: 2
- S4 | https://www.osti.gov/servlets/purl/1396058 | read in full: no (read the whole summary and the whole conclusions; skipped the three experimental sections) | Trivelpiece, Rice and Pantano, Pennsylvania State University, final report to the US Department of Energy (2017) on Stage III dissolution of nuclear waste glass. Stage III is "a dramatic and unpredictable resumption in the glass dissolution rate from its otherwise low residual value"; it "is believed to be triggered by some, as yet unidentified, characteristic" of the altered surface and the solution; "information is lacking about the chemical structure of the altered layer, the speciation of ... colloidal species in solution, and the thermodynamic properties of metastable and equilibrium hydrated phases." Across five glasses, only the blends with about 2.5 weight percent excess alumina (aluminium oxide) at a high surface-to-volume ratio transitioned within three years, with dissolved aluminium near 50 to 60 parts per million at onset; "the identification of this critical constituent ... could not be identified amongst the 20 common and 16 different oxides". Experimental and thermodynamic-data obstacle | new leaves: 1
- S5 | https://arxiv.org/pdf/2208.00052 | read in full: no (read the abstract, the whole introduction and the whole conclusions; skipped the experimental results) | Peters, Zhang, Nagle and Spicer, Johns Hopkins University: printing ultra-high-temperature ceramics (carbides, borides, nitrides, melting above 3000 degrees) "has not been fully realized due to their extremely slow atomic diffusivities that impede sintering and large volume changes during indirect AM that can induce defect structures". Their two-step route (print a titanium and binder part, then convert it to titanium carbide in methane) gave 98.2 weight percent carbide and reduced net shrinkage because converting titanium to carbide expands the volume by 14.2 percent; parts were crack-free and survived 1300 degrees for 2 minutes, but "if denser ... components are desired, then higher-temperature post-sintering ... could be used", i.e. density was not reached. A cube of 15 millimetres was the largest part. Obstacle is process design with real chemistry | new leaves: 1
- S6 | search summary only (one web search; the pages returned came from Royal Society of Chemistry, Springer, Cambridge and the National Academies, not opened) | read in full: no (search summary) | the summaries say: the long-term residual dissolution rate of waste glass is orders of magnitude below the initial rate and "never zero"; the unpredictable resumption (Stage III) usually coincides with precipitation of secondary phases at high pH or temperature; standard tests near neutral pH at 90 degrees may not transfer to repository conditions; self-irradiation raised the forward rate 3.7-fold in one study; conservative long-term predictions "can be made with sufficient confidence" but mask the glass's own barrier function | new leaves: 0 (supports S4's leaf)

## Value leaves
### V: Large ceramic parts (tiles, tubes, plates, membranes, thick blocks) densified in seconds by uniform flash or ultrafast heating, with a control law that holds the whole part at one temperature
- topic: CHEM.materials.ceramics-and-glasses
- wants: ceramic makers that fire for hours at 800 to 2000 degrees Celsius with large energy use and carbon dioxide emissions
- state: works at toy scale
- worth: speculative: ceramic firing energy and time would fall by orders of magnitude; the first scale-up targets named by the author are membranes and coatings (S1)
- model: designed
- obstacles: flash begins as thermal-electrical runaway; above a critical length (about 1 millimetre for zirconia at the conditions Dong assumed) small temperature bumps grow into hotspots, so flash sintering works on samples of a few millimetres (S2); in surface-heated methods temperature gradients arise in thick parts and "homogeneity must be better managed even in volumetric" heating (S1). Both authors treat this as a process-design problem, not physics outside the model; pressure-assisted versions mitigate it at higher cost (S1)
- practice: laboratory specimens of millimetre to centimetre size; thin specimens sandwiched between carbon felt heaters (S1)
- math: feedback control of a heated body with exponentially temperature-dependent conductivity (a reaction-diffusion equation with a runaway nonlinearity): choose time-varying current or field, heater layout and a ramp so that the uniform state is stable for samples larger than the critical length, with a proof of the largest stable size
- mark: in source
- source: S1

### V: A quantitative model of ultrafast sintering that predicts density and grain size from the heating profile, particle size and composition, so a profile can be designed instead of searched
- topic: CHEM.materials.ceramics-and-glasses
- wants: ceramic processors and researchers using ultrafast methods for materials discovery
- state: works at toy scale
- worth: speculative: converts a trial-and-error method into a design method
- model: fitted
- obstacles: the author says mechanisms "warrant further investigation" and lists three untested hypotheses (suppressed coarsening at fast heating, non-equilibrium grain boundaries with fast diffusion, premelted disordered grain boundaries); the kinetics differ by material and "require case-by-case investigation"; direct grain-boundary measurements are "experimentally challenging" (S1). The original field-driven explanation was overturned by heating-rate experiments (S1). This is mainly physics and experiment, with a modelling gap
- practice: case-by-case experiments on zinc oxide and zirconia
- math: a densification and coarsening rate law valid over heating rates of hundreds of kelvin per second, with the three hypotheses distinguished by a measurable prediction
- mark: in source
- source: S1

### V: Dense electrolytes for solid-state batteries (garnet and similar lithium ceramics) made in seconds, so lithium is not lost to long high-temperature firing, at sheet or roll-to-roll scale
- topic: CHEM.materials.ceramics-and-glasses
- wants: makers of solid-state lithium batteries
- state: works at toy scale
- worth: speculative: lithium loss during long firing is a known problem for these electrolytes (own knowledge); S1 lists ultrafast synthesis and sintering of several lithium garnet and phosphate electrolytes but gives no throughput numbers
- model: designed
- obstacles: scale-up of ultrafast heating is open (S1); the specific lithium-loss benefit is my inference, not stated on the page. Design question (heater layout and protocol) mixed with experiment
- practice: small tablets and thin sheets (S1 cites reactive ultrafast heating for Ta-doped Li6.5La3Zr1.5Ta0.5O12 and Li1.5Al0.5Ge1.5P3O12)
- math: none seen beyond the heating-uniformity result in the first leaf
- mark: own
- source: S1

### V: A rule that says which multi-cation ("high-entropy" or compositionally complex) ceramics will form a single phase, before synthesis, so ultrafast reactive synthesis explores only candidates that can work
- topic: CHEM.materials.ceramics-and-glasses
- wants: researchers and makers of ultra-high-temperature, thermal-insulating and ion-conducting ceramics
- state: works at toy scale
- worth: speculative: the author calls the compositional spaces "vast"; ultrafast sintering makes candidates cheap to make, so the bottleneck moves to knowing which to make
- model: fitted
- obstacles: S1 reports many successful five-cation oxides, borides, carbides and nitrides made in seconds to minutes (for example a five-metal boride in two minutes at 900 amperes) and states that mechanisms for reactive ultrafast sintering of these "are likely more intricate"; it contains no prediction rule, so the gap is my observation. Physics and thermodynamic data plus a design (screening rule) question; a review of alloys that I read for the sister topic says configurational entropy turned out to be less important for stability than first assumed, which suggests the same caution for ceramics (not checked on a ceramics page)
- practice: make many candidates fast and check by diffraction
- math: a stability criterion for a many-cation solid solution from pairwise energies and size mismatch, with a proof of which compositions cannot mix
- mark: own
- source: S1

### V: Glasses designed on a computer to meet a list of properties at once (hardness, crack resistance, melt viscosity, dissolution rate, strengthening by ion exchange), as the smartphone cover glass was designed once, so that no melting campaign is needed
- topic: CHEM.materials.ceramics-and-glasses
- wants: display, optical and packaging glass makers
- state: works at cost
- worth: speculative: Gorilla Glass is cited as covering 5 billion devices (S3), designed in silico once; no general machine exists
- model: designed
- obstacles: constraint counting needs accurate atomic structure from experiment or simulation; the paper's models cover hardness, toughness, viscosity, fragility, glass transition temperature and dissolution one at a time (S3). Getting all properties in one search with structure computed automatically is a design question; the paper does not claim it is done. I did not read the sections that give accuracy figures
- practice: Edisonian melting campaigns; the known one-off computer-designed glass (S3)
- math: constraint-counting formulas that are exact for an idealised network, composed into a multi-objective inverse problem with an error bound from the structure model
- mark: in source
- source: S3

### V: Glass that does not age, creep or relax over decades (for precision optics, data storage substrates, flat-panel and sensor glass), by choosing a composition that sits exactly at the rigidity threshold
- topic: CHEM.materials.ceramics-and-glasses
- wants: makers of precision optical, stress-free and long-life glass parts
- state: works at toy scale
- worth: speculative: slow relaxation changes shape and stress in precision glass over years
- model: designed
- obstacles: S3 states that relaxation, aging and creep are found minimal in isostatic (just-rigid) glasses and that isostatic glasses are stress-free and strengthen best on ion exchange; the page gives no data on engineering tolerance and I did not read the supporting papers. Whether the rigidity window is wide enough to combine with other properties is open. Design question
- practice: annealing and ageing tests that take months to years
- math: a proved composition window (in constraint count) where relaxation rate is below a stated bound
- mark: in source
- source: S3

### V: A nuclear waste glass whose durability for 10,000 years or more follows from a composition rule that excludes the sudden resumption of fast dissolution (Stage III), rather than from years of leaching tests
- topic: CHEM.materials.ceramics-and-glasses
- wants: waste agencies and repositories
- state: stalled
- worth: speculative: the glass's own barrier function is hidden behind the geologic barrier because the long-term behaviour cannot be bounded tightly (S6, summary only)
- model: fitted
- obstacles: Trivelpiece and co-authors say Stage III is "unpredictable", its trigger "as yet unidentified", data lacking on altered-layer structure, colloidal species and the thermodynamics of metastable hydrated phases; in their five-glass study only excess-alumina blends at high surface-to-volume ratio transitioned within three years, near 50 to 60 parts per million dissolved aluminium, and the critical species could not be found among 36 oxides (S4). The forward-rate topological model in S3 covers dilute conditions far from saturation, not this regime (my reading). Mainly experiment and missing thermodynamic data; a stability-region design rule is the missing idea
- practice: three-year leaching tests on compositions and extrapolation with fitted models (the ALTGLASS model of Jantzen is named in S4)
- math: a thermodynamic and kinetic stability region in composition and solution chemistry within which a secondary phase that drives dissolution cannot nucleate, with a proof of the boundary
- mark: in source
- source: S4

### V: Dense, crack-free, complex-shaped carbide, boride and nitride ceramic parts for hypersonic and rocket use, printed to final size without iterating on shrinkage
- topic: CHEM.materials.ceramics-and-glasses
- wants: hypersonic, rocket nozzle and nuclear component makers
- state: works at toy scale
- worth: speculative: these ceramics have melting points above 3000 degrees and cannot yet be shaped freely
- model: designed
- obstacles: slow atomic diffusion prevents sintering and conversion volume changes cause defects (S5); the proposed fix, printing a precursor and converting it in methane, gave +14.2 percent volume expansion that offset shrinkage, 98.2 percent carbide yield and crack-free lattices, but density stayed low and the largest part was a 15 millimetre cube (S5). Design question (a volume-budget schedule: choose precursor, binder and conversion so net volume change is zero) with chemistry as the constraint
- practice: trial of three heating schedules (S5); non-reactive printing of zirconium boride gave 54 percent shrinkage and 87 percent density (S5, citing earlier work)
- math: a volume and stress balance over the firing path, solved for a precursor mix whose total shrinkage is zero everywhere in a given geometry, with a guarantee of no crack through a stated stress bound
- mark: in source
- source: S5

### V: Ceramic parts of any shape sintered to the right dimensions the first time, by simulating sintering distortion and printing the part pre-deformed to compensate
- topic: CHEM.materials.ceramics-and-glasses
- wants: makers of dental, electronic and industrial ceramic parts that shrink 15 to 20 percent
- state: works at toy scale
- worth: speculative: scrap and iteration are a large share of cost in printed ceramic parts (own knowledge; not in the pages read)
- model: fitted
- obstacles: S5 shows shrinkage ranging from minus 17.3 to 68.8 percent depending on firing order for one material, which means distortion is process-dependent; no page I read supplies a validated predictive simulator for complex shapes. Design (simulation and inverse compensation) plus data
- practice: print, fire, measure, rescale, repeat
- math: an inverse problem for shape compensation: find a green shape whose image under the viscoelastic sintering flow is the target, with existence and error bounds
- mark: own
- source: S5

### V: Ceramics densified near room temperature by a transient liquid (cold sintering) for a general list of compounds, not only the few that work now
- topic: CHEM.materials.ceramics-and-glasses
- wants: makers of ceramic and polymer-ceramic composite parts, and of devices that mix ceramics and plastics
- state: works at toy scale
- worth: speculative: firing at hundreds of degrees less saves energy and allows co-firing with polymers (own knowledge)
- model: fitted
- obstacles: S1 mentions cold sintering only in a list of recent methods and does not discuss why it works for some compounds; what I know from memory is that it needs a compound that dissolves slightly in the transient liquid and reprecipitates, which is chemistry, but a design rule for choosing liquid and compound for any target is missing. Weak leaf, not verified by reading
- practice: compound-by-compound trials
- math: none seen
- mark: own
- source: prior

### V: Lead-free piezoelectric ceramics that match lead zirconate titanate in strength of response and temperature range, designed from theory of the phase boundary and domain structure
- topic: CHEM.materials.ceramics-and-glasses
- wants: makers of sensors, ultrasound probes, actuators, injectors
- state: stalled
- worth: speculative: lead zirconate titanate dominates the market and carries a lead-regulation exemption
- model: fitted
- obstacles: no page read covers this; from memory the best lead-free compositions (potassium sodium niobate, bismuth sodium titanate, barium titanate based) match PZT in one property but not in temperature stability and reproducibility, which is chemistry and processing, with the phase-boundary design as the missing idea. One arXiv search returned compositions papers but I read none. Weak leaf
- practice: composition tuning of ceramics near phase boundaries
- math: a Landau-type free-energy construction that gives the composition set with a flat energy surface between phases, with a proof of how wide the temperature range can be
- mark: own
- source: prior

## Impressions
The strongest leaves are the first and the waste-glass one. The sintering story is the clearest case in the pages of a field being overturned by its own mechanism work: flash sintering was explained by electric-field defects and turned out to be mostly about heating rate, which turns a materials mystery into a heating-design problem with a known stability limit (a few millimetres) and a clean control question. The glass side shows a rare thing: a design done on a computer before anything was melted (S3), but one-off and not a machine. The waste-glass question is stalled because of missing thermodynamic data more than design, which makes it a weaker target for mathematics than it first looks. Where a result would clearly not help: lead-free piezoelectrics and cold sintering, which are chemistry-limited. The printing leaf has a clear design idea (volume budgeting) but the source demonstrates only a 15 millimetre part with low density.

## Not covered
Glass melting furnaces and their energy, optical fibre and its loss limits, ceramic matrix composites for engines (SiC fibre composites; cost dominated by slow vapour infiltration), transparent ceramics, thermal barrier coatings and their attack by molten dust, bioactive glass, glass-ceramics, and ceramic fuel cells and membranes (partly under other topics). I read nothing about lead-free piezoelectrics or cold sintering beyond a list entry. I used one of four web searches and found its pages were mostly on blocked hosts; one open OSTI report was read in part.
