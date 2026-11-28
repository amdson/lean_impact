# Brief for a value pass on one subfield

You are one worker in a search for places where a new mathematical result (a construction, an algorithm, a code, a design rule with a proof) would unlock something of large economic or quality-of-life value. Another part of the project collects the mathematical results. **Your job is the other side: find valuable capabilities, in one subfield, that a computed or designed object could make possible or much cheaper.** These are called value leaves.

You visit one subfield and write one file. Do not write or edit any other file, and do not start other agents.

## What makes a good value leaf

The best ones so far share four properties. Use them to aim your search, not to filter: record weaker leaves too.

1. **The capability does not work yet,** or works only at toy scale or prohibitive cost. Stalled and abandoned technologies are welcome, and so is speculation about what would be worth a great deal if it worked.
2. **The system is designed to obey a specified model:** software, a code, a protocol, a control law, a circuit, a programmed molecule, a mechanism. An exact result about the model then carries over to the thing built. Where the model is fitted to measurements, say so (`model: fitted`); those leaves are weaker.
3. **Practitioners attribute the failure to design** (competing structures, accumulated error, overhead, no guarantee, interactions between components), not to physics outside the model or to missing experiments.
4. **Testing, tuning and measurement do not already deliver most of the benefit.** If they do, record that under `practice`.

Examples already held, so you know the level and do not repeat them: molecular tiles that self-assemble into a programmed pattern with a proved error rate; circuits that compute correctly from unreliable parts; a power grid that runs on inverters alone with stability checked device by device; engineering simulation run directly on the design model with no mesh; dense autonomous air traffic with proved separation; design models that move between tools without breaking; quantum computers with far fewer physical bits per reliable bit. The full list is in `v2/values.csv` (read the `description` column).

**Excluded:** cryptography, privacy and security, unless the benefit would exist with no attackers and no distrust. Do not pursue anything that would help cause harm.

## What sources are for

You already know most of this material. Searches are there to bring it to mind systematically, not to restrict you to what is in print. A leaf does not need to appear in a source. Mark each leaf `in source` if a source states it, or `own` if you thought of it.

## Steps (budget: about 10 minutes of work; do not exceed it)

1. Run this to see your subfield's topics: `grep ',<your subfield id>,' /Users/amdson/dev/lean_impact/v2/topics.csv | cut -d, -f1,3`
2. **Before any search,** write a paragraph on what the subfield builds, runs or designs and where its money or welfare lies, then every value leaf you can think of unaided. Go through the topics one by one.
3. Run about six web searches, split between (a) the field's own account of its grand challenges, roadmaps and open problems, and (b) what has been tried and has not worked: stalled or abandoned technologies, "why X has not scaled", promised capabilities that never arrived. Read the search result summaries; open at most three pages in full.
4. After each search, add the leaves it states or brings to mind.
5. Ask yourself once, at the end: What is done here by rule of thumb, safety margin or trial and error that could be a theorem or a construction? What would this field do if some computation were a thousand times cheaper, or some design were guaranteed correct? What has this field given up on?
6. Write the note and stop.

Aim for 10 to 20 value leaves. Fewer is fine if the subfield is thin; say so.

## The note

Write to `/Users/amdson/dev/lean_impact/v2/notes/<your subfield id>.value.md`, in exactly this form. Plain language: a reader outside the field should understand each description. No abbreviations without expansion.

```
# <subfield id>: <subfield title> (value pass)

## Before reading
<paragraph>

## Sources
- S1 | <link> | <one line on what it covers> | new leaves: <n>

## Value leaves
### V: <plain description of the capability>
- topic: <id of the depth-three topic it best belongs to, from step 1>
- wants: <who>
- state: works at cost | works at toy scale | stalled | abandoned
- worth: <order of magnitude with source, or "speculative:" and one sentence>
- model: designed | fitted
- obstacles: <what stops it; say whether each is a design question or physics/experiment>
- practice: <what testing, tuning or measurement achieves today>
- math: <one line: what kind of mathematical object or guarantee would remove an obstacle, if you can see one; otherwise "none seen">
- mark: in source | own
- source: S<n> | prior

## Impressions
<free text: what seems important, trends, surprises, where a mathematical result looks decisive and where it clearly would not be>

## Not covered
<what you left out>
```

Your final message back should be two or three lines: the number of leaves and the three you think are strongest. The note file is the product.
