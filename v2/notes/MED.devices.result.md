# MED.devices: Surgery and medical devices (result pass)

## Before reading
Medical devices are designed systems that sit in a feedback loop with a living body, so the result types are those of control and verification. (1) Performance limits for the loop: what no controller can do given that insulin or anaesthetic infusion cannot be negative, drugs cannot be withdrawn, and effects are delayed; these are limits for positive systems. (2) Safety guarantees: a controller together with a model class of patients and a bound on disturbances (meals, surgical stimulation), proved to keep glucose or depth of anaesthesia within a safe range, or a model checker proving that an implanted defibrillator never delays, misses or wrongly gives therapy against a model of the heart. (3) Decidability and abstraction results for hybrid systems (timed automata decidable, general hybrid systems not, o-minimal systems with finite bisimulations). (4) Estimation and identifiability: which quantities a sensor signal can determine (for example blood pressure from pulse transit time up to a person-specific parameter), and recalibration-free alignment of decoders across days. (5) Teleoperation stability (passivity, wave variables, energy tanks) and hybrid zero dynamics for walking gaits that prostheses copy. (6) Statistical limits on certification by testing. From memory before searching: Anderson and Spong's passivity for delayed teleoperation, Lawrence's stability versus transparency trade-off, Westervelt and Grizzle's hybrid zero dynamics, Shafer and Gregg's algorithm for target-controlled infusion, decidability of timed automata (Alur and Dill) against undecidability of hybrid reachability (Henzinger and others), Kalman realisation theory, conservative Bayesian arguments for reliability claims. The searches added a 2017 theorem on the unavoidable glucose peak, a 2026 closed-form controller with a safety guarantee for a three-state glucose model, and a theory paper that puts the heart and an implantable defibrillator in the class of hybrid systems with finite bisimulations.

## Sources
- S1 | https://arxiv.org/html/1512.08083 | read in full: no (abstract, introduction, statement of contributions, the composition theorem statement, conclusion read; heart, sensing and detection models, proofs not read in detail) | Abbas, Jang, Jiang, Mangharam 2015: heart plus implantable defibrillator as a STORMED hybrid system with finite bisimulation | new leaves: 4
- S2 | https://arxiv.org/pdf/1910.03768 | read in full: no (the diabetes sections on challenges to automatic control and on safety considerations, the anaesthesia section on challenges, and nearby text read; about 40 pages, the rest including ventilation and the final discussion only skimmed) | Review of physiological closed-loop control (insulin, anaesthesia and others) | new leaves: 5
- S3 | https://arxiv.org/pdf/2605.10490 | read in full: no (abstract, introduction, Remark 4.1, discussion and conclusion read; the control derivation and proof of the theorem not read) | Singh, Das, Basu, Jagtap 2026: "Glycemic Safety Tube" controller with a safety guarantee for the three-state Bergman model | new leaves: 3
- S4 | https://arxiv.org/html/1603.05315.pdf | read in full: no (abstract and introduction read; models and results not read) | Yip and others 2016: emulation of the cardiac conduction system for closed-loop pacemaker testing | new leaves: 1
- S5 | https://arxiv.org/pdf/1703.03134 | read in full: no (abstract, introduction and the statement of Theorems 7 and 20 read; proofs not read) | Townsend, Seron, Goodwin 2017: optimal responses to pulse inputs in the Bergman minimal model; unavoidable glucose peak | new leaves: 2
- S6 | search summaries only (arxiv 2606.14866, 2609.27441, 2610.36541, 2205.09829) | read in full: no (search summary) | alignment of neural population activity across days for recalibration-free brain decoders | new leaves: 2
- S7 | search summaries only (arxiv 2108.07658, 2001.10779, 2503.21288, 2008.06683, 2211.17033) | read in full: no (search summary) | passivity, time-domain passivity and energy tanks for delayed haptic teleoperation | new leaves: 1

What a page overturned: I believed formal safety proofs for insulin controllers did not exist; S3 gives one for a three-state model under bounded meals and bounded parameters (but not for the subcutaneous delay, and with the extension to a 13-state model left open, Remark 4.1). I also believed the heart-defibrillator loop could not be handled by automata; S1 puts it in a class with finite bisimulation, though it says the bisimulation may not be computable and the results are theoretical.

