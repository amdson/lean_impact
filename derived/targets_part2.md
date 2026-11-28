# Derived targets: five more areas

Written 26 November 2026 by the coordinating model, continuing `targets_part1.md`. Same rules: no source in our leads asks for these in these words, each was checked by one web search read from its result summary, and nothing is verified. Demand is argued by me in every case.

I wrote down fewer targets here than I estimated (16, not 40 to 50). In several places the step I took led to something I already knew was done, and I left those out. Three more turned out to be done or blocked when searched, and they are kept below with that result, since a dead end is worth recording.

---

## E. Networks

Context: cloud backbones recompute traffic routing every five minutes, routers hold precomputed backup rules, congestion control decides sending rates from delay and loss, and in-vehicle networks follow fixed timetables.

### E1. A cheap proof of quality for a learned traffic allocation
- **Starting point:** rows R2-NET-011, R2-DAT-110 and R3-NRT-007. Exact optimisation of backbone traffic takes hours; learned allocators take a second but give no guarantee.
- **The step:** nobody needs the fast method to be provably good in advance if each answer can be checked. For this kind of problem a second set of numbers (a dual solution) proves how far any answer is from the best.
- **Target:** a method that turns a near-best allocation into such a proof in time close to linear in the network size, with a bound on how loose the proof can be.
- **Would unblock:** learned allocators in production with a guaranteed gap for every answer. Links are reportedly run at 30 to 40% utilisation for lack of such guarantees.
- **Status:** searched. Learned allocators report measured gaps only. No per-answer certificate was found.

### E2. Backup routing guarantees for the network shapes actually used
- **Starting point:** R3-NRT-104, the conjecture on rerouting around failed links, open for general networks.
- **The step:** operators do not run general networks. Ask the question for data-centre and backbone shapes.
- **Target:** a proof for those shapes.
- **Status:** searched. **Already done.** The guarantee is proved for the standard data-centre layout and several other regular shapes. The general conjecture is what remains, as in the original row.

### E3. Congestion control that provably starves no one
- **Starting point:** a 2022 theorem shows that the whole family of delay-based congestion control methods can starve a connection when delay varies for reasons other than congestion.
- **The step:** the theorem covers methods that see only end-to-end delay. A single explicit congestion bit from the network is outside it.
- **Target:** a sending-rate algorithm that uses the congestion marks of the new low-delay internet standard, with a proof of no starvation and bounded delay under a stated model of delay variation.
- **Would unblock:** a sound basis for the low-delay standard now being deployed. Related row R2-NET-004.
- **Status:** searched. The impossibility result stands; its authors say they could not find a method that avoids it and point to network support. No proved starvation-free design was found.

### E4. In-vehicle network timetables for well-behaved periods
- **Starting point:** R3-NRT-079. Computing these timetables is intractable in general.
- **The step:** real vehicle networks use periods that are multiples of one another, and simple wiring. Perhaps that case is easy.
- **Target:** a fast exact method for that case.
- **Status:** searched. **Blocked.** A 2025 paper shows the problem stays strongly intractable even with such periods, and a 2026 paper says it is intractable on several special classes including a simple chain of switches. The easy case, if there is one, is narrower than I guessed.

---

## F. Compilers and numerical libraries

Context: compilers apply thousands of small rewrite rules, maths libraries aim for correctly rounded results, and parallel hardware makes floating-point sums depend on the order of addition.

### F1. The minimum price of reproducible sums
- **Starting point:** rows R3-SYS-013 and R3-SYS-099 ask for bit-identical results from parallel hardware at bounded slowdown. Current methods cost about 4 times on a dot product.
- **The step:** nobody knows whether that cost is necessary.
- **Target:** a lower bound on the extra work any order-independent summation must do, in a stated model of parallel arithmetic, and an algorithm that meets it.
- **Would unblock:** either a much cheaper reproducible mode, or a proof that today's cost is close to the floor, which would end the search.
- **Status:** searched. Algorithms and their costs are published (7 to 9 operations per number). No lower bound was found.

### F2. Number-theory bounds that make correct rounding provable for 128-bit numbers
- **Starting point:** NUM-039 and R2-CTL-074. Searching for the worst inputs is infeasible for 128-bit numbers.
- **The step:** go around the search. Results from the theory of transcendental numbers bound how close a function's value can come to a rounding boundary, but the known bounds require millions of digits of working precision.
- **Target:** sharper effective bounds for the exponential and logarithm at floating-point inputs, bringing the provable working precision down to a practical size.
- **Would unblock:** a correctly rounded 128-bit library with a proved worst-case cost, with no worst-case search at all.
- **Status:** searched. The route is known and has been discussed by the people who run the worst-case searches, and a 2021 paper works on the underlying counting problem. No bound of practical size was found. Open, and already posed.

