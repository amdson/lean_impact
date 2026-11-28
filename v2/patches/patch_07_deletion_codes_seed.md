# Patch 7: codes for lost and inserted symbols, and for memory that can only be written once, as a seed

Written 28 November 2026 by patch worker A, in the seeded wide form of patch 5.

**Result: weak patch.** The seed found two candidates, and both rate mid or low. The searches showed that for the most natural uses, practice or earlier theory already covers much of the ground. I report it as found.

**Seed:** one result type from `v2/notes/MATH.info.result.md`: codes for synchronisation errors, where symbols are lost or inserted and the reader no longer knows where it is in the string. Leaves read in full: codes correcting a fixed number of deletions (the best constant is open for three or more); explicit two-deletion codes; the Varshamov-Tenengolts single-deletion code; the unknown capacity of the deletion channel; trace reconstruction (how many independently corrupted copies are needed to recover a string, with an exponential gap between the bounds); coded trace reconstruction; constrained codes and capacity for DNA storage. Two neighbouring leaves, also read in full: codes for memories with drift or shift errors, and codes for memory with stuck cells (the writer knows the defects, the reader does not, and almost nothing is lost).

**Values read in full (six sections, four subfields):** cells followed through an embryo with no tracking errors (V-540) and lineages with an error bar on every link (V-543) from LIFE.molecular; memory with codes matched to drift (V-136) from ENG.electronics; holographic data storage (V-339) from PHYS.optics; brain implants that decode for years without recalibration and the plug-and-play bedside devices from ENG.biomedical and MED.devices (the brain-implant section was read from its title and one search only).

**Method:** three searches, summaries only; no page opened. Nothing is verified. Worth statements are guesses. Statements marked "from memory" are mine and unchecked.

## Candidates, in my order

### B1. A molecular recorder inside living cells that writes an ordered history of events, designed as a code

