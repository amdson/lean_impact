# CHEM.materials.materials-discovery-and-informatics: Materials discovery and informatics (value pass)

## Before reading
This topic is the computing and data layer of materials science: databases of computed and measured materials (Materials Project, AFLOW, OQMD, and the 2023 GNoME release of hundreds of thousands of predicted crystals), machine-learned models that predict properties or energies, generative models that propose new crystals, and the loop of choosing which candidate to compute or make next, now increasingly closed by autonomous laboratories. What is designed is the representation of a crystal, the model, the screening policy, the generator, the data standard and the experiment-selection rule. The welfare lies in shortening the 10 to 20 years usually quoted from discovery to use of a material. The field's current failure is the gap between proposing and making: most predicted materials are never made, and recent headline claims of AI-found and robot-made materials have been questioned. Stalled or laboratory-only capabilities I thought of before reading: (1) generators whose output is a real local energy minimum, not merely low in energy; (2) screening policies that cut calculation cost with a guaranteed recall of the good candidates; (3) reference calculations that come with proven error bars; (4) property models that stay accurate for materials better than anything known; (5) a stability claim that holds against every competing phase, including those not yet found; (6) a stopping rule for a synthesis campaign; (7) a crystal descriptor that cannot confuse two different crystals; (8) shared records of failed experiments; (9) reading papers into reliable structured data. Held leaves that touch this: V-028 (a rule deciding which predicted materials can be made), V-579 (a planner from target crystal to laboratory procedure), V-580 (phase identification with honest error rates), V-583 (machine-learned potentials with guaranteed curvature accuracy) and V-578 (synthesis recipes that transfer). I avoid repeating them.

## Sources
- S1 | https://arxiv.org/html/2512.21227v3 ("PhononBench: A Large-Scale Phonon-Based Benchmark for Dynamical Stability in Crystal Generation", version 3, December 2025 to 2026) | read in full: no (read the abstract, the whole introduction and the opening of the results; skipped the per-model analysis, speed tables and appendices) | the authors say the standard evaluation of generative crystal models (stability, uniqueness, novelty) judges stability only by energy above the convex hull, but whether a structure sits in a local energy well and survives small perturbations (no imaginary phonon modes) "is a key determinant of whether a material can be synthesized and persists"; most generative models "have never performed systematic dynamical stability tests"; on 133,838 structures from seven models, only 32.15 percent are dynamically stable on average and the best model (MatterGen) reaches 45.05 percent; band-gap-targeted generation 41.0 percent; space-group-controlled generation 44.7 percent. Caveat I note: the phonon calculations were done with a machine-learned potential (MatterSim), not density-functional theory, so the rates inherit that potential's errors (the paper cites a 95 percent true-positive rate against full calculation). A design question | new leaves: 1
- S2 | https://arxiv.org/html/2611.30066v1 (Diagnostic Accuracy Is Not Deployment Value: Decision-Aligned Reliability Evaluation for Foundation MLIPs in Materials Discovery, November 2026) | read in full: no (read the abstract, the whole first section, the open-challenge section, the limitations and conclusion; skipped the three case studies and appendices) | on foundation machine-learned potentials (MACE-MP, CHGNet, Orb V3) used to rank candidates before density-functional verification, three standard reliability tools (novelty detection, sparse calibration, chemistry-level audits) each succeed on their own target "without improving the final screening decision"; novelty detects shift but "weakly ranks failure severity"; calibration can leave screening unchanged or worse; under formation-energy screening "even perfect knowledge of average ranking reliability can select the wrong model"; finite audits fail to realise value even when the target is aligned; the evaluation is offline, retrospective and small. A design and decision-theory question | new leaves: 1
- S3 | https://arxiv.org/pdf/2402.05200 (Miret and Krishnan, "Are LLMs Ready for Real-World Materials Discovery?", perspective, 2024) | read in full: no (read the abstract and the opening of the introduction only) | the authors say language models "currently fall short of being practical materials science tools", with failures in "comprehending and reasoning over complex, interconnected materials science knowledge", and that progress rests on high-quality multimodal datasets taken from papers, where "various information extraction challenges persist". Largely data and extraction | new leaves: 1
- S4 | https://arxiv.org/pdf/2601.00742 (survey "Materials Informatics: Emergence to Autonomous Discovery in the Age of AI", 2026) | read in full: no (read the abstract, section 3.6 on challenges of language models, and section 4 outlook; skipped the methods and applications chapters) | the authors say neural models are black boxes whose "mechanism ... remains opaque", that explanation tools such as Shapley values "offer no insight into causal directionality", that fine-tuned language models gain little over general ones with small data and that outputs vary even at temperature zero; the survey's tone is optimistic that a "virtual materials scientist" is near and does not name a blocking idea. Marketing-style optimism, not a diagnosis | new leaves: 0
- S5 | https://arxiv.org/html/2611.17670v1 (the crystal structure prediction survey also used in the crystal-structure-prediction note, section 13 discussion of experimental confirmation and the weaknesses section) | read in full: no (read the paragraph on large-scale claims and the weaknesses section 15.1 in that pass) | the survey says GNoME reported hundreds of thousands of new stable crystals and the A-Lab reported autonomous synthesis of 41 targets, but "subsequent analyses questioned whether these were new, ordered compounds or known and disordered phases, and whether the phase identification was reliable"; benchmarks "differ in targets, matcher tolerances, candidate budgets, relaxation protocols, and the treatment of failed runs"; and an audit found 20 percent of one pipeline's selected structures had the wrong composition. Evaluation and design questions | new leaves: 1
- S6 | search summary only: a web search on critiques of autonomous-laboratory claims, whose summaries mention a Chemistry World report of an analysis concluding that the A-Lab paper discovered no new materials, a self-driving-laboratory review saying claims were questioned for "non-standard analysis of XRD results" and under-characterisation, success counts that differ between sources (41 of 58, 36 of a different set), and a median "acceleration factor of 6" across self-driving-laboratory studies from an unreviewed preprint | read in full: no (search summary) | the summaries say novelty and phase identification of the robot-made materials were disputed | new leaves: 0 (supports the reference to V-580)

