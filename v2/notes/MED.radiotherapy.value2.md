# MED.radiotherapy: Radiotherapy planning and nuclear imaging (value pass)

## Before reading
Radiotherapy treats about half of all cancer patients; it is delivered by linear accelerators (photons), proton or carbon-ion machines, and radioactive sources placed inside the body (brachytherapy). The work that is designed rather than discovered is the plan: how many beams, from which angles, with what intensities, so that the tumour gets a prescribed dose and the nearby organs get little. The money lies in patient outcomes (side effects, local failures), in clinic staff hours (planning takes hours to days per patient), and in capital cost: a proton centre costs about 100 to 200 million dollars, a carbon-ion centre about twice that. Stalled or laboratory-only capabilities I can think of, by topic. Treatment planning: beam angle choice that is globally optimal and automatic (the problem has many local minima and angles are still chosen by hand); plans whose quality does not depend on the planner; planning for treatments with unusual dose patterns (lattice, spatially fractionated); plans proven robust to positioning and range errors. Proton and particle therapy: a proton machine the size and cost of a standard linear accelerator room; carbon-ion treatment outside a handful of rich centres; ultra-high-dose-rate (FLASH) treatment delivered to moving organs; proton arc therapy; real-time tracking and beam gating of breathing tumours. Dose calculation: accurate (Monte Carlo grade) dose in seconds for adaptive use; model-based brachytherapy dose that is replacing the 1995-era water-only formula. Adaptive and image-guided: a daily replan done on the treatment couch in minutes with no physician at the console, with the plan checked automatically. Brachytherapy: automatic needle or applicator placement and source dwell planning with guaranteed dose coverage.

