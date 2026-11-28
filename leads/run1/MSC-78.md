# Leads for MSC-78 (Optics, electromagnetic theory)

Retrieved 2026-11-25. Children: 78Axx (general topics), 78Mxx (basic methods). Nearly all material found sits under 78M (numerical solvers, inverse design) and 78A (photonic design bounds, quantum/nonlinear design).

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-78-001 | 78Mxx | source | Photonic inverse design review, update of the 2018 review; states main goal as "development of fast electromagnetic simulators, which are scalable to large 3D footprints"; several hundred sequential simulations (two per adjoint step) per design | https://arxiv.org/pdf/2602.18666 , Schul, Mason, Eun, Ahn, Vuckovic, 2026, intro and sections 2-5 | 2026-11-25 | |
| L-78-002 | 78Mxx | term | "adjoint optimization" / "adjoint method": gradient from two full-wave simulations, "mathematically very similar to back-propagation" | 2602.18666 intro, 2026 | 2026-11-25 | |
| L-78-003 | 78Mxx | scale | Size classes: large-scale inverse design > 20 um x 20 um (~50 lambda/n); metasurface of ~20,000 lambda designed with fast approximate solver + adjoint; 1D gratings 10^4-10^5 lambda. Source for the value-proxy scale factor | 2602.18666 section 2, 2026 | 2026-11-25 | |
| L-78-004 | 78Mxx | category | (adjoint inverse design of large 3D photonic structures, convergence to global rather than local optimum). Text: adjoint "can result in the optimization being stuck in some non-optimal local minimum"; "GLOnet-based optimization" named | 2602.18666 section 2, 2026 | 2026-11-25 | |
| L-78-005 | 78Mxx | category | near-formal: (free-form metasurface full-wave optimization, solver cost). Source says "even with current state-of-the-art electromagnetic solvers, free-form 2D optimization of large-area metasurfaces remains a challenging task"; class (domain size), threshold (accuracy vs full-wave) and measure not fixed | 2602.18666 section 2, 2026 | 2026-11-25 | |
| L-78-006 | 78Mxx | category | (design-rule-compliant inverse design, guarantee of manufacturability and robustness). Source lists four strategies (analytic constraints, always-feasible parameterization, lithography models, ML); "always-feasible" frameworks "guaranteed to satisfy length-scale constraints" | 2602.18666 section 3, 2026 | 2026-11-25 | |
| L-78-007 | 78Mxx | term | "always-feasible" design parameterization; "design rule checks (DRC)", "thousands of design rule checks"; "structure transformation"; "two-level hyperbolic tangent projection" | 2602.18666 section 3, 2026 | 2026-11-25 | |
| L-78-008 | 78Mxx | adopter | Commercial silicon-photonics foundries (design rules imposed on inverse-designed devices); AIM Photonics 3000 nm multiproject wafers used in the cited test; Google (inverse-designed CWDM demux, OFC 2024) | 2602.18666 section 3 and Fig. 2/3 caption, 2026 | 2026-11-25 | |
| L-78-009 | 78Mxx | citation | Piggott et al. 2020, first inverse design in commercial silicon process, ±0.6 dB device-to-device variability (ref 36 of the review) | 2602.18666 refs, section 3 | 2026-11-25 | |
| L-78-010 | 78Mxx | citation | Hammond et al., "High-performance hybrid time/frequency-domain topology optimization for large-scale photonics inverse design", Opt. Express 30, 4467-4491 (2022) | 2602.18666 ref 48 | 2026-11-25 | |
| L-78-011 | 78Mxx | citation | Lu, J. et al., "A systolic update scheme to overcome memory bandwidth limitations in GPU-accelerated FDTD simulations", arXiv:2502.20610 (2025): FDTD is memory-bandwidth bound | 2602.18666 ref 3 | 2026-11-25 | |
| L-78-012 | 78Mxx | citation | Mahlau et al., FDTDX, arXiv:2412.12360 (2024): memory-efficient reverse-mode AD from time reversibility of Maxwell's equations; Meep "limited to CPU"; 288 M cells ~10x Meep, 415x Ceviche | https://arxiv.org/pdf/2412.12360 sections 1, 2.2, benchmark, 2024 | 2026-11-25 | |
| L-78-013 | 78Mxx | named problem | near-formal: exact/stable inverse of the FDTD update in the presence of PML. Text: time reversibility holds "for linear materials"; "the PML ... are not invertible as they absorb energy", so boundary-layer fields must be stored every step. Property wanted: memory-optimal exact gradient with PML and lossy/dispersive media. Class and measure (gradient error) choosable | 2412.12360 section 2.2, 2024 (status needs checking: older than 3 years not applicable) | 2026-11-25 | |
| L-78-014 | 78Mxx | term | "recursive halving", "treeverse", "checkpoints" (memory-for-runtime trade in reverse-mode differentiation of FDTD); "vector Jacobian product" | 2412.12360 section 2.2, 2024 | 2026-11-25 | |
| L-78-015 | 78Mxx | adopter | Users of FDTD codes who run inverse design: Meep, Ceviche, Lumerical, OmniSim, Tidy3D listed as comparison set; Meep stated to lack GPU and AD support | 2412.12360 feature table, 2024 | 2026-11-25 | |
| L-78-016 | 78Mxx | named problem | near-formal: stability of time-domain PML for Maxwell with spatially varying damping. "It is still an open issue whether or not the stability holds true when the damping functions vary with spatial variables, which happens in practical applications" (proved only for constant sigma_x = sigma_y) | https://aimspress.com/aimspress-data/era/2024/3/PDF/era-32-03-087.pdf , Jichun Li, Electronic Research Archive 32(3), 2024, end of section 4 | 2026-11-25 | |
| L-78-017 | 78Mxx | named problem | near-formal: stability analysis and numerical schemes for PML models in metasurfaces and time-varying media ("More mathematical works are needed") | Li 2024, section 5 | 2026-11-25 | |
| L-78-018 | 78Mxx | citation | Li 2024 reference list items [132, 133, 136] (PML in metamaterials/dispersive media stability) and [137-144] (metasurfaces, time-varying media) | Li 2024, sections 4-5 | 2026-11-25 | |
| L-78-019 | 78Mxx | named problem | "the analysis of the PML in the presence of interface waves is still an open problem"; stability of PML for Stoneley and Scholte waves "still an open problem" (elastic setting; may transfer to guided/interface modes in electromagnetics) | https://arxiv.org/pdf/2201.03733 , Duru and Kreiss, PML review, 2022, Remark 1 and Remark 7 (status needs checking: over 3 years old at 2022 posting? now ~4.8 years) | 2026-11-25 | |
| L-78-020 | 78Mxx | named problem | "mathematical analysis and the development of provably stable and accurate numerical approximation of the PML is a challenge in many applications"; mode-analysis proofs "too technical to be extended to the analysis of numerical approximations"; energy method with SBP-SAT and DG gives stable discrete PML | Duru and Kreiss 2022, section 8 | 2026-11-25 | |
| L-78-021 | 78Mxx | term | "geometric stability condition" (hyperbolic IVP condition under which PML stays stable); "SBP-SAT", "energy estimates in Laplace space" | Duru and Kreiss 2022, sections 4, 8 | 2026-11-25 | |
| L-78-022 | 78Mxx | citation | Duru and Kreiss refs: Abarbanel and Gottlieb 1997/1998 (PML analysis); Alpert, Greengard, Hagstrom 2002 (nonreflecting BCs for time-dependent wave equation); Appelo and Hagstrom 2015 (DG second-order form) | Duru and Kreiss 2022, reference list | 2026-11-25 | |
| L-78-023 | 78Mxx | adopter | Open HPC packages WaveQLab3D and ExaHyPE carry the provably stable PML (seismology; PML cut domain to 3.8% of the reference LOH1 domain, 96% resource saving) | Duru and Kreiss 2022, section 8 | 2026-11-25 | |
| L-78-024 | 78Mxx | scale | LOH1 benchmark: PML reduces domain to 3.8095% of large domain, saving 96.19% of resources (a figure for the fractional improvement factor, acoustic/elastic) | Duru and Kreiss 2022, section 8 | 2026-11-25 | |
| L-78-025 | 78Axx | category | (photonic design problems, certified global optimality / performance bounds). "Duality gap": "are the limits loose, signifying a large duality gap, or are there as-yet undiscovered superior designs?" | https://arxiv.org/pdf/2504.10469 , Chao, Amaolo, Molesky, Rodriguez, 2025, introduction | 2026-11-25 | |
| L-78-026 | 78Axx | term | "quadratically constrained quadratic program (QCQP)", "Lagrangian duality", "lifting to a semi-definite program", "strong duality", "verlan initialization", "local dual / global dual" bounds | Chao et al. 2025, intro and sections on duality | 2026-11-25 | |
| L-78-027 | 78Axx | named problem | near-formal: tightness of QCQP dual bounds for photonic design (Purcell enhancement, scattering, absorption, communication channels). Structures from the verlan method reach within a factor of two of the bound; whether bound or design is loose is open. Class (objective, design region size) and threshold choosable | Chao et al. 2025, abstract and discussion | 2026-11-25 | |
| L-78-028 | 78Axx | citation | Angeris, Vuckovic, Boyd, "Computational Bounds for Photonic Design", ACS Photonics 6, 1232 (2019) | 2602.18666 ref 124 | 2026-11-25 | |
| L-78-029 | 78Axx | citation | Gertler, Kuang, Christie, Li, Miller, "Many photonic design problems are sparse QCQPs", Sci. Adv. 11, eadl3237 (2025) | 2602.18666 ref 125 | 2026-11-25 | |
| L-78-030 | 78Axx | citation | Kuang, Miller, Miller, "Bounds on the Coupling Strengths of Communication Channels and Their Information Capacities", IEEE TAP 73, 3959 (2025) | 2602.18666 ref 126 | 2026-11-25 | |
| L-78-031 | 78Axx | people | O. D. Miller, A. W. Rodriguez, J. Vuckovic, S. Boyd, S. G. Johnson groups (photonic bounds and inverse design); "further advancement of computational bounds (in particular making them stricter) will eventually help choose initial device footprint" | 2602.18666 conclusion, refs 124-127, 2026 | 2026-11-25 | |
| L-78-032 | 78Axx | category | (quantum/nonlinear inverse design, Kerr combs, Q/V maximization, objective under Lugiato-Lefever dynamics): "recent efforts have emerged where nonlinear equations are directly optimized"; no stated guarantee | 2602.18666 section 5, 2026 | 2026-11-25 | |
| L-78-033 | 78Axx | term | "meta-dispersion"; "Q/V maximization"; "S-matrix engineering"; "nonlinear metasurface, record SHG efficiency 0.38 mW/W^2" | 2602.18666 section 5, 2026 | 2026-11-25 | |
| L-78-034 | 78Mxx | source | Hybrid ML + physics inverse design review; "Data availability remains a critical bottleneck"; inverse problems "ill-posed"; open questions on shared latent representation of a Pareto front; "rigorous metrics or complexity bounds" for how many degrees of freedom help | https://arxiv.org/pdf/2507.00546 , 2025, sections 3-5 | 2026-11-25 | |
| L-78-035 | 78Mxx | named problem | near-formal: complexity bound on design freedom. "Future research may develop rigorous metrics or complexity bounds that quantify when adding more degrees of freedom ceases to provide meaningful gains" | 2507.00546 section 5, 2025 | 2026-11-25 | |
| L-78-036 | 78Mxx | named problem | "it remains an open question whether a single or shared latent representation is sufficient to capture the complex topology of an entire [Pareto] front" (not near-formal; a representation question) | 2507.00546 section 5, 2025 | 2026-11-25 | |
| L-78-037 | 78Mxx | citation | Lin and Johnson, "Overlapping domains for topology optimization of large-area metasurfaces", Opt. Express 27, 32445 (2019); Li, Pestourie, Lin, Johnson, Capasso, "Empowering metasurfaces with inverse design" | 2507.00546 ref 82; 2602.18666 ref 6 | 2026-11-25 | |
| L-78-038 | 78Mxx | citation | Lim and Psaltis, MaxwellNet, APL Photonics 7 (2022); Chen et al., PINNs for inverse problems in nano-optics, Opt. Express 28 (2020); WaveY-Net (physics-regularized surrogate with Maxwell residual loss) | 2507.00546 refs 80-81, section 3 | 2026-11-25 | |
| L-78-039 | 78Mxx | term | "multi-fidelity", "MAPS: Multi-fidelity AI-augmented photonic simulation and inverse design infrastructure" (DATE 2025); "Bayesian optimization", "neural adjoint model" | 2507.00546 refs 87, 97-98, 2025 | 2026-11-25 | |
| L-78-040 | 78Mxx | source | Practitioner: Tidy3D (Flexcompute) changelog and FAQ, with a "How to troubleshoot a diverged FDTD simulation" page; changelog entries on divergence: passivity enforcement near high-Q poles in dispersive fits "could lead to simulation divergences"; "Divergence in the simultaneous presence of PML, absorber, and symmetry"; "Two unstable materials in material_library: Cu_JohnsonChristy1972 and Ni_JohnsonChristy1972"; "Relaxed dt stability criterion for 1D and 2D simulations" | https://docs.flexcompute.com/projects/tidy3d/en/stable/changelog.html , changelog to 2.12.2 (2026-10-27) | 2026-11-25 | |
| L-78-041 | 78Mxx | category | near-formal: (FDTD with dispersive media fitted by pole models, passivity / late-time stability guarantee). Practice: fitted dispersive models can diverge; passivity enforcement is a patch. Class (Drude-Lorentz/pole-residue models), threshold (passive) from the field | Tidy3D changelog, 2026 | 2026-11-25 | |
| L-78-042 | 78Mxx | category | near-formal: (FDTD time-step stability criterion, "dt stability criterion", on nonuniform / subpixel-averaged / PML / symmetry configurations): practitioner relaxes or finds divergence per configuration, no general criterion stated | Tidy3D changelog, 2026 | 2026-11-25 | |
| L-78-043 | 78Mxx | adopter | Flexcompute (Tidy3D) and Ansys Lumerical (FDTD/lumopt, GPU, 2026 R1 release notes) as vendors that would adopt a stability criterion or guarantee; named in search snippets only | https://optics.ansys.com/hc/en-us/articles/49743302311059-2026-R1-Release-Notes [snippet]; Tidy3D changelog | 2026-11-25 | |
| L-78-044 | 78Mxx | citation | Hagstrom, time-domain radiation boundary conditions review, J. Comput. Math. 2007; Becache, Fauqueux, Joly (PML stability and group velocities / anisotropic); Becache and Kachanovska (time-domain PML in waveguides); Appelo, Hagstrom, Kreiss (PML for hyperbolic systems); Berenger, ABC history 2015 | https://arxiv.org/pdf/2201.03733 reference list, and search results [snippet] | 2026-11-25 | |
| L-78-045 | 78Mxx | people | Jichun Li (UNLV), Kenneth Duru and Gunilla Kreiss, Thomas Hagstrom, Daniel Appelo: PML stability for hyperbolic/Maxwell systems; search "PML stability open problem" | Li 2024; Duru and Kreiss 2022 | 2026-11-25 | |
| L-78-046 | 78Mxx | named problem | near-formal: Maxwell solver in graphene and nonlocal conductivity: "how to choose the right interface conditions is challenging"; nonlocal conductivity complicates modeling equations | Li 2024, sections 3, text near graphene | 2026-11-25 | |

