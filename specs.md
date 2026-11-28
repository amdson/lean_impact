# Search specification: provable statements that move a frontier

Version 1.4, 25 November 2026. Status: terms agreed in conversation except the items in section 9, which are defaults awaiting confirmation. Version 1.1 added the leads pass (sections 2 and 6, rule R8). Version 1.2 adds the checker test and rewords T1 so that a verified object (an algorithm, a code, a construction) counts as a deliverable alongside a true-or-false answer (sections 1, 2, 3.2, 7). Version 1.3 admits near-formal targets (sections 2, 3.1, 7, rule R2). Version 1.4 points the search at wanted objects: it adds the kind of target and the priority among kinds (section 3.5), a second question, new sources and the `object` lead for the leads pass (section 6), and the fields `target_kind`, `check` and `exchange_rate` (sections 6 and 7).

This file is written for a reader with no access to the conversation that produced it. `STATUS.md` says what has been run and what is next. `partial_work.md` holds what an earlier, less rigorous pass found and how it screens under these terms.

## 1. Question

AI systems are becoming strong at proving well-defined statements, and their output is often more than a verdict: an algorithm, a code, or another construction, delivered with a machine-checked proof that it meets its specification. Which well-defined targets would be most economically valuable to hit, in the sense defined in section 3? A target is either a specification that a verified object must meet, or a statement whose truth or falsity is itself worth knowing.

The deliverable is a comprehensive list. "Comprehensive" has an operational meaning here (section 5): every node of a fixed set of published taxonomies receives an explicit disposition, so an omission is visible as an unvisited node.

## 2. Units

- **Statement** (the final unit). A theorem to prove, a conjecture, an open problem, a gap between an upper and a lower bound, or a specification that no known object meets (an algorithm with a given cost and guarantee, a code with given parameters, a bound with explicit constants), that a cited source states in mathematical form. The statement text comes from the source. Statements formulated by the searcher or by an agent are not entries (see rule R2), with one exception:
  - **Near-formal target.** The source names the object and the property it wants but stops short of a formal statement. It is admitted if formalising it requires only choosing a class (which family of inputs), a threshold (the numbers that define "good enough"), or a measure (which standard error or cost metric), from options the source or its field already uses. If formalising it requires inventing a definition, it is not near-formal and goes to `gaps/unformulated.md`. A near-formal entry is always flagged as such.
- **Category** (the stage-one unit). A pair (object, property). Example: (randomized least-squares solvers, backward stability in floating point). A category is kept only if at least one statement in it could meet the terms.
- **Node**. One class in one of the taxonomies of section 5.
- **Lead**. A pointer taken from a review paper, article, or other reading that tells a later search where or how to look: a term, a named problem, a source, a person or venue, a citation, a candidate category, an adopter. A lead steers queries. It is never an entry (rule R8).

## 3. Inclusion terms

A statement is in scope only if all of 3.1 to 3.4 hold.

### 3.1 Well-defined

It can be stated in a proof assistant with no new modelling choices. If a physical or statistical model is involved, it is a named, standard one (the Navier–Stokes equations, an additive white Gaussian noise channel, the multispecies coalescent). A question that first needs a definition to be invented ("pathogenic", "aligned") is not yet a statement; log it in `gaps/unformulated.md`. A near-formal target (section 2) meets this term once its class, threshold, or measure has been chosen and recorded.

### 3.2 The checker test and the three tests

**Checker test (the one-line version of this section).** Can a specification be written down, checkable by machine, such that anything that passes it is worth using, or such that knowing nothing can pass it is worth knowing? Three parts, each from a source:

1. **A checkable target.** The source states what must hold: what the object must satisfy, or the statement to be settled.
2. **Passing is the value.** An object that meets the specification would be adopted; or the truth value alone changes a decision; or a proof that the target cannot be met lets effort stop or redirect.
3. **No gap between passing and being useful.** The target is stated at the level practice cares about. A target that can be met by an object nobody would run (a better asymptotic exponent with an impractical constant) fails. So does a target whose resolution leaves the real obstacle in place, because what is missing is validation data, model fidelity, or an agreed specification.

The three tests below make this precise.

