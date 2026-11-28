# Leads for MSC-82 (Statistical mechanics, structure of matter)

All rows retrieved 2026-11-25. Source dates are given in `from`; any source older than three years has its problem status marked "needs checking".

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-82-001 | 82M | term | "critical slowing down": correlation time tau ~ L^z; local algorithms z ~ 2, exponentially worse at first-order transitions ("supercritical slowing down") | https://arxiv.org/pdf/cond-mat/0103318 (Wang, 2001), sec. on slowing down. Needs checking (2001) | 2026-11-25 | |
| L-82-002 | 82M | named problem | near-formal: dynamical critical exponent of Swendsen-Wang for 2D Ising "is very difficult" to determine (estimates of z_sw drift with L); Wolff single-cluster gives z=1 for the quoted dynamics. Object: cluster algorithms; property: proven bound on z | https://arxiv.org/pdf/cond-mat/0103318 (Wang 2001), discussion of Lz_sw. Needs checking (2001) | 2026-11-25 | |
| L-82-003 | 82M | named problem | near-formal: "no rigorous proof of ergodicity for the xy-version of the straight event chain algorithm is known to the authors"; ergodicity of (generalized) event chain Monte Carlo "still largely unknown"; need to compare straight vs reflected versions, uniform vs xy refreshment | https://arxiv.org/pdf/2208.04751 (Faulkner and Livingstone, review "Sampling algorithms in statistical physics", 2022), Remark 1 of sec. 5.3 and sec. 7 Discussion. Needs checking (2022) | 2026-11-25 | |
| L-82-004 | 82M | citation | Bierkens, Roberts, Zitt (2019), ergodicity of piecewise deterministic Markov processes, cited as the statisticians' route to event-chain ergodicity | https://arxiv.org/pdf/2208.04751 sec. 7 | 2026-11-25 | |
| L-82-005 | 82M | citation | Chertkov and Vucelja (2011) on skew-detailed-balance/lifted chains, cited for event chain skew-reversibility | https://arxiv.org/pdf/2208.04751 sec. 5.3 | 2026-11-25 | |
| L-82-006 | 82M | citation | Krauth (2006) "Statistical Mechanics: Algorithms and Computations" cited for event-chain/hard-disk discussion | https://arxiv.org/pdf/2208.04751 (2022) | 2026-11-25 | |
| L-82-007 | 82M | named problem | near-formal: "topological freezing" / "topological tunneling" in lattice QCD HMC: topologically indeterminate configurations get divergent force, giving demonstrable non-ergodicity; open boundary conditions only treat the symptom; "generalised critical slowing down" may persist. Object: HMC variants; property: autocorrelation scaling in a (the lattice spacing) | https://arxiv.org/pdf/2401.16620 (Boyle, "Advances in algorithms for solvers and gauge generation", 2024), sec. 2.2.1 | 2026-11-25 | |
| L-82-008 | 82M | named problem | near-formal: "It remains to be seen whether any (or all) of the Fourier acceleration approaches to HMC (RMHMC, FTHMC, GFFAHMC) lead to a net simulation time speed up"; no guarantee of continuum-limit scaling | https://arxiv.org/pdf/2401.16620 sec. 4.1 (2024) | 2026-11-25 | |
| L-82-009 | 82M | scale | Gauge-configuration MCMC "from up to 10^10 degrees of freedom"; run on Frontier AMD GPUs; "102 PFLOPS lattice QCD quark solver on Fugaku" is cited; algorithmic gains "comparable to decades of exponential growth under Moore's law". Place to look for a value-proxy figure | https://arxiv.org/pdf/2401.16620 sec. 1, sec. 4.1, refs (2024) | 2026-11-25 | |
| L-82-010 | 82M | term | Fermion Krylov solver critical slowing down: iterations n ~ (-log Tol) sqrt(kappa)/2 ~ 4/(a m_ud) diverging in the continuum limit at fixed physical quark mass; multigrid as the cure. Property: solver iteration count independent of lattice spacing | https://arxiv.org/pdf/2401.16620 sec. 3 (2024) | 2026-11-25 | |
| L-82-011 | 82M | category | (lattice Markov chain samplers / HMC with field transformations, continuum-limit autocorrelation scaling). Candidate (object, property) | https://arxiv.org/pdf/2401.16620 secs. 2 to 4 (2024) | 2026-11-25 | |
| L-82-012 | 82M | adopter | USQCD SciDAC-5 workpackage tuning field-transformation HMC in the Grid library on ORNL Frontier; would change which HMC variant is run | https://arxiv.org/pdf/2401.16620 sec. 4.1 (2024) | 2026-11-25 | |
| L-82-013 | 82M | adopter | GROMACS developers: Verlet pair-list buffer set automatically from an energy-drift tolerance (default 0.005 kJ/mol/ns per particle); constraint drift ~0.0001 kJ/mol/ns per particle in single precision. A proven drift bound would change the default | https://manual.gromacs.org/2023/reference-manual/algorithms/molecular-dynamics.html, "Energy drift and pair-list buffering" (2023 manual) | 2026-11-25 | |
| L-82-014 | 82M | named problem | near-formal: Verlet buffer error estimate vs actual total-energy drift: estimate is "a factor of 6 higher" than measured drift in an SPC/E test because of error cancellation; rigorous or sharp drift bound for finite-buffer pair lists in nonconstant-force cut-offs ("still be energy drift when the forces are non-zero at the cut-off") | https://manual.gromacs.org/2023/reference-manual/algorithms/molecular-dynamics.html, Fig. 5 and surrounding text (2023) | 2026-11-25 | |
| L-82-015 | 82M | named problem | near-formal: Langevin-Verlet thermostats give time-step-dependent sampling statistics in AMBER, GROMACS and LAMMPS; the G-JF discrete fluctuation-dissipation thermostat shows "no detectable changes in the sampling statistics as the time step is varied". Property: configurational and kinetic sampling error as function of dt for a class of integrators | https://arxiv.org/pdf/1303.7011 (Gronbech-Jensen, Hayre, Farago, 2013), abstract. Needs checking (2013) | 2026-11-25 | |
| L-82-016 | 82M | citation | Gronbech-Jensen and Farago (2013), "A simple and effective Verlet-type algorithm for simulating Langevin dynamics", the G-JF base reference | https://arxiv.org/pdf/1303.7011 intro (2013) | 2026-11-25 | |
| L-82-017 | 82M | adopter | AMBER, GROMACS and LAMMPS maintainers: the thermostat implementations tested would change if a time-step-independent-sampling guarantee were available | https://arxiv.org/pdf/1303.7011 abstract (2013) | 2026-11-25 | |
| L-82-018 | 82M | named problem | near-formal: free-energy computation is "a difficult problem for Monte Carlo"; thermodynamic integration; density-of-states methods (multicanonical, flat-histogram, "equal-hit") effective for first-order transitions; no guarantee statement given. Needs checking (2001) | https://arxiv.org/pdf/cond-mat/0103318 free energy section and conclusions (2001) | 2026-11-25 | |
| L-82-019 | 82M | citation | Swendsen and Wang cluster algorithm and Wolff single-cluster; transition matrix method of Wang as cited for density of states | https://arxiv.org/pdf/cond-mat/0103318 refs (2001) | 2026-11-25 | |
| L-82-020 | 82D | scale | MLIP MD scale figures: SNAP ~10^-6 proc-s/atom/step on ~20 billion C atoms on 27,900 GPUs (Summit); DeepMD ~10^-5 proc-s/atom/step on 127 million Cu atoms; ~10^3 s/atom/step quoted for ab initio comparison; 0.5 trillion atoms on 27,336 GPU nodes for H2/Pt(111) | https://arxiv.org/pdf/2503.09814 (Jacobs et al., "A practical guide to machine learning interatomic potentials", 2025), performance section | 2026-11-25 | |
| L-82-021 | 82D | named problem | near-formal: MLIPs that are "non-conservative in the sense that the forces are not directly calculated by differentiating the PES" are among the best performing; property: energy conservation and stable MD in long runs for non-conservative force models | https://arxiv.org/pdf/2503.09814 sec. 2 (2025) | 2026-11-25 | |
| L-82-022 | 82D | named problem | near-formal: low test error does not predict reliability in MD; "unable to extrapolate to accurately model new elements or local structures"; extrapolation failures encountered in studies; rare-event sampling. Object: MLIP; property: error bound on MD observables given training distribution | https://arxiv.org/pdf/2503.09814 secs. on extrapolation and benchmarks (2025). Possibly model-fidelity bottleneck, not proof | 2026-11-25 | |
| L-82-023 | 82D | source | "Six Open Questions in Machine-Learned Interatomic Potential Foundation Models" arXiv 2606.07327 (June 2026) | [snippet] web search result list, not downloaded | 2026-11-25 | |
| L-82-024 | 82D | source | Xia, Zhang, Jiang, ML potentials review with open challenges list, arXiv 2502.07335 (2025) | [snippet] web search result list, not downloaded | 2026-11-25 | |
| L-82-025 | 82D | adopter | Matlantis (PFP universal MLIP), DeepMD and Allegro/SNAP developers named as running large-scale MD; would change which potential families they ship if error guarantees existed | https://arxiv.org/pdf/2503.09814 performance section (2025) | 2026-11-25 | |
| L-82-026 | 82C | named problem | near-formal: derivation of Euler equations for compressible fluids from the Boltzmann equation; "existence of global weak solutions of (7.1) is still unknown, a major open problem of the theory of hyperbolic systems". Prestige-like, likely no deployment path under spec section 4 | https://www.cmls.polytechnique.fr/perso/golse.francois/Surveys/FGEcm04.pdf (Golse, 2004), sec. 7. Needs checking (2004) | 2026-11-25 | |
| L-82-027 | 82C | named problem | complete argument justifying formal derivation of viscous-heating-corrected drift-diffusion temperature equation from Boltzmann "remains a real challenge" | https://www.cmls.polytechnique.fr/perso/golse.francois/Surveys/FGEcm04.pdf sec. 6 (2004). Needs checking | 2026-11-25 | |
| L-82-028 | 82C | named problem | "Conjecture 6 (Spectral gap for the BGNST model)": spectral gap of the piston model bounded below by const N^-2. A checkable, stated conjecture | https://arxiv.org/pdf/2009.06284 (Balint, Gilbert, Szasz, Toth survey on billiards and statistical physics, 2020), sec. on Fourier law models. Needs checking (2020) | 2026-11-25 | |
| L-82-029 | 82C | named problem | "Conjecture 1": Lorentz gas in R^d, d>=2, spherical scatterers is ergodic for an arbitrary configuration of identical fixed scatterers; "Conjecture 4 (Complexity hypothesis)"; "Conjecture 5" exponential decay of correlations for Sinai billiards with corner points | https://arxiv.org/pdf/2009.06284 sec. 2.3 and 3 (2020). Prestige-type, likely excluded; needs checking | 2026-11-25 | |
| L-82-030 | 82C | named problem | "systematic derivation of Fourier's law remains far out of reach"; ergodic Hamiltonian systems known only for a few examples besides hard balls | https://arxiv.org/pdf/2009.06284 sec. 3 and intro (2020). Needs checking | 2026-11-25 | |
| L-82-031 | 82C | citation | Bálint-Tóth, [BT12] example where the subexponential complexity hypothesis fails; [BDL18] exponential decay of correlations for planar Sinai billiard flows; [BGN+17] piston model | https://arxiv.org/pdf/2009.06284 Conjectures 4 to 6 (2020) | 2026-11-25 | |
| L-82-032 | 82C | citation | Pulvirenti and Simonella, review of fluid derivations from Hamiltonian particle dynamics, Memoirs EMS 14(2) (2026) | https://msp.org/memocs/2026/14-2/memocs-v14-n2-p02-p.pdf [snippet] | 2026-11-25 | |
| L-82-033 | 82C | source | Lebowitz, Olla, Stoltz, BIRS 12w5013 (2012) open-problems report (upper bounds on divergence of thermal conductivity; derivation of macroscopic equations) | [snippet] web search; direct download blocked by a Cloudflare challenge, not circumvented. Needs checking (2012) | 2026-11-25 | |
| L-82-034 | 82C | source | Lebowitz, "A selection of nonequilibrium issues" (arXiv math-ph/0701047) and Bonn lecture notes on hydrodynamic scaling | [snippet] (2007) | 2026-11-25 | |
| L-82-035 | 82B | category | (event-chain / non-reversible lifted samplers for particle systems, ergodicity and mixing-rate ordering) | https://arxiv.org/pdf/2208.04751 sec. 7 (2022) | 2026-11-25 | |
| L-82-036 | 82B | term | "parallel tempering" and "multicanonical / flat-histogram" as the remedies for exponentially long flipping times at first-order transitions and topological freezing | https://arxiv.org/pdf/2401.16620 sec. 4.3; https://arxiv.org/pdf/cond-mat/0103318 (2024, 2001) | 2026-11-25 | |
| L-82-037 | 82B | named problem | "Fourier law: A Challenge to Theorists" (math-ph/0002052, Bonetto, Lebowitz, Rey-Bellet): no rigorous derivation of Fourier's law for deterministic dynamics | [snippet] web search; cited as reference in https://arxiv.org/pdf/2009.06284 (2020). Needs checking | 2026-11-25 | |
| L-82-038 | 82B | citation | Geman and Geman (1984): Ising-type Gibbs sampling in image processing, cited as cross-pollination between statistical physics and statistics | https://arxiv.org/pdf/2208.04751 sec. 7 (2022) | 2026-11-25 | |
| L-82-039 | 82M | source | Grid lattice-QCD library, USQCD SciDAC project pages (plaquette flow, FT-HMC implementation) | https://arxiv.org/pdf/2401.16620 refs [85, 86] (2024) | 2026-11-25 | |
| L-82-040 | 82M | people | Peter Boyle, Yikai Huo (gauge-fixed Fourier accelerated HMC), Krauth (event chain), Bierkens/Roberts (PDMP ergodicity): search with "open problem" and "survey" | https://arxiv.org/pdf/2401.16620; https://arxiv.org/pdf/2208.04751 (2024, 2022) | 2026-11-25 | |

