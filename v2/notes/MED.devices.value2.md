# MED.devices: Surgery and medical devices (value pass)

## Before reading
This subfield builds engineered systems that act on or inside the body: implanted pacemakers and defibrillators, nerve and brain stimulators, insulin pumps with glucose sensors, anaesthesia and ventilator controllers, surgical robots and planning software, prosthetic limbs, wearable sensors, and the software and certification rules around all of them. Its money lies in a few huge chronic-disease markets (diabetes, heart rhythm disease, limb loss, Parkinson disease) and in operating-room and intensive-care time. Its welfare lies in removing human attention from tasks a person does badly around the clock (counting carbohydrates, watching a depth-of-anaesthesia number, re-tuning a stimulator). Before searching I listed capabilities that were promised and have stalled or live only in the laboratory. By topic: insulin delivery (a pump that needs no meal announcement; a pump that handles exercise), anaesthesia and critical care (all three anaesthetic drug classes under one automatic loop; ventilator weaning without a protocol-following nurse), surgical robotics (autonomous work on soft tissue; planning that guarantees the tool path is safe), prosthetics (a hand controlled as naturally as a real one; sensation fed back), implantable devices (several implants cooperating safely; stimulators that tune themselves; devices whose firmware is correct before release), software and certification (plug-and-play device interoperability promised since 2004; replacing clinical trials with simulated patients), wearables (blood pressure with no cuff). At the end I asked what the field has given up on: mostly fully unattended operation. Almost every "hybrid" product keeps a human in the loop because nobody can show the unattended version is safe across patients.

## Sources
- S1 | https://arxiv.org/pdf/1910.03768 (Physiological Closed-Loop Control review, IEEE-style survey covering insulin, anaesthesia, ventilation) | read in full: yes (downloaded PDF, extracted text; read the insulin, anaesthesia, discussion and conclusion sections closely, skimmed the rest and the reference list) | Authors blame the models used to design controllers: meals, exercise, sleep and circadian effects make insulin sensitivity vary within one person; anaesthesia sensors (the depth-of-anaesthesia index) can be fooled by muscle relaxants, so a controller can hit the number without reaching the real depth; patient data are too few to cover all patients; model-free controllers are hard to evaluate and their regulatory route is unclear; many published methods do not show their models suit the intended use. Mostly a design and model-credibility question, with sensing partly physics. | new leaves: 5
- S2 | https://arxiv.org/pdf/1512.08083 (Model Checking Implantable Cardioverter Defibrillators, Abbas et al.) | read in full: yes (downloaded PDF, extracted text; read abstract, introduction, conclusion; read model sections lightly) | Authors say heart plus defibrillator can in principle be verified as a closed loop, but the exact method is not computable in general and their results are theoretical, motivating concrete tools. Inappropriate shocks come from poor rhythm detection. Design and mathematics question. | new leaves: 1
- S3 | https://www.frontiersin.org/journals/rehabilitation-sciences/articles/10.3389/fresc.2026.1845424/full (review of myoelectric control for hand, wrist, elbow) | read in full: partly (first ~100,000 of ~153,000 characters, via the fetch tool; the remainder was reference list and page furniture) | Authors: grip patterns chosen one at a time are slow and unintuitive; pattern-recognition control assumes stable signals and fails across sessions and with limb movement; sockets trade comfort against electrode contact; most hands have no sensation; development chased degrees of freedom over reliability, ease and comfort. Surface muscle signals vary with sweat, electrode shift and fatigue (physics/experiment), but control that assumes stability is a design failure. | new leaves: 1
- S4 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11387187/ (Wearable cuffless blood pressure tracking: when will they be good enough?) | read in full: yes (fetched full page, summarized by the fetch tool) | Authors: reading like a cuff is easy, tracking changes in calm, sleep and excitement is not; most devices lean on an initial cuff calibration and drift; machine-learned models lean on age and sex; makers update algorithms so performance shifts between versions; reference method is itself poorly repeatable. Mix of design (calibration-free model) and experiment (validation protocol). | new leaves: 1
- S5 | search summary only (autonomous surgery reviews, BMJ Surgical Interventions 2025; Biomedical Engineering Letters 2023) | read in full: no (PMC pages blocked by a browser check) | No clinically deployed level 4 or 5 autonomous surgical robot; approved autonomous systems are for bone (hard tissue); soft tissue is hard to model and sense in real time. | new leaves: 1
- S6 | search summaries only: adaptive deep brain stimulation (Delphi consensus 2024, ADAPT-PD trial 2025), closed-loop ventilation (Cochrane 2025), medical device interoperability (MD PnP, ASTM F2761), software recalls (NIST Wallace and Kuhn 2001, IEEE Spectrum), patient-specific implants | read in full: no | Adaptive stimulation: little data, risk of over/under-stimulation, expertise needed. Ventilation: benefit real but moderate-certainty. Interoperability: standards exist, adoption slow; no post-mortem found. | new leaves: 4

