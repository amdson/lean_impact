# Leads: ACM-information-theory (Coding theory)

Retrieved 2026-11-25. Scope child area: Coding theory, split into three rows: CT-channel (LDPC, polar, short blocks, decoders), CT-storage (erasure, regenerating, locally repairable codes), CT-quantum (quantum LDPC).

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-IT-001 | CT-storage | source | Monograph "Erasure Coding for Distributed Storage" (Balaji, Krishnan, Vajha, Narayanan, Sasidharan, Kumar) lists 21+ numbered Open Problems across MSR, regenerating, LRC, availability, sequential-recovery and maximally recoverable codes; mine whole list | https://ece.iisc.ac.in/~pvkece/pdfs/CDS_as_Published_FnT.pdf, FnT monograph (year not verified), Open Problem boxes throughout | 2026-11-25 | |
| L-IT-002 | CT-storage | named problem | near-formal: "Determine the smallest possible field size q of an MBR code for given {(n, k, d), (α, β)}" (Open Problem 1) | CDS monograph above, ch. 4; also arXiv 1806.04437 Open Problems 1 (2018, status needs checking) | 2026-11-25 | |
| L-IT-003 | CT-storage | named problem | "Derive a tight lower bound on the sub-packetization level of MSR codes and provide matching constructions"; "Determine the minimum possible sub-packetization level of a general (n, k, d) MSR code" (OP 8); "optimal-access MSR code with least sub-packetization for d = n-1, n = 1 mod r" (OP 2, 6) | arXiv 1806.04437 (Balaji et al., 2018) Open Problems 2, 3; CDS monograph OP 2-4, 6-8, 20 (status needs checking, source over three years old for 1806) | 2026-11-25 | |
| L-IT-004 | CT-storage | named problem | "Characterize the storage-repair-bandwidth tradeoff of an (n, k, d) regenerating code under exact repair" (best inner bound: Cascade and Moulin codes) | CDS monograph Open Problem 5; arXiv 1806.04437 Open Problems 4 (2018; status needs checking) | 2026-11-25 | |
| L-IT-005 | CT-storage | named problem | "Characterize the tradeoff between repair bandwidth, sub-packetization level and field size for the general class of vector MDS codes" | CDS monograph Open Problem 9 | 2026-11-25 | |
| L-IT-006 | CT-storage | named problem | LRC problems: "Construct an optimal LRC for the case (delta = 2) with field size that is linear in the block length n" (OP 10); best minimum distance LRC when n1 <= n2 (OP 11); max min-distance of (r, delta)-locality code for a field-size constraint | CDS monograph OP 10, 11; arXiv 1806.04437 Open Problems 5 "Codes for Multiple Erasures" (2018) | 2026-11-25 | |
| L-IT-007 | CT-storage | named problem | Availability codes: "Determine the smallest possible block length n for which an (n, M >= q^k) availability code ... exists"; "Determine the maximum rate of an availability code having parameters (r, t)" | CDS monograph OP 12, 13 | 2026-11-25 | |
| L-IT-008 | CT-storage | named problem | Maximally recoverable codes: "Determine the minimum field size required to ..." (basic open problem, MRC); "Construct minimum-distance-optimal, linear field-size ... codes" | CDS monograph OP 18, OP 19 (ch. on maximally recoverable codes) | 2026-11-25 | |
| L-IT-009 | CT-storage | term | "optimal-access MSR code", "sub-packetization level", "exact repair tradeoff", "(r, delta) locality", "availability codes", "sequential recovery", "maximally recoverable codes (MRCs)", "fractional repetition codes" | CDS monograph, TOC and chapters | 2026-11-25 | |
| L-IT-010 | CT-storage | adopter | Windows Azure storage uses an [n=18, k=14] LRC with (r=7, delta=2); storage overhead 1.29 versus 1.5 for [9,6] RS with the same distance 4 | CDS monograph section 10.6 (Azure LRC) | 2026-11-25 | |
| L-IT-011 | CT-storage | adopter | Ceph uses the Clay (coupled-layer) MSR code; the Butterfly code is used in Ceph and HDFS; HDFS-EC uses [9,6] MDS and Facebook uses a [14,10] code | CDS monograph Intro, section 17, around "Butterfly code in both Ceph and HDFS" | 2026-11-25 | |
| L-IT-012 | CT-storage | scale | Scale figures for storage overhead and repair traffic in deployed systems (Azure, Facebook, HDFS) are to be taken from the cited papers [101], [103] and the section 17 implementation chapter; the monograph gives ratios (1.29 vs 1.5), not fleet totals | CDS monograph sections 10.6, 17 | 2026-11-25 | |
| L-IT-013 | CT-channel | source | Open6GHub white paper "Towards a Unified Coding Scheme for 6G" (Bezner et al., incl. Schmalen, Wehn, ten Brink): KPIs, limits of 5G codes, decoder hardware challenges; mine KPI section III-IV | https://arxiv.org/pdf/2603.23123, 2026 | 2026-11-25 | |
| L-IT-014 | CT-channel | category | near-formal: a single code family plus decoder meeting all 6G KPIs ("one-size-fits-all", "unified coding scheme"): rate adaptivity (bit-wise granularity at short lengths), error floor below BER 1e-12 for hyper-reliability, low latency, energy and chip area | arXiv 2603.23123 sections II.C, III (2026); thresholds stated by source, class (LDPC vs polar, lengths) to be chosen | 2026-11-25 | |
| L-IT-015 | CT-channel | named problem | near-formal: "Achieving competitive error rates with LDPC codes at short block lengths remains an open challenge"; error floors from trapping sets limit high-reliability use | arXiv 2603.23123 section on LDPC challenges (2026) | 2026-11-25 | |
| L-IT-016 | CT-channel | named problem | "Whether it is beneficial to fine-tune the code design for better ensemble performance or simply to use a scheduling ensemble is still an open question" (LDPC decoding ensembles) | arXiv 2603.23123 (2026), LDPC section | 2026-11-25 | |
| L-IT-017 | CT-channel | named problem | near-formal: "how can we improve the performance of [polar] low complexity sub-optimal decoders at moderate codeword lengths in order for them to rival the performance of LDPC and turbo codes in practice? Can the performance of belief propagation be improved in this context" | https://arxiv.org/pdf/1504.03916 "Challenges and some new directions in channel coding", 2015, closing section (status needs checking; polar now in 5G control channel) | 2026-11-25 | |
| L-IT-018 | CT-channel | named problem | "How do we design LDPC codes over rings of integers to optimize the performance of the ADBP decoder?"; reduced-complexity inverse transform for frequency-domain non-binary LDPC decoding | arXiv 1504.03916 closing list of open problems (2015; status needs checking) | 2026-11-25 | |
| L-IT-019 | CT-channel | named problem | "the optimal bit flipping strategy is still an open problem due to the lack of a rigorous mathematical characterization" (SC-flip and dynamic SC-flip polar decoding) | https://arxiv.org/pdf/2406.19664 (deep learning for channel coding survey, 2024), polar decoding section | 2026-11-25 | |
| L-IT-020 | CT-channel | category | near-formal: deep-learning decoders flexible across code lengths and rates without retraining ("Flexibility to Support Diverse Applications"); model-free decoders beat classical ones only at short lengths | arXiv 2406.19664 section V.C (2024) | 2026-11-25 | |
| L-IT-021 | CT-channel | category | near-formal: optimal CRC polynomials for CRC-polar codes at short length, found by brute-force search over minimum weight distribution (N=128, R=1/3,1/2,2/3, m=20,24,16); PAC codes approach the normal approximation but sequential decoding is very costly near capacity | https://arxiv.org/pdf/2303.14614 (Golden decade of polar codes, China Communications, 2023), sections VI, 6.1 | 2026-11-25 | |
| L-IT-022 | CT-channel | term | "finite blocklength capacity", "normal approximation (NA)", "CA-SCL", "SC-LDPC", "PBRL (protograph-based raptor-like)", "trapping sets", "polarization-adjusted convolutional (PAC) codes", "ordered statistics decoding" | arXiv 2303.14614, 2603.23123, 1610.00873 | 2026-11-25 | |
| L-IT-023 | CT-channel | adopter | 3GPP 5G uses LDPC (two base matrices, raptor-like quasi-cyclic, punctured state variables) on the data channel and polar codes on the control channel; 6G candidates are SC-LDPC with pipelined sliding-window decoders and unified codes | arXiv 2603.23123 section III (2026) | 2026-11-25 | |
| L-IT-024 | CT-channel | adopter | CCSDS (space data standards): short-block LDPC for telecommand sync and channel coding (Orange Book 231.1-O-1, 2015); non-binary codes for the next-generation uplink | arXiv 1610.00873 reference list, refs [68], [69] (2016) | 2026-11-25 | |
| L-IT-025 | CT-channel | scale | Decoder cost scale: SC-LDPC ASIC above 100 Gbps; list-size increase for 6G control channels nearly doubles decoder area and power (search snippet only, paper not read) | arXiv 2601.15404 and EPFL thesis, search snippet [snippet] | 2026-11-25 | |
| L-IT-026 | CT-channel | citation | Sason and Shamai, "Performance analysis of linear codes under maximum-likelihood decoding: a tutorial", Found. Trends Commun. Inf. Theory 2006: bounds for finite-length ML analysis | arXiv 1610.00873 ref [61]; also Spectre short packet toolbox [62] | 2026-11-25 | |
| L-IT-027 | CT-channel | citation | Arikan 2019, polarization-adjusted convolutional (PAC) codes with Reed-Muller design rule | arXiv 2303.14614 section 6.1, ref [79] | 2026-11-25 | |
| L-IT-028 | CT-channel | citation | Fossorier and Lin 1995, "Soft-decision decoding of linear block codes based on ordered statistics" (OSD, near-ML for short codes) | arXiv 1610.00873 ref [45] | 2026-11-25 | |
| L-IT-029 | CT-channel | source | Survey 2502.11053 "Demystifying 5G Polar and LDPC Codes" (2025): downloaded, only keyword-scanned; mine for hardware throughput and flexibility open issues | https://arxiv.org/html/2502.11053v2, 2025 | 2026-11-25 | |
| L-IT-030 | CT-quantum | named problem | "it is still a major open problem whether quantum LDPC codes exist which rival the parameters of their classical counterparts" (classical random LDPC: constant rate and linear distance) | https://arxiv.org/pdf/2103.06309 "Quantum LDPC Codes" (Breuckmann, Eberhardt), 2021, introduction (status needs checking, source over three years old) | 2026-11-25 | |
| L-IT-031 | CT-quantum | named problem | "What is the asymptotic distance-scaling of Haah's cubic code?" (known bounds Omega(n^(1/3)) <= d <= O(n^(2/3))) | arXiv 2103.06309 section III (2021; status needs checking) | 2026-11-25 | |
| L-IT-032 | CT-quantum | named problem | Further open problems: balanced product of expander codes from Cayley graphs as good LDPC codes; minimum distance of quantum XYZ product codes; "Does the iterated product of random codes provide a code family of good codes with stabilizer check weight scaling arbitrary low?"; "Can the codes of Bacon et al. be efficiently decoded?"; extension of Bravyi-Poulin-Terhal bounds to non-Euclidean lattices | arXiv 2103.06309 Open problem boxes, sections III-V (2021; 15 matches of "Open problem" in text) | 2026-11-25 | |
| L-IT-033 | CT-quantum | category | near-formal: decoders for quantum LDPC codes (belief propagation variants fail on degenerate codes), hardware-aware finite-length codes (connectivity, native gates) | arXiv 2103.06309 section VI (2021); Simons Institute 2024 talks seen only as search snippets [snippet] | 2026-11-25 | |
| L-IT-034 | CT-quantum | citation | Freedman-Meyer-Luo, Breuckmann-Eberhardt (balanced product), Bravyi-Poulin-Terhal bounds: the constructions that hold best known parameters in the survey table | arXiv 2103.06309 parameter table and refs | 2026-11-25 | |
| L-IT-035 | CT-storage | people | Vijay Kumar (IISc) and coauthors; Dimakis et al. network-codes survey arXiv 1004.4438 (2010) names exact-repair MSR for d=n-1 at high rates as open [snippet] | CDS monograph authors; search snippet for 1004.4438 [snippet] | 2026-11-25 | |