## 2. Coverage by child area

Row count: 40 leads. By scope: 82B 4 (L-82-035 to 038); 82C 9 (026 to 034); 82D 6 (020 to 025); 82M 21 (001 to 019, 039, 040).

| Child area | Documents read bearing on it | Leads | Status |
|---|---|---|---|
| 82Bxx Equilibrium statistical mechanics | Sampling algorithms review; Wang 2001; Boyle 2024 (partly) | 4 | touched |
| 82Cxx Time-dependent / nonequilibrium | Golse 2004; Balint et al. 2020 | 9 | touched |
| 82Dxx Applications to specific physical systems | Jacobs et al. 2025 (MLIP guide) | 6 | touched |
| 82Mxx Basic methods (MC, MD) | Sampling review; Wang 2001; Boyle 2024; GROMACS manual; G-JF paper | 21 | covered |

Totals: covered 1, touched 3, not reached 0.

## 3. Documents read

All read in own text (downloaded, pdftotext or HTML stripped, grepped, relevant sections read).

1. https://arxiv.org/pdf/2208.04751, "Sampling algorithms in statistical physics: a guide for statistics and machine learning", 2022. Remark 1 sec. 5.3, sec. 7 Discussion, ergodicity and event chain sections.
2. https://arxiv.org/pdf/2401.16620, Boyle, "Advances in algorithms for solvers and gauge generation", 2024. Secs. 1 to 4.
3. https://arxiv.org/pdf/2009.06284, Balint, Gilbert, Szasz, Toth, billiards and statistical physics survey, 2020. Conjectures 1 to 6.
4. https://www.cmls.polytechnique.fr/perso/golse.francois/Surveys/FGEcm04.pdf, Golse, hydrodynamic limits (ECM), 2004. Sec. 6 to 7.
5. https://manual.gromacs.org/2023/reference-manual/algorithms/molecular-dynamics.html, GROMACS reference manual, 2023 (practitioner). Energy drift and pair-list buffering.
6. https://arxiv.org/pdf/cond-mat/0103318, Wang, "Efficient Monte Carlo Simulation Methods in Statistical Physics", 2001. Slowing down, free energy, conclusions.
7. https://arxiv.org/pdf/1303.7011, Gronbech-Jensen et al., G-JF thermostat, 2013. Abstract and intro only.
8. https://arxiv.org/pdf/2503.09814, Jacobs et al., practical guide to MLIPs, 2025. Secs. 2, performance, extrapolation (grep-guided, not read in full).