### F3. A proof that a compiler's rewrite rules cannot loop
- **Starting point:** R2-CHP-051 concerns proving individual rewrite rules correct. The main open-source compiler's rule set has repeatedly gone into infinite loops, and guards against it with an iteration limit.
- **The step:** correctness of each rule does not give termination of the set. That needs a measure that every rule decreases.
- **Target:** such a measure for the production rule set, with a checker that rejects any new rule that fails to decrease it.
- **Would unblock:** an end to a recurring class of compiler hangs, and safe automatic addition of machine-found rules.
- **Status:** searched. Partly covered: a 2016 tool searches for loops among verified rules. The compiler still relies on an iteration limit, and no decreasing measure for the whole set was found.

### F4. Fast floating-point optimisations with a proved error bound
- **Starting point:** compilers offer a "fast maths" mode that reorders arithmetic for speed with no accuracy guarantee, and it is widely used.
- **The step:** a rewrite that changes the result by a bounded amount is a different object from one that is merely unsafe.
- **Target:** a class of reordering rewrites with a proved bound on the change in the result.
- **Status:** searched. **Done in research.** A verified compiler supports such rewrites (2019), with a follow-up that bounds the error. What is missing is adoption in a production compiler, which is engineering.

---

## G. Logistics and operations

### G1. Warehouse floors with a proved throughput
- **Starting point:** R3-ETO-033 asks for robot planners that provably never gridlock.
- **The step:** design the floor so that a simple rule is safe, and then ask how much throughput that rule gives up.
- **Target:** for a class of floor layouts, a proved lower bound on the throughput of a simple traffic rule as a fraction of the best possible.
- **Would unblock:** layouts chosen with a guaranteed performance, in place of simulation studies for each warehouse.
- **Status:** searched. Freedom from gridlock is proved for one class of layouts. Throughput is studied only by simulation. No bound was found.

### G2. What splitting payments would gain
- **Starting point:** R2-OPS-091 and R3-FMR-001. Choosing which whole payments to settle is intractable.
- **The step:** if payments could be settled in part, the problem becomes an easy one. The difference between the two answers is the most that any clever algorithm for whole payments could gain.
- **Target:** a bound on that difference for realistic payment networks, and from it either an algorithm with a proved guarantee or a case for allowing partial settlement.
- **Would unblock:** a ceiling on the liquidity saving available, before anyone builds the optimiser.
- **Status:** searched. The search returned work on a different clearing problem and nothing on this one. Treat as unchecked.

### G3. Solver simplification steps proved once, for all inputs
- **Starting point:** OPT-008, R2-OPS-006 and R3-TLL-058. Certifying the simplification stage of an integer-programming solver costs 27 to 54% extra time per run.
- **The step:** a certificate per run pays every time. A proof of each simplification rule in a proof assistant pays once.
- **Target:** a machine-checked library of the simplification rules with proofs of soundness.
- **Would unblock:** certified exact solving at no run-time cost for that stage.
- **Status:** searched. Per-run certificates exist for problems with yes/no variables only. No proof-assistant formalisation was found. This is a proof-effort target.

---

## H. Finance, markets and trials

### H1. A guarantee for the European electricity auction
- **Starting point:** the coupled day-ahead auction for most of Europe is cleared by a search algorithm under a time limit. It can reject orders that would have been profitable at the final prices.
- **The step:** the same link as A1: properties of the clearing rule that hold whatever near-best answer the search finds.
- **Target:** a bound on the welfare lost and on the value of wrongly rejected orders as a function of the search gap, or a clearing rule for which both are provably small.
- **Would unblock:** a basis for the recurring disputes over rejected orders, and for the time limit itself.
- **Status:** searched. Sources describe the algorithm and the trade-offs, and one calls its tractability a practical problem. No bound was found. The search was shallow for a field with a large literature.

### H2. A convergence guarantee for the standard tool for worst-case risk
- **Starting point:** banks and insurers bound the risk of a sum of positions with unknown dependence using a rearrangement procedure, also used in regulatory work.
- **Target:** a proof of convergence with an error bound, or a replacement with a certificate.
- **Status:** searched. **Mostly resolved.** A 2018 chapter is titled as proving convergence, and a counterexample from 2014 shows the procedure can fail to reach the best bound. What remains is an error certificate for a given run.

### H3. Where an adaptive trial's false-positive rate is highest
- **Starting point:** STA-016. Certifying the false-positive rate over all parameter values scales badly with the number of parameters.
- **The step:** for classical designs the worst case is known to sit at one specific parameter setting. If that holds for a class of adaptive designs, the certificate only needs to cover that setting.
- **Target:** a theorem locating the worst case for a stated class of adaptive designs.
- **Would unblock:** certification in one or two dimensions in place of many, which is the scaling problem the existing method has.
- **Status:** searched. Worst-case inflation has been computed for particular designs, and the worst-case setting is used as an assumption in others. No general theorem was found.

---

## I. Robotics and control

