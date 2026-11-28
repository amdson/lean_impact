# How to run a patch pass

A patch pass is free association over a small part of the tree, read in full. It is the method that has produced the best candidates so far. A worked example is `v2/patches/patch_01_fabrication_x_discrete.md`; read it before your first pass.

## Why patches

Passes over one-line summaries of the whole tree produced links that mostly failed when checked. The good candidates came from specifics that only appear in the full notes: where an existing theory stops, what a source says goes wrong, a detail line on a result. So a pass reads a few notes completely and works from what is on the page.

## Steps

1. **Choose a patch:** one value note and one result note from `v2/notes/` (`*.value.md`, `*.value2.md`, `*.result.md`), or three notes at most. Choose by hunch. Look at `v2/patches/` first and do not repeat a pairing already done. Pairings between distant fields are welcome.
2. **Read every note in the patch in full.** Do not skim and do not work from `v2/values.md`, `v2/results.md` or `v2/briefs/value_short.txt`.
3. **Associate freely.** Write down whatever comes to mind as a whole story: a capability, the model it obeys, how it fails, and the shape of a mathematical target. Useful prompts, none required:
   - Take a result and ask where else it would be the decisive missing piece, including capabilities that are in no note.
   - Take a failure a source describes and ask what kind of result would remove it.
   - Ask a famous question of one field about the objects of another (for example, computing from unreliable parts, asked of structures).
4. **Do not filter on these:** a theorem does not have to exist already, and no source has to name the gap. New ideas are usually unnamed.
5. **Run one web search per idea** to see whether it is already done and what stops the capability. Read the result summary; open a page only if the summary is unclear.
6. **Write the patch file** `v2/patches/patch_NN_<short name>.md` in the form of patch 1: what was read; candidates in your order, each with where it came from, capability, model, failure, target, search result, worth, and kin (related links or leaves); what was considered and not written up, with one line of reason each; what you noticed; sources for the searches.
7. **Add every written-up candidate to the tree** as a link (with a new value leaf and a result leaf where none fits), following "Adding to the tree" in `CLAUDE.md`. Grade `maybe` with `proposed by coordinator, patch NN` until the owner grades it. The owner reads links in bulk from the tree, so a candidate that is only in the patch file is lost.

## What makes a candidate good

These describe the user's taste. Use them to order candidates and to write the "considered and not written up" list, not to stop yourself writing an idea down.

- The capability does not work yet, or works only at toy scale or at prohibitive cost. Speculative worth is fine.
- The system is designed to obey a specified model (software, a code, a protocol, a control law, a circuit, a mechanism, a programmed molecule), so an exact result carries over to the thing built.
- The failure sits inside that model (errors accumulate, competing structures form, parts interact badly, nobody can guarantee behaviour), not outside it (price of a material, a physical limit, regulation, adoption, coordination between parties).
- Testing, tuning and heuristics do not already deliver most of the benefit.
- It needs an idea, not a large amount of routine work.
- The result is a new object (a construction, an algorithm, a design rule) more than a guarantee about something that already works.

## Honesty in the write-up

- Say what was read in full and what was not.
- Mark every worth statement as a guess unless a source gives a figure.
- Say plainly when a search suggests the idea is already done.
- Nothing is verified by one search; say so at the top.