## Sources
Network note: in the first step only web search worked, so the first draft rested on search summaries. After the network was widened, a second step read five pages (S2, S3, S4, S8 and S9; the part read is stated on each line). Pages that PubMed Central refused to serve in the second step (the FLASH reviews and the Monte Carlo dose review) remain search summaries.
- S1 | https://www.nature.com/articles/s41571-022-00697-z (Vozenin, Bourhis, Durante, FLASH perspective) plus https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10932202/ and PMC11599187 (editorial) | read in full: no | authors name mechanism not yet understood, parameters not optimised, technological challenges; possible sparing of tumour must be ruled out; moving targets such as lung add difficulty; effect seen above about 8 gray in a single fraction and at 40 gray per second or more. Largely biology and experiment, with beam-delivery design | new leaves: 1
- S2 | https://arxiv.org/pdf/2604.24704 (Maradia and Bues, physics-driven innovations toward the democratization of proton therapy) | read in full: mostly (abstract, introduction, sections on cost, motion and delivery time, and the full outlook read; the accelerator and economic sections skimmed); PMC7874206 and PMC8270090 are search summaries only | cost and complexity, not evidence, limit access; delivery speed affects cost per patient more than capital cost; pencil-beam scanning versus breathing mismatch; range uncertainty from converting scan data to proton stopping; robust planning exists but is slow. Design questions. Second step, partly overturning my first draft: the authors say proton therapy reaches fewer than 1 percent of patients who might benefit, because of cost and motion, which they call scaling-law physics problems; a single-room compact system at about 20 to 25 million euros with linear-accelerator-style staffing already exists, and sub-10-second delivery of a whole lung field in one breath-hold has been demonstrated at two sites (PSI Gantry 2 and the Mevion S250-FIT at Stanford); open items are dynamic proton arc therapy (energy switching below 100 milliseconds per layer; a new accelerator type with energy changes in about 10 milliseconds is proposed), FLASH delivery (no agreed dose-rate definition; scanned beams need 100 to 200 nanoamperes at the target) and range verification at 2 to 4 millimetres | new leaves: 2 (plus 3 in second step)
- S3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8290862 (Glide-Hurst et al., adaptive radiation therapy state of the art review from NRG Oncology) | read in full: partly (abstract, introduction, the sections on offline and online replanning, brachytherapy and the full forward-looking and conclusion sections read; the quality assurance and personnel sections skimmed); PMC5663325 and PMC7441614 are search summaries only | median full adaptive session 54 minutes; adaptation of contours, plan and checking 24 minutes in a magnetic-resonance linac; delays from physician and planner availability, over-contouring, contouring errors found late, and patient-specific plan checks; centres book 120-minute slots. Workflow and automation design. Second step: the authors list as unmet needs rapid delineation and replanning (a deep-learning model made abdominal contours in about 5 seconds after about 12 hours of training), deformable image registration and dose accumulation across days, an automatic test of whether adaptation is needed (visual review of daily images was unreliable: it chose 14 of 35 fractions for adaptation where 25 would have benefited), and standard ways to combine external beam and brachytherapy dose ("voxel-by-voxel dose accumulation ... currently works in progress"); central review of contours is not possible for online adaptation | new leaves: 1 (plus 2 in second step)
- S4 | https://arxiv.org/pdf/1809.06308 (Peng, Wu, Zhu, a new quadratic optimisation approach to beam angle optimisation) | read in full: partly (abstract, introduction and problem setup read in full; results skimmed); other beam angle papers are search summaries only | beam angle choice is highly non-convex with many local minima; global methods are too slow and give no guarantee; angles chosen by experience; optimal angles are often not intuitive. Design (mathematical) question. Second step: the authors call beam angle optimisation "inherently an NP-hard combinatorial optimization problem with no efficient solutions yet", say it is therefore "not ubiquitously implemented", that beam number is set empirically and angles by trial and error, that many existing methods are not really optimisation, that the mathematically best angles can be counterintuitive, and that the same angle set (often equally spaced) is used for every patient of a site "at the cost of reduced plan optimality"; they propose a convex reformulation with reweighted l1 norm tested on a digital phantom and two patients, with no global guarantee | new leaves: 1
- S5 | https://www.slideshare.net/slideshow/aapm-report-186/137472094 (AAPM Task Group 186), https://pmc.ncbi.nlm.nih.gov/articles/PMC11616074 | read in full: no | the 1995 water-only formula (TG-43) persists for speed, simplicity and traceability; model-based methods exist but need outcome data and standard tissue assignment; run times from 3 hours to days in one scalp case; clinical difference small on average at many sites. Mixed design and clinical evidence | new leaves: 1
- S6 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9588716, PMC4474737, https://www.osti.gov/biblio/22409794 (GPU proton Monte Carlo) | read in full: no | accurate Monte Carlo too slow for adaptive use (a few seconds needed; one vendor engine median 5.2 seconds is called far from ideal); fast versions simplify physics. Computation design | new leaves: 1
- S7 | https://physicstoday.aip.org/news/carbon-ion-cancer-therapy-shows-promise, https://www.symmetrymagazine.org/breaking/2010/05/28/accelerator-physicists-strive-to-lower-cost-of-cancer-treatment, https://pmc.ncbi.nlm.nih.gov/articles/PMC7612063 | read in full: no | cost (about 2 times a proton facility at 120 to 180 million dollars), the huge rotating gantry (Heidelberg: 670 tons, the only one), cost-effectiveness debate, no United States regulatory approval at the time; about 12 centres in Asia and Europe by 2019. Engineering design | new leaves: 1
- S8 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12132271/ (Tong et al., arXiv 2505.08679, joint lattice position and dose optimisation) via the Europe PMC text | read in full: partly (abstract and introduction read in full; methods and results skimmed); PMC12513806 is a search summary only | vertices placed by hand with simple geometric tools; lack of standard protocols and dose checks; automation fragmented. Design. Second step, partly overturning the first draft: the authors say that until their work "there is still no optimization method available for solving the positions of fully flexible placed vertices", and that the difficulty is the constraints on relative positions between vertices; their method (alternating direction method of multipliers with iterative convex relaxation) beats hand-placed regular lattices on 100 plans each for abdomen and lung, with the peak-to-valley dose ratio 96 percent better than the worst hand placement and 14 percent better than the best; thousands of patients have been treated with spatially fractionated techniques | new leaves: 1
- S9 | https://arxiv.org/pdf/2506.09805 (Wang, Feng, Yang, reinforcement learning for HDR prostate brachytherapy planning) | read in full: partly (abstract, introduction and limitations read; methods skimmed) | needle placement relies on physician experience and intuition with no automated guidance; a poor needle layout is found only at planning time, when extra needles can be added only if the patient is still under anaesthesia, so some centres use more needles than needed; the feasibility study used 11 patients from one centre, 1 for training, and gave plans with equal coverage and fewer needles (2 fewer on average); authors name the small single-centre cohort as the limitation. Design plus data | new leaves: 1

