# Ownership Prism

**Decision:** Which identified people cross an illustrative ownership review threshold, and how much does the answer depend on stale evidence? A routed 25% stake cannot be interpreted without looking at its direct and indirect legs, graph end points and evidence age.

At a 75-day evidence limit, the synthetic population averaged **53.07% current identified ownership**, **44.00% stale identified ownership**, **1.96% unidentified**, and **0.98% cyclic** per organisation-period (independently rounded). These outcomes describe a synthetic stress fixture, not KYC performance, regulatory cutoffs or workplace results.

[Interactive demo](https://rydham-ops-dec17.vercel.app/ownership-lookthrough-review/) · [Recursive SQL](lookthrough.sql) · [Full audit](full-audit.json)

![Ownership diagram showing direct and holding-company paths](preview.svg)

## Method and scale
- Seed 17041; 60,000 fictional organisations × 20 periods × 5 economically linked directed edges = 6,000,000 edge-period facts. Grain is organisation × period × source × destination. Entity identifiers are local to one organisation and nodes 2–4 represent distinct fictional people.
- Direct allocations total 100%; indirect shares multiply along the branch and are added to the person’s direct ownership. Integer basis-point shares are exact because generated percentages are whole percentage points. Route age is the oldest evidence on its path. Node 5 represents an unidentified terminal and node 0 on a return path is cyclic.
- SQLite CTE traverses the branch; a separately expressed direct Python decomposition reconciles every output group for every organisation-period. Original totals are conserved including unresolved ownership. SQLite's observed plan uses the composite index during recursive lookup; setup scan and temporary group B-tree remain. No speedup is claimed.
- The demo derives from the shipped 24-organisation × 20-period sample. It lets you change the organisation, snapshot period, freshness limit, review threshold and stale inclusion. The current-only and stale-inclusive columns are sensitivity views, not confidence intervals. Cycle and unknown paths are held and not allocated to anyone.
- This purposely bounded graph fixture models one intermediate holding layer, not arbitrary nesting, economic control, jurisdiction-specific definitions or regulatory decisions. Inputs and examples are synthetic and use no employer or customer data.

## Reproduce
Python 3 standard library only for the analytical audit. Run `python3 tests.py` for unit checks and `python3 audit.py > full-audit.json` for the full reconciliation. Regenerate the sample with `python3 sample.py`. Open `index.html` directly or use `python3 -m http.server 8000`. If Playwright and Chromium are available, run `node browser-check.cjs`; optional argument is the public URL.

## Technical skills and evidence
| Demonstrated skill | Evidence |
|---|---|
| Recursive SQL and query plans | `lookthrough.sql`, actual EXPLAIN in `full-audit.json` |
| Python deterministic simulation and cross-validation | `audit.py`, `tests.py` |
| KYC evidence and control design | Explicit stale, unknown and cycle categories; comparative review policy |
| Accessible scenario analytics | `index.html`: labeled controls, progress summaries, exact chart values and CSV |
