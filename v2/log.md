# Session log

One line per session, appended.

- 2026-11-27: import of version 1 material by `import_v1.py`. 136 topics (7 groups, 129 scopes, all `imported`), 332 result leaves (281 version 1 categories, 40 derived targets, 11 second-track targets), 19 value leaves (8 area briefs, 11 second-track capabilities), 11 links. No topic visited under the version 2 procedure yet.
- 2026-11-27: the user graded the eleven links (6 strong, 3 maybe, 2 no). Added `build_viewer.py` and `viewer.html`.
- 2026-11-27: added remarks (`remarks.csv`); re-parented the tree under 12 fields and 70 subfields by `restructure_taxonomy.py`; added `tags`. Backup of the earlier topics file in `backups/v2_topics_before_taxonomy_2026-11-27.csv`.
- 2026-11-27: added depth-three topics under all 70 subfields from memory (`add_topics.py`).

## 27 November 2026: value pass 1 and link pass 1

- **Value pass.** Twelve Sonnet workers, one per subfield (ENG.power, ENG.electronics, ENG.mechanical, ENG.control, ENG.chemical, ENG.aerospace, ENG.comms, CHEM.nano, CHEM.materials, CHEM.soft, PHYS.optics, COMP.systems), under `v2/briefs/value_pass.md`. Notes in `v2/notes/<subfield>.value.md`. 165 value leaves (V-020 to V-184) loaded by `import_value_notes.py`. Each worker ran for about a minute, three to six searches, summaries only; no page was read in full. Worth figures are unchecked. This was a value-only pass at subfield level, not a visit under section 5.1a, so topic statuses are unchanged.
- **Link pass.** The coordinating model read all result and value leaves and wrote 25 links (L-012 to L-036) and 10 result leaves (T-L01 to T-L10) by `link_pass1.py`. Grades are proposals. Statuses of the new result leaves are from memory. 62 value leaves carry a remark saying why no link was made; 69 designed-model value leaves have neither link nor remark and await the backstop.

## 27 November 2026: value pass 2 and link pass 2

- **Value pass 2.** Sixteen Sonnet workers under `v2/briefs/value_pass_2.md` (must read pages in full; aimed at stalled and abandoned technologies). Twelve new subfields (ENG.civil, ENG.energy, ENG.biomedical, COMP.graphics, COMP.networks, COMP.ai, COMP.scientific, PHYS.quantum, PHYS.condensed, CHEM.physical, CHEM.synthesis, MED.devices) and four revisits (ENG.power, ENG.electronics, PHYS.optics, CHEM.nano). Notes in `v2/notes/<subfield>.value2.md`. 171 value leaves (V-185 to V-355). About eight minutes of run time; most workers read three to five pages in full, three fell short of four and said so.
- **Link pass 2.** 26 links (L-037 to L-062) and 11 result leaves (T-M01 to T-M11) by `link_pass2.py`. Grades are proposals; statuses of new result leaves are from memory.

## 27 November 2026: result pass 1, link checks, link pass 3

- **Result pass.** Twelve Sonnet workers under `v2/briefs/result_pass.md` (eight mathematics subfields, COMP.theory, COMP.formal, ENG.control, COMP.systems). 367 result leaves (RP-001 to RP-367: 223 proven, 111 partial, 33 open) loaded by `import_result_notes.py`; 265 link hints in `v2/link_hints.csv`.
- **Link checks.** Twenty Sonnet workers under `v2/briefs/link_check.md`, one link each; notes in `v2/deep/L-xxx.check.md`. 1 fails, 2 hold narrowed, 17 weakened. All five links graded strong were lowered to maybe. Many checkers ran out of search budget and say so.
- **Link pass 3.** Nine links (L-063 to L-071) from the hints, by `link_pass3.py`. The 367 new result leaves were not all read by the coordinator; a full pass over them is still owed.

## 28 November 2026: patch 2

