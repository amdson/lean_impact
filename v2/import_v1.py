"""One-off import of version 1 material into the version 2 tree (specs_v2.md section 5.6).
Writes topics.csv, results.csv, values.csv, links.csv. Run once; later visits append to these files.
DO NOT RERUN: it would overwrite the user's grades in links.csv and any leaves added by visits."""
import csv, json, re, glob, os, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
V = R / "v2"
S = R / "stage1"
# ---------- topics
GROUPS = [("IND", "Compute- and design-heavy industries"), ("INF", "Deployed software infrastructure"),
          ("REG", "Regulated sectors"), ("ARX", "Sciences (arXiv categories)"), ("MSC", "Mathematics (subject classification)"),
          ("ACM", "Computing (ACM classification)"), ("QMS", "Quantum simulation study")]
ARX = {"cond-mat.mtrl-sci": "Materials science", "eess": "Electrical engineering and systems science", "physics.ao-ph": "Atmospheric and oceanic physics",
       "physics.chem-ph": "Chemical physics", "physics.comp-ph": "Computational physics", "physics.geo-ph": "Geophysics",
       "physics.plasm-ph": "Plasma physics", "q-bio": "Quantitative biology", "q-fin-econ": "Quantitative finance and economics",
       "quant-ph": "Quantum physics", "stat": "Statistics"}
runs = {}
for n in (1, 2, 3):
    for i in json.load(open(S / f"scopes/_run{n}.json")): runs[i] = n
topics = [dict(id=g, parent="", topic=t, depth=1, status="imported", note="group node") for g, t in GROUPS]
for f in sorted(glob.glob(str(S / "scopes/*.md"))):
    i = os.path.basename(f)[:-3]
    m = re.search(r'\*\*Scope:\*\*.*?[—-]\s*"([^"]+)"', open(f).read())
    t = m.group(1) if m else ARX[i[4:]]
    run = 4 if i.startswith("QMS") else runs.get(i)
    lead = f"leads/run{run}/{i}.md" if run else ""
    note = f"read under version 1, run {run}; leads in {lead}" if run and (R / lead).exists() else (
           f"listed for version 1 run {run}; no leads file found" if run else "scope written under version 1, never run")
    topics.append(dict(id=i, parent=i[:3], topic=t.split("→")[-1].strip(), depth=2, status="imported", note=note))
TID = {t["id"] for t in topics}
# ---------- result leaves
titles, emp = {}, {}
for line in open(S / "context_notes.txt"):
    if line[0] != "#" and line.strip(): p = line.rstrip("\n").split("|"); titles[p[0]] = p[1]
for f in glob.glob(str(S / "implications_*.txt")):
    for line in open(f):
        if line[0] != "#" and line.strip():
            p = line.rstrip("\n").split("|")
            if len(p) == 3: titles[p[0]] = p[1]
for line in open(S / "empirical_substitute.txt"):
    if line[0] != "#" and line.strip(): p = line.split("|"); emp[p[0]] = p[1]
cl = lambda s: re.sub(r"\s+", " ", s or "").strip()
results = []
def scope_of(r):
    for ref in r["lead_refs"].split(";"):
        m = re.search(r"/([A-Za-z0-9.\-]+)\.md", ref)
        if m and m.group(1) in TID: return m.group(1)
    if "MSC-65Fxx" in r["lead_refs"]: return "MSC-65"
    if "cond-mat.supr-con" in r["lead_refs"]: return "ARX-cond-mat.mtrl-sci"
    m = re.match(r"([A-Z]{3}-\d+)", r["node_ids"])
    return m.group(1) if m and m.group(1) in TID else ""
for r in csv.DictReader(open(S / "categories.csv")):
    if r["checker"] != "pass": continue
    i = r["category_id"]; k12 = r["target_kind"] in ("new object", "unblocking proof")
    label = r["bottleneck"] if k12 else "guarantee"
    results.append(dict(id=i, topic=scope_of(r), statement=f"{titles[i]}. {cl(r['object'])}: {cl(r['property'])}",
        status="proven (reported)" if label == "closed" else "open", type="", mark="in source (version 1 lead, unverified)",
        source=cl(r["seed_sources"]).split(";")[0], origin="version 1 category",
        note=f"v1 label: {label}; empirical practice gets: {dict(M='most', P='part').get(emp.get(i), 'none')}"))
