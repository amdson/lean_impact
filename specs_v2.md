# Search specification, version 2: a topic tree with result leaves, value leaves, and links

Version 2.7, 27 November 2026. Status: structure agreed with the user in conversation; section 9 lists what is still to be decided. Version 2.2 was a full rewrite in terms of a tree of topics with two kinds of leaf. Version 2.7 makes linking free association over the tree, with a pass log and a backstop for coverage (section 6). Version 2.6 puts the tree under one taxonomy by field of knowledge and adds tags (5.6a). Version 2.5 adds remarks on nodes (5.7). Version 2.4 separates the coordinator's loop (5.1) from the brief for a single visit (5.1a). Version 2.3 records the import of version 1 material (section 5.6) and stores the data as csv files with generated views.

This file stands alone. It replaces the search process of `specs.md` (version 1.4), whose outputs stay on file. `STATUS.md` says what has been run.

## 1. Question

Where would a mathematical result that a machine can check be the decisive missing piece for something of very high value?

Version 1 asked which results people already say they want, and found mostly small things (section 8). Version 2 collects results and valuable things separately, field by field, and looks for links between them afterwards.

## 2. Structure

The state of the search is a tree.

| Element | What it is |
|---|---|
| **Topic node** | A field or part of a field. Visiting it may spawn child topics and leaves. |
| **Result leaf** | A potential result: a mathematical statement a machine could check. |
| **Value leaf** | A potential source of value: something a computed or designed object would make possible or much cheaper. |
| **Link** | A candidate: one result leaf joined to one value leaf, usually from different branches. Links are made in a later phase and are the output of the search. |

Leaves are collected without regard to whether they will link to anything. All judgement about fit belongs to the linking phase.

## 3. What sources are for

The coordinating model already knows most of the relevant material but cannot bring it to mind on demand. Sources are read to **elicit** ideas, field by field, so that most options have demonstrably been considered. They are not read to restrict the search to what is in print.

So a leaf does not need to appear in a source. Each leaf records the source that prompted it and one mark:

- `in source`: the source states it.
- `own`: the coordinating model or an agent thought of it while reading.

Both are equally admissible. The mark tells a later reader what to check.

## 4. Leaves

### 4.1 Result leaves

**Criterion.** A mathematical statement that a machine could check. It may be proven, partly proven or open, in any field.

- A wanted object counts: a code, algorithm, protocol or construction is the statement "there exists an X with property P", which is checkable once X is exhibited.
- "Could check" means in principle. The statement may still need a class of inputs or a threshold chosen before it is fully formal.

**Record**

- `id`, parent topic, plain-language statement.
- `status`: proven, partial, or open. A proven result shows that its type is deliverable and can be carried to another field. An open one is itself a possible target.
- `type` (optional): the general kind of result it is an instance of, stated so it can apply outside its home field. Examples: a local rule that guarantees a global property; a map of a solid that provably never folds; a construction whose error falls exponentially with redundancy. Written when it helps; there is no fixed vocabulary.
- Prompting source, and the mark `in source` or `own`.

### 4.2 Value leaves

**Criterion.** Something of high value that a computed or designed object would make possible or much cheaper. It may be an existing costly activity or a capability that does not work yet. Speculative ones are in scope.

**Record**

- `id`, parent topic, plain-language description, and who wants it.
- `state`: works at cost, works at toy scale, stalled, or abandoned.
- `worth`: an order of magnitude with a source, or `speculative` with one sentence of reasoning.
- `model`: `designed` if the system is built to obey a specified model (software, a code, a protocol, a control law, a programmed molecule), or `fitted` if the model is calibrated to measurements.
- `obstacles`: what stops it, each marked `in source` or `own`.
- `practice`: what testing, tuning or measurement already achieves.
- Prompting source.

### 4.3 Exclusions

Cryptography, privacy and security are out, unless the benefit would exist in a world with no attackers and no distrust.

