# COMP.systems: Operating systems, distributed systems and storage (value pass)

## Before reading
This subfield builds the layer of software and hardware organisation that every other computation runs on: operating system kernels and schedulers, memory allocators and garbage collectors, file systems and databases, replicated services that coordinate across machines, cloud resource managers, caches and content delivery networks, supercomputer job schedulers, and memory hierarchies. Money lies in utilisation (cloud and datacentre spend is in the hundreds of billions of dollars a year, and typical average utilisation of servers is only 10 to 50 percent), in energy (datacentres use a few percent of world electricity, rising with AI), in outages (a large cloud outage costs hundreds of millions of dollars), and in the engineer-years spent on concurrency bugs and tuning. Welfare lies in services that do not fail and data that is not lost. Unaided leaves, by topic: kernels (a verified kernel that is also fast and feature-rich; scheduler with proved latency bounds); virtualisation and cloud (packing jobs onto machines with provable near-optimal utilisation; autoscaling with stability guarantees); memory hierarchy (allocators with proved bounded fragmentation; cache policies with proved competitive ratios under real workloads; coherence protocols verified at scale); HPC (checkpointing that scales to exascale; scheduler with proved fairness and efficiency; communication schedules that avoid network congestion); energy (power capping and frequency control with proved deadline guarantees); distributed coordination (strong consistency across continents at low latency; protocols whose implementations are correct by construction; storage codes that repair cheaply); concurrency (lock-free data structures that are provably correct and fast; deterministic parallel runtimes).

## Sources
- S1 | https://par.nsf.gov/servlets/purl/10086429 | NSF storage visioning workshop report: cloud and edge storage, AI and storage, rethinking storage design, emerging hardware | new leaves: 1
- S2 | https://www.microsoft.com/en-us/research/articles/vision-future-systems/ | Microsoft Research view of systems futures; scalable strong consistency listed first | new leaves: 1
- S3 | https://arxiv.org/pdf/1608.00678 and https://ar5iv.labs.arxiv.org/html/2501.06234 | Why verified operating systems are not adopted: development cost, missing features, no incremental path, need for hardware models | new leaves: 2
- S4 | https://etd.library.emory.edu/concern/etds/mp48sf55r and https://www.osti.gov/servlets/purl/1141101 | Coordinated checkpoint and restart may not be viable at exascale; alternatives are partial | new leaves: 1

(Only three searches were run, on roadmaps, verified systems and exascale resilience. The stalled-technology search was folded into these.)

## Value leaves
### V: Checkpointing and recovery for exascale and beyond supercomputers with a proved overhead bound, so that long jobs finish when machines fail every few hours
- topic: COMP.systems.high-performance-computing-systems
- wants: national laboratories, weather and climate centres, AI training operators (large training runs lose days to failures)
- state: stalled
- worth: speculative: failure-induced waste on frontier training and simulation runs is plausibly 5 to 20 percent of multi-hundred-million-dollar machines
- model: designed
- obstacles: write bandwidth versus failure rate (design question, a trade-off in protocol design); synchronisation cost of coordinated checkpoints (design question); failure rates themselves are physics but are modelled as an input
- practice: multi-level checkpointing tuned by hand per application, fitted failure statistics
- math: optimal-schedule and coding constructions (erasure-coded in-memory checkpoints, uncoordinated protocols with logged messages) with proved expected overhead under a failure model
- mark: in source
- source: S4

### V: A verified operating system kernel that matches Linux in features and speed and can be adopted step by step
- topic: COMP.systems.operating-system-kernels
- wants: embedded, automotive, aviation and medical device makers; cloud providers wanting fewer kernel bugs
- state: works at toy scale
- worth: speculative: kernel defects and patching cost cloud and device operators billions of dollars a year; no estimate sourced
- model: designed
- obstacles: proof effort per feature (design and engineering question); missing hardware models (design question); no incremental path into existing systems (design question)
- practice: fuzzing, testing, code review; seL4 verified but small
- math: compositional specifications and refinement constructions that let components be verified separately and replaced one at a time
- mark: in source
- source: S3