Documents found but not read: arXiv 2606.07327 (Six Open Questions in MLIP foundation models, 2026); arXiv 2502.07335 (Xia et al., 2025); Memoirs EMS 2026 Pulvirenti-Simonella and 2025 kinetic-theory open-questions paper (msp.org, paywalled); BIRS 12w5013 report (download returned a Cloudflare challenge page, not bypassed); Lebowitz math-ph/0701047 and math-ph/0002052; Bonn lecture notes; Rutgers Lebowitz 626.pdf (404 page); arXiv 2005.05869 (energy-momentum conserving integrators; downloaded, not read); Janke Ising lecture notes; Katzgraber 0905.1629.

## 4. Not reached

- Real-world 82D areas other than MLIPs: plasmas (PIC, gyrokinetics), polymers, semiconductors, biological MD, traffic and social models, soft matter. No document read on them.
- 82B: rigorous results (Ising/Potts phase transitions, spin glasses, lattice-gas counting), free-energy estimators with guarantees, Monte Carlo for hard-sphere packing.
- 82C: kinetic theory solvers (DSMC), stochastic PDE, large-deviation theory, Boltzmann deterministic solvers.
- 82M: LAMMPS/OpenMM/NAMD release notes and roadmaps, replica exchange theory, tensor-network and quantum Monte Carlo methods (sign problem), ML-based sampling (Boltzmann generators) guarantees.
- Would read: the 2026 MLIP open-questions paper, a DSMC or plasma-PIC review, the BIRS report via another copy, and a Boltzmann-generator survey.