## 2. Coverage by child area

Row count: 46 leads in total: 78Axx 9 (L-78-025 to 033), 78Mxx 37 (all others).

| Child area | Documents read | Leads | Status |
|---|---|---|---|
| 78Axx General topics | Chao et al. 2025 (bounds), Schul et al. 2026 section 5 (quantum, nonlinear), citations 124-127 | 9 (L-78-025 to 033) | touched |
| 78Mxx Basic methods | Schul et al. 2026, Mahlau 2024, Li 2024, Duru and Kreiss 2022, Ye et al. 2025 hybrid ML review, Tidy3D changelog | 37 (all others) | covered |

Not touched anywhere in sources read: classical optical design (lens, ray tracing, aberration), polarization and coherence theory, non-imaging optics, antenna and microwave engineering (large integral-equation / fast multipole solvers, RCS), laser/nonlinear optics beyond inverse design.

## 3. Documents read

Read in own text (downloaded, pdftotext, grep and read):

1. https://arxiv.org/pdf/2602.18666 , Schul et al., photonic inverse design review (Stanford), 2026. Intro, sections 2-5, conclusion, refs 1-6, 48, 124-127.
2. https://arxiv.org/pdf/2412.12360 , Mahlau et al., FDTDX, 2024. Intro, section 2.2, benchmark, conclusion.
3. https://aimspress.com/aimspress-data/era/2024/3/PDF/era-32-03-087.pdf , Jichun Li, Maxwell in PML and complex media review, ERA 2024. Abstract, end of section 4, conclusions.
4. https://arxiv.org/pdf/2201.03733 , Duru and Kreiss, PML for hyperbolic wave propagation review, 2022. Remarks 1 and 7, summary section, selected stability passages (mostly acoustic/elastic, not Maxwell).
5. https://arxiv.org/pdf/2507.00546 , hybrid physics/ML nanophotonic inverse design review, 2025. Sections 4-5 and concluding remarks.
6. https://arxiv.org/pdf/2504.10469 , Chao, Amaolo, Molesky, Rodriguez, "Bounds as blueprints", 2025. Abstract, introduction.
7. https://docs.flexcompute.com/projects/tidy3d/en/stable/changelog.html , Tidy3D changelog and FAQ index, to 2026-10-27 (practitioner source; grep of divergence/stability entries, not read in full).