## Result leaves
### R: Positive-systems limit for insulin-only glucose control (Bergman minimal model): because insulin delivery cannot be negative, keeping plasma glucose above a stated lower bound after a carbohydrate input forces an unavoidable peak in glucose; the size and timing of the bolus that minimises this peak while just touching the lower bound is given, with necessary and sufficient conditions for the peak to be minimal.
- topic: MED.devices.insulin-delivery-and-closed-loop-control
- status: proven
- detail: Townsend, Seron, Goodwin 2017 (Theorems 7 and 20 of S5, proofs not read) building on a performance limitation theorem in Goodwin and others 2015. Holds for the model; whether real patients are within the model is outside the theorem. A benchmark for any insulin-only controller.
- type: fundamental performance limit for a constrained system
- used: used as a benchmark idea in research; not in products
- mark: in source
- source: S5

### R: A closed-form, model-free controller (Glycemic Safety Tube Control) keeps glucose inside a prescribed safe range, and respects pump limits, for the three-state Bergman glucose-insulin model when patient parameters are unknown but bounded and meals are unknown but bounded; the guarantee holds when stated feasibility conditions linking controller parameters, disturbance bound and input limits are satisfied.
- topic: MED.devices.insulin-delivery-and-closed-loop-control
- status: partial
- detail: S3 (Singh and others 2026): theorem for the three-state model; the extension to the full 13-state simulator model is open (Remark 4.1), subcutaneous insulin delivery lag and sensor delay are not in the model and are listed as next steps; the simulator results (time in range 93 percent with unannounced meals, no severe lows in six simulated patients) are empirical. I did not check the theorem or whether the feasibility conditions hold for meal sizes seen in practice.
- type: safety guarantee by design under bounded disturbance
- used: not used outside the field
- mark: in source
- source: S3

### R: Open: a controller for subcutaneous insulin delivery with a proved worst-case safety guarantee (no glucose below a stated threshold, and none above a stated level for long) for a class of patients and meals, that includes insulin absorption lag (peak action near 70 minutes), glucose sensor lag and unannounced meals. Today the strong guarantees are for reduced models; model predictive controllers rely on insulin-on-board limits and zone targets, with safety shown by simulation.
- topic: MED.devices.insulin-delivery-and-closed-loop-control
- status: open
- detail: S2 safety section (zone MPC, insulin-on-board and plasma-insulin-concentration constraints, predictive shut-off) states only simulated or trial evidence; S3 states what is left; the search summary on zone MPC found no formal safety proof. Missing: a theorem including delay and the 13-state model, and a bound on how conservative the guarantee must be (compare the unavoidable peak above).
- type: open problem (safety guarantee with delay)
- used: not used outside the field
- mark: in source
- source: S2

### R: Quickest change detection: for a stream of observations whose distribution changes at an unknown time, the cumulative-sum (CUSUM) test minimises the worst-case expected detection delay among all tests with a given false-alarm rate (Lorden 1971, Moustakides 1986).
- topic: MED.devices.insulin-delivery-and-closed-loop-control
- status: proven
- detail: From memory. Applying it to detecting unannounced meals or exercise from glucose, so that a controller reacts with the smallest guaranteed delay for a given false-alarm rate, is my own connection; the model of how a meal changes the glucose signal would need to be specified. S2 says few controllers give tight control with unannounced meals.
- type: optimality theorem for a detection rule
- used: widely in process monitoring; not used with proved delay in artificial pancreas
- mark: own
- source: prior

### R: Target-controlled infusion: for a linear compartment model of a drug with an effect site, an algorithm (bolus then a computed decreasing infusion) reaches a chosen effect-site concentration as fast as possible without overshoot and then holds it, using non-negative infusion only.
- topic: MED.devices.anaesthesia-and-critical-care-control
- status: proven
- detail: Shafer and Gregg 1992 (from memory, not verified here); with population pharmacokinetic models (Marsh, Schnider) in clinical infusion pumps. Missing: a guarantee that survives patient parameter error (inter-patient variability) with a proved bound on overshoot, for closed-loop use with sensor feedback.
- type: optimal algorithm for a linear positive system
- used: used in clinical target-controlled infusion pumps
- mark: own
- source: prior

### R: In closed-loop anaesthesia on a depth-of-anaesthesia index (such as the bispectral index), the index can reach its target without the patient reaching the intended depth when neuromuscular blocking drugs are given (muscle activity contaminates the index), so the controlled output is not an injective function of the true depth. Controller constraints include a non-negative infusion that cannot be withdrawn, a maximum effective dose, a limit on infusion rate, and inter- and intra-patient variability.
- topic: MED.devices.anaesthesia-and-critical-care-control
- status: open
- detail: S2 anaesthesia section (stated as potentially a fundamental barrier to accurate closed-loop control; the underlying study is cited there, not read). Missing: a sensor-aware controller with a proved guarantee that the true depth is not below a threshold under a bounded-bias model of the index, or a fusion of sensors making depth observable.
- type: observability gap and open design problem
- used: not used outside the field
- mark: in source
- source: S2