### I1. A complexity proof for the interior-point method everyone uses
- **Starting point:** R2-CTL-012 asks for solvers with a proved worst-case iteration count. A 2025 solver has one but is slow.
- **The step:** the same pattern as the linear-programming step rule. The method inside nearly every production solver has no proved bound, and the variants that have one are not the ones shipped.
- **Target:** a polynomial iteration bound for the practical method with the smallest change to it, shown not to slow it down.
- **Would unblock:** certified execution time for the solvers already in embedded controllers, and more broadly for optimisation software in general.
- **Status:** searched. Confirmed open: a 2005 report says the widely used variant has no known complexity result, modified variants have bounds, and a 2016 paper says the method "may not even be convergent".

### I2. A computable noise limit for certifiably correct robot mapping
- **Starting point:** a known method for building a robot's map gives a provably best answer whenever sensor noise is below some threshold, and can check afterwards that it did.
- **The step:** the threshold is proved to exist but is not given as a number.
- **Target:** an explicit formula for the threshold in terms of the measurement network, and the same for versions that tolerate faulty measurements.
- **Would unblock:** a guarantee before deployment that the method will work with a given set of sensors.
- **Status:** searched. Sources state the threshold qualitatively and report that it is high in experiments. No formula was found in the summaries; the papers were not read.

---

## Sources for the searches in this file

- E1: https://arxiv.org/html/2503.24203v2
- E2: https://arxiv.org/html/2601.03934v1, https://drops.dagstuhl.de/opus/volltexte/2020/13124/pdf/LIPIcs-DISC-2020-46.pdf
- E3: https://people.csail.mit.edu/venkatar/cc-starvation.pdf
- E4: https://arxiv.org/html/2503.19003v2, https://arxiv.org/html/2602.23700
- F1: https://www2.eecs.berkeley.edu/Pubs/TechRpts/2016/EECS-2016-121.html, https://api.crossref.org/works/10.1145%2F3389360
- F2: https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/TableMakerDilemma.pdf, https://hal.archives-ouvertes.fr/hal-03240179
- F3: https://people.cs.rutgers.edu/%7Esn349/papers/icse2016-alive-loops.pdf, https://llvm.org/PR49355
- F4: https://research.chalmers.se/en/publication/?id=511575, https://arxiv.org/html/2509.09019v1
- G1: https://arxiv.org/pdf/2005.07371, https://arxiv.org/pdf/2506.09914
- G2: https://arxiv.org/pdf/2312.05139
- G3: https://arxiv.org/pdf/2401.09277, https://optimization-online.org/2023/11/a-proof-system-for-certifying-symmetry-and-optimality-reasoning-in-integer-programming/
- H1: https://www.okte.sk/media/70968/euphemia-public-description.pdf, https://arxiv.org/pdf/1711.07731
- H2: https://econpapers.repec.org/RePEc:spr:sprchp:978-3-319-89824-7_65, https://arxiv.org/pdf/1505.02281
- H3: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4282114/, https://arxiv.org/pdf/2212.10042v3
- I1: https://optimization-online.org/2005/03/1104/, https://arxiv.org/pdf/1609.00694v2
- I2: https://arxiv.org/pdf/1611.00128

## Sources for the later searches on part 1

- A3: https://unpaywall.org/10.1109%2FCDC.2016.7798623, https://arxiv.org/html/2510.17798v2
- A4: https://arxiv.org/pdf/1910.09034, https://services.montefiore.uliege.be/stochastic/pscc05/papers/fp235.pdf
- A5: https://www.osti.gov/biblio/1421648-exploiting-identical-generators-unit-commitment, https://arxiv.org/pdf/2609.11139
- A6: https://ar5iv.labs.arxiv.org/html/2303.17032, https://ar5iv.labs.arxiv.org/html/2011.09620
- B2: https://past.date-conference.com/proceedings-archive/2022/html/0390.html, https://research.jku.at/en/publications/nullstellensatz-proofs-for-multiplier-verification/
- B4: https://www.cecs.uci.edu/~papers/compendium94-03/papers/1999/fpga99/pdffiles/07_2.pdf
- B5: https://arxiv.org/pdf/2607.12915, https://arxiv.org/html/2506.08027v1, https://www.opencompute.org/wp-content/uploads/2026/10/OCP_MicroXcaling_Spec_v1.1.0.pdf
- B6: https://arxiv.org/html/2512.23657v1
- C5: https://arxiv.org/pdf/2502.05912, https://dsl.cds.iisc.ac.in:443/publications/conference/phdworkshop_srinivas.pdf
- C6: https://arxiv.org/html/2505.15636v1, https://arxiv.org/pdf/2507.14060
- D1: https://arxiv.org/pdf/2205.14241, https://arxiv.org/pdf/2106.04481
- D2: https://arxiv.org/pdf/2208.13057
- D3: https://arxiv.org/abs/2307.15592, https://arxiv.org/html/2404.01287v2
- D4: https://arxiv.org/pdf/2412.04958, https://arxiv.org/html/2511.18062v1
- D5: https://arxiv.org/pdf/1802.03408, https://quantum-journal.org/papers/q-2019-05-06-139/pdf/
- D6: https://quantum-journal.org/papers/q-2026-01-22-1981/, https://arxiv.org/pdf/2403.16850
