# Leads: MSC:94Bxx (error-correcting and error-detecting codes; cryptography excluded)

Retrieved 2026-11-25. Source shorthand (all read in own text via pdftotext unless marked):
- S1 = arXiv 2602.22042, Brakensiek and Gopi et al., survey on maximal recoverability (2026), sec. 4 "Conclusion and Open Questions"
- S2 = arXiv 2310.01729, Sima, Raviv, Schwartz, Bruck, DNA-storage coding challenges (2023)
- S3 = Sabary, Kiah, Siegel, Yaakobi, "Survey for a Decade of Coding for DNA Storage" (2024), https://cmrr-star.ucsd.edu/static/pubs/Survey_for_a_Decade_of_Coding_for_DNA_Storage.pdf
- S4 = arXiv 2510.14090, "Quantum Low-Density Parity-Check Codes" (2025)
- S5 = arXiv 2303.00054, real-time decoding for fault-tolerant quantum computing (2023)
- S6 = arXiv 1909.09092, Graell i Amat, Liva, Steiner, coding for optical communications (2019)
- S7 = IEEE 802.3df slides, Lu and Zhuang (Huawei), 15 Feb 2022, https://grouper.ieee.org/groups/802/3/df/public/22_02/lu_3df_01b_220215.pdf
- S8 = arXiv 2405.07547, "Channel Coding Toward 6G: Technical Overview and Outlook" (2024)
- S9 = arXiv 2603.23123, 6G unified coding white paper (2026)
- S10 = arXiv 2511.05176v2, Chatterjee, Harsha, Kumar, "Deterministic list decoding of Reed-Solomon codes" (2025, rev. Mar 2026)

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-94B-001 | storage (MR/LRC) | named problem | near-formal: "Improved field-size Bounds for MR LRCs": for r = O(1) no super-linear-in-n lower bound on field size is known although constructions use much larger fields. Class (r=O(1)), threshold (super-linear) from source. | S1 sec. 4, 2026 | 2026-11-25 | |
| L-94B-002 | storage (MR/LRC) | named problem | "Characterization of correctable patterns in MR GCs": no efficient characterization of correctable patterns of (m,n,a,b,h) MR grid codes; simplest open case a=b=2 (reduces to MR tensor codes via Holzbauer, Puchinger, Yaakobi, Wachter-Zeh). Source calls it "the central open direction in this space". | S1 sec. 4, 2026 | 2026-11-25 | |
| L-94B-003 | storage (MR/LRC) | citation | Bernstein [Ber17] combinatorial correctability condition for tensor codes; Brakensiek, Chen, Dhar, Zhang [BCDZ25] conditional polynomial-time test; Mason [Mas81] abstract tensor matroid question; Cruickshank, Jackson, Jordan, Tanigawa [CJJT25] survey, Conjecture 5.31 | S1 sec. 4 | 2026-11-25 | |
| L-94B-004 | storage (MR) | named problem | "higher order MDS codes", field size: best bounds exp(Omega(n)) [BDG24b] vs exp(O(mn)) [BGM24]; best explicit constructions have field size doubly exponential in n (k = Theta(n)). Linked in source to list-size bounds exp(Omega(1/eps)) [AGL25] vs exp(O(1/eps^2)) [AGG+25] for linear codes eps-close to list-decoding capacity. | S1 sec. 4, 2026 | 2026-11-25 | |
| L-94B-005 | storage (MR) | named problem | MR grid codes field size: construction O(8^n) vs lower bound Omega(1.97^n) for (m,n,1,1,1); for general (m,n,a,b,h) best construction n^{O(n)} vs the same lower bound. Also Brakensiek, Dhar, Gopi [BDG25] for further open questions. | S1 sec. 4, 2026 | 2026-11-25 | |
| L-94B-006 | storage | term | "maximal recoverability", "MR grid codes", "MR tensor codes", "maximally extendable (ME) codes", "skew polynomial codes", tied to "matroid realizability" | S1, 2026 | 2026-11-25 | |
| L-94B-007 | storage | source | Monograph "Codes for Distributed Storage" (Foundations and Trends in Communications and Information Theory, vol 19 no 4, 2022; chapter on maximally recoverable codes, notes sections list open problems). Not retrieved. | search snippet, nowpublishers.com CIT-115 | 2026-11-25 | |
| L-94B-008 | storage | source | Balaji et al., "Erasure Coding for Distributed Storage: An Overview", arXiv 1806.04437 (2018): LRC and regenerating codes overview. Not read. | [snippet] search result | 2026-11-25 | |
| L-94B-009 | DNA/indel | named problem | near-formal: efficient minimal-redundancy t-deletion codes. "How to construct minimal-redundancy deletion codes which can also be decoded efficiently? How to approach or improve the existential redundancy bound?" Known: redundancy 4t log2 n + o(log n), at most 4 times optimal. | S2 sec. on deletions, 2023 (status needs checking: over 3 years old) | 2026-11-25 | |
| L-94B-010 | DNA/indel | named problem | Efficiently correcting a combination of deletions, insertions and substitutions with low redundancy ("crucial in DNA storage applications"). | S2, 2023 (status needs checking) | 2026-11-25 | |
| L-94B-011 | DNA/indel | named problem | Unordered (sliced-sequence, index-based) setting: "What is the optimal redundancy for a large number of errors? How to construct efficient codes that achieve order-wise optimal redundancy?" Index-based schemes redundancy exceeds 2t log2(ML) + o(...) bound for large t. | S2, 2023 (status needs checking) | 2026-11-25 | |
| L-94B-012 | DNA/indel | named problem | Deletion channel capacity unknown (except small deletion probability); binary deletion channel BDC_p capacity "still not known". | S2 sec. 1 and S3 sec. on channels, 2023/2024 | 2026-11-25 | |
| L-94B-013 | DNA/indel | named problem | Adversarial-deletion threshold: codes decoding (1/2 - delta_0) fraction of deletions must have |C| <= 2^{poly log n}; "determining the exact threshold is still an interesting open question". | S3, 2024 (status needs checking) | 2026-11-25 | |
| L-94B-014 | DNA/indel | named problem | Deletion ball size / intersection size L_{t,t}(x) "not known in general"; relevant to sequence reconstruction. Yasunaga bound on t-deletion code size cited. | S3, 2024 | 2026-11-25 | |
| L-94B-015 | DNA/indel | term | "sequence reconstruction problem", "coding over sets", "sliced channels", "duplication-correcting codes", "composite DNA", "synchronization strings", "Varshamov-Tenengolts codes" | S2, S3 | 2026-11-25 | |
| L-94B-016 | DNA/indel | adopter | Synthesis and sequencing technology limits oligos to about 100 nucleotides, unordered molecules in a vial, so code must be over a collection of short sequences with index overhead. Adopters: DNA-storage labs and vendors; scale figures not in the sources read. | S2 intro, 2023 | 2026-11-25 | |
| L-94B-017 | DNA/indel | source | Haeupler and Shahrasbi, "Synchronization strings and codes for insertions and deletions - a survey" (IEEE TIT 2021). Not read. | [snippet] | 2026-11-25 | |
| L-94B-018 | DNA/indel | source | Sima et al.; Sabary et al.; "Information-Theoretic Foundations of DNA Data Storage" arXiv 2211.05552 (says deletion/insertion channels much less understood than erasure/substitution). Not read. | [snippet] | 2026-11-25 | |
| L-94B-019 | quantum | named problem | near-formal: real-time decoding for fault-tolerant quantum computing: decoder throughput and latency of order 1 microsecond (superconducting transmons, QEC rounds about 1 microsecond), relaxable to few microseconds with parallelization; FPGA/ASIC decoders; neural-network hardware decoders face open challenges. Specification: decoder accuracy threshold + throughput at given code and noise model. | S5 sec. I-IV, 2023 (status needs checking) | 2026-11-25 | |
| L-94B-020 | quantum | named problem | QLDPC decoding: naive BP "terrible" on depolarizing and circuit-level noise; "the problem of designing good decoding algorithms is far from solved"; harder with decoder hardware latency and energy limits. Final "remarks and open problems" section exists (not located in text extract). | S4 sec. on decoding, 2025 | 2026-11-25 | |
| L-94B-021 | quantum | named problem | fault-tolerant logical operations on QLDPC codes ("how to operate fault-tolerantly on the error-protected logical qubits"); single-shot error correction; space-time decoding with large detector error matrix under circuit-level noise. | S4, 2025 | 2026-11-25 | |
| L-94B-022 | quantum | source | "Quantum LDPC Codes" arXiv 2103.06309 (PRX Quantum 2021): whether QLDPC codes can rival classical parameters stated as major open problem. Bailey and Gu, Simons Institute 2024 slides (space overhead vs time overhead). Not read. | [snippet] | 2026-11-25 | |
| L-94B-023 | quantum | citation | S5 refs: LILLIPUT lookup-table decoder (Das, Locharla, Jones); local pre-decoder (Smith, Brown, Bartlett); IOP Quantum Sci. Technol. roadmap doi 10.1088/2399-1984/aceba6 | S5 ref list | 2026-11-25 | |
| L-94B-024 | quantum | adopter | Quantum hardware builders (superconducting, ion trap, silicon spin e.g. CEA-LETI mentioned in S4 ref) who would swap surface code for QLDPC if decoders and logical gates are available. Scale: unquantified in sources. | S4, S5 | 2026-11-25 | |
| L-94B-025 | optical FEC | named problem | near-formal: "approach the Shannon limit with low complexity" for fibre FEC at very high throughput; three candidates (bit-marking/message-passing decoding, hybrid inner soft/outer hard, spatially coupled LDPC and staircase codes). Source: thorough complexity evaluation (throughput, power, memory access, wiring) "still required". Example benchmark: rate 5/6 (20% OH), block about 96000 bits, BER 1e-6, gap 0.7 dB to unquantized BP for QMP. | S6 sec. 5-6, 2019 (status needs checking) | 2026-11-25 | |
| L-94B-026 | optical FEC | scale | Net-coding-gain / latency objective sets: data-comm "high gain" NCG 8-9 dB at BER_in about 1e-3, latency about 120 ns @100G; "ultra low latency" <20 ns, NCG 3-5 dB; coherent NCG >= 10.8 dB at BER_in about 1e-2; 0.5 dB NCG gives span count 5 to 10 (500 km reach). Incumbents RS(544,514) KP4, RS(528,514), RS(576,514)+MLSE. | S7 slides 3-5, Feb 2022 | 2026-11-25 | |
| L-94B-027 | optical FEC | adopter | IEEE P802.3df Task Force (800GbE/1.6TbE); Huawei position: keep hard-decision RS FEC, "no solid evidence" it cannot be leveraged; slides also say soft-decision could give 2-5 dB. Operator view: Google contribution "FEC Requirements for 800GbE/1.6TbE Optics - An Operator's Perspective" (not read). | S7; [snippet] Google research page | 2026-11-25 | |
| L-94B-028 | optical FEC | source | Tzimpragos et al., "A Survey on FEC Codes for 100 G and Beyond Optical Networks", IEEE Commun. Surveys Tutorials 2016. Not read. | [snippet] | 2026-11-25 | |
| L-94B-029 | optical FEC | term | "net coding gain", "staircase codes", "product codes with iBDD-SR", "SC-LDPC", "bit-marking decoding", "soft-aided bit-marking (SABM)", "concatenated LDGM-staircase", "FEC for 100G OTN / ITU-T G.975.1 / G.709.2" | S6, S7 | 2026-11-25 | |
| L-94B-030 | optical FEC | named problem | Standards fragmentation observed: "too many options" in ITU-T G.975.1 / IEEE 400G-ZR, no successful industrial practice for interoperability across options; candidate category: which FEC choice is optimal across segmented vs end-to-end links (design-loop, not theorem). | S7 slide 3 observations (text partly cut off in extract) | 2026-11-25 | |
| L-94B-031 | channel (LDPC/polar/turbo) | named problem | Short-code design for 6G: polar codes cannot outperform other schemes at long block lengths; SC-based decoding complexity/latency; "further studies are required" on long vs short code properties; pre-transformation (CRC-polar, PAC) improvement of distance properties; construction accounting for error coefficient and sub-channel reliability. | S8 sec. "Future Directions for Polar Codes", 2024 | 2026-11-25 | |
| L-94B-032 | channel | named problem | LDPC 5G NR: lifting size larger than 384 for B5G/6G with new base matrices; 5G NR LDPC "pushed to the limit" at 16 nm and 7 nm; SC-LDPC encoding efficiency "very limited reports"; decoder throughput proportional to information block size. | S8 sec. "Future Directions", 2024 | 2026-11-25 | |
| L-94B-033 | channel | named problem | "Whether it is beneficial to fine-tune the code design for better ensemble performance or simply to use a scheduling ensemble is still an open question" (layered BP scheduling ensembles vs subcode ensembles); rate-adaptivity via puncturing/shortening vs PBRL vs distribution matcher. | S9, 2026 | 2026-11-25 | |
| L-94B-034 | channel | named problem | Single unified 6G code (polar vs LDPC) as a design target; 5G today uses QC-LDPC for data and polar (SCL) for control; error floor of 5G LDPC and serial polar decoding named as obstacles (GLDPC-PC hybrid proposed, arXiv 2404.14828, from search snippet). | S9 2026; [snippet] 2404.14828 | 2026-11-25 | |
| L-94B-035 | channel | source | S8 states "We list some open questions at the end of each section" and covers LDPC, turbo, polar/Reed-Muller, fountain, SPARC with a performance comparison at K=100..8000 and rates 1/5..8/9. Mine each section's end for open questions. | S8 sec. I, VIII, 2024 | 2026-11-25 | |
| L-94B-036 | channel | source | Sy, "Demystifying 5G polar and LDPC codes" arXiv 2502.11053; GLDPC-PC arXiv 2404.14828. Not read. | [snippet] | 2026-11-25 | |
| L-94B-037 | channel | adopter | 3GPP 5G NR / 6G study, IEEE 802.3 and ITU-T OTN bodies; chip vendors (decoder silicon). Scale unquantified in the sources read. | S8, S9, S7 | 2026-11-25 | |
| L-94B-038 | list decoding | named problem | "efficient deterministic polynomial-time algorithms for polynomial factorization over finite fields remains a fundamental open problem"; Reed-Solomon list decoding (Sudan, Guruswami-Sudan) was randomized or had time polynomial in field characteristic; S10 gives deterministic list decoding of RS from agreement sqrt((k-1)n) in time poly(n, log|F|) (closed 2025). Evidence of tractability (closed >= 2023). | S10 abstract and intro, 2025 | 2026-11-25 | |
| L-94B-039 | list decoding / bounds | named problem | Optimal list size for linear codes eps-close to list-decoding capacity: lower exp(Omega(1/eps)) [AGL25], upper exp(O(1/eps^2)) [AGG+25]. | S1 sec. 4, 2026 | 2026-11-25 | |
| L-94B-040 | list decoding | source | S10 reference list (Sudan, Guruswami-Sudan, Kaltofen, Lenstra, Shoup) and arXiv 2511.04135 "List decoding of RS and folded RS codes over Galois ring" and 2107.05699 "Reed Solomon Codes Against Adversarial Insertions and Deletions" | S10 refs; [snippet] | 2026-11-25 | |