- **Patch pass** under `v2/briefs/patch_pass.md` by the coordinating model, no workers. Read `CHEM.nano.value2.md` and `MATH.info.result.md` in full; five searches, summaries only. Four candidates in `v2/patches/patch_02_nano_x_information.md` (seeded assembly with a yield theorem modelled on spatially coupled codes; capacity of a shared pot of parts; tests per chip against area overhead on defective switch grids; self-configuring fabric with permanent defects). Awaiting the owner's grades; nothing added to the csv files.
- **Patches into the tree (28 November 2026).** At the owner's request the candidates of patches 1 and 2 were added as links L-072 to L-080, with value leaves V-356 to V-360 and result leaves T-P01 to T-P09. Patch 2 links carry the owner's grade (maybe; "mid-tier overall"); patch 1 links are proposals. `patch_pass.md` and `CLAUDE.md` now say that patch candidates go into the tree at once. Backups in `backups/v2_*_before_patch_links_2026-11-28.csv`.
- **Patch 3, wide-patch trial (28 November 2026).** At the owner's suggestion: 14 unlinked leaves (7 values, 7 results) drawn at random from 14 subfields, csv rows only, links proposed across all of them; four searches. Four candidates in `v2/patches/patch_03_wide_fourteen_leaves.md`, added as L-081 to L-084 with T-P10 to T-P13. Lower yield than the two-note patches; the write-up says why and suggests seeding a wide patch with one clean result type instead of drawing at random.

## 28 November 2026: value and result pass 3, patches 4 and 5

- **Pass.** Eight Sonnet workers, three subfields each (value lanes: LIFE.synthetic, LIFE.biophysics, LIFE.molecular; PHYS.plasma, MED.radiotherapy, MED.imaging; ENG.mechanical, ENG.control, ENG.aerospace; COMP.data, ECON.operations, AGRI.engineering. Result lanes: CHEM.nano, PHYS.condensed, CHEM.soft; COMP.graphics, ENG.mechanical, ENG.civil; ENG.electronics, ENG.comms, PHYS.optics; PHYS.quantum, COMP.networks, ECON.operations). The session's network blocked every page at first; a `lean_impact` cloud environment with 20 open research hosts was created part-way and the workers went back to read. Reading stayed partial: arXiv and Europe PMC worked, publisher sites returned bot checks. Each note's Sources section says what was read.
- **Imported.** 348 result leaves (RP-368 to RP-715) and 210 link hints; 121 value leaves from nine value notes (V-362 onward). The three LIFE notes were held back until their worker finishes revising them.
- **Patch 4** (`patches/patch_04_assembly_theory.md`): new CHEM.nano result note against the value tree; links L-085 to L-087.
- **Patch 5** (`patches/patch_05_local_rule_seed.md`): wide patch seeded by one result type against ten values chosen by title and read in full; links L-088 to L-091.
- **LIFE notes imported (28 November 2026).** The biology worker finished its reading step; 40 value leaves from the three LIFE notes loaded. All 24 notes of pass 3 are now in the tree.

## 28 November 2026: patch swarm (patches 6 to 17)