1. **T1, changes what is done.** Something different would be built, run, or abandoned, in one of three ways:
   - a verified object now exists and is used (a new algorithm with its guarantee, an explicit construction);
   - the truth or falsity of the statement, on its own, changes a choice;
   - a limit is proved, so an effort stops.

   A guarantee for a method that practice already assumes and relies on, which would change nothing, fails.
2. **T2, no adversary needed.** The benefit exists in a world with no attackers and no distrust between parties.
3. **T3, general.** The statement is about a class (an algorithm, a code family, an equation, a model class), so its content is reusable. A proof about one artifact fails.

### 3.3 Economically valuable

For an activity carried out at scale, the statement's content does at least one of:

- (a) lowers the resource cost per unit of output: compute, samples, bandwidth, storage overhead, energy, qubits, experiments, design time;
- (b) makes a previously infeasible task feasible;
- (c) as a converse, proves the limit, so effort stops or redirects.

**Value proxy.** Scale of the activity multiplied by the fractional improvement the result enables. Record both factors with a source each, or record "unquantified". A headline loss figure is not required and is not a substitute.

### 3.4 Status

Open, or closed on or after 1 January 2023. Closed results are kept as evidence of tractability and flagged `closed YYYY`. (The cutoff is a default; see section 9.)

### 3.5 Kind of target and priority

Every category and statement that meets 3.1 to 3.4 is tagged with one kind. The kind sets priority in the search and in the final ranking. It is not a further filter.