## 2. Coverage by child area

| Child area | Documents read | Leads | Status |
|---|---|---|---|
| Channel codes (LDPC, polar, turbo, short block lengths) | S8, S9 (partial: open-question passages), S7 | 7 (031-037) | touched |
| Codes for distributed storage (regenerating, LRC, MR) | S1 (full open-questions section) | 8 (001-008) | touched (MR covered; regenerating and LRC not read) |
| Codes for memory and flash | none (grep for "flash" in S8 returned nothing relevant) | 0 | not reached |
| Optical and high-throughput FEC | S6, S7 | 6 (025-030) | covered |
| List decoding and algebraic codes (RS, RM, AG) | S10, S1 (list-size bounds) | 3 (038-040) | touched (RM and AG codes not reached) |
| Insertion/deletion and DNA-storage codes | S2, S3 | 10 (009-018) | covered |
| Quantum error-correcting codes | S4 (decoding sections, grep only for open problems), S5 | 6 (019-024) | touched |
| Bounds on code parameters | S1 (field-size bounds), S3 (deletion bounds) | 4 (004, 005, 013, 039) | touched (classical Plotkin/GV/MRRW/LP-style bounds not reached) |

## 3. Documents read (own text via curl + pdftotext)

1. S1 arXiv 2602.22042 (2026), maximal recoverability survey: abstract and sec. 4 in full.
2. S2 arXiv 2310.01729 (2023), DNA storage coding challenges: deletion, unordered, duplication sections.
3. S3 Sabary et al. (2024), DNA storage survey: grep-located passages on deletions, capacity, adversarial threshold.
4. S4 arXiv 2510.14090 (2025), QLDPC survey: introduction and decoding opening, fault-tolerance section; the closing "remarks and open problems" section was not located and not read.
5. S5 arXiv 2303.00054 (2023), real-time decoding perspective: intro, sections II-IV by grep.
6. S6 arXiv 1909.09092 (2019), optical coding: full (4 pages).
7. S7 IEEE 802.3df slides (2022): slides 1-5 (extract partly truncated on the right).
8. S8 arXiv 2405.07547 (2024), 6G channel coding overview: Future Directions sections M and P only (10,500-line text; rest unread).
9. S9 arXiv 2603.23123 (2026), 6G unified coding white paper: conclusion and scheduling-ensemble passage.
10. S10 arXiv 2511.05176 (2025/2026), deterministic RS list decoding: abstract, intro.

