# LIFE.synthetic.cell-free-systems: Cell-free systems (value pass)

## Before reading
A cell-free system takes the working machinery of a cell (enzymes, ribosomes, energy supply) out of the cell, usually as an extract from broken bacterial cells or as a mix of purified proteins, and runs genes and metabolic pathways in a tube, on paper or in tiny droplets. Money lies in fast prototyping of genetic circuits and enzymes (a day instead of weeks), in field diagnostics that need no cold chain (freeze-dried on paper), in on-demand small-batch protein manufacture for outbreaks and remote sites, and in building toward artificial cells. The "model" is a mathematical description of a closed or flowing reaction mix with a fixed pool of shared machinery. Capabilities I expected to be stalled: (1) extracts whose behaviour can be predicted from a model with no per-batch recalibration; (2) circuits that run for days in a closed tube (batches run out of fuel and approach equilibrium); (3) a prototype in a tube that predicts performance in a living cell; (4) long shelf life at room temperature for cheap extract-based kits; (5) diagnostics sensitive enough without a separate amplification step; (6) cheap manufacture of injectable-quality proteins at dose scale. Held already and not repeated: V-549 (mixtures that regenerate their own energy and cofactors), V-550 (self-reproducing synthetic cell), V-558 (replicators protected from parasites). The leaves below look at prediction across batches, translation from tube to cell, dynamics in simple containers, diagnostics, patterning and portable manufacture.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6281764/fullTextXML (authors include J.-L. Faulon, M. Koch and O. Borkowski, from the funding statement initials, "Models for Cell-Free Synthetic Biology: Make Prototyping Easier, Better, and Faster", Frontiers in Bioengineering and Biotechnology 2018) | read in full: yes (the whole mini review, including the table of models, resource competition and metabolism sections and conclusion) | new leaves: 3. Authors: "the main limit for lysate-based cell-free in metabolic engineering and modeling remains extract preparation": extract efficiency differs by experimentalist, parameters change with every batch, "preliminary control of the extract quality and tuning of model parameters on each batch is required ... and precludes generalization"; the cause of production stopping after about 8 hours is not identified; resource costs are not additive when several genes are expressed; parameters are borrowed from in-vivo measurements, "not entirely satisfactory". Mix of experiment and modelling, with extract preparation the first
- S2 | https://arxiv.org/pdf/2509.22285 (Gaizauskaite, Crean, Banlaki, Kalkowski, Niederholtmeyer, "Controlled protein synthesis and spatial organisation in microfluidic environments", 2025) | read in full: abstract, introduction, the sections on compartments, dynamic experiments and non-equilibrium conditions, and the conclusions (most of the review); the boundary-free synthesis details skimmed | new leaves: 3. Authors: reactions "are mostly performed in a closed batch format, where they rapidly approach chemical equilibrium, the equivalent of cell death"; "the study of dynamic gene networks, such as oscillators, is impossible in batch reactions due to the accumulation of products and the lack of metabolic homeostasis"; regulation of "a large number of partly incompatible biochemical reactions" is hard; membrane-bound compartments with exchange are limited by the available membranes; flow on a chip extends synthesis past 24 hours and raises yield sevenfold; coupled oscillators in connected chambers give patterns. Largely experiment/engineering; some design
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6358126/fullTextXML (a single-author perspective, probably by K. Pardee judging from its text, "Perspective: Solidifying the impact of cell-free synthetic biology through lyophilization", Biochemical Engineering Journal 2018) | read in full: introduction, the sensing and diagnostics part of "current state", the whole "challenges and opportunities" section and the conclusion; the manufacturing and education sections of "current state" skimmed | new leaves: 3. Author: first paper-based sensors lacked sensitivity until an isothermal amplification step improved the detection threshold by about 10^6; recombinant freeze-dried kits stay active for a year at room temperature but extract kits have published stability data only to five months; freeze-drying is a barrier to scale-up; no careful evaluation of best practice for freeze-drying exists; purification for injected drugs needs a simple, robust, low-cost scheme; the author asks for standardised reporting. Mostly experiment, cost and coordination, with some design
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7925609/fullTextXML ("Applications, challenges, and needs for employing synthetic biology beyond the lab", Nature Communications 2021) | read in full: the introduction and the cell-free production platforms section with the following "ongoing challenges and needs" paragraphs (about a tenth of this long review); the other platform sections not read | new leaves: 2. Authors: cell-free platforms suit small quantities needed fast (4 to 6 hours) and have shelf stability of two months (extract lyophilised) to three months at 37 degrees (with protective additives); "progress in the design of reaction systems to yield larger production titers is needed to enable ... more than a few doses"; complex glycosylation will be required; automation and cost are needed for off-the-grid use; portable platforms (a briefcase-sized system, a cGMP-quality process in under nine hours) exist. Mixed engineering and cost; some design
- Searches used: 1 (cell-free challenges and scale-up); further papers were found by querying the Europe PMC search interface and the arXiv listing interface. I did not record the author names of S4 from the page (affiliations shown were at the University of Texas at Austin); the title and journal above are from the page.

