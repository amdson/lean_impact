# Leads: ARX-eess (eess.AS, eess.IV, eess.SP, eess.SY)

Retrieved 2026-11-25. Downloads kept in my own temp folder. Source dates are given per row; none is more than three years old except where marked "status needs checking".

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-EE-001 | eess.SY | source | Survey of neural Lyapunov, barrier and contraction certificates; has a "Limitations and Future Work" section (Sec VII) | https://arxiv.org/pdf/2202.11762, Dawson, Gao, Fan, 2022/23 (T-RO), Sec VII; own text. Over 3 years old at first posting: status needs checking | 2026-11-25 | |
| L-EE-002 | eess.SY | named problem | near-formal: "the amount of data required to successfully train a neural certificate is based largely on intuition"; no theory predicting data needed or generalization error of a learned certificate for general nonlinear systems or jointly learned controller | 2202.11762 Sec VII.A.1, 2022; own text; status needs checking | 2026-11-25 | |
| L-EE-003 | eess.SY | citation | Boffi, Tu, Matni, Slotine, Sindhwani, certificate learning is asymptotically consistent, but only for systems known a priori to be stable (ref [44]); best known result on data requirements | 2202.11762 Sec VII.A.1 and reference list; own text | 2026-11-25 | |
| L-EE-004 | eess.SY | named problem | near-formal: certificates for heterogeneous multi-agent systems via "compositional verification methods"; existing work needs identical agents. Also contraction-metric scalability ("avoid computing the eigenvalues of large matrices at training time") | 2202.11762 Sec VII.A.2-3, 2022; own text; status needs checking | 2026-11-25 | |
| L-EE-005 | eess.SY | citation | Giesl and Hafstein, "Review on computational methods for Lyapunov functions", DCDS-B 2015, ref [1] cited as the prior review | 2202.11762 reference list; own text. Not retrieved | 2026-11-25 | |
| L-EE-006 | eess.SY | source | 2025 review of Lyapunov and barrier functions in safe RL; has per-class open problems (Sec 4.1, 5.1, 6.2) and Future Work (7.8) | https://arxiv.org/pdf/2508.09128, 2025; own text | 2026-11-25 | |
| L-EE-007 | eess.SY | named problem | near-formal: "Establishing conditions under which learned certificates remain valid under approximation error and distribution shift is still an open problem" | 2508.09128 Sec 6.2, 2025; own text | 2026-11-25 | |
| L-EE-008 | eess.SY | named problem | near-formal: "Feasibility and complexity of joint CLF-CBF constraints": enforcing Lyapunov decrease and barrier invariance can make the QP infeasible; asks for "feasibility certificates" | 2508.09128 Sec 6.2, 2025; own text | 2026-11-25 | |
| L-EE-009 | eess.SY | named problem | "Scalable verification and synthesis of neural certificates" (named as the dominant scalability barrier in the abstract); also "Lyapunov function selection in deep RL", partial observability (belief-space certificates), multi-agent compositional certificates | 2508.09128 abstract, Sec 6.2, 7.8, 2025; own text | 2026-11-25 | |
| L-EE-010 | eess.SY | term | "execution time certificate" / "execution-time-certified" QP algorithm; "worst-case execution time", "computational complexity certification" for embedded MPC | https://arxiv.org/pdf/2403.18235, Wu, Zhou, Braatz, 2024, Sec I; own text | 2026-11-25 | |
| L-EE-011 | eess.SY | category | (embedded MPC QP solvers, a priori worst-case iteration/execution-time bound that is not data-dependent or conservative). Source says worst case, not average, sets the sampling time; prior certificates assume fixed floating-point operations per unit time | 2403.18235 Sec I, Related work, 2024; own text | 2026-11-25 | |
| L-EE-012 | eess.SY | adopter | Embedded real-time MPC users on microcontrollers: failing to return in time makes the loop open; source cites MPC in industry (humanoid robot Atlas) | 2403.18235 Sec I, 2024; own text | 2026-11-25 | |
| L-EE-013 | eess.SY | citation | Richter, Jones, Morari, "Computational Complexity Certification for Real-Time MPC With Input Constraints Based on the Fast Gradient Method", IEEE TAC 57, 2012; arXiv 1302.4355 (inexact gradient augmented Lagrangian, MPC); arXiv 2204.02171 (worst-case QP iterations in branch-and-bound MIQP) | search-result snippets only [snippet]; also the reference list of 2403.18235 ([1],[3]-[13]) to be mined | 2026-11-25 | |
| L-EE-014 | eess.SP | source | Tutorial "Compressed sensing for wireless communications" with a closing future-directions list | https://arxiv.org/pdf/1511.08746, Choi, Shim, Ding, Rao, Kim, 2016, Sec V end; own text. Over 3 years old: status needs checking | 2026-11-25 | |
| L-EE-015 | eess.SP | named problem | near-formal: "no well-known guideline or design principle for the deterministic sensing matrix" (CS theory assumes Gaussian or random matrices; wireless needs deterministic ones) | 1511.08746 future directions, 2016; own text; status needs checking | 2026-11-25 | |
| L-EE-016 | eess.SP | named problem | "analytic tools to date (e.g., RIP or mutual coherence) are too stringent for wireless communication purpose"; wants a flexible tool bridging theory and practice for statistical metrics (BER, BLER) | 1511.08746 future directions, 2016; own text; status needs checking | 2026-11-25 | |
| L-EE-017 | eess.SP | named problem | near-formal: sparse recovery algorithms whose complexity "scales linearly with the problem size" and are implementation-friendly (design time and compute grow with system dimension); also sparse system matrix (massive multiple access), matrix completion | 1511.08746 future directions, 2016; own text; status needs checking | 2026-11-25 | |
| L-EE-018 | eess.SP | source | Survey of 3GPP Release 19 AI/ML for the air interface; three open problems: dataset construction under TR 38.843 guidelines, cross-scenario and cross-simulator generalization, baseline selection under joint performance-cost KPIs | https://arxiv.org/pdf/2603.14317, Gao et al., March 2026, abstract and Sec on challenges; own text | 2026-11-25 | |
| L-EE-019 | eess.SP | adopter | 3GPP RAN1/RAN4/SA5, UE and gNB vendors: Rel-19 AI/ML air interface (CSI feedback, beam management, positioning); Rel-20 two-sided CSI compression (UE encoder, gNB decoder), with conformance and performance evaluation continuing | https://arxiv.org/pdf/2507.18538 (2025/26, Intro, Fig on 3GPP groups) and 2603.14317 Sec on Rel-19; own text | 2026-11-25 | |
| L-EE-020 | eess.SP | named problem | near-formal: lifecycle management of AI/ML models for the air interface: "resource-efficient monitoring, environment drift detection", fallback to non-AI operation, inter-vendor interoperability of two-sided models. Specification of a monitoring/applicability test is a candidate; sources frame the gap as procedure and data, so check for a checkable guarantee | 2507.18538 abstract and Sec III onward, 2025; own text (skimmed) | 2026-11-25 | |
| L-EE-021 | eess.SP | scale | Where to find a figure for the value proxy: 3GPP TR 38.843 (study report) and Rel-19/20 work item NR_AIML_air; named as the origin of the KPIs (throughput, generalization, complexity, overhead) | 2603.14317 Sec II, 2026; own text. TR itself not retrieved | 2026-11-25 | |
| L-EE-022 | eess.IV | source | Survey of learned video compression; reviews error propagation, fixed-point and deterministic computation, real-time decoding, MPEG/JVET, AVS and MPAI-EEV standards work | https://arxiv.org/pdf/2504.21445, Jia et al., April 2025; own text (grep and sections read, not whole) | 2026-11-25 | |
| L-EE-023 | eess.IV | adopter | AVS (end-to-end video coding Exploration Model for low latency and low complexity), MPAI-EEV, MPEG and JVET; phone hardware vendors for real-time 1080P decoding with 8-bit fixed-point quantization | 2504.21445 Sec 1, 4, 5, 2025; own text | 2026-11-25 | |
| L-EE-024 | eess.IV | named problem | near-formal: "reproducibility" of learned codecs across platforms: a one-bit mismatch in entropy-model parameters (e.g., hyper-synthesis variances) can crash arithmetic decoding; decoding vs reconstruction reproducibility; mismatch bounded by e gives safeguarding bitstream (about 1% overhead). Class = hyperprior-based codecs, threshold = bound e, measure = bit overhead | https://arxiv.org/pdf/2410.09872, Pang et al. (InterDigital), Oct 2024, Sec I-II; own text | 2026-11-25 | |
| L-EE-025 | eess.IV | citation | Balle et al., integer-arithmetic network for a latent-variable model (ref [4] of 2410.09872) as the prior attempt at reproducible learned compression; also arXiv 2312.11209 (quantized decoder, JPEG AI VM) and arXiv 2212.01330 (device interoperability via quantization) | 2410.09872 Sec I own text; the two arXiv ids from a search snippet [snippet] | 2026-11-25 | |
| L-EE-026 | eess.IV | adopter | JPEG AI (ISO/IEC 6048-1 / ITU-T T.JPEG-AI): codec whose cross-device decoding is at stake; no source retrieved says whether the standard mandates bit-exact decoding | search snippet on arXiv 2510.13867 [snippet] | 2026-11-25 | |
| L-EE-027 | eess.IV | term | "reproducibility" and "interoperability" of learning-based compression; "critical module" and "critical variable" (those that steer entropy coding) | 2410.09872 Sec II.A, 2024; own text | 2026-11-25 | |
| L-EE-028 | eess.AS | source | Survey of transformer ASR by "lingualism" (mono, bi, multi, cross-lingual); Sec 8 "Open Challenges and Future Research Directions" | https://arxiv.org/pdf/2408.14991, 2024, Sec 8; own text | 2026-11-25 | |
| L-EE-029 | eess.AS | named problem | "Computational challenge, efficiency and its optimization strategy" of transformer/LLM ASR; and "a benchmark for dataset volume required for efficient model training" for low-resource languages. Both are empirical, not statement-shaped | 2408.14991 Sec 8, 2024; own text | 2026-11-25 | |
| L-EE-030 | eess.AS | category | Candidate only, from the search snippet: differentiable DSP for music and speech synthesis (arXiv 2308.15422) and audio super-resolution surveys (2605.16681). Not read | search-result snippet [snippet] | 2026-11-25 | |