Documents found but not read: arXiv 1806.04437; Foundations and Trends "Codes for Distributed Storage" (2022); arXiv 2103.06309; Bailey-Gu Simons slides 2024; arXiv 2211.05552; Haeupler-Shahrasbi survey; Tzimpragos et al. 2016; Google IEEE 802.3df operator contribution; arXiv 2502.11053; arXiv 2404.14828; arXiv 2511.04135; arXiv 2107.05699. Also the arXiv listing hits on Ding-Helleseth open problems on cyclic codes (2511.01306, 2506.09651) and BCH conjectures (2609.00532), seen by title only.

## 4. Not reached

Codes for memory and flash entirely (search for a flash/NAND ECC survey and SSD controller LDPC, DRAM on-die ECC, CXL/HBM ECC practitioner material). Regenerating codes and LRC optimality (read the FnT monograph, 1806.04437). Reed-Muller and algebraic-geometry codes (RM capacity-achieving results, AG-code decoders). Classical bounds on code parameters (MRRW gap, Gilbert-Varshamov improvements, kissing-type bounds, tables such as codetables.de). QLDPC "remarks and open problems" section of S4 and the 2103.06309 perspective. Operator-side Google FEC document and 3GPP/ITU material for scale figures. Cyclic-code open-problem lists (Ding-Helleseth) look like prestige-type problems; unchecked.

