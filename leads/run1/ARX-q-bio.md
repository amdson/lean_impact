# Leads: ARX-q-bio (arXiv Quantitative Biology)

Retrieved 2026-11-25. All leads come from texts downloaded and read in this run, unless marked [snippet] or [summary]. Sources over three years old are flagged "status needs checking".

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-QB-001 | q-bio.NC | source | Topical review of spiking-network simulation technology; PD14 cortical microcircuit as de facto benchmark, "time to solution and energy to solution", benchmarking recipe | https://arxiv.org/pdf/2505.21185 (v3 "Constructive community race"), 2025, sections 1-3 | 2026-11-25 | |
| L-QB-002 | q-bio.NC | scale | Real-time factor and "energy per synaptic event" (Esyn) of the PD14 model: simulation time and energy per synaptic event dropped by two orders of magnitude; now an order of magnitude faster than real time. Source for the value proxy of neural simulation. | arXiv 2505.21185, 2025, intro and Eq. 1-2 | 2026-11-25 | |
| L-QB-003 | q-bio.NC | named problem | near-formal: "plastic processes still cannot be studied in larger models even with state-of-the-art simulation engines"; target is simulation at 100x faster than real time for long-term plasticity; class = PD14-scale models, measure = real-time factor / energy per synaptic event | arXiv 2505.21185, 2025, Discussion | 2026-11-25 | |
| L-QB-004 | q-bio.NC | named problem | near-formal: multi-area model of macaque visual system (32 areas) "speed is far from real time" on NEST CPU, NEST GPU, GeNN; weak-scaling benchmark | arXiv 2505.21185, 2025, Discussion | 2026-11-25 | |
| L-QB-005 | q-bio.NC | term | "von-Neumann bottleneck"; "strong-scaling" vs "weak-scaling" scenario; "network construction" time (not yet benchmarked) | arXiv 2505.21185, 2025, Discussion | 2026-11-25 | |
| L-QB-006 | q-bio.NC | citation | Scalable Construction of Spiking Neural Networks using up to thousands of GPUs (NEST GPU): main bottleneck of distributed point-neuron simulation is spike communication between nodes; GPU memory limits network construction; memory levels 0-3 trade memory for time | https://arxiv.org/pdf/2512.09502, 2025, intro and memory-level section | 2026-11-25 | |
| L-QB-007 | q-bio.NC | citation | Simulation and assimilation of the digital human brain: 86 billion neurons, 47.8 trillion synapses, 14,012 GPUs, two-level GPU routing; neurons per GPU limited by GPU memory (61.3 million) | https://arxiv.org/pdf/2211.15963, 2022, abstract and methods (status needs checking) | 2026-11-25 | |
| L-QB-008 | q-bio.NC | adopter | NEST (reference simulator), NEST GPU, GeNN, SpiNNaker, NEURON/CoreNEURON, CARLsim, STACS as the simulators whose users would change platform | arXiv 2512.09502, 2025, intro | 2026-11-25 | |
| L-QB-009 | q-bio.NC | category | candidate: (point-neuron spiking network simulators, scaling of spike communication / memory-bounded construction, with accuracy guarantee vs reference simulator); weak call: sources frame the gap as benchmarks and validation | arXiv 2505.21185 and 2512.09502, 2025 | 2026-11-25 | |
| L-QB-010 | q-bio.NC | term | "unified verification and validation workflow with distinguished reference data"; "simulator-independent language PyNN" (source says this is what is missing) | arXiv 2505.21185, 2025, section 2 | 2026-11-25 | |
| L-QB-011 | q-bio.BM | source | LiveCoMS living review of enhanced sampling for free energy (Hénin, Lelièvre, Shirts, Valsson, Delemotte), long, covers metadynamics, ABF, replica exchange, ELD | https://arxiv.org/pdf/2202.04164, 2022 (status needs checking) | 2026-11-25 | |
| L-QB-012 | q-bio.BM | named problem | "no guarantee that methods that work well" on alanine dipeptide or fast-folding miniproteins "will work well on more complex systems"; ground truth seldom known | arXiv 2202.04164, 2022, introduction (status needs checking) | 2026-11-25 | |
| L-QB-013 | q-bio.BM | term | "timescales that can be sampled are often shorter than the process of interest"; choice of collective variables (CVs); "convergence" of metadynamics hills; "enhanced sampling" | arXiv 2202.04164, 2022, introduction | 2026-11-25 | |
| L-QB-014 | q-bio.BM | citation | Best Practices for Alchemical Free Energy Calculations (LiveCoMS guide): checklist, flags where "no consensus on which is better in most given situations" (e.g. soft-core treatment, intramolecular interactions during transformation) | https://arxiv.org/pdf/2008.03067, 2020, sections on soft-core potentials and future (status needs checking) | 2026-11-25 | |
| L-QB-015 | q-bio.BM | scale | Alchemical binding free energy described as "arguably the most promising tool for affinity prediction in computer-aided drug discovery"; the companion benchmark guide arXiv 2105.06222 and the cross-engine reproducibility study PMC9202356 hold figures | search result text [snippet]; arXiv 2008.03067 text (read) for the first claim only | 2026-11-25 | |
| L-QB-016 | q-bio.BM | category | candidate: (alchemical free energy estimators / non-equilibrium switching, error bars with a statistical guarantee); the guide says non-equilibrium methods "may warrant their own guide" | arXiv 2008.03067, 2020 | 2026-11-25 | |
| L-QB-017 | q-bio.PE | source | Scalable Bayesian phylogenetics (Fisher, Hassler, Ji, Baele, Suchard, Lemey), Phil. Trans. R. Soc. B, 2022: adaptive MCMC, HMC, parallelised likelihood, SMC, BEAGLE; BEAST XML files at github.com/suchard-group/scalableBayesianPhylogenetics | https://pmc.ncbi.nlm.nih.gov/articles/PMC9393558/, 2022, discussion (status needs checking) | 2026-11-25 | |
| L-QB-018 | q-bio.PE | named problem | "model parameters grow faster than the observed data": adding one observation adds two branch lengths; combinatorial tree space "many methods may work for small toy examples but fail when scaled" | PMC9393558, 2022, Discussion | 2026-11-25 | |
| L-QB-019 | q-bio.PE | source | Online tree expansion could help solve the problem of scalability in Bayesian phylogenetics (Truszkowski, Perrigo et al.), Syst. Biol. 2023: five named challenges | https://pmc.ncbi.nlm.nih.gov/articles/PMC10627553/, 2023, Challenges and Conclusions | 2026-11-25 | |
| L-QB-020 | q-bio.PE | named problem | "Tackling Path Degeneracy in SMC": founder effects limit SMC iterations (number of sequences that can be added); remedies (MCMC rejuvenation, rejection control) "not explored in the phylogenetics literature" | PMC10627553, 2023, Challenge 1 | 2026-11-25 | |
| L-QB-021 | q-bio.PE | named problem | "Balancing Local Versus Global Tree Modifications": accuracy vs scalability tradeoff "not very well understood"; Bouckaert et al. (2022) claim reconstruction is inherently global, authors say "require further investigation" | PMC10627553, 2023, Challenge 2 | 2026-11-25 | |
| L-QB-022 | q-bio.PE | named problem | near-formal: memory/time tradeoff of online phylogenetic inference (store partial likelihoods for hundreds of trees vs recompute); class = online SMC/MCMC on large alignments, measure = memory and run time | PMC10627553, 2023, Challenge 3 | 2026-11-25 | |
| L-QB-023 | q-bio.PE | named problem | "whether the approach of Bouckaert et al. (2022) could be reformulated as an SMC sampler"; "thorough comparison of existing methods is still missing" | PMC10627553, 2023, Challenge 4 and Conclusions | 2026-11-25 | |
| L-QB-024 | q-bio.PE | citation | Classical correctness results for distance methods cited as the baseline: Atteson 1999 (NJ correct if all errors below half shortest branch), Mihaescu et al. 2009, Lacey and Chang 2006, Erdos et al. 1999, Brown and Truszkowski 2012 (local changes sufficient given enough data) | PMC10627553, 2023, Challenge 2 | 2026-11-25 | |
| L-QB-025 | q-bio.PE | citation | Ji et al. 2020 "Gradients do grow on trees: a linear-time O(N)-dimensional gradient for statistical phylogenetics"; Dinh, Darling, Matsen 2018 online SMC; Wang, Wang, Bouchard-Cote 2019 annealed SMC | PMC9393558, 2022, reference list (refs 25, 31, 33) | 2026-11-25 | |
| L-QB-026 | q-bio.PE | adopter | BEAST / BEAGLE users (phylodynamics of SARS-CoV-2, Lemey et al. 2021 Nature "Untangling introductions and persistence in COVID-19 resurgence in Europe"; Hodcroft et al. 2021) | PMC9393558, 2022, refs 11-15 | 2026-11-25 | |
| L-QB-027 | q-bio.PE | scale | Analyses of SARS-CoV-2 genome sets "increasingly large" motivating online phylogenetics; Gill et al. 2020 "Online Bayesian phylodynamic inference in BEAST" for the size figures | PMC9393558 and PMC10627553, refs | 2026-11-25 | |
| L-QB-028 | q-bio.PE | category | candidate: (online / sequential Monte Carlo phylogenetic samplers, bound on error or variance as sequences are added); also (MCMC convergence monitoring in the online setting, "not yet entirely clear") | PMC10627553, 2023, Conclusions | 2026-11-25 | |
| L-QB-029 | q-bio.PE | source | Primer on inference and prediction with epidemic renewal models and sequential Monte Carlo: particle degeneracy, fixed-lag resampling, PMMH | https://arxiv.org/pdf/2503.18875, 2025, sections on SMC (partial read) | 2026-11-25 | |
| L-QB-030 | q-bio.PE | citation | Assessment of simulation-based inference methods for stochastic compartmental models (arXiv 2512.02528); Efficient sequential Bayesian inference for state-space epidemic models using ensemble data assimilation (arXiv 2512.05650; EnKF "less accurate for strongly nonlinear dynamics") | search-result text only [snippet] | 2026-11-25 | |
| L-QB-031 | q-bio.MN | source | Simulation and inference algorithms for stochastic biochemical reaction networks: from basic concepts to state-of-the-art (Warne, Baker, Simpson), 2018 | https://arxiv.org/pdf/1812.05759, 2018, sections 3-5 (status needs checking) | 2026-11-25 | |
| L-QB-032 | q-bio.MN | named problem | "An open question is related to the characterisation of biochemical reaction network models that will benefit from a MLMC scheme"; MLMC "perform poorly for some" models; no application of MLMC to the spatially heterogeneous case | arXiv 1812.05759, 2018, section 3 (status needs checking) | 2026-11-25 | |
| L-QB-033 | q-bio.MN | named problem | "many open questions" on approximations and coupling schemes for ABC-MLMC; "additional bias is incurred through the coupling scheme"; "not clear which method is the most widely applicable" | arXiv 1812.05759, 2018, section 4.4 (status needs checking) | 2026-11-25 | |
| L-QB-034 | q-bio.MN | term | "intractability of the likelihood" for the chemical master equation; "likelihood-free methods"; ABC, ABCMCMC, ABCSMC, ABCMLMC; multilevel Monte Carlo (MLMC); tau-leaping | arXiv 1812.05759, 2018, sections 3-4 | 2026-11-25 | |
| L-QB-035 | q-bio.MN | citation | Anderson, Ganguly, Kurtz 2011 "Error analysis of tau-leap simulation methods" (arXiv 0909.4790); Soloveichik 2009 "Robust stochastic chemical reaction networks and bounded tau-leaping" (arXiv 0803.1030) | search-result text only [snippet] | 2026-11-25 | |
| L-QB-036 | q-bio.MN | adopter | Stochastic simulation and inference packages named: COPASI, StochKit, StochPy, STEPS, ABC-SysBio, abctools, ABCtoolbox | arXiv 1812.05759, 2018, section 5 | 2026-11-25 | |
| L-QB-037 | q-bio.MN | category | candidate: (multilevel Monte Carlo / tau-leaping estimators for reaction networks, variance or bias bound by model class) | arXiv 1812.05759, 2018 | 2026-11-25 | |
| L-QB-038 | q-bio.GN | source | A survey of sequence-to-graph mapping algorithms in the pangenome era (Genome Biol. 2025), "Future directions" section | https://pmc.ncbi.nlm.nih.gov/articles/PMC12096488/, 2025 | 2026-11-25 | |
| L-QB-039 | q-bio.GN | named problem | near-formal: mapping to graphs with cycles / branching (repeat regions) without simplification: "precise alignment of complex regions while maintaining high accuracy and efficiency across the entire graph"; class = pangenome graphs (GFA), measure = mapping accuracy and time | PMC12096488, 2025, Future directions | 2026-11-25 | |
| L-QB-040 | q-bio.GN | named problem | Accuracy cost of converting graph alignments (GAF) to linear alignments (SAM) "remains underexplored"; "optimal coordinate system" for pangenome graphs unresolved | PMC12096488, 2025, Future directions | 2026-11-25 | |
| L-QB-041 | q-bio.GN | term | "sequence-to-graph (S2G) mapping", "elastic degenerate string (ED-string)", "polynomial-space index for linear-time pattern matching", GFA / GAF formats, "seeding and extending" | PMC12096488, 2025, sections on graph types and mapping | 2026-11-25 | |
| L-QB-042 | q-bio.GN | citation | Lower-bound results on indexing graphs cited in the survey (ref 35: polynomial-space index for linear-time pattern matching, surpassing previously established lower bounds) | PMC12096488, 2025, pangenome graph section; reference 35 to be fetched | 2026-11-25 | |
| L-QB-043 | q-bio.GN | adopter | Tool authors and pipelines needing graph mapping standards (users of GFA/GAF, gfatools); source says "many analysis tools support only specific formats" | PMC12096488, 2025 | 2026-11-25 | |
| L-QB-044 | q-bio.GN | category | candidate: (sequence-to-graph alignment algorithms, exact or bounded-error, with time bound on general pangenome graphs); weak call, source stresses engineering and standards | PMC12096488, 2025 | 2026-11-25 | |
| L-QB-045 | q-bio.CB | source | Advances in surrogate modeling for biological agent-based simulations: trends, challenges, future prospects (2025); roadmap for benchmarks (curate ABMs, constrain surrogate complexity, tiered resource constraints) | https://arxiv.org/pdf/2504.11617, 2025, parameter-estimation section and roadmap | 2026-11-25 | |
| L-QB-046 | q-bio.CB | named problem | near-formal: parameter estimation for ABMs "rely on a large number of ABM simulations, rarely quantify uncertainty"; no method "consistently outperformed the others"; absence of standardized benchmarks is "a notable limitation" | arXiv 2504.11617, 2025 | 2026-11-25 | |
| L-QB-047 | q-bio.CB | term | "surrogate models (SM)", "SMoRe ParS", "BINNs / UPINNs", "eFAST sensitivity analysis: 53,456 simulations", PhysiCell | arXiv 2504.11617, 2025 | 2026-11-25 | |
| L-QB-048 | q-bio.CB | citation | Cogno et al. "Recipes for calibration and validation of agent-based models in cancer biomedicine" (arXiv 2310.20031) | search-result text only [snippet] | 2026-11-25 | |
| L-QB-049 | q-bio.TO | source | Dössel and Loewe, atrial modeling review for ablation guidance (arXiv 2505.23717), sections 3 and 5 verification and validation | https://arxiv.org/pdf/2505.23717, 2025 | 2026-11-25 | |
| L-QB-050 | q-bio.TO | named problem | "whether [single-layer models] are suitable for in silico AFib vulnerability assessment remains open"; surrogate / ML models "might speed up the process of identifying points vulnerable to stimulation" | arXiv 2505.23717, 2025, sections 2 and 4 | 2026-11-25 | |
| L-QB-051 | q-bio.TO | term | "technical verification" (code solves governing equations for a numerical method) vs "validation"; "intended use"; "uncertainty quantification"; openCARP; n-version verification of cardiac simulators (Pathmanathan, ref 1002 region) | arXiv 2505.23717, 2025, section 5 and references | 2026-11-25 | |
| L-QB-052 | q-bio.TO | adopter | Clinics doing AFib ablation (intended use: guiding ablation); the source says missing step is comparison with measured EGM/ECG, "a lack of clinical electrical signals ... is not the problem" (fails checker part 3: gap is validation, not proof) | arXiv 2505.23717, 2025, section 5 | 2026-11-25 | |
| L-QB-053 | q-bio.TO | citation | Li, Camps, Rodriguez, Grau survey, solving the inverse problem of electrocardiography for cardiac digital twins (arXiv 2406.11445); downloaded but not read | search-result text only [snippet] | 2026-11-25 | |
| L-QB-054 | q-bio.QM | people | Suchard / Lemey / Baele (BEAST, BEAGLE); Bouchard-Cote, Matsen, Darling (SMC phylogenetics); Warne, Baker, Simpson (stochastic reaction networks); Hénin, Shirts, Valsson (free energy); Dössel, Loewe (cardiac). Search with "open problem" and "survey". | author lists of the documents read | 2026-11-25 | |
| L-QB-055 | q-bio.QM | category | candidate: (likelihood-free / simulation-based inference for mechanistic biological models, convergence or bias guarantee per method); recurring across MN, CB, PE sources | arXiv 1812.05759, 2504.11617, 2503.18875 | 2026-11-25 | |