## Value leaves
### V: A crystal generator whose output is guaranteed to be a true local energy minimum with no unstable vibration mode
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: discovery groups using generative models; autonomous synthesis laboratories that need makeable targets
- state: stalled
- worth: speculative: S1 puts the stable fraction of generated crystals at 32 percent on average and 45 percent for the best model, so most of the generated "discoveries" cannot persist
- model: designed
- obstacles: S1: generators are judged and trained on energy above the convex hull, not on the curvature of the energy surface; the authors blame the missing dynamical-stability check, a design and evaluation question. A caveat: the figure comes from a machine-learned potential (S1), so true rates may differ. Overlaps held leaf V-028 (which predicted materials can be made) but is narrower and about the generator itself
- practice: generate, relax and then filter by phonon calculation, which is what S1 did to extract 32,995 phonon-stable structures; symmetry control raises the rate somewhat (cubic structures up to 53.4 percent)
- math: sampling from the space of local minima of an energy surface by construction (a generative model over critical points with positive-definite Hessian), or a certificate of positive curvature on a fixed set of generated structures; none seen
- mark: in source
- source: S1

### V: A screening policy that decides which candidate materials receive expensive calculation, with a proved guarantee on the share of good candidates it retains
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: autonomous-laboratory builders; groups screening large candidate pools
- state: works at toy scale
- worth: speculative: S2's own tests show present reliability tools do not save calculation at a required recall; a guaranteed policy would let a laboratory trust its filter
- model: fitted
- obstacles: S2: reliability signals succeed on their own target but not on the screening decision, and finite audits do not "realise the value"; the authors call for decision-aligned targets, adaptive acquisition and prospective evaluation. A design and statistics question; note this is the "guarantee added to something that works" kind in part
- practice: rank by a foundation potential's formation energy and send the top fraction to density-functional theory (S2's baseline); chemistry-level audits
- math: distribution-free recall guarantees for sequential screening (conformal risk control in a value-of-information framework) under distribution shift across chemical systems; none seen in the form S2 asks for
- mark: in source
- source: S2

### V: Reference quantum calculations that come with a proved error bar on the energy, so a database entry is certified and not just converged by habit
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: builders of materials databases and training sets for machine-learned potentials; benchmarkers
- state: works at toy scale
- worth: speculative: every machine-learned potential and every screening hit inherits the errors of the reference data; a certified error would let the downstream guarantees mean something
- model: designed
- obstacles: not read in a source here. From memory: a posteriori error estimates for the density-functional equations (Cancès, Dusson, Maday and others, and the DFTK group around Herbst and Levitt) exist for small or model systems; no database applies them, and the nonlinear eigenvalue structure makes rigorous bounds costly. A mathematics question first, then a software one. I did not verify this memory in this pass
- practice: convergence tests by hand, agreement between codes on a standard set of elements, standard settings per database (which differ between databases)
- math: computable a posteriori bounds on the total energy and forces of a Kohn-Sham calculation for a given discretisation, cheap enough for a database; some exist for model problems
- mark: own
- source: prior

### V: A property model that stays accurate for materials better than any in its training set
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: designers searching for record-setting materials (hardest, most conductive, best absorbers)
- state: stalled
- worth: speculative: models that only interpolate cannot find a record, which is the point of discovery
- model: fitted
- obstacles: not read in a source in this pass beyond S2 and S5, which show the related failures: novelty detection "weakly ranks failure severity", and recovery of structures is tied to structure types in the training data (S5, in the crystal-structure-prediction note). The design question is how to build a model whose error is controlled by structure, not by distance in training data. From memory, extrapolation benchmarks exist and show large drops; I did not open one
- practice: active learning that adds the best new points; physics-based models for the last step
- math: error bounds for symmetry-constrained models as a function of distance from the training set along a property axis; none seen
- mark: own
- source: S2, S5

