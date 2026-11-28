# ENG.biomedical: Biomedical engineering (value pass)

## Before reading
Biomedical engineering builds devices and instruments that sit in or on the body (insulin pumps, pacemakers, prostheses, neural implants, dialysis machines), diagnostic instruments (lab-on-a-chip cartridges, imaging), and computer models of physiology used to plan treatment. Welfare lies in chronic disease management (diabetes, kidney failure, heart rhythm disorders, paralysis, amputation), in cheaper diagnosis, and in drug development. Capabilities I expected to be stalled or laboratory-only: a fully automatic artificial pancreas (no meal announcement); a patient-specific heart model that plans ablation or predicts arrhythmia; a wearable or implantable artificial kidney; a brain implant that decodes speech or movement for years without recalibration; a powered leg prosthesis that infers the wearer's intent without per-user tuning; lab-on-a-chip diagnostics integrated from sample to answer; organ-on-chip systems accepted as a drug-testing standard; automatic controllers for anaesthesia, fluids and ventilation; implants designed per patient with the long-term bone response predicted; closed-loop stimulation (deep brain stimulation, spinal cord) tuned by model not by clinician.

## Sources
- S1 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11161534/ (Cluitmans, Plank, Heijman 2024, digital twins for cardiac electrophysiology) | read in full: yes | Non-unique link between ECG and cell-level electrical properties (parameters cannot be identified from available data); detailed cell models too costly at organ scale; models exist as poorly documented code; no outcome trials; processing time and workflow. Mostly design and modelling questions, partly experiment (imaging resolution, trials) | new leaves: 2
- S2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9494705/ (review of noninvasive human-prosthesis interfaces for locomotion intent recognition) | read in full: yes (body; remainder was references) | Recognition errors, classifiers fixed while signals drift (electrode shift, sweat, fatigue), per-user training data hard to collect, mode transitions, tests only on stairs and ramps, real-time on-board limits. Mostly design (adaptive, user-independent control); sensing physics is a secondary part | new leaves: 1
- S3 | https://frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2022.919942/full (2022 review of fully closed-loop insulin delivery) | read in full: yes (first 100,000 of 104,889 characters) | Unannounced meals ("the main challenge"), slow insulin action, interstitial sensor lag, exercise, person-to-person and day-to-day variability; 33% of users stopped automatic mode within 12 months. Mix: insulin and sensor physics, plus control design under uncertainty | new leaves: 1
- S4 | https://spectrum.ieee.org/three-ways-to-build-an-artificial-kidney | read in full: yes | Wearable kidney trial halted: gas bubbles in the circuit, kinked tubes, erratic pump, battery and cartridge swaps; implantable silicon membranes fracture; power unspecified; bioartificial kidney lacks a full prototype and funding. Mainly engineering design of the whole system | new leaves: 1
- S5 | https://arxiv.org/html/2603.12279 (2026 review of intracranial speech brain-computer interfaces) | read in full: no (first 100,000 of 476,540 characters) | Decoders tied to one person, frequent recalibration, non-stationary signals, chronic stability of arrays, thermal and power limits for many channels. Mix of design (adaptive decoders, transfer) and biology (immune response) | new leaves: 1
- S6 | search summaries only: closed-loop fluid, anaesthesia and ventilation (PMC7940185, PMC6233305, PMC9315597) | read in full: no | Model-based controllers are complicated so heuristic tuning dominates; patient variability makes parameters hard to pin down; evaluation methods for removing the clinician from the loop are unclear | new leaves: 1
- S7 | search summaries only: lab-on-a-chip commercialization (Chin, Linder, Sia 2012; Lab on a Chip 2025 Lucira case study; PMC27071710) and organ-on-chip (PMC7552662, Lab on a Chip 2025 I-Corps study) | read in full: no | Chip-to-world interface, fluid delivery and automation, cost versus central labs, manufacturing, qualification and standards | new leaves: 2
- S8 | search summary only: patient-specific implant design (TU Delft dissertation 2024) | read in full: no | Loosening criteria not agreed; experimental validation lacking | new leaves: 1

Nine web searches were run; six were aimed at failures and unmet milestones.