## 2. Coverage by child area

Recount from table: CT-storage = 001-012 (12) + 035 = 13; CT-channel = 013-029 = 17; CT-quantum = 030-034 = 5. Total 35.

| child area | documents read bearing on it | leads | status |
|---|---|---|---|
| CT-channel (LDPC, polar, short blocks, decoders, DL decoding) | 2603.23123, 1504.03916, 2303.14614, 2406.19664, 1610.00873 (little), 2502.11053 (keyword scan only) | 17 | covered |
| CT-storage (regenerating, LRC, availability, MRC) | CDS monograph, 1806.04437 | 13 | covered |
| CT-quantum (quantum LDPC) | 2103.06309 | 5 | touched |

Not touched at all: classical algebraic coding (list decoding radius, Reed-Muller capacity, explicit codes meeting GV bound, sphere packing), DNA storage codes, network/source coding, covered only if "coding theory" includes them. Count: coding-theory child areas covered 2, touched 1, not reached 0 as split; algebraic list decoding not reached (see section 4).

## 3. Documents read

Own text (downloaded, pdftotext, grep plus reading of the named sections):
1. https://arxiv.org/pdf/2603.23123, "Towards a Unified Coding Scheme for 6G" (Open6GHub white paper), 2026: abstract, sections I-III, LDPC challenges.
2. https://arxiv.org/pdf/1504.03916, "Challenges and some new directions in channel coding", 2015: polar section and closing open-problem list.
3. https://arxiv.org/pdf/2303.14614, "A Golden Decade of Polar Codes", 2023: section VI and 6.1.
4. https://arxiv.org/pdf/2406.19664, deep learning for channel coding survey, 2024: polar flip decoding passage, section V.C future directions.
5. https://arxiv.org/pdf/2103.06309, "Quantum LDPC Codes", 2021: introduction and Open problem boxes.
6. https://ece.iisc.ac.in/~pvkece/pdfs/CDS_as_Published_FnT.pdf, FnT monograph on erasure coding for distributed storage: all Open Problem boxes, section 10.6.
7. https://arxiv.org/pdf/1806.04437, "Erasure Coding for Distributed Storage: An Overview", 2018: Open Problems 1-5.
8. https://arxiv.org/pdf/1610.00873, "Code design for short blocks: a survey", 2016: reference list only, body not read (weak).