## 2. Coverage by child area

Row count: 30 leads. By kind: source 7, named problem 12, citation 4, adopter 4, term 2, category 3 (L-EE-011, 030, plus none other; see below), scale 1. Recount: source (001, 006, 014, 018, 022, 028) = 6; named problem (002, 004, 007, 008, 009, 015, 016, 017, 020, 024, 029) = 11; citation (003, 005, 013, 025) = 4; adopter (012, 019, 023, 026) = 4; term (010, 027) = 2; category (011, 030) = 2; scale (021) = 1. Total 30. Use this recount, not the first sentence.

| Child area | Documents read | Leads | Status |
|---|---|---|---|
| eess.SY | 2202.11762, 2508.09128, 2403.18235 | 13 (001-013) | covered for learned certificates and embedded MPC; touched for the rest of control (power systems, hybrid and stochastic systems not read) |
| eess.SP | 1511.08746, 2603.14317, 2507.18538 | 8 (014-021) | touched: wireless only; radar, sampling, array and biomedical signal processing not reached |
| eess.IV | 2504.21445, 2410.09872 | 6 (022-027) | touched: learned compression only; medical imaging reconstruction, restoration not reached |
| eess.AS | 2408.14991 | 3 (028-030) | touched: one ASR survey, no practitioner source |

