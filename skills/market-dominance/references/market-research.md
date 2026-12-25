# Layer 1 — Market research: is this cell worth winning?

**Job of this layer:** turn "we should go after X in Y" into a sized, sourced verdict — before any site, offer, or dollar is built on it. Instruments: `seo-data-api` (volumes, CPCs, SERP/pack pulls, Maps grid), `firecrawl` (competitor surfaces), your CRM's own keyword/competitor tracking once a project exists. The competitor *archaeology* method (schema/llms.txt/backlink dissection) lives in `AEO playbook/references/competitor-and-ads.md` — this layer owns the *market* math, that one owns the *rival* dissection.

## Framework 1 — Cell sizing (demand × ticket × frequency)

**The idea (3 lines):** A cell's prize = monthly searches for the service in the town × realistic capture share × average ticket × jobs per customer over time. Search volume is demand *expressed*, not demand itself — multiply by ticket before comparing cells, because 320 searches for a [amount]K remodel out-earn 3,000 searches for a [amount] repair. CPC is the market's own price tag on a customer: a [amount] click means rivals profitably pay ~[amount] for a chance at that job.

**The worksheet:**
| Input | Source | Notes |
|---|---|---|
| Monthly searches (service × town + near variants) | SEO data API keyword data | Sum the cluster, not one phrase |
| CPC | SEO data API | The demand price signal; also your paid-acquisition ceiling input (Layer 3) |
| Average ticket | His rate card / your CRM board actuals | His numbers beat industry blogs; label any outside figure as outside |
| Capture share if won | Judgment, stated as a range | Pack #1–3 + AI answers ≠ all of it; 10–25% of expressed demand is a sane planning band for a won cell |
| Frequency / repeat | Service nature | Gutters recur; a roof mostly doesn't — repeat value lives in referrals (Layer 7), say so |

**Verdict line (required):** "Cell ≈ $A–$B/yr at a won position, source: <pull, date>." No verdict line, no beachhead discussion.

**Fleet example:** [Your Company], Dec 15 inventory — "bathroom remodel your service area" ≈ 320 vol/mo, [amount] CPC, LOW ad competition. Even at the bottom of the capture band that cell out-prizes most of his other shell domains combined — which is why it got the migration + gambit order and the deck/masonry shells didn't.

## Framework 2 — The soft-pack test (supply softness)

**The idea (3 lines):** Demand tells you the prize; the map pack tells you the price of taking it. A pack led by businesses with few reviews, no website, or a wrong category is soft — winnable with a real GBP, review velocity, and an entity layer. A pack anchored by entrenched, high-review operators is a siege — price it like one or don't start it.

**The test (per cell, one pass):**
1. Pull the local pack / Maps grid for the cell's head terms (`seo-data-api` Maps + the grid method in the second-brain notes).
2. Record for the top 5: review count, rating, has-website?, primary category right?, photos present?
3. Score: leader reviews **< 50** and any top-3 slot with no website or a broken presence → **soft**. Leader **> 300** reviews with a real site and correct category → **hard**. Between → contested; the tiebreaker is review *velocity* (are they still gaining, or is the count a fossil?).

**Fleet examples (Dec 15, 2026):** your service area excavation — leaders at 1–23 reviews, several with no website: the softest commercial pack in his fleet, and the reason [Your Company] aims there. your service area septic — leaders at 388–5,745 reviews (plumbers): a feed/referral category, never a beachhead. Blue Grass Plumbing (scroll-close sample) — ranked #6–#9 at 9/9 grid points but top-3 at 0/9, 4.0★/18 reviews, no website: visible-but-unowned — the exact profile of a cell a disciplined entrant takes.

## Framework  *ocean diagnosis per cell)

**The idea (3 lines):** Red ocean = rivals compete on the same factors (price, speed, "quality") and the pack is a knife fight. Blue ocean = you compete where rivals aren't: an unclaimed buyer, an unclaimed promise, or an unclaimed channel (AI answers in Dec 2025-era local search are one). Diagnose **per cell**, never per industry — roofing is red in your service area repair and blue in your service area AI-consulting-for-roofers.

**The worksheet — value curve + ERRC for the cell:**
1. List the factors the cell's top 5 compete on (price, reviews, speed, warranty, financing, photos/proof, AI-answer presence, bilingual service…).
2. Plot roughly where each rival sits (high/low per factor — a table is fine).
3. Fill the ERRC grid for *your* entry: **Eliminate** (a factor rivals push that buyers don't value), **Reduce**, **Raise**, **Create** (a factor nobody offers — that's the blue water).
4. If the Create row is empty, it's a red-ocean entry: proceed only with a cost or velocity advantage you can name.

**Fleet example:** your CRM itself — the BYO-AI harness cell. Rivals (Jobber, ServiceTitan, Housecall Pro) compete on *their* AI; the Create row is "the customer's own AI, approval gates, a work log, flat per-workspace price" — the Dec 15 competitive check found no product matching that combination, and the incumbent who comes closest runs zero Google ads. Blue ocean, diagnosed from evidence, not vibes.

## Output of this layer

A one-page cell brief per candidate cell: sizing verdict line, soft-pack score with the top-5 table, ocean diagnosis with the ERRC grid, and a go / no-go / feed-it recommendation. Briefs live in `<your-workspace-path>` as `<brand>-cell-brief-<YYYY-MM-DD>.md`. Layer 2 consumes go-verdict briefs only.
