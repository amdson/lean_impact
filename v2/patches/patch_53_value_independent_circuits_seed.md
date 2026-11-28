# Patch 53 (seeded wide): behaviour fixed by structure whatever the parameters, carried to analog circuits, electrochemistry, materials synthesis and sensors

Written 28 November 2026 by patch worker M (Opus), in the form of patch 5 (form S).

**Seed:** one result type, "a property of the output that holds for every value of the parameters, because of the wiring". Patch 46 used it for cell-free reaction networks; this patch carries it elsewhere. Leaves read in full: rate-independent computation (functions computed by continuous chemical networks whose output does not depend on any rate constant are exactly the piecewise rational linear functions; `CHEM.nano.molecular-programming-and-chemical-react.result.md`); the classification of every network that adapts perfectly for all rate constants into "opposer" and "balancer" modules (Araujo and Liotta 2018; `LIFE.synthetic.result.md`); "gears" and "topology fixes the forces" (the efficiency of each closed reaction cycle and the number of thermodynamic forces are fixed by the stoichiometric structure; `CHEM.nano.molecular-machines-and-motors.result.md`, `CHEM.physical.reaction-kinetics-and-mechanisms.result.md`); realisability and non-uniqueness of impedance spectra by passive circuits (`CHEM.physical.result.md`, `CHEM.physical.electrochemistry.result.md`); the Poincare-Hopf count for residue-curve maps (`ENG.chemical.result.md`); phantom-network elasticity, modulus equal to kT times the cycle rank whatever the strand lengths (`CHEM.soft.polymer-physics-and-rheology.result.md`).

**Values read in full** (twelve sections, six subfields): in electrochemistry, alternating-polarity electrosynthesis, the impedance scheme that fixes one model (V-1150), one electrode that tells several species apart, and electrochemical scale-up; the battery lifetime-from-design leaf; in analog design, blocks that move to a new manufacturing node by parameter swap (V-906), a proved-sufficient set of corners (V-913) and field-programmable analog arrays; the cartilage-grade hydrogel; gyroscopes safe against nonlinear mode coupling over the tolerance range; the chemical timer from a uniform start; in nanoparticle synthesis, the monomer feed schedule, the scale-up rule (V-1328), growth without coalescence and the shared protocol between robots (V-1330). Patch 46 read for overlap.

**Method:** one web search and one free arXiv query (titles only); no page opened. Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine and unchecked.

**The question asked of each value:** where does a capability fail because its behaviour depends on numbers that scatter (component values, rate constants, batch amounts), and could the wiring be chosen so that the behaviour no longer depends on them at all?

## Candidates, in my order

### M-5. Analog computation whose answer does not depend on any capacitor value: the class of functions switched-capacitor programs can compute exactly whatever the capacitances, and a compiler into it

- **Where it came from:** the rate-independent computation theorem read against the analog-design leaves. In a reaction network the rates scatter and stoichiometry is exact; in an analog chip the component values scatter (mismatch is the precision limit of analog circuits) and charge conservation is exact. So the question carries over word for word: which functions can a circuit compute whose output is independent of every component value? Isolated answers exist (from memory, Li, Gregorian and Temes 1984 for a capacitor-ratio-independent algorithmic converter; the search found patents for ratio-independent amplifiers), but each is a trick.
- **Capability:** analog front ends, data converters and in-memory multiply-accumulate arrays whose accuracy is set by the switching sequence and not by matching, so they need no trimming or calibration and move to a new manufacturing node by changing nothing (V-906), with precision bought in clock cycles instead of area.
- **Model:** designed: capacitors of unknown value, ideal switches, amplifiers of stated finite gain, and a clocked sequence of switch configurations. Charge conservation at each isolated node is exact.
- **Failure:** inside the model. Ordinary switched-capacitor circuits compute capacitor ratios, so their gain error equals the mismatch (about 0.1 percent at best, from memory), which caps precision near ten bits without calibration; calibration is per chip and drifts.
- **Target:** (a) the exact class of maps from input voltages to output (over a fixed number of clock phases) that an ideal switched-capacitor program computes for every positive capacitor value, the analogue of "piecewise rational linear" for reaction networks (a guess: integer-coefficient linear maps and the sign tests built from them); (b) the fewest capacitors and phases to compute a given map in that class, with a lower bound; (c) a compiler from a target (an N-bit conversion, a weighted sum with integer weights) to a program; (d) the error due to what lies outside the model (finite amplifier gain, charge injection, leakage) as an explicit term that does not grow with the mismatch.
- **Search result:** one search. Ratio-independent amplifiers and gain stages exist as patents and circuits; no characterisation of the value-independent class and no compiler were found. Not checked: the 1980s switched-capacitor synthesis literature in full.
- **Worth:** speculative. A guess: if a useful class (integer-weighted sums and comparisons) is value-independent, high-precision analog computation and conversion would no longer need matched layout or calibration, which is the main cost of analog design. Weak claim to novelty if the class turns out to be what designers already use.
- **Weak point:** amplifier gain and charge injection are the next error terms, and practice already handles them with chopping and correlated double sampling; the gain may be smaller than the mismatch argument suggests.
- **Kin:** RP-1394 (rate-independent computation), K-17 of patch 46 (rate-independent diagnostics), L-143 (mismatch shaping in time for analog multipliers), L-107, V-906, V-910.

### M-6. A supersaturation buffer: a precursor network that holds the growth monomer at one concentration whatever the batch size, particle number and precursor amount