Documents found but not read:
- https://arxiv.org/pdf/2502.20610 (systolic FDTD update scheme, GPU memory bandwidth) , cited by review.
- Stanford InvDesRev.pdf (2018 inverse design review), https://web.stanford.edu/group/nqp/jv_files/papers/InvDesRev.pdf
- PMC11465988, "Large-scale photonic inverse design: computational challenges and breakthroughs" (2024).
- Ansys Lumerical release notes 2024 R1 to 2026 R1 (snippet only).
- Hagstrom 2007 JCM review (https://doc.global-sci.org/uploads/Issue/JCM/v25n3/253-305_short.pdf), Berenger 2015 history, arXiv:1907.08901 (time-domain PML convergence for 3D scattering).
- Gertler et al. 2025 (Sci. Adv.), Angeris et al. 2019, Hammond et al. 2022.
- Failed attempt: a guessed arXiv id for Gertler et al. returned an unrelated robotics paper and was discarded.

## 4. Not reached

With more budget: read the 2024 large-scale inverse design review (PMC11465988) and Gertler et al. for the "sparse QCQP" scaling claims (size at which bounds are computable); mine arXiv:1907.08901 and Hagstrom 2007 for open PML questions in electromagnetics specifically; read Meep and Lumerical documentation for solver convergence statements; search antenna and microwave CEM (fast multipole, integral-equation preconditioning, RCS benchmarks), classical optical design (ray-tracing/lens optimization), and optical coherence / polarization theory, which are 78A topics not reached; look for a standards or foundry roadmap (PDK/DRC for inverse-designed devices).

## 5. Yield signal

Moderate. The most checkable candidates are (a) stability of time-domain PML with spatially varying damping, and in dispersive/metamaterial/time-varying media, stated as open in Li 2024 (a precise mathematical statement; a proof would let practitioners trust PML in the codes they already run, which fits boundary ruling B1 only weakly since PML is already in use, so T1 needs care); (b) passivity/late-time stability guarantees for fitted dispersive models and time-step criteria in FDTD, which a vendor changelog shows to be recurring failures (near-formal); (c) tightness of QCQP dual bounds for photonic design, with explicit gap-to-bound figures (factor of two in Chao et al.), which changes whether designers stop searching; (d) exact memory-optimal gradient through PML/lossy media for FDTD adjoint; (e) manufacturability guarantees for inverse-designed devices (a constructive "always-feasible" parameterization exists). That is five distinct (object, property) categories; the strongest are (c) and (a)/(b). The reviews mostly say the obstacle is solver cost and data, not missing proofs, so many items would fail test 3 of the checker. Confidence is moderate-low: only inverse design and PML were covered; antenna/RF computation, classical optics and 78A theory were not reached.

## 6. Run stats

Start 15:47:09, end 15:49 (second `date` call at 15:48:42 before writing; the clock moved little because tool calls were fast). Web searches: 3. Downloads: 8 (one discarded as the wrong paper). Summarising fetches: 0. Failed or refused requests: 0. Documents read in own text: 7 (the Tidy3D changelog partly). Search snippets used for: Ansys release notes (L-78-043), reference names in L-78-044.
