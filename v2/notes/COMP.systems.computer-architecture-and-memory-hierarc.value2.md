# COMP.systems.computer-architecture-and-memory-hierarc: Computer architecture and memory hierarchies (value pass)

## Before reading
Computer architecture designs the processor, its caches, memory, interconnect and the rules (coherence, consistency, address translation) that make many cores share memory correctly. The money is enormous: the memory system sets the speed and energy of nearly all computing, and memory is a major share of data-centre cost. Held already in the tree: cache coherence verified for all core counts (V-071), programs on persistent or pooled memory that are crash-consistent (V-651), and atomic multi-location updates in hardware that always make progress (V-656), which is the abandoned hardware transactional memory story. So I looked at other stalled programmes. Before searching I listed: processing in memory (compute inside the memory chip, proposed for four decades and still not mainstream); disaggregated memory pools over fast networks and the CXL (Compute Express Link) standard; processors whose timing can be bounded for aircraft and cars (multi-core chips broke this); memory-centric accelerators for linked data structures; prefetchers that fail on irregular data; distributed shared memory (abandoned in the 1990s, now returning in CXL 3.0); and learned cache policies with no guarantee.

## Sources
- S1 | https://arxiv.org/pdf/1802.00320 (Ghose et al., Enabling the Adoption of Processing-in-Memory: Challenges, Mechanisms, Future Research Directions, 2018) | read in full: no (introduction, section 1 and 2 on key issues, start of the in-memory pointer-chasing section, conclusion; evaluation sections not read) | authors say two issues block adoption: in-memory logic cannot reach the processor's address translation hardware or its cache coherence, and naive fixes either cost all the benefit or change the programming model so adoption becomes "very difficult". Design questions, with proposed designs (IMPICA, LazyPIM) | new leaves: 3
- S2 | https://arxiv.org/pdf/2012.03112 (Mutlu et al., A Modern Primer on Processing in Memory, 2020; the version fetched is a 2024-or-later revision, 'sixteen years of research') | read in full: no (conclusion, section 8 opening on adoption challenges, and the section on SimplePIM; the rest of this several-hundred-page text not read) | authors say the "mindset and infrastructure shift" from processor-centric to data-centric computing is "the largest challenge"; a library on a real product (UPMEM) cut code length 4.4 times against hand-optimised code | new leaves: 1
- S3 | https://ar5iv.labs.arxiv.org/html/2305.03943 (Maruf and Chowdhury, Memory Disaggregation: Advances and Open Challenges, 2023) | read in full: no (abstract, introduction, challenges section, the open challenges section, conclusion; middle survey sections not read) | authors say memory utilisation at large providers is 40 to 60 percent; half the working set missing from memory slows programs 8 to 25 times; remote memory over networks is microseconds against 80 to 140 nanoseconds; they list open problems on access granularity, quality of service, rack-wide page temperature, sharing and consistency. Mostly design and software | new leaves: 4
- S4 | https://en.wikipedia.org/wiki/Worst-case_execution_time | read in full: yes (the whole page, about 12,000 characters) | the page says finding a worst-case time by analysis is equivalent to the halting problem in general; caches, branch prediction and pipelines that speed the average case make tight bounds difficult; multi-core makes tight static bounds "particularly difficult"; practitioners add a 20 percent margin with "very little justification" | new leaves: 2
- S5 | https://en.wikipedia.org/wiki/Transactional_memory | read in full: no (hardware section only) | page says Intel's transactional extensions were defective in two processor generations and were disabled; already covered by V-656 | new leaves: 0
- S6 | web search summaries (processing in memory adoption; CXL memory pooling) | read in full: no (search summary) | pointers; the summary also notes a dispute about whether memory pooling pays for itself | new leaves: 0

## Value leaves
### V: Memory chips that run ordinary programs near the data, with virtual addresses and coherence handled by the hardware, so no programmer has to change the code
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: data-centre operators and database, graph and AI software makers
- state: stalled
- worth: speculative: S2 says data movement is a major share of system energy; S3 says memory is a main driver of data-centre cost
- model: designed
- obstacles: S1's authors say in-memory logic lacks the processor's address translation and coherence; naive solutions "undo the benefits" or break the programming model; PIM "has been proposed for at least four decades" without wide adoption (S6 summary of the same authors). S2's authors add that the biggest obstacle is the shift of mindset and infrastructure. The authors themselves propose solutions (IMPICA, LazyPIM); the adoption judgement is Mutlu's group's, an interested party
- practice: PIM kernels marked by hand, data made non-cacheable, small research products (one real product, UPMEM, named in S2)
- math: a coherence protocol with a proved correctness and bounded traffic for processor-plus-memory-logic shared memory
- mark: in source
- source: S1, S2

### V: Automatic placement of data and code for in-memory computing, so that each unit of work finds its data in the same memory stack with no programmer annotation
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: PIM users
- state: works at toy scale
- worth: speculative: needed for any PIM gain on irregular data
- model: designed
- obstacles: S6 summary of the same authors calls for "programmer-transparent data mapping"; S1 shows pointer-based structures serialise accesses so in-memory accelerators idle (design question)
- practice: manual mapping
- math: a placement algorithm with a proved approximation of communication cost
- mark: in source
- source: S1, S6