## 5. The search

### 5.1 The coordinator's loop

The coordinator is the coordinating model. It owns the csv files; no worker writes to them.

1. **Pick** the next topics to visit and set each row to `open`.
2. **Dispatch** one worker per topic with the inputs of section 5.1a. A worker is an agent, or the coordinator itself.
3. **Close** each returned visit: read the note file, drop leaves that duplicate existing ones, give the rest ids, append them to `results.csv` and `values.csv`, append proposed child topics to `topics.csv` as `queued`, copy the note's impressions to `remarks.csv`, and set the row to `visited` or `saturated` with its counts.
4. **Rebuild** by running `check.py`, `make_views.py` and `build_viewer.py`.
5. **Checkpoint** after about ten visits: run linking passes (section 6) over what is new.

A topic is not visited below depth five.

### 5.1a One visit: what a single worker does

One worker visits exactly one topic and writes exactly one file, `v2/notes/<topic id>.md`. This section is the worker's brief.

**Inputs the worker is given**

- The topic id, its title, and the titles of its parent and siblings (so it knows what is covered elsewhere).
- Sections 3 and 4 of this file: what sources are for, and the criteria for the two kinds of leaf.
- The leaves already held for this topic, so it does not repeat them.
- The path of the topic's version 1 leads file, if there is one.
- The note template below.

**Steps**

1. **Write down what you already know, before any search.** A paragraph on what this field builds, runs or designs, and where its money or welfare lies. Then every value leaf and result leaf you can think of unaided. Mark these `own`, with source `prior`.
2. **Search for the field's own account of itself.** Run three to five searches. Aim at surveys, roadmaps, "open problems" and "grand challenges" articles, and the future-work sections of the main tools' papers.
3. **Search for what has been tried and has not worked.** Run two or three more searches aimed at stalled or abandoned capabilities: post-mortems, articles on why something has not scaled, promised technologies that did not arrive. This step exists because value leaves are the scarce side.
4. **Read four to six sources**, chosen for breadth over the topic. If a version 1 leads file exists, read it first and count it as one source.
5. **After each source, add leaves.** For each thing the source states or brings to mind, write a value leaf or a result leaf in the template. Mark it `in source` if the source states it and `own` if you thought of it while reading. Then record how many new leaves that source produced.
6. **Stop reading** when two sources in a row produce no new leaf, or after eight sources.
7. **Ask the three prompting questions** once, at the end, and add any leaves they produce:
   - What here is done by rule of thumb, safety margin or trial and error that could be a theorem or a construction?
   - What would this field do if some computation were a thousand times cheaper, or some design were guaranteed correct?
   - What has this field given up on?
8. **Propose child topics**, at most five, only where part of the topic is too large or too different to have been covered in this visit. Give one line of reason for each.
9. **Write link hints**: any pairing of a result with a value, from this topic or elsewhere, that occurred to you. One line each. Do not evaluate them.
10. **Write your impressions** in free text: what seems important, trends, surprises. The coordinator copies them to the topic's remarks.
11. **State what you did not cover** and whether you judge the topic `visited` (more to find) or `saturated` (nothing further expected).

**What the worker does not do**

- It does not write to any file other than its note.
- It does not visit other topics, start other agents, or grade anything.
- It does not check whether a result is open or solved beyond what its sources happen to say. Status checks belong to the linking phase.
- It does not leave out a leaf because it seems low in value or already known. Filtering belongs to the linking phase.
- It does not include cryptography, privacy or security (section 4.3).

**Note template**

