# MED.radiotherapy: Radiotherapy planning and nuclear imaging (value pass)

## Before reading
Radiotherapy treats about half of all cancer patients; it is delivered by linear accelerators (photons), proton or carbon-ion machines, and radioactive sources placed inside the body (brachytherapy). The work that is designed rather than discovered is the plan: how many beams, from which angles, with what intensities, so that the tumour gets a prescribed dose and the nearby organs get little. The money lies in patient outcomes (side effects, local failures), in clinic staff hours (planning takes hours to days per patient), and in capital cost: a proton centre costs about 100 to 200 million dollars, a carbon-ion centre about twice that. Stalled or laboratory-only capabilities I can think of, by topic. Treatment planning: beam angle choice that is globally optimal and automatic (the problem has many local minima and angles are still chosen by hand); plans whose quality does not depend on the planner; planning for treatments with unusual dose patterns (lattice, spatially fractionated); plans proven robust to positioning and range errors. Proton and particle therapy: a proton machine the size and cost of a standard linear accelerator room; carbon-ion treatment outside a handful of rich centres; ultra-high-dose-rate (FLASH) treatment delivered to moving organs; proton arc therapy; real-time tracking and beam gating of breathing tumours. Dose calculation: accurate (Monte Carlo grade) dose in seconds for adaptive use; model-based brachytherapy dose that is replacing the 1995-era water-only formula. Adaptive and image-guided: a daily replan done on the treatment couch in minutes with no physician at the console, with the plan checked automatically. Brachytherapy: automatic needle or applicator placement and source dwell planning with guaranteed dose coverage.

## Sources
Network note: only web search worked in this session; WebFetch could not resolve any host and curl through the proxy returned 403 for every site except raw.githubusercontent.com. No page was read in full. Everything below rests on search result summaries. Treat the "stopping it" column as second-hand.
- S1 | https://www.nature.com/articles/s41571-022-00697-z (Vozenin, Bourhis, Durante, FLASH perspective) plus https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10932202/ and PMC11599187 (editorial) | read in full: no | authors name mechanism not yet understood, parameters not optimised, technological challenges; possible sparing of tumour must be ruled out; moving targets such as lung add difficulty; effect seen above about 8 gray in a single fraction and at 40 gray per second or more. Largely biology and experiment, with beam-delivery design | new leaves: 1
- S2 | https://arxiv.org/abs/2604.24704 (2026 review of proton therapy economics), https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7874206/ (gantryless proton rooms), PMC8270090 (robust optimisation review) | read in full: no | cost and complexity, not evidence, limit access; delivery speed affects cost per patient more than capital cost; pencil-beam scanning versus breathing mismatch; range uncertainty from converting scan data to proton stopping; robust planning exists but is slow. Design questions | new leaves: 2
- S3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5663325, PMC7441614, PMC8290862 (online adaptive radiotherapy) | read in full: no | median full adaptive session 54 minutes; adaptation of contours, plan and checking 24 minutes in a magnetic-resonance linac; delays from physician and planner availability, over-contouring, contouring errors found late, and patient-specific plan checks; centres book 120-minute slots. Workflow and automation design | new leaves: 1
- S4 | https://arxiv.org/pdf/1809.06308, https://www.mit.edu/~dbertsim/papers/HealthCare/ (beam angle optimisation) and others | read in full: no | beam angle choice is highly non-convex with many local minima; global methods are too slow and give no guarantee; angles chosen by experience; optimal angles are often not intuitive. Design (mathematical) question | new leaves: 1
- S5 | https://www.slideshare.net/slideshow/aapm-report-186/137472094 (AAPM Task Group 186), https://pmc.ncbi.nlm.nih.gov/articles/PMC11616074 | read in full: no | the 1995 water-only formula (TG-43) persists for speed, simplicity and traceability; model-based methods exist but need outcome data and standard tissue assignment; run times from 3 hours to days in one scalp case; clinical difference small on average at many sites. Mixed design and clinical evidence | new leaves: 1
- S6 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9588716, PMC4474737, https://www.osti.gov/biblio/22409794 (GPU proton Monte Carlo) | read in full: no | accurate Monte Carlo too slow for adaptive use (a few seconds needed; one vendor engine median 5.2 seconds is called far from ideal); fast versions simplify physics. Computation design | new leaves: 1
- S7 | https://physicstoday.aip.org/news/carbon-ion-cancer-therapy-shows-promise, https://www.symmetrymagazine.org/breaking/2010/05/28/accelerator-physicists-strive-to-lower-cost-of-cancer-treatment, https://pmc.ncbi.nlm.nih.gov/articles/PMC7612063 | read in full: no | cost (about 2 times a proton facility at 120 to 180 million dollars), the huge rotating gantry (Heidelberg: 670 tons, the only one), cost-effectiveness debate, no United States regulatory approval at the time; about 12 centres in Asia and Europe by 2019. Engineering design | new leaves: 1
- S8 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12132271/, PMC12513806 and others (lattice and spatially fractionated radiotherapy planning) | read in full: no | vertices placed by hand with simple geometric tools; lack of standard protocols and dose checks; automation fragmented. Design | new leaves: 1

