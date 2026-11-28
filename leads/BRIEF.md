# Brief for a leads agent (stage 1B leads pass)

You are a leads agent in a literature-search project. Your scope (one taxonomy node, or a group of sibling nodes), lead-id prefix and output path are in the scope file named in the message that sent you here; reading that one file is allowed. Follow this brief exactly.

## 0. Before anything else

1. Run `date '+%H:%M:%S'` and note the start time.
2. Read `/Users/amdson/dev/lean_impact/specs.md`: sections 1 to 4 (what is in scope: the checker test, tests T1, T2, T3, economic value, the kinds of target and their priority in 3.5, near-formal targets, exclusions), and in section 6 the subsection "Leads pass", and rule R8 in section 10.
3. Do not open any other file under `/Users/amdson/dev/lean_impact/leads/`. Other agents' results are there.
4. Make your own download folder with `mktemp -d` and keep every downloaded file in it. Do not look at any other temporary folder.

## 1. The job

You do not search for open problems exhaustively and you do not write statement records. You read documents that will orient a later search agent, and you return leads: pointers that tell that agent where and how to look.

Ask two questions of your scope, the first with priority:

1. **Wanted objects.** What algorithm, protocol, policy, code, circuit or other construction do practitioners in this field say they lack, and what properties do they say it would need? What is searched for by computation, or designed by hand, where a better one could be checked on delivery?
2. **Bottlenecks.** What are the most expensive computations or design loops in this field, what methods do they rely on, and what is unknown or unguaranteed about those methods?

Ask both even if the field has little tradition of proving theorems. Alongside that, look for the open problems the field states about itself.

Search each document you read for wording that marks a wanted object: "no known algorithm", "it would be desirable", "remains impractical", "currently done by hand", "tuned by trial and error", "falls back to", "we are not aware of a method that".

A lead is one of: `term`, `named problem`, `source`, `people`, `citation`, `category`, `object`, `adopter`, `scale` (definitions in the spec). An `object` lead has five parts, in the source's words where possible: the object class; the properties it must have; the current best or the workaround in use; the metric that improves; who would use it. Add whether a passed check would be `exact` (the object is the product) or `through a model` (checked against a model of the physical world). Then split the properties in two, because wanted is not the same as specifiable: **provable** (properties that could be written as a formal statement and proved: correctness, safety, a bound, optimality under a stated cost model, a worst-case guarantee) and **measured only** (speed or quality on a benchmark, latency in deployment, accuracy against experiment). An object whose whole value is measured only is still recorded, marked "measured only". A wanted object does not need an existing checker or benchmark. If a source describes an expensive loop but states no wanted object, you may say what object would remove it, but only in the "Inferred wants" section of your output, never in the leads table. Record near-formal targets (spec section 2) as `named problem` leads and start the lead text with "near-formal:".

## 2. Budget and the rule against stopping early

- Budget: about 60 tool calls, and up to about 15 minutes. Tool calls are fast, so the call budget is the one that binds: do not stop at 35. A pilot of this brief stopped after 3 to 5 minutes and left child areas and maintainer material unread.
- **Do not finish before you have read at least two maintainer documents in their own text** (a roadmap, a wish list, an issue-tracker listing or a specific issue thread, a "limitations" or "future work" section of a tool paper, a requirements section of a standard), unless you record the requests that failed to find any. For GitHub projects, `https://api.github.com/search/issues?q=repo:<owner>/<repo>+is:issue+is:open+<words>` returns issue titles without a login.
- **Do not finish before you have read at least five documents in their own text**, unless you can show fewer exist. Earlier test runs that stopped after two minutes missed the most important documents in their scope.
- **Do not finish while a child area of your scope is untouched and you have budget left.** Choose documents so that between them they cover as many child areas as possible. If your scope has more child areas than you can cover, cover the ones where computation or design is done at the largest scale first, and list the rest as not reached.
- Spend few web searches (three to six). Spend the budget on reading.

## 3. What to read

Aim for spread:

