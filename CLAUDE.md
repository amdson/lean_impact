# lean_impact

A search for mathematically well-defined, machine-checkable targets that AI provers could hit and that would have large economic or quality-of-life value. The owner runs it, often from a phone, and grades what it produces.

## What the owner wants

- **New objects over guarantees.** A construction, algorithm, code, protocol or design rule that does not exist yet, more than a proof about something that already works.
- **Capabilities that do not work yet,** in systems designed to obey a specified model. Speculative worth is welcome. The model case is molecular self-assembly with a proved error rate.
- **A missing idea, not undone work.** Routine engineering and long but routine proof effort are not targets.
- **No cryptography, privacy or security,** unless the benefit would exist with no attackers and no distrust.
- **Do not require that a source names the gap.** Version 1 of this search did, and it produced narrow, incremental targets. Sources are read to bring ideas to mind, not to restrict the search to what is in print.
- **Ask before any run of more than three agents.** Usage is on a personal plan. Say how many agents and roughly how long.

## The current method: patch passes

The default task is a **patch pass**: read two or three notes in full, associate freely, run one search per idea, and write one file for the owner to grade. The procedure is `v2/briefs/patch_pass.md` and the worked example is `v2/patches/patch_01_fabrication_x_discrete.md`. Read both before starting.

If the owner says "run a patch" with no more detail, choose the pairing yourself, avoid pairings already in `v2/patches/`, and write the file. If they name fields, use those.

Every candidate written up in a patch goes into the tree as a link straight away, graded `maybe` as a proposal (see "Adding to the tree"). The owner reads links in bulk from the tree; when they grade, record the grade and their words on the link.

## Layout

- `specs_v2.md`: the specification of the version 2 process (topic tree, two kinds of leaf, links, gates). Sections 4 and 6 matter most. `specs.md` is version 1, kept for reference.
- `STATUS.md`: history of what has been run. `v2/log.md`: log of version 2 runs.
- `v2/`: the tree. The csv files are the data; everything else is generated or is a note.
  - `topics.csv`: about 640 topics in one taxonomy by field of knowledge (12 fields, 70 subfields, then topics).
  - `values.csv`: value leaves (valuable capabilities). `results.csv`: result leaves (verifiable mathematical statements, proven, partial or open). `links.csv`: pairings of a result with a value, each with a target and a grade.
  - `remarks.csv`: free-text remarks on any node; the remarks on `ROOT` hold the lessons of the search so far and are worth reading first.
  - `notes/`: what workers wrote, one file per subfield per pass (`*.value.md`, `*.value2.md`, `*.result.md`). These are the raw material for patches.
  - `patches/`: patch pass write-ups. `deep/`: checks of individual links. `briefs/`: instructions given to workers.
  - `links_article.md`: every link with its context, grouped by field, for the owner to grade in one read. Generated; never edit by hand.
  - `links_by_type.md`: every link under the kind of theorem it needs (12 types, 33 subtypes). The type is the `result_type` column of `links.csv`; names and theorem shapes are in `result_types.csv`. Give every new link a `result_type`. Generated.
  - `links_top.md`: the short read: links graded strong, then proposals rated high or mid-high by their proposer, each with a pointer to its patch file. Generated.
  - `viewer.html`: the whole tree as one page, built by `build_viewer.py`.
- `derived/second_track.md` and `derived/second_track_part2.md`: the candidates the owner graded strongest, and the four tests behind them.
- `stage1/`, `leads/`, `briefs/`, `gaps/`, `taxonomies/`: version 1 material. Read-only background.
- `backups/`: copies taken before each change to the csv files.

## Commands

```
python3 v2/check.py           # invariants; must print "all invariants hold"
python3 v2/make_views.py      # rebuilds topics.md, results.md, values.md, links.md, links_article.md, links_top.md, links_by_type.md
python3 v2/build_viewer.py    # rebuilds viewer.html
python3 v2/import_value_notes.py    # loads any new notes/*.value*.md into values.csv (safe to rerun)
python3 v2/import_result_notes.py   # loads any new notes/*.result.md into results.csv (safe to rerun)
```

Do not rerun `import_v1.py`, `restructure_taxonomy.py`, `link_pass1.py`, `link_pass2.py` or `link_pass3.py`. They are one-off and are kept as a record.

## Adding to the tree

- Copy the csv file to `backups/` first.
- New ids continue the existing series: values continue after the highest id in `values.csv`, links continue after the highest id in `links.csv`. For result leaves written for a link, use a short new prefix (patches use the `T-P` series; continue after the highest in `results.csv`) and say in `origin` where it came from.
- Every leaf needs a `topic` that exists in `topics.csv`, a `mark` (`in source` or `own`) and an `origin`.
- A link's `grade` is `strong`, `maybe` or `no`. Only the owner sets a final grade; write `proposed by ...` in `grade_by` otherwise, and put their words in `user_comment` when they give them.
- After any change: run `check.py`, `make_views.py` and `build_viewer.py`, and add a dated entry to `v2/log.md`.

## Checking a link

Instructions are in `v2/briefs/link_check.md`. The test is negative. A link is hurt only if the result is already solved, sources put the failure outside the designed model, testing or heuristics already get most of the benefit, or it is undone work. That nobody has asked for the result does not count against it. Run the cheap screen first: one search for "is this already done?".

## Web access in cloud sessions

- `WebFetch` does not work. Read pages with one plain `curl -sL <url>` per page, piped to a text extractor (`pdftotext` for PDFs).
- Only the hosts allowed in the `lean_impact` cloud environment open: arXiv (`arxiv.org/html/<id>`, `arxiv.org/pdf/<id>`, `export.arxiv.org`), Europe PMC full text (`www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`), Wikipedia, `www.osti.gov`, `drops.dagstuhl.de`, `hal.science`. Publisher sites return bot checks; do not try to get around them.
- The web-search allowance is 200 per turn, shared by all workers. Cap workers at four searches per unit and point them at the arXiv query interface (`export.arxiv.org/api/query`, requests about 20 seconds apart).
- Workers finish six units in 15 to 25 minutes whatever time is budgeted. For a longer run, send waves.
- Europe PMC full text of open-access papers, found through its search interface, was the best source for recent chemistry. arXiv html pages sometimes come back empty; use the pdf.
- Single-topic passes (note file `<topic id>.value2.md` or `<topic id>.result.md`) gave better-sourced leaves than whole-subfield passes.

## Writing for the owner

- Plain language; a reader outside the field should follow every sentence. Expand abbreviations.
- Lead with what was found. Say what was not verified, what was read in full and what was not.
- Report bad results as plainly as good ones.
- Keep new documents few. Do not write planning or analysis files unless asked.

## Finishing a session

Commit with a message that says what was run, and push, so the work reaches the repository. Do not rewrite history or force-push.