## Value leaves
### V: Fully automatic treatment plans that choose beam directions as well as intensities and come out equally good whoever runs them
- topic: MED.radiotherapy.treatment-planning-optimisation
- wants: every radiotherapy clinic; patients who today get plans of uneven quality
- state: works at cost (intensities are automated; angles are mostly chosen by hand; global angle search is too slow)
- worth: about 14 million cancer patients a year need radiotherapy worldwide (rough figure, not verified here); planning time per patient is hours; wider use of unintuitive non-coplanar angles reduces dose to healthy organs; own estimate of tens of millions of staff hours a year
- model: designed (dose is computed by a fixed linear model of beam contributions)
- obstacles: angle choice is non-convex with many local minima and no global solver fast enough (S4, design question); optimal angles are often non-intuitive; trade-offs among organs need a clinician's judgement
- practice: planners pick angles by experience and trial and error; hybrid searches and genetic algorithms in research
- math: an algorithm with an approximation guarantee for beam angle plus intensity choice, perhaps from a convex relaxation or a column-generation bound with proved gap
- mark: in source
- source: S4

### V: Treatment plans for spatially fractionated radiotherapy (lattice or grid dose patterns) whose peak and valley doses are optimised and checked automatically
- topic: MED.radiotherapy.treatment-planning-optimisation
- wants: oncologists treating large bulky tumours; clinics
- state: works at toy scale (hand-placed vertices; fragmentary automation)
- worth: speculative: a way to treat bulky tumours that normal radiotherapy cannot, with fewer side effects; unknown market
- model: designed (a dose pattern defined on the planning model)
- obstacles: vertex placement by hand; no standard protocols or dose check; unproved link between pattern and tumour response (biology and experiment); automation fragmented (S8, design)
- practice: manual lattice layout followed by commercial optimisation, studied at single centres
- math: a joint placement-and-dose optimisation with a proved peak-to-valley ratio guarantee for any tumour shape
- mark: in source
- source: S8

### V: A proton therapy centre as small and cheap as an ordinary linear-accelerator room, with no giant rotating gantry
- topic: MED.radiotherapy.proton-and-particle-therapy
- wants: cancer centres, particularly in middle-income countries; patients
- state: stalled (single-room compact machines exist but are expensive; gantryless and upright systems are at simulation or early clinical stage)
- worth: a proton centre costs on the order of 100 million dollars; there are under 150 centres worldwide against over 10,000 photon machines; a tenfold cost fall opens the treatment to many more patients (approximate, own knowledge; S2 says cost and delivery speed are the limits)
- model: designed (beam optics and plan calculation) with fitted range models
- obstacles: accelerator, beam-transport and shielding scaling; breathing motion versus beam scanning (S2, design); plans made without a gantry need new positioning of the patient and holds (S2); range uncertainty (S2, physics of converting scan data to proton stopping)
- practice: gantries of 100 tons or more; recent simulation studies show gantryless plans similar in coverage and robustness to gantry plans
- math: a plan-design theory that proves coverage and dose bounds under combined range and set-up error when beam directions are restricted (fixed or arc patterns)
- mark: in source
- source: S2

### V: Carbon-ion treatment available in ordinary hospitals, by designing a small and affordable carbon accelerator and beam-bending system
- topic: MED.radiotherapy.proton-and-particle-therapy
- wants: cancer patients with radio-resistant tumours; health systems
- state: stalled (about 12 centres in Asia and Europe by 2019; none large in the United States)
- worth: carbon facilities cost about twice a proton one, at 120 to 180 million dollars in a 2010 article (S7); a cheaper machine would widen access; clinical advantage not settled
- model: designed (accelerator and magnet design)
- obstacles: facility size and cost; the 670-ton Heidelberg gantry is a one-off (S7); superconducting bending magnet development (S7, engineering design); cost-effectiveness debate and regulatory approval (clinical)
- practice: synchrotron facilities in Japan, Germany, China; small superconducting designs in development
- math: none seen
- mark: in source
- source: S7

### V: Ultra-high-dose-rate (FLASH) radiotherapy delivered safely to moving tumours with verified dose
- topic: MED.radiotherapy.proton-and-particle-therapy
- wants: patients and clinics hoping for less normal-tissue damage
- state: works at toy scale (animal studies and first human trials; no routine delivery)
- worth: speculative: if the normal-tissue sparing is real and survives fractionation, it might widen the tolerable dose for many tumours
- model: fitted (the sparing effect has no accepted mechanism or model)
- obstacles: mechanism not understood and not confirmed (S1, biology and experiment); sparing might also protect tumour (S1, experiment); parameters not optimised; beam delivery to moving thoracic targets and dose measurement at 40 gray per second (S1, design)
- practice: dedicated electron or proton research beams; dose measured by special detectors
- math: a delivery plan with proved dose and dose-rate bounds at every voxel for a moving target; may be possible even if the biology is unresolved
- mark: in source
- source: S1