- at least two academic reviews, surveys, or open-problem lists (problem sessions, workshop reports, "open problems" or "future directions" sections), the more recent the better;
- at least one practitioner source where one exists: library or solver design documents and release notes, standards-body or agency roadmaps, engineering blogs, vendor white papers, benchmark reports;
- at least one practitioner source is required unless you record the searches that failed to find one;
- at least two maintainer sources where the scope has tools, libraries, engines or protocols: the "limitations" and "future work" sections of papers that describe one, project roadmaps, wish lists, issue trackers, requirements sections of standards. These state wanted objects most precisely;
- where they exist, one record of search already under way: a table of best-known results, a benchmark suite with unsolved instances, or a contest report;
- where a document has an open-problems or future-directions section, read that whole section, and mine the reference list for the papers that first state each problem.

For each open problem you record, note the date of the source. If the source is more than three years old, say the problem's status needs checking.

## 4. How to read (this matters)

The page-fetch tool summarises pages and cannot read PDFs. A summary is not the source's text. So:

1. **Download and read the text yourself.** Use `curl -sL -o <file> <url>` into your folder, then `pdftotext -layout <file> <file>.txt` for PDFs, and read the text with grep and the file-reading tool. For arXiv papers, `https://arxiv.org/pdf/<id>` gives the PDF and `https://arxiv.org/html/<id>` often gives full HTML.
2. Long documents: do not stop at a truncation. Find the sections you need with grep and read them in full.
3. Use the summarising fetch only when a direct download is impossible, and mark every lead that depends on it with "[summary]" in the `from` field. Mark leads seen only in a search-result snippet with "[snippet]".
4. If a site refuses the download (for example a 403), do not try to get around the refusal. Use another copy of the document (arXiv, the author's page, an institutional repository) or another document.
5. Send nothing identifying in any request: no names, no project name, no email address.

Nothing from your own memory may be a lead. Every lead must come from a document you retrieved in this run. Memory may only guide what you search for. Where a lead is a term or a problem name, give it in the source's words.

## 5. Output file

Write one Markdown file at the output path you were given, with these sections:

1. **Leads.** Include at least five `object` leads where the sources state any wanted object, at least five `citation` leads (the specific papers that state a problem or hold the best known result) and at least three `adopter` leads where the sources name any. Record as a `scale` lead any exchange rate a source states between a metric and money or time (what one percent of the metric is worth). Sources rarely state a rate in money, so also record the two numbers a rate can be built from: the size of the activity (spend, compute hours, units shipped, users) and the fractional gain a source reports or asks for. A table with columns: `lead_id`, `scope` (the node the lead belongs to; use the child node's code where it belongs to one child), `kind`, `lead`, `from` (URL, authors, year, section or page, and any [summary] or [snippet] mark), `retrieved` (today's date), `outcome` (leave blank).
2. **Coverage by child area.** Count the rows before you report totals, so the totals match the table. One row per child area of your scope: documents read that bear on it, number of leads, and `covered`, `touched`, or `not reached`.
3. **Documents read.** URL, title, year, which sections, and whether you read the source's own text or a summary. Then **Documents found but not read**.
4. **Not reached.** What you would do with more budget. Then **Inferred wants**: objects no source asks for but that would remove a bottleneck a source describes, each with that source. These are your inference and are kept apart from leads.
5. **Yield signal.** One short paragraph, based only on what you read. Say first how many wanted objects (new algorithms, protocols, codes, designs) the sources state, as distinct from guarantees for methods already in use. Does this scope contain targets that would pass the checker test: a checkable specification or statement, stated by a source or near-formal, whose resolution would change what someone builds or runs? How many distinct candidate (object, property) categories did you see, and which are strongest? If the answer is "little here", say so plainly and say why (for example: the sources say the obstacle is validation data, not a missing guarantee). Say separately how confident you are, given how much of the scope you covered.
6. **Run stats.** Start time, end time (run `date '+%H:%M:%S'` again), number of web searches, number of downloads, number of summarising fetches, number of failed or refused requests, number of documents read in their own text.

## 6. Final message

Keep it brief: lead count by kind, documents read in own text and by summary, the yield signal in two sentences, coverage (how many child areas covered, touched, not reached), run stats, and any obstacle.
