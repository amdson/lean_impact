# MED.pharma: Pharmacology and drug development (value pass)

## Before reading
This subfield designs how a drug is dosed, packaged, made and watched once it is on the market. Pharmacokinetics is the mathematics of how a drug moves through the body (taken up, spread among organs, broken down, cleared) and so how much to give; formulation and delivery is the design of the pill, injection or nanoparticle that carries the drug to where it should act; manufacturing and quality control is making every dose identical, now moving from batch production to continuous production lines; drug safety monitoring is finding harmful effects from reports after approval. The money lies in the cost of developing a drug (billions of dollars per approved drug, dominated by failures), in manufacturing cost and drug shortages, and in harm avoided. From memory, the stalled or toy-scale capabilities are: predicting a new drug's behaviour in people before a human is dosed, especially for nanoparticles and biologic drugs; designing a delivery particle on paper to reach a chosen organ; a production line that releases each dose on the basis of live measurements and a model, not end-of-batch tests; dosing software tailored to the individual with a safety guarantee; and safety signal detection that knows how many false alarms it gives.

## Sources
- S1 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8400279/fullTextXML (Wahlich 2021, Review: continuous manufacturing of small molecule solid oral dosage forms, Pharmaceutics) | read in full: introduction, the table of challenges to adopting continuous manufacturing and the business-case and incentives passages (about the first 12 000 of 124 000 characters); the unit-operation sections not read | seven drug products approved from continuous lines since 2015, "take-up by industry has been quite slow despite encouragement from the regulatory agencies"; challenges listed are mainly investment cost, plant layout, skills, regulatory submission and equipment; also "control algorithms and models require adjustment to accommodate changes in raw materials". The obstacles are economics, regulation and skills more than design | new leaves: 2
- S2 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8234957/fullTextXML (Kim et al. 2021, Process analytical technology tools for monitoring pharmaceutical unit operations, Pharmaceutics) | read in full: abstract and the whole Conclusions; the tool-by-tool sections not read (165 000 characters) | says accurate and efficient process monitoring by in-line instruments plus statistical models is possible; the authors state a recipe (understand which process settings drive quality, pick the instrument, collect data, model, verify) and no unsolved design problem. A contrast to the first source | new leaves: 0
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11320736/fullTextXML (Ozbek, Genc and Ulgen 2024, Advances in PBPK modeling of nanomaterials, ACS Pharmacology and Translational Science) | read in full: abstract, the section "Challenges on ADME and scaling", the in vitro to in vivo extrapolation challenges and the Future Aspects; the case studies and tables not read | nanoparticle behaviour in the body depends on a protein coat that forms on the surface and is set by thermodynamics, "independent of the physiological rates" of the animal, so standard scaling from animals by body size "are not adequate"; the authors call for methods that "take into account biocorona dynamics". A modelling question with a data gap | new leaves: 2
- S4 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12014456/fullTextXML (2025 perspective on the READUS-PV reporting guideline and disproportionality analysis, Frontiers in Pharmacology) | read in full: the whole limitations section (data, metrics, interpretation) and the discussion of the guideline; the introduction not read | spontaneous reports lack the number of people exposed, so incidence and comparative risk cannot be estimated; the common statistics each fail in some regime (the reporting odds ratio is "highly sensitive to rare events", needs an arbitrary 0.5 correction); the method has "no study design" elements such as confounder control and power calculations and is "primarily a hypothesis-generating tool". Data limits first, statistical design second | new leaves: 2
- S5 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12443087/fullTextXML (2024-25 review, Conducting and interpreting disproportionality analyses, Frontiers in Drug Safety and Regulation) | read in full: the Conclusion and the first table of design features; the rest not read (101 000 characters) | public report databases let anyone run analyses "timely and cheaply", with a flood of poorly reported and over-interpreted results ("pharmacovigilance syndrome": using such data to infer causality or incidence); "no gold standard exists" for the measure | new leaves: 0
- S6 | https://arxiv.org/pdf/2308.01402 (Ding et al. 2023, Machine learning-guided lipid nanoparticle design for mRNA delivery) | read in full: abstract, the opening of the introduction, the discussion of results and the conclusion; the methods read only in part | design of the lipid nanoparticle "relies on laborious and costly experimental methods"; the authors built a data set of only 622 nanoparticles from published papers and reached 98 percent test accuracy on a classification, but one model type "did not perform well on out-of-distribution data" | new leaves: 2
- S7 | search summaries only (PBPK for newer drug types such as antibodies and gene therapies; continuous-manufacturing control and real-time release; lipid nanoparticle reviews on liver bias and extrahepatic delivery) | read in full: no (search summary) | PBPK for non-small-molecule drugs is early stage because physiological and experimental data to parameterise models in advance are scarce; dissolution has no real-time alternative so model prediction from process settings is the only real-time route; most continuous unit operations are still controlled one at a time; nanoparticles go to the liver through binding to blood apolipoproteins | new leaves: 2 (supporting)