### V: Prefetching or in-memory traversal that hides latency for linked data structures (trees, hash tables, graphs) with a guarantee, whatever the structure
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: database and graph software
- state: stalled
- worth: speculative: S1 notes pointer chasing is a significant bottleneck of key-value stores, databases and graph processing
- model: designed
- obstacles: S1 says prefetchers for linked structures fail when the structure diverges at each node, aggressive ones consume the bandwidth, and each works for only some structures (design question); decades of proposals cited
- practice: prefetch heuristics; hand-restructured data
- math: a traversal engine with proved latency independent of structure shape, under a stated pointer model
- mark: in source
- source: S1

### V: Rack-scale memory pools whose access granularity adapts, so that small writes do not move whole pages
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: cloud operators
- state: works at toy scale
- worth: S3: memory utilisation of 40 to 60 percent at hyperscalers; Snowflake reports 70 to 80 percent unused on average; so a successful pool could cut memory purchases by a large fraction
- model: designed
- obstacles: operating systems manage 4 kilobyte pages, while applications write only 1 to 8 of 64 cache lines of a page (S3); fine-grained access raises metadata cost. A cost debate is noted in S6. S3's authors call for transparent dynamic granularity (design question)
- practice: page-granular remote memory with dirty-data amplification
- math: an online algorithm for choosing granularity with a proved competitive ratio
- mark: in source
- source: S3

### V: Page placement across several memory tiers across a whole rack with proved performance, without per-application tuning
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: cloud operators
- state: works at toy scale
- worth: speculative: same as above
- model: designed
- obstacles: S3 says no mechanism exists to find "cluster-wide relative page temperature", and deciding the fraction of memory per tier over an application's life is "challenging", more so with several applications (design question)
- practice: per-server heat tracking, hot-versus-cold two-level policies
- math: tiering policies with proved bounds on slowdown against the best fixed placement
- mark: in source
- source: S3

### V: Shared memory across hosts (CXL 3.0 style) that avoids the overhead and complexity that killed distributed shared memory
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: cloud and AI cluster operators
- state: abandoned
- worth: speculative: avoids copying data between machines
- model: designed
- obstacles: S3 says sharing "results in significant overhead and complexity" that "plagued classic distributed shared memory", and the authors advise avoiding it unless needed. So the earlier abandonment is documented there; whether a design can avoid it is open (design question)
- practice: avoid sharing; message passing
- math: a coherence scheme whose traffic is bounded by actual sharing, not by the memory size
- mark: in source
- source: S3

### V: Processors that come with a timing guarantee: a tight, checkable bound on the worst-case run time of any program on multiple cores sharing caches and memory
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: makers of aircraft, car and industrial control systems; certification bodies
- state: stalled
- worth: speculative: safety-critical software uses a 20 percent margin "with very little justification" (S4); multi-core chips are entering cars and aircraft
- model: designed
- obstacles: S4 says features that speed the average case (caches, branch prediction, pipelines) make tight bounds hard and "particularly difficult" on multi-core; in general the problem is equivalent to the halting problem; hardware timing details are often withheld by vendors (my addition). Certification relies on validation suites. This is a design question: a processor could be designed for analysability
- practice: end-to-end measurement plus safety margins, tool-based static analysis for simple chips
- math: a processor model and cache and bus arbitration scheme with a proved upper bound on interference between cores, with analysis exact for that model
- mark: in source
- source: S4

### V: A published, validated timing specification for commercial processors, so that analysis tools are checked against the vendor's model
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: certification authorities and real-time software teams
- state: stalled
- worth: speculative: unknown
- model: designed
- obstacles: S4 says certification uses model validation suites; the vendor details are not public (S4 mentions the implementation of at least one extension is withheld; that is about transactional memory in S5, not timing, so this reasoning is mine). Coordination mostly, partly design
- practice: validation suites, measurement
- math: none seen
- mark: own
- source: S4

### V: Remote-memory systems with a proved bound on service-level violations under correlated failures of memory machines and network stragglers
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: cloud operators
- state: works at toy scale
- worth: speculative: the barrier to using pooled memory for production services
- model: designed
- obstacles: S3 says applications on remote memory "become susceptible to new failure scenarios" including correlated failures and late responses, leading to service-level violations; coding and replication exist (S3 cites erasure-coded resilience) but the guarantees are empirical. Overlaps the held leaf on correlated failures (in COMP.systems.value.md)
- practice: replication, erasure coding
- math: coded-memory schemes with a proved tail-latency bound
- mark: in source
- source: S3

## Impressions
Two stories dominate. First, processing in memory: the sources make the case that it stalled because it was designed without the processor's translation and coherence machinery, so it could not run ordinary programs. The authors who say this are also the proposers of the cures, so the account is one-sided; I did not find an independent post-mortem. Second, the timing problem for safety-critical multi-core machines (S4) is the cleanest example in this topic of a "designed to a model" system where the model (the timing of caches and shared buses) is not specified to the level needed; a processor designed for analysis, with a proved bound, would be a new object, not a guarantee on an existing one. One thing a page overturned: I thought the CXL pooling case was settled in the pool's favour; S3's authors say the savings are real but sharing across hosts should be avoided "unless absolutely necessary", and S6 notes a cost dispute.

## Not covered
Learned cache replacement and prefetching, memory encryption (excluded), Rowhammer and DRAM disturbance (security-related), instruction-set design, GPU memory models, quantum and neuromorphic architectures, and non-volatile memory (held in V-651).