## Value leaves
### V: An artificial pancreas that needs no meal announcement, carbohydrate counting or exercise warning
- topic: MED.devices.insulin-delivery-and-closed-loop-control
- wants: People with type 1 diabetes (millions worldwide), their parents and caregivers; health systems paying for complications
- state: works at toy scale (supervised trials of fully automatic loops; products on the market are hybrid and still require announcing meals)
- worth: speculative: type 1 diabetes alone is on the order of 8 million people; removing the daily burden and missed-bolus highs would be worth thousands of dollars per patient per year in avoided complications and time. No single sourced figure.
- model: fitted (virtual-patient simulators fitted to data, with a designed controller on top)
- obstacles: insulin takes about 70 minutes to peak, so unannounced meals cause highs or, if over-corrected, lows (physics of insulin absorption, but the controller design is the lever); no accurate exercise model exists; insulin sensitivity changes 15-20 percent with sleep and circadian timing (S1, authors blame models and unmodelled variation, i.e. design). Search results report fully closed-loop systems show more post-meal highs and more low-glucose risk than announced ones.
- practice: hybrid closed loop with user-announced meals; hand-tuned per-patient settings; trials in supervised hotels
- math: a controller with a provable safety envelope under bounded, unknown meal and sensitivity disturbances (robust set-invariance with delayed actuation)
- mark: in source
- source: S1

### V: A single automatic loop for anaesthesia that controls sedation, pain relief and muscle relaxation together and cannot be fooled by its sensor
- topic: MED.devices.anaesthesia-and-critical-care-control
- wants: Hospitals, anaesthetists, surgical patients (hundreds of millions of anaesthetics a year)
- state: works at toy scale (studies mostly control sedation depth alone; the other two drugs stay manual)
- worth: speculative: reduction of awareness events and drug overdose, and freeing anaesthetist attention in resource-poor settings; no sourced figure
- model: fitted (drug-response models fitted to patient data)
- obstacles: depth-of-anaesthesia index can reach its target without real depth when muscle relaxants are given (S1; design of control around a flawed sensor); surgical stimulation is a hard disturbance; patient-to-patient variability with limited data (S1); adaptive PID controller produced unacceptable oscillation in practice (S1). Regulators and ethics also named in search summary.
- practice: manual infusion guided by target-controlled pumps; single-drug closed loops in trials
- math: multi-input controller whose guarantees hold under uncertain, patient-dependent dose-response curves and a sensor with a known failure mode
- mark: in source
- source: S1

### V: A robot that carries out parts of surgery on soft tissue without a surgeon steering each move
- topic: MED.devices.surgical-robotics-and-planning
- wants: Hospitals, patients waiting for surgery, countries short of surgeons
- state: stalled (only bone-cutting systems are autonomous; the leading soft-tissue prototype does suturing in animals)
- worth: speculative: surgical robot market is tens of billions of dollars; autonomy would widen access and shorten operations; no sourced figure
- model: fitted
- obstacles: reviews say soft tissue is hard to model and sense in real time, and that safety and standards are unresolved (S5; mixed: tissue modelling is design/mathematics, perception is experiment). Regulators lack a way to certify.
- practice: surgeon-controlled robots; autonomy only for hard tissue where the plan is fixed before cutting
- math: tissue-deformation models with certified error bounds that a planner can plan against, plus a proof that the tool never exceeds a force limit
- mark: in source
- source: S5