### V: A certificate that a predicted compound is stable against every competing phase in its chemical system, including phases nobody has found
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: groups that publish or synthesise predicted stable compounds
- state: works at toy scale
- worth: speculative: a "stable" prediction is only stable against the list of known competitors; S5 notes the discovery claims depend on this
- model: designed
- obstacles: the crystALL paper read in the crystal-structure-prediction pass says new structures are "predicted to be stable against a known set of competing atomic arrangements"; unknown competitors could undercut a prediction. A certificate needs a search over all compositions and structures of the system, which ties to the certified-search leaf under crystal structure prediction. A design and mathematics question
- practice: compare to the database hull; run a structure search for competitors of the same composition only
- math: lower bounds on the energy of any phase on a composition line from relaxations of the lattice-energy problem over structure types; none seen
- mark: own
- source: S5, prior

### V: A stopping rule for a synthesis campaign: after a stated number of experiments, a guarantee on the chance that a new compound in the chemical system was missed
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: autonomous-laboratory operators; academic groups exploring phase diagrams
- state: works at toy scale
- worth: speculative: S6's summaries say the claims of autonomous discovery are disputed; a campaign that can state its coverage would make a negative result as publishable as a positive one
- model: fitted
- obstacles: not read in a source here as a stated gap. Kinetic accessibility, which composition and temperature routes reach which phase, is unknown, so a coverage claim needs a model of accessibility; this is a design question with an experimental check
- practice: grids of compositions and temperatures with diffraction, chosen by experience; Bayesian experiment selection without a stopping guarantee
- math: sequential experiment design with a bound on the probability of missing a phase region under a stated smoothness or accessibility model; none seen
- mark: own
- source: S6

### V: A crystal fingerprint that provably cannot confuse two different crystals and changes continuously with small distortions
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: database maintainers; discovery groups making novelty claims; CSP benchmarkers
- state: works at toy scale
- worth: speculative: S5 says benchmarks and novelty counts differ "in matcher tolerances", and the disputed novelty of GNoME and A-Lab entries depends on whether two structures are "the same"
- model: designed
- obstacles: S5 names inconsistent matching as a source of irreproducible comparisons. From memory (not checked in this pass), work by Kurlin and co-workers (Liverpool) on isometry invariants of periodic point sets shows that common descriptors fail to separate distinct crystals and proposes complete, continuous invariants, but they are slow in three dimensions at database scale. A mathematics-and-algorithms question
- practice: structure-matching tools with tolerance parameters; fixed-length descriptors that are not complete
- math: complete invariants of periodic point sets that are continuous under perturbation and computable in near-linear time per crystal; partial results exist
- mark: own
- source: S5, prior

### V: A shared, standard record of failed and partial syntheses, sufficient to train planners
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: synthesis-planning developers; autonomous-laboratory builders
- state: stalled
- worth: speculative: weak leaf; the obstacle is coordination and incentives, not a missing idea
- model: fitted
- obstacles: S3 and the earlier pass's source (arXiv 2608.15928) say unsuccessful experiments "are rarely reported" and datasets are scarce; S3 lists information extraction challenges. Coordination, incentive and data-format problems
- practice: private laboratory notebooks; text mining of successful recipes
- math: none seen
- mark: in source
- source: S3

### V: Reliable extraction of synthesis conditions and results from papers, figures and tables into structured data
- topic: CHEM.materials.materials-discovery-and-informatics
- wants: builders of language-model assistants and planners for materials
- state: works at cost
- worth: speculative: weak leaf; S3 says the dataset bottleneck is extraction from the literature
- model: fitted
- obstacles: S3: "various information extraction challenges persist"; S4 notes outputs of language models vary run to run. Engineering and data quality, with a small design component (verifiable extraction)
- practice: text-mining pipelines, retrieval-augmented language models (S4)
- math: none seen
- mark: in source
- source: S3, S4

## Impressions
This unit mixes evaluation failures and design gaps. The cleanest design gap is the generator that cannot guarantee a local minimum (S1): the gap is stated, the thing to be proved is concrete (curvature positive at the output), and the number (32 percent, 45 percent for the best) is a measurement, with the caveat that the measuring tool is itself a machine-learned potential. The screening-policy leaf comes from a paper that reports negative results plainly, which is rare and useful, but a recall guarantee is the "guarantee added to something that works" kind that the owner discounts. The certified-reference-calculation and complete-fingerprint leaves rest on my memory of mathematics (a posteriori estimates for density-functional theory; isometry invariants of periodic point sets), not pages I read, and I flag them; they are the leaves where a pure mathematical result is most clearly decisive. The coordination leaves (failed-experiment records, extraction) are weak for the owner's purposes and I marked them so. The survey S4 gave no usable diagnosis: it is optimistic and treats the problem as better models and data.

## Not covered
Active learning and Bayesian optimisation for experiments (S4 treats them; I did not open the chapters), inverse-design generators other than the dynamical-stability angle, materials text-mining datasets as such, automated synthesis hardware, machine-learned potentials beyond what V-583 holds, alloys and polymers informatics, and the A-Lab critique itself (seen only as a search summary and as one sentence in S5). I did not read the full LeMat-GenBench or PhononBench results.