- **Where it came from:** V-540 and V-543 want every cell of an embryo traced, and the note says errors compound over time in microscope tracking. The other route is to have each cell write its own history into its genome. Recent recorders insert a short barcode at a moving write position, so each new insertion lands after the previous one and the order of events is kept (the "DNA Typewriter" design, Shendure's group, 2023, from memory). Read as a channel this is exactly the seed: a write-once tape, where writes are sometimes skipped (a deletion), the symbol written is partly random, and the tape is read many times from many sister cells, each a noisy copy of their common ancestor's tape (a trace-reconstruction problem on a tree).
- **Capability:** the full family tree of every cell in an organism or organoid, plus a time-stamped record of which signals each cell saw, read out by sequencing at the end, with no microscope.
- **Model:** partly designed. The tape layout, the barcode alphabet, the editing rates and the number of tapes are designed; the editing biology (efficiency, outcome distribution, silencing) is measured.
- **Failure:** inside the designed part: the tape fills, early events are underwritten and late events overwritten, skipped writes make two lineages look alike, and reconstruction errors grow with depth. The note's "errors compound over time" moves from tracking to reading the tape.
- **Target:** for a recorder with stated write probability, skip probability and barcode alphabet, the largest number of cell generations (or events) recoverable with tree-reconstruction error below a stated level; a recorder design (write rates set by generation, alphabet, number of parallel tapes, a code across tapes) that attains it; and a reconstruction algorithm with a proved per-branch confidence, which is V-543's "error bar on every link".
- **Search result:** information theory of lineage recorders exists for the older design with independent edit sites: trackable depth is limited because unedited sites run out exponentially; the optimal edit rate for N generations is about 1/N; reconstruction bounds exist (Gong, Yosef and others, 2021) and a later paper says they overestimate the information needed. A 2025 paper treats recorders that capture the order of edits and says editing rates need careful calibration when target sites are few. I found no design of an ordered recorder as a code with a proved capacity, nor a use of deletion codes or trace reconstruction on trees.
- **Worth:** speculative. Whole-organism lineage maps are a large scientific goal; economic value is indirect.
- **Weak point:** the owner marks down anything limited by laboratory experiments, and editing efficiency and cell toxicity are laboratory problems. Part of the target is a refinement of existing theory, not a new object.
- **Kin:** V-540, V-543; L-003 (same laboratory weakness).

### B2. Radios with no quartz crystal, made to talk by codes for a clock that drifts

- **Where it came from:** every wireless sensor carries a quartz crystal to keep time, and the crystal is a large share of the size and cost of the smallest sensors. Single-chip radios with no crystal exist (the Single-Chip Micro Mote from Pister's group in Berkeley), but their on-chip oscillators drift by up to 16,000 parts per million with temperature. A receiver whose clock runs at the wrong rate gains or loses symbols, which is the seed's deletion and insertion channel.
- **Capability:** a complete radio sensor on one grain-sized chip with no external parts, at a few cents, for "smart dust", tags and implants.
- **Model:** designed (modulation, code, synchronisation protocol).
- **Target:** codes and a matching low-power decoder for the channel of a slowly drifting clock, with a proved rate close to that of a synchronised link and a stated drift tolerance, so that no frequency calibration is needed.
- **Search result:** largely covered. Shaviv, Özgür and Arbabian (2018) studied communication with crystal-free radios and show that suitable codes can approach synchronous performance without tracking the clock. In practice the Berkeley group cut the drift from hundreds of parts per million to about 10 by calibration and digital compensation, enough to run a standard synchronised network stack. Marker codes for insertions and deletions on asynchronous sensor links also exist (Yang and Kliewer, 2016).
- **Worth:** small as a target. Calibration already gets most of the benefit, which the owner marks down.
- **Kin:** none in the tree.

## Considered and not written up

- **Brain implants whose recorded neurons drift between electrodes (read as symbols moved, lost and gained):** unsupervised alignment methods already keep decoding stable for weeks to months without recalibration (Degenhart and others 2020; the NoMAD method, 2025), and the model of the brain is fitted, not designed.
- **Very cheap, very error-prone DNA synthesis made usable by codes:** photolithographic synthesis with heavy errors and strong decoding has been shown (Antkowiak and others, 2020, from memory); the remaining limits are cost of synthesis and reading speed, outside the model.
- **Racetrack (shift-register) magnetic memory, whose over- and under-shifts are deletions and insertions:** codes for it exist (Chee, Kiah, Vardy, Yaakobi and others, about 2018, from memory), and the stall is said to be device physics (from memory, unchecked).
- **Holographic storage (V-339):** the source puts the failure in materials, motors and lasers; the media model is fitted.
- **Memory with stuck cells, applied to defective self-assembled hardware:** already the subject of L-064, L-079 and L-080.
- **A replicating information polymer that keeps a message through many noisy copies by a code:** with no chemical decoder the code cannot act; selection would be the decoder, which is biology, not design.

## What I noticed

- The deletion-code results are deep but their natural homes (DNA storage, racetrack memory, drifting clocks) are either already worked by coding theorists or stopped by physics and cost. The one place where the seed looks new is B1, where the tape is written by the cell itself and read through many sister copies, and that place is held back by laboratory biology.
- Seeds that are polished results of a mature field travel less well than seeds that are design rules from engineering (compare patch 6). The coding community has already carried its own results to every storage medium I thought of.
- Cost: about 12,000 characters read, three searches.

## Sources for the searches

- https://arxiv.org/pdf/1805.08284 , https://people.eecs.berkeley.edu/~pister/publications/2020/ChangIndustrial_IoT_Crystal-Free2020.pdf , https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7181167/ , https://web.njit.edu/~jkliewer/paper/YK_ISTC2016.pdf (crystal-free radios)
- https://www.biorxiv.org/content/10.1101/538488.full.pdf , https://www.biorxiv.org/content/10.1101/2021.11.21.469464.full.pdf , https://www.biorxiv.org/content/10.1101/2025.01.14.632902.full.pdf (lineage recorders)
- https://users.ece.cmu.edu/~byronyu/papers/DegenhartBishopNatBME2020.pdf , https://pubmed.ncbi.nlm.nih.gov/40389429/ , https://elifesciences.org/articles/84296 (brain implant drift)
