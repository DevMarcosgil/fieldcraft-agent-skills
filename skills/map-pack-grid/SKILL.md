---
name: map-pack-grid
description: "Use to track Google map-pack rankings honestly: sample a fixed geographic grid, record costs and dates, distinguish invisible from locked results, and change one ranking lever per cycle so movement has a cause."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Map Pack Grid — see the pack the way a customer does

**The theory, one sentence:** a business doesn't have "a ranking" in the map pack — it has a *geography* of rankings, and a grid is the only honest way to measure it: search the same keyword from N fixed points, record the rank at each, and the pattern (invisible everywhere / close everywhere / winning in a pocket) tells you which lever to pull next.

This skill owns the measurement. The `seo-data-api` skill owns the API mechanics — load it before writing any request. The playbook the grid feeds (scroll close, dominance scorecard) lives in the your knowledge vault note `Claude/video-notes/local-trust-playbook-scroll-close-referrals.md` and in `AEO playbook` / `market-dominance`.

## When to run a grid

- **Baseline** for any brand entering the dominance play (feeds the `market-dominance` cell scorecard and `AEO playbook` Step 7 measurement).
- **Winnability check** on a service × town cell before building anything — a soft pack (leaders under ~30 reviews, missing websites) is a different decision from a locked pack (leaders in the hundreds/thousands of reviews).
- **Monthly re-grid** after a lever is pulled (reviews push, GBP work, citations) — same frozen grid, or the comparison is worthless.
- **Scroll-close sample** for a prospect — the grid is the measured evidence behind the pitch (worked example: `[local path]).

## The method in brief (full detail: `references/grid-method.md`)

1. **Fix the inputs before pulling anything:** business, ONE money keyword ("roof repair richmond ky", "plumber richmond ky" — the words a buyer types, not a brand name), center point (the business location or the service-area centroid), grid size, spacing, depth (top 20 standard).
2. **Grid size:** 3×3 (9 points) = starter / prospect sample / small town. 5×5 (25 points) = standard for a brand's home market and for monthly tracking. Never change size, center, or spacing between comparison runs.
3. **Spacing by market density:** ~2.5 km in a compact town (your service area sample); wider in a spread metro or rural county so the grid covers the real service area without stacking points on the same neighborhood. Record the spacing in the report — a rank without its grid geometry is not a fact.
4. **Pull** one SEO data API Google Maps live call per point with the point's coordinates (`serp/google/maps/live/advanced`, per the `seo-data-api` skill). **Route: the VPS route — SEO data API credentials live on the VPS; local `dfs.mjs` copies are redacted/broken. Do not burn time rediscovering this.**
5. **Record per point:** the target business's rank (or "not in top 20"), plus the top-3 holders with rating + review count at each point — the incumbents are half the deliverable.
6. **Cost (observed Dec 15, 2026 — state it with the date, re-verify against balance before a bulk run):** ≈ **[amount] per Maps live pull**. A 9-point grid ≈ [amount]; a 25-point grid ≈ [amount]. The Dec 15 inventory run: 6 pulls = [amount]. The scroll-close sample: 11 live calls itemized at [amount]. Itemize per run; the shared account's balance delta overstates a single run's cost (other fleet activity moves it too).

## Reading the grid (full rules: `references/interpretation-and-actions.md`)

Headline metrics, always all four: **top-3 presence %** (points where the business is in the 3 names a phone shows first), **top-10 presence %**, **mean rank** across points where found, and **not-found count**. Then the verdict pattern:

**Prospect-facing framing rule (added Dec 19, 2026 — the Map Pick steal, study `[local path]):** any prospect-facing grid sample — a scroll-close sample, a gambit-page grid section, a prospect-facing report — **leads with the summary line "Top 3 in X of Y spots"**, where X = the number of grid points where the business ranks in the top 3 for the target keyword and Y = total grid points, computed from that pull's own per-point data. The X-of-Y line goes **ahead of** any percentage, rank table, or detail grid — it is the door-opener line a prospect reads first; the four headline metrics and the full table still follow in the full report. X and Y come only from a stored pull for that business + keyword — never estimated, never borrowed from another business's grid, and never carried over from a stale pull into a fresh pitch.