DTOPIC = dict(A="IND-01", B="IND-05", C="INF-01", D="QMS-01", E="INF-04", F="INF-06", G="IND-02", H="IND-12", I="IND-14")
DONE = set("E2 E4 F4 H2".split()); PART = set("A3 A4 B2 B6 C1 C5 D1 D3 D5 F3 I2".split()); UNCH = set("D2 G2 G3 H1".split())
for f in ("targets_part1.md", "targets_part2.md"):
    for m in re.finditer(r"^### ([A-I]\d)\. (.+?)\n(.*?)(?=^### |^## |\Z)", open(R / "derived" / f).read(), re.S | re.M):
        k, title, body = m.groups()
        t = re.search(r"\*\*Target:\*\*\s*(.+)", body)
        results.append(dict(id="D-" + k, topic=DTOPIC[k[0]], statement=f"{title}. {cl(t.group(1)) if t else ''}",
            status="proven or blocked (one search)" if k in DONE else "partial" if k in PART else "open",
            type="", mark="own", source=f"derived/{f}", origin="derived target, 26 November 2026",
            note="status unchecked, search missed" if k in UNCH else "status from one web search"))
T2 = [  # id, topic, target, value description, state, worth, model, obstacles, practice, file, grade, gates
 ("S2", "ACM-emerging-technologies", "A tile-set construction whose error rate falls exponentially in a redundancy parameter, covering wrong attachments, growth on flat faces and unwanted starts, with tile count growing more slowly than the square of that parameter; or a lower bound on the cost of reliability.",
  "Molecular tiles that assemble themselves into a programmed pattern, as a route to building structures below the reach of lithography", "works at toy scale", "speculative: patterns of billions of elements as templates for circuits and photonic materials", "designed",
  "error rates from wrong attachments, face growth and unwanted starts (own; search summary agrees on face errors)", "tuning temperature and concentration, at a cost in speed", "second_track.md", "maybe",
  "G1 mostly passes; G2 own; G3 passes; G5 open and quiet (few groups, 2003 to 2019)"),
 ("S3", "ACM-dependable-fault-tolerant", "An explicit circuit construction with small constants that computes correctly when each gate fails with probability between one in a thousand and one in a million, with a proved bound on output error and overhead well under the classical schemes.",
  "Circuits that compute correctly from unreliable or defective parts, as needed for self-assembled hardware and for running chips at very low voltage", "stalled", "moderate to large: energy per operation; whether bottom-up fabrication is usable at all", "designed",
  "overhead of known constructions (own)", "keeping devices reliable with margins", "second_track.md", "maybe",
  "G1 passes; G2 own; G3 passes for defective hardware, partly for low voltage; G5 theory only, practice thin"),
 ("S4", "ACM-emerging-technologies", "The optimal trade-off between spurious firing, circuit size and speed for logic circuits made of reacting DNA strands, with a construction that meets it.",
  "Logic circuits made of DNA strands that compute on several molecular signals, for diagnostics", "works at toy scale", "speculative: diagnostics and research tools first", "designed",
  "spurious firing limits circuits to tens of gates (own; search summary agrees)", "redundant designs that reduce it at a cost in speed", "second_track.md", "maybe",
  "G1 mostly passes; G2 in source (search summary); G5 partly covered"),
 ("S5", "ARX-cond-mat.mtrl-sci", "The fewest particle types and patch types that make a given target structure the unique product, with a certificate that listed competitors are excluded.",
  "Particles with designed sticky patches that assemble into one chosen crystal or shell and nothing else", "works at toy scale", "moderate: photonic crystals, containers of fixed size", "designed in part",
  "competing structures and trapped states; poor agreement between simulation and experiment (search summary)", "simulation and trial", "second_track.md", "maybe",
  "G1 passes in part; G2 in part; G5 method exists since 2021, minimality open"),
 ("R1", "IND-20", "A condition each inverter can check at its own terminals that guarantees stability of any network built from such devices, and that practical controllers satisfy.",
  "A power grid that runs on inverters alone, with no minimum share of conventional generators kept for stability", "stalled", "very large: how far renewable generation can go", "designed",
  "no way to show a grid of devices from different makers stays stable; the classical condition is violated by the standard controller (search summary)", "simulation studies per network; caps on inverter share", "second_track_part2.md", "strong",
  "G1 passes; G2 in source (search summary); G3 passes, testing cannot cover all combinations; G5 open and active"),
 ("R2", "INF-09", "For a stated class of solids, an algorithm that always returns a map of the interior with no folds, or a proof of when none exists.",
  "Engineering simulation run directly on the design model, with no mesh to build", "stalled", "large: meshing is a cost in every industry that simulates", "designed",
  "constructing a valid map of a solid's interior from its surfaces (in source, search summary)", "manual meshing; methods that avoid the map with their own accuracy problems", "second_track_part2.md", "strong",
  "G1 passes; G2 in source (search summary); G3 passes; G5 open, long-standing"),
 ("R3", "IND-14", "A decentralised rule set with a proof that no two vehicles come within a set distance and every vehicle reaches its destination, at a stated density and under stated bounds on sensing and wind.",
  "Dense autonomous air traffic of drones or air taxis without central control", "works at toy scale", "large if the industry materialises", "designed",
  "regulators need collision probabilities that testing cannot demonstrate (own)", "simulation and small flight tests", "second_track_part2.md", "maybe",
  "G1 passes; G2 own; G3 passes, proof is the product; G5 unclear"),
 ("R4", "INF-25", "A representation of design geometry and a set of operations with a proved invariant: a valid model stays valid under every operation and under conversion at any stated tolerance.",
  "Design models that move between design tools without breaking", "stalled", "unclear: real for aerospace and car supply chains, no trusted figure", "designed",
  "exact connectivity stored beside rounded coordinates, bridged by tolerances that differ between systems (in source, search summary)", "healing tools and manual repair", "second_track_part2.md", "maybe",
  "G1 passes; G2 in source (search summary); G3 passes; G5 open since 1997; adoption needs a few vendors"),
 ("R5", "MSC-91", "The market-clearing mechanism with the smallest provable departure from one public price per good, for the all-or-nothing bid types that occur in practice.",
  "Markets where participants bid on combinations, cleared with one public price per good, as wanted for local energy markets", "stalled", "moderate", "designed in part",
  "such prices are proved not to exist in general (in source, search summary)", "side payments and approximations", "second_track_part2.md", "maybe",
  "G1 passes in part, bidders are not designed; G2 in source; G5 open and active"),
 ("R6", "INF-11", "Reproducible arithmetic for parallel sums and products at low cost, so a computation repeated on different hardware gives identical bits.",
  "Checking an AI computation by running it again on other hardware", "works at cost", "moderate", "designed",
  "results differ between processors because of the order of additions (in source, search summary)", "tolerance-based comparison; deterministic modes at a speed cost", "second_track_part2.md", "no",
  "G5 probably closing: two 2026 papers claim bit-exact verification without a performance cost"),
 ("R7", "MSC-70", "Fold patterns for thick panels with a certified single motion and no branching or self-collision along the whole path.",
  "Fold-out structures that cannot jam", "works at cost", "small: space structures and some architecture", "designed",
  "no guarantee against branching at the flat state (own)", "prototypes and testing", "second_track_part2.md", "no",
  "G4 small"),
]
BR = [  # value leaves from the area briefs: topic, description, state, worth, model, obstacles, practice, file, verdict
 ("ARX-quant-ph", "Quantum computers with far fewer physical bits per reliable bit", "works at toy scale", "years on the date of a useful machine; conditional on such machines being useful", "designed",
  "overhead of error-correcting codes and of logical operations (own)", "codes found by search and judged by simulation", "physics/quantum_error_correction.md", "survives the in-principle check"),
 ("ARX-physics.plasm-ph", "Stellarator fusion devices with simpler coils and looser tolerances", "stalled", "about 10% of device cost, a decade or more away", "fitted",
  "coil complexity and tolerance; turbulence prediction (own)", "numerical optimisation and perturbation studies", "physics/fusion_stellarator_design.md", "dropped by the in-principle check"),
 ("IND-08", "Chemical plants designed with a known gap to the best possible design", "works at cost", "single-digit billions of dollars a year at most, over decades", "fitted",
  "the design problem is non-convex with discrete choices (own)", "experience plus local optimisation", "chemistry/process_design_separations.md", "shrinks to moderate"),
 ("QMS-01", "Computed energies accurate to 1 kilocalorie per mole for transition-metal chemistry", "stalled", "large if reached; small proof-specific share", "fitted",
  "accuracy of the approximate functional; cost of reference methods (own)", "benchmarking against reference data", "chemistry/electronic_structure_catalysis.md", "shrinks"),
 ("ARX-cond-mat.mtrl-sci", "Crystal structure prediction with a guarantee that no more stable form was missed", "works at cost", "small", "fitted",
  "the search has no stopping rule; ranking is at the edge of accuracy (own)", "random search and blind tests", "chemistry/crystal_structure_prediction.md", "dropped; the user re-homed its result type to self-assembly"),
 ("INF-22", "Proof, instead of simulation, for whole chip subsystems", "works at toy scale", "a few hundred million to a few billion dollars a year per circuit class", "designed",
  "proof methods fail unpredictably beyond small blocks (own)", "randomised simulation until coverage levels off", "hardware/chip_verification.md", "survives the in-principle check"),
 ("IND-05", "Chips designed without stacked timing margins", "works at cost", "a few percent of speed or power; already collected by measurement", "fitted",
  "margins of unknown necessity (own)", "foundry variation tables; slow analysis on critical paths", "hardware/timing_and_physical_design.md", "dropped by the in-principle check"),
 ("IND-04", "Fast, consistent mask computation and prediction of rare printing failures", "works at cost", "tens of millions of dollars a year for the provable part", "fitted",
  "tiling mismatches; non-convex inverse problem; rare random failures (own)", "calibration against test wafers", "hardware/computational_lithography.md", "shrinks to small"),
]
values, links = [], []
for n, b in enumerate(BR, 1):
    values.append(dict(id=f"V-{n:03d}", topic=b[0], description=b[1], state=b[2], worth=b[3], model=b[4], obstacles=b[5], practice=b[6],
                       mark="own (from memory)", source="briefs/" + b[7], origin="area brief, 27 November 2026", note=b[8]))