Note: 013 and 030 are snippet-only; 005 and 025 partly so.

## 3. Documents read

All in own text (pdftotext), 2026-11-25.

1. https://arxiv.org/pdf/2202.11762, Safe Control with Learned Certificates, 2022. Sec VII, conclusion, reference list.
2. https://arxiv.org/pdf/2508.09128, Review on Safe RL using Lyapunov and Barrier Functions, 2025. Abstract, 4.1, 6.2, 7.8.
3. https://arxiv.org/pdf/2403.18235, LDL-T decomposition for execution-time-certified l1 soft-constrained MPC, 2024. Abstract, Sec I, related work.
4. https://arxiv.org/pdf/1511.08746, Compressed Sensing for Wireless Communications, 2016. Conclusion and future directions.
5. https://arxiv.org/pdf/2603.14317, AI/ML for Mobile Networks: Release 19 Status and Future Challenges, 2026. Abstract, challenge sections (skimmed by grep).
6. https://arxiv.org/pdf/2507.18538, AI/ML Life Cycle Management for Interoperable AI Native RAN, 2025. Abstract and introduction only.
7. https://arxiv.org/pdf/2504.21445, Emerging Advances in Learned Video Compression, 2025. Abstract, intro, sections on rate control, fixed-point, real-time (grep-targeted).
8. https://arxiv.org/pdf/2410.09872, Towards Reproducible Learning-based Compression, 2024. Abstract, Sec I-II.
9. https://arxiv.org/pdf/2408.14991, Speech Recognition Transformers: Topological-lingualism Perspective, 2024. Sec 8.

