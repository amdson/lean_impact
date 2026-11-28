# Patch 2: nanoscience and self-assembly (value) against information and coding theory (results)

Written 28 November 2026 by the coordinating model.

**What was read, in full:** `v2/notes/CHEM.nano.value2.md` (10 value leaves on the stalled nanoelectronics programmes, with sources and obstacles) and `v2/notes/MATH.info.result.md` (31 result leaves with detail lines and link hints). About 40,000 characters. I also listed the existing links so as not to repeat them; L-037, L-064 and L-065 already sit on this ground and are named under "kin".

**Method:** as in patch 1. Read both, write pairings as whole stories, one web search each (five searches in total), read from the result summaries; no page was opened. Nothing is verified. Worth statements are my guesses. Arithmetic marked "my estimate" is mine and unchecked.

## Candidates, in my order

### P1. A self-assembly design that reaches full yield at any temperature below melting, by seeding a growth front

- **Where it came from:** the value leaf on many-component assembly ("strong designed bonds cause kinetic traps"; the field has "limited understanding" of trapped multicomponent structures), read next to the result that spatially coupled codes reach the best possible threshold under a simple local decoder ("threshold saturation").
- **The parallel, stated exactly:** an ordinary sparse code has two thresholds: the noise level up to which the best possible decoder succeeds, and a lower one up to which the cheap local decoder succeeds. Between them the local decoder is stuck in a wrong but locally stable state. Coupling many copies of the code in a chain, with the two ends fixed, makes a wave of correct decoding start at the ends and sweep through, and the local decoder's threshold rises to the best-possible one. This is a theorem (Kudekar, Richardson, Urbanke, 2011 to 2013). Assembly has the same two thresholds: the conditions under which the target is the stable state, and the narrower conditions under which it actually forms instead of getting stuck.
- **Capability:** structures of thousands of distinct parts that form with yield near one over the whole range of conditions where the target is stable, with no slow cooling protocol and no per-structure trial and error.
- **Model:** designed. Parts, which pairs bind and how strongly are all specified. The dynamics model (attach and detach rates set by bond energy) is the standard one used for DNA tiles.
- **Failure:** inside the model. Trapped partial structures are a property of the designed bond set, not of the chemistry.
- **Target:** a rule for laying out the bonds of an N-part target (a chain of coupled blocks with a seed at one end) and a proof that, in the standard attach/detach model, the time to full assembly is polynomial in N at every temperature below the melting point, where an uncoupled design with the same parts is trapped. First step: prove it for a one-dimensional chain of blocks, which is the shape of the coding proof.
- **Search result:** the coding theorem exists, and a 2013 paper carries it to a chain of coupled magnet models, where "the metastability domain disappears" and the stable phase "undergoes nucleation and grows, starting from the ends of the chain". Hassani, Macris and Urbanke carried it to constraint satisfaction problems. The search found no application to self-assembly or kinetic traps. I know from memory that seeded growth with a designed nucleation barrier has been built in DNA tiles (Schulman and Winfree); what I did not find is a yield theorem for general many-part targets.
- **Worth:** speculative, large if it works. This is the owner's model case (assembly with a proved error rate) from a different direction: L-001 bounds wrong attachments, this bounds getting stuck.
- **Kin:** V-189 (the leaf it came from), V-051, L-001, L-004, L-066.

### P2. One pot of parts that builds any of many structures on demand: the capacity, and a designed library that reaches it

- **Where it came from:** the "reconfigurable matter" and "many different parts" leaves, read next to the capacity theorems. Asking the channel-capacity question of a pot of molecules.
- **Capability:** a single stock mixture of N part types from which any one of m stored structures grows when its seed is added. A universal construction kit: one synthesis run, many products.
- **Model:** designed (which parts bind which).
- **Failure:** inside the model. When structures share parts, mixed-up hybrids ("chimeras") form once too many are stored.
- **Target:** the largest number m of structures of size M storable in N part types with every one retrievable, as a formula, with an explicit non-random library of structures that reaches it.
- **Search result:** the question was posed in 2015 (Murugan, Zeravcic, Brenner, Leibler, "Multifarious assembly mixtures"). For randomly chosen structures the known estimate is m of order N divided by the square root of M; a 2025 paper reports a capacity proportional to N for one designed scheme; another 2025 paper finds only a limited region of parameters works. No exact capacity and no matching upper bound turned up. My estimate of a counting upper bound: the bond table holds about N squared bits and each structure needs about M log N bits, so m is at most about N squared divided by (M log N). Between that and the random scheme there is a wide gap, which is the usual sign that designed codes beat random storage.
- **Worth:** speculative. The physics community treats this as a memory model; nobody seems to have treated it as a code-design problem with a converse.
- **Weak point:** partly asked already, so this is closer to "sharpen a known question" than a new one.
- **Kin:** V-189, V-051, L-004.

### P3. How few tests per chip a defect-ridden switch grid needs