## 2. Coverage by child area

Row count of table: 55 leads. By scope: NC 10, BM 6, PE 14, MN 7, GN 7, CB 4, TO 5, QM 2, SC 0. Total 55.

| Child area | Documents read bearing on it | Leads | Status |
|---|---|---|---|
| q-bio.BM | 2202.04164, 2008.03067 | 6 | covered (MD and free energy only; protein structure/design not reached) |
| q-bio.CB | 2504.11617 | 4 | touched |
| q-bio.GN | PMC12096488 | 7 | touched (pangenome mapping only; assembly, variant calling not reached) |
| q-bio.MN | 1812.05759 | 7 | covered |
| q-bio.NC | 2505.21185, 2512.09502, 2211.15963 | 10 | covered (network simulation only) |
| q-bio.PE | PMC9393558, PMC10627553, 2503.18875 | 14 | covered |
| q-bio.QM | cross-cutting (inference documents above) | 2 | touched |
| q-bio.SC | none | 0 | not reached |
| q-bio.TO | 2505.23717 | 5 | touched |

Kinds count (55 total): citation 10, named problem 14 (near-formal: L-QB-003, 004, 022, 039, 046 = 5), source 9, term 7, category 6, adopter 5, scale 3, people 1.

## 3. Documents read

Own text (downloaded, read with grep and file reader):
1. https://arxiv.org/pdf/2505.21185 Topical review / "Constructive community race", 2025: introduction, discussion, benchmarking recipe.
2. https://arxiv.org/pdf/2512.09502 Scalable construction of spiking networks on thousands of GPUs, 2025: introduction, memory levels.
3. https://arxiv.org/pdf/2211.15963 Simulation and assimilation of the digital human brain, 2022: abstract, scale, methods.
4. https://arxiv.org/pdf/2202.04164 Enhanced sampling review (LiveCoMS), 2022: introduction and limitations; searched for open questions.
5. https://arxiv.org/pdf/2008.03067 Best practices for alchemical free energy, 2020: grep for consensus and future passages.
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC9393558/ Scalable Bayesian phylogenetics, 2022: discussion, references.
7. https://pmc.ncbi.nlm.nih.gov/articles/PMC10627553/ Online tree expansion, 2023: challenges 1-4, conclusions (challenge 5 not read).
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC12096488/ S2G mapping survey, 2025: future directions, graph types.
9. https://arxiv.org/pdf/1812.05759 Stochastic biochemical reaction networks, 2018: open questions, outlook.
10. https://arxiv.org/pdf/2505.23717 Atrial modeling review, 2025: verification and validation, open questions.
11. https://arxiv.org/pdf/2504.11617 Surrogate modeling for biological ABMs, 2025: parameter estimation, roadmap.
12. https://arxiv.org/pdf/2503.18875 Epidemic renewal models and SMC primer, 2025: partial (grep for degeneracy and limits).