```
# <topic id>: <topic title>

## Before reading
<paragraph: what the field builds, runs or designs, and where its value lies>

## Sources
- S1 | <link> | <one line on what it covers> | new leaves: <n>
- S2 | ...

## Value leaves
### V: <plain description of the capability>
- wants: <who>
- state: works at cost | works at toy scale | stalled | abandoned
- worth: <order of magnitude with source, or "speculative:" and one sentence>
- model: designed | fitted
- obstacles: <what stops it>
- practice: <what testing, tuning or measurement achieves today>
- mark: in source | own
- source: S<n> | prior

## Result leaves
### R: <plain statement a machine could check>
- status: proven | partial | open | unknown
- mark: in source | own
- source: S<n> | prior

## Link hints
- <result> with <value>: <one line>

## Child topics
- <title> | <reason>

## Impressions
<free text: what seems important in this field, trends, surprises, where value and mathematics seem to meet or miss>

## Not covered
<what was left out, and the verdict: visited or saturated>
```

**Size.** A visit is expected to give 5 to 15 value leaves and 10 to 30 result leaves. Fewer is acceptable if the topic is thin; the note says so.

### 5.2 Files

```
v2/
  topics.csv       one row per topic node
  results.csv      result leaves
  values.csv       value leaves
  links.csv        candidates, with gate results
  remarks.csv      free-text remarks attached to any node (section 5.7)
  link_passes.csv  log of linking passes (section 6.2)
  notes/<id>.md    one file per visited topic
  log.md           one line per session, appended
  check.py         tests the invariants of 5.4
  make_views.py    writes topics.md, results.md, values.md, links.md for reading
  build_viewer.py  writes viewer.html: the topic tree only; expanding a topic shows all that is held for it
  import_v1.py     the one-off import of section 5.6 (not to be rerun)
  restructure_taxonomy.py   the one-off re-parenting of section 5.6a (not to be rerun)
  deep/            one file per deep-checked link
```

**`topics.csv` columns:** `id`, `parent`, `topic`, `depth`, `status`, `tags`, `sources_read`, `result_leaves`, `value_leaves`, `last_visit`, `note`.

**Topic status:** `imported` (read under version 1; leaves imported; not yet visited under this procedure), `queued` (not yet visited), `open` (being visited now), `visited` (done; child topics proposed), `saturated` (done; nothing further expected), `dropped` (out of scope, with the reason in `note`).

**Note file format:** the template in section 5.1a.

### 5.3 State during a visit

- Each worker has exactly one topic, and that topic's row is `open`.
- Only that topic's note file is written. The csv files are not touched.
- The worker returns when its note file is complete. The coordinator then closes the visit (section 5.1, step 3). Several workers may run at once, since each writes only its own note.
- If a visit is interrupted, the row stays `open` and the note holds what was read so far. That row is the one to resume.

### 5.4 State between visits

These hold whenever no visit is in progress, and `check.py` tests them:

- No row is `open`.
- Every `visited` or `saturated` row has a note file, and every note file has a row.
- Every leaf in a note is in `results.csv` or `values.csv`, and every leaf there names an existing topic.
- Every child topic proposed in a note is a row in `topics.csv`.
- The counts in `topics.csv` match the notes.
- Every link names one existing result leaf and one existing value leaf.

`STATUS.md` records the date of the last checkpoint and the number of topics in each status.

### 5.5 Who does what

| Work | Who |
|---|---|
| Seed list; a pilot of about ten visits | Coordinating model |
| Further visits in bulk | Agents, one topic each, confirmed with the user first and after a side-by-side comparison on one topic |
| Checkpoints: types, linking, gates | Coordinating model |
| Deep check | To be decided |

### 5.6 Import from version 1

Done on 27 November 2026 by `v2/import_v1.py`.