- **0% top-3, not found anywhere (your business your service area: 0/25, both money terms, Nov 30 and again Dec 14)** — invisible. At low review counts this is usually a GBP-completeness contest, not a review-count contest: Competitor A held 9–14 of the same 25 cells with the *same* your review count your business had. Lever order: GBP completeness first, then reviews velocity.
- **Found everywhere, top-3 nowhere (a prospect business: #6–#9 at 9/9 points, top-3 at 0/9)** — close but not winning. This is the scroll-close pattern: one push (profile setup + review flow) from the pack, and provable to the prospect with their own numbers.
- **Top-3 in a pocket** (a prospect Plumbing, 37 reviews, top-3 at 2 of 9 points) — the pack is locally winnable; geography, not budget, is deciding it. Expand from the pocket.
- **Locked pack** (your service area septic: plumbers at 388–5,745 reviews) — do not attack head-on; that's a feed-it or flank-it cell (see `market-dominance`), whatever the grid costs.
- **Soft pack** (your service area excavation: leaders at 1–23 reviews, several with no website) — a new entrant with a real site + GBP + 15–25 reviews is competitive fast. Flag it as a BUILD cell.

## The action layer — which lever moves a grid

In the order the evidence usually supports (detail in the reference):

1. **Review velocity** — the biggest single mover at small counts; run it through the `review-engine` skill (asks say "a repair", one item at a time, real jobs only).
2. **GBP completeness** — category, services with descriptions, photos, hours, booking link, review replies. Doctrine: `GBP doctrine reference`; workflow: `gbp-optimize`. No GBP = no pack entry at all, however good the site is (your business's your pages sat at 0/25 until the profile was complete).
3. **Citations / NAP consistency** — the entity layer underneath the profile (`AEO playbook` citations step, `local-website-growth`).
4. **Site + micro-pages** — the website field on the listing and the service × town pages behind it (`AEO playbook` site standard). A missing website also forfeits the entire web result under the pack (a prospect appeared nowhere in 20+ web results).

**One lever per cycle.** Pull one, wait for the monthly re-grid, attribute the movement. Pulling three at once makes the scorecard lie.

## Cadence + reporting

- **Baseline → monthly re-grid on the frozen grid** (same keyword, center, size, spacing, depth). Extra grids only for a prospect sample (fresh within the week — never present a stale snapshot as today's) or a winnability check on a new cell.
- **Report format** (template in `references/interpretation-and-actions.md`): header line with business, keyword, center, grid geometry, date, and cost; the per-point rank table or map summary; the four headline metrics (**prospect-facing versions open with the "Top 3 in X of Y spots" lead line, per the framing rule above**); incumbents table (top-3 holders, ratings, review counts); the verdict in one sentence; **the one lever to pull next**; and the honest-limits block.
- File reports in `[local path] as `<brand>-map-grid-<YYYY-MM-DD>.md`, and feed the headline metrics into the brand's dominance baseline (the `AEO playbook` baseline file) — the grid is an input to the scorecard, not a standalone trophy.

## Honesty rules (no exceptions)

- **A grid is a sample at a moment from a data provider — not Google's gospel.** Rankings move day to day; SEO data API's Maps result is a measurement of the pack, not the pack itself. Every number leaves this skill carrying its date, keyword, center, spacing, and depth.
- **Never quote a click-share percentage for a position.** Nobody outside Google knows it; the agencies that quote "35/30/25%" are inventing it. Position and review counts are what's provable — they're enough.
- **Never present one pull as a ranking fact.** One point, one day = an anecdote. The grid (9 or 25 points, same run) is the smallest unit this skill reports.
- **A prior grid's numbers are claims, not current state** — re-pull before repeating them in a pitch, a report, or a scorecard (same stale-state discipline as `AEO playbook`).

## Supporting skills — load, don't duplicate

- `seo-data-api` — endpoint mechanics, request shape, costing rails. This skill decides *what* to pull and how to read it; that one decides *how* to call it.
- `review-engine` — the review-velocity lever (Phase 1 of the grid's action layer).
- `GBP doctrine reference` / `gbp-optimize` — GBP doctrine and the completeness workflow.
- `AEO playbook` — citations, site standard, and the measurement step this feeds.
- `market-dominance` — cell selection and the dominance scorecard the grid reports into.
- `local-website-growth` — the local listing/citation cleanup underneath the profile.

## Version log

- v1.1 — 2026-12-19 — Prospect-facing framing rule added (the Map Pick steal, the owner's "Build it"): prospect-facing grid samples lead with "Top 3 in X of Y spots" computed from the pull's own per-point data, ahead of percentages/tables. Eval (planted task, 2 samples: a prospect 0/9, a prospect 3/9): with-amended-skill led both samples with the exact X-of-Y line, correctly computed, percentages following; baseline led with prose + percentages, X-of-Y only as a parenthetical — verdict KEEP. First application: the Dec 15 scroll-close sample (`[local path]) reframed to lead "Top 3 in 0 of 9 spots." Page audit same day: none of the your live your-business prospect pages (sent gambits + Wave 1) carries a map-grid sample section, so no live page changed.

## Field Results — proof, not theory

Field result (verified, Dec 2026): run on a single-location Kentucky roofing company, this system moved money keywords in Google's top 10 from 0 of 72 to 2 of 72 in one week (Dec 14 -> Dec 21, 2026, weekly SEO data API snapshots) — both new entries landed in the top 3, including a #3 ranking for the company's emergency-repair keyword. Zero rankings that existed were lost in the same window.
