# Raw taxonomies

Retrieved 25 November 2026, each from its publisher, saved unmodified. Counts are of the raw file; `stage1/nodes.csv` lists the levels the spec asks for (section 5) and is generated from these files by `stage1/build_nodes.py` (run from the repository root).

| File | Source URL | Raw node count | Rows in `nodes.csv` |
|---|---|---|---|
| `msc2020.csv` | https://msc2020.org/MSC_2020.csv | 6,603 codes: 63 two-digit, 534 three-digit, 6,006 five-character | 63 two-digit; 451 three-digit (the 83 under the 11 excluded two-digit classes are not listed) |
| `acm_ccs2012.xml` | https://dl.acm.org/pb-assets/dl_ccs/acm_ccs2012-1626988337597.xml | 2,113 concepts: 13 top, 84 second level, 543 third level | 13 top; 84 second; 216 third (children of the in-scope second-level classes with eight or more children) |
| `arxiv_category_taxonomy.html` | https://arxiv.org/category_taxonomy | 155 categories | 155 |
| `berkeley_EECS-2006-183.pdf` | https://www2.eecs.berkeley.edu/Pubs/TechRpts/2006/EECS-2006-183.pdf | 13 dwarfs (pp. 11–12 and 16) | 13 |

## Not retrieved

| Taxonomy | URL tried | Result |
|---|---|---|
| IEEE technical societies | https://www.ieee.org/communities/societies/index.html | HTTP 202 with an empty body to an automated fetch |
| SIAM activity groups | https://www.siam.org/get-involved/connect-with-a-community/activity-groups/ | HTTP 403 to an automated fetch |

Both are placeholder rows in `nodes.csv` with disposition `not retrieved`. Saving each page from a browser into this directory is enough to add them.

The regulated simulation domains (aerospace certification, medical devices, nuclear licensing, automotive) are the four names given in the spec; no publisher list stands behind them.

## Spec-defined demand lists (added 25 November 2026)

Two further demand-side lists have no publisher either. They were drafted by the coordinating model, from its own judgment of where computation and design spending is large and of which classes of software run at very large scale, after the first consolidation showed that the academic taxonomies miss these. They are an exception to the retrieval rule (spec section 5) and make no claim to be complete. The source of truth is the two lists in `stage1/build_nodes.py`; the rows are `IND:01` to `IND:18` and `INF:01` to `INF:14` in `nodes.csv`.

- **Compute- and design-heavy industries (`IND`, 18 nodes):** grid operation and power markets; logistics and supply chains; airline, rail and transit scheduling; semiconductor manufacturing; chip design; batteries; drug discovery; chemical process engineering and catalysis; combustion, engines and turbomachinery; oil, gas and subsurface; telecommunications; finance and insurance; medical imaging; robotics; cloud and datacentre operations; AI training and inference; structural and civil engineering; manufacturing and process control.
- **Deployed software infrastructure (`INF`, 14 nodes):** database engines; storage systems; consensus and replication; network protocols and congestion control; compilers; numerical libraries; schedulers and allocators; compression and codecs; geometry and CAD kernels; optimisation and constraint solvers; machine-learning frameworks; caching and content delivery; hardware arithmetic and cell libraries; concurrent data structures.

To do: check both lists against a published classification (IEEE societies, SIAM activity groups, or an industry classification such as NAICS) once one is retrieved, and add nodes that leads agents report as missing.

## Notes

- ACM depth is the shortest path from a top concept; the scheme lets a concept sit under more than one parent.
- The Berkeley report lists dwarf 7 as "Monte Carlo" on p. 12 and as "MapReduce" in its summary on p. 20.
