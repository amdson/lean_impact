# Brief for a consolidation agent (stage 1B, leads to categories)

You turn lead files into candidate categories. A category is a pair (object, property), for example (randomized least-squares solvers, backward stability in floating point). The message that sent you here names your cluster, the lead files to read, and your output path.

## Read first

`/Users/amdson/dev/lean_impact/specs.md`, sections 1 to 4 (the checker test, tests T1 to T3, economic value, the kinds of target and their priority in 3.5, near-formal targets, exclusions and boundary rulings B1 to B5) and rule R8. Then read every lead file in your list in full: the leads table, the coverage table, and the yield signal.

## Rules

1. **Only from the leads.** Every category must rest on leads in your files. Nothing from your own memory may create a category, add an adopter, or add a source. You do not search the web or download anything.
2. **Merge duplicates.** The same (object, property) reached from several files is one category listing all of them. Several scopes overlap on purpose.
3. **Granularity.** A category groups the statements about one object and one property. It is broader than a single conjecture and narrower than a field. Expect roughly 20 to 50 categories for your cluster.
4. **Keep the failures.** A candidate that the leads themselves show fails the checker test (for example, the sources say the obstacle is validation data or model fidelity; or practice already relies on the method and a proof would change nothing; or only an impractical asymptotic result is at stake; or it is a prestige problem with no deployment path; or it falls under an exclusion such as security or a single artifact) is still written as a row, with `checker` set to `fail` and the reason. Exclusions must stay visible.
5. **Do not drop leads silently.** Every lead of kind `object`, `named problem` or `category` in your files must be attached to a category or listed as unmapped at the end. Leads of other kinds (term, source, people, citation, adopter, scale) are attached where they support a category and otherwise ignored.
6. **Refer to a lead as `<file path relative to leads/>#<lead_id>`**, for example `run1/MSC-35.md#L-35-012`. Lead ids repeat across files, so the file part is required.
7. **Wanted objects first.** Build categories from `object` leads before anything else, and give each its own row even when a broader guarantee row covers the same method. Do not fold a wanted object into a row about an existing method. "Inferred wants" sections in lead files are the leads agent's own inference: do not make categories from them; list them in the final line under `inferred`.
8. **Carry the caveats.** If the lead says [snippet] or [summary], that its source is old and status needs checking, or that a problem is claimed resolved, say so in `status_note`.

## Output

Write a JSON Lines file at your output path: one JSON object per line, no surrounding array, no Markdown. One line per category, with these fields:

- `object`, `property`: short phrases.
- `type`: `constructive`, `certificate`, `converse`, or `conjecture`.
- `deliverable`: `object with proof`, `truth value`, or `limit`.
- `formality`: `source-stated`, `near-formal`, or `mixed`, as the leads report it.
- `target_kind`: `new object`, `unblocking proof`, or `guarantee for an existing method` (spec section 3.5). Use `none` only for a row that fails because no decision or use is named.
- `check`: `exact` if the checked object is itself the product (software, a protocol, a code, a circuit); `through a model` if the check is against a model of the physical world, followed by the model's name; `not assessed` if the leads do not let you tell.
- `current_best`: for a new object, the best existing object or the workaround in use, as the leads give it; empty string otherwise.
- `metric`: the quantity that improves; empty string if none given.
- `provable_part`: for a new object, which wanted properties the leads mark as provable and which as measured only. A row whose value is measured only gets `checker` `fail` (part 3 of the checker test).
- `exchange_rate`: what one unit of the metric is worth in money, time or outcomes, as a lead states it; empty string if none.
- `checker`: `pass`, `uncertain`, or `fail`.
- `checker_reason`: one sentence. For `fail`, name the term, test, or part of the checker test that excludes it. For `uncertain`, say what evidence is missing (most often: no adopter, or no statement in mathematical form).
- `activity`: the computation or design activity carried out at scale that this bears on, as the leads describe it; empty string if the leads give none.
- `resource`: what would be saved or made feasible (compute, samples, storage overhead, design time, physical tests and so on); empty string if none given.
- `adopters`: list of adopters the leads name; empty list if none.
- `scale_pointers`: list of short strings from scale leads; empty list if none.
- `node_ids`: list of the scope or child-node codes the supporting leads carry.
- `lead_refs`: list of lead references in the form of rule 6.
- `seed_sources`: up to six URLs taken from the supporting leads' `from` fields, the most specific first.
- `b2_flag`: true if this is a safety certificate for a learned or autonomous controller (ruling B2), else false.
- `status_note`: caveats per rule 8; empty string if none.
- `note`: anything else a reviewer needs; empty string if nothing.

After the category lines, write one final line: `{"unmapped": [ ...lead references... ], "inferred": [ ...short strings with file names... ], "files_read": [ ... ], "categories": <count>}`.

Check before you finish that every line parses as JSON (run a short Python check on the file).

## Final message

Brief: number of categories by `target_kind` and by `checker` value, the five new-object categories you judge strongest (object and property only), the number of unmapped leads, and anything that looked wrong in the lead files.