## Value leaves
### V: Predicting before first human dosing how a nanoparticle drug spreads through the human body from laboratory and animal data
- topic: MED.pharma.pharmacokinetics-and-dosing
- wants: developers of nanoparticle and lipid-particle medicines (cancer, vaccines, RNA therapy), regulators
- state: stalled
- worth: speculative: no figure in the sources; nanomedicine is a large and growing class and every human dosing decision for it today rests on trial and error
- model: fitted
- obstacles: the protein coat that forms on a particle is set by chemistry and the body's fluids and does not scale with body size, so the standard way of scaling animal results by body mass fails; interspecies blood protein differences change the coat; the authors call for models that "take into account biocorona dynamics" (S3; a modelling question, with missing data on coat kinetics)
- practice: animal studies then human trials; population models fitted after the fact
- math: a scaling law for particles whose behaviour depends on two time scales (the body's clearance and the coat's formation), with a proof of when allometric scaling is valid
- mark: in source
- source: S3

### V: Predicting the behaviour of antibody, oligonucleotide and gene-therapy drugs in people from structure and laboratory assays, before animal or human testing
- topic: MED.pharma.pharmacokinetics-and-dosing
- wants: biologic and gene-therapy developers
- state: works at toy scale
- worth: speculative: biologic drugs are the largest growing class by sales (hundreds of billions of dollars yearly); the benefit is fewer failed trials
- model: fitted
- obstacles: search summaries (S7) say that for these drugs the physiological and experimental data to build a model in advance are scarce and that models need clinical data before they are trusted. Mostly missing data, not design; weak leaf
- practice: small-molecule-style whole-body models borrowed for antibodies; human data used to calibrate
- math: none seen
- mark: in source
- source: S7

### V: Dosing software for an individual patient that comes with a stated probability of staying inside the safe and effective range
- topic: MED.pharma.pharmacokinetics-and-dosing
- wants: hospitals dosing drugs with narrow safety windows (some antibiotics, immunosuppressants, cancer drugs); children and people with organ failure
- state: works at cost
- worth: speculative: avoids toxic overdoses and under-treatment; no figure in the sources
- model: fitted
- obstacles: search summaries (S7) say classical whole-body models "struggle to represent uncertainty and interindividual variability" and that small samples limit precision. A statistical-design question; but data scarcity is a second cause
- practice: therapeutic drug monitoring by blood tests and rule-of-thumb adjustment; model-informed dosing is used for a few drugs
- math: a dose-adjustment rule with a proven bound on the probability of leaving the target range, given the uncertainty of the patient's parameters, updated as measurements arrive
- mark: own
- source: S7

### V: Designing on paper a lipid nanoparticle that delivers RNA to a chosen organ other than the liver
- topic: MED.pharma.drug-formulation-and-delivery
- wants: RNA and gene-editing therapy developers; vaccine makers
- state: works at toy scale
- worth: speculative: delivery is called "the single most recognized obstacle" to RNA medicines (S6); extra-liver delivery would open diseases of the lung, spleen, bone marrow
- model: fitted
- obstacles: design optimisation "relies on laborious and costly experimental methods" (S6); the machine-learning proof of concept used only 622 nanoparticles from papers and one model type failed on out-of-distribution data (S6); the search summaries (S7) add that standard particles go to the liver through binding of apolipoproteins in the blood, and each part of an ionizable lipid affects the others in ways hard to design. A mixture of missing data, biology and the lack of a mechanistic model
- practice: high-throughput screening of thousands of formulations, then animal tests; newer machine-learning prioritisation of candidates
- math: none seen
- mark: in source
- source: S6

### V: A model that predicts how mixtures of several lipid components determine particle structure and release, from first principles
- topic: MED.pharma.drug-formulation-and-delivery
- wants: formulation scientists
- state: stalled
- worth: speculative: would turn nanoparticle design from screening into design
- model: designed
- obstacles: formulation parameters (size, charge, fluidity, packing, ratio to cargo) interact and are tuned empirically (S7, search summary); no source I read states a missing theory, so this is my own framing
- practice: factorial experiments and machine learning on small data sets (S6)
- math: a thermodynamic or coarse-grained model whose predictions of particle size and internal structure from composition are proved to match a defined class of mixtures
- mark: own
- source: S6

