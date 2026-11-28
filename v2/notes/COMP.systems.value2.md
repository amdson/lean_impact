# COMP.systems: Computer systems (value pass)

## Before reading
This subfield builds the layers between programs and hardware: operating system kernels, virtual machines and cloud resource managers, processor and memory architectures, supercomputing systems, and energy management. Everything in it is designed to obey a specification (an instruction set, a memory model, a scheduling policy, a protocol), so exact statements about the specification carry over to the running system. The money is very large and mostly in running costs: datacentre electricity and hardware, supercomputer time, cloud utilisation, and the cost of failures and outages. Stalled or abandoned capabilities I could think of before searching, by topic: (a) kernels: formally verified kernels exist but are not used as general-purpose operating systems, and Microsoft retired its verifier tooling; (b) cloud: sharing machines among customers without one customer's load wrecking another's response time, and database or system tuning that still needs experts; (c) architecture: persistent memory (Intel's Optane product line was discontinued), hardware transactional memory (disabled on new processors), energy-proportional servers (proposed in 2007, not delivered), approximate computing; (d) high-performance computing: one source code that is fast on every accelerator; (e) energy: specifications of power intent across hardware and software. Already held in values.csv (V-060 to V-073): checkpoint overhead bounds, a verified kernel with Linux features, strongly consistent geo-replicated storage, automatic decision of coordination needs, cluster job scheduling bounds, allocator fragmentation bounds, lock-free structures on weak memory, repair-efficient erasure codes, caching policies, power control with deadline guarantees, network-aware placement for training, cache coherence for all core counts, correlated-failure tolerance, and storage for emerging hardware. I aimed at capabilities one level away from these.

## Sources
- S1 | https://arxiv.org/html/2504.17554v1 | read in full: no (read the abstract, the introduction, the opening of Section 4 and Sections 4.1 to 4.3 on primitives, frameworks and bug tools; skipped the background section on bug patterns) | Oliveira, Gonçalves and Matos, position paper on persistent memory in the era of CXL (an open interconnect standard for shared memory): persistent memory demands "intricate knowledge of CPU, cache, and memory interactions"; hardware fixes (extended refresh that makes caches persistent) and software frameworks "neither proved sufficient", so the community built bug-detection tools as "a last line of defense"; "Intel discontinued Optane PM", but the paper does not say why; the successor standard's persistence guarantee is weaker and covers fewer cases; atomicity bugs are not solved by hardware alone. Design questions | new leaves: 1
- S2 | https://arxiv.org/pdf/2404.06043 | read in full: no (read the abstract, the introduction, and the pruning-section opening on future directions; skipped the method-by-method review) | Zhang and Babar 2024 survey of automatic configuration tuning for cloud databases: databases have "hundreds of configurable knobs" whose number grows each release, knobs interact, workloads change; tuning methods are grouped by overhead, adaptivity and safety. The search summaries for this survey and companion papers (not opened) add: methods need hundreds to thousands of trial runs, intrude on live systems, and risk crashes with default ranges. Design and algorithm questions | new leaves: 1
- S3 | https://arxiv.org/html/2601.20030 | read in full: no (read the abstract and the whole introduction; skipped the algorithms and evaluation) | Griggs, Ponnapalli, Crooks, Shenker, Stoica, Zaharia and colleagues: fair sharing "does not provide performance isolation for storage systems" because write buffers and read caches take long to reclaim ("high preemption delays"); one demanding client made another client's 99th-percentile latency up to 977 times worse in RocksDB; their algorithms bound the delay by a stated number delta while keeping utilisation high. This is a design result for storage; the same paper does not address other shared resources | new leaves: 1
- S4 | https://arxiv.org/html/2402.08950v2 | read in full: no (read the abstract, the introduction and the conclusion; skipped the per-application results) | Davis, Bhatele and colleagues: one codebase that runs fast on AMD, NVIDIA and Intel accelerators is wanted because maintaining one version per vendor "is impractical"; across seven programming models tested on real supercomputers, Kokkos, RAJA and SYCL show most promise and sometimes beat native ports, while OpenMP and OpenACC "were in several cases unable to provide the same level of performance portability". The search summary says how performance portability is defined and measured remains open. Software design question | new leaves: 1
- S5 | https://arxiv.org/pdf/2007.09976v1 | read in full: no (read the abstract, Section 1.2, the list of trends including dark silicon, the accelerator-wall passage in Section 2.4, and the summary; skipped the technique catalogues) | Muralidhar, Borovica-Gajic and Buyya 2020 survey of energy efficient computing: energy efficiency "cannot be done in hardware or software alone"; the end of Dennard scaling (voltage no longer drops with transistor size) leaves dark silicon (parts of the chip that cannot be powered at once), so "diminishing specialization returns, ultimately hitting an accelerator wall"; standards for power specification and modelling (IEEE P2415 and P2416) are under way; the search summary says energy proportionality fell short mainly because of static power. Mix of physics and design | new leaves: 2
- S6 | https://arxiv.org/html/2301.02206v3 | read in full: no (read the abstract, the introduction and Section 7.3 and 7.4 on performance, specification bugs and obstacles to industrial use; the page is very long and I did not read the 30-plus system case studies) | Huang, Ebersold, Kogtenkov, Meyer and Liu, survey of formally verified deployed systems: "formal verification is still not mainstream"; the key obstacle is "the high entry level: each project needs one or more verification experts"; verification is thought difficult for an average developer by 7 projects; specification bugs were found (3 in one project); re-verification is cheap in several projects (seL4: a large new feature under 10 percent of initial effort; iFACTS small changes in seconds); reuse is "not as widespread as it could be" and "it is unclear why Microsoft retired the successful and reusable VCC project tools" | new leaves: 1
- S7 | search summaries only: arXiv papers on Intel's hardware transactional memory (2501.07503 and others), and on near-threshold and approximate computing | read in full: no (search summary) | summaries say transactional memory has been disabled on new processors since 2021 "due to security issues", is best-effort so every use needs a fallback lock path, and transactions can abort for unrelated reasons (cache capacity, interrupts, unsupported instructions); near-threshold voltage is limited by variation; approximate computing is limited by trust and verification | new leaves: 1

## Value leaves
### V: Programs on persistent or pooled memory that are crash-consistent by construction, with no expert knowledge of caches and reordering
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: database, storage and cloud-infrastructure builders; operators of pooled memory
- state: abandoned
- worth: speculative: durable memory at memory speed removes the storage stack; S1 states the potential but gives no figure
- model: designed
- obstacles: S1: persistence needs explicit flush and fence instructions and reasoning about cache and store reordering; hardware aid (persistent caches) and software frameworks "neither proved sufficient"; bug-detection tools were built instead; atomicity across cache lines is not solved by hardware; the successor standard has weaker guarantees and a larger fault model (partial failures, many hosts). Intel discontinued Optane persistent memory; S1 gives no reason (a business reason is not excluded, which I could not check). Authors blame the programming model and primitives, a design question. Held leaf V-073 is storage systems for new hardware; this one is the correctness of programs on it
- practice: PMDK transactions, bug-finding tools, replication instead of local persistence
- math: a memory model for persistence with a verified compilation scheme and a proved recovery condition for distributed persistent domains
- mark: in source
- source: S1

### V: Cloud storage, network and accelerator sharing with a proved bound on how much one tenant can slow another
- topic: COMP.systems.virtualisation-and-cloud-resource-manage
- wants: cloud providers; any customer of shared databases, storage, inference serving or networks
- state: works at toy scale
- worth: S3 reports tail latency up to 977 times worse for a well-behaved client under one demanding client in RocksDB, 61 times in PostgreSQL; unpredictable latency forces providers to over-provision, but no sourced cost figure
- model: designed
- obstacles: S3: fair sharing assumes resources can be redistributed quickly; buffers and caches cannot (high preemption delay); their algorithms give a delay bound delta and high utilisation, implemented on one research storage engine. The search summaries (not opened) report similar interference in LLM serving (up to 60 times worse first-token latency), shared network datapaths and GPU hosts, so the same guarantee for those is not yet shown. Design question; already partially answered for one resource type
- practice: quotas, rate limits, over-provisioning, hand diagnosis
- math: isolation guarantees for resources with known preemption delays, with a proof that utilisation loss is the minimum possible for a stated worst-case demand model; extension to multi-resource requests
- mark: in source
- source: S3

### V: Automatic tuning of databases, kernels and cloud systems that is cheap and safe enough to run on a live system with no expert
- topic: COMP.systems.operating-system-kernels
- wants: cloud operators; database users; anyone running a system with hundreds of settings
- state: works at cost
- worth: speculative: performance and cost of most deployed databases rests on settings tuned by hand, or not tuned; no sourced figure
- model: fitted
- obstacles: S2: knobs are hundreds in number and growing, interact nonlinearly, workloads shift; the search summary adds that methods need hundreds to thousands of iterations, intrude on live systems, may crash the system with unsafe values, and mostly tune only 10 to 20 pre-selected knobs. Algorithm and design question (sample-efficient, safe search); practice is expert tuning
- practice: database administrators' manuals and experience; research tuners run on cloned databases; newer language-model tuners
- math: safe optimisation with a proved bound on the number of trial runs and a guarantee of no violation of a stated safety constraint, with changing workloads handled as a drifting objective
- mark: in source
- source: S2

### V: One source code that runs within a guaranteed fraction of the best hand-written speed on every accelerator
- topic: COMP.systems.high-performance-computing-systems
- wants: scientific software teams; supercomputing centres; machine learning kernel authors
- state: works at cost
- worth: speculative: maintaining a version per vendor is "impractical" (S4); no sourced cost
- model: designed
- obstacles: S4: portability layers differ (Kokkos, RAJA, SYCL promising; OpenMP and OpenACC sometimes lag); results depend on application type (reductions, compute-bound); the search summary says performance portability still lacks an agreed definition and measure, and that autotuning (search-based tuning per machine) is needed. Compiler and language design question; no guarantee
- practice: separate tuned versions per vendor; portability layers; autotuning
- math: a performance model for a kernel class such that the portable code provably reaches a stated fraction of the hardware's roofline on any machine described by a few parameters
- mark: in source
- source: S4

### V: Verified software components that stay verified through daily changes, at a cost in proportion to the change, usable without proof experts
- topic: COMP.systems.operating-system-kernels
- wants: operating system, hypervisor and infrastructure developers
- state: works at cost
- worth: speculative: verified kernels and file systems remove classes of failure; adoption is limited by expertise cost (S6)
- model: designed
- obstacles: S6: formal verification "is still not mainstream"; the key obstacle is the entry level (needs verification experts); modern practice releases daily and every version needs re-verification; several projects find re-verification much cheaper than the original (seL4 under 10 percent for a big feature), but reuse is limited and Microsoft retired its reusable VCC tools for unclear reasons; specifications themselves contained bugs. The authors blame expertise and tooling (a design question), not a lack of feasibility. Held leaf V-061 is the full verified kernel; this one is incremental upkeep and usability
- practice: tests, fuzzing, and expert-led proof for a few critical components
- math: proof-repair and proof-reuse procedures with a bound on repair cost in terms of the size of the code change; specification languages from which tests and proofs are both derived
- mark: in source
- source: S6

### V: Hardware support for atomic multi-location updates that always makes progress, with no software fallback path
- topic: COMP.systems.computer-architecture-and-memory-hierarc
- wants: builders of concurrent data structures, databases and runtimes
- state: abandoned
- worth: speculative: hardware transactions promised simple correct concurrency at speed; no sourced figure
- model: designed
- obstacles: search summaries only (S7, not opened): Intel's version has been disabled on new processors since 2021 "due to security issues"; every use needs a fallback lock path because commit is best-effort; transactions abort for capacity, interrupts and false sharing from cache-line granularity; allocator placement can drive abort rates up. So the failure is attributed to the design (no guarantee of progress, coarse conflict detection) plus a security flaw. I did not read any page that gives the full account. Security motive is outside this project's scope, but the concurrency benefit exists without attackers
- practice: locks, lock-free structures (held leaf V-066), software transactional memory
- math: an architecture-level semantics for guaranteed-progress transactions with a proved bound on aborts for a stated cache geometry
- mark: in source
- source: S7

### V: A formal, cross-layer specification of power intent that software and hardware can both be checked against
- topic: COMP.systems.energy-efficient-computing
- wants: chip designers; operating system and runtime authors; datacentre operators
- state: works at toy scale
- worth: speculative: energy is a first-order cost in computing; S5 says design trade-offs at one layer constrain software at another, and that late-found power bugs cause chip re-spins
- model: designed
- obstacles: S5: standards for power modelling and cross-layer abstractions (IEEE P2415 and P2416) are still under way; energy efficiency "cannot be done in hardware or software alone"; the physical boundary conditions (dark silicon, an accelerator wall from the end of voltage scaling) are physics. The missing object is a shared formal vocabulary and checkable guarantees, a design question
- practice: separate hardware power models and operating system governors; measurement on prototypes
- math: a compositional power-and-energy semantics with proofs that a software policy plus a hardware design meet a stated energy budget
- mark: in source
- source: S5

### V: Servers whose power draw tracks their load (energy-proportional machines)
- topic: COMP.systems.energy-efficient-computing
- wants: datacentre operators
- state: stalled
- worth: speculative: servers idle at high power, so a lightly loaded datacentre wastes much of its energy; no sourced figure
- model: designed
- obstacles: the search summary of S5 (survey text not read on this point) says the 2007 proposal fell short mainly because of static power (leakage), which is a device physics limit; software can only pack load onto fewer machines. Weak leaf for this project
- practice: consolidating load, powering machines down, frequency scaling
- math: none seen (scheduling with proved energy competitive ratio under power-state transition costs exists as theory and may already be used)
- mark: in source
- source: S5

## Impressions
This subfield shows a clear pattern in what stalls: capabilities that need a programmer or operator to get a subtle guarantee right by hand (persistent memory ordering, transactional memory fallback paths, hundreds of tuning knobs, verification expertise) get abandoned or stay expert-only, and in each case the authors blame the interface or abstraction, not the hardware. That is where a mathematical result (a memory model with a verified compiler, a safe-tuning bound, incremental proof repair) would change what can be built. The isolation result (S3) is a model case already done for one resource: a clean definition (delta-fairness) plus an algorithm, which suggests the same method for GPUs and networks. Two pages contradicted something I believed: S6 says re-verification is typically cheap relative to the original, so proof maintenance is less of a barrier than I assumed; expertise is the barrier. Weak or non-mathematical: energy proportionality (device leakage) and the market reasons for Optane's end (S1 does not give them). I trust least the transactional memory leaf, which rests on search summaries alone.

## Not covered
Operating system scheduling and memory management (no page read), checkpointing and resilience (held V-060), distributed consensus and replication (held V-062, V-063), garbage collection, caching and content delivery, HPC batch scheduling, near-threshold and approximate computing (summaries only, no leaf), serverless cold starts, and disaggregated memory beyond persistence. The formal verification survey is very long and I read only its framing sections and the section on obstacles.