### R: Open: a robust or adaptive controller for anaesthesia infusion (sedation, pain relief and muscle relaxation together) with a certified guarantee over a stated range of patient parameters and surgical stimulation profiles; typical simulations use induction times of 4 to 8 minutes while clinical practice is about 15 minutes, which indicates that the tuned controllers have not been tested against the same constraints.
- topic: MED.devices.anaesthesia-and-critical-care-control
- status: open
- detail: S2 (challenges paragraph and the surgical stimulation profile, Fig. 13 of the review). Missing: a controller with a stability and safe-range theorem for the three-drug coupled model and a bound of stimulation.
- type: open problem (certified multi-input control)
- used: not used outside the field
- mark: in source
- source: S2

### R: The loop of a heart and an implantable cardioverter defibrillator can be modelled as a hybrid system in the class of STORMED systems (o-minimal hybrid systems with bounded-time sampling and minimum dwell), which admit finite bisimulations; parallel composition of STORMED systems is again STORMED under stated conditions; and over-approximate reach sets of the kind computed by the reachability tool SpaceEx preserve a finite simulation (no longer a bisimulation). Hence properties such as delayed therapy, missed therapy and inappropriate therapy are in principle decidable by model checking.
- topic: MED.devices.implantable-devices-and-pacemakers
- status: partial
- detail: Abbas, Jang, Jiang, Mangharam 2015 (S1). The authors state that in general the bisimulation may not be computable, and the results are theoretical and motivate concrete model-checking procedures. Missing: a computed finite abstraction for a realistic ICD, with coverage of the variability of patients' hearts.
- type: decidability and finite abstraction result for a hybrid system
- used: not used outside the field
- mark: in source
- source: S1

### R: Reachability and verification classes for hybrid systems: reachability is decidable for timed automata (Alur and Dill 1994), for initialised rectangular hybrid automata and for o-minimal hybrid systems with finite bisimulations (Lafferriere, Pappas, Sastry 2000), and undecidable for general linear hybrid automata (Henzinger, Kopke, Puri, Varaiya 1998), so an implantable-device model proved safe must be chosen inside a decidable class or verified approximately.
- topic: MED.devices.implantable-devices-and-pacemakers
- status: proven
- detail: From memory; S1 cites the o-minimal theory and the finite bisimulation theorem. The earlier pacemaker work cited in S1 uses timed automata models of the heart and pacemaker to verify temporal logic properties, and notes that the models of a defibrillator that process the shape of the electrical signal are outside timed automata and need hybrid automata. Missing: a decidable class that contains heart models at the fidelity needed for morphology-based arrhythmia discrimination.
- type: decidability classification
- used: used in model-based design research for pacemakers
- mark: own
- source: S1

### R: Open: a heart model usable for closed-loop testing of a physical pacemaker that is real-time computable and produces continuous electrical signals, and that is proved to conform (over-approximate its behaviour) to a high-fidelity model, so that a property verified or tested on it carries over. High-fidelity models are too slow for real-time emulation and models made for logic testing are too abstract to test a physical device.
- topic: MED.devices.implantable-devices-and-pacemakers
- status: open
- detail: S4 states the gap; S1 states that whole-heart partial differential equation models are not practical for formal verification. Missing: a conformance relation between a fast model and a high-fidelity one with a quantified error, and a bisimulation or simulation proof.
- type: open problem (conformance between models of different fidelity)
- used: not used outside the field
- mark: in source
- source: S4

### R: Certification by testing alone cannot establish very small failure rates: after n failure-free independent demands the 95 percent upper bound on the failure probability is about 3 over n (the rule of three), so that a rate of one in a billion needs about three billion tests; conservative Bayesian arguments combine a small number of tests with proved prior claims (for example that the probability of perfection is high) to give valid but weaker claims.
- topic: MED.devices.medical-device-software-and-certificatio
- status: proven
- detail: Littlewood and Strigini 1993, and conservative Bayesian inference (Strigini, Zhao, Bishop) from memory. Not specific to medical devices. Missing: a calculus that ties a standard's required process evidence to a stated failure probability (listed as a capability elsewhere in the project, V-077).
- type: impossibility result for certification by testing, plus conservative bounds
- used: used in aviation and nuclear safety cases; medical device regulators use risk classes with less formal quantification
- mark: own
- source: prior