### V: Strongly consistent replicated storage across continents at near single-datacentre latency
- topic: INF-03
- wants: global banks, e-commerce, collaborative applications, cloud database vendors
- state: works at cost
- worth: speculative: developers currently build ad hoc workarounds; cost is lost latency and engineer time across a large share of internet services
- model: designed
- obstacles: speed of light (physics, but the number of round trips is a protocol design question); conflict handling (design question)
- practice: Spanner-style atomic clocks, weaker consistency chosen by hand per application
- math: protocols with provably minimal round trips, and proofs of which application invariants need coordination at all
- mark: in source
- source: S2

### V: Automatic decision of which parts of an application need coordination and which do not, with a generated, correct implementation
- topic: ACM-distributed-concurrent-computing
- wants: application developers of distributed services
- state: works at toy scale
- worth: speculative: coordination avoidance is the main lever for scale and latency; most services over-coordinate or under-coordinate
- model: designed
- obstacles: decidability of invariant preservation (design and theory question); tooling
- practice: developers choose consistency level by experience; bugs found by Jepsen-style testing
- math: decision procedures and synthesis for invariant confluence; proved-correct compilation from specification to protocol
- mark: own
- source: prior

### V: Scheduling jobs on a cluster with proved near-optimal utilisation under uncertainty about job sizes, instead of heuristics tuned on traces
- topic: COMP.systems.virtualisation-and-cloud-resource-manage
- wants: cloud providers and operators of AI clusters
- state: works at cost
- worth: speculative: raising average server utilisation by a few percentage points is worth billions of dollars at industry scale
- model: designed
- obstacles: online uncertainty and multi-dimensional packing (design and theory question); heterogeneous GPUs and network topology (design question)
- practice: production heuristics tuned on traces, margin of safety by overprovisioning
- math: online algorithms with proved competitive ratios for multi-resource packing with fragmentation and topology constraints
- mark: own
- source: prior

### V: Memory allocators and garbage collectors with proved bounds on fragmentation, pause time and space overhead together
- topic: INF-18
- wants: operators of large managed-runtime services, real-time and game developers
- state: stalled
- worth: speculative: memory is a large share of server cost; fragmentation overheads of 10 to 30 percent are commonly seen
- model: designed
- obstacles: worst-case adversarial sequences versus real behaviour (design and theory question)
- practice: benchmark tuning per workload
- math: allocation strategies with provable space-time trade-offs; compaction schedules with bounded pause
- mark: own
- source: prior

### V: Lock-free and concurrent data structures and runtimes that are proved correct on weak memory hardware
- topic: INF-14
- wants: kernel, database and runtime developers
- state: works at toy scale
- worth: speculative: concurrency bugs are a leading cause of outages and hard-to-reproduce failures
- model: designed
- obstacles: weak memory models multiply the proof cases (design question); proofs do not scale to whole systems (design question)
- practice: stress testing, model checking small instances
- math: compositional proof techniques for weak memory; constructions with correct-by-design linearisability
- mark: own
- source: prior

### V: Storage erasure codes that repair a failed disk by reading very little data and tolerate many failures at low overhead
- topic: INF-02
- wants: cloud storage providers, archival storage operators
- state: works at cost
- worth: speculative: storage hardware is a major cost; replication wastes 2 to 3 times raw capacity
- model: designed
- obstacles: repair bandwidth versus overhead trade-off (design question); decoding cost (design question)
- practice: Reed-Solomon and locally repairable codes tuned for production
- math: regenerating and locally repairable code constructions with better repair locality at small field sizes
- mark: own
- source: prior

