# Status

Last updated 26 November 2026. The terms of the search are in `specs.md` (version 1.4). This file says what has been run, what each file holds, and what is next.

## Objective, as it now stands

Find well-defined targets that AI systems could hit with a machine-checked result, where hitting the target has a direct, explainable benefit in money or quality of life. Priority, in order (spec section 3.5):

1. **New objects.** An algorithm, protocol, policy, code, circuit or other construction that does not exist yet and would itself be used. The proof that it meets its specification is the check. No checker or benchmark needs to exist today.
2. **Unblocking proofs.** A proof that a named party says would change a specific decision.
3. **Guarantees for existing methods.** Only where the missing guarantee blocks adoption.

Demand counts as much as supply. The search starts from what is built, run and designed (industries, deployed software) as well as from the academic taxonomies.

## What has been done

| Stage | State | Where |
|---|---|---|
| 0. Terms | Done, version 1.4 | `specs.md` |
| 1A. Backbone | 1,033 nodes. MSC2020, ACM CCS 2012, arXiv and the Berkeley dwarfs were retrieved. The regulated domains, 18 industry nodes (`IND`) and 14 software-infrastructure nodes (`INF`) are spec-defined lists, drafted by hand. IEEE societies and SIAM activity groups were not retrieved. | `stage1/nodes.csv`, `stage1/build_nodes.py`, `taxonomies/README.md` |
| 1B. Leads pass, run 1 | 50 scopes read by Sonnet agents under the old brief, which asked only the bottleneck question. About 2,900 leads. | `leads/run1/`, scope files in `stage1/scopes/` |
| 1B. Consolidation 1 | 575 candidate categories from run 1, with a checker result each (64 pass, 326 uncertain, 185 fail). | `stage1/categories.csv`, readable view `stage1/categories.md` |
| 1B. Kind of target | Added to the 575 rows on 25 November 2026, provisionally (see caveats). | `stage1/classify_kinds.py` |
| 1B. Consolidation 2 | Done 26 November 2026: 608 categories from 34 of the 35 run 2 scopes, in six clusters, merged into the same file (1,183 rows in all). Run 2 rows have ids starting `R2-`. Possible duplicates are flagged by word overlap, not merged. Inferred wants are in `gaps/unformulated.md`. **Not consolidated:** drug discovery (`leads/run2/IND-07.md`). A first attempt at the physical-engineering cluster that included it was stopped by a safety classifier; at the user's direction the cluster was rerun without it and completed. | `stage1/categories_parts/run2-*.jsonl`, `stage1/merge_runs.py` |
| 1B. Leads pass, run 2 | Done 26 November 2026. 35 scopes (32 demand nodes; MSC 90, 93, 76) read by Sonnet agents under the object-first brief: a 5-scope pilot, then 30. About 1,740 leads, of which about 560 are `object` leads. The 30 later scopes also split each object's properties into provable and measured only, and suggested 164 neighbouring nodes missing from the `IND` and `INF` lists. Not yet consolidated; the counts are the agents' own. | `leads/run2/`, per-scope summary `leads/run2/_summary.csv` |
| 1B. Leads pass, run 3 | Done 26 November 2026. 40 scopes: 24 demand nodes added from neighbours the run 2 agents reported (IND:19-31, INF:15-25; the backbone now has 1,057 rows) and 16 groups of academic nodes. 2,093 leads, 663 of them `object` leads (agents' own counts). | `leads/run3/`, `leads/run3/_summary.csv`, `stage1/make_run3_scopes.py` |
| 1B. Consolidation 3 | Done 26 November 2026: 758 categories from 39 of the 40 run 3 scopes, merged into the same file (1,941 rows in all; ids starting `R3-`). **Not consolidated:** protein and biologics design (`leads/run3/IND-31.md`); the agent holding it was stopped by the model's safeguards (flagged as biology-adjacent) and it was not retried. | `stage1/categories_parts/run3-*.jsonl` |
| Bottleneck label | Done 26 November 2026 for the 253 passing rows of kinds 1 and 2: `idea` 48, `idea (thin)` 69, `proof effort` 34, `measured` 43, `engineering` 57, `closed` 2. Made by the coordinating model from the category rows alone; no source re-read. Rerun the script after any rerun of `merge_runs.py`, which rebuilds the file without these columns. | `stage1/classify_bottleneck.py`; columns `bottleneck`, `bottleneck_evidence` in `stage1/categories.csv` |
| Shortlist | Third draft, 26 November 2026: 17 targets (14 checked by one web search each, 3 unchecked), re-ranked by the coordinating model. Six picks of the second draft were dropped as solved, nearly solved or not a mathematical bottleneck. Statuses come from search summaries, not from the papers. The searches also changed 18 bottleneck labels (now `idea` 40, `closed` 8). Awaiting the user's adjustments. | `stage1/top20_draft.md`; earlier drafts `top20_draft_v1.md`, `top20_draft_v2.md` |
| Focused study: quantum simulation | Leads pass done 26 November 2026, at the user's request: four Sonnet scopes (electronic structure; strongly correlated methods; quantum algorithms; open systems and mixed quantum-classical dynamics), 216 leads, 53 of them `object` leads (agents' own counts). The scope files add three things to record: the record of attempts, what is possible in principle, and whether the target definition or the algorithm is missing. Not consolidated into `categories.csv`. | `leads/run4/QMS-01.md` to `QMS-04.md`; `stage1/scopes/QMS-0*.md` |
| Reading list | Regenerated 26 November 2026. All 281 entries in parts 1 to 7 carry a plain title and two or three sentences on what a result would mean, written by the coordinating model without re-reading sources; parts 1 and 2 also carry two sentences of background. | `stage1/reading_list.md`, built by `stage1/make_reading_list.py` from `stage1/context_notes.txt` and `stage1/implications_1.txt` to `implications_5.txt` |
| Spec version 2 | Drafted 27 November 2026, awaiting the user's review: a new process with two independently collected sides (mathematical achievement types; high-value capabilities including speculative ones) and a final matching step with five gates. Replaces the version 1 search process; version 1 outputs stay on file. Now version 2.3: a topic tree with result leaves, value leaves and links. Version 1 material was imported on 27 November 2026: 136 topics (all `imported`, none yet visited under the new procedure), 332 result leaves (none typed yet), 19 value leaves, 11 links with provisional grades. The tree was then re-parented under one taxonomy by field of knowledge: 12 fields, 70 subfields (29 of them empty and queued), and the 129 version 1 topics at depth three; a `tags` column was added. A further 431 depth-three topics were added from memory so every subfield is populated (642 topic nodes in all; none visited yet). `v2/check.py` passes. | `specs_v2.md`; `v2/` (csv files are the data; `topics.md`, `results.md`, `values.md`, `links.md` are generated views) |
| Area briefs | Started 27 November 2026: nine one-page briefs (three each for physics, chemistry, hardware; the imaging brief was later removed and an in-principle check added to the rest: two survive, three shrink, three drop) as context for a second, value-first round of derived targets. Written by the coordinating model from memory; no source read, figures unchecked. No candidates generated from them yet. | `briefs/README.md`, `briefs/physics/`, `briefs/chemistry/`, `briefs/hardware/` |
| Second track | 27 November 2026: capabilities that do not work yet, in systems designed to obey a specified model. Ten candidates written from memory against four tests, seven checked by one web search each; five pass, five fail. Worth statements are unsourced. | `derived/second_track.md`, `derived/second_track_part2.md` (seven more candidates found by moving a clean result type to a different application; five have a named obstacle of the right type) |
| Derived targets | Done 26 November 2026: 40 targets that no source states, written by the coordinating model across nine problem areas, each checked by one web search (summaries only). 21 look open, 11 partly covered, 4 done or blocked, 4 unchecked because the search missed. Kept apart from the category list. A ranking of the open ones is in the README. | `derived/README.md`, `derived/targets_part1.md`, `derived/targets_part2.md` |
| 1C, 2, 3 | Not started. | |