for n, t in enumerate(T2, len(BR) + 1):
    vid = f"V-{n:03d}"; rid = "T-" + t[0]
    results.append(dict(id=rid, topic=t[1], statement=t[2], status="open", type="", mark="own", source="derived/" + t[9],
                        origin="second track, 27 November 2026", note="status from one web search"))
    values.append(dict(id=vid, topic=t[1], description=t[3], state=t[4], worth=t[5], model=t[6], obstacles=t[7], practice=t[8],
                       mark="own, checked by one web search", source="derived/" + t[9], origin="second track, 27 November 2026", note=""))
    links.append(dict(id=f"L-{len(links)+1:03d}", result=rid, value=vid, target=t[2], gates=t[11], grade=t[10],
                      grade_by="coordinating model, provisional", source="derived/" + t[9]))
for t in topics:
    t["sources_read"] = ""; t["last_visit"] = ""
    t["result_leaves"] = sum(r["topic"] == t["id"] for r in results); t["value_leaves"] = sum(v["topic"] == t["id"] for v in values)
def w(name, rows, cols):
    with open(V / name, "w", newline="") as f:
        x = csv.DictWriter(f, fieldnames=cols); x.writeheader(); x.writerows(rows)
w("topics.csv", topics, ["id", "parent", "topic", "depth", "status", "sources_read", "result_leaves", "value_leaves", "last_visit", "note"])
w("results.csv", results, ["id", "topic", "statement", "status", "type", "mark", "source", "origin", "note"])
w("values.csv", values, ["id", "topic", "description", "state", "worth", "model", "obstacles", "practice", "mark", "source", "origin", "note"])
w("links.csv", links, ["id", "result", "value", "target", "gates", "grade", "grade_by", "source"])
print(len(topics), "topics;", len(results), "result leaves;", len(values), "value leaves;", len(links), "links")
print("result leaves with no topic:", [r["id"] for r in results if not r["topic"]])
