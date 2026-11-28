"""Add a `bottleneck` column to the passing rows of kinds 1 and 2 in categories.csv.

Written 26 November 2026 by the coordinating model, at the user's request, from the
category rows only (object, property, current best, checker reason, status note).
No source was re-read. Every value is a judgment and is provisional.

Classes:
  idea          a mathematical or algorithmic idea is missing, and the row shows a record of
                attempts: a gap between bounds, a stated conjecture or numbered open problem,
                or a line of partial results that each fall short
  idea (thin)   the row states a real mathematical question, but shows little record of
                sustained attempts; it may be hard, or simply not tried
  proof effort  the method is known or straightforward; what is missing is a laborious proof,
                certificate format or proof-producing version
  measured      hard in the worst case, or empirical by nature; progress is by heuristics and
                compute and is measured, not proved
  engineering   known techniques would do it; nobody has spent the time
  closed        the row itself says the target was resolved
"""
import csv, collections, pathlib

HERE = pathlib.Path(__file__).parent
DATA = """
ALG-024|idea|search 26 Nov 2026: 2025 paper states instance-optimal joins for cyclic queries are open
ALG-043|idea|best 3D result is O(n^19); check what CGAL 6.3 proves
ALG-044|idea|exact kernels stay 1-2 orders slower after years of work
ALG-056|engineering|integer-arithmetic solution already cited
ALG-065|idea (thin)|source: not clear what certificates would look like
COD-001|closed|search 26 Nov 2026: lower bounds near tight with matching constructions for main cases; remaining cases narrow
COD-004|idea|numbered open problems; field-size bounds vs constructions
COD-033|measured|latency and accuracy budgets met or not on hardware
COD-043|measured|optimal methods exponential; heuristics otherwise
COD-064|measured|exhaustive SAT search; limit is compute
EBR-057|idea (thin)|roadmap asks for foundational research, no precise statement
NUM-001|idea|stated conjectures (Nelson-Nguyen and others)
NUM-002|idea|numbered problems; two claimed closed 2026
NUM-009|idea|extension of Paige's analysis, open for decades
NUM-034|idea|formally stated approximation problems
NUM-039|idea|search cost is 10^6 beyond feasible with known algorithms
NUM-040|proof effort|done function by function; proof and tuning labour
NUM-047|idea (thin)|left for future work by the tool's authors
OPT-003|idea (thin)|stated target, no record of failed attempts
OPT-008|proof effort|proof format and proof-producing reductions
OPT-046|idea|Milenkovic's criterion unmet since the 1990s
OPT-069|engineering|integer-arithmetic solution exists
PDE-016|idea|stated open problem (Chen and Shu)
PDE-040|idea|linear response for chaotic systems, long open
PHY-006|idea (thin)|one source says open
PHY-011|idea|multigrid for these operators attempted for years
PHY-012|idea|critical slowing down, decades of attempts
PHY-019|idea (thin)|Anderson stagnation 'poorly understood'
PHY-020|measured|empirical error across material classes
PHY-025|idea|resource estimates lowered paper by paper
PHY-043|proof effort|analysis 'remains to be performed' model by model
PHY-052|engineering|constrained methods exist, 'not used extensively'
PHY-060|idea (thin)|named instabilities, old sources
PHY-071|idea|factor-of-two gap between bounds and designs
STA-003|idea|upper vs lower bound gap; lower bound moved in 2026
STA-011|idea (thin)|one method, scope limits named
STA-016|idea|search 26 Nov 2026: one method (2022-24), no successor found; dimension scaling open
R2-CHP-001|idea (thin)|'would be welcome'; no record of attempts
R2-CHP-008|measured|preconditioner quality on real meshes
R2-CHP-009|engineering|issue filed two days before retrieval
R2-CHP-028|measured|ILP time limits
R2-CHP-051|idea (thin)|manual step named by two tools
R2-CHP-062|engineering|testing practice, not a missing method
R2-CHP-063|measured|NP-hard; approximation wanted
R2-CHP-068|proof effort|equivalence proofs for more operators
R2-CHP-072|engineering|compiler feature
R2-CHP-082|measured|NP-hard MILP; limit is solver scaling
R2-CHP-083|engineering|small schedule design
R2-CHP-089|engineering|checksum methods known
R2-CTL-009|idea (thin)|guaranteed schemes exist but are impractical
R2-CTL-012|measured|search 26 Nov 2026: 2025 solver claims data-independent bound for general QPs; remaining gap is speed
R2-CTL-013|measured|certification exists offline on a cluster
R2-CTL-024|engineering|planning theory exists; not integrated
R2-CTL-028|idea (thin)|nv^3 to nv^2 gap stated by maintainers
R2-CTL-052|engineering|maintainer wish, known methods
R2-CTL-067|measured|sound tools exist but do not scale
R2-CTL-073|proof effort|no published work; known scalar methods
R2-CTL-074|idea|worst cases out of reach of known search
R2-CTL-075|closed|search 26 Nov 2026: a Nov 2025 talk reports univariate binary64 worst cases fully found
R2-CTL-076|proof effort|remaining functions, same method
R2-CTL-078|engineering|issue-level fix
R2-CTL-079|idea (thin)|cheap guaranteed estimators may be impossible
R2-CTL-084|proof effort|standard mixed-precision analysis
R2-CTL-085|proof effort|standard mixed-precision analysis
R2-CTL-088|proof effort|standard error analysis
R2-CTL-094|engineering|accurate algorithms published
R2-CTL-096|idea (thin)|explicit formulas known unstable
R2-CTL-101|idea (thin)|curved-surface Booleans, long-standing robustness problem
R2-CTL-102|idea (thin)|certified surface intersection
R2-CTL-103|idea|O(n^19) vs unguaranteed practical methods
R2-CTL-104|idea|source poses it as an open question, benchmark exists
R2-CTL-105|idea|survey: necessary conditions known, sufficient not
R2-CTL-106|idea|survey: no method guarantees injectivity
R2-CTL-107|engineering|greedy insertion; no hardness shown
R2-CTL-110|engineering|feature request
R2-CTL-115|engineering|bug class; issue bodies not read
R2-DAT-001|closed|search 26 Nov 2026: Dec 2025 preprint (PANDAExpress) claims the polylog factor removed; unrefereed
R2-DAT-023|idea|authors say not constructible by known methods
R2-DAT-024|idea (thin)|joint optimum of several parameters
R2-DAT-025|idea (thin)|trade-off stated by one source
R2-DAT-037|engineering|write-amplification analyses exist
R2-DAT-052|idea (thin)|learning-augmented bounds, active theory
R2-DAT-053|engineering|dynamic programme would do it
R2-DAT-055|idea (thin)|'no known technique'
R2-DAT-066|idea|line of schemes each missing one property
R2-DAT-087|engineering|scheduler bug class
R2-DAT-096|idea (thin)|search 26 Nov 2026: tight bounds with predictions published Dec 2024 for one model; row's gap is from 2020
R2-DAT-099|engineering|maintainer issue, known methods
R2-DAT-104|measured|bin packing against a price menu
R2-DAT-110|measured|LP is solvable; limit is speed at scale
R2-NET-004|idea (thin)|RFC calls it a research area
R2-NET-011|measured|LP is solvable; limit is speed at scale
R2-NET-012|idea (thin)|regret bound between two known extremes
R2-NET-020|measured|synthesis time (40 to 150 hours)
R2-NET-024|measured|code search; headline value is throughput
R2-NET-026|idea (thin)|active; part of the value measured
R2-NET-028|idea (thin)|'very limited reports'
R2-NET-038|engineering|policy design under a model
R2-NET-052|engineering|integer-arithmetic solution exists
R2-NET-076|idea (thin)|approximation with a bound
R2-OPS-006|proof effort|proof-producing presolve
R2-OPS-012|idea|search 26 Nov 2026: 2026 papers state no guarantee exists for the adaptive rule
R2-OPS-019|proof effort|proof logging
R2-OPS-020|proof effort|proof logging
R2-OPS-022|proof effort|proof rules per theory
R2-OPS-023|proof effort|proof rules for disabled techniques
R2-OPS-024|proof effort|proof reconstruction
R2-OPS-035|engineering|feature request
R2-OPS-051|idea (thin)|safe screening; sponsor calls it the crux
R2-OPS-054|idea|search 26 Nov 2026: active 2024-26 line of convex-hull results; multi-period hull partial
R2-OPS-055|idea (thin)|six competing models, no tightness comparison
R2-OPS-056|idea (thin)|one observed failure, old source
R2-OPS-058|measured|partly done (CANOPI); scaling
R2-OPS-091|idea (thin)|search 26 Nov 2026: no approximation result found; untried more than attempted
R2-ENG-005|measured|reduced-model accuracy
R2-ENG-014|idea|questions stated in mathematical form
R2-ENG-030|idea|adjoint divergence in chaotic flow; shadowing line
R2-ENG-032|measured|accelerator accuracy on test problems
R2-ENG-035|measured|reduction accuracy over a domain
R2-ENG-037|idea (thin)|global convergence with phase changes
R2-ENG-048|idea (thin)|convergence failures long reported
R2-ENG-052|measured|grid resolution vs cost
R2-ENG-056|idea|spurious minima in waveform inversion, decades
R2-ENG-061|idea (thin)|one preprint
R2-ENG-082|idea (thin)|many such schemes exist; production gap
R2-ENG-083|measured|preconditioner quality
R2-ENG-085|idea (thin)|estimator reliability for compressible flow
R2-ENG-086|idea (thin)|general framework stated missing
R2-ENG-088|idea (thin)|uniform convergence in Knudsen number
R3-BLD-001|engineering|search loop against a rule engine
R3-ETO-001|idea (thin)|one source
R3-ETO-002|measured|benchmark instances closed or not
R3-ETO-003|idea (thin)|extension named as future work
R3-ETO-004|idea (thin)|'no algorithm solves' this class
R3-ETO-005|engineering|library additions
R3-ETO-016|idea|no sufficient condition known; line of partial conditions
R3-ETO-017|idea (thin)|conservative inner approximation only
R3-ETO-020|idea (thin)|exact version 'possibly intractable'
R3-ETO-021|measured|scaling of decomposition
R3-ETO-033|idea (thin)|safety proved, progress not
R3-ETO-040|engineering|maintainers did not take it on
R3-ETO-042|engineering|roadmap item
R3-ETO-047|idea (thin)|standard formal target, survey-level
R3-ETO-052|measured|exact methods intractable at vessel size
R3-ETO-053|measured|benchmark instances
R3-ETO-054|engineering|feasibility projection
R3-ETO-056|measured|MIP time limit
R3-ETO-060|measured|benchmark instances
R3-ETO-078|measured|heuristics vs bounds
R3-EHL-020|engineering|solver fix
R3-EHL-054|engineering|port to GPU
R3-FMR-001|idea (thin)|search 26 Nov 2026: no approximation result found; untried more than attempted
R3-FMR-002|measured|batch size vs runtime
R3-FMR-004|idea (thin)|complexity classification asked
R3-FMR-014|idea|complexity lowered step by step; log factor left
R3-FMR-017|measured|branch-and-bound intractable
R3-FMR-028|idea|open question stated by the field's authors
R3-FMR-045|idea (thin)|error control for one scheme
R3-FMR-055|engineering|bug with a clear fix class
R3-FMR-058|engineering|protocol feature
R3-FMR-060|engineering|feature open since 2021
R3-FMR-061|measured|speed of safe pruning
R3-FMR-063|idea (thin)|survey-stated open problem
R3-FMR-095|idea (thin)|search 26 Nov 2026: long record of partial results under assumptions; general guarantee likely ill-posed
R3-FMR-096|idea (thin)|search 26 Nov 2026: long record of partial results under assumptions; general guarantee likely ill-posed
R3-FMR-104|engineering|small schedule design
R3-FMR-106|engineering|protocol design, known methods
R3-FMR-110|proof effort|error bounds function by function
R3-HW-004|idea (thin)|maintainer: missing because difficult
R3-HW-006|engineering|tool feature
R3-HW-007|measured|checker capacity
R3-HW-011|engineering|general deadlock-free routing is known
R3-HW-021|proof effort|proof decomposition labour
R3-HW-022|measured|checker capacity at industrial size
R3-HW-031|measured|solver scaling past 48 transistors
R3-HW-039|engineering|roadmap item
R3-HW-040|engineering|dynamic-graph methods exist
R3-HW-051|idea|record table still moving; no optimality proofs
R3-HW-055|engineering|compiler pass
R3-HW-061|measured|gap and solve time
R3-HW-072|engineering|probability calculation under a model
R3-HW-073|measured|pattern counts
R3-HW-074|measured|test lengths; old source
R3-NRT-002|idea (thin)|future work in a 2016 source
R3-NRT-007|measured|LP is solvable; limit is speed at scale
R3-NRT-014|measured|synthesis time
R3-NRT-023|proof effort|extend an existing theorem
R3-NRT-027|engineering|protocol specification in progress
R3-NRT-051|measured|solve time
R3-NRT-067|idea|50% utilisation barrier; old source
R3-NRT-079|measured|NP-hard; SMT/ILP scaling
R3-NRT-080|engineering|incremental version
R3-NRT-085|proof effort|tighter analysis of a known model
R3-NRT-086|engineering|executor design
R3-NRT-090|engineering|known mixed-criticality theory
R3-NRT-093|idea (thin)|optimal for two metrics; jitter open
R3-NRT-100|proof effort|verified translation
R3-NRT-104|idea|search 26 Nov 2026: still described as open for k>=6 in 2025-26 papers
R3-NRT-106|idea|numbered open problems
R3-NRT-107|closed|search 26 Nov 2026: lower bounds near tight with matching constructions for main cases; remaining cases narrow
R3-NRT-110|idea (thin)|trade-off stated by one source
R3-NRT-115|idea (thin)|old source
R3-NRT-117|idea (thin)|next step named by source
R3-NRT-119|engineering|checksum methods known
R3-SYS-002|idea|factor-2 gap to the lower bound
R3-SYS-008|engineering|protocol redesign
R3-SYS-013|engineering|kernel rewrites
R3-SYS-021|engineering|known data structures
R3-SYS-022|idea (thin)|theory exists (dynamic Yannakakis); no operator
R3-SYS-024|engineering|search 26 Nov 2026: older outer-join maintenance methods exist without blow-up
R3-SYS-025|engineering|static analysis
R3-SYS-035|idea (thin)|quadratic behaviour stated by maintainers
R3-SYS-042|closed|row says closed 2026 with Lean proofs
R3-SYS-045|idea (thin)|no scheduler has all three properties
R3-SYS-048|engineering|allocation rule
R3-SYS-055|engineering|rule fix
R3-SYS-065|idea (thin)|trade-off theorem; open since 2020
R3-SYS-069|idea (thin)|implemented, then reverted in 2024
R3-SYS-076|closed|search 26 Nov 2026: ForestColl (NSDI 2026) gives throughput-optimal schedules in polynomial time
R3-SYS-077|measured|NP-hard MILP; limit is solver scaling
R3-SYS-079|engineering|agreement algorithms known
R3-SYS-081|idea (thin)|small question from the standards forum
R3-SYS-082|proof effort|safety proof for a protocol variant
R3-SYS-086|idea (thin)|lower bounds may already exist
R3-SYS-088|closed|search 26 Nov 2026: a pragmatic fix reportedly voted into C++29 in June 2026 (one blog); full formal model still research
R3-SYS-093|engineering|rule fix
R3-SYS-099|engineering|kernel rewrites
R3-SYS-103|measured|NP-hard
R3-TLL-001|proof effort|certificate emission
R3-TLL-002|proof effort|formalise known variants
R3-TLL-004|proof effort|extend checker
R3-TLL-005|proof effort|extend proof chain
R3-TLL-007|idea|stated conjecture (Heule, Hunt, Wetzler)
R3-TLL-008|proof effort|proof logging
R3-TLL-009|proof effort|parametric proofs per family
R3-TLL-010|proof effort|proof logging per constraint
R3-TLL-011|closed|row says closed 2025 except mixed-sign weights at scale
R3-TLL-020|idea (thin)|NP-hard; no approximation known to source
R3-TLL-024|engineering|coverage of a tool
R3-TLL-027|proof effort|maintainers list missing proofs
R3-TLL-028|proof effort|function-by-function proof labour
R3-TLL-038|idea (thin)|no rigorous proof; may be addressed since
R3-TLL-039|idea (thin)|greedy methods shown wrong; may be addressed since
R3-TLL-040|idea (thin)|counterexample to current methods
R3-TLL-058|proof effort|certificate format
R3-TLL-090|idea (thin)|completeness characterisation
R3-TLL-097|proof effort|certificate generation
R3-TLL-098|proof effort|witness lifting
R3-TLL-111|idea (thin)|contest report names it open
R3-TLL-115|proof effort|sound variants exist; error-bound proof
R3-TLL-116|idea|proved obstruction (2022); subclasses open
R3-TLL-141|engineering|complete solvers exist
R3-TLL-143|engineering|tool feature
"""

BASIS = "coordinating model, 26 Nov 2026, from the category row only"

def main():
    lab = {}
    for line in DATA.strip().splitlines():
        cid, cls, ev = line.split("|")
        assert cid not in lab, cid
        lab[cid] = (cls, ev)
    path = HERE / "categories.csv"
    rows = list(csv.DictReader(open(path)))
    cols = list(rows[0].keys())
    for c in ("bottleneck", "bottleneck_evidence", "bottleneck_basis"):
        if c not in cols:
            cols.append(c)
    want = {r["category_id"] for r in rows
            if r["checker"] == "pass" and r["target_kind"] in ("new object", "unblocking proof")}
    assert want == set(lab), (sorted(want - set(lab)), sorted(set(lab) - want))
    for r in rows:
        cls, ev = lab.get(r["category_id"], ("", ""))
        r["bottleneck"], r["bottleneck_evidence"] = cls, ev
        r["bottleneck_basis"] = BASIS if cls else ""
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(collections.Counter(v[0] for v in lab.values()).most_common())

if __name__ == "__main__":
    main()