- Four patch workers at the owner's request: three on Opus (A: codes, signals and measurement against medicine and electronics; B: geometry and mechanisms against structures and machines; C: protocols and scheduling against data, operations and power) and one on Fable (D: assembly, soft matter and quantum against nanoscience and biology). Each ran three seeded wide patches, about seven minutes of run time each, 38 searches in total, summaries only; no page was opened by any of them.
- Twelve patch files, `patches/patch_06_*` to `patch_17_*`. 37 candidates added by the coordinator as links L-092 to L-128 (two of worker B's merged into one), with 32 new result leaves (T-P18 to T-P49) and 8 new value leaves (V-560 to V-567). All graded maybe as proposals; each worker's own rating (high, mid, low) is in the link's `gates` field.
- Rated high by their workers: L-092 mechanical logic from unreliable flexures; L-104 a local clock for bottom-up hardware; L-110 passive microfluidic chips correct whatever the flow rates; L-115 an MRI magnet designed for stable recovery; L-118 a molecular copier with a proved error rate; L-122 a fuel-driven repair rule that removes kinetic traps.
- RP-650 (self-correcting quantum memory) changed from open to partial on a worker's report of an unreviewed 2026 preprint.

## 28 November 2026: value and result pass 4 (first wave)

- Eight Sonnet workers, six units each, about 15 to 25 minutes of run time each (planned for two hours; they ran faster). Value lanes: ENG.comms, ENG.chemical, CHEM.soft, CHEM.materials, COMP.systems, CHEM.analytical; COMP.formal, ECON.markets, PHYS.particle, PHYS.astro, PHYS.comp, COMP.theory; LIFE.systems, LIFE.genomics, LIFE.neuro, MED.pharma, MED.trials, MED.delivery; and six single-topic passes (four CHEM.nano topics, ENG.mechanical.mechanism-and-machine-design, COMP.graphics.computational-fabrication). Result lanes: LIFE.synthetic, LIFE.biophysics, LIFE.systems, CHEM.physical, CHEM.synthesis, CHEM.materials; ENG.power, ENG.energy, ENG.chemical, ENG.aerospace, ENG.biomedical, AGRI.engineering; COMP.data, COMP.ai, COMP.scientific, PHYS.comp, PHYS.plasma, ECON.markets; MED.imaging, MED.radiotherapy, MED.devices, EARTH.geo, PHYS.particle, CHEM.analytical.
- Reading was by curl from arXiv, Europe PMC and Wikipedia: four to six pages per unit, mostly introduction, challenges and conclusion; a few in full. The shared web-search allowance (200 per turn across all workers) ran out, so the last unit or two of most lanes had no searches; those notes say so (CHEM.analytical both kinds, MED.delivery, ECON.markets result, COMP.graphics.computational-fabrication, ENG.biomedical and AGRI.engineering result, CHEM.physical, CHEM.synthesis and CHEM.materials result).
- Imported: 226 value leaves (to V-793) and 608 result leaves (RP-716 onward; 300 proven, 158 partial, 150 open), 359 new link hints. Totals: 756 value leaves, 1,725 result leaves.

## 28 November 2026: value and result pass 4 (second wave, single topics)

- Eight Sonnet workers, six single-topic units each, 11 to 23 minutes of run time each. Value lanes: six ENG.electronics topics; quantum hardware, three optics topics, computer architecture, energy-efficient computing; three CHEM.nano topics and three CHEM.soft topics; multi-robot systems, hybrid systems, deployable structures, spacecraft, genetic circuits, cell-free systems. Result lanes: six CHEM.nano topics; program synthesis, proof assistants, architecture, energy-efficient computing, memory devices, analog design; multi-robot, hybrid systems, motion planning, deployable structures, mechanisms, fabrication; quantum hardware, optical computing, metamaterials, colloids, block copolymers, genetic circuits.
- Searches were capped at four per unit and did not run out; most papers were found through the arXiv query interface. Reading: four to six pages per unit, mostly introduction, open problems and conclusion; a handful in full; some sources by abstract only. Every note's Sources section says which.
- Imported: 227 value leaves and 418 result leaves, 298 link hints. Totals: 983 value leaves, 2,143 result leaves, 1,131 link hints, 128 links.
- Corrections recorded as remarks on L-001, L-005, L-043, L-078, V-037, V-050 and ROOT. A "Web access in cloud sessions" section was added to CLAUDE.md.

## 28 November 2026: seeded patches 28 to 31 by the coordinator

- Owner asked for seeded patches over the new material for an hour, by the coordinator and two Opus workers (patches 18 to 27, in progress when this was written).
- Coordinator's territory: control, mechanical, aerospace, power, medical and markets notes. Read leaf titles widely and a few sections in full; five web searches.
- Patch 28 (errors cancelled by placing measured parts): L-129 to L-131. The truss version (L-130) is mostly done in practice since 1989.
- Patch 29 (one final state): L-132 (cable-wound structures whose length constraints admit one shape), L-133.
- Patch 30 (open result leaves paired with value leaves of the same topic, no search): L-134 to L-139.
- Patch 31 (faults that announce themselves): L-140 (inverters programmed with fault signatures so protection is decodable), L-141 (partly done).
- New leaves: V-1021, T-P50 to T-P54. All links graded maybe as proposals.

## 28 November 2026: seeded patches 23 to 27 by Opus worker F

- Territory: electronics, computing, optics, quantum. Five patches, 14 candidates, 13 web searches, summaries only.
- Added as L-142 to L-155 with the worker's own ratings in `gates`: one mid-high (L-148, a resistor network as a Laplacian preconditioner insensitive to device mismatch; close 2026 work exists and must be re-checked), seven mid, six low or low-mid.
- The worker's own verdict: nothing clearly bolder than the earlier mid-tier patches.
- Remarks added on L-015 and L-037.

## 28 November 2026: seeded patches 18 to 22 by Opus worker E

- Territory: nanoscience, soft matter, synthetic biology, chemistry. Five patches, 19 candidates, 15 web searches, summaries only; five candidates unsearched.
- Added as L-156 to L-174 with the worker's ratings in `gates`: seven high (L-156, L-157, L-159, L-163, L-167, L-171, L-172), nine mid, three low. Every high came from carrying a mathematics leaf into the territory.
- L-175 added by the coordinator from the worker's flag: slats with a proved error bound (RP-1338 with V-794), not searched.
- Remarks added on RP-1683, RP-1419, RP-1325 and L-171.
- Totals after the hour: 175 links, of which 47 were added in this run (patches 18 to 31).

## 28 November 2026: owner feedback on ranking

- The owner rejected power-system links at the top of a shortlist: market size attached to a control guarantee is not impact in their sense. Recorded as a ROOT remark. No grades changed.

## 28 November 2026: chemistry sweep, wave 1 (synthesis results)

- Owner asked for sweeps to expand the chemistry sections. Run as waves of three Sonnet workers, six single-topic passes each. `briefs/value_short.txt` regenerated first (984 values).
- Imported the result pass on six synthesis topics: 96 result leaves, 70 link hints. Each note read four to six pages in part; search summaries and memory are marked in the notes.
- Reported by the worker, unchecked: exact success probability of a synthesis plan is NP-hard; an earlier hardness proof for the assembly index was reported invalid; the chemical programming language's universality is shown for finite tapes only; a Wikipedia page says all twelve missing Hadamard orders below 2000 were constructed in August 2026 with AI assistance.

## 28 November 2026: chemistry sweep, wave 1 (analytical values, synthesis values so far)

- Imported the value pass on six analytical-chemistry topics (58 leaves) and the synthesis value notes finished so far: 112 value leaves, total 1,100.
- Worker's strongest analytical leaves: separating a thousand components by designing where each elutes (random placement needs twenty times the capacity); a sensor array read out for more substances than it has sensors; quantifying molecules with no reference standard; a structure generator returning all and only the molecules consistent with the spectra; a complete search for every crystal form of a drug.
- Next workers started as each finished: analytical results, physical-chemistry values.

## 28 November 2026: chemistry sweep, wave 1 complete (synthesis values)

- Synthesis value pass complete: 64 value leaves over six topics. Total value leaves 1,110.
- Worker's findings, unchecked: route planners score 99 percent on reaching purchasable material but 28 percent on step-by-step plausibility, so the bottleneck has moved to verifying routes; at 5 percent error per step, under 40 percent of product is flawless after 20 automated steps; on a clean set of 3,552 experiments, selectivity for a new substrate could not be learned and random descriptors did as well as computed ones; the robot laboratory's recipes worked 30 percent of the time, with 11 of 17 failures put down to slow kinetics.
- Wave 2 running: analytical results, physical-chemistry values and results.

## 28 November 2026: chemistry sweep, wave 2 (physical-chemistry results; partial imports of the other two lanes)

- Imported the physical-chemistry result pass (100 leaves over six topics) and the notes the other two wave-2 workers had finished: 163 result leaves and 45 value leaves in all. Totals: 1,155 values, 2,425 results, 1,301 link hints.
- Worker's findings, unchecked: designing a mixture's coexisting phases is a semidefinite programme with an infeasibility certificate, and designs with more condensed phases than solute species work in simulation; a certificate that designed phases are globally stable is open; any rate-equation system can be compiled to reactions of at most two reactants; a September 2026 preprint treats the Global Attractor Conjecture as still open; learned force models that do not conserve energy heat simulated water at about 7,000 billion kelvin per second.
- The worker says four of the six topics are thin in designed-object results; most open items are "a method with no error bound".

## 28 November 2026: chemistry sweep, wave 2 (physical-chemistry values)

- Imported the physical-chemistry value pass (62 leaves over six topics); the worker read no page in full. Remarks added on V-195 and V-196.
- Worker's findings, unchecked: designed control of nuclear spins by computed pulses works while the same mathematics for lasers acting on molecules has stalled at the design step; on real spectra a structure-from-spectrum model scored 0 percent untuned; a valid false-discovery rate for identifying small molecules is missing because no one knows what a decoy molecule is.

## 28 November 2026: chemistry sweep, wave 2 (analytical results)

- Imported the analytical-chemistry result pass (114 leaves over six topics, 70 link hints) and finished notes from the materials lanes.
- Worker's findings, unchecked: a theory of which receptor arrays carry the most information exists; reconstruction of a string from the masses of its substrings is a worked-out coding problem; the efficiency limit of magnetisation transfer under relaxation has an exact formula; the Rayleigh limit does not bound how well two light sources can be separated; a January 2024 single-author preprint claims the Pisot substitution conjecture (marked claimed, proofs not read).
- One page's figures (a comparison of separation energies) could not be reconciled with the Fenske equation and are flagged unverified in the note.

## 28 November 2026: chemistry sweep, wave 3 (materials values)

- Imported the materials value pass (59 leaves over six topics); no page read in full.
- Worker's strongest leaves, unchecked: a catalyst that beats the static rate maximum by oscillating its binding energies, and a catalytic ratchet past equilibrium conversion (a roadmap says experimental evidence is scarce); making any of about 330,000 predicted zeolites from a stated template and conditions; inverse design of interactions that assemble a given porous crystal; a crystal generator whose outputs are guaranteed local energy minima (about a third are today); predicting which crystal form actually forms.
- A 2026 survey says no deep generative model has an independently confirmed prediction-first materials discovery.

## 28 November 2026: chemistry sweep, wave 3 (materials results)

- Imported the materials result pass (101 leaves over six topics). Remarks added on the crystal-structure-prediction topic, V-026 and ROOT.
- Worker's strongest hints, unchecked: a complete, continuous, polynomial-time invariant of crystals is a precisely stated open construction with a list of counterexamples; programmed catalysis has exact two-state solutions and an open conjecture on the best waveform; a feedback condition for a stable lithium interface; exact redundancy-against-wiring regions for defective circuits, open beyond two defects.

## 28 November 2026: chemistry sweep, wave 4 (mixed-topic values)

- Imported the value pass on alloys, ceramics, composites, green chemistry, calibration and gels (63 leaves). The worker rates most of this lane weaker: obstacles are largely experiment, data or physics, and several leaves are from memory.
- Design-type leaves it singles out: a control law holding uniform temperature in fast sintering (runaway is thermal, not electrical); mixture decomposition with proved uniqueness under realistic shifts; instrument data designed to stay trilinear so unknown interferents do not matter; a route planner scoring life-cycle footprint during search.
- Last lane started: results for polymer physics, recycling, nanoparticle synthesis, two-dimensional materials, polymer sequence control and liquid crystals.

## 28 November 2026: chemistry sweep, wave 4 (soft-matter and nanoparticle values)

- Imported the value pass on polymer physics, polymer recycling, nanoparticle synthesis and block copolymers (39 leaves).
- Worker's strongest leaves, unchecked: a certificate that a wanted block-copolymer pattern beats every competing pattern in a given guide, and a guide and anneal plan with no kinetic traps; a monomer feed schedule computed to give a chosen nanoparticle size distribution; a certificate that a scattering pattern means one atomic structure; a calculator for the temperature above which any candidate polymer falls back to monomer.
- Two sweep lanes still running: mixed-topic results, soft-matter and nanoscience results.

## 28 November 2026: chemistry sweep, wave 4 results; container restart; patch run started

- The container restarted while the last two result lanes were running. Nine of their twelve notes were already on disk and complete; imported: 113 result leaves (alloys, ceramics, composites, green chemistry, calibration, polymer physics, polymer recycling, nanoparticle synthesis, two-dimensional materials). The two workers' reports were lost, so there is no summary of what they read beyond the notes' own Sources sections.
- Relaunched one Sonnet worker for the three missing result notes (gels, polymer sequence control, liquid crystals).
- Totals: 1,333 value leaves, 2,756 result leaves, 1,515 link hints. The chemistry sweep added about 350 value leaves and 610 result leaves.
- Started the patch run the owner asked for: two Opus workers, waves of five patches each, all four forms (seeded wide, two-note, random wide, same-topic pairs), chemistry first. Patch numbers from 32.

## 28 November 2026: chemistry sweep complete

- Imported the last three result notes (gels, polymer sequence control, liquid crystals): 62 result leaves. Totals: 1,333 value leaves, 2,818 result leaves.
- Remark on L-167 (weakened: arbitrary chain-length distributions were built in a flow reactor in 2020) and on V-830.
- Worker's findings, unchecked: a paste stops flowing exactly when the pressure gradient is below the yield stress times a geometric constant of the channel cross-section; the fewest joins needed to build a sequence equals the smallest-grammar problem (a 2026 proof); the standard liquid-crystal energy may have no minimiser for some constants.

## 28 November 2026: patch run, wave 1 (patches 32 to 41)

- Two Opus workers, five patches each on the new chemistry. 33 candidates added as L-176 to L-208, with each worker's rating in `gates`. Searches: 24 in total, summaries only; one page opened.
- Rated high by their workers: L-179 (a synthetic catalyst that proofreads), L-186 (setting several photoswitch species independently by colour and timing), L-192 (a temperature programme that lowers assembly error with no extra part types), L-196 (a hard-to-nucleate crystal reached by folding an easy parent crystal). Mid-high: L-182, L-193, L-197, L-199, L-206.
- Yield by form: seeded wide, six patches, 19 candidates, three high; two-note, one patch, three candidates, one high; same-topic pairs, two patches, nine candidates, none high; random wide, one patch, two candidates, none high. Recorded as a ROOT remark.
- Remarks added on RP-2095, V-1323 and V-799.
- Wave 2 started: patches 42 to 46 (life sciences and medicine with chemistry seeds) and 47 to 51 (nanoscience, materials, electronics, fabrication, optics).

## 28 November 2026: patch run, wave 2 first half (patches 42 to 46)

- Worker K: 18 candidates added as L-209 to L-226. 16 searches, summaries only. Rated high: L-213 (separation by proofreading), L-216 (identical droplets that break their own symmetry by a designed signalling rule), L-219 (a catalyst driven past equilibrium: least work and best waveform). Mid-high: L-209, L-220, L-224.
- Yield: seeded wide, three patches, ten candidates, one high; two-note, one patch, three candidates, one high; same-topic pairs, one patch, five candidates, one high.
- The worker reports that medical, agricultural and biomedical-engineering values gave nothing under any seed, because their models are fitted, and that it set aside engineered living cells after a safety stop.
- Wave 3 first half started: patches 52 to 56, working three veins deeper (energy spent for accuracy; behaviour fixed by structure whatever the parameters; tie-breakers) and two two-note patches.

## 28 November 2026: patch run, wave 2 second half (patches 47 to 51)

- Worker L: 13 candidates added as L-227 to L-239. Seven searches, summaries only. None rated high; mid-high: L-227 (reversible logic carried by flux quanta with a bound on re-timing cost) and L-237 (site shapes as a code, so many kinds of DNA origami are placed on a chip in one step).
- Yield: seeded wide, three patches, eight candidates, two mid-high; two-note, one patch, three candidates; random wide, one patch, two candidates from fourteen leaves.
- The worker notes that `COMP.theory.result.md` was written from memory with no sources, and that both its best candidates needed a result that is in no note.
- Next: patches 57 to 61, two of them seeded with celebrated constructions that are not yet in the tree.

## 28 November 2026: patch run, wave 3 first half (patches 52 to 56); second container restart

- The container restarted again mid-wave. Patches 52 and 53 were on disk; the worker was relaunched for 54 to 56 and the other worker restarted from patch 57.
- 16 candidates added: L-240 to L-243 (patch 52) and L-244 to L-255 (patches 53 to 56). About 13 searches, summaries only.
- Rated high: L-240 (fluid self-assembly of chips with staged checking, misplacement falling as a power of the stage count). Mid-high: L-244 (analog circuits whose answer does not depend on any capacitor value), L-247 (exactly k patches on a particle with identical sites, by programmed inhibition), L-250 (several chromatography runs decoded together as a tomography problem).
- Yield: seeded wide, three patches, ten candidates, one high and two mid-high; two-note, two patches, six candidates, one mid-high.
- The worker reports the tie-breaker vein largely used up, and that treating an instrument run as a measurement to design was the strongest move.

## 28 November 2026: patch run, wave 3 second half (patches 57 to 61)

- Worker N: 14 candidates added as L-256 to L-269. 12 searches, summaries only. None rated high; mid-high: L-256 (recognition units spaced on a Golomb ruler so synthetic sequence polymers copy without slipping), L-260 (a photoreactor whose braided strands are the light fibres, with a dose bound independent of size), L-265 (a layer twist fixed by a screw dislocation over a cone, so it cannot relax).
- Yield: seeded wide with outside results, two patches, six candidates, two mid-high; seeded wide, one patch, three candidates, one mid-high; two-note, one patch, three candidates; random wide, one patch, two candidates from fourteen leaves.
- Two starting ideas were found already published and dropped. Remarks added on V-620 and V-603.
- Running: patches 62 to 66 and 67 to 71 (the last carries chemistry results out to other fields).

## 28 November 2026: patch run, wave 4 first half (patches 62 to 66)

- Worker O: 15 candidates added as L-270 to L-284. 15 searches, summaries only. None rated high; mid-high: L-276 (proofs that no synthesis route exists, step-count lower bounds, and the fewest new reactions that open a route), L-279 (a graph rule for light emitters whose lowest excited state is a singlet), L-282 (two-sided certified bounds on the rate of crowded catalyst surfaces, rated mid to mid-high).
- Yield: seeded wide, three patches, nine candidates, one mid-high; two-note, two patches, six candidates, two mid-high.
- Measurement design mostly ran into existing practice and recent papers. Remarks added on V-610 and L-063.

## 28 November 2026: patch run complete (patches 67 to 71; totals)

- Worker R carried chemistry results out to other fields: 17 candidates added as L-285 to L-301. 14 searches, summaries only. None rated high; mid-high: L-285, L-288, L-291, L-294, L-297.
- Patch run totals: 40 patches (32 to 71), 126 proposed links (L-176 to L-301); 8 rated high and 24 mid-high by their workers. Yield by form is recorded as a ROOT remark. About three hours, two Opus workers at a time, two container restarts.
- The tree: 1,381 value leaves, 2,818 result leaves plus the T-P series to T-P159, 301 links.

## 28 November 2026: short view added

- `make_views.py` now also writes `v2/links_top.md`: the 7 links graded strong, then 22 proposals rated high and 33 rated mid-high by their proposer, each with its screen line and a pointer to the patch file. About 68,000 characters against 370,000 for the full article.

## 2026-11-28: links classified by kind of theorem

The owner asked for the links organised by the type of mathematical result each needs. Added a `result_type` column to `links.csv` (backup taken) and `result_types.csv` with 12 types and 33 subtypes, each with the shape of its theorem. `make_views.py` now writes `links_by_type.md`. The coordinator assigned all 301 links from their target text, one type each; nothing was re-read in the patch files and no searches were run.

Counts: reliability from unreliable parts holds 45 links, 3 of the 7 strong grades and 11 of the 22 proposals rated high. Certified computation holds 22 links and 9 of the 15 graded no. All seven strong grades fall in four subtypes: redundancy in space (3), port conditions (1), rules for many agents (1), complete geometric algorithms (2). The last has only 10 links in total. The high count under proofreading (6 of 14) is partly an effect of seeding several patches on that idea.

## 2026-11-28: patch 72, twenty unsearched candidates on the owner's seed

The owner offered a generalisation of the reliability finding: media whose programming language is too poor for people to use effectively. They asked for anything that came to mind to go into the link set for later review. Patch 72 adds 20 candidates (L-302 to L-321), each with a new value leaf and a T-P result leaf. No search was run for any of them and none is rated; the write-up says so. Types: nine on what global knobs can reach, five on contracts that compose, the rest spread.