### V: Cache and content delivery policies with proved performance on real, non-uniform request streams
- topic: INF-12
- wants: content delivery networks, database and storage vendors
- state: works at cost
- worth: speculative: caching decides cost and latency for most of the internet; each point of hit rate is worth tens of millions of dollars
- model: fitted
- obstacles: workloads are fitted, not specified (a measurement question); size-variable objects and admission (design question)
- practice: trace-driven tuning of eviction policies, learned caching
- math: policies that are provably near-optimal for broad workload classes including variable sizes
- mark: own
- source: prior

### V: Power and frequency control of processors and datacentres with proved deadline and thermal guarantees, so machines run at the edge of their budget without margin
- topic: COMP.systems.energy-efficient-computing
- wants: datacentre operators, mobile device makers
- state: works at cost
- worth: speculative: power headroom reserved as safety margin is a large fraction of datacentre capital cost
- model: fitted
- obstacles: thermal and power models are fitted to measurement (physics and experiment); control design (design question)
- practice: conservative margins, empirical tuning
- math: control laws with proved stability and constraint satisfaction under bounded model error
- mark: own
- source: prior

### V: Network-aware placement and communication schedules for AI training and supercomputing that avoid congestion by construction
- topic: ACM-parallel-computing
- wants: AI training operators, supercomputer users
- state: works at toy scale
- worth: speculative: communication is a large fraction of the time on trillion-parameter training runs costing hundreds of millions of dollars
- model: designed
- obstacles: topology-dependent collective algorithms (design question); job interference (design question)
- practice: hand-tuned collectives, trial placements
- math: collective communication schedules with proved optimal time on given network topologies; topology designs with provable bandwidth
- mark: own
- source: prior

### V: Cache coherence and memory consistency protocols for many-core and accelerator chips verified for all core counts
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: chip makers
- state: works at toy scale
- worth: speculative: respins and errata cost tens to hundreds of millions of dollars per chip
- model: designed
- obstacles: state explosion in verification (design and theory question)
- practice: simulation and model checking at small core counts
- math: parameterised verification: proof that a protocol correct for few cores is correct for any number
- mark: own
- source: prior

### V: Fault-tolerant system design with a proved guarantee that correlated failures (shared power, software update, configuration change) cannot take down a whole service
- topic: ACM-dependable-fault-tolerant
- wants: cloud providers, any large online service
- state: stalled
- worth: speculative: major outages from correlated causes cost hundreds of millions of dollars each
- model: designed
- obstacles: interactions between components (design question); human operations (outside the model)
- practice: staged rollouts, chaos testing, redundancy margins
- math: placement and rollout schedules with proved blast-radius bounds under a correlation model
- mark: own
- source: prior

### V: Storage and memory systems designed for emerging hardware (persistent memory, disaggregated memory) with crash consistency proved
- topic: ACM-information-storage-systems
- wants: database and cloud vendors
- state: stalled
- worth: speculative: persistent memory products were withdrawn partly because correct software was hard to write
- model: designed
- obstacles: crash-ordering bugs (design question); hardware cost and demand (market, not in the model)
- practice: crash testing tools
- math: verified crash-consistent data structures and logging schemes
- mark: in source
- source: S1

## Impressions
The strongest pattern is that large operators already run these systems well on average, so benefit lies in removing margin (overprovisioning, power headroom, conservative checkpointing, redundancy) rather than in enabling new things. Leaves where a capability truly does not work yet are few: exascale resilience, a practical verified kernel, cheap strong global consistency, and parameterised verification of protocols. Mathematical results look decisive for scheduling and packing guarantees, code constructions, collective communication schedules and coordination-avoidance theory; they look weak where the system depends on human operation or measured workloads (cache tuning, power models). Verification of kernels is mostly an engineering effort problem, so a math result helps only if it makes proofs compositional. The subfield is moderately thin on new-capability leaves.

## Not covered
Security and privacy (excluded); checking an AI computation by re-running it (held); detailed operating system scheduling for mobile devices; file system formats; networking beyond datacentres; compilers and programming languages. Only three searches were run.