## Value leaves
### V: A cell-free extract whose behaviour is predicted by a model from its recipe, with no recalibration for each batch or each laboratory
- topic: LIFE.synthetic.cell-free-systems
- wants: labs and companies using cell-free systems for prototyping circuits and enzymes; makers of diagnostics kits that must give the same reading from batch to batch
- state: stalled
- worth: speculative: S1 says per-batch tuning "precludes generalization"; a predictable extract would let the prototype numbers carry between users
- model: fitted
- obstacles: S1: extract efficiency "can differ strongly depending on the experimentalist", parameters vary from batch to batch and from living cell to extract, the cause of the end of production after about 8 hours is not identified, costs of expressing several genes are not additive; authors propose automated extract production as the way forward. Largely experiment (extract preparation) and partly modelling (identifiability of parameters from few experiments); S1 notes an optimal experiment design approach (Halter et al. 2018) that reduces the experiments needed
- practice: calibrate each batch with control reactions and fit the model to them (S1)
- math: an identifiability result: the smallest set of calibration experiments from which all parameters of a given coarse model can be determined, plus a composition rule for non-additive resource costs
- mark: in source
- source: S1

### V: A tube prototype of a circuit or pathway that predicts its performance in a living cell, with a stated error
- topic: LIFE.synthetic.cell-free-systems
- wants: synthetic biologists, metabolic engineers, and biomanufacturers who prototype in tubes to avoid weeks of cell-based work
- state: works at toy scale
- worth: speculative: S1 calls cell-free "the ideal platform for circuits prototyping" but says predictions are good for qualitative behaviour only
- model: fitted
- obstacles: S1: crowding and resource distribution are "significantly altered" in a tube and there is no host competition; parameters are borrowed from living cells by dilution factors, "not entirely satisfactory"; quantitative parametrisation is left to systems-biology methods. The one cited success (Borkowski et al. 2018) predicts expression costs for growing cells. Design and modelling question, with experimental data needed on both sides
- practice: prototype in a tube, then rebuild and tune in the cell; the translation is learned case by case
- math: a mapping between the tube model and the cell model (state spaces and parameters) with an error bound, for circuits in a stated class
- mark: in source
- source: S1

### V: Gene circuits that run for days, including oscillators, in a simple closed container with no pumps or chips
- topic: LIFE.synthetic.cell-free-systems
- wants: researchers building dynamic cell-free circuits and artificial-cell programmes; makers of cheap timed or pulsing diagnostics
- state: stalled
- worth: speculative: S2 states that dynamic networks are "impossible" in batch, which blocks a whole class of circuits from the cheap format
- model: designed
- obstacles: S2: products accumulate and fuel is lost so a batch approaches equilibrium; chips with membranes or valves give steady state and extend synthesis beyond 24 hours (sevenfold yield) but are not a simple tube; regulation of many partly incompatible reactions is hard. This overlaps the held leaf V-549 (regeneration of energy and cofactors) and is recorded as the dynamic-circuit view. Design question (waste removal or buffering inside the reaction) plus chemistry
- practice: continuous-flow microfluidic reactors with valves (S2), or repeated dilution by hand
- math: a design rule for circuits that remain dynamic with a finite fuel supply and a finite waste capacity (a bound on how long a given oscillator lasts), and for adding buffering that extends it
- mark: in source
- source: S2

### V: Programmed spatial patterns (stripes, gradients, waves) in a cell-free medium from circuits designed to a target pattern
- topic: LIFE.synthetic.cell-free-systems
- wants: researchers building artificial tissues and cells; microfabrication and materials makers who would like patterns made by gene expression
- state: works at toy scale
- worth: speculative: no figure; S2 describes patterns that resemble multicellular behaviour in connected chambers
- model: designed
- obstacles: S2: patterns have been obtained from coupled oscillators in microfabricated chambers with diffusion channels (Bar-Ziv group), requiring non-equilibrium conditions, which a batch cannot supply; the move to boundary-free media is only started. Design and mathematics question (inverse design of reaction-diffusion circuits); chemistry and chips are the practical block. Overlaps the held tissue-pattern leaf V-553 in spirit but concerns chemistry in vitro
- practice: trial and error with chamber geometry and diffusion rates
- math: inverse design of reaction-diffusion networks: for a target pattern, a circuit (and chamber coupling) that provably produces it, and a robustness bound
- mark: in source
- source: S2

### V: Networks of cell-sized compartments with selective membranes that exchange chosen molecules with each other and the surroundings and compute a stated function
- topic: LIFE.synthetic.cell-free-systems
- wants: builders of artificial cells, smart therapeutics, microscale chemical factories
- state: works at toy scale
- worth: speculative: no figure
- model: designed
- obstacles: S2: droplets are hermetic and trap any function inside; proteinosomes and porous capsules allow exchange but with size-exclusion selectivity only; genetic material is usually immobilised so exchange is limited to small molecules; functionalised lipid membranes with proteins are the goal. Mostly chemistry and materials, with a design part on communication rules. Overlaps the held consortium leaf V-555 (cells that communicate) in a non-living form
- practice: arrays of droplets joined by interface bilayers, small numbers
- math: a communication-and-computation model for compartment networks with a proved composition rule (what a network of selective compartments can compute)
- mark: in source
- source: S2