## Value leaves
### V: An artificial pancreas that needs no meal announcement, carbohydrate counting or exercise input
- topic: ENG.biomedical.physiological-modelling
- wants: people with type 1 diabetes (and insulin-treated type 2), clinicians
- state: works at toy scale (hybrid systems on market; fully automatic ones only in trials)
- worth: roughly 9 million people with type 1 diabetes worldwide and tens of millions on insulin (International Diabetes Federation figures, from memory); diabetes costs on the order of $400 billion per year in the US; the 33% dropout of S3 shows the burden
- model: designed (controller) over fitted physiology
- obstacles: unannounced meals, insulin onset delay, sensor lag (S3; physics of insulin and tissue, so partly outside the model); day-to-day variability of patients (design question: control under uncertain delayed dynamics with guaranteed no-hypoglycaemia)
- practice: hybrid closed-loop commercial systems with meal boluses; tuning by patient and clinician; in-silico trial simulators
- math: robust or stochastic control with a certified safe set for a delayed, uncertain, nonnegative-input system (insulin cannot be removed)
- mark: in source
- source: S3

### V: A heart model of a patient that reliably plans ablation or predicts sudden death
- topic: ENG.biomedical.physiological-modelling
- wants: electrophysiologists, patients with arrhythmia
- state: works at toy scale (research use; no routine clinical use)
- worth: speculative: atrial fibrillation and ventricular tachycardia ablation are about a million procedures a year worldwide with 30-50% repeat rates for atrial fibrillation (from memory); sudden cardiac death is hundreds of thousands of deaths per year in the US
- model: fitted
- obstacles: ECG does not determine the cell-level electrical parameters (identifiability: design/mathematical question); cell models too heavy for organ scale (design question); lack of outcome trials (experiment) (Cluitmans et al., S1)
- practice: clinician judgment with electroanatomic mapping; early model-guided trials
- math: identifiability and reduced-order multi-scale models with error bounds that run within procedure time
- mark: in source
- source: S1

### V: A heart-model personalization that is checked as identifiable before the patient is measured
- topic: ENG.biomedical.physiological-modelling
- wants: model developers, regulators evaluating digital twins
- state: stalled
- worth: speculative: decides which tests are worth doing; reduces invasive mapping
- model: designed
- obstacles: authors say "non-unique relationship between ECG and spatiotemporal electrophysiological properties" limits identifiability; several ionic combinations give the same baseline but differ during tachycardia (S1; modelling design question)
- practice: fit what data allow; report ranges; ad hoc sensitivity studies
- math: measurement-design theorem stating which parameter combinations a given lead set can recover and which predictions are insensitive to the rest
- mark: in source
- source: S1

### V: A leg prosthesis that infers the wearer's intent on any person without per-user training
- topic: ENG.biomedical.rehabilitation-engineering
- wants: lower-limb amputees (powered knees and ankles), prosthetists
- state: works at toy scale (laboratory, structured terrain)
- worth: speculative: about 1 million major lower-limb amputees in the US (rough, from memory); powered devices exist (Power Knee, Empower Ankle) but control is simple
- model: fitted
- obstacles: fixed classifiers against drifting signals, user-specific training data, errors at mode transitions, tests only on stairs and ramps (S2; design question mostly)
- practice: clinician tunes mode thresholds per user; passive devices dominate
- math: adaptive or user-independent control with a bound on transition error and a safe fallback gait
- mark: in source
- source: S2

### V: A wearable artificial kidney that dialyses continuously at home
- topic: ENG.biomedical.biomaterials-and-implants
- wants: about 3.9 million people on dialysis worldwide (from memory); health systems (dialysis costs about $50 billion per year in US Medicare, from memory)
- state: stalled (a 7-person, 24-hour trial halted early)
- worth: large; the dialysis population is the beneficiary and survival is poor under thrice-weekly clinic dialysis
- model: designed (flow circuit, cartridge, pump and control)
- obstacles: gas bubbles that could be deadly, kinked tubes, erratic pump, battery and cartridge swaps, regeneration of a small dialysate volume (S4; UW and UCLA team attribute them to circuit design; this is a system design question, not physics)
- practice: bench and short trials; iterative redesign
- math: flow-network and fault-tolerance design with provable bubble-free operation and safe failure modes
- mark: in source
- source: S4

### V: A brain implant that decodes speech or movement for years without recalibration
- topic: ENG.biomedical.neural-engineering
- wants: people with paralysis or loss of speech; assistive-technology makers
- state: works at toy scale (fewer than 100 implanted people; months of home use)
- worth: speculative: millions with severe speech or motor loss (stroke, ALS, spinal injury)
- model: fitted
- obstacles: decoders subject-specific and non-stationary; frequent recalibration; chronic electrode stability; thermal and power limits with many channels (S5; mix of design and biology: immune response around electrodes is biology)
- practice: recalibration sessions and expert-tuned decoders
- math: decoders with provable invariance under slow signal drift; channel-count and power trade-off law
- mark: in source
- source: S5