### V: Brain and nerve stimulators that retune themselves from the patient's own signals, without a specialist reprogramming visits
- topic: MED.devices.implantable-devices-and-pacemakers
- wants: People with Parkinson disease, epilepsy and other implanted-stimulator patients; clinics that now spend hours per patient tuning
- state: works at toy scale (approved sensing devices; small trials of adaptive mode; few patients)
- worth: speculative: hundreds of thousands of people have deep brain stimulators; cutting specialist tuning and improving symptom control would be worth a few thousand dollars per patient-year; no sourced figure
- model: fitted
- obstacles: limited understanding of which neural signals mark which symptoms; risk of over- and under-stimulation; high expertise needed (search results from a 2024 Delphi consensus study and a UCSF team; mostly physiology/experiment, partly a missing control design with safety limits)
- practice: clinician-set thresholds; single or dual threshold adaptive modes in trials
- math: a learning controller with a hard guarantee that stimulation stays inside a safe range while it adapts
- mark: in source
- source: S6

### V: A prosthetic hand controlled intuitively enough that users keep wearing it
- topic: MED.devices.prosthetics-and-orthotics
- wants: People with upper-limb loss; abandonment is reported at 35-39 percent in the studies cited by searches
- state: works at toy scale (laboratory pattern-recognition control works on a table, degrades in daily life)
- worth: speculative: tens of thousands of dollars per device; value is in use rather than purchase; no sourced aggregate
- model: fitted
- obstacles: surface muscle signals drift with sweat, fatigue, limb position and electrode shift (physics/experiment); control that assumes stable signals (design); one-at-a-time grip switching; no touch feedback; socket comfort against contact (S3; authors say priorities followed degrees of freedom rather than reliability)
- practice: fixed grip modes, pattern recognition retrained by clinicians, targeted nerve transfer surgery
- math: control that is provably stable under drifting input statistics and can update itself without supervision
- mark: in source
- source: S3

### V: Plug-and-play connection of medical devices at the bedside, where devices from different makers share data and safely act on each other
- topic: MED.devices.medical-device-software-and-certificatio
- wants: Hospitals, intensive-care units; patients harmed by alarm fatigue and manual transcription
- state: stalled (programme started 2004, standard ASTM F2761 and open implementation exist; wide deployment has not followed)
- worth: speculative: preventable-error and alarm-fatigue costs in the billions; no sourced figure
- model: designed
- obstacles: I could not find a post-mortem. Search results suggest adoption needs proven safe use in practice, and later work lists security and device discovery as open. Whether the cause is design or market incentives is not established by what I read (S6: no).
- practice: vendor-by-vendor integration with custom interfaces
- math: composition rules that certify a combination of separately approved devices as safe without re-testing the whole
- mark: own
- source: prior

### V: Pacemakers, defibrillators and leadless implants that are proved safe against the heart they sit in before release
- topic: MED.devices.implantable-devices-and-pacemakers
- wants: Roughly 10,000 new defibrillator implants a month in the US (S2); manufacturers facing firmware recalls
- state: works at toy scale (closed-loop heart-and-device models exist for pacemakers and in theory for defibrillators)
- worth: S2 reports 10,000 implants per month in the US; search results report firmware at 41 percent of 1990-2000 pacemaker and defibrillator recalls (vendor blog, not verified). Speculative otherwise.
- model: fitted (heart models are fitted; device code is designed)
- obstacles: the verification method for the defibrillator loop is not computable in general and results are theoretical (S2; design/mathematics); heart models fit patients imperfectly (physiology); multi-device cooperation not covered in what I found
- practice: bench testing, clinical trials, post-market recalls
- math: decidable or scalable verification for hybrid heart-device models with a proved link between model and patient variation
- mark: in source
- source: S2

