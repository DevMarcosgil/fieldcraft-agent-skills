# Meta frequency layer — the digital billboard inside a won cell

**What this is:** an execution add-on under Layer 6. Once a cell is won, geo-fenced Meta (Facebook/Instagram) ads run *inside that cell only* as a digital billboard — bought for repeated exposure, not for clicks. Source: Hunsaker / Home Service Accelerator ingest, Dec 23, 2026 (`shorts-ingest-2026-12-23-zAWtS34dYNw.md`). This file defines the layer; it does not unlock any spend (see the gate at the bottom).

## The one rule that defines it

This layer is **judged on frequency and call lift, never on attributed leads.** Cost-per-lead and ROAS are the wrong scoreboard and will kill a working layer at week two. The scoreboard is:

- **Frequency:** 7–11 touches per household inside the cell over the flight.
- **Lift:** organic + GBP call volume from the cell, trended against the pre-layer baseline (measurement below).

## Turn-on condition

The layer turns on only when **all** of these hold:

1. The cell is scored **won** on the Layer 8 scorecard (pack presence, review velocity, organic calls established).
2. A call baseline for the cell exists — at least one full measurement period of tracked calls *before* the layer starts. No baseline, no layer: lift would be unprovable.
3. the owner has approved the spend (gate below).

It is a sustain layer for a won cell, not an acquisition tool for an unwon one. It does not change Layer 6's Phase 9 lock: direct-response paid into an unwon cell is still renting the rival's moat.

## The fence

- Draw the fence on the **cell boundary** — the service × town cell as defined in Layer 2 — as a polygon of the neighborhoods/streets that make up the cell.
- **Never** a radius around the office, the shop, or the GBP pin. A radius spends on households outside the cell and dilutes the frequency inside it — the exact failure this layer exists to avoid.
- Households inside the fence only. When the cell expands (Layer 8 vote), the fence is redrawn to the new boundary — the layer never widens on its own.

## Creative

- Cell-real proof only: jobs done in that cell, reviews from that cell, the brand's trucks/signs the household already sees on its street (standing rule: verified proof only).
- The ad's job is recognition, not persuasion — the household should feel it has "seen these guys everywhere lately," because in the cell, it has (yard signs, A-frames, and this layer are one system — see the cell-saturation closeout in `review-engine`).

## Measurement

- **Baseline = the call-tracking checkpoint data.** For [Your Company]: the call-tracking line whose kill-switch review lands **Jan 20, 2027** — that checkpoint read is the baseline the first flight is judged against. For any brand: the tracked-call trend in the cell for the period immediately before the layer starts.
- **Method:** log weekly — impressions, reach, frequency (from Meta) and tracked organic + GBP calls from the cell (from call tracking / GBP). Compare the call trend to baseline; expect lift to lag the flight by weeks, not days.
- **Kill rule:** if frequency has held in the 7–11 band for one full flight (4–6 weeks) and the cell's organic + GBP call trend shows no lift over baseline, pause the layer and report it on the scorecard. Do not quietly extend, raise the budget, or re-judge it on attributed leads to save it.

## The gate — spend is the owner's

This skill **prepares** the layer: the fence, the creative set, the budget math, the measurement plan, the baseline read. **Launching a campaign, setting or changing a budget, or renewing a flight is ad spend, and ad spend is the owner's tap** — every time, per flight. Preparation is not approval, and a prior flight's approval does not carry to the next one.