## Value leaves
### V: Fully automatic treatment plans that choose beam directions as well as intensities and come out equally good whoever runs them
- topic: MED.radiotherapy.treatment-planning-optimisation
- wants: every radiotherapy clinic; patients who today get plans of uneven quality
- state: works at cost (intensities are automated; angles are mostly chosen by hand; global angle search is too slow)
- worth: about 14 million cancer patients a year need radiotherapy worldwide (rough figure, not verified here); planning time per patient is hours; wider use of unintuitive non-coplanar angles reduces dose to healthy organs; own estimate of tens of millions of staff hours a year
- model: designed (dose is computed by a fixed linear model of beam contributions)
- obstacles: angle choice is an NP-hard combinatorial problem with no efficient solution yet (S4, read in the second step; design question); global search methods are clinically too slow and give no guarantee; optimal angles are often non-intuitive; one equally spaced angle set is often reused for all patients of a site at a cost in quality (S4); a convex reformulation exists but is a heuristic tested on a phantom and two patients; trade-offs among organs need a clinician's judgement
- practice: planners pick angles by experience and trial and error; hybrid searches and genetic algorithms in research
- math: an algorithm with an approximation guarantee for beam angle plus intensity choice, perhaps from a convex relaxation or a column-generation bound with proved gap
- mark: in source
- source: S4

### V: Treatment plans for spatially fractionated radiotherapy (lattice or grid dose patterns) whose peak and valley doses are optimised and checked automatically
- topic: MED.radiotherapy.treatment-planning-optimisation
- wants: oncologists treating large bulky tumours; clinics
- state: works at toy scale (hand-placed vertices in clinical use for thousands of patients; a first method for fully flexible joint placement and dose optimisation appeared in a 2025 preprint, S8)
- worth: speculative: a way to treat bulky tumours that normal radiotherapy cannot, with fewer side effects; unknown market
- model: designed (a dose pattern defined on the planning model)
- obstacles: second step: the vertex-placement optimisation problem has now been given a method (S8: alternating direction method of multipliers with iterative convex relaxation, which has no global guarantee; large improvement over hand-placed regular lattices in simulation), so the placement obstacle is partly overturned; remaining are standard protocols and dose checks, the unproved link between pattern and tumour response (biology and experiment), and clinical testing of the new method
- practice: manual lattice layout followed by commercial optimisation, studied at single centres
- math: a joint placement-and-dose optimisation with a proved peak-to-valley ratio guarantee for any tumour shape
- mark: in source
- source: S8

### V: A proton therapy centre as small and cheap as an ordinary linear-accelerator room, with no giant rotating gantry
- topic: MED.radiotherapy.proton-and-particle-therapy
- wants: cancer centres, particularly in middle-income countries; patients
- state: works at cost (second step: S2 says a single-room system at about 20 to 25 million euros with linear-accelerator-style staffing exists, but fewer than 1 percent of patients who might benefit are reached and over 120 centres exist, virtually none in sub-Saharan Africa)
- worth: first draft said a centre costs on the order of 100 million dollars; S2 corrects this for compact single-room systems (20 to 25 million euros); over 120 centres worldwide against over 10,000 photon machines; S2 says delivery speed (about 10 seconds per field, already shown) has more leverage on cost per patient than capital cost, so the value now lies in a further cost and staffing fall and in access in poor countries
- model: designed (beam optics and plan calculation) with fitted range models
- obstacles: S2 (read) frames both as scaling-law physics: magnetic rigidity of 230 megaelectronvolt protons (about 2.24 tesla-metres) sets gantry size (5 to 10 metres, 100 to 200 tonnes); about 0.2 percent of the extracted beam reaches the target in cyclotron systems, driving shielding; breathing versus sequential beam scanning (interplay effect), which rescanning, gating and breath-hold work around, and which delivery in under 10 seconds suppresses (demonstrated at two sites); range uncertainty (S2, physics of converting scan data to proton stopping)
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
- obstacles: mechanism not understood and not confirmed (S1, biology and experiment; S2 gives transient oxygen depletion as the leading hypothesis); sparing might also protect tumour (S1, experiment); parameters not optimised; S2 (read) adds that there is no consensus definition of dose rate (instantaneous, per-spot and field-averaged rates differ by orders of magnitude for scanned beams, so the 40 gray per second threshold applies to an undefined quantity) and scanned delivery needs 100 to 200 nanoamperes at the target, about 100 times routine; first human trial done (FAST-01)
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
- obstacles: calculation time (hours to days in one case, S5); lack of outcome data tied to the new dose, standard tissue assignment (S5, clinical design); S3 adds that combining external-beam and brachytherapy dose is still done by worksheet conversion to equivalent 2-gray doses and voxel-by-voxel accumulation is "works in progress"
- practice: TG-43 water-only calculation; the new dose reported alongside (S5)
- math: a fast solver with a bound on error relative to full Monte Carlo for any source and tissue map
- mark: in source
- source: S5

