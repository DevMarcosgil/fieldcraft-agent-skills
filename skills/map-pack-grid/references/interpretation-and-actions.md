# Interpretation, actions, and the report format

Companion to `../SKILL.md`. The grid produces numbers; this file turns them into a verdict and one next move.

## The four headline metrics

Compute all four, every run, in this order:

1. **Top-3 presence %** — points where the business is #1–#3 ÷ total points. The top 3 is what a phone shows before any scrolling; it's the pack that gets the calls.
2. **Top-10 presence %** — points in the top 10 ÷ total. Separates "close" from "absent".
3. **Mean rank** — averaged over points where the business was found (state the found-count beside it; a mean over 3 of 25 points is a different animal from a mean over 25 of 25).
4. **Not-found count** — points where the business is outside the depth (top 20 standard).

## The five patterns — and what each one means

### 1. Invisible everywhere — 0% top-3, found nowhere (or nearly)

*Evidence: your business, your service area, 5×5 — 0 of 25 cells for both "roof repair" and "roofing contractor", Nov 30 (runs #13/#14) and a fresh grid Dec 14. Same business held your review count and a your rating by Dec 15.*

Reading: at small review counts, invisibility is usually **eligibility, not popularity**. Competitor A held 9–14 of those same 25 cells with the same your review count your business then had — the difference was profile completeness, not the count. Competitor B, the complete incumbent, held 25/25 and 22/25.

First lever: **GBP completeness** (`GBP doctrine reference` / `gbp-optimize`) — primary category, full service list with descriptions, photos, hours, booking link, replies. Then review velocity. Do not buy citations or pages first; an incomplete profile wastes both.

### 2. Close everywhere, winning nowhere — found at most points, top-3 at none

*Evidence: a prospect business & Heating, your service area, 3×3 — ranks #6, #6, #7, #7, #7, #8, #8, #8, #9. Top-3 presence 0/9. 4.0★, 18 reviews, no website on the listing, while the top-3 holders sat at 605–850 reviews and 4.8–5.0★.*

Reading: the market has already decided this business is *relevant* — it's on the board at every point — but the trust signals (reviews, rating, website) rank it below the fold. This is the **scroll-close pattern**: the gap is setup, and it's demonstrable live to the owner with their own numbers.

First lever: **review velocity + profile setup together** (the fix is the whole trust stack: review flow behind finished jobs, rating recovery through volume, website attached). Run via `review-engine` and the GBP workflow; re-grid monthly to prove movement.

### 3. Winning in a pocket — top-3 at some points, absent at others

*Evidence: a prospect Plumbing, 37 reviews, took a top-3 slot at the northeast and south points of the your service area grid while the three incumbents held the rest.*

Reading: proximity and local signals beat raw review count in parts of town. A pocket means the cell is **winnable geography-first**: expand from the pocket (reviews from jobs in the weak zones, service pages for those areas) rather than fighting the strongest incumbent at the center.

### 4. Locked pack — incumbents beyond reach

*Evidence: your service area septic installation — the pack is owned by large plumbers at 388–5,745 reviews, whatever the point.*

Reading: no honest lever moves this grid on a small operator's timeline. The verdict is strategic, not tactical: **feed the category or flank it** (rural counties where the installer field is thin; referral to a partner) — a `market-dominance` call. Say so in the report instead of prescribing a reviews push that arithmetic refutes.

### 5. Soft pack — leaders weak across the grid

*Evidence: your service area excavation, Dec 15 inventory pulls — top results at 1–23 reviews, several with no website at all.*

Reading: the cell is open. A new entrant with a real site + a complete GBP + 15–25 reviews is competitive fast. Verdict: flag as a **BUILD cell** in the dominance plan — this is the cheapest pack entry the method finds, and it's found by pulling grids/packs on cells *before* building anything for them.

## The action layer, in lever order

| Lever | When it's the one | Owner skill |
|---|---|---|
| Review velocity | Mean rank stuck mid-pack; count far below the top-3 holders at the same points | `review-engine` |
| GBP completeness | 0% presence, or a same-count competitor holds cells you don't (the Competitor A tell) | `GBP doctrine reference` + `gbp-optimize` |
| Citations / NAP | Profile complete, reviews moving, grid static — the entity layer is thin or inconsistent | `AEO playbook` (citations) + `local-website-growth` |
| Site + micro-pages | No website on the listing (also forfeits all web results), or weak zones map to missing service × town pages | `AEO playbook` (site standard) |

**One lever per cycle.** The monthly re-grid attributes movement to the lever pulled. Two levers in one cycle = an uninterpretable grid and a scorecard that flatters whoever reports it.

## Report format

File: `[local path] Sections, in order:

1. **Header block** — business, keyword, center (label + coordinates), grid size × spacing, depth, date of pull, itemized cost.
2. **Per-point table** — point label, target rank, top-3 holders (name · ★ · reviews).
3. **Headline metrics** — top-3 %, top-10 %, mean rank (with found-count), not-found count. On a re-grid, the same four from the prior run beside them, deltas marked.
4. **Incumbents summary** — who holds the top 3 across the grid and how concentrated it is (e.g. "same three at 8 of 9 points").
5. **Verdict** — one sentence naming the pattern (invisible / close / pocket / locked / soft) and the evidence for it.
6. **The one lever** — the single next action, its owner skill, and when the re-grid that judges it runs.
7. **Honest limits** — the block below, verbatim in substance.

### Honest limits (include in every report)

- Rankings move day to day; this is a snapshot dated in the header, re-measurable on the same frozen grid at any time.
- The grid samples the service area at the stated points and spacing — it is not every street, and edge neighborhoods can differ.
- The data comes from a provider's Maps measurement, not from Google directly; treat small rank differences (±1–2) as noise, patterns across points as signal.
- No click-share claim is made for any position: nobody outside Google knows what a position is worth in clicks, and this report doesn't pretend to.

## Feeding the scorecard

The four headline metrics go into the brand's dominance baseline (`AEO playbook` measurement step) and the cell scorecard in `market-dominance`: top-3 presence % is the cell's pack score. A cell's kill/expand decision never rests on one grid — it rests on the baseline grid, the lever pulled, and the re-grid that judged it.