### V: Credible simulated patients that stand in for part of a clinical trial of a control-based device
- topic: MED.devices.medical-device-software-and-certificatio
- wants: Device makers (trial costs are tens of millions of dollars per device, speculative), regulators, patients waiting for devices
- state: works at toy scale (accepted for insulin-controller screening; a V&V 40 standard for model credibility exists)
- worth: speculative: cutting years and large sums from approval of controlled-drug and implant devices
- model: fitted
- obstacles: S1 says many published methods fall short of showing a model suits its intended use, limited data and a large range of disturbances; regulators unclear on model-free controllers
- practice: staged trials; simulator screening before human tests
- math: a coverage guarantee: a finite set of simulated patients such that safe on all implies safe on the whole population under stated assumptions
- mark: in source
- source: S1

### V: A cuffless wristband or patch that tracks blood pressure changes reliably for treatment decisions
- topic: MED.devices.wearables-and-physiological-monitoring
- wants: Hundreds of millions of people with hypertension
- state: works at toy scale (matches a cuff at calibration, drifts afterward); American Heart Association and European Society of Hypertension advise against clinical use (S4)
- worth: speculative: hypertension affects over a billion people; continuous home measurement would improve control; no sourced figure
- model: fitted
- obstacles: readings drift from initial calibration; machine-learned models rely on age and sex; algorithm updates change behavior; reference is poorly repeatable (S4; calibration-free model is design, validation is experiment)
- practice: periodic cuff measurements; devices recalibrated with a cuff
- math: a physical model of pulse-wave timing to pressure with identifiability bounds, so calibration need not be repeated
- mark: in source
- source: S4

### V: Ventilator control that automatically weans patients from breathing machines in every intensive-care unit
- topic: MED.devices.anaesthesia-and-critical-care-control
- wants: Intensive-care units; patients whose ventilator days drive cost and harm
- state: works at cost (a 2025 Cochrane review found moderate-certainty evidence of shorter ventilation and ICU stay; adoption is limited)
- worth: speculative: intensive-care days cost thousands of dollars each
- model: fitted
- obstacles: results vary by patient population, such as post-surgical patients showing no gain; adoption depends on local staffing (search summary; not a design question mainly)
- practice: protocol-directed weaning by nurses
- math: none seen
- mark: in source
- source: S6

### V: Joint implants designed per patient or per population that provably do not loosen or fail
- topic: MED.devices.prosthetics-and-orthotics
- wants: Millions of joint replacement patients a year; revision surgery costs
- state: works at cost (custom knees exist; one early patient-specific design failed catastrophically, with tibial sinking in 56 percent per a retrospective study)
- worth: speculative: revisions are a large share of arthroplasty cost
- model: fitted
- obstacles: reviews say fit is judged immediately rather than by long-term outcome and stress shielding is a risk; software dependency (search summaries, not read in full; design question in part: no validated long-term loosening prediction)
- practice: registry surveillance after the fact
- math: design rule linking implant geometry and bone-remodelling model to loosening risk with an error bound
- mark: own
- source: S6

## Impressions
The strongest pattern across S1 is the same in insulin and anaesthesia: the control design fails because it was made against a model that does not cover meals, exercise, surgical stimulation, or a sensor that can be fooled, and there is no way to certify a loop that must run unattended. The capability the field gave up on is unattended operation; every shipped product keeps a person in the loop. A mathematical result looks decisive for two things: a safety envelope that holds across unknown patient parameters (insulin, anaesthesia, stimulation), and a certified way to compose or verify device-plus-body loops (pacemakers, interoperability). It would clearly not help prosthetic hands and cuffless blood pressure where the main obstacle is drifting signals and validation experiments, though stable-under-drift control is a smaller opening. Surprise: the first paper I read in full says outright that the immediate future of model-free controllers is unclear for regulatory approval, which pushes toward model-based, certifiable designs, favorable for a mathematical contribution. The heart and defibrillator paper is theory only, so verified implants are a leaf with a clear gap but fitted heart models limit transfer.

## Not covered
Surgical planning in detail (bone cutting, radiotherapy-adjacent planning), cochlear and retinal implants, imaging-guided intervention, infusion pump interaction errors, medical-device cybersecurity (excluded), 3D-printed organs, and exoskeletons beyond a mention. Five of the eleven sources were search summaries only and I could not open PMC pages (browser check), so leaves marked S5 and S6 are weaker than the others. Only about four pages were read in full or nearly so, and S3 was read only in part.
