---
name: review-engine
description: "Use to turn completed work into review momentum: segment past customers, personalize each ask to the actual job, respect consent and platform rules, never gate reviews, and track replies and outcomes."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Review Engine — reactivation → review asks

**What it is:** Your Agency' flagship offer — **[your monthly price]** (set Dec 15, 2026; middle of the [your price band], anchored on LocalSync's [amount] DFY price). One product: text a business's *past* customers, in the owner's voice, and ask them for a Google review — plus the ongoing ask when new work finishes. It executes on **HighLevel** under the owner's scoped authorization (a standing exception to "GHL sending OFF," granted Dec 9, 2026 for this business only).

**Client zero is [Your Company]** — the system runs on the owner's own past customers first, and that run is the case study the offer sells from. Client zero's state, the proven batch, and the math live in `references/client-zero.md`.

**The model it comes from:** Kevin Patrick's Google-review agency (Koerner Office Ep. #356). The full source SOP — his scripts, outreach channels, time map, and the compliance layer he never mentions — is `<your-workspace-path>`. His dollar figures are self-reported and unverified; this skill runs **our** rules, not his claims. Where this skill and the SOP disagree, this skill wins (the SOP still shows price as undecided — it isn't; it's [your monthly price]).

## The hard rules — no exceptions, no batch is worth breaking one

