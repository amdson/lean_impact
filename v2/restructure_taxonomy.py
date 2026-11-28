"""One-off: re-parents the topic tree under a single taxonomy by field of knowledge (specs_v2.md section 5.6a),
and adds a `tags` column to topics, results and values. Run once, on 27 November 2026. DO NOT RERUN."""
import csv, pathlib, collections
V = pathlib.Path(__file__).resolve().parent
rd = lambda n: list(csv.DictReader(open(V / n)))
TOP = [("MATH", "Mathematics"), ("COMP", "Computing and information"), ("PHYS", "Physical sciences"), ("CHEM", "Chemistry and materials"),
       ("EARTH", "Earth and environmental sciences"), ("LIFE", "Life sciences"), ("MED", "Medicine and health"), ("AGRI", "Agriculture and food"),
       ("ENG", "Engineering and technology"), ("ECON", "Economics, finance and management"), ("SOC", "Law, government and society"), ("HUM", "Humanities and arts")]
SUB = """MATH.pure|Algebra, number theory, geometry, topology and logic
MATH.analysis|Analysis, differential equations and dynamical systems
MATH.stat|Probability and statistics
MATH.numerical|Numerical analysis
MATH.optim|Optimisation and mathematical programming
MATH.discrete|Discrete mathematics, combinatorics and discrete geometry
MATH.info|Information and coding theory
MATH.mathphys|Mathematical physics and mechanics
COMP.theory|Algorithms and theory of computation
COMP.formal|Programming languages, logic and formal methods
COMP.systems|Operating systems, distributed systems and storage
COMP.data|Databases, data management and information retrieval
COMP.networks|Computer networks
COMP.ai|Artificial intelligence and machine learning
COMP.graphics|Graphics, geometry, design software and media
COMP.scientific|Scientific, numerical and symbolic software
PHYS.quantum|Quantum physics and quantum information
PHYS.condensed|Condensed matter and statistical physics
PHYS.plasma|Plasma physics and fusion
PHYS.optics|Optics and photonics
PHYS.particle|Particle and nuclear physics
PHYS.astro|Astronomy and space science
PHYS.comp|Computational physics
CHEM.physical|Physical and theoretical chemistry
CHEM.materials|Materials science
CHEM.synthesis|Organic and inorganic synthesis
CHEM.analytical|Analytical chemistry
CHEM.soft|Polymers and soft matter
CHEM.nano|Nanoscience and self-assembly
EARTH.geo|Geophysics and the subsurface
EARTH.climate|Atmosphere, ocean and climate
EARTH.water|Hydrology and water
EARTH.environment|Ecology and environmental science
EARTH.hazards|Natural hazards
LIFE.molecular|Molecular and cell biology
LIFE.genomics|Genetics and genomics
LIFE.biophysics|Biophysics and structural biology
LIFE.neuro|Neuroscience
LIFE.evolution|Evolution and organismal biology
LIFE.systems|Quantitative and systems biology
LIFE.synthetic|Bioengineering and synthetic biology
MED.imaging|Medical imaging and diagnostics
MED.radiotherapy|Radiotherapy and medical physics
MED.pharma|Pharmacology and drug development
MED.trials|Clinical trials and biostatistics
MED.public|Public health and epidemiology
MED.devices|Surgery and medical devices
MED.delivery|Health care delivery and operations
AGRI.crops|Crop and soil science
AGRI.animals|Animal science, fisheries and forestry
AGRI.food|Food science and processing
AGRI.engineering|Agricultural engineering and precision farming
ENG.power|Electrical power and energy storage
ENG.electronics|Electronics, semiconductors and chip design
ENG.comms|Communications and signal processing
ENG.control|Control, robotics and embedded systems
ENG.mechanical|Mechanical, automotive and manufacturing engineering
ENG.aerospace|Aerospace engineering
ENG.civil|Civil and structural engineering
ENG.chemical|Chemical and process engineering
ENG.energy|Energy resources and nuclear engineering
ENG.biomedical|Biomedical engineering
ECON.markets|Economics and market design
ECON.finance|Finance and insurance
ECON.operations|Operations, logistics and transport
ECON.management|Management and organisations
SOC.law|Law and regulation
SOC.government|Government and public administration
SOC.education|Education
SOC.behaviour|Psychology, sociology and behaviour"""
M = {}
def put(parent, ids):
    for i in ids.split(): M[i] = parent
