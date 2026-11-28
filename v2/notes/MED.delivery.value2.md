# MED.delivery: Health care delivery and operations (value pass)

## Before reading
This subfield designs how health care is organised and run: scheduling patients, nurses and operating theatres, dispatching ambulances, allocating donated organs to patients, keeping blood and medicines in stock, keeping records and billing codes, and the software that advises clinicians at the bedside. Money and welfare lie in the very large costs of hospital capacity (a large share of health spending), in lives lost to waiting for an organ or an ambulance, and in preventable harm. From memory, the capabilities that do not yet work are: a matching and allocation system for organs that stays near-optimal as patients and donors arrive and transplants fall through; operating-theatre schedules that stay good when surgery durations are uncertain; ambulance relocation with a proved response-time guarantee; stock policies for blood that give both few shortages and little waste; and decision-support tools that clinicians trust and that stay accurate once they have changed clinical behaviour. A limitation of this pass, stated first: the web search allowance ran out after the Trials unit, so for this unit I could not search at all. I found pages by following the reference lists of Wikipedia articles, and so my sources are thin and weaker than in the other five units. The theatre scheduling, ambulance, blood supply and organ-allocation leaves rest on my memory and are marked as such.

## Sources
- S1 | https://en.wikipedia.org/wiki/Optimal_kidney_exchange | read in full: yes (the whole article, about 12 000 characters) | the static problem is solved: with unlimited cycle length, optimal exchanges are found in polynomial time by matching; with cycles of length three or more it is NP-hard (no fast exact method known); the article treats uncertain transplants (cancellations) as something "newer works" add, and has nothing on dynamic arrival of pairs. A mathematics question, as the page states it | new leaves: 1
- S2 | https://en.wikipedia.org/wiki/Kidney_paired_donation | read in full: no (the sections on types of swap, history, outcomes, compatible pairs and advanced donation read; the rest skimmed) | the programme grew from pairwise swaps to long chains; two programmes "folded due to funding issues and increased regulatory requirements"; the "logical extension" of advanced donation is "the eventual elimination of traditional chain and loop swaps, replaced by 1-deep chains"; concerns about shipping kidneys proved unfounded. The obstacles are logistics, regulation and funding, not design | new leaves: 0 (context for leaf 1)
- S3 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7391165/fullTextXML (Sendak et al. 2020, Real-world integration of a sepsis deep learning technology into routine clinical care, JMIR Medical Informatics) | read in full: abstract, the whole Discussion, limitations and conclusions; the methods and design sections skimmed | the authors say "successful integrations of machine learning into routine clinical care are exceedingly rare"; the effort took about 8 000 hours of staff time; model updating is hard because the model "creates feedback loops" (it prompts action for patients who then do not develop sepsis), "an area of active research"; generalisation beyond one emergency department was not shown. A design question (updating under feedback) plus organisational cost | new leaves: 2
- S4 | https://arxiv.org/pdf/1905.05134 (Tonekaboni, Joshi, McCradden and Goldenberg 2019, What clinicians want: contextualizing explainable machine learning for clinical end use) | read in full: abstract, introduction, the results on what makes a model explainable (3.1 and the start of 3.2), the discussion and limitations; the metrics section and appendices not read | the authors say that deploying machine learning in hospitals "has been more challenging than anticipated" (cardiac arrest and sepsis pilots), explainability "is a rather ill-defined problem", and clinicians accept less-accurate models "so long as there is clarity around why the model under-performs". Design and definition questions; a survey of only 10 clinicians | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Clinical_decision_support_system | read in full: no (the section on challenges to adoption, clinical, technical and maintenance parts, read; the rest not) | "widespread adoption and acceptance have still not yet been achieved for most offerings"; workflow integration is the "large roadblock"; alert fatigue; keeping the knowledge base current with tens of thousands of trials a year is manual and "still in its infancy" (a 2004 statement quoted there). Mostly organisation and workflow | new leaves: 1
- S6 | https://en.wikipedia.org/wiki/Computer-aided_dispatch | read in full: no (only the paragraphs on zone and centroid location models were read, by search of the text) | cheap dispatch systems use zone maps and centroids "to make the computing problem easier" | new leaves: 0 (supports leaf on ambulance dispatch)
- S7 | https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6731278/fullTextXML (Ikeda, Nakamura and Humble 2019, Application of quantum annealing to nurse scheduling, Scientific Reports) | read in full: abstract, introduction, discussion | scheduling of nurses is NP-hard; the quantum annealer used could handle only toy sizes, and the authors do not compare with ordinary solvers. This tells me nothing about what blocks real hospital scheduling | new leaves: 0

