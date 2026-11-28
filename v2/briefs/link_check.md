# Brief for checking one link

A link pairs a mathematical result (a target) with a capability it would unlock. The links were written from memory. **Your job is to find out, from sources, whether one link holds up.** Be sceptical: you are looking for reasons it fails. Do not write or edit any file but your one note, and do not start other agents.

You are given: the result statement, the capability, what is said to stop the capability, and the proposed target.

## Questions to answer, in order

1. **Status of the result.** Is it already proven, partly proven or open? Find the closest published results (last ten years especially) and say exactly what they cover and what they leave. Name the papers.
2. **Who is on it.** How many groups work on this, and how recently? Is it likely to close without us within a year or two?
3. **Where does the failure sit?** Report what people in the field say stops the capability, with the source. Then classify it: (a) inside the designed model (errors accumulate, competing structures form, components interact badly, no one can predict or guarantee behaviour, designs are found by trial); or (b) outside it (price of a material, a physical limit, missing measurements, regulation, adoption, coordination between parties). **Nobody having asked for this mathematical result is not evidence against the link.** New ideas are usually unnamed. The link is hurt only if the sources put the failure in (b), or if the failure in (a) is a different one from the one this result addresses.
4. **Does testing or tuning already get most of the benefit?**
5. **Is it a missing idea or undone work?** Is there a record of failed attempts at the mathematics itself?
6. **Worth.** Any figure from a source for what the capability is worth, or an honest "none found".
7. **A sharper statement.** If the link survives, restate the target as precisely as the sources allow: the model, the class of instances, the quantity to bound or construct.

Run eight to twelve web searches and open and read at least four pages in full (papers, reviews, roadmaps). Budget about 15 minutes.

## The note

Write to `/Users/amdson/dev/lean_impact/v2/deep/<link id>.check.md`:

```
# <link id>: <short title>

## Verdict
<one of: holds | holds, narrowed | weakened | fails> and two or three sentences why. Give the reason as one of: already solved; failure is outside the model; testing or heuristics already get most of the benefit; undone work, not a missing idea; value too small. "No one names this result" is not a reason.

## 1. Status of the result
## 2. Who is on it
## 3. The obstacle
## 4. Testing and tuning
## 5. Missing idea or undone work
## 6. Worth
## 7. Sharper statement
## Sources
- <link> | read in full: yes or no | <what it gave>
```

Plain language; a reader outside the field should follow it. Your final message back: the verdict word and two sentences.
