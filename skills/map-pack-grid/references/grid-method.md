# Grid method — designing, pulling, and recording a map-pack grid

Companion to `../SKILL.md`. The `seo-data-api` skill owns endpoint mechanics (request shape, auth, costing rails) — this file owns the grid: geometry, inputs, and what gets written down.

## Inputs — fix all six before the first pull

| Input | Rule | Worked examples |
|---|---|---|
| Business | The GBP/listing exactly as it appears in Maps (name variants noted) | a prospect business & Heating; Your Business |
| Keyword | ONE money keyword per grid — the buyer's words, trade + town. Brand-name keywords measure nothing (the business ranks #1 for its own name or the listing is broken — a different check) | "plumber richmond ky" · "roof repair" / "roofing contractor" (your service area) |
| Center | The business's real location for a home-market grid; the service-area centroid for a winnability grid on a cell the business doesn't sit in. Record the coordinates used | your service area center (scroll-close sample); your business's your service area service area |
| Size | 3×3 starter (prospect samples, small towns, first look) · 5×5 standard (home-market tracking, monthly cadence) | 3×3 a prospect · 5×5 your business (runs #13/#14, Nov 30; fresh grid Dec 14) |
| Spacing | By market density — see below. Frozen once chosen | ~2.5 km, your service area 3×3 |
| Depth | Top 20 per point, standard. Shallower hides the "close but not winning" pattern; deeper costs more and reads no better | Top-20 in both worked examples |

## Spacing by market density

- **Compact town / small city** (your service area-scale): ~2.5 km between points. A 3×3 spans ~5 km across — the whole trade area a homeowner actually shops.
- **Spread metro** (your service area-scale): widen so the 5×5 covers the real service area rather than five near-identical downtown points; expect roughly double the small-town spacing, and say what you chose in the report.
- **Rural county:** spacing follows the population, not the map — points on the towns and crossroads where searchers actually are beats a geometrically perfect grid over empty fields.
- The test: if two adjacent points would plausibly return the same pack because they're the same neighborhood, spacing is too tight. If edge points are outside the area the business would drive to, it's too wide.

## The pull

- One SEO data API Google Maps **live** call per point: `serp/google/maps/live/advanced` with the keyword and the point's `location_coordinate` (mechanics, body shape, and the array-wrapping rule: `seo-data-api` skill).
- **Route: server-side.** Credentials live in the server-side secret store; local copies of the caller are redacted. If a guide describes working local secrets, treat the server route as authoritative and flag the conflict if it ever matters to a run.
- Live, not queued: a grid is an interactive, same-moment measurement — the points must be comparable to each other, which a queue's staggered returns weaken. Cost is small enough that Live's premium doesn't bite (see below).
- Write the raw response per point to a file; read back the slices you need. Never dump raw responses into context.
- Check the balance before a multi-grid day, not before a single grid — a 25-point grid costs about a nickel.

## Cost — observed, dated, re-verify before bulk

| Observation | Figure |
|---|---|
| Per Maps live pull | ≈ **[amount]** (Dec 15, 2026) |
| 9-point grid (3×3) | ≈ [amount] in grid pulls |
| 25-point grid (5×5) | ≈ [amount] in grid pulls |
| Inventory run, Dec 15 | 6 pulls itemized at **[amount]** |
| Scroll-close sample, Dec 15 | 11 live calls (1 field scan + 9-point grid + 1 mobile SERP) itemized at **[amount]** |

Itemize every run's cost in its report. Caution from the sample: the shared account's balance moved [amount] in the same window those [amount] of calls ran — other fleet activity shares the account, so **itemized call cost is the reportable figure, never the balance delta**.

## Recording — per point, every time

For each point, write down:

1. Point label (center / compass position — the sample's Downtown, West, Northwest… reads better in a report than raw coordinates; keep the coordinates in the run file too).
2. Target business's rank, or `not in top 20`.
3. The top-3 businesses at that point, with star rating and review count each.

The top-3 capture is not optional bookkeeping: it's how the report can say "the same three hold the top 3 at 8 of 9 points" (concentration = a hard pack) vs "a 37-review shop cracks the top 3 at 2 points" (a winnable pocket) — the two readings lead to opposite advice.

## Freezing the grid

A grid used for tracking is a fixed instrument: keyword, center coordinates, size, spacing, depth — all recorded in the baseline report and reused verbatim on every re-grid. If the business moves or the service area genuinely changes, start a NEW baseline and say so; never quietly re-center and compare against the old numbers.