### V: A daily on-couch adaptive replan, from contouring to verified plan in under 10 minutes with no physician at the console
- topic: MED.radiotherapy.adaptive-and-image-guided-radiotherapy
- wants: clinics offering image-guided adaptive radiotherapy (MRI-linacs, cone-beam adaptive); patients with moving or shrinking tumours (pancreas, prostate, head and neck)
- state: works at cost (about 24 to 54 minutes per session in the search summaries; S2 reports proton online adaptation in under 60 seconds with artificial-intelligence dose approximation)
- worth: wide-scale use is limited by staff time and machine time; speculative: if sessions halve, the same machine treats more patients and margins around tumours shrink, cutting side effects
- model: fitted (auto-contouring learned from data) around a designed plan optimiser
- obstacles: physician involvement at several steps, over-contouring, late detection of contour errors, patient-specific plan checks needing time (search summaries); second step (S3, read in part): rapid delineation and replanning are named unmet needs, central review of contours is not possible online, and visual review of daily images missed benefit in 11 of 25 fractions that would have gained (design and workflow questions)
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

### V: Automatic needle layout and source dwell planning for interstitial brachytherapy, so the implant is planned before the needles go in
- topic: MED.radiotherapy.brachytherapy
- wants: brachytherapy clinics (prostate, cervix, breast); patients under anaesthesia during the implant
- state: works at toy scale (a 2025 feasibility study with 11 patients from one centre, S9)
- worth: speculative: fewer needles (2 fewer on average in S9), shorter operating-room time, less repeated imaging; unknown market
- model: designed (dose from source positions by a fixed model)
- obstacles: needle placement relies on physician experience and intuition with no automated guidance, and a poor layout is found only after implant (S9, design); small data (S9, one centre, 10 test patients); no commercial planner offers non-coplanar needles with automatic plans (search summary, possibly outdated)
- practice: physician experience; extra needles to be safe; inverse planning of dwell times only after implantation
- math: integer-programming or approximation guarantees for needle plus dwell planning with proved coverage bounds
- mark: in source
- source: S9

### V: Accurate accumulation of dose over a whole course of treatment, including deformation of organs and combined external beam and brachytherapy dose
- topic: MED.radiotherapy.adaptive-and-image-guided-radiotherapy
- wants: adaptive radiotherapy clinics; clinical trials of adaptive treatment
- state: works at toy scale (deformable image registration exists; voxel-by-voxel accumulation named as "works in progress" in S3)
- worth: speculative: adaptive treatment cannot be judged or trial-tested if the delivered dose is not known; each course delivers 4 to 40 fractions
- model: fitted (image registration chooses a deformation from images)
- obstacles: registration accuracy and quality assurance (S3, design); mapping dose across deformed anatomy (S3); brachytherapy combination by worksheet only (S3)
- practice: rigid or deformable accumulation checked by eye; equivalent 2-gray worksheets for gynaecological brachytherapy
- math: a registration method with a proved bound on dose error under a deformation class, or an error bar on accumulated dose
- mark: in source
- source: S3