### V: Real-time proton-therapy planning in a few seconds with Monte Carlo accuracy so adaptive replanning is exact
- topic: MED.radiotherapy.dose-calculation
- wants: proton and photon clinics doing adaptive treatment; patients
- state: works at toy scale (GPU versions take seconds but simplify physics; the accurate version takes minutes)
- worth: speculative: closing a quality gap in every plan that uses a fast approximate engine; small per-patient benefit multiplied over hundreds of thousands of proton patients
- model: designed (a transport equation solved numerically); the physics inputs are measured
- obstacles: speed against accuracy (S6, computation design); physics simplifications in fast GPU codes; memory write conflicts on GPU
- practice: pencil-beam codes tuned against Monte Carlo; GPU Monte Carlo with 1 to 5 seconds per 10 million histories
- math: a deterministic or reduced-variance transport solver with proved error bound and run time guarantee, for example a certified discretisation of the Boltzmann transport equation for charged particles
- mark: in source
- source: S6

### V: Brachytherapy dose planning that accounts for tissue differences and applicators, in the time of the old water-only formula
- topic: MED.radiotherapy.brachytherapy
- wants: brachytherapy clinics (cervix, prostate, breast, skin); patients
- state: works at cost (model-based calculation exists but is slow or not routine)
- worth: speculative: modest on average, large in specific cases such as shielded applicators, skin and intraoperative treatments (S5); small markets
- model: designed
- obstacles: calculation time (hours to days in one case, S5); lack of outcome data tied to the new dose, standard tissue assignment (S5, clinical design)
- practice: TG-43 water-only calculation; the new dose reported alongside (S5)
- math: a fast solver with a bound on error relative to full Monte Carlo for any source and tissue map
- mark: in source
- source: S5

### V: A daily on-couch adaptive replan, from contouring to verified plan in under 10 minutes with no physician at the console
- topic: MED.radiotherapy.adaptive-and-image-guided-radiotherapy
- wants: clinics offering image-guided adaptive radiotherapy (MRI-linacs, cone-beam adaptive); patients with moving or shrinking tumours (pancreas, prostate, head and neck)
- state: works at cost (about 24 minutes to 54 minutes per session; 120-minute slots booked)
- worth: wide-scale use is limited by staff time and machine time; speculative: if sessions halve, the same machine treats more patients and margins around tumours shrink, cutting side effects
- model: fitted (auto-contouring learned from data) around a designed plan optimiser
- obstacles: physician involvement at several steps, over-contouring, late detection of contour errors, patient-specific plan checks needing time (S3, design and workflow questions)
- practice: planners and physicians edit the contours and plan on the couch; the patient waits
- math: a verified plan check that proves dose accuracy without a second full calculation, and an automatic contour confidence bound; a guarantee-based safety case to replace patient-specific measurement
- mark: in source
- source: S3

### V: A plan guaranteed safe under positioning and range errors, with no safety margins, produced fast enough for daily use
- topic: MED.radiotherapy.treatment-planning-optimisation
- wants: proton and photon clinics
- state: works at cost (robust optimisation is in clinical systems; it is slow and uses worst-case scenario sets)
- worth: speculative: smaller margins reduce healthy tissue dose; unknown benefit but widespread
- model: designed (error model is assumed) with fitted error sizes
- obstacles: long calculation times (S2, design); real errors can be outside the assumed set (physics and experiment)
- practice: scenario-based worst-case or probabilistic optimisation
- math: certified robust plans through convex reformulation with a provable guarantee over a continuous error set, not sampled scenarios
- mark: in source
- source: S2

## Impressions
The strongest leaves for this project are the optimisation ones: beam angle selection (non-convex with no guarantee), lattice planning, and robust planning, because the plan is a mathematical object that must obey an exact dose model, and what reaches the patient follows from the model. Proton cost, carbon-ion cost and FLASH delivery are mostly engineering or biology, where a mathematical result would help only in the plan or the beam-delivery sequence. FLASH is where the model itself is not known, so I flagged it `model: fitted`. Dose calculation leaves are a speed versus accuracy contest where a certified fast solver would matter but I could not see a specific mathematical gap beyond "error-bounded transport solver". Adaptive radiotherapy is limited by workflow and clinical sign-off; a result that removes the need for patient-specific measurement would help, but regulators set that bar. Where testing already works: dose checks by measurement keep today's plans safe, so guarantees add value mainly through speed.

## Not covered
No page was read in full because every web host except GitHub was blocked; all source lines are from search summaries. Eight searches were run, six aimed at failure or what remains hard; none was a grand-challenge list. Dollar and patient figures from my memory are not verified unless a source is named. Not covered: boron neutron capture therapy (search returned nothing on it), radiopharmaceutical therapy dosimetry, motion management in detail, MRI-linac physics, FLASH beam sources, and quality control by machine learning.