### R: Chain from a verified model to verified code for pacemaker software: a timed model of the pacemaker is checked against safety properties with the heart model in the loop, then refined to an implementation with generated code, with the properties preserved by the refinement; proved or checked in a series of case studies (the pacemaker challenge) but not for a full product.
- topic: MED.devices.medical-device-software-and-certificatio
- status: partial
- detail: Seen only as a mention in a search result (a Dagstuhl seminar report on a model-based design framework with a heart model used across verification, simulation and testing); not read. Missing: a machine-checked proof that the compiled binary preserves the properties for a certified product.
- type: model-to-code verification chain
- used: used in research and in a few academic prototypes
- mark: in source
- source: S4

### R: Brain-implant decoders drift because of micromotion, firing rate and spike amplitude changes and tissue encapsulation; alignment methods map the new day's neural population activity onto the first day's low-dimensional latent dynamics (without behavioural labels) and keep the old decoder valid for days to a few weeks; a small Grassmann distance between the two subspaces is a check that the old mapping still applies.
- topic: MED.devices.wearables-and-physiological-monitoring
- status: partial
- detail: Search summaries only (S6): reported gains such as R-squared from 0.64 to 0.86 on day 95 in an earlier method, and about 8 days of stable performance in a self-supervised method; a 2026 review says stable low-dimensional dynamics are necessary but not sufficient to identify the true manifold. Missing: conditions under which the alignment is unique and correct, and a bound on decoding error in terms of the subspace distance, over months.
- type: alignment method with empirical performance
- used: used in research implants
- mark: in source
- source: S6

### R: A linear state-space model of a neural population is identifiable only up to an invertible change of basis (Kalman and Ho realisation theory); alignment of latent dynamics across days therefore only needs to recover one matrix, and the correct matrix is unique when the dynamics matrix has distinct eigenvalues and the observation map is fixed in structure.
- topic: MED.devices.wearables-and-physiological-monitoring
- status: proven
- detail: From memory (realisation theory, textbook). The step from linear latent models to the nonlinear manifolds of real recordings is not proved; the alignment literature in S6 works with nonlinear models. Missing: identifiability theorems for the nonlinear case under realistic noise.
- type: identifiability result
- used: not used outside the field in this form
- mark: own
- source: prior

### R: Cuffless blood pressure from pulse transit time: the Moens-Korteweg and Bramwell-Hill relations give pulse wave speed as a function of arterial stiffness and pressure, so pulse arrival time depends on pressure and on a person-specific, time-varying stiffness that cannot be separated from one signal without calibration; this is why readings drift from the initial calibration.
- topic: MED.devices.wearables-and-physiological-monitoring
- status: open
- detail: From memory of the physics; the drift and machine-learning issues come from the capability list (V-320), not from a page read here. Missing: a second measurement that makes pressure identifiable (for example, an independent stiffness proxy) with a proved error bound over weeks, or a proof that none exists.
- type: identifiability gap
- used: calibration-based devices exist; no proved bound
- mark: own
- source: prior

### R: Stable walking gaits of bipedal robots with impacts can be designed with proved stability through hybrid zero dynamics: a low-dimensional invariant surface of the controlled continuous dynamics, with a Poincare return map whose eigenvalues certify orbital stability, and the same machinery drives powered prosthetic legs with a phase variable (an angle that increases monotonically through the gait cycle) instead of a switched classifier of locomotion mode.
- topic: MED.devices.prosthetics-and-orthotics
- status: proven
- detail: Westervelt, Grizzle, Koditschek 2003 and Ames and others on prostheses (from memory, not verified here). For prostheses the proof assumes the wearer's motion follows the phase variable; missing: a stability bound that includes the human as a disturbance with unknown intent and mode transitions (stairs, ramps), which is the stop named for intent inference (V-261).
- type: stability certificate for a hybrid walking controller
- used: used in research prostheses and exoskeletons; not in commercial legs
- mark: own
- source: prior

### R: Delayed bilateral teleoperation: a master-slave system with constant delay stays stable for any delay when the communication channel is made passive (scattering transformation or wave variables), at the cost of transparency; stability and transparency cannot both be perfect (Lawrence 1993); for variable delay and packet loss energy tanks and time-domain passivity keep the link passive, with weaker transparency.
- topic: MED.devices.surgical-robotics-and-planning
- status: proven
- detail: Anderson and Spong 1989, Niemeyer and Slotine 1991, Lawrence 1993 (from memory); the energy tank and time-domain passivity items are from search summaries (S7). Missing: passive teleoperation for surgical tasks with remote centre of motion and spatial constraints under delay, with a transparency bound; a 2024 paper on this was referenced but I did not find it.
- type: stability design theorem with a trade-off
- used: used in telesurgery research systems
- mark: in source
- source: S7