## Value leaves
### V: An organ-exchange clearing system that stays near the best possible as pairs arrive over time, transplants fall through, and programmes merge
- topic: MED.delivery.organ-allocation-and-matching
- wants: kidney exchange programmes, transplant centres; patients waiting for a living-donor kidney match
- state: works at cost
- worth: speculative: no figure in the sources; kidney failure is among the largest single hospital spending categories and a transplant is far cheaper than dialysis per life year (my knowledge, not from the pages read)
- model: designed
- obstacles: S1 states the static problem as solved or NP-hard depending on cycle length, and treats uncertain transplants as a newer extension; no dynamic treatment is shown. S2 describes the trend toward single-step chains that makes the allocation more like a queue. I do not have a source that says dynamic optimality is unsolved, so this leaf's obstacle is my judgement. A part of the problem is logistics and funding (S2)
- practice: programmes solve the static integer program at intervals; chains started by altruistic donors extend the matching power (S1, S2)
- math: a clearing rule with a proved competitive ratio against the best offline matching in a dynamic market with failures, that is also incentive-compatible for transplant centres
- mark: own
- source: S1

### V: A single allocation policy for deceased-donor organs that balances life years gained, waiting time and fairness with a proof of what it achieves
- topic: MED.delivery.organ-allocation-and-matching
- wants: national organ allocation bodies; patients on waiting lists
- state: works at cost
- worth: speculative: tens of thousands of transplants a year in the United States alone (own knowledge); small efficiency gains translate into many life years
- model: fitted
- obstacles: only a citation in S1 (Zenios, Chertow and Wein 2000, dynamic allocation of kidneys) points to this problem; I did not read it. Policies are set by committees and revised by trial and political agreement, which is a coordination obstacle more than a design one. Not verified
- practice: point systems adjusted over years; simulation of proposed rules
- math: an allocation rule with a stated optimality property in a queueing model with several objectives, and a bound on loss from using a simple point system
- mark: own
- source: prior

### V: A clinical prediction tool that stays accurate after it changes what clinicians do
- topic: MED.delivery.clinical-decision-support
- wants: hospitals running early-warning models for sepsis, deterioration, readmission; regulators
- state: stalled
- worth: speculative: sepsis alone is a leading cause of hospital death; the Duke effort cost about 8 000 staff hours and the authors found no "playbook" (S3)
- model: fitted
- obstacles: once the tool prompts action, the data it later sees are altered (patients treated early do not develop sepsis), "feedback loops ... an area of active research" (S3; a statistics and design question, and a clear one). Generalisation to other units and hospitals was not shown (S3; data and design). Organisational cost is a second obstacle
- practice: periodic manual retraining and monitoring by the data science team
- math: a learning and updating rule with a proof of validity when the predictor itself changes outcomes (a causal or performative formulation), with a way to estimate the effect of the alert without withholding it
- mark: in source
- source: S3

### V: Decision support with explanations that clinicians can check, with measurable properties that predict whether clinicians will keep using the tool
- topic: MED.delivery.clinical-decision-support
- wants: ICU and emergency clinicians; hospital leaders
- state: stalled
- worth: speculative: no figure; the barrier to deployment of every learned clinical model
- model: fitted
- obstacles: "a rather ill-defined problem" with no objective definition of what validates an explanation; methods are "insightful only to the algorithmic experts"; clinicians want the variables behind a decision, a sense of when the tool is limited and clarity about why it under-performs (S4). A definition and design question. This was a 10-person survey
- practice: feature-importance displays and confidence scores
- math: a formal definition of explanation quality for a decision task (faithfulness plus actionability) with algorithms that satisfy it and tests for it
- mark: in source
- source: S4