- **Where it came from:** absolute concentration robustness (Shinar and Feinberg 2010, from memory; a structural condition under which one species has the same steady-state concentration whatever the total amounts) and the perfect-adaptation classification, read against the nanoparticle leaves. The scale-up leaf (V-1328) says the size distribution changes when a recipe moves to a larger reactor; the shared-protocol leaf (V-1330) says recipes are often not reproducible; the feed-schedule leaf says faster monomer supply focuses sizes. All three depend on the monomer concentration, which today depends on amounts, particle count and mixing.
- **Capability:** nanoparticle syntheses (quantum dots, metal particles) whose size distribution is the same at every scale and in every laboratory, because the monomer level that drives growth is fixed by the chemistry of the precursor network rather than by how much was added or how many particles there are.
- **Model:** designed in structure (which precursor, release and consumption steps exist), fitted in rates. The structural property is exactly the kind that survives fitted rates.
- **Failure:** inside the model. Growth consumes monomer at a rate proportional to the total particle surface, which changes as particles grow and differs between batches; with a plain precursor the monomer level falls and the distribution broadens (Ostwald ripening, from memory).
- **Target:** (a) a release network for the monomer, with the opposer (integral feedback) structure of the classification theorem, whose steady monomer level is independent of the growth sink, of the precursor amount and of volume; (b) a proof, in the population-balance model, that under that network the size distribution after a given time is the same for any particle number below a stated bound; (c) the error from mixing inhomogeneity and temperature, which the structure does not remove.
- **Search result:** one arXiv query: about thirty titles on absolute concentration robustness, all biochemical or mathematical, one on "absolutely robust controllers for chemical reaction networks"; none on materials synthesis. Slow-release precursors are practice (from memory), but as a rate effect, not a structural buffer.
- **Worth:** speculative, moderate. A guess.
- **Weak point:** the set-point still depends on rate constants, so temperature control remains; chemistry that realises the opposer structure for a real metal or semiconductor precursor may not exist. Close in spirit to K-16 (structural cofactor balance).
- **Kin:** RP-1128 (perfect adaptation classification), K-16 of patch 46, L-167 and L-201 (feed programmes for distributions), V-1328, V-1330.

### M-7. Worst-case sign-off from the circuit's sign pattern: a structural test that the worst case of an analog block lies at a corner of the parameter box, for every component value

- **Where it came from:** V-913 (a proved-sufficient set of corners) read against the seed. Monotone systems theory (from memory; Kamke, Hirsch, and Angeli and Sontag) gives sign conditions on the interaction graph under which the response is monotone in each parameter whatever its value; then the worst case is at a vertex.
- **Capability:** analog sign-off from a few corner simulations with a proof, instead of hundreds of corners and Monte Carlo runs.
- **Model:** designed (circuit equations from the netlist).
- **Failure:** inside the model: the source leaf says the obstacle is that performance is not monotone in all parameters.
- **Target:** a graph test on the small-signal or large-signal circuit equations that certifies monotonicity in a named subset of parameters for all values, and a decomposition that isolates the non-monotone parameters so that only those need sampling.
- **Search result:** no search run.
- **Worth:** low to moderate; a guess.
- **Weak point:** a guarantee added to a practice that works (corner lists by experience), which the owner marks down.
- **Kin:** V-913, L-033.

## Considered and not written up

- **Impedance scheme that fixes one model (V-1150):** a structural identifiability theorem with spectra at several states of charge is possible, but it is a measurement guarantee on a fitted model.
- **Gears carried to paired electrolysis:** a mediator network with a single closed fuel-to-product cycle would have its selectivity fixed by structure; real electrodes have side reactions outside any designed network.
- **Fold-change sensing against gain drift:** structurally exact, but trivial in electronics (logarithm and high-pass filter); only a molecular version would be new, and that is close to K-17.
- **Phantom modulus and cartilage hydrogels:** fatigue threshold as a minimum cut of the network graph is attractive, but K-13 of patch 45 covers the hydrogel.
- **Gyroscope internal resonances:** frequency ratios of one-material structures are invariant to uniform modulus and thickness errors, but the dangerous errors are non-uniform; robust design, practice.
- **Electrochemical scale-up, alternating-polarity electrosynthesis:** similarity theory and waveform control on fitted models; no structural theorem fits.
- **Chemical timer from a uniform start:** a structural impossibility already exists; the open question is in the molecular-programming field already.
- **Calibration-free coulometric sensors:** total charge is independent of electrode rates, a structural measurement, but thin-layer coulometric sensors exist (from memory).

## What I noticed

- The cleanest transfer was formal: "rates scatter, stoichiometry is exact" in chemistry becomes "component values scatter, charge conservation is exact" in switched-capacitor circuits. M-5 asks the reaction-network question of circuits, and the answer would be a new design class rather than a guarantee.
- Most electrochemistry leaves are fitted-model problems with no wiring to choose; the seed had little purchase there.
- Yield: one mid-high (M-5), one mid, one low.

## Sources for the searches

- https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7629838 , https://patentimages.storage.googleapis.com/1e/a5/26/e2145bb9ad84ac/US5424670.pdf , https://en.wikipedia.org/wiki/Switched_capacitor , https://www.seas.ucla.edu/brweb/papers/Journals/BRWinter17SwCap.pdf (ratio-independent switched-capacitor circuits)
- https://export.arxiv.org/api/query?search_query=all:%22absolute+concentration+robustness%22 (titles only)