Practitioner sources: 3GPP-process papers (5, 6) and InterDigital's reproducibility paper (8) are the nearest. No vendor white paper, solver release note, or agency roadmap was read.

Documents found but not read: arXiv 2312.11209, 2212.01330, 2510.13867 (JPEG AI); 1302.4355, 2204.02171 (MPC certification); 2308.15422, 2605.16681, 2606.23139 (audio); 1908.01014 and 2106.09375 (compressive sensing); 2506.11466 (position paper on AI/ML air interface); Ji and Karam, Foundations and Trends 2023 monograph; rcrwireless.com Rel-19 article; MIT REALM "Certified Learning for Control" page; the EPFL fast-MPC survey.

## 4. Not reached

- eess.SY: power systems and grid control, stochastic and hybrid systems, automotive and aerospace controller certification, solver design documents (OSQP, acados release notes), Hamilton-Jacobi reachability scaling.
- eess.SP: radar, sampling and phase retrieval, estimation bounds, array processing, biomedical signals; 3GPP TR 38.843 itself.
- eess.IV: MRI and CT reconstruction, image restoration, quality metrics; JPEG AI conformance text.
- eess.AS: practitioner material (codec standards such as speech coding, ASR serving cost); enhancement and separation.
- arXiv listing API returned a 503, so no category-wide listing was used.
- With more budget: read the reference lists of 2403.18235 and 2202.11762 for the first-stating papers; fetch the JPEG AI conformance documents; read two more practitioner sources per child area.

## 5. Yield signal

Strongest candidate (object, property) categories seen: (embedded MPC QP solvers, data-independent worst-case execution-time/iteration certificate), (learned certificates for nonlinear control, validity under finite data and approximation error), (learned codecs, cross-platform bit-exact decoding with bounded mismatch), (sparse recovery for wireless, guarantees for deterministic sensing matrices and for statistical metrics), (joint CLF-CBF constraints, feasibility certificate). The MPC and codec categories have a clear adopter and a checkable property; the certificate-learning items are stated by sources as open but sit near the B2 line, so a regulator or vendor source for deployment blockage was not found. The 3GPP AI/ML items and ASR items are mostly dataset, benchmark or procedure problems (the source says validation data and baselines are missing), so they likely fail the checker test. About five distinct categories seen, two or three strong. Confidence is moderate for eess.SY, low for the other three, since each had one to three documents and no vendor or agency practitioner source.

## 6. Run stats

Start 16:03:52, end 16:08 (approx., last clock check 16:06:58 before writing). Web searches: 7. Downloads: 9 PDFs. Summarising fetches: 0. Failed or refused requests: 1 (arXiv API 503; other API queries returned empty). Documents read in own text: 9 (two only partly).