### V: A decision-support system whose rule base updates itself from new trial evidence while keeping an audit trail
- topic: MED.delivery.clinical-decision-support
- wants: guideline bodies and hospitals
- state: stalled
- worth: speculative: tens of thousands of trials a year are published; manual incorporation is slow (S5)
- model: designed
- obstacles: "each one of these studies must be manually read, evaluated for scientific legitimacy, and incorporated" (S5, a statement from an encyclopedia article that cites a 2004 source; it may be out of date and I did not verify it). Partly a language-understanding task, partly an evidence-synthesis task (see MED.trials)
- practice: central vendors maintain knowledge bases by hand
- math: none seen
- mark: in source
- source: S5

### V: Operating-theatre schedules that keep overtime and cancellations below a stated level when surgery durations are uncertain
- topic: MED.delivery.operating-theatre-scheduling
- wants: hospitals (operating theatres are among the costliest and most contended resources)
- state: works at cost
- worth: speculative: no figure; I recall operating theatres are a large share of hospital cost, from my own knowledge
- model: fitted
- obstacles: not researched in this pass (search allowance exhausted); from memory, schedule models are rarely used as published because durations are uncertain and surgeons' preferences and emergencies interrupt; whether the obstacle is design or adoption I could not check
- practice: block schedules set by hand and adjusted daily
- math: a robust or stochastic schedule with a proved bound on overtime and a method to update it as cases run long
- mark: own
- source: prior

### V: Ambulance relocation and dispatch with a proved response-time guarantee under random demand
- topic: MED.delivery.emergency-services-and-ambulance-dispatc
- wants: emergency medical services; cardiac arrest and trauma patients, for whom minutes change survival
- state: works at cost
- worth: speculative: for cardiac arrest, survival falls steeply with delay (my knowledge); no figure from the pages read
- model: fitted
- obstacles: S6 shows that cheap dispatch software uses zone and centroid approximations; whether better methods are blocked by design or by cost I did not establish (search allowance exhausted)
- practice: static station placement plus dynamic rules of thumb and dispatcher judgement
- math: a relocation policy with a guaranteed fraction of calls reached within a time threshold in a stochastic demand model, with computable policy at city scale
- mark: own
- source: S6

### V: Blood stock policies for perishable units that achieve both few shortages and little wastage with a proved bound
- topic: MED.delivery.supply-of-blood-and-medicines
- wants: blood services and hospitals; trauma patients
- state: works at cost
- worth: speculative: wastage of red cells and platelets is a known cost; I recall platelets last about five days, so wastage is high (own knowledge)
- model: fitted
- obstacles: not researched; none of the pages I read covers it
- practice: stock-level rules set by experience
- math: an inventory policy for multi-product perishable stock with substitution among blood types, with a bound on the gap to optimal
- mark: own
- source: prior

## Impressions
- This unit is weak on evidence: I could not search, so only the decision-support and kidney exchange leaves have anything in print behind them. I record the other leaves so the topics are not empty, and say plainly that they are memory.
- The one leaf with a clear, stated mathematical obstacle from reading is the feedback loop problem for deployed prediction models (S3). It is a self-contained statistics question: when the predictor changes outcomes, how should it be retrained and tested.
- Kidney exchange is the best example of operations mathematics already doing its job: the static problem is solved, and what remains is dynamics, failures and logistics; S2 says the practice is moving toward simpler chains, which may make the extra mathematics less valuable.
- I would not pursue the quantum annealing nurse scheduling paper: toy size, no comparison to ordinary solvers.

## Not covered
Hospital patient flow and bed management; health records and clinical coding (no page read); medicine supply chain; triage; telehealth; appointment scheduling. The Wikipedia articles are tertiary sources. Searches for this unit: none (allowance exhausted).