### V: Automatic control of anaesthesia, fluids and ventilation that clinicians can trust without constant supervision
- topic: ENG.biomedical.medical-instrumentation
- wants: anaesthetists, intensive care units, military and disaster medicine (few clinicians per patient)
- state: works at toy scale
- worth: speculative: fluid resuscitation and drug dosing errors; staffing relief in intensive care
- model: fitted
- obstacles: model-based controllers are complicated so heuristic tuning dominates; patient parameters hard to pin down; evaluation methods for removing the clinician unclear (S6; FDA workshop and review authors; design and regulatory questions)
- practice: clinician titration; simple rule-based controllers
- math: robust adaptive control with certified bounds on over- and under-dosing under patient variability
- mark: in source
- source: S6

### V: A lab-on-a-chip diagnostic that runs sample to answer with no lab and beats central laboratory cost
- topic: ENG.biomedical.microfluidics-and-lab-on-chip
- wants: clinics without labs, home testers, public health
- state: stalled
- worth: speculative: point-of-care testing market is tens of billions of dollars; the gap is capability not market (S7)
- model: designed
- obstacles: chip-to-world interface, fluid delivery, programmability and automation; cost and performance versus central labs; manufacturing (Chin, Linder, Sia and later perspectives attribute to integration and design for manufacture, not physics)
- practice: lateral flow tests (simple) work; complex assays stay in the laboratory
- math: design-rule or compilation theory for microfluidic circuits (valves, channels) that is correct by construction from an assay specification
- mark: in source
- source: S7

### V: Microfluidic circuits compiled automatically from an assay protocol, with timing and mixing guaranteed
- topic: ENG.biomedical.microfluidics-and-lab-on-chip
- wants: assay developers, chip makers
- state: works at toy scale
- worth: speculative: removes hand-design of each chip, which is a main cost in S7
- model: designed
- obstacles: each chip is hand-designed; programmability is lacking (S7; design question)
- practice: expert layout and iteration, fabrication trials
- math: synthesis algorithms with correctness proof for valve-based networks (fluid-flow constraints, cross-contamination avoidance)
- mark: own
- source: prior

### V: Organ-on-chip platforms qualified as a standard drug-testing step
- topic: ENG.biomedical.microfluidics-and-lab-on-chip
- wants: pharmaceutical companies, regulators
- state: stalled
- worth: speculative: drug development costs on the order of $1-2 billion per approved drug (widely quoted); late-stage failures are the largest cost
- model: fitted
- obstacles: lack of standardization and qualification; reproducibility; complexity of integrating technologies (S7 roadmap and I-Corps interviews; mostly a standards and design question; the biology fit is an experimental question)
- practice: animal studies and cell cultures
- math: none seen (largely experimental qualification), perhaps design rules for scaling-similar flow and shear
- mark: in source
- source: S7

### V: Implants designed for one patient with long-term bone response predicted
- topic: ENG.biomedical.biomaterials-and-implants
- wants: orthopaedic surgeons, implant makers, patients
- state: works at toy scale
- worth: speculative: aseptic loosening is the most common cause of joint replacement revision; revisions are several hundred thousand per year worldwide
- model: fitted
- obstacles: loosening criteria not agreed; experimental validation and large cohorts lacking (S8; modelling and experiment)
- practice: standard sizes, surgeon judgment, long clinical follow-up
- math: mostly none seen; possibly a certified optimizer for implant stiffness with a bone remodelling model
- mark: in source
- source: S8

## Impressions
Most stalled leaves here are control under uncertainty (insulin, fluids, anaesthesia, prosthesis, brain decoding): a human-body model that is never exact, with delays and drifting parameters. A result that certifies safety for a whole family of bodies would matter. The artificial kidney and lab-on-a-chip leaves are system design failures (bubbles, interfaces) where a correct-by-construction design method could help, but money and trials also matter. Cardiac twins hinge on identifiability, a clean mathematical question. Several fields (organ-on-chip, implants) are held back by standards and experiments where mathematics would not be decisive. Weakest: insulin is limited by insulin absorption physics as much as by control.

## Not covered
Imaging and image reconstruction, pacemaker and defibrillator design, surgical robots, drug delivery devices, tissue engineering, and biomechanics of sport. Sources S6 to S8 were search summaries only, not opened in full. S5 was read in part.