### V: A production line that releases each batch of tablets from live measurements and a model, without end-of-batch testing, and tolerates changes in raw materials without retuning
- topic: MED.pharma.drug-manufacturing-and-quality-control
- wants: drug manufacturers; countries wanting resilient supply of medicines
- state: works at cost
- worth: speculative: S1 quotes a continuous-manufacturing market of about 2.3 billion dollars in 2018, rising to 3.8 billion in 2024; the value is faster response to shortages, less stock and less waste
- model: fitted
- obstacles: seven approved products since 2015 and slow uptake "despite encouragement from the regulatory agencies" (S1). The list of reasons in S1 is investment cost, plants in the wrong places, skills, no harmonised approval process, and lack of equipment; and "control algorithms and models require adjustment to accommodate changes in raw materials" (S1; this is the only design obstacle in the list). S2 says monitoring by in-line instruments is established. Search summaries (S7) add that dissolution has no real-time measurement, so it is predicted from process settings. This is mostly an economic and regulatory problem; the design part is narrow
- practice: instruments in the line plus statistical models; regulators approve case by case
- math: a control law with a proven guarantee that every quality attribute stays in specification under a bounded range of raw-material variation, and a quality-release rule that regulators could accept as a certificate
- mark: in source
- source: S1

### V: Whole-line control of a continuous production process (powder feeding through tablet coating) treated as one system, with a proof of quality
- topic: MED.pharma.drug-manufacturing-and-quality-control
- wants: manufacturers building end-to-end lines (from the chemical to the tablet)
- state: works at toy scale
- worth: speculative: no figure
- model: designed
- obstacles: search summaries (S7) say most steps are still controlled one at a time with little integration; S1 says end-to-end examples are lacking and the process has limited chances to stop part-way (design of control across coupled steps, partly lack of equipment and experience)
- practice: local controllers per step plus operator supervision
- math: stability and robustness theory for chains of coupled powder-processing steps with delays and lumped uncertainty
- mark: in source
- source: S1

### V: A detector for harmful drug effects in spontaneous reports whose false-alarm rate is known and which accounts for reporting bias
- topic: MED.pharma.drug-safety-monitoring
- wants: drug regulators and manufacturers; patients
- state: works at cost
- worth: speculative: no figure; every marketed drug depends on such surveillance
- model: fitted
- obstacles: reports lack the number of exposed people so rates cannot be estimated; reporting is driven by media, lawsuits and patient programmes; the leading metrics each break down in some regime; the authors say the method cannot remove noise that obscures true signals and "no gold standard exists" for the measure (S4, S5). Mostly a data limit; a statistical design question remains in controlling false alarms across thousands of drug-event pairs
- practice: several metrics are computed and expert reviewers judge each flagged pair
- math: a procedure that controls the expected share of false signals under a stated model of reporting behaviour, or that returns bounds on the risk instead of a point value when exposure counts are unknown
- mark: in source
- source: S4

### V: Detection of harmful interactions between pairs or triples of drugs from reports, without being masked by the single-drug effect
- topic: MED.pharma.drug-safety-monitoring
- wants: pharmacovigilance teams; prescribers of older patients on many drugs
- state: works at toy scale
- worth: speculative: older people often take five or more drugs; harm from interactions is a recognised cause of hospital admission, but I did not find a source with a figure
- model: fitted
- obstacles: search summaries (S7) list masking and interactions as unresolved in the 2024 review; the combinations explode so statistical power vanishes. A statistics and design question
- practice: single-drug analysis and clinical alerts from known interactions
- math: sparse-structure tests for interaction effects with controlled false discovery
- mark: in source
- source: S7

## Impressions
- The clearest design-limited item is the nanoparticle one: the coat on the particle breaks the usual animal-to-human scaling, and the reviewers say what is missing. It is the best leaf from this pass but it is a "fitted" model, so a theorem would carry over only partly.
- Continuous manufacturing is mostly economics and regulation, as the source itself shows; I record the control leaf with a plain statement of that. The one design item there is raw-material variation.
- Safety monitoring is limited by what is in the data, not by an algorithm. A procedure that outputs honest bounds instead of point values is a conceptual change but it would not add information.
- A surprise: the review on in-line instrument monitoring (S2) says the recipe works, so I did not make it a leaf; the stalled part is the control, not the sensing.

## Not covered
Drug discovery and chemical design (other subfields), generic bioequivalence, cold-chain stability of vaccines, freeze-drying, drug-drug interaction prediction from chemistry, crystallisation design (CHEM.synthesis). I read only the first 12 000 and the last 3 500 characters of the two large manufacturing reviews.
