"""Builds v2/viewer.html: the topic tree and nothing else. Expanding a topic shows everything held for it:
its status and note, its note file, every value leaf and result leaf with all fields, and any link on a leaf.
Run:  python3 v2/build_viewer.py"""
import csv, html, pathlib, collections
V = pathlib.Path(__file__).resolve().parent
rd = lambda n: list(csv.DictReader(open(V / n)))
T, Rs, Vs, L = rd("topics.csv"), rd("results.csv"), rd("values.csv"), rd("links.csv")
e = lambda s: html.escape(str(s or ""))
kids, rby, vby, lby = (collections.defaultdict(list) for _ in range(4))
for t in T: kids[t["parent"]].append(t)
for r in Rs: rby[r["topic"]].append(r)
for v in Vs: vby[v["topic"]].append(v)
for l in L: lby[l["result"]].append(l); lby[l["value"]].append(l)
REM = collections.defaultdict(list)
for x in rd("remarks.csv"): REM[x["node"]].append(x)
def remarks(i):
    return "".join(f"<p class=r>{e(x['text'])} <span class=p>({e(x['author'])}, {e(x['date'])})</span></p>" for x in REM[i])
def fields(row, skip=("id", "topic")):
    return "".join(f"<dt>{e(k.replace('_', ' '))}</dt><dd>{e(v)}</dd>" for k, v in row.items() if k not in skip and v)
RT = {r["id"]: r["statement"] for r in Rs}; VT = {v["id"]: v["description"] for v in Vs}
def link(l):
    check = V / "deep" / f"{l['id']}.check.md"
    extra = f"<details><summary>check note</summary><pre>{e(check.read_text())}</pre></details>" if check.exists() else ""
    return (f"<details class=link><summary>link {e(l['id'])} [{e(l['grade'])}]: {e(l['target'])}</summary>{remarks(l['id'])}<dl>"
            f"<dt>result {e(l['result'])}</dt><dd>{e(RT.get(l['result']))}</dd><dt>value {e(l['value'])}</dt><dd>{e(VT.get(l['value']))}</dd>"
            f"{fields(l, ('id', 'result', 'value', 'target'))}</dl>{extra}</details>")
def nl(n): return f"{n} link" + ("" if n == 1 else "s")
def leaf(kind, row, text):
    ls = lby[row["id"]]
    tag = f" [{e(row['tags'])}]" if row.get("tags") else ""
    cnt = f" <span class=p>{nl(len(ls))}</span>" if ls else ""
    return f"<details><summary>{kind} {e(row['id'])}{tag}: {e(text)}{cnt}</summary>{remarks(row['id'])}<dl>{fields(row)}</dl>{''.join(link(l) for l in ls)}</details>"
def linkset(t):
    """ids of links touching any leaf in or below this topic"""
    out = {l["id"] for x in rby[t["id"]] + vby[t["id"]] for l in lby[x["id"]]}
    for k in kids[t["id"]]: out |= linkset(k)
    return out
MARK = {"imported": "○", "queued": "○", "open": "◔", "visited": "◑", "saturated": "●", "dropped": "✕"}
WORD = {"imported": "not visited", "queued": "not visited", "open": "visit in progress", "visited": "visited", "saturated": "done", "dropped": "dropped"}
def subtotal(t):
    """result leaves, value leaves, topics below, topics below that are visited or done, sources read"""
    r, v, n, d, s = len(rby[t["id"]]), len(vby[t["id"]]), 0, 0, int(t["sources_read"] or 0)
    for k in kids[t["id"]]:
        a, b, c, f, g = subtotal(k)
        r += a; v += b; s += g
        if k["status"] != "dropped": n += c + 1; d += f + (k["status"] in ("visited", "saturated"))
    return r, v, n, d, s
def passes(i):
    """subfield-level passes recorded as note files: (value passes, result passes)"""
    return sum((V / "notes" / f"{i}.{x}.md").exists() for x in ("value", "value2")), int((V / "notes" / f"{i}.result.md").exists())
def topic(t):
    r, v, n, d, s = subtotal(t)
    pv, pr = passes(t["id"])
    if pv or pr:
        mark = "◑"
        prog = " · ".join(x for x in (f"value pass ×{pv}" if pv > 1 else "value pass" if pv else "", "result pass" if pr else "") if x)
        if d: prog += f" · {d}/{n} topics visited"
    elif kids[t["id"]]:
        sub = [k for k in kids[t["id"]] if k["status"] != "dropped"]
        done = sum(1 for k in sub if any(passes(k["id"])))
        mark = "●" if d == n else "◑" if d or done else "○"
        prog = f"{done}/{len(sub)} subfields with a pass" if t["depth"] == "1" else f"{d}/{n} topics visited"
    else:
        mark, prog = MARK[t["status"]], WORD[t["status"]]
    if REM[t["id"]]: prog = f"{len(REM[t['id']])} remarks · " + prog
    tag = f" [{e(t['tags'])}]" if t.get("tags") else ""
    head = f"{mark} {e(t['id'])}: {e(t['topic'])}{tag} <span class=p>{prog} · {s} sources · {v} value · {r} result · {nl(len(linkset(t)))}</span>"
    body = remarks(t["id"]) + f"<dl>{fields(t, ('id', 'parent', 'topic', 'depth', 'status', 'result_leaves', 'value_leaves'))}</dl>"
    for suffix, name in (("", "note file"), (".value", "value pass note"), (".value2", "value pass note, round 2"), (".result", "result pass note")):
        note = V / "notes" / f"{t['id']}{suffix}.md"
        if note.exists(): body += f"<details><summary>{name}</summary><pre>{e(note.read_text())}</pre></details>"
    body += "".join(leaf("value", x, x["description"]) for x in vby[t["id"]])
    body += "".join(leaf("result", x, x["statement"]) for x in rby[t["id"]])
    body += "".join(topic(k) for k in kids[t["id"]])
    return f"<details><summary>{head}</summary>{body}</details>"
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Topic tree</title><style>
body{{font:14px/1.45 system-ui,sans-serif;max-width:1000px;margin:16px auto;padding:0 12px;color-scheme:light dark}}
details{{margin-left:16px}} body>details{{margin-left:0}} summary{{cursor:pointer;padding:2px 0}}
dl{{margin:2px 0 6px 16px;display:grid;grid-template-columns:max-content 1fr;gap:1px 10px}} dt{{opacity:.6}} dd{{margin:0}}
.p,body>p{{opacity:.6}} p.r{{margin:3px 0 3px 16px;border-left:2px solid;padding-left:8px}} details.link{{border-left:2px solid;padding-left:8px}} pre{{white-space:pre-wrap;margin-left:16px}}
</style></head><body>
<p>○ not visited · ◔ visit in progress · ◑ visited, had a pass, or partly covered below · ● done · ✕ dropped. Counts include everything below a topic. A link is counted under the topic of its result and under the topic of its value, and is shown inside both leaves.</p>
<details open><summary>Remarks on the whole search ({len(REM["ROOT"])})</summary>{remarks("ROOT")}</details>
{"".join(topic(g) for g in kids[""])}
</body></html>"""
(V / "viewer.html").write_text(page)
print("wrote", V / "viewer.html", f"({len(page)//1024} KB)")