Earlier test rounds (`leads/*.md`, `leads/haiku-test/`, `leads/opus-test/`, `leads/sonnet-test/`, `leads/batch1/`) compared models and tuned the brief. Their leads are usable; their scopes are covered again by run 1.

## Caveats on what exists

- **Run 1 predates the object-first objective.** Its brief asked what is unguaranteed about existing methods. So the 575 rows lean towards kind 3, and new objects appear mostly where a source happened to state one.
- **Kind and check values for run 1 rows are provisional.** The kind was derived from the consolidation agents' `type` field (constructive, certificate, conjecture, converse), with five overrides by the coordinating model. `check` is `exact` by default for five clusters and `not assessed` for the three physical clusters. No source was re-read for either.
- **Nothing is verified.** Categories are judgments from leads. 51 of the 64 passes carry a status caveat (an old source, a snippet, or a claimed recent resolution). Several claimed resolutions are unrefereed 2026 preprints, some from AI systems (rule R5).
- **Duplicates.** 14 possible duplicate groups (35 rows) are flagged, not merged.
- **Lead ids repeat across files.** A lead reference needs its file path.
- **The `IND` and `INF` lists are a first draft** from the coordinating model's judgment, not from a published source, and are not complete.

## Gaps the first consolidation showed

No scope run so far targets these, and the 575 rows have little or nothing on them: grid operation, logistics and scheduling, chip manufacturing and device physics, arithmetic circuits and low-level code, compilers, robotics and estimation, finance, wireless systems, medical imaging, chemical and energy engineering, drug discovery, distributed and concurrent systems, fluid mechanics as its own scope. Protocols and policies (consensus, congestion control, storage and cache policies) appeared only through side mentions. Run 2 is aimed at all of these.

## Next steps, in order

1. **User adjusts the draft top 20** (`stage1/top20_draft.md`).
2. **Deep dive on the chosen 10 to 20**: source check, open-or-solved check, near-formal statement, value chain, tractability. This is stage 2 and 3 of the spec applied to the shortlist only, by the user's choice of depth over checking everything.
3. **Optional breadth still unrun:** the pure-mathematics classes, the Berkeley dwarfs, about 40 other academic nodes, and roughly 150 further neighbour nodes that run 2 and run 3 agents suggested. Scope files for these are not written.
4. **Housekeeping.** Duplicates are flagged by word overlap, not merged. The two biology-adjacent scopes (IND-07, IND-31) have leads but no categories. IEEE and SIAM lists were never retrieved. The 67 earlier entries in `partial_work.md` were not re-screened. `prior/` named in the spec does not exist.

## Decisions awaiting the user

See `specs.md` section 9. The newest are whether `exact` checks rank above checks `through a model`, and the membership of the `IND` and `INF` lists.

## Backups

`backups/2026-11-25_before-object-first-alignment.tar.gz` holds the repo as it was before the demand lists, the kind-of-target columns and this file were added (it already includes spec version 1.4 as first written).
