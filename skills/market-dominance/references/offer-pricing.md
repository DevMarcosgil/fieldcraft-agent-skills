# Layer 3 — Offer & pricing: what is sold, at what price, on what economics

**Job of this layer:** turn a positioned cell into a sellable, profitable offer. Construction method lives in `100m-offers` (value equation, obstacle-solution mapping, trim/stack, naming) and message craft in `hormozi-outreach` — this layer owns the *decisions*: what goes in the stack, where the price sits, and whether the cell's economics close. Job-level quoting is `service-job-pricing`; this is market-level offer design.

## Framework 1 — The value equation, run as an audit

**The idea (3 lines):** Value = (Dream Outcome × Perceived Likelihood) ÷ (Time Delay × Effort & Sacrifice). Every term is a lever with a concrete fix: raise the outcome's specificity, raise likelihood with *verifiable* proof, cut delay with speed commitments you can keep, cut effort by doing the annoying parts (permits, photos, cleanup, paperwork) for the buyer.

**The audit (per offer, before it ships):** score each term 1–5 from the *buyer's* seat; the lowest term is the redesign target — not the price. Then list one concrete change per term. Rule from his floor: likelihood is raised only with proof that exists (real reviews, real jobs, a licence number) — never with a guarantee you can't honor or a claim you can't source.

**Fleet example:** the your CRM assessment offer — outcome (a working AI setup on your own board), likelihood (the reference install is his own company, with a board of completed jobs, inspectable), delay (scoped engagement, not an open retainer), effort (done-with-you on his stack). The audit is why the assessment exists as a rung at all: it de-risks the bigger platform sale.

## Framework 2 — Price placement (the Dec 15 doctrine)

**The idea (3 lines):** Price is a sequencing decision before it's a number. Human-facing copy: benefits and value stack first, price only after value is established — late on the page or at the booking step, never in a hero, headline, or title. Machine layer (llms.txt, schema): full prices, always factual — that's the record AI answers quote, not sales copy. Retiring "published pricing as the transparency weapon" was the owner's explicit Dec 15 order; the prices stand, their placement changed.

**The test:** open the page — can a visitor reach a price before they can state the outcome in one sentence? If yes, resequence. Then check llms.txt/schema: could an AI answer "what does it cost?" from your own facts? If no, the machine layer is incomplete.

## Framework 3 — Mid-pack pricing (the Dec 15 ladder rule)

**The idea (3 lines):** Price at the middle of the *verified* competitor pack — never the cheapest (cheap reads as risk to a buyer handing you their roof or their business) and never priced off an unverified anchor. Method: gather the pack's real published prices, take the median per rung, sanity-check against your unit economics (Framework 4) — if the median loses money, the cell fails Layer 1, not the price.

**Fleet example (Dec 15, 2026, all anchors verified or flagged):** your CRM [your tier prices] → **[your tier prices]** (median of the BYO-AI/ops pack). Assessment [your old price] → **[your price]** — set by the verified-anchor method, with any unverifiable anchor flagged and excluded.

## Framework 4 — Unit economics per cell (the veto)

**The idea (3 lines):** A cell is won with money, not applause: CAC (what a signed job costs, per channel) must repay from the *first* job's gross margin inside a window you choose (default: ≤ 90 days for services, ≤ first term for SaaS), and LTV must count only what the service line actually repeats or refers. If CAC > first-job margin at realistic close rates, the channel — or the cell — is wrong.

**The worksheet (per cell × channel):**
| Line | Formula / source |
|---|---|
| Cost per lead | channel spend ÷ leads (SEO data API CPC × realistic CTR for paid; time × rate for organic) |
| Close rate | his board history by lead source — use the real one, not the hopeful one |
| CAC | cost per lead ÷ close rate |
| First-job margin | ticket × gross margin % (his rate card: price = cost ÷ (1 − margin)) |
| Payback | CAC ÷ first-job margin — must be ≤ 1 inside the window |
| LTV | ticket × margin × (repeat factor + referral factor from Layer 7's loop, evidenced not assumed) |

**Fleet example (illustrative, assumptions labeled):** bathroom-remodel paid search at the verified [amount] CPC — at a 3% click→lead rate a lead costs ≈ [amount] in clicks alone; the cell only closes if his real close rate and a five-figure ticket carry it — which is exactly why the inventory ranked this cell for *organic/pack* dominance (Layer 6) and not for a paid-search siege. Run the same math with his actual close rate before any ad dollar moves (Phase 9 of the massive workflow is last for this reason).

## Framework 5 — Good / Better / Best (the ladder shape)

**The idea (3 lines):** Three rungs, designed so the middle is the honest recommendation and the top exists to make the middle legible (and to catch the buyers who want the maximum). Every rung must be deliverable at a profit — a decoy you can't fulfill is a lie with a price tag. For services: scope is the ladder (repair / restore / replace). For SaaS: capability is the ladder.

**Fleet example:** your CRM Tools [your tier prices] — flat per workspace, no per-seat, no meter: the ladder itself is the positioning.