Downloaded, only keyword-scanned: https://arxiv.org/html/2502.11053v2 (2025).

Documents found but not read: arXiv 1004.4438 (Dimakis et al., network codes survey, 2010), arXiv 2601.15404 (partially polarized polar codes, 2026), arXiv 2405.07547 (6G channel coding survey), arXiv 2005.07016 (decoding across quantum LDPC landscape), Simons Institute 2024 slides on quantum LDPC decoders, arXiv 1909.09200 (polar codes survey), arXiv 2510.14090, ePrint 2026/680 (list decoding; likely out of scope as proof systems), darintuga.github.io coding-theory lecture notes (open problems on list decoding to 1/2 - eps).

## 4. Not reached

Classical algebraic coding open problems (explicit binary codes list-decodable to 1/2 - eps, Reed-Muller capacity, GV bound); the quantum decoder survey (2005.07016) and Simons slides; a vendor or standards-body source (3GPP, Qualcomm, Ericsson, CCSDS) on decoder cost and throughput; storage-system papers behind the Azure LRC and Clay-in-Ceph numbers for scale; DNA storage and other coding variants. No genuine vendor or operator document was retrieved: searches returned only academic papers and thesis pages. With more budget I would read the Simons talk, 2005.07016, and the Azure LRC paper cited as [103] in the monograph.