## 5. Yield signal

Moderate. The clearest checkable specifications come from method design: continuum-limit autocorrelation scaling of lattice-field samplers (topological freezing, Fourier-accelerated HMC, solver iteration counts), ergodicity and mixing-rate ordering for event-chain and lifted samplers, and time-step-independent sampling or drift bounds for MD thermostats and pair-list buffering. About six distinct (object, property) categories were seen: HMC variants with autocorrelation scaling, event-chain ergodicity, Krylov/multigrid solver iteration bounds, MD thermostat sampling bias, pair-list energy-drift bounds, MLIP MD reliability. The strongest are the lattice and MD-integrator ones, which have named adopters and quantified scale; MLIP reliability looks like a model-fidelity bottleneck, and the billiard/Boltzmann hydrodynamic-limit conjectures read as prestige problems with no deployment path (spec section 4). Confidence is low to moderate: eight documents, one practitioner manual, and two of the four children were read only through one document each.

## 6. Run stats

- Start time: 15:49:20. End time: 15:52:32.
- Web searches: 4.
- Downloads: about 14 attempted (12 succeeded as usable files; several initial failures from a shell word-splitting error, retried). Of the usable ones, 8 were read.
- Summarising fetches: 0.
- Failed or refused requests: 3 (BIRS report Cloudflare challenge, Rutgers 404, first parallel arXiv batch failed from a script error, not refusal).
- Documents read in own text: 8.