### V: Diagnostic cell-free sensors that reach clinically useful sensitivity without a separate amplification step, with a bounded false-positive rate
- topic: LIFE.synthetic.cell-free-systems
- wants: low-cost field diagnostics for viral and bacterial infections and resistance genes in resource-limited settings
- state: works at cost
- worth: speculative: S3 says the first paper-based sensors were not sensitive enough; adding isothermal amplification gave an improvement of about 10^6 and detection of clinically relevant (femtomolar) Zika RNA in infected serum
- model: designed
- obstacles: S3: sensitivity of the sensing circuit alone was insufficient, requiring an upstream amplification step and sample preparation; physics sets part of the limit (how few molecules can trigger a switch) and design sets the rest (signal gain, leak). Design question, partly physics
- practice: couple isothermal amplification to toehold-switch sensors (S3); the amplification adds steps, cost and contamination risk
- math: signal-amplifying circuits with a proved gain-versus-leak trade-off, giving the minimum detectable concentration for a stated false-positive rate
- mark: in source
- source: S3

### V: Cheap extract-based kits that stay active for years at room temperature, with predicted retention of activity
- topic: LIFE.synthetic.cell-free-systems
- wants: makers of field diagnostics, portable manufacturing units, teaching kits, and users in places without a cold chain
- state: works at cost
- worth: speculative: S3 estimates an autolysate extract at about one dollar per millilitre, so storage and distribution would dominate cost
- model: fitted
- obstacles: S3: published stability data for extract-based freeze-dried systems stop at five months while purified-enzyme kits last a year; freeze-drying itself is a capital cost barrier to scale; trehalose-based drying in ambient air lasted months at 37 degrees. S4: two months of shelf stability demonstrated for freeze-dried extracts, three months at 37 degrees with protective additives. Mostly experiment, formulation and cost; this is a weak leaf for a mathematical result and I record it plainly. The two pages differ on the storage durations (five against two months for extracts), which probably reflects different formulations
- practice: freeze-drying with protective sugars; trial storage tests lasting months
- math: none seen (an accelerated-ageing model with proved error bounds would be statistical)
- mark: in source
- source: S3, S4

### V: Hands-free manufacture of a quality-controlled injectable protein dose from stored reagents, at dose scale rather than microgram scale
- topic: LIFE.synthetic.cell-free-systems
- wants: outbreak response, remote clinics, military and space missions; patients who need personalised or low-volume biologics
- state: works at toy scale
- worth: speculative: S4 gives a briefcase-sized system that makes cGMP-quality protein in under nine hours and a chip that makes an antimicrobial dose in six hours; the quantities are micrograms to milligrams
- model: designed (the control software), fitted (reaction yields)
- obstacles: S4: titres must rise for "more than a few doses at a time"; complex glycosylation not yet available; automation and system cost; S3: purification for injection needs a simple, robust, low-cost method. Mostly chemistry, engineering and regulation; the part a mathematical result could address is process control with guaranteed quality. Weak for the project; recorded plainly
- practice: small batches, manual or semi-automated purification, one product per run
- math: a process-control guarantee that the output meets a quality specification despite batch-to-batch variation in the extract (links to the first leaf)
- mark: in source
- source: S4, S3

## Impressions
The strongest hooks for a mathematical result sit in the model-and-prediction cluster: predicting behaviour without per-batch recalibration (S1), translating tube results to cells (S1), and keeping dynamic circuits alive in a finite tube (S2). In all three the authors blame the extract preparation and experiments as much as the models, so the mathematical piece is smaller than in the other units, and the two cleanly mathematical items are the identifiability bound on calibration experiments and the lifetime bound for a dynamic circuit with a finite fuel supply. S3 and S4 describe mostly cost, storage and engineering barriers (freeze-drying, purification, glycosylation), which a theorem will not move, and I record those leaves with a plain warning. A belief overturned: I thought the barrier to cheap cell-free manufacture was yield per litre; S4 says yield per dose of 4 to 6 hours makes cell-free right for small quantities, and the missing piece is moving up to more than a few doses. I also expected cell-free prototypes to be predictive of cells; S1 says only qualitatively. The diagnostics leaf is the most concrete welfare case, since amplification was required to reach clinical sensitivity, but how far physics limits sensitivity is not settled in these pages.

## Not covered
Cell-free metabolic engineering of chemicals (the held V-549 deals with it), unnatural amino acid incorporation (title seen, paper not read), the build of a synthetic cell (V-550), glycosylation chemistry, in-vitro evolution and screening with machine learning, cell-free DNA in medicine (different meaning of the words), wireless engineering use of "cell-free". S4 is a long review of which I read about a tenth.
