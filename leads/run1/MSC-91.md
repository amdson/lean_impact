# Leads: MSC-91 (run1)

Retrieved 2026-11-25. All sources below were downloaded and read in their own text unless marked.
Download folder: /var/folders/rg/kkkf24fs4rn9lbn7nk_cjqgh0000gn/T/tmp.Y9HAjsi6zh

## 1. Leads

| lead_id | scope | kind | lead | from | retrieved | outcome |
|---|---|---|---|---|---|---|
| L-91-001 | 91A | named problem | near-formal: "Improve the 1/3 bound for approximation via search-and-mix methods" (epsilon-approximate NE of bimatrix games; the source's open-problem list item 1) | https://arxiv.org/abs/2312.11063 Li, Huang, Duan, Mguni, Shao, Wang, Deng, "A survey on algorithms for Nash equilibria in finite normal-form games", 2023, section 5 "Open problems and future directions" | 2026-11-25 | |
| L-91-002 | 91A | named problem | "Develop polynomial-time approximation algorithms for general multi-player games" and "Develop an algorithm computing exact NE for multi-player games, or prove that it is beyond the computational power of Turing machines" | same, section 5 (theory items 7, 8), 2023 | 2026-11-25 | |
| L-91-003 | 91A | named problem | "Find new bimatrix-game classes whose Nash equilibria can be computed in polynomial time, just like zero-sum games" | same, section 5 (theory item 4), 2023 | 2026-11-25 | |
| L-91-004 | 91A | named problem | "Determine new classes of games on which a dynamic (e.g., fictitious plays and no-regret learning dynamics) converges"; "Develop variants of learning dynamics with better convergence rates" | same, section 5 (theory items 5, 6), 2023 | 2026-11-25 | |
| L-91-005 | 91A | named problem | near-formal: "Extend TS methods to multi-player games with a fixed number of players"; "Average-case approximation analysis of search-and-mix methods" | same, section 5 (theory items 2, 3), 2023 | 2026-11-25 | |
| L-91-006 | 91A | category | Empirical need list: reduce large LP subroutines and numerical difficulties for algorithms with approximation guarantees; "A complete algorithm library for NE computation ... especially for multi-agent reinforcement learning"; a bimatrix benchmark that distinguishes algorithms. Candidate category (NE solvers, numerical robustness / guarantee) | same, section 5 (empirical directions 1, 4, 5), 2023 | 2026-11-25 | |
| L-91-007 | 91A | named problem | "it is an open problem whether an exact equilibrium may be computed in polynomial time" for anonymous games (PTAS known); also open: what pathwidth makes graphical games PPAD-complete. Source 2011, status needs checking | https://arxiv.org/abs/1103.2709 Goldberg, "A Survey of PPAD-Completeness for Computing Nash Equilibria", 2011, sections on restricted games | 2026-11-25 | |
| L-91-008 | 91A | citation | Daskalakis and Papadimitriou, polynomial-time approximation scheme for anonymous games (ref [26] of Goldberg survey); and polymatrix games solvable exactly when pairwise games are zero-sum (ref [27]). Fetch and check citing papers since 2011 | Goldberg 2011 survey, reference list [26], [27] | 2026-11-25 | |
| L-91-009 | 91A | term | "Policy-Space Response Oracles (PSRO)", "meta-strategy solver (MSS)", "minimum regret constrained profile (MRCP)", "empirical game-theoretic analysis (EGTA)"; "no definitive understanding of which MSS is the best to employ for a given game environment" and exploration with a given MSS may not progress from iteration to iteration | https://arxiv.org/abs/2403.04018 Wellman, Tuyls, Greenwald, "Empirical Game-Theoretic Analysis: A Survey", 2024 (JAIR), section 7.3 | 2026-11-25 | |
| L-91-010 | 91A | category | near-formal: (PSRO strategy-exploration methods, monotone convergence to an approximate equilibrium of the full game). Source states anytime/regret property and notes no broad theoretical characterisation of MSS effectiveness; class, regret threshold from the source's epsilon-regret | same, section 7.3, 2024 | 2026-11-25 | |
| L-91-011 | 91A | citation | McAleer et al. 2022 (MRCP as MSS, two-player zero-sum), Wang et al. 2022 (MRCP for general-sum, consistency condition for comparing MSSs), Wang and Wellman 2023b (regularised MSS) | same, section 7.3 text and reference list | 2026-11-25 | |
| L-91-012 | 91A | adopter | AlphaStar development used a "Nash league" tracking equilibria of candidate policies (Vinyals et al. 2019); Leduc and Texas Hold'em poker as EGTA/RL benchmarks | same, section 8 Applications | 2026-11-25 | |
| L-91-013 | 91A | source | EGTA survey sections 5.1 Query Complexity, 5.2 Equilibrium Search over Subgames, 6.3 Sampling and Approximation Bounds, 6.5 Dynamic Sampling Algorithms: where sample-complexity statements for simulated games sit; not mined in this run | same, table of contents, 2024 | 2026-11-25 | |
| L-91-014 | 91A | people | Michael P. Wellman (EGTA, simulation-based game models), Xiaotie Deng (equilibrium algorithms, senior author of NE survey) | same two sources, 2024 and 2023 | 2026-11-25 | |
| L-91-015 | 91B | term | "Multilevel Monte-Carlo path simulation" and "Multilevel nested simulation for efficient risk estimation" as the methods that replace proxy models | https://ae.milliman.com/-/media/milliman/pdfs/2022-articles/11-8-22_efficient_computation-of-scr-using-mlmc.ashx Boumezoued, Cherchali, Truc, Milliman white paper, Nov 2022, introduction | 2026-11-25 | |
| L-91-016 | 91G | category | (nested Monte Carlo estimator of P(L >= x), the Solvency II SCR as 99.5% quantile of one-year loss; MLMC with adaptive allocation; error/bias-variance guarantee at the SCR quantile). Source says brute-force nested simulation "is too time-consuming to be used in a real insurance business case" | same, sections 1 and 3, 2022 | 2026-11-25 | |
| L-91-017 | 91G | named problem | near-formal: LSMC and replicating-portfolio proxies "can be difficult to calibrate and validate in practice but also lead to deficient outcomes if not calibrated properly"; MLMC claimed to need no proxy assumption. Open item: a guarantee for the proxy (or MLMC) estimate of the 99.5% quantile; class = Markov risk-factor models with d risk factors, measure = quantile error | same, abstract and conclusion, 2022 (white paper; vendor claim, treat as originator claim) | 2026-11-25 | |
| L-91-018 | 91G | citation | Giles (2008) "Multilevel Monte-Carlo path simulation", Operations Research 56(3); Giles and Haji-Ali (2019) "Multilevel nested simulation for efficient risk estimation", SIAM/ASA JUQ 7(2):497-525; Bauer, Bergmann, Reuss/Bauer et al. (2015) nested-simulation setting | Milliman 2022 white paper footnotes 1-3 | 2026-11-25 | |
| L-91-019 | 91G | adopter | Insurers and reinsurers using an Internal Model under Solvency II (European supervisory framework); "many insurance companies are struggling" with SCR computation; GPU and cloud implementation named | Milliman 2022 white paper, introduction and conclusion | 2026-11-25 | |
| L-91-020 | 91G | named problem | LSMC proxy basis-function selection becomes infeasible: forward selection and bidirectional approaches infeasible beyond 7 risk factors or degree 7; life insurers face about 15 risk factors and degree at least 4 (German rules). "Future research should be dedicated to efficient hyperparameter search"; results depend on random seeds | https://arxiv.org/abs/1909.02182 "Machine Learning in Least-Squares Monte Carlo Proxy Modeling of Life Insurance Companies", 2019, introduction and limitations; status needs checking (more than three years old) | 2026-11-25 | |
| L-91-021 | 91G | citation | Teuguia et al. (2014) LSMC four-risk-factor example; Krah et al. (2018) principle of marginality for basis selection | 1909.02182 introduction | 2026-11-25 | |
| L-91-022 | 91G | scale | LSMC paper cites 15 risk factors in life insurance; Milliman white paper gives toy and ALM experiments with run counts. Source for the compute-cost factor of the value proxy | 1909.02182 and Milliman 2022 white paper, experiment sections | 2026-11-25 | |
| L-91-023 | 91G | source | Milliman and uni-Ulm material on Solvency II proxy modelling (Bauer, Bergmann, Reuss 2009 preprint, "Solvency II proxy modelling via Least Squares Monte Carlo") seen only as search-result titles | https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi2/dokumente/preprint-server/2009/0905_200905_solvency_preprint-server.pdf [snippet] | 2026-11-25 | |
| L-91-024 | 91G | named problem | Quantum amplitude estimation (AE) replaces Monte Carlo for VaR/CVaR and option pricing but "circuits are too deep for quantum computers without error correction"; variational (VQE, QAOA) methods "do not provide a theoretical guarantee as does AE. Further research is thus needed to fully understand under what conditions they will outperform their classical counterparts" | https://arxiv.org/abs/2006.14510 Egger et al., "Quantum Computing for Finance: State of the Art and Future Prospects", 2020, section VII conclusion and section VI; status needs checking | 2026-11-25 | |
| L-91-025 | 91G | category | (portfolio optimisation as QUBO, variational quantum solvers, approximation guarantee vs classical). Text mentions ADMM subproblem solving QUBO | Egger et al. 2020, optimisation section | 2026-11-25 | |
| L-91-026 | 91G | adopter | Financial institutions in asset management, investment banking, retail and corporate banking named in the survey's Table 6 as targets; credit-card fraud data from IBM Research | Egger et al. 2020, section VII | 2026-11-25 | |
| L-91-027 | 91G | source | "A Survey of Quantum Computing for Finance" (2022), table of contents includes sections on challenges, quantum hardware challenges and Conclusion and Outlook (section 9); only the structure was inspected, not mined | https://arxiv.org/abs/2201.02773 2022, headings only | 2026-11-25 | |
| L-91-028 | 91G | citation | Egger et al. cite Hull, "Options, futures, and other derivatives" and risk-measure definitions (VaR quantile, short-coming that it is not subadditive); candidate for definition text of risk measures | Egger et al. 2020, section on risk measures | 2026-11-25 | |
| L-91-029 | 91D | term | "operational validity": "the model must be convincingly shown to capture some existing social mechanism"; "micro-to-macro validity gap"; generative ABM | https://arxiv.org/abs/2504.03274 Larooij and Tornberg, "Do Large Language Models Solve the Problems of Agent-Based Modeling? A Critical Review of Generative Social Simulations", 2025, sections 5-6 | 2026-11-25 | |
| L-91-030 | 91D | named problem | Calibration and validation of agent-based models: "The lack of standardized methods for calibrating these models ..."; 15 of 35 reviewed papers validated solely by subjective believability. Source states the obstacle is validation and data, not a missing theorem | same, introduction and section 5 | 2026-11-25 | |
| L-91-031 | 91D | scale | Review covers 35 generative-ABM papers; sensitivity-analysis actions "scale quadratically with the number of agents" (cost factor of ABM sensitivity analysis) | same, introduction (about lines 186-193 of the text) | 2026-11-25 | |
| L-91-032 | 91D | citation | Taillandier et al. 2025, "From the Fluency Fallacy to the Micro-to-Macro Validity Gap" (arXiv 2507.19364) and Larooij and Tornberg, Artificial Intelligence Review 2026 (doi 10.1007/s10462-025-11412-6) | https://arxiv.org/pdf/2507.19364 [snippet] | 2026-11-25 | |
| L-91-033 | 91C | category | (agent-based simulations, sensitivity-analysis cost / reproducibility); sources name no checkable guarantee, see yield signal | Larooij and Tornberg 2025, introduction | 2026-11-25 | |
| L-91-034 | 91A | source | Ganzfried, "Important future directions in computational game theory" (Medium, 2018): informal essay naming four open problems; download refused by the site (Cloudflare challenge), not retried. Only the search snippet was seen: new solution concepts and algorithms beyond two-player zero-sum; two-player no-limit hold'em about 10^165 states | https://medium.com/ganzfried-gleans/most-important-open-problems-in-computational-game-theory-c08ddfa92fab [snippet] | 2026-11-25 | |
| L-91-035 | 91A | source | AAMAS 2023 paper arguing Nash equilibrium may no longer make sense in general-sum multiagent evaluation, with new evaluation metrics as a direction | https://www.southampton.ac.uk/~eg/AAMAS2023/pdfs/p2931.pdf [snippet] | 2026-11-25 | |
| L-91-036 | 91A | source | Multi-agent Reinforcement Learning: A Comprehensive Survey (Dec 2023), equilibrium computation via best-response and no-regret dynamics | https://arxiv.org/pdf/2312.10256 [snippet] | 2026-11-25 | |
| L-91-037 | 91A | adopter | MARL practitioners who would use a "complete algorithm library for NE computation" as "the basic toolkit for practical use" | Li et al. 2023, section 5 empirical item 5 | 2026-11-25 | |
| L-91-038 | 91B | category | Market-equilibrium computation (non-monotone markets, complexity) found only as an arXiv search title: "The Complexity of Non-Monotone Markets" (2012) | http://arxiv.org/abs/1204.4286 [snippet; not downloaded] | 2026-11-25 | |

## 2. Coverage by child area

Total 38 leads. By kind: named problem 10, citation 6, category 6, term 3, source 6, people 1, adopter 4, scale 2.

| child area | documents read that bear on it | leads | status |
|---|---|---|---|
| 91A Game theory | Goldberg 2011; Li et al. 2023; Wellman et al. 2024 | 18 | covered |
| 91B Mathematical economics | none in depth | 2 | touched |
| 91C Social and behavioral sciences: general | Larooij and Tornberg 2025 | 1 | touched |
| 91D Mathematical sociology | Larooij and Tornberg 2025 | 4 | touched |
| 91E Mathematical psychology | none | 0 | not reached |
| 91F Other social and behavioral sciences | none | 0 | not reached |
| 91G Actuarial science and mathematical finance | Milliman 2022; 1909.02182; Egger et al. 2020; 2201.02773 (shallow) | 13 | covered |

## 3. Documents read

Own text (downloaded, pdftotext, grep plus reading of relevant sections):
1. https://arxiv.org/abs/1103.2709 Goldberg, A Survey of PPAD-Completeness for Computing Nash Equilibria, 2011: restricted-games sections, section 7.
2. https://arxiv.org/abs/2312.11063 Li et al., A survey on algorithms for Nash equilibria in finite normal-form games, 2023: open-problems section in full, empirical paragraph.
3. https://arxiv.org/abs/2403.04018 Wellman, Tuyls, Greenwald, Empirical Game-Theoretic Analysis: A Survey, 2024: table of contents, 7.3, 8.
4. https://arxiv.org/abs/2006.14510 Egger et al., Quantum Computing for Finance: State of the Art and Future Prospects, 2020: conclusion and challenges section.
5. https://ae.milliman.com/-/media/milliman/pdfs/2022-articles/11-8-22_efficient_computation-of-scr-using-mlmc.ashx Boumezoued, Cherchali, Truc, Efficient computation of SCR using MLMC, 2022: sections 1, conclusion (practitioner source).
6. https://arxiv.org/abs/1909.02182 Machine Learning in Least-Squares Monte Carlo Proxy Modeling of Life Insurance Companies, 2019: introduction, limitations.
7. https://arxiv.org/abs/2504.03274 Larooij and Tornberg, Do LLMs Solve the Problems of ABM?, 2025: introduction, sections 5 and 6.
8. https://arxiv.org/abs/2201.02773 A Survey of Quantum Computing for Finance, 2022: headings and grep only (partial; counted as own text but shallow).

Summary: none used as a source of leads (WebSearch result text was used only to locate documents; leads from it are marked [snippet]).

Found but not read: Ganzfried Medium essay (403-style Cloudflare challenge, not bypassed); AAMAS 2023 p2931; MARL survey 2312.10256; 2507.19364; Springer version of Larooij; Milliman proxy-modelling notes; Bauer-Bergmann-Reuss 2009; arXiv 1204.4286; MDPI Risks 8(1) proxy paper; 2508.21548 "Quantum Leap in Finance: Economic Advantage".

## 4. Not reached

- 91E and 91F entirely (mathematical psychology, e.g. cognitive-model fitting and Bayesian model comparison cost; demography, linguistics, political science if placed there).
- 91B: general equilibrium and market-equilibrium computation, social choice and voting (checkable properties of aggregation rules apart from incentive compatibility), fair division; macroeconomic model solution (DSGE, heterogeneous-agent models) and structural estimation cost.
- 91G: practitioner derivative-pricing libraries (QuantLib release notes), FRTB and expected-shortfall backtesting, American option pricing at high dimension, catastrophe models, mortality models.
- 91A: extensive-form game solving at poker scale (CFR), mean-field games, the Goldberg survey section 7 follow-ups after 2011.
- 91D: network-science and epidemic-on-network models.
- No practitioner solver document for equilibrium computation (OpenSpiel, Gambit) was retrieved.

## 5. Yield signal

Moderate for 91A and 91G, little for 91C to 91D. Candidate (object, property) categories seen: about six. Strongest: (Nash-equilibrium solvers for bimatrix and multiplayer games, approximation ratio and polynomial-time classes: the NE survey states eight theory problems verbatim); (PSRO/EGTA strategy exploration, convergence to approximate equilibrium: the source says no theoretical characterisation exists); (nested-simulation estimators of the Solvency II 99.5% quantile, MLMC versus LSMC proxy, error guarantee: source names calibration and validation as the cost, with an identifiable adopter class of internal-model insurers); (LSMC basis selection beyond 7 risk factors). Caution: the theory-heavy game items (1/3 bound, exact multiplayer NE) may fail the checker test part 3 (no adopter changes behaviour for an asymptotic bound), and the ABM sources say the obstacle is validation data, not a missing theorem, so 91C and 91D yield little. Confidence is low to moderate: 91E and 91F were not reached, 91B barely touched, and the finance practitioner side rests on one vendor white paper.

## 6. Run stats

- Start 15:49:55, end 15:52:13 by the shell clock.
- Web searches: 4 WebSearch calls plus about 12 arXiv API title queries (most returned nothing useful).
- Downloads: 8 PDFs (1103.2709, 2201.02773, 2006.14510, 2312.11063, 11-8-22 Milliman, 1909.02182, 2403.04018, 2504.03274).
- Summarising fetches: 0.
- Failed or refused requests: 1 (Medium, challenge page), arXiv API queries returning empty about 6.
- Documents read in own text: 8 (one shallow).
