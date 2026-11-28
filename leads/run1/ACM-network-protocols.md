# Leads: ACM-network-protocols (ACM 10003033.10003039 Networks > Network protocols)

Lead-id prefix L-NP. Retrieved 2026-11-25. Downloads were made into a private temp folder and read with pdftotext/grep unless marked.

Short names for sources used in the `from` column:
- ZUCK25 = https://arxiv.org/pdf/2509.13208 (Basin, Foster, McMillan, Namjoshi, Nita-Rotaru, Smith, Zave, Zuck, "It Takes a Village: Bridging the Gaps between Current and Formal Specifications for Protocols", J. ACM, Aug 2025)
- VH25 = https://arxiv.org/pdf/2511.01124 (Max von Hippel, PhD dissertation "Verification and Attack Synthesis for Network Protocols", Nov 2025)
- RFC6077 = https://www.rfc-editor.org/rfc/rfc6077.txt (Papadimitriou et al., "Open Research Issues in Internet Congestion Control", Feb 2011)
- BBR26 = https://www.ietf.org/archive/id/draft-ietf-ccwg-bbr-05.txt (Cardwell, Swett, Beshay, "BBR Congestion Control", Internet-Draft, 2 Mar 2026)
- MIN123 = https://ekr.github.io/auto-minutes/minutes/ietf123/ccwg.txt (auto-generated minutes of the IETF 123 CCWG session, Jul 2025)
- WIFI23 = https://arxiv.org/pdf/2306.04164 (Survey on Multi-AP Coordination over emerging WLANs: Future Directions and Open Challenges, 2023)
- IVY25 = https://arxiv.org/pdf/2503.01374 (Verifying QUIC implementations using Ivy, 2025)
- NSCT25 = https://arxiv.org/pdf/2503.04810 (Rousseaux, Crochet, Aoga, Legay, "Network Simulator-centric Compositional Testing", Mar 2025)
- NFS26 = https://www.ietf.org/archive/id/draft-ietf-nfsv4-rfc8881bis-11.html (Noveck, "Draft of rfc8881bis", 23 Sep 2026)

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-NP-001 | Protocol correctness | source | ZUCK25 section 4 "The Gap" and section 5 "How to bridge the gap": a seven-item agenda for formal specification of protocols. Mine its reference list. | ZUCK25, 2025, sections 4-5 | 2026-11-25 | |
| L-NP-002 | Protocol correctness | term | "Semantic divide": formal-methods people want rigorous unambiguous specifications; IETF/3GPP want consensus, expediency and vendor flexibility | ZUCK25, 2025, section 4 | 2026-11-25 | |
| L-NP-003 | Protocol correctness | term | "Limited support for quantitative properties": "important properties of network protocols are often quantitative or even statistical in nature, and there are very few tools to handle such properties" | ZUCK25, 2025, section 4 | 2026-11-25 | |
| L-NP-004 | Protocol correctness | category | (informal IETF protocol specifications, machine-checkable formal specification extracted or translated from them). Source names LLM translation of RFC text to formal notation as a research opportunity; DARPA OPS-5G did NLP-to-executable-model for standards | ZUCK25, 2025, section 5 item 5 | 2026-11-25 | |
| L-NP-005 | Protocol correctness | named problem | near-formal: a standard formal protocol notation shared across verification tools ("models developed with different tools cannot be shared or interlinked"). Weak candidate: this is a specification-agreement problem, not a theorem | ZUCK25, 2025, section 5 item 5 | 2026-11-25 | |
| L-NP-006 | Transport protocols | named problem | near-formal: conditions on the environment under which AIMD protocols such as TCP New Reno avoid getting stuck in SlowStart / spurious timeouts ("Avoiding spurious timeouts"). Class: AIMD with given parameters; measure: environment model | ZUCK25, 2025, section 5 item 3 (cites Zuck and Wen 2025) | 2026-11-25 | |
| L-NP-007 | Transport protocols | citation | Zuck and Wen, "Avoiding spurious timeouts", Springer 2025, pp. 338-350 (Katoen Festschrift, Part III) | ZUCK25, reference [40] | 2026-11-25 | |
| L-NP-008 | Transport protocols | citation | McMillan and Zuck, "Formal specification and testing of QUIC", ACM SIGCOMM 2019, pp. 227-240; and "Compositional testing of Internet protocols", SecDev 2019. Network-centric Compositional Testing (NCT) in Ivy | ZUCK25, references [22],[23], section 3.3 | 2026-11-25 | |
| L-NP-009 | Protocol correctness | citation | Zave, "Understanding SIP through model-checking", IPTComm 2008, pp. 256-279 (Promela model of SIP; found race conditions, inconsistencies in extensions) | ZUCK25, reference [36], section 3.5 | 2026-11-25 | |
| L-NP-010 | Protocol correctness | citation | Zave, "Using lightweight modeling to understand Chord", ACM SIGCOMM CCR 42(2), 2012; and "Reasoning about identifier spaces: How to make Chord correct", IEEE TSE 43(12), 2017. Published "provably correct" protocol shown incorrect; corrected version proved | ZUCK25, references [37],[38], section 3.4 | 2026-11-25 | |
| L-NP-011 | Application layer protocols | named problem | SIP consistency: "SIP experts worry that SIP's many extensions have introduced inconsistencies" (142 documents, tens of thousands of pages as of 2009); race conditions "not well documented, and their handling is incompletely standardized". Status needs checking (sources 2008-2017) | ZUCK25, 2025, section 3.5 | 2026-11-25 | |
| L-NP-012 | Network layer protocols | term | Network data-plane verification tools: Veriflow, Header Space Analysis, NetKAT, Atomic Predicates; properties "connectivity, loop freedom, way-pointing"; control-plane reasoning "BGP and OSPF" | ZUCK25, 2025, section 3.6 | 2026-11-25 | |
| L-NP-013 | Network layer protocols | citation | Pirelli, Valentukonyte, Argyraki, Candea, "Automated verification of network function binaries", USENIX NSDI 2022, pp. 585-600 (network functions: load balancers, firewalls, caches) | ZUCK25, reference [26] | 2026-11-25 | |
| L-NP-014 | Network protocol design | people | Zuck, McMillan, Zave, Namjoshi, Nita-Rotaru, Foster, Basin, Smith: authors of the 2025 gap paper; paper proposes a Dagstuhl seminar / summer school on formal methods for network protocols. Search by name with "open problem" | ZUCK25, 2025, sections 5 item 7 | 2026-11-25 | |
| L-NP-015 | Transport protocols | named problem | near-formal: "Characterizing the minimal, sufficient conditions for avoiding timeouts during a c/r steady-state" (RTO per RFC 6298 can fire infinitely often even when RTT is bounded) | VH25, 2025, chapter 2, p. 23 ("left for future work") | 2026-11-25 | |
| L-NP-016 | Transport protocols | term | "Karn's Algorithm" RTT sampling and "RTO" computation (RFC 6298); dissertation proves Karn's algorithm measures a real and pessimistic RTT, and that RTO internal variables are bounded when RTT is bounded yet infinitely many timeouts can occur | VH25, 2025, abstract, chapter 2 | 2026-11-25 | |
| L-NP-017 | Transport protocols | named problem | near-formal: efficiency of Go-Back-N (basis of TCP sliding window) under loss from a token bucket filter; proved perfect efficiency under ideal conditions and a lower bound when sender over-transmits, with no reordering. Open: add real time-line to get concrete throughput bounds; reordering; connect finite-state handshake models to infinite-state models | VH25, 2025, chapters 3 and 6 | 2026-11-25 | |
| L-NP-018 | Transport protocols | citation | Arun, Arashloo, Saeed, Alizadeh, Balakrishnan, "Toward formally verifying congestion control behavior", SIGCOMM 2021 (unified formal framework; reported unable to handle unbounded delay) | VH25, reference [73], p. 58 | 2026-11-25 | |
| L-NP-019 | Transport protocols | citation | Arun, Alizadeh, Balakrishnan, "Starvation in end-to-end congestion control", SIGCOMM 2022, pp. 177-192 (defines and proves possibility of starvation in certain algorithms) | VH25, reference [92], p. 58 | 2026-11-25 | |
| L-NP-020 | Transport protocols | citation | Agarwal, Arun, Ray, Martins, Seshan, "Towards provably performant congestion control", NSDI 2024 (automatic synthesis of congestion control to meet formally specified performance guarantees) | VH25, reference [144], p. 58 | 2026-11-25 | |
| L-NP-021 | Transport protocols | citation | Zarchy, Mittal, Schapira, Shenker, "An axiomatic approach to congestion control", HotNets 2017 (axioms for congestion control; some axioms shown incompatible) | VH25, reference [166], p. 58 | 2026-11-25 | |
| L-NP-022 | Transport protocols | citation | Zhang, Sharma, Kapritsos, "Performal: Formal verification of latency properties for distributed systems", PLDI 2023 (symbolic latency; suggested route to real-time bounds) | VH25, reference [167], p. 58-59 | 2026-11-25 | |
| L-NP-023 | Transport protocols | category | (TCP, DCCP, SCTP handshake finite-state models, LTL correctness properties). Modelled in Promela and checked with SPIN; ambiguities in the SCTP RFC text led to two proposed errata, one accepted | VH25, 2025, chapter 4, chapter 6 | 2026-11-25 | |
| L-NP-024 | Cross-layer protocols | named problem | near-formal: "Global Challenges" of Internet congestion control: Heterogeneity ("whether it is possible to define one congestion control mechanism that operates reasonably well in a whole range of scenarios that exist in the Internet"). Source is from 2011, status needs checking | RFC6077, 2011, section 2.1 | 2026-11-25 | |
| L-NP-025 | Transport protocols | source | RFC 6077 "Detailed Challenges" (section 3), 2011, ICCRG: multi-domain congestion control, flow startup, packet size, misbehaving senders/receivers, multipath. Mine for problems and for its reference list. Status of each needs checking (15 years old) | RFC6077, 2011, sections 2-3 | 2026-11-25 | |
| L-NP-026 | Transport protocols | term | "the interaction between multiple congestion control techniques is not yet well understood"; new high-speed algorithms "may be less robust or starve legacy flows" | RFC6077, 2011, section 2.1 | 2026-11-25 | |
| L-NP-027 | Transport protocols | named problem | near-formal: fairness and convergence of BBR versus CUBIC (RTT unfairness, unfairness to CUBIC at 1xBDP buffer, slow convergence, self-inflicted queuing of about one RTTmin). Class: BBRv3 vs CUBIC; measure: Jain index / share of capacity, as used in sources. Evidence is measurement, not theorem | MIN123, 2025, summary of BBRv3 performance session [auto-generated minutes, summary] | 2026-11-25 | |
| L-NP-028 | Transport protocols | named problem | BBR draft's own list of "known aspects" for experiments: no specified response to ECN; ProbeRTT interval trades up to roughly 2% of bandwidth; delivery-rate sampling "has an ability to over-estimate delivery rate" so BBR "can send too quickly"; BBR "does not deal well with persistently application limited traffic" | BBR26, 2026, section 3.8 | 2026-11-25 | |
| L-NP-029 | Transport protocols | named problem | BBR open issues at IETF 123: behaviour when coming out of idle, application-limited pacing text, probe RTT interval (5/10 second), offload budget for QUIC | MIN123, 2025, summary [auto-generated minutes, summary] | 2026-11-25 | |
| L-NP-030 | Transport protocols | adopter | Google and Meta (draft authors) deploy BBR; IETF CCWG is the standards venue; BBR draft is Intended status Experimental | BBR26, 2026, header and section 3.8 | 2026-11-25 | |
| L-NP-031 | Transport protocols | adopter | IETF CCWG (congestion control working group): would change the BBR draft text and its experimental status on the basis of data; asked for "experimental and simulation data, especially in Wi-Fi and high-speed data center environments" | MIN123, 2025 [auto-generated minutes, summary] | 2026-11-25 | |
| L-NP-032 | Transport protocols | scale | Scale of BBR deployment: look in IETF 121/123 CCWG slides and the Google/Meta deployment statements; not read here. QUIC "already carries a substantial amount of the traffic on the Internet" (no figure given) | MIN123 [summary]; ZUCK25, 2025, section 3.3 | 2026-11-25 | |
| L-NP-033 | Transport protocols | citation | Cheng, Cardwell, Dukkipati, Jha, "The RACK-TLP loss detection algorithm for TCP", RFC 8985; cited as related loss-detection work | VH25, reference [93] | 2026-11-25 | |
| L-NP-034 | Transport protocols | category | (QUIC, specification-based compliance of implementations against a formal Ivy model). Core difficulty named: "guaranteeing that any implementation follows the IETF specification is one of the main challenges with QUIC"; models extended from draft-18 to draft-29 | IVY25, 2025, introduction and conclusion | 2026-11-25 | |
| L-NP-035 | Transport protocols | category | (QUIC and other protocols, time-varying properties such as idle timeout; specification-based testing under a network simulator). NSCT found an error in picoquic on idle-timeout termination | NSCT25, 2025, abstract | 2026-11-25 | |
| L-NP-036 | Transport protocols | citation | Rousseaux, Crochet, Aoga, Legay, "Network Simulator-centric Compositional Testing" (NSCT), 2025, arXiv:2503.04810 | NSCT25, 2025 | 2026-11-25 | |
| L-NP-037 | Transport protocols | citation | "Verifying QUIC implementations using Ivy", arXiv:2503.01374, 2025 | IVY25, 2025 | 2026-11-25 | |
| L-NP-038 | Transport protocols | adopter | QUIC implementers (picoquic and others) and IETF QUIC working group: would fix implementation errors found by formal-spec testing; picoquic error "subsequently been rectified" | NSCT25, 2025, abstract | 2026-11-25 | |
| L-NP-039 | Network protocol design | adopter | IETF and 3GPP protocol authors: ZUCK25 states they "develop their protocols through an iterative debugging process" that "is unlikely to change"; the target is tools that fit that process | ZUCK25, 2025, section 4 "Research Community Gap" | 2026-11-25 | |
| L-NP-040 | Network protocol design | adopter | AWS credits the Chord Alloy result for starting its use of formal methods; Amazon uses formal methods in cloud services (Newcombe et al., CACM 2015, ref [24]) | ZUCK25, 2025, section 3.4 | 2026-11-25 | |
| L-NP-041 | Network protocol design | citation | Newcombe, Rath, Zhang, Munteanu, Brooker, Deardeuff, "How Amazon Web Services uses formal methods", CACM 58(4), 2015 | ZUCK25, reference [24] | 2026-11-25 | |
| L-NP-042 | Network protocol design | term | Protocol "standards documents" lifecycle: RFC 9293 (TCP, 2022), RFC 9000 (QUIC, 2022), RFC 6298 (RTO), errata RFC 4460 (SCTP). Many RFCs "ostensibly represents an improvement over the prior" | ZUCK25 section 3.3; VH25, introduction | 2026-11-25 | |
| L-NP-043 | Application layer protocols | category | (programmable networks / network functions, network-wide data-plane properties). Industrial driver: SDN verification tools used by operators | ZUCK25, 2025, section 3.6 | 2026-11-25 | |
| L-NP-044 | Link-layer protocols | source | Survey on multi-AP coordination (MAP-Co) in Wi-Fi 7/8 era with "open issues" figures and section VI "future directions and open research issues" | WIFI23, 2023, section VI, figures 12-14 | 2026-11-25 | |
| L-NP-045 | Link-layer protocols | named problem | MAP-Co open issues: "Significant overhead due to massive amount of 802.11be, mmWave, and THz APs", reactive channel sounding wait time, "Imperfect synchronization and errors", scalability and "unfair resource allocation due to fixed cluster and master AP". Mostly design/engineering, not theorem-shaped. Source 2023, status needs checking | WIFI23, 2023, section VI, figures 13-14 | 2026-11-25 | |
| L-NP-046 | Link-layer protocols | term | "Multi-Link Operation (MLO)" in IEEE 802.11be; survey exists (Abdalhafid et al., IEEE Access, Jan 2024, DOI 10.1109/ACCESS.2024.3378997). Seen only in a search snippet | https://doaj.org/article/78a586ba640b4bf3a989988f788a1a93 [snippet], 2024 | 2026-11-25 | |
| L-NP-047 | Link-layer protocols | citation | "IEEE 802.11be - Wi-Fi 7: New Challenges and Opportunities", arXiv:2007.13401, 2020 (MAC topics incl. multi-link channel access, future directions). Seen only in a search snippet; status needs checking | https://arxiv.org/pdf/2007.13401 [snippet], 2020 | 2026-11-25 | |
| L-NP-048 | Link-layer protocols | citation | Zhang et al., multi-link channel access schemes (modelling, fairness, optimization), IEEE Trans. Communications 2024. Seen only in a snippet of a reference list | search snippet [snippet], 2024 | 2026-11-25 | |
| L-NP-049 | Network File System (NFS) protocol | source | rfc8881bis (NFSv4.1) draft-ietf-nfsv4-rfc8881bis-11, Noveck/NetApp, Sep 2026: obsoletes RFC 8881 and 8434; revises extension, internationalization and security treatment; errata fixes. Mine its appendices of changes for correctness issues (I read only the front matter and table of contents) | NFS26, 2026, abstract and contents | 2026-11-25 | |
| L-NP-050 | Network File System (NFS) protocol | term | pNFS layout types ("pNFS's behavior depends heavily on which layout types are implemented, which makes pNFS an extensible feature suite"); RFC 8434 layout-type requirements not clearly defined in RFC 5661 | search snippet of RFC 8881 / draft [snippet], 2020-2026 | 2026-11-25 | |
| L-NP-051 | Network File System (NFS) protocol | adopter | NetApp (editor's affiliation) and NFSv4 implementers: would change code if the protocol text were corrected; NFS evidence found here is only specification maintenance (errata), not a theorem-shaped problem | NFS26, 2026, header | 2026-11-25 | |
| L-NP-052 | Network layer protocols | scale | Operators of large networks use SDN data-plane verifiers; Amazon/AWS usage is a scale lead; no figure given in sources read | ZUCK25, 2025, sections 3.4, 3.6 | 2026-11-25 | |
| L-NP-053 | OAM protocols | term | none found: no source read covered OAM (operations, administration, maintenance) protocols such as BFD or Ethernet OAM. Recorded so the node stays visible | n/a, not reached | 2026-11-25 | |
| L-NP-054 | Cross-layer protocols | named problem | near-formal: congestion control behaviour over varying link layers: "Wi-Fi jitter" effect on BBRv3 queuing and fairness; IETF asked for Wi-Fi data. Needs a link model chosen (class) | MIN123, 2025 [auto-generated minutes, summary] | 2026-11-25 | |
| L-NP-055 | Cross-layer protocols | citation | Search snippet: IFIP Networking 2025 paper (https://networking.ifip.org/2025/images/Net25_papers/1571125683.pdf) on BBR fairness problems and slow convergence, delay jitter effect on queuing delay and fairness. Not downloaded | search snippet [snippet], 2025 | 2026-11-25 | |
| L-NP-056 | Session protocols | term | SIP (Session Initiation Protocol) as the signalling protocol for IP audio, video, multimedia; offer/answer exchange, invite transaction, "three-way handshake allowing two endpoints to set up and negotiate the parameters of a set of media channels" | ZUCK25, 2025, section 3.5 | 2026-11-25 | |
| L-NP-057 | Protocol correctness | citation | Zave and Nelson, "Validation of formal models: A case study", Springer 2024 (validation step: comparing formal semantics to users' expectations) | ZUCK25, reference [39], section 4 | 2026-11-25 | |
| L-NP-058 | Protocol correctness | citation | Pacheco, von Hippel, Weintraub, Goldwasser, Nita-Rotaru, "Automated attack synthesis by extracting finite state machines from protocol specification documents", IEEE S&P 2022. Note: the paper is security-oriented, so only its specification-extraction part is in scope | ZUCK25, reference [25] | 2026-11-25 | |

## 2. Coverage by child area

Row count of the table above is 58 (L-NP-001 to L-NP-058), counted by script. Kinds: citation 19, term 10, named problem 11, adopter 6, category 5, source 4, scale 2, people 1.

| Child area | Documents read that bear on it | Leads | Status |
|---|---|---|---|
| Network protocol design | ZUCK25, VH25 | 5 | touched |
| Protocol correctness | ZUCK25, VH25, IVY25, NSCT25 | 9 | covered |
| Link-layer protocols | WIFI23 (open-issues sections only) | 5 | touched |
| Network layer protocols | ZUCK25 section 3.6 only | 3 | touched |
| Transport protocols | ZUCK25, VH25, RFC6077, BBR26, MIN123, IVY25, NSCT25 | 26 | covered |
| Session protocols | ZUCK25 section 3.5 (SIP) | 1 | touched |
| Presentation protocols | none | 0 | not reached |
| Application layer protocols | ZUCK25 sections 3.5, 3.6 | 2 | touched |
| OAM protocols | none | 1 (a "none found" marker) | not reached |
| Cross-layer protocols | RFC6077, MIN123 | 3 | touched |
| Network File System (NFS) protocol | NFS26 front matter and contents only; snippets | 3 | touched |

Total 5+9+5+3+26+1+0+2+1+3+3 = 58. Covered 2, touched 7, not reached 2.

## 3. Documents read

Read in own text (downloaded, converted, grepped, and the relevant sections read):
1. ZUCK25, https://arxiv.org/pdf/2509.13208, "It Takes a Village", 2025. Sections 3 (case studies: QUIC, Chord, SIP, SDN), 4, 5, references.
2. VH25, https://arxiv.org/pdf/2511.01124, von Hippel dissertation, 2025. Abstract, chapter 2 (Karn/RTO) future-work passage, chapter 3 related work and limitations, chapter 6 conclusion, selected references.
3. RFC6077, https://www.rfc-editor.org/rfc/rfc6077.txt, "Open Research Issues in Internet Congestion Control", 2011. Section 2.1 read; the headings of section 3 were not listed by my grep and I did not read section 3 in full.
4. BBR26, https://www.ietf.org/archive/id/draft-ietf-ccwg-bbr-05.txt, 2026. Header and section 3.8 "Experimental Status".
5. WIFI23, https://arxiv.org/pdf/2306.04164, 2023. Open-issues figures 12-14 and the surrounding text only.
6. NSCT25, https://arxiv.org/pdf/2503.04810, 2025. Abstract and introduction only.
7. IVY25, https://arxiv.org/pdf/2503.01374, 2025. Grep for limitations, conclusion and future work only.
8. NFS26, https://www.ietf.org/archive/id/draft-ietf-nfsv4-rfc8881bis-11.html, 2026. Front matter, abstract and table of contents only.

Read as a summary: MIN123 (35-line auto-generated minutes of IETF 123 CCWG; it is a machine summary, not the minutes' own text, so its leads are marked [summary]).

Found but not read: IETF 123 slides "Insights into BBRv3 performance and behavior" (https://datatracker.ietf.org/meeting/123/materials/slides-123-ccwg-insights-into-bbrv3-performance-and-behavior-bless-00); IETF 121 ICCRG "Promises and potential of BBRv3"; IFIP Networking 2025 BBR paper; IEEE Access MLO survey (2024); arXiv 2007.13401 (Wi-Fi 7 survey); arXiv 2309.15951; McMillan and Zuck SIGCOMM 2019 QUIC paper (https://par.nsf.gov/servlets/purl/10213951); arXiv 1311.4303 (formal methods in networking tutorial and survey, 2013); CACM version of the gap paper; RFC 8881 and draft-ietf-nfsv4-rfc5661bis; draft-irtf-iccrg-welzl-congestion-control-open-research drafts; draft-perkins-role-of-irtf.

## 4. Not reached

With more budget: (a) read RFC 6077 section 3 in full and look for a more recent congestion-control open-problems document (ICCRG or CCWG); (b) BGP and routing convergence (network layer): no routing survey was read, which is the largest gap for the network layer; (c) Ethernet/IEEE 802.1 and 802.11 MAC correctness and scheduling theory (link layer), beyond one 2023 Wi-Fi survey; (d) OAM protocols (BFD, Ethernet OAM, SNMP/NETCONF); (e) presentation protocols (serialization, encoding, e.g. ASN.1, TLS record layer is out of scope as security); (f) NFS: read the changes appendices of rfc8881bis and the Linux nfsd design material; (g) the IETF 123 slides and the McMillan-Zuck SIGCOMM paper for scale and error counts; (h) HTTP/3 and application-layer protocols; (i) data-center transports (RDMA, RoCE) and the cost of congestion-control tuning loops, which are the most expensive design loops likely in this scope.

## 5. Yield signal

What I read supports few candidates that would pass the checker test as stated. The strongest theorem-shaped items are in the Transport protocols area and come from the 2025 dissertation and gap paper: sufficient conditions for avoiding spurious RTO timeouts (a named future-work item, with a formal model), Go-Back-N efficiency bounds with real time, and formal performance or fairness guarantees for congestion control (starvation, axioms, synthesis, BBR vs CUBIC fairness). I saw roughly five distinct (object, property) categories: (RTO computation, bounded timeouts); (Go-Back-N under token bucket, throughput lower bound); (congestion control algorithms, starvation-freedom and convergence/fairness); (QUIC implementations, compliance to formal wire specification); (informal RFC text, machine-checkable specification). Only the first three are statements; the fourth is excluded by the project's rule on verification of systems already in use, and the fifth fails because the sources say what is missing is an agreed specification and tooling adoption, not a proof. BBR, Wi-Fi MAC and NFS sources describe measurement and engineering issues (data, specification maintenance), not missing guarantees. Confidence is low to moderate: I covered transport well, but network layer and routing, OAM and presentation were not reached, and several sources were only partly read.

## 6. Run stats

- Start time: 15:54:13
- End time: 15:56:31
- Web searches: 6
- Downloads: 9 (ZUCK25, VH25, RFC6077, IVY25, NSCT25, BBR26, MIN123, WIFI23, NFS26)
- Summarising fetches: 0 (MIN123 is a short machine-generated summary file, downloaded directly)
- Failed or refused requests: 0
- Documents read in own text: 8 (plus MIN123, an auto-generated summary)