### R: Open: a guarantee for automated suturing or cutting of soft tissue: a planner and controller with a proved bound on tracking error and on tissue damage under deformation, given a tissue model with stated uncertainty and sensing noise; reviews say soft tissue is hard to model and sense in real time and standards are unresolved.
- topic: MED.devices.surgical-robotics-and-planning
- status: open
- detail: From the capability list (V-314); no page read here. Missing: a model class for tissue with an error bound, a state estimator with guaranteed error (value V-123) and a planner using it.
- type: open problem (guaranteed tracking on a deformable object)
- used: not used outside the field
- mark: own
- source: prior

### R: Free material optimisation: the design of a structure of minimum compliance (maximum stiffness) over all admissible material tensors with a bound on total material is a convex problem (a semidefinite program), so its global optimum is found; this gives a certified lower bound on the compliance of any implant design in the same design space, but real implants require bone remodelling, whose equilibrium stability is not proved.
- topic: MED.devices.surgical-robotics-and-planning
- status: partial
- detail: Ben-Tal, Kocvara, Nemirovski, Zowe 1999 and related (from memory). Missing: a proof or counter-example of stability of the equilibrium of bone adaptation models (remodelling to a given strain-energy target) coupled to an implant, and a stress-shielding bound; criteria for loosening are not agreed (V-268, V-322).
- type: convex certificate of optimality for a design problem
- used: used in structural design; research use for implants
- mark: own
- source: prior

### R: Open: a stable recalibration-free myoelectric hand controller. Surface muscle signals drift with sweat, fatigue, limb position and electrode shift; importance weighting corrects for a shift in the distribution of the inputs if the density ratio is known, but the shift here changes the relation between signal and intent as well.
- topic: MED.devices.prosthetics-and-orthotics
- status: open
- detail: From the capability list (V-316); the statement about importance weighting is textbook (from memory). Missing: a decoder with a bound on error under a stated class of electrode shifts, for instance from the geometry of a muscle-electrode model.
- type: open problem (decoder robust to a stated class of signal changes)
- used: not used outside the field
- mark: own
- source: prior

## Link hints
- Unavoidable glucose peak with V-258 and V-312: the limit says what an artificial pancreas without meal announcement can at best achieve with insulin only.
- Glycemic safety tube with V-312: a starting guarantee for bounded meals that needs the insulin delay added.
- Quickest change detection with V-258: a meal detector with provable delay for a given false alarm rate.
- STORMED finite bisimulation with V-318: pacemakers and defibrillators proved safe against the heart need a computed abstraction.
- Conformance between heart models of different fidelity with V-318: carries a verified result from a fast model to a realistic one.
- Rule of three and conservative Bayesian claims with V-077: a calculus linking test evidence to a failure probability.
- Target-controlled infusion with V-264 and V-313: an exact optimal rule to extend with a robustness guarantee over patient parameters.
- Index observability gap with V-313: control cannot be fooled by its sensor only if depth is observable.
- Latent-dynamics alignment identifiability with V-263: recalibration-free decoding needs the conditions for a unique alignment.
- Hybrid zero dynamics with V-261: a stability certificate for a prosthetic leg that includes the wearer's intent.
- Passive teleoperation with V-314: stable remote soft-tissue work under delay.
- Free material optimisation with V-268 and V-322: certified stiffness bound for a patient-specific implant.
- Certified state estimator bounds (value V-123) with V-314: surgical tracking needs guaranteed error.
- Identifiability gap for pulse transit time with V-320: states exactly what cannot be known without calibration.

## Impressions
The most transferable are the positive-systems limit (it applies to any drug or actuator that cannot be withdrawn: anaesthesia, insulin, chemotherapy, ventilation) and the decidable-class view of hybrid systems (a design rule: build the device model inside a class with finite bisimulation). Both are short statements that a prover can check. The safety-tube result is the first formal safety statement I found for insulin control and is the natural place to ask for a stronger theorem including delay. Many sources here are engineering papers with simulation evidence; theorems are scarce and the best ones are model-level (three states).

## Not covered
Defibrillation waveform design, battery and wireless power for implants, dialysis (bubble detection), ventilator weaning logic beyond a mention, software for infusion pump interlocks, cybersecurity (excluded), regulatory frameworks.