- **Topics.** The 129 scopes of version 1 become topics with the status `imported`. They were first placed under seven groups taken from version 1's sources and were re-parented under the taxonomy of section 5.6a the same day. A topic moves to `visited` only after a visit under section 5.1a; its version 1 leads file is a source for that visit.
- **Result leaves (332).** The 281 version 1 categories that passed its checker test, with their plain titles; the 40 derived targets; the 11 second-track targets. Version 1 leaves are marked `in source (version 1 lead, unverified)`; the others are `own`. Each keeps its version 1 label and the empirical-practice judgement in its note.
- **Value leaves (19).** The 8 area briefs and the 11 second-track capabilities.
- **Links (11).** The second-track candidates, graded by the user on 27 November 2026 (6 strong, 3 maybe, 2 no), with the user's comment on each. They calibrate the grades.
- **Not imported.** The 974 version 1 categories marked uncertain and the 686 that failed stay in `stage1/categories.csv`. The second-track candidate on computing with encrypted data is excluded by section 4.3.

### 5.6a The taxonomy and tags

The tree is a single taxonomy by **field of knowledge**. Nothing in its structure expresses intent, side, or whether a thing exists yet; those are tags or leaf fields.

- **Depth one, 12 fields**, adapted from the OECD fields of science and technology: mathematics; computing and information; physical sciences; chemistry and materials; earth and environmental sciences; life sciences; medicine and health; agriculture and food; engineering and technology; economics, finance and management; law, government and society; humanities and arts (marked `dropped`, kept for completeness).
- **Depth two, 70 subfields.** 41 hold version 1 topics; the other 29 had none before topics were added from memory.
- **Depth three, 560 topics:** the 129 version 1 topics, and 431 added from memory by the coordinating model on 27 November 2026 (`v2/add_topics.py`) so that every subfield is populated. The added ones are `queued` and their `note` says they came from memory, not from a source.
- **On the version 1 topics.** An industry sits under the field that studies it: electricity grids under electrical power, chip design under electronics, payments under finance.
- A visit to a subfield with topics below it proposes only child topics that are missing.

**Tags** are free labels on a topic or a leaf, in a `tags` column, separated by semicolons. One is defined so far:

- `speculative`: the thing does not exist yet or works only at toy scale. Set on a value leaf whose state is toy scale, stalled or abandoned, and on topics that are about such things.

### 5.7 Remarks

Any node can carry free-text remarks: what seems important, trends, impressions, reasons for a decision. They are for both human and model readers and are not parsed for meaning.

- They live in `v2/remarks.csv` with the columns `node`, `date`, `author`, `text`. The file is appended to and entries are not edited; a changed view is a new entry.
- `node` is a topic id, a leaf id, a link id, or `ROOT` for remarks on the whole search.
- `author` is `user`, `coordinator`, or `worker`.
- The viewer shows a node's remarks first when it is expanded, and the `ROOT` remarks at the top of the page.
- A worker's impressions section (section 5.1a) becomes a remark on its topic when the visit is closed.
- The existing `note` column of a topic row is different: it holds provenance and the reason for a drop.

## 6. The linking phase

A link joins one result leaf to one value leaf and states a target: what would be proved or constructed, and what the value leaf could then do.

### 6.1 How links are made

Links are made by **free association over the tree**. The coordinating model reads a slice of the tree and writes whatever links come to mind. No method is prescribed for the association itself. The structure below exists only so that every part of the tree gets read.

- **A pass** reads one slice: its leaves, tags and remarks. It may write links, new leaves that a link needs (most links create their own result leaf), new value leaves that a result suggests, and remarks.
- **While the whole tree fits in one reading**, a pass reads all of it.
- **When it no longer fits**, every pass carries all the value leaves in short form and one field's result leaves in full, so the passes rotate through the fields. Extra passes pair two subfields that are far apart, chosen freely.
- **Link hints** written by workers during visits are read in the pass that covers their topic.
- **Result types are optional.** A `type` is written on a result leaf when naming it helps carry the result to another field. It is not required and there is no fixed vocabulary.

### 6.2 Covering the bases

- **Pass log.** `v2/link_passes.csv` records each pass: date, what was read, and how many links and leaves it produced. A field whose result leaves have never been in a pass is visible there.
- **Backstop for value leaves.** After a round of passes, every value leaf that has neither a link nor a remark explaining why not gets one deliberate look, obstacle by obstacle: is this obstacle a matter of design or mathematics, and if so what would be proved or constructed?
- **Reasons for no link** are written as a remark on the value leaf, in one line. Pairs that were never plausible are not recorded.