### V: Isotoxic adaptive treatment, in which the dose given each day is set to keep the risk of side effects constant as the anatomy changes
- topic: MED.radiotherapy.adaptive-and-image-guided-radiotherapy
- wants: oncologists treating tumours near organs that move (pancreas, prostate, lung)
- state: works at toy scale (concept described for decades; online adaptive tools make daily changes possible, S3)
- worth: speculative: dose could be escalated when organ anatomy is favourable and reduced when not; no figure
- model: fitted (side-effect risk models are fitted to outcomes)
- obstacles: existing dose limits were set on static anatomy and may not reflect true organ tolerance (S3, clinical); a maximum useful dose must be fixed in advance (S3); rapid evaluation tools needed (S3)
- practice: constant prescription dose with replanning only to keep limits
- math: a risk-constrained dose optimisation with a proved safe schedule over a course under uncertain anatomy (stochastic or robust control)
- mark: in source
- source: S3

### V: Dynamic proton arc therapy, with the beam on while the gantry rotates, using fast energy switching
- topic: MED.radiotherapy.proton-and-particle-therapy
- wants: proton centres; patients with head and neck or thoracic tumours
- state: works at toy scale (step-and-shoot arcs in clinical use with parotid dose reductions of 47 to 74 percent; continuous dynamic arc still under development, S2)
- worth: speculative: lower healthy-tissue dose and a natural platform for FLASH (S2)
- model: designed (delivery sequence computed by planning software)
- obstacles: energy switching must be below 100 milliseconds per layer (S2, design and hardware); a new accelerator type with energy changes of about 10 milliseconds is proposed (S2); planning of arcs is a large combinatorial problem
- practice: discrete angle arcs
- math: a planning method for choosing energy layers per angle with a proved plan-quality bound under a switching-time budget
- mark: in source
- source: S2

### V: An agreed, measurable definition of dose rate for scanned FLASH beams, so that results from different centres can be compared and a delivery plan can be certified
- topic: MED.radiotherapy.proton-and-particle-therapy
- wants: FLASH researchers, regulators, treatment-planning vendors
- state: stalled (S2: no consensus; instantaneous, spot and field-averaged rates differ by orders of magnitude)
- worth: speculative: without it no plan can be checked against a threshold; small by itself, but a gate to the FLASH capability above
- model: fitted (biological threshold of about 40 gray per second is empirical)
- obstacles: biological effect not yet tied to any one definition (biology and experiment); scanned delivery physics (design)
- practice: each study reports its own definition
- math: a per-voxel dose-rate functional defined from the spot delivery sequence, with a proof of which quantity predicts a fitted sparing model
- mark: in source
- source: S2

## Impressions
Second-step changes: the compact proton centre leaf was corrected (a 20 to 25 million euro single-room system and sub-10-second delivery already exist; my first figure of 100 million dollars was for older systems); the lattice leaf was partly overturned by a 2025 method for joint vertex placement and dose; the beam angle problem is confirmed as NP-hard with no efficient solution. The strongest leaves for this project are the optimisation ones: beam angle selection (non-convex with no guarantee), lattice planning, and robust planning, because the plan is a mathematical object that must obey an exact dose model, and what reaches the patient follows from the model. Proton cost, carbon-ion cost and FLASH delivery are mostly engineering or biology, where a mathematical result would help only in the plan or the beam-delivery sequence. FLASH is where the model itself is not known, so I flagged it `model: fitted`. Dose calculation leaves are a speed versus accuracy contest where a certified fast solver would matter but I could not see a specific mathematical gap beyond "error-bounded transport solver". Adaptive radiotherapy is limited by workflow and clinical sign-off; a result that removes the need for patient-specific measurement would help, but regulators set that bar. Where testing already works: dose checks by measurement keep today's plans safe, so guarantees add value mainly through speed.

## Not covered
In the second step five pages were read at least in part (S2, S3, S4, S8, S9; none in full, the sections read are named on each line). S1 (FLASH reviews), S5 (brachytherapy dose calculation), S6 (Monte Carlo dose) and S7 (carbon ions) are still search summaries only; PubMed Central refused to serve some pages in the second step. Eight searches were run in the first step and two more in the second, six of the first eight aimed at failure or what remains hard; none was a grand-challenge list. Dollar and patient figures from my memory are not verified unless a source is named. Not covered: boron neutron capture therapy (search returned nothing on it), radiopharmaceutical therapy dosimetry, motion management in detail, MRI-linac physics, FLASH beam sources, and quality control by machine learning.
