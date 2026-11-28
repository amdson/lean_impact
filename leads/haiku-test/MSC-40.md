# Leads: MSC 40 (Sequences, series, summability)

Scope: MSC:40 sibling group (40Axx to 40Jxx). Leads pass only; no statement records.

## 1. Lead records

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-40-001 | MSC:40 | term | "summability methods" / "summation methods for divergent series" | Chagas, Tenreiro Machado, Lopes, "Overview in Summabilities: Summation Methods for Divergent Series, Ramanujan Summation and Fractional Finite Sums", Mathematics 9(22):2963, 2021. Title and abstract via WebFetch summary of https://ideas.repec.org/a/gam/jmathe/v9y2021i22p2963-d683848.html | 2026-11-25 | |
| L-40-002 | MSC:40 | term | "smoothed sum"; "Ramanujan summation method" | Chagas et al. 2021, abstract (WebFetch summary of repec page; quoted fragment "Several summation methods listed, including the smoothed sum") | 2026-11-25 | |
| L-40-003 | MSC:40Axx / MSC:40 | category | (divergent series, existence of an associated algebraic constant via summation method) | Chagas et al. 2021, abstract: "It asks whether a divergent series can still have an associated algebraic constant" (summary fetch) | 2026-11-25 | |
| L-40-004 | MSC:40Gxx | term | "Richardson extrapolation" for series (rational-term or ratio-of-polynomials summands) | mpmath docs, "Sums, products, limits and extrapolation", section Summation -> nsum() -> Methods and Extrapolation -> richardson() (https://mpmath.org/doc/0.18/calculus/sums_limits.html; WebFetch summary, quoted) | 2026-11-25 | |
| L-40-005 | MSC:40Gxx | term | "Shanks transformation"; "Levin transformation"; "Euler-Maclaurin" method; "alternating" (Cohen-Villegas-Zagier) acceleration | mpmath docs, nsum() method list (WebFetch summary, quoted) | 2026-11-25 | |
| L-40-006 | MSC:40Gxx | named problem | "an algorithm that can efficiently sum any infinite series does not exist" (stated as a limit by mpmath docs; not a formal open problem) | mpmath docs, Summation -> nsum() (WebFetch summary, quoted) | 2026-11-25 | |
| L-40-007 | MSC:40Gxx | category | (Levin-type transformation, logarithmically convergent or alternating divergent series, reliability) | mpmath docs: Levin is "powerful but unreliable", "Attention: all a_k must be non-zero!" (WebFetch summary, quoted) | 2026-11-25 | |
| L-40-008 | MSC:40Gxx | category | (Richardson extrapolation, oscillating or non-convergent sequences) | mpmath docs: "Richardson extrapolation does not work for oscillating sequences" (WebFetch summary, quoted) | 2026-11-25 | |
| L-40-009 | MSC:40Gxx | citation | Cohen, Villegas, Zagier, convergence acceleration of alternating series (cited as the basis of mpmath's 'alternating' method) | mpmath docs, nsum() methods (WebFetch summary, quoted) | 2026-11-25 | |
| L-40-010 | MSC:40Axx | source | Chagas et al. 2021 reference list (Euler-Maclaurin, Ramanujan summation, fractional finite sums) | https://ideas.repec.org/a/gam/jmathe/v9y2021i22p2963-d683848.html; full text not retrieved (MDPI 403) | 2026-11-25 | |
| L-40-011 | MSC:40Cxx / MSC:40Dxx | source | Das, survey on summability matrices incl. "semi-regular" (non-regular) matrices and ideal convergence, 2021 | search snippet only (WebSearch result, not fetched) | 2026-11-25 | |
| L-40-012 | MSC:40Cxx | source | León-Saavedra, Listán-García, Romero de la Rosa, "Classical theorems through convergence methods", arXiv:2307.02237, math.FA, 2023; abstract says "new problems" emerge from sharp conditions | https://arxiv.org/abs/2307.02237 (WebFetch summary of abstract page; body not readable) | 2026-11-25 | |
| L-40-013 | MSC:40Bxx / MSC:40Cxx | term | "Orlicz-type theorems", "Korovkin-type approximation theorems", "Schur's Lemma for Multiplier series" (section headings of 2307.02237) | https://arxiv.org/pdf/2307.02237 outline only (PDF body unreadable; headings from PDF outline) | 2026-11-25 | |
| L-40-014 | MSC:40 | source | Brezinski and Redivo-Zaglia Fortran extrapolation library (classic collection) | search snippet only (WebSearch) | 2026-11-25 | |
| L-40-015 | MSC:40 | adopter | Users of numerical series summation in arbitrary-precision software (mpmath nsum, SymPy acceleration, PyPI "extrapolation" package) who choose a summation method per series; these packages are the places a method change would show | mpmath docs (WebFetch summary); SymPy and PyPI pages failed to load (see Documents read) | 2026-11-25 | |
| L-40-016 | MSC:40 | scale | none found in this run | n/a | 2026-11-25 | |

Note on dropped material: a search summary said the arXiv paper's "concluding remarks" flag "a property that has not been studied for general summability methods". The text was not retrieved (the PDF was unreadable and the abstract page does not include the body), so it is not recorded as a lead.

## 2. Documents read

| URL | Title | Sections | Full text or summary |
|---|---|---|---|
| https://mpmath.org/doc/0.18/calculus/sums_limits.html | mpmath, "Sums, products, limits and extrapolation" | nsum() methods; richardson(); shanks(); levin() | WebFetch summary, quoted passages. Practitioner source. Version 0.18 docs, not checked against current docs. |
| https://arxiv.org/abs/2307.02237 | León-Saavedra et al., "Classical theorems through convergence methods" (2023) | Abstract and metadata | WebFetch summary of abstract page only. Body not read. |
| https://ideas.repec.org/a/gam/jmathe/v9y2021i22p2963-d683848.html | Chagas, Tenreiro Machado, Lopes, "Overview in Summabilities..." (Mathematics 2021) | Metadata and abstract | WebFetch summary of abstract page only. Body not read. |

## 3. Documents found but not read

- https://arxiv.org/pdf/2307.02237: PDF fetched, but the body was compressed binary. Only the outline (four sections: Introduction; Orlicz-type theorems; Korovkin-type approximation theorems; Schur's Lemma for Multiplier series) was readable. No open-problems section confirmed.
- https://www.mdpi.com/2227-7390/9/22/2963: HTTP 403.
- https://doaj.org/article/8c4aa85df2094ef99a20f62dfad2d231: HTTP 403.
- https://docs.sympy.org/latest/modules/series/acceleration.html: HTTP 404. SymPy acceleration module (cites Bender & Orszag in its docstring, per a search snippet) not read.
- https://pypi.org/project/extrapolation/2.0.0: returned a page-error message with no package text. Functions esum and acelsum seen only in a search snippet.
- Das (2021), survey on summability matrices: seen in search snippet only; no URL retrieved.
- Brezinski and Redivo-Zaglia Fortran library: search snippet only.
- "Summability Calculus" (arXiv:1209.5739): search result, table of contents only.
- "Parametric Summability and Its Applications" (arXiv:1708.09591): search result, reference list only.
- "Summability and Convergence Methods" MDPI special issue (deadline 31 Jan 2025): page not fetched.
- Springer introductory chapter on summability methods (2016, doi 10.1007/978-981-10-0913-6_1): search result, not fetched.
- Editorial "Recent developments on summability theory and its applications" (portal.mardi4nfdi.de): search result, not fetched.

## 4. Not reached

- Full text of any academic survey with an "open problems" or "future directions" section. The best candidates (Chagas et al. 2021; León-Saavedra et al. 2023; Das 2021) were blocked, binary, or abstract-only. With more budget: fetch the MDPI full text through an alternate host or the PDF link, and the arXiv HTML version (arxiv.org/html/2307.02237) if one exists.
- Problem-session sources (Oberwolfach, AIM, Simons, COLT open problems) for summability. Not searched.
- Practitioner sources beyond mpmath: SymPy docs (404), PyPI extrapolation (no text). Other library docs (for example, the Wolfram Function Repository RichardsonExtrapolate page, not fetched).
- Sub-node searches for 40Bxx (multiple series), 40Exx (inversion theorems), 40Hxx and 40Jxx (functional-analytic and abstract summability). No leads gathered for these children.
- Citation chasing from the Cohen-Villegas-Zagier and Brezinski references.

## 5. Yield signal

What I read supports little. The only full-text practitioner source (mpmath docs) describes methods and limitations in ordinary terms: method choice per series, failure on oscillating sequences, and the Levin method being "unreliable". It does not state a mathematical open problem, and its one general claim (no algorithm sums any infinite series efficiently) is a usability limit rather than a statement with a named proof target. The academic sources I could read were abstracts only, so I could not confirm any open-problem statements in this node group. Across the 4 candidate category rows I recorded (003, 007, 008, and the divergent-series constant question), I saw no source-stated open statement whose resolution would change what a named adopter builds or runs. Based on this run, the group looks thin for this project's purposes, with the caveat that my evidence is limited to abstracts and one practitioner page.

## 6. Run stats

- Start time: 12:33:42
- End time: 12:34:43
- Web searches: 3 (plus 0 further)
- Fetches: 8 (WebFetch)
- Fetches failed or blocked: 5 (arXiv PDF unreadable; MDPI 403; DOAJ 403; SymPy 404; PyPI error page with no content)
- Lead count by kind (16 rows in table): term 4 (001, 002, 004, 005) plus 013 (term headings), named problem 1 (006), category 3 (003, 007, 008), citation 1 (009), source 4 (010, 011, 012, 014), adopter 1 (015), scale 0 (016 is a "none found" row). Total: 16 rows; 15 pointers and one none-found row.
- Note: Reading budget target was 3 to 6 documents. Only 1 document (mpmath) yielded full quoted text; 2 more yielded abstracts only.