Summaries only: none used for leads except web-search result text, marked [snippet].

Documents found but not read: arXiv 2406.11445 (ECG inverse problem survey; downloaded, not read), 2105.06222 (benchmark best practices), PMC9202356 (alchemical estimator reproducibility), 2310.20031, 2512.02528, 2512.05650, 0909.4790, 0803.1030, 1608.06582 (Schnoerr et al. review), 2401.10029, PMC9393558 refs (BEAGLE papers), HAL 2018 "key open problems" MD review, Miao and McCammon 2016, Eizenga et al. pangenome review.

Practitioner source: no release notes, roadmaps or white papers were read. The nearest are the NEST GPU and digital-brain papers (simulator developers' own reports) and the BEAST/BEAGLE material in PMC9393558. Searches for solver release notes were not run (budget, three of the searches spent on reviews).

## 4. Not reached

q-bio.SC (subcellular: whole-cell models, spatial stochastic simulation like STEPS, cryo-EM/tomography pipelines); q-bio.BM protein structure prediction and design (AlphaFold-type cost, docking); q-bio.GN assembly, read alignment, variant calling, single-cell pipelines, large-scale alignment complexity; q-bio.QM imaging, spike sorting, and tool benchmarks; q-bio.TO beyond atrial (cardiac mechanics, blood flow, tumour growth); q-bio.PE population-genetic inference (coalescent, ARG inference) and ecological models; q-bio.NC beyond simulators (neural data analysis). With more budget: read the BEAGLE and OpenMM/GROMACS release notes, the HAL key-open-problems MD review, a genome assembly/ARG inference review, and a whole-cell modeling review.

## 5. Yield signal

Moderate. Sources state their own gaps as algorithm-with-guarantee targets in a few places: SMC/MCMC online phylogenetics (path degeneracy, local versus global updates, memory-time tradeoff), MLMC for reaction networks (which model classes benefit; coupling bias), and graph-mapping with bounded accuracy on pangenome graphs, which are near-formal. Roughly seven distinct (object, property) categories appeared; strongest are online SMC phylogenetics error control, MLMC/tau-leaping estimator bounds, and sequence-to-graph alignment with time/accuracy bounds. Weaker: neural-simulator scaling (sources say benchmarks and validation are the gap), alchemical free energy (sources say best-practice consensus), and cardiac models (the source says validation against measured signals, not proof, is missing, so it fails checker part 3). Confidence is medium-low: six of nine child areas were only touched or not reached, and no solver release notes were read.

## 6. Run stats

Start 16:02:58, end 16:08:20. Web searches 9 (plus 1 arXiv API attempt that returned nothing useful). Downloads 14 (11 arXiv PDFs, 3 PMC pages). Summarising fetches 0. Failed or refused requests: arXiv API queries returned empty or timed out (2 commands). Documents read in own text: 12.
