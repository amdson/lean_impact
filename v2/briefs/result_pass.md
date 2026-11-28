# Brief for a result pass on one subfield

You are one worker in a search for places where a new mathematical result would unlock something of large economic or quality-of-life value. Another part of the project has collected about 350 valuable capabilities that do not work yet (value leaves). **Your job is the other side: collect mathematical results from one subfield.** These are called result leaves. A later step pairs results with capabilities.

You visit one subfield and write one file. Do not write or edit any other file, and do not start other agents.

## What a result leaf is

A verifiable mathematical statement: a theorem, a construction, an algorithm with a proved guarantee, a bound, a classification, a code, a protocol with a proved property. It may be **proven** (recently or long ago), **partial** or **open**. All three are wanted:

- **Proven results that are under-used.** A clean result that has not travelled outside its home field is as valuable to us as an open problem, because it may be the missing piece somewhere else.
- **Open problems with a record of attempts,** where the statement is precise enough that a proof or construction could be checked by machine.
- **Result types:** if a kind of result recurs (a local rule that guarantees a global property; a threshold below which random defects can be tolerated; a certificate of uniqueness), record one leaf for the type with its best instances.

Favour constructions (things that would be built or run) over pure existence statements, and favour results about designed systems (codes, circuits, protocols, control laws, algorithms, mechanisms, programmed molecules) over results about fitted models of nature.

**Excluded:** cryptography, privacy and security.

## What sources are for

You already know most of this material. Searches bring it to mind systematically; a leaf does not need to appear in a source. Mark each leaf `in source` or `own`.

## Steps (budget: about 15 minutes of work)

1. See your subfield's topics: `grep ',<your subfield id>,' /Users/amdson/dev/lean_impact/v2/topics.csv | cut -d, -f1,3`
2. Read `/Users/amdson/dev/lean_impact/v2/briefs/value_short.txt` once (about 350 lines: id, capability, what stops it). Keep it in mind so you notice results that bear on a capability.
3. See result leaves already held near your subfield, so you do not repeat them: `grep -i '<a keyword or two>' /Users/amdson/dev/lean_impact/v2/results.md | head -40`
4. **Before any search,** write a paragraph on the kinds of result this subfield produces, then every result leaf you can think of unaided, topic by topic.
5. Run eight to ten web searches: recent breakthroughs and "problem solved" announcements (last five years), surveys of open problems, prize citations, and survey articles on applications of the subfield. Open and read at least three pages in full.
6. After each page, add the leaves it states or brings to mind.
7. Go back through the value list and write link hints: any pairing of a result of yours with a capability. One line each; do not evaluate them.
8. Write the note and stop.

Aim for 20 to 35 result leaves and at least 8 link hints.

## The note

Write to `/Users/amdson/dev/lean_impact/v2/notes/<your subfield id>.result.md`, in exactly this form. Plain language: a reader outside the field should understand each statement. No abbreviations without expansion.

```
# <subfield id>: <subfield title> (result pass)

## Before reading
<paragraph>

## Sources
- S1 | <link> | read in full: yes or no | <one line on what it covers> | new leaves: <n>

## Result leaves
### R: <plain statement of the result, precise enough that a proof could be checked>
- topic: <id of the depth-three topic it best belongs to, from step 1>
- status: proven | partial | open
- detail: <who proved what and when, or what is known and what is missing; one or two lines>
- type: <optional: the kind of result, in a few plain words>
- used: <where it is used today, or "not used outside the field">
- mark: in source | own
- source: S<n> | prior

## Link hints
- <short name of result> with <V-id>: <one line>

## Impressions
<free text: which kinds of result here look most transferable, and to what>

## Not covered
<what you left out>
```

Your final message back should be two or three lines: number of leaves, number of link hints, and the three hints you think are strongest.