- **Where it came from:** the crossbar leaf (15 percent defective junctions; "testing every junction to build the defect table at scale") and the self-assembled memory leaf, read next to stuck-cell codes (a memory with a fraction p of stuck cells stores about 1 minus p bits per cell if the writer knows where they are, less if not) and group testing.
- **Capability:** the Hewlett-Packard crossbar computer, without the step that made it impractical: measuring all n squared junctions of every chip before compiling for it.
- **Model:** designed (grid, defect table, logic mapping).
- **Failure:** inside the model. The two known routes are both bad. Full testing costs n squared measurements per chip. Using no defect table at all means finding a block of the grid that is clean whatever the defects, and (my estimate, from the size of the largest all-clean block in a random grid) at 15 percent defects a 1000 by 1000 grid has a clean block of only about 85 by 85, under 1 percent of the area.
- **Target:** the trade-off curve between the number of tests per chip and the area overhead of the mapped circuit, at defect rate p, with a mapping method on the curve. The two ends are known in outline; the middle is not. A sub-question: pooled tests alone cannot help much here. At p = 0.15 each junction carries 0.61 bits of uncertainty, so no test scheme with yes/no outcomes can cut the count by more than 39 percent (my arithmetic). The gain has to come from designs that need only partial knowledge of the defects.
- **Search result:** both routes exist in the literature as "defect-aware" and "defect-unaware" mapping, and the size of the defect table is named as the drawback of the first. Testing several memory cells at once through stray current paths is published, with savings of 25 to 44 percent, which is consistent with the 39 percent ceiling. I found no statement of the trade-off and no use of group testing or stuck-cell coding.
- **Worth:** speculative; same prize as L-037, and only if a lithography-free route to dense chips is needed.
- **Kin:** L-037 and L-064 (threshold for mapping, which assume the defect table is known), V-185, V-192, V-288. This candidate is the part those links leave out.

### P4. A chip fabric that finds and routes around its own manufacturing defects by a local rule, in two dimensions

- **Where it came from:** the leaf "tested, addressed and repaired without external reading of every part", read next to the fault-tolerant cellular automaton result, which treats faults that come and go, not parts that are dead from the start.
- **Capability:** the tester is built from the same flawed fabric as the circuit. Power it up and it settles into a working array.
- **Target:** a local rule on a two-dimensional grid with a fraction p of permanently dead or stuck cells at unknown places that organises the live cells into a fault-free virtual grid with constant overhead, and tolerates occasional transient errors while doing so.
- **Search result:** more is done than I expected. McCann and Pippenger (2013) classify which regular two-dimensional grids can remember one bit under combined permanent and transient faults, and prove that no rule of a natural simple class (monotone, two-state) can do it in two dimensions while one in three dimensions can. Separately, Isokawa, Peper and colleagues describe a cellular array that detects its defects and configures circuits around them, as a design, apparently without a proved threshold. So the gap is narrower: from remembering one bit to computing, and from a design to a theorem.
- **Worth:** speculative. The two-dimensional impossibility result is a warning that the answer may be "needs three dimensions or more states".
- **Kin:** L-065 (same family; this adds permanent defects), L-002.

## Considered and not written up

- **Nanotube logic from four-nines-pure tubes:** putting unreliable switches in series and parallel to raise reliability is Moore and Shannon (1956), and the nanotube field already uses it (correlated series tubes, the DREAM layout rule). Already L-041.
- **Locating the rare metallic nanotubes by pooled electrical tests:** would save a factor of about a thousand in tests at one bad tube in ten thousand, but the field removes them all at once by electrical burn-off without locating them.
- **Random address codes for nanowire decoders:** analysed by DeHon in 2003 to 2005, from memory; looks done.
- **Continuous metal wires on DNA:** a mesh template would survive missing grains (a percolation argument), but the stated obstacle is plating chemistry and grain resistance, which is physics.
- **Nanoimprint for logic:** "logic lacks the redundancy memory has" reduces to L-037 and P3; the stated obstacles (particles, overlay, mask life) are hardware.
- **Shape-changing matter (claytronics):** reconfiguration algorithms with proofs exist in quantity (the amoebot model); the units themselves are what failed.
- **Molecular hierarchy (wiring different molecules in a planned order):** no clean model; contacts are chemistry.
- **Deletion codes, trace reconstruction, storage repair codes:** home applications already hinted in the note; nothing new came to mind.

## What I noticed

- The two strongest (P1, P2) came from asking a coding-theory question of assembly, not of circuits. The crossbar ground is already well covered by L-037, L-064 and L-065, and the searches there kept finding prior work.
- P1 has the shape the root remarks favour: a proven result of a clean type (threshold saturation) moved to a different designed system, with a first step that copies the shape of the existing proof.
- The result note was written mostly from memory after its search budget ran out, so its "status" lines are unchecked. That did not matter for P1 (the theorem is well known) but the trace-reconstruction and deletion-code figures in it should not be relied on.

## Sources for the searches

- https://arxiv.org/pdf/1310.2121 , https://arxiv.org/pdf/1001.1826 , https://arxiv.org/pdf/1112.6320 (threshold saturation, coupled magnet chain, constraint satisfaction)
- https://arxiv.org/abs/1408.6893v1 , https://arxiv.org/pdf/1810.08587 , https://arxiv.org/pdf/2506.07648v2 , https://arxiv.org/pdf/2511.16362 (multifarious assembly and its capacity)
- https://www.ecc.itu.edu.tr/images/c/c9/Tunali_Altun_Multiple_type_Defect_Tolerance_in_Nano_Crossbar_Arrays.pdf , https://core.ac.uk/download/229168194.pdf , https://userpages.cs.umbc.edu/nkarimi/papers/TCAD15.pdf , https://pdxscholar.library.pdx.edu/open_access_etds/5647 (crossbar mapping and testing)
- https://arxiv.org/pdf/1207.5550 , https://arxiv.org/pdf/0709.0967 , https://www2.nict.go.jp/nano/results/abstract/17_0712.html (cellular automata with permanent faults; self-configuring arrays)