### 6.3 Checking a link

After a link is written it is checked against the gates below, and the coordinating model proposes a grade. The user sets the final grade. From the user's grades of the first eleven links: a `speculative` value leaf is not penalised for being speculative; a realistic path to the result counts in a link's favour, so a link notes whether its kind of result has been achieved elsewhere; obstacles that are bound by laboratory experiment or by getting parties to coordinate count against it.

**Gates, cheapest first**

| Gate | Question | Passes when |
|---|---|---|
| G1. Designed model | Would an exact result about the model carry over to the real thing? | The value leaf is `designed`, or uses a named standard model that practitioners treat as exact |
| G2. Attribution | Is this type of result really what is missing, and not physics, data or adoption? | Argued in one or two sentences, marked `in source` or `own` |
| G3. Empirical substitute | Can testing, tuning or measurement deliver most of the value anyway? | No. Cases where a proof is itself the product (certification, exhaustive assurance) pass |
| G4. Worth | If it worked, how much would it matter? | Taken from the value leaf; recorded, never sufficient alone |
| G5. Status and crowding | Is the target open, and who is working on it? | One web search: open and quiet, open and active, partly covered, or done |

**Record for each link:** result leaf id, value leaf id, the target in one or two sentences, the outcome of each gate with its source or the words "my judgement", and a grade of `strong`, `maybe` or `no`.

**Deep check, for links graded `strong`**

1. Read the sources and confirm they say what the records claim.
2. Establish open or solved from the papers, not from search summaries.
3. Record who tried what and where each attempt stops.
4. Write a near-formal statement.
5. State how hard it looks for current AI provers.

## 7. Rules

- **V1.** Every leaf and every gate outcome is marked `in source` (with a link) or `own`. An `own` idea is never presented as sourced. Search summaries count as weak sourcing and are labelled.
- **V2.** Leaves and targets may be formulated by us. This reverses the version 1 rule that statements must come from a source.
- **V3.** Worth may be speculative, and attribution may be argued.
- **V4.** Records are written without unexplained abbreviations.
- **V5.** Agent runs are confirmed with the user first, with a token estimate.
- **V6.** Version 2 outputs live under `v2/` and are not merged into `stage1/categories.csv`.

## 8. What changed from version 1, and why

- **Dropped: the requirement that every statement come from a source.** It restricted the search to ideas already in print.
- **Dropped: starting from stated wants.** People ask for increments to what they already do. Version 1 produced 1,941 categories, 253 of which passed its tests; on review about 95% had limited impact or were already served by empirical practice.
- **Changed: what coverage means.** Version 1 visited every node of published taxonomies looking for stated problems. Version 2 visits a tree of topics to elicit leaves, and the tree's ledger shows what has been considered.
- **Kept:** machine-checkability; the difference between an exact check and a check through a model (gate G1); the empirical-substitute test (gate G3); the preference for new objects.
- **Added:** value leaves that do not work yet, and links formed after collection.
- **Evidence for the change.** Twelve candidates made by hand on 27 November 2026 (`derived/second_track.md`, `derived/second_track_part2.md`) were judged by the user to be much closer to what is wanted than the version 1 shortlist. They are the worked examples of a link until replaced. One of them, computing on encrypted data, is excluded by section 4.3.

## 9. Still to be decided

1. **The pilot topics** for the first visits. Proposed: distribution grids (`IND-20`), geometry and meshing kernels (`INF-09`), and emerging hardware technologies (`ACM-emerging-technologies`), since each holds a link graded strong or a self-assembly candidate.
3. **The order of visits.** Kept informally at the user's request; there is no priority field.
4. **Who runs the deep check**, and at what cost.