## 5. Yield signal

Candidate (object, property) categories seen: about 8. Strongest: (a) maximal recoverability field size and efficient correctable-pattern test for MR grid/tensor codes (source-stated, explicit parameter gaps, concrete and checkable; deployment link to storage overhead is not quantified in the source); (b) t-deletion codes with minimal redundancy and efficient decoding, plus combined indel-substitution codes (DNA storage; source-stated, checkable, but storage scale is unquantified and the channel model for real DNA is a modelling question); (c) QLDPC and surface-code decoders meeting microsecond latency/throughput (near-formal with a threshold given in S5, strong build-or-not impact, but the validating noise model is the open choice); (d) low-complexity soft-decision FEC for 800G/1.6T optics, near-formal but source S7 says the obstacle is complexity/latency/power and standards choice, not a missing guarantee; (e) deterministic RS list decoding (closed 2025, tractability evidence). Many of the channel-coding items are design-and-simulate loops where the sources say the gap is empirical, so they likely fail the checker test. Confidence is moderate-low: three of eight child areas (flash, algebraic RM/AG, bounds) are untouched or thin, several surveys were mined only at their open-problems sections, and the strongest leads cluster in storage and indel codes.

## 6. Run stats

- Start 14:44:43, end 14:47 (clock reading at last check 14:46:08 plus writing time).
- Web searches: 5 (plus 7 arXiv API queries via curl, mostly unhelpful).
- Downloads: 11 (9 arXiv/other PDFs plus the IEEE slides and DNA survey; all succeeded).
- Summarising fetches: 0.
- Failed or refused requests: 0 (arXiv API title search was low quality, not a refusal).
- Documents read in their own text: 10 (several only partly, as listed).
- Tool calls: about 20, under the 35 budget.
