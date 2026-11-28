# ENG.electronics.memory-devices-and-storage-hardware: Memory devices and storage hardware (value pass)

## Before reading
This topic covers hardware that holds bits: DRAM (main memory), flash and 3D flash (solid-state drives, phones), hard disks and tape, the "emerging" memories (phase-change, resistive, magnetic, ferroelectric), storage-class memory between DRAM and flash, and the far-out media: DNA, holograms, glass, magnetic racetracks. The money is large and concrete: the memory and storage industry sells hundreds of billions of dollars a year, and the data-centre archive market (cold data that must last decades) is growing fastest. Already held: V-136 (codes matched to a device's real error pattern), V-288 (crossbar and molecular memory configured around defects), V-289 (self-timed memory arrays). I do not repeat those. From memory, the stalled or abandoned programmes are: Intel and Micron's 3D XPoint (Optane), discontinued 2021-2022; racetrack memory (IBM, from 2008), still a laboratory device; holographic disk storage (InPhase, bankrupt 2010); HP's memristor-based "The Machine"; universal memory in general; heat-assisted hard disk recording, which took about fifteen years; DNA storage, which works at megabyte scale but costs millions of dollars per gigabyte. Most of these failed for physics, cost or market reasons, not for want of a design result, and I say so for each. The best fit to the project's brief is DNA storage, where the field itself lists open coding-theory questions and where the molecular chemistry sets a price that coding can partly buy back; there is also a real "programmed molecule" angle.

## Sources
- S1 | https://arxiv.org/pdf/2310.04694 (Milenkovic and Pan, "DNA-Based Data Storage Systems: A Review of Implementations and Code Constructions", 2023) | read in full: no (abstract, introduction and motivation, the DNA punchcard discussion, the strand displacement computing section and the start of the existing platforms section read; the coding-theory sections and bibliography skimmed only) | the authors say the most important unresolved issues are the high error rates of synthesis, access and readout, and "the extremely high cost of DNA synthesis", which is sequential; "a satisfactory solution ... is still missing"; known designs "lack the computational capabilities required to support operations on data stored in molecular media"; strand displacement cascades leak and are limited to 6 or 7 consecutive steps. Chemistry and design mixed | new leaves: 4
- S2 | https://arxiv.org/pdf/2211.05552 (Shomorony and Heckel monograph, "Information-Theoretic Foundations of DNA Data Storage", 2022) | read in full: no (introduction and overview of existing systems, and the Extensions and Open Problems chapter including conjecture 3 and the section on very short molecules read; the capacity proofs in chapters 3 to 6 not read) | the authors say the demonstrated systems store megabytes and the alternatives that avoid synthesis (native DNA nicking, enzymatic synthesis, living cells) "scale to store more than a few bytes ... looks challenging"; synthesising 1 gigabyte in the earlier design cost an estimated 3.27 million dollars; cheaper, faster, higher-error synthesis and nanopore reading would need codes for channels with insertions and deletions, whose capacity "is a long-standing open problem" | new leaves: 3
- S3 | https://en.wikipedia.org/wiki/3D_XPoint | read in full: no (introduction, history, reception and the discontinuation section read; compatibility sections skimmed) | Micron stopped development in March 2021 "due to a lack of demand" in order to build products for the Compute Express Link interface; its Utah factory, never fully used, sold for 900 million dollars; Intel ended Optane in July 2022. The product itself was praised for low latency (3 to 15 microseconds). Market and cost, not design | new leaves: 1
- S4 | https://en.wikipedia.org/wiki/Racetrack_memory | read in full: yes (whole article text) | early devices moved magnetic domains up to 1000 times slower than predicted, traced to crystal imperfections that trap domain walls; domain walls stop at random positions; the current needed (over 100 million amperes per square centimetre) raises power above competing memories. Physics and materials, with notches and staggered wires as geometric fixes | new leaves: 1
- S5 | https://en.wikipedia.org/wiki/Holographic_data_storage | read in full: no (the technical aspects and commercialization sections read) | InPhase tested a 300 gigabyte drive in 2006 against Blu-ray's 100 gigabytes, repeatedly missed product dates, went out of business in February 2010 after about 100 million dollars; the article says it never convinced critics it had a viable market. Market, cost and materials | new leaves: 1
- S6 | search summary only (a Nano-Micro Letters review of selector devices and a Nano Research review of one-selector one-resistor cells, found by the one allowed search; pages not opened because publisher sites block) | read in full: no (search summary) | the summary said that the ovonic threshold switch selector can already meet requirements, and the resistive memory element is more often the bottleneck as cells scale; sneak currents are the central array problem | new leaves: 1

## Value leaves
### V: Archival DNA storage at a price within a few orders of magnitude of tape, by codes that make cheap, fast, error-heavy DNA writing and reading usable
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: data-centre operators, national archives, anyone keeping cold data for decades
- state: works at toy scale
- worth: speculative: S2 gives about 3.27 million dollars per gigabyte for synthesis in the 2017 architecture, against cents per gigabyte for tape, so the gap is the whole market; global archival storage runs to tens of billions of dollars a year (my estimate, not from a page)
- model: designed
- obstacles: synthesis is sequential and costly (chemistry and cost; S1 says no satisfactory solution yet); cheaper methods (light-directed maskless synthesis, nanopore reading) produce many insertions and deletions, and the capacity of an insertion-and-deletion channel is "a long-standing open problem" (S2); S2 conjectures the capacity of the whole shuffled and sampled channel but notes the tools in the monograph cannot prove the matching bound (design and theory question)
- practice: low-error expensive synthesis with outer Reed-Solomon codes and a unique index on each strand, megabyte scale (S1, S2)
- math: capacity-approaching codes and a proof of the capacity for the shuffling-plus-deletion channel; coded trace reconstruction codes
- mark: in source
- source: S1, S2

### V: Data stored in the counts of very short DNA molecules (the histogram of which molecules are present and how many), so that synthesis is cheap and no space is wasted on an address on each strand
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: DNA storage designers
- state: works at toy scale
- worth: speculative: S2 says synthesis cost drops sharply for short molecules that tolerate errors, which attacks the dominant cost
- model: designed
- obstacles: when molecules are very short, a unique index uses up much of each one, so the shuffled pool should instead be read as a histogram over all 2^L short strings, corrupted by a sampling (Poisson) channel; S2 poses this as an open problem section without answers (design and theory question)
- practice: strands of about 150 nucleotides with an index (S2)
- math: capacity and explicit codes for the histogram-as-codeword Poisson channel
- mark: in source
- source: S2

### V: Computation on data inside the DNA pool (search, filter, simple queries) without reading it all out, by strand displacement circuits that do not leak
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: archives that want to search without paying sequencing cost per query
- state: stalled
- worth: speculative: sequencing a whole pool to answer one query erases the cost advantage of cold storage
- model: designed
- obstacles: S1 states known designs "lack the computational capabilities required to support operations on data stored in molecular media"; leakage (wrong output strands released) limits cascades to 6 or 7 consecutive steps; error-correction methods for leakage were only recently described (S1). The authors treat it as a design problem of cascade circuits
- practice: strand displacement circuits of a few layers; sequencing then computing in silicon
- math: a leakage-robust cascade design with proved correctness for a stated leakage rate; error-correcting molecular logic
- mark: in source
- source: S1

### V: Large DNA archives with random access: tens of thousands of non-interfering addresses (primers) so any file can be pulled out without disturbing or reading the rest
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: DNA storage designers
- state: works at toy scale
- worth: speculative: without random access an archive is read all at once or not at all
- model: designed
- obstacles: random access uses polymerase chain reaction with address primers; S1 says primer design from a coding-theory viewpoint "played a crucial role in scaling up" but the approach loses information of some kinds (as noted in S1) and larger file counts push the combinatorial constraints (distinctness, temperature, no self-pairing) harder (design question; I have not read the numbers)
- practice: libraries of a few hundred to thousands of primers, designed by search
- math: large constrained primer codes with provable non-interference, and prefix-synchronised block codes
- mark: in source
- source: S1

### V: Rewritable storage on native DNA (nicks on natural DNA copies, no synthesis), at more than a few bytes
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: low-cost molecular memory builders
- state: works at toy scale
- worth: speculative: the idea avoids synthesis cost, the dominant cost (S1), by using DNA grown in bacteria
- model: designed
- obstacles: S2 says scaling this approach (and enzymatic synthesis and living-cell storage) "to store more than a few bytes of data currently looks challenging"; S1 records a moderate density loss against standard DNA storage and lists constraints on nick placement that keep the strands stable (coding and chemistry mix)
- practice: DNA Punchcards on E. coli fragments, rewriting by strand displacement (S1)
- math: codes for nick positions with distribution and stability constraints; set codes
- mark: in source
- source: S1, S2

### V: Higher density molecular storage from an enlarged alphabet (modified DNA bases or two-polymer symbols) read by ordinary nanopore or mass spectrometry devices
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: DNA and polymer storage developers
- state: works at toy scale
- worth: speculative: more bits per synthesis step lowers per-bit cost
- model: fitted
- obstacles: S1 says the main challenge is adapting readout (sequencers) to the new symbols, and for synthetic polymers the synthesis is still sequential and few enzymes work on them; experiments and chemistry first, coding second. Weak leaf, mainly experiment
- practice: modified bases read with deep-learning base callers; polymers read by tandem mass spectrometry or nanopores (S1)
- math: codes for asymmetric multi-level channels read by learned classifiers; mass-error-correcting codes (S1 mentions)
- mark: in source
- source: S1

### V: Byte-addressable persistent memory whose software model gives ordinary programs crash-safe state with no expert effort, so the next storage-class memory is usable on day one
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: database and operating-system vendors; whoever builds the next persistent memory (including over the Compute Express Link interface)
- state: abandoned
- worth: speculative: Micron sold its factory for 900 million dollars (S3) after 3D XPoint, a failure whose cost was partly in what software had to be rewritten
- model: designed
- obstacles: S3 gives the stated reason as "lack of demand", a market and cost cause; the page does not blame software. The software-model reason is my own conjecture, taken from the titles of papers I saw in the arXiv list (lessons learned from Optane in databases, minimally ordered durable data structures) and not read
- practice: persistence libraries and crash-consistency fixes written by hand per data structure
- math: a verified programming model for persistent memory under failures, with a compiler that inserts the minimum ordering and flush operations
- mark: own
- source: S3

### V: Crossbar memory arrays whose read and write margins are proved for every stored data pattern at a given array size, wire resistance and selector shape, so array size is set by calculation and not by trial fabrication
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: designers of cross-point memory (the structure Optane used)
- state: works at cost
- worth: speculative: array size sets density per area and cost per bit
- model: designed
- obstacles: sneak currents through unselected cells are the central array problem (S6, search summary only, not read); S6 says selector devices already meet requirements and the memory element is the usual bottleneck, which makes this mainly a device question. Weak leaf; check against the held crossbar leaf V-288
- practice: circuit simulation with worst-case data patterns
- math: worst-case margin bound as a function of nonlinearity, wire resistance and array dimension
- mark: in source
- source: S6

### V: Racetrack (domain wall) memory that is read correctly despite random domain-wall stopping, by codes for shift errors, which behave like insertions and deletions
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: builders of high-density, low-endurance-limit memory
- state: stalled
- worth: speculative: racetrack was predicted to beat other emerging memories in density-times-speed (S4: effective 4 F² cell against 5.8 F² for phase change)
- model: fitted
- obstacles: S4 blames imperfections in the wire that trap domain walls, giving speed up to 1000 times lower than predicted, random stopping positions, and current over 100 million amperes per square centimetre (physics and materials). The coding idea is my own: random stopping makes the stored bit string suffer deletions and duplications, the same channel S2 calls a long-standing open problem. I found no source that tries it for racetracks
- practice: notches and staggered nanowires to pin domain walls (S4)
- math: synchronization-error-correcting codes for shift-register memories
- mark: own
- source: S4

### V: Holographic disk storage with page-level codes that remove crosstalk between stored pages, restoring it as a competitive archive medium
- topic: ENG.electronics.memory-devices-and-storage-hardware
- wants: archive operators
- state: abandoned
- worth: speculative: InPhase tested 300 gigabytes per disk against 100 for Blu-ray in 2006 (S5)
- model: fitted
- obstacles: S5 reports repeated delays, bankruptcy after about 100 million dollars and no proven market (market and cost); the crosstalk coding idea is my own and I did not find the technical failure reason in the page. Weak leaf: obstacle is mainly cost and market
- practice: image-like two-dimensional coding and error correction in the drives built
- math: two-dimensional constrained codes with bounded interference
- mark: own
- source: S5

## Impressions
The strongest material is DNA storage: it is a capability that exists at megabyte scale, that costs millions of dollars per gigabyte, and whose authors list coding and circuit-design problems as the way forward (the insertion-and-deletion capacity, very short molecules, leak-free molecular circuits). It is also the leaf group where a mathematical result is plausibly decisive, though chemistry cost remains the largest term. A page overturned one belief: I thought Optane failed for technical reasons or software; the article on 3D XPoint gives lack of demand and calls the product well-reviewed on speed, so that leaf is only a conjecture. For racetrack, holographic and storage-class memory, the failure was physics, cost or market, so I record weak leaves and keep them honest. The one mathematical bridge across the topic is that shift errors in racetrack memory and strand errors in DNA are both insertion-and-deletion channels, whose capacity is open.

## Not covered
Glass and ceramic archival storage, heat-assisted and shingled hard disks, magnetic tape, resistive memory device physics, DRAM scaling, flash coding at 4 and 5 bits per cell (partly held in V-136), 3D NAND layer scaling and error correction, and the HP memristor "The Machine". I did not read the publisher-hosted reviews on selectors. The monograph's capacity proofs were not read.