## 5. Yield signal

Strongest area is codes for storage: the monograph states about 21 numbered, formal open problems (field size, sub-packetization, exact-repair tradeoff, LRC and MRC existence and minimum distance) about codes that Azure, Ceph, HDFS and Facebook have deployed or could adopt, and whose resolution gives a code with given parameters (a verified object). Candidate (object, property) categories seen: MSR codes with low sub-packetization (strong), exact-repair tradeoff region (strong as a limit, weaker on adoption), LRC with small field size (strong), MRC field size (moderate), unified 6G code and decoder meeting KPIs (near-formal, weakened because KPIs are system-level and entangled with hardware), short-block LDPC and polar decoding gaps (mostly empirical, weak on checker test), quantum LDPC with classical parameters (the open problem is stated, but deployment path is weak and 2021 status needs checking), flip-decoding optimality (open, no formal statement). About seven categories. Caveat: the 6G paper and the polar and DL surveys say the obstacles are empirical performance and hardware tradeoffs, not missing guarantees. Confidence is moderate: storage and wireless covered by own text, classical algebraic coding and vendor sources not reached; one-third of the monograph's problems were read only as statements.

## 6. Run stats

Start 15:52:33. End 15:54:30. Web searches 4. Downloads 8 (seven arXiv PDFs plus the IISc monograph; 2502.11053 was one of the seven). Summarising fetches 0. Failed or refused requests 0. Documents read in own text 8 (one weakly).