put("MATH.pure", "MSC-15"); put("MATH.analysis", "ACM-mathematical-analysis MSC-34 MSC-35 MSC-37 MSC-41 MSC-42")
put("MATH.stat", "ACM-probability-and-statistics ARX-stat MSC-60 MSC-62"); put("MATH.numerical", "MSC-65")
put("MATH.optim", "INF-10 MSC-49 MSC-90"); put("MATH.discrete", "MSC-05 MSC-52"); put("MATH.info", "ACM-information-theory MSC-94")
put("MATH.mathphys", "MSC-70 MSC-74 MSC-76 MSC-78 MSC-80")
put("COMP.theory", "ACM-design-and-analysis-of-algorithms ACM-randomness-geometry-and-discrete-structures ACM-theory-and-algorithms-for-application-domains MSC-68")
put("COMP.formal", "ACM-formal-languages-models ACM-logic-semantics ACM-software-notations-tools INF-05 INF-22 INF-23")
put("COMP.systems", "ACM-dependable-fault-tolerant ACM-distributed-concurrent-computing ACM-information-storage-systems ACM-parallel-computing IND-15 INF-02 INF-03 INF-07 INF-12 INF-14 INF-17 INF-18")
put("COMP.data", "ACM-information-retrieval INF-01 INF-16"); put("COMP.networks", "ACM-network-algorithms-performance ACM-network-protocols INF-04 INF-19 INF-20")
put("COMP.ai", "ACM-artificial-intelligence ACM-machine-learning IND-16 INF-11 INF-15"); put("COMP.graphics", "ACM-computer-graphics INF-08 INF-09 INF-25")
put("COMP.scientific", "ACM-mathematical-software ACM-modeling-and-simulation ACM-symbolic-and-algebraic-manipulation INF-06 INF-24")
put("PHYS.quantum", "ARX-quant-ph MSC-81 QMS-03"); put("PHYS.condensed", "MSC-82 QMS-02"); put("PHYS.plasma", "ARX-physics.plasm-ph"); put("PHYS.comp", "ARX-physics.comp-ph")
put("CHEM.physical", "ARX-physics.chem-ph QMS-01 QMS-04"); put("CHEM.materials", "ARX-cond-mat.mtrl-sci")
put("EARTH.geo", "ARX-physics.geo-ph MSC-86 IND-27"); put("EARTH.climate", "ARX-physics.ao-ph")
put("LIFE.systems", "ARX-q-bio MSC-92"); put("LIFE.biophysics", "IND-31")
put("MED.imaging", "IND-13"); put("MED.radiotherapy", "IND-26"); put("MED.pharma", "IND-07")
put("ENG.power", "IND-01 IND-06 IND-20")
put("ENG.electronics", "ACM-electronic-design-automation ACM-emerging-technologies ACM-hardware-robustness-test ACM-integrated-circuits-power ACM-vlsi-design IND-04 IND-05 IND-29 INF-13 INF-21")
put("ENG.comms", "ARX-eess IND-11"); put("ENG.control", "ACM-embedded-cyber-physical ACM-real-time-systems IND-14 MSC-93")
put("ENG.mechanical", "IND-09 IND-18 IND-28 REG-04"); put("ENG.aerospace", "REG-01"); put("ENG.civil", "IND-17 IND-30"); put("ENG.chemical", "IND-08")
put("ENG.energy", "IND-10 IND-19 REG-03")
put("ECON.markets", "MSC-91"); put("ECON.finance", "ARX-q-fin-econ IND-12 IND-24 IND-25"); put("ECON.operations", "IND-02 IND-03 IND-21 IND-22 IND-23")
old = [t for t in rd("topics.csv") if t["depth"] == "2"]
assert {t["id"] for t in old} == set(M), set(M) ^ {t["id"] for t in old}
blank = dict(sources_read="", result_leaves=0, value_leaves=0, last_visit="", tags="")
T = [dict(id=i, parent="", topic=t, depth=1, status="queued", note="", **blank) for i, t in TOP]
T[-1].update(status="dropped", note="kept so the taxonomy is complete; no computed or designed objects expected")
subs = [x.split("|") for x in SUB.splitlines()]
T += [dict(id=i, parent=i.split(".")[0], topic=t, depth=2, status="queued", note="", **blank) for i, t in subs]
for t in old:
    t.update(parent=M[t["id"]], depth=3, tags="speculative" if t["id"] == "ACM-emerging-technologies" else "")
    T.append(t)
for t in T:
    if t["id"] == "CHEM.nano": t["tags"] = "speculative"
order = {i: n for n, (i, _) in enumerate(TOP)}; suborder = {i: n for n, (i, _) in enumerate(subs)}
T.sort(key=lambda t: (order[t["id"].split(".")[0]] if t["depth"] in (1, 2) else order[t["parent"].split(".")[0]],
                      0 if t["depth"] == 1 else 1 + suborder[t["id"] if t["depth"] == 2 else t["parent"]], 0 if t["depth"] != 3 else 1, t["id"]))
def w(name, rows, cols):
    with open(V / name, "w", newline="") as f:
        x = csv.DictWriter(f, fieldnames=cols); x.writeheader(); x.writerows(rows)
w("topics.csv", T, ["id", "parent", "topic", "depth", "status", "tags", "sources_read", "result_leaves", "value_leaves", "last_visit", "note"])
Rs, Vs = rd("results.csv"), rd("values.csv")
for r in Rs: r["tags"] = ""
for v in Vs: v["tags"] = "speculative" if v["state"] in ("works at toy scale", "stalled", "abandoned") else ""
w("results.csv", Rs, list(Rs[0].keys())); w("values.csv", Vs, list(Vs[0].keys()))
c = collections.Counter(t["depth"] for t in T); print(dict(c), "| value leaves tagged speculative:", sum(bool(v["tags"]) for v in Vs))
print("subfields with no topic below:", [t["id"] for t in T if t["depth"] == 2 and t["id"] not in set(M.values())])
