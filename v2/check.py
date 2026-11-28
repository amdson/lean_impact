"""Tests the between-visit invariants of specs_v2.md section 5.4. Exit code 1 on any failure."""
import csv, pathlib, re, sys, collections
V = pathlib.Path(__file__).resolve().parent
rd = lambda n: list(csv.DictReader(open(V / n)))
T, Rs, Vs, L = rd("topics.csv"), rd("results.csv"), rd("values.csv"), rd("links.csv")
err = []
tid = {t["id"] for t in T}; notes = {p.stem for p in (V / "notes").glob("*.md") if ".value" not in p.name and ".result" not in p.name}
STATUS = {"queued", "open", "visited", "saturated", "dropped", "imported"}
for t in T:
    if t["status"] not in STATUS: err.append(f"topic {t['id']}: bad status {t['status']}")
    if t["status"] == "open": err.append(f"topic {t['id']} is open")
    if t["status"] in ("visited", "saturated") and t["id"] not in notes: err.append(f"topic {t['id']} has no note file")
    if t["parent"] and t["parent"] not in tid: err.append(f"topic {t['id']}: unknown parent")
for n in notes - tid: err.append(f"note {n}.md has no topic row")
for name, rows in (("result", Rs), ("value", Vs), ("link", L)):
    for i, c in collections.Counter(r["id"] for r in rows).items():
        if c > 1: err.append(f"duplicate {name} id {i}")
for r in Rs + Vs:
    if r["topic"] not in tid: err.append(f"leaf {r['id']}: unknown topic {r['topic']!r}")
    if not r["mark"].startswith(("in source", "own")): err.append(f"leaf {r['id']}: mark must start 'in source' or 'own'")
rc = collections.Counter(r["topic"] for r in Rs); vc = collections.Counter(v["topic"] for v in Vs)
for t in T:
    if int(t["result_leaves"] or 0) != rc[t["id"]] or int(t["value_leaves"] or 0) != vc[t["id"]]:
        err.append(f"topic {t['id']}: leaf counts do not match")
for n in notes:  # every leaf id and child topic named in a note must be registered
    text = (V / "notes" / f"{n}.md").read_text()
    for i in re.findall(r"^- \*\*((?:R|V)-[A-Za-z0-9.\-]+)\*\*", text, re.M):
        if i not in {r["id"] for r in Rs + Vs}: err.append(f"note {n}: leaf {i} not registered")
    for i in re.findall(r"^- child: `([^`]+)`", text, re.M):
        if i not in tid: err.append(f"note {n}: child topic {i} not in topics.csv")
rid = {r["id"] for r in Rs}; vid = {v["id"] for v in Vs}
for l in L:
    if l["result"] not in rid or l["value"] not in vid: err.append(f"link {l['id']}: missing leaf")
known = tid | rid | vid | {l["id"] for l in L} | {"ROOT"}
for x in rd("remarks.csv"):
    if x["node"] not in known: err.append(f"remark on unknown node {x['node']!r}")
    if not x["text"].strip() or not x["author"].strip(): err.append(f"remark on {x['node']}: empty text or author")
st = collections.Counter(t["status"] for t in T)
print("topics:", dict(st), "| result leaves:", len(Rs), "(untyped:", sum(not r["type"] for r in Rs), ") | value leaves:", len(Vs), "| links:", len(L))
print("\n".join(err) if err else "all invariants hold")
sys.exit(1 if err else 0)