| Kind | What it is | Example |
|---|---|---|
| 1. `new object` | Something that does not exist yet and would itself be used: an algorithm, a protocol, a policy, a code, a circuit, a construction. The proof that it meets its specification is the check. | A join algorithm with bounded slowdown on cyclic queries; a storage code with lower repair cost |
| 2. `unblocking proof` | A truth value or proof that a named party (a regulator, a standards body, a library's maintainers) says would change a specific decision. | Type I error control over a family of adaptive trial designs |
| 3. `guarantee for an existing method` | A bound or proof about a method already in use. In scope only under ruling B1, where the missing guarantee blocks adoption. | Backward stability of a randomized solver that libraries will not ship without it |

**Priority.** Kind 1 first, then kind 2, then kind 3. The search effort, the leads pass (section 6) and the ranking in `LIST.md` follow this order.

**A checker does not have to exist today.** For kind 1 the requirement is that the wanted properties can be written as a formal specification (source-stated or near-formal), so that a machine-checked proof is the check. Most wanted objects have no checker or scoreboard attached, because until recently nothing could produce an object to meet a formal specification. Existing checkers, record tables and contests are useful sources, but the search is not limited to them.

**Exactness of the check.** Each entry also records how far a passed check is from a usable result:

- `exact`: the checked object is the product (software, a protocol, a code, a circuit checked for equivalence).
- `through a model`: the check is against a mathematical model of the physical world (a simulated device, a material model). The record names the model and what still has to be confirmed physically.

Within a kind, `exact` ranks above `through a model`.

## 4. Exclusions and boundary rulings

**Excluded outright**

- Cryptography.
- Security and isolation results, and anything whose value is lowering trust requirements (fails T2).
- Privacy guarantees, incentive compatibility, and robustness to adversarial inputs (fail T2).
- Formal verification of systems already in active use, such as kernels, compilers, protocol implementations (fails T1).
- Certificates about a single artifact, whether or not it is in use yet: one chip design, one codebase, one tax engine, one dispatch run (fails T3).
- Statements with no deployment path, such as prestige problems in pure mathematics and mathematical physics (fail T1). Default; see section 9.

**Boundary rulings**

| Case | Ruling |
|---|---|
| B1. A guarantee that gates adoption of a better method (a stability proof that lets a faster solver replace an incumbent; an error bound that lets simulation replace a physical test) | In. The method in use changes. |
| B2. Safety certificates for new learned or autonomous controllers | In only when the missing guarantee is a significant bottleneck to deployment. See the operational definition below. |
| B3. Privacy, incentive compatibility, adversarial robustness | Out (T2). |
| B4. Optimality | A theorem that a relaxation is exact, or an algorithm is optimal, for a class of instances is in. A certificate for one solve is out (T3). |
| B5. Verification of artifacts not yet in use | Out (T3), even where verification is a large share of design cost. |

**"Significant bottleneck" for B2 (proposed, awaiting confirmation).** Both must hold, each with a dated source:

1. A regulator, standards body, operator, or vendor states that the absence of a formal guarantee blocks or delays deployment.
2. The blocked deployment has a quantified scale (units, capacity, or spend).

If the same source identifies model fidelity or specification, not proof, as what is missing, the case fails.

## 5. Coverage rule and taxonomies

Coverage is defined against two sweeps. Every node gets one disposition: `in`, `out` (naming the term or test that excludes it), or `split` (children differ). When unsure, a node is `in`.

**Supply sweep: where provable statements live**

- Mathematics Subject Classification 2020. Two-digit level for exclusion; three-digit level inside every in-scope two-digit class.
- ACM Computing Classification System 2012. Second level; third level where a second-level class is broad.
- arXiv category taxonomy. Category level.

**Demand sweep: where computation and design are carried out at scale**

- The computational motifs ("dwarfs") of the Berkeley "Landscape of Parallel Computing Research" report.
- IEEE technical societies.
- SIAM activity groups.
- Regulated simulation domains: aerospace certification, medical devices, nuclear licensing, automotive.
- Compute- and design-heavy industries (`IND` nodes): industries where large sums are spent on computation, optimisation or engineering design, whether or not an academic taxonomy names them. Examples: grid operation, logistics, chip manufacturing, batteries, drug discovery.
- Deployed software infrastructure (`INF` nodes): classes of software that run at very large scale and whose maintainers state what they lack. Examples: database engines, storage systems, network protocols, compilers, solvers.

The demand sweep carries equal weight with the supply sweep. The academic taxonomies organise by discipline, so an industry or a class of software with no category of its own is reached only by accident through them; the first consolidation showed this (`STATUS.md`). Wanted objects (kind 1, section 3.5) are stated mostly on the demand side.

**Retrieval rule.** Each taxonomy is retrieved from its publisher, saved raw under `taxonomies/`, with URL, retrieval date, and node count. Node lists are never written from memory. The node count in `stage1/nodes.csv` must reconcile with the raw file.

**Exception: spec-defined lists.** The regulated domains, the `IND` list and the `INF` list have no publisher. Their nodes are chosen by the coordinator and the user, are written out in `taxonomies/README.md`, and are marked `spec-defined` in `nodes.csv`. Because nobody else fixed these lists, they make no claim to be complete: an omission from them is not visible the way an unvisited published node is. Two safeguards apply. Every leads agent on an `IND` or `INF` node reports neighbouring industries or software classes it met that are not on the list, and the coordinator adds them. And the lists are to be checked against a published classification (IEEE societies, SIAM activity groups, or an industry classification such as NAICS) once one is retrieved.

The set of demand-side lists may be extended further (section 9).

## 6. Stages

### Stage 0. Terms

Done; this file.

### Stage 1A. Backbone

- Input: the taxonomies of section 5.
- Output: `stage1/nodes.csv` with columns `node_id, taxonomy, code, name, level, parent, disposition, rule, note`.
- Check: counts reconcile; every `out` names a term; the user reviews the backbone before 1B.

### Leads pass (runs inside stages 1B and 2)

Searching from a node name or a category name alone uses the searcher's vocabulary, which is often not the field's. Before each search, a separate agent reads what the field has written about itself and returns leads. The search then runs on those leads as well as on the fixed templates.

- **Who.** A leads agent, separate from the search agent, so reading does not eat the search budget. One leads agent covers one group of sibling nodes (stage 1B) or one category or group of at most three related categories (stage 2).
- **What it reads.** Anything that orients, with no quality bar beyond being retrievable:
  - review papers, surveys, and handbook or textbook chapters, especially their introductions, "open problems" and "future directions" sections, and reference lists;
  - problem-session notes, workshop summaries, and agency or society reports;
  - practitioner material: library design documents and release notes, standards-body roadmaps, engineering blogs, trade press, vendor white papers, conference keynotes. These are the main source of adopter and scale leads, which the first pass lacked (`partial_work.md`, section 2, item 4);
  - maintainer material, the main source of kind 1 targets (section 3.5): the "limitations" and "future work" sections of papers that describe a tool, library, engine or protocol; project roadmaps, wish lists and issue trackers; requirements sections of standards. People who maintain software state what object they lack, and what properties it would need, more precisely than reviews do;
  - records of search already under way: tables of best-known results, benchmark suites with unsolved instances, contest and competition reports. These show that an object is well defined and that a better one is accepted on sight. They are one source among several, since most wanted objects have no such table.
- **Reading budget.** Three to six documents per agent, chosen for spread: at least one academic review and at least one practitioner source where one exists. Each is read in its own text, not through a summarising fetch, for the sections it is mined for.
- **What it returns.** Lead records in `leads/<scope>.md`, one row each:

  | Field | Content |
  |---|---|
  | `lead_id`, `scope` | Identifier; the node ids or category id it was gathered for |
  | `kind` | `term` (the field's name or a synonym for an object or property), `named problem`, `source` (a list, survey, or report worth mining), `people` (author, group, workshop series), `citation` (a paper cited as stating a problem or holding the best bound), `category` (a candidate (object, property)), `object` (a wanted object, kind 1 of section 3.5, recorded as five parts: the object class; the properties the source says it must have; the current best or the workaround in use; the metric that improves; who would use it), `adopter` (who would change what, for T1), `scale` (where a figure for the value proxy may be found, including any stated exchange rate between the metric and money or time, such as what one percent of chip area or one point of optimality gap is worth) |
  | `lead` | The pointer itself, in the source's words where it is a term or a problem name |
  | `from` | URL, authors, year, and section or page |
  | `retrieved` | Date |
  | `outcome` | Filled in by the search that uses it: `followed, found <ids>`, `followed, nothing`, or `not followed` |

  The agent also lists the documents it read and the ones it found but did not read.
- **How leads are used.** The search agent receives the lead file in its brief and must turn each lead into at least one query or fetch: a `term` replaces the node name in the templates, a `citation` is fetched and its citing papers searched, a `source` is mined directly, `people` are searched by name with "open problem" and "survey". Every lead gets an outcome. A lead with outcome `not followed` is re-queued by the coordinator (rule R7).
- **Feedback.** Search agents return new leads alongside their results. Leads that point outside the agent's scope go to the coordinator, who routes them to the owning node or category, or opens a new category row. One further leads round runs for any scope where the first round opened a new category; after that, remaining cross-scope leads are logged, not chased.
- **Seed leads.** The 67 entries of the earlier report, its 18 note files, and the candidate areas in `partial_work.md`, section 4, are admitted as leads with `from` set to the prior file. They carry no other standing.
- **The two questions every leads agent asks.** Not "does this field prove theorems" but:
  1. *Wanted objects (asked first).* What algorithm, protocol, policy, code, circuit or other construction do practitioners in this field say they lack, and what properties do they say it would need? What is searched for by computation, or designed by hand, where a better one could be checked on delivery?
  2. *Bottlenecks.* What are the most expensive computations or design loops in this field, what methods do they rely on, and what is unknown or unguaranteed about those methods?

  Both apply to every scope, including physics and engineering categories with little theorem-proving tradition. The `low yield expected` notes in `stage1/nodes.csv` were written on the first reading and are not grounds for skipping a node.
- **Wording that marks a wanted object.** "No known algorithm", "it would be desirable", "remains impractical", "currently done by hand", "tuned by trial and error", "falls back to", "we are not aware of a method that". The agent searches the documents it reads for these and records each hit as an `object` lead in the source's words.
- **Inferred wants.** Where a source describes an expensive loop but states no wanted object, the agent may note what object would remove it. This is the agent's inference, not a lead: it goes to `gaps/unformulated.md`, marked `inferred`, with the source of the bottleneck (rule R2).
- **Limit of the pass.** Reviews over-represent what is fashionable to study. Leads sharpen the search inside the backbone; they do not define coverage. Coverage is still the node dispositions of section 5.

### Stage 1B. Category search

For each `in` node, find the categories (object, property) that contain at least one candidate statement. Each group of sibling nodes gets a leads pass first; the category search then runs on its leads and on the templates below.

- **Source priority.**
  1. Open-problem lists and problem sessions (Dagstuhl, Oberwolfach, AIM, Simons Institute, the COLT open-problems track, society problem lists).
  2. Surveys from the last five years with "open problems" or "future directions" sections.
  3. Workshop and agency reports that name research needs (DOE ASCR, NSF, DARPA, National Academies).
  4. Standards-body roadmaps and library design documents that name missing theory.
  5. Maintainer material and records of search under way, as listed in the leads pass. For kind 1 targets these rank first, above 1 to 4.
- **Query templates.** `<node name> open problems`, `<node name> survey <year>`, `<node name> lower bound gap`, `<node name> conjecture`, `<node name> provable guarantee`, `<node name> theory practice gap`. For wanted objects: `<node name> "no known algorithm"`, `<tool or library name> limitations future work`, `<tool or library name> roadmap`, `<node name> best known results table`, `<node name> benchmark open instances`, `<node name> competition report`.
- **Saturation.** At least three template queries per node, plus the queries its leads require. Stop when every lead has an outcome and two consecutive queries add no category. Record the number of queries run and the number of leads followed.
- **Output.** `stage1/categories.csv` with columns `category_id, node_ids, object, property, type, deliverable, formality, target_kind, check, checker, checker_reason, activity, resource, adopters, scale_pointers, seed_sources, lead_refs, b2_flag, status_note, note`. `target_kind` and `check` take the values of section 3.5; `checker` is `pass`, `uncertain` or `fail` against section 3.2. A node with nothing found is recorded as `none found (n queries, m leads)`, never omitted, and only after its leads pass has run.
- **Merge.** A category reached from several nodes is one row listing all node ids.

### Stage 1C. Coverage audit

- Every node has a disposition.
- Every demand-side node maps to at least one category or is marked `none found`.
- The user reviews `categories.csv` before stage 2.

### Stage 2. Exhaustive statement search, with agents

One agent per category, or per group of at most three closely related categories. (The earlier pass gave each agent seven to nine topics and each ran out of budget; see `partial_work.md`, section 5.)

Each category first gets a leads pass of its own, starting from the stage-1B leads that produced it and its `seed_sources`, and aimed at what stage 2 needs: the papers that state the open problems, the current best bounds, and adopter and scale evidence. The search agent is then briefed with that lead file.

Each agent returns statement records (section 7), the outcome of every lead it was given, any new leads, and a list of what it did not reach. The coordinator re-queues anything not reached. Nothing is dropped silently.

Output: `stage2/<category_id>.md`, one file per category.

### Stage 3. Verification and assembly

- A separate agent, which did not produce the records, re-fetches the primary source for each statement and assigns a label: `CONFIRMED` (primary plus independent source), `PRIMARY ONLY`, `DISPUTED`, or `NOT FOUND`.
- Conflicts between sources are reported, not resolved by choice.
- Output: `LIST.md`, ordered by kind of target (section 3.5), then by exactness of the check, then by value proxy, and grouped by category within that order. Each entry carries a plain explanation of what would improve or become possible, using the sourced exchange rate where one exists. Also `out_of_scope.md` logging every excluded candidate with the term that excluded it.

## 7. Statement record

| Field | Content |
|---|---|
| `id`, `category_id` | Identifiers |
| `statement` | The mathematics as the source states it, in the source's notation |
| `formality` | `source-stated` or `near-formal` |
| `formalisation` | Near-formal entries only: the formal version, and what was chosen (class, threshold, or measure) with the source or field convention each choice comes from. The `statement` field keeps the source's own wording. |
| `statement_source` | URL, authors, year, and where the source calls it open |
| `status` | `open`, or `closed YYYY` with the resolving source |
| `best_known` | Best upper and lower bounds or partial results, each with a source |
| `type` | `constructive`, `certificate`, `converse`, or `conjecture` |
| `deliverable` | What resolving it hands over: `object with proof`, `truth value`, or `limit` |
| `target_kind` | `new object`, `unblocking proof`, or `guarantee for an existing method` (section 3.5) |
| `check` | `exact`, or `through a model` with the model named and what remains to be confirmed physically |
| `t1_evidence` | The artifact and adopter whose choice would change, with a source |
| `value` | Which of 3.3 (a), (b), (c); the resource affected; activity scale and fractional improvement, each sourced or "unquantified" |
| `exchange_rate` | What one unit of the improved metric is worth in money, time or outcomes, as a source states it. Where no source states one, the two sourced numbers it can be built from (size of the activity, fractional gain), marked `assembled`; or "none stated" |
| `provable_part` | Kind 1 only: which of the wanted properties are stated formally and proved, and which can only be measured (benchmark speed, deployed latency, agreement with experiment). An object whose whole value is measured only fails part 3 of the checker test |
| `b2_evidence` | For B2 cases only: the two sources required in section 4 |
| `tractability` | The four conditions of section 8, each yes, no, or unknown |
| `bottleneck` | `proof search`, `specification`, or `model fidelity` |
| `verification` | Stage-3 label |
| `retrieved` | Date |

## 8. Tractability tags

Tags, not filters. A statement is easy for current AI provers to the extent that:

1. **Fixed statement.** It is given in formal terms and is not itself in question.
2. **Cheap sound verifier.** A proof or construction can be checked automatically at far lower cost than producing it.
3. **Checkable decomposition.** Some proof factors into subgoals that are each formally stated, individually checkable, and within reach of known techniques.
4. **Budget.** The compute needed, roughly the number of subgoals divided by per-subgoal success probability, is available.

## 9. Defaults awaiting confirmation

1. The closed-result cutoff of 1 January 2023 (section 3.4).
2. Exclusion of statements with no deployment path (section 4).
3. The operational definition of "significant bottleneck" (section 4, B2).
4. The demand-side lists and the taxonomy granularity (section 5).
5. Whether the leads pass decides which nodes receive the full category search (stage 1B currently requires it for every `in` node).
6. Ranking `exact` checks above checks `through a model` (section 3.5). The priority order among kinds of target is agreed.
7. The membership of the `IND` and `INF` lists (section 5). Adding the two lists is agreed; which nodes they contain is the coordinator's first draft.

## 10. Rules

- **R1. Nothing from memory.** Every field traces to a retrieved source with a URL and date. Background knowledge may guide a query; it is never an entry.
- **R2. No agent-formulated statements.** If the literature lacks a statement that seems natural, record it in `gaps/unformulated.md` with the reasoning. It does not enter the list. The only exception is a near-formal target (section 2): the object and property must be the source's, the agent supplies only a class, threshold, or measure, and the record shows the source wording, the formalisation, and each choice. `LIST.md` reports source-stated and near-formal entries separately.
- **R3. Check numbers against primary text.** Fetch tools that summarise pages can alter formulas and figures. Any number or formula in a record is checked against the source's own text.
- **R4. Report conflicts.** Where sources disagree, record both.
- **R5. Separate originator claims from independent confirmation**, especially for results announced by AI labs.
- **R6. Do not rank by headline dollar figures.** Use the value proxy of section 3.3.
- **R7. Unsourced does not mean absent.** A node or category the search did not reach is marked `not searched`, so it stays visible. The same holds for a lead that was not followed.
- **R8. Leads are not entries.** A lead may come from any retrievable source, including an informal one, because it only steers a search. Nothing a lead says enters a statement record until the search has retrieved it from a source that meets R1 and R3. A statement paraphrased in a review is a lead to the paper that states it.

## 11. Directory layout

```
specs.md                this file
STATUS.md               what has been run, what the files hold, what is next
partial_work.md         the earlier pass and how it screens (historical)
backups/                dated archives of the repo
prior/                  earlier report and raw notes
taxonomies/             raw taxonomies as retrieved
stage1/nodes.csv
stage1/scopes/           one scope file per leads agent
stage1/categories.csv
stage1/categories.md     readable view of categories.csv
leads/<scope>.md         lead records, per node group or category
stage2/<category_id>.md
gaps/unformulated.md
out_of_scope.md
LIST.md
```