1. **TCPA consent + opt-out.** Every recipient has a documented consent basis (the business's own customer relationship, sign-off recorded) before their number is loaded. Message 1 identifies the business and carries "Reply STOP to opt out." STOP is honored immediately and permanently, across all future batches for that brand. Quiet hours: 8 AM–9 PM recipient-local.
2. **NO review gating — ever.** The ask goes to *every* eligible past customer, identically. Never pre-screen for happy customers, never route by sentiment, never offer the review link only after a positive reply. This is Google's fake-engagement policy and the FTC's direction, and it's also the brand: ask everyone, publish everything.
3. **Exact copy approved by the owner before any send.** The full text of every message in a batch is shown to him and approved as written. Merge fields are the only variables. A wording change = a new approval.
4. **One item at a time.** Reviews are handled one customer at a time — present the item, ask what he wants with it, then move on. Never bundle a list of review decisions into one ask. (His correction, Dec 10, 2026.)
5. **The ask says "a repair," never "roof repair"** — and names the actual job done for that customer ("the gutter rehang," "the metal roof leak repair"). A generic ask is a failed ask. (For non-roofing brands, the same rule: the plain name of the job done, in the customer's words — see `references/new-brand.md`.)
6. **Channels are scoped.** His own businesses: sends go from **his phone** (published business number) — the proven Dec 9 route. HighLevel sending exists **only** under the scoped authorizations on record (this offer; the your service area outreach). Gmail sends raise an approval card and are attempted in a live turn with him. No other sending, ever, without a new scoped authorization.
7. **Small paced batches, his tap per batch.** A batch is a named, numbered set he approves as a set. Drip, never blast — a blast is a TCPA exposure and a reply flood (the model's own hard-learned lesson: ~600 replies in a day, one overwhelmed client).

## The run — seven stages

| # | Stage | Reference | Gate |
|---|---|---|---|
| 1 | **Intake** — brand, location, review link verified live, list source identified | `references/run-playbook.md` | none |
| 2 | **List prep** — pull past customers, dedupe, consent check, exclusions applied | `references/run-playbook.md` | none |
| 3 | **Copy** — personalize per customer from the real job record | `references/copy.md` | none (drafting) |
| 4 | **Approval** — exact batch copy + named batch list shown to the owner | `references/run-playbook.md` | **his tap, per batch** |
| 5 | **Send** — paced, one at a time, channel per rule 6 | `references/run-playbook.md` | covered by stage 4 |
| 6 | **Track** — sends, replies, STOPs, reviews landed, in the send log | `references/run-playbook.md` | none |
| 7 | **Report** — count before/after, velocity, next batch candidate named | `references/run-playbook.md` | none |

## Manual-first reactivation sprint — the front door (paid, by hand, before any automation)

Before a client's list ever enters the seven stages above, it can enter here. The sprint is database reactivation done **by hand** — a human writes and sends, a human handles replies, no AI, no automation platform — sold by Your Agency as a paid front-door engagement. The rule behind it (Deseno, HL Pro Tools — steal logged Dec 23, 2026): **you can't judge or build a good automation for a conversation you've never had.** The sprint is how the conversation gets had — and it funds itself while teaching exactly what the [your monthly price] engine's automation must say.

**Why it exists:** the seven-stage flow automates an ask. For a client whose list has never been worked, nobody yet knows which angle their customers answer. Automating an unproven angle just sends the wrong message at scale. The sprint proves the angle on a small slice of the list, with a human able to hear the reply and adjust, before any of it is systematized.

**Sprint shape:**

1. **List pull.** Same discipline as stage 2: the client's past customers, deduped, with the consent basis documented per rule 1 before a single message is written — a hand send is still a send, and TCPA does not care that a human typed it. STOP handling and quiet hours (rule 1) bind the sprint exactly as they bind a batch.
2. **Hand-written outreach sequence.** Short, personal, written per customer from the real job record — the same personalization standard as stage 3 copy, produced by a person one message at a time instead of a merge. Copy is approved before the first send (rule 3): for the client's own list, the client owner sees and approves the same exact wording the owner would.
3. **Reply handling by hand.** Every reply answered by the human running the sprint — questions, "who is this," the occasional complaint — in the business's voice. This is the research: the objections, the wording customers use for the work, the angle that makes them answer. Log the substance, not just the outcome.
4. **Review asks under the standing rules.** When a reply turns warm, the ask follows rules 2, 4, and 5 exactly: it goes to every eligible customer identically (**no gating**), it says **"a repair"** and names the actual job done, one customer at a time. A sprint that only asks the happy responders has broken the engine's core rule at its front door.

**Measurement — the sprint is judged on three numbers:** replies (and their rate against sends), reviews landed, and jobs booked from the reactivated list. All three are counted in the same send-log discipline as stage 6, so sprint results and engine results are comparable later.

**The automation gate — only proven angles graduate.** An angle (an opener, a framing, a sequence order) graduates into the seven-stage flow only when the sprint's numbers show it worked: real replies, real reviews, real bookings — not one lucky answer. What graduates becomes stage 3 copy candidates, still subject to stage 4 approval per batch. What didn't work stays a sprint note, not an automation. The client converts to the [your monthly price] engine to run the proven angles continuously; the sprint is the paid proof that they work.

**How it connects:** a sprint client who converts enters the seven stages at stage 1 with their list already prepped and their winning angles already evidenced — stages 2–3 start from the sprint's records instead of a cold pull. And the sprint is list-side only: the on-site half of the same discipline — asking at job completion, inside a target cell — is the cell-saturation closeout below, which the sprint never replaces.

## Cell-saturation closeout — the on-site companion (per completed job, inside a target cell)

The seven stages above work the *past*-customer list. This routine runs **on site, at job completion**, on every job inside a target cell — it is the physical half of winning the cell (the digital half is the Meta frequency layer in `market-dominance`). Source: Hunsaker ingest, Dec 23, 2026. It does not replace the reactivation flow, and the hard rules above bind it fully — above all **no gating**: the closeout runs identically on every completed in-cell job, never screened by how the job felt.

**Trigger:** the job's **cell tag in your CRM**. A completed job carrying a target-cell tag fires this routine; a job with no cell tag gets the normal post-job ask only. If the tag is missing on a job that was in a target cell, tag it at closeout — the tag is what makes cell density visible on the job map.

**The closeout — four steps, in order, before the truck leaves:**

1. **Yard sign.** Placed in the yard with the customer's agreement that it **stays until the next mow**. Ask on site, while the finished work is in front of them; a sign pulled the same evening is worth nothing.
2. **A-frame.** Out at the truck / street edge for the whole time on site — it works the street while the crew works the house, and comes back with the crew.
3. **The review ask.** On site, in person, under the standing rules: it says **"a repair,"** names the actual job just done for that customer, personalized — never a generic "leave us a review." One customer, one ask (rule 4). If the follow-up ask goes out as a text afterward, it runs through the seven stages like any other send — exact copy approved, paced, from the scoped channel. The on-site ask never becomes a shortcut around stage 4.
4. **Neighbor gift-card drop.** A gift card left with the immediate neighbors (door drop where nobody answers) — the street just watched the work happen; the drop lands while the truck and the sign are still the context.

**Logging:** each step is logged against the job in your CRM under its cell tag — sign placed (and the next-mow agreement), A-frame out, ask made, drops left (how many, which side of the street). A step that didn't happen is logged as not done, not skipped silently: the closeout record per job is how the cell's physical density gets counted on the scorecard, same as review velocity.

Compliance design (why the workflow is shaped the way it is): `references/compliance.md`.
HighLevel state and mechanics — read before claiming anything about the automation: `references/highlevel.md`.
Standing up the engine for a new brand: `references/new-brand.md`.

## The target this serves

Review velocity is a dominance input, not a vanity metric — it feeds the map-pack scorecard in the `market-dominance` skill (Convert and compound layer) and the measurement cadence in `AEO playbook/references/measurement.md`. Client zero's live target: **[Your Company] 26 reviews → 50 in 90 days** (count verified Dec 14, 2026). Freshness thresholds from `local-website-growth`: newest review >30 days old = yellow, >60 = red.

## What this skill is not

- Not the post-job review *reply* discipline (owner replies to reviews received) — that's in `local-website-growth`'s reviews engine section; this skill gets the reviews, that one answers them.
- Not the contractor-outreach sales sequence for selling the offer (the GBP-audit email wedge) — that copy lives in `<your-workspace-path>` §B and is currently **blocked** (see `references/highlevel.md`); the reactivation engine in this skill is the delivery system the offer sells.
- Never a blast tool. If a request would send the same unpersonalized text to a whole list at once, it is not this skill — stop and re-read rule 7.

## Field Results — proof, not theory

Field result (verified, Dec 2026): this review system runs at a single-location roofing company holding a perfect 5.0-star Google rating across 26 reviews (Dec 14, 2026) — in a market where the incumbents carry 300-720 reviews. The method is built to close exactly that gap: past-customer reactivation first, one personalized ask at a time.
