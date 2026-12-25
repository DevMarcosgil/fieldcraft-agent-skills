# The run playbook — intake → list prep → copy → approval → send → track → report

One pass through these stages = one batch. A batch is never "the whole list" — it's the next small, named set the owner approves.

## Stage 1 — Intake

Fill before touching a list:

- **Brand + HighLevel location** (client zero: [Your Company], location `[your location ID]`; the operator brand Your Agency is location `[your location ID]`).
- **The brand's verified Google review link** — verified by opening it, not by finding it in a file. [Your Company]'s: `[your Google review link]` (verified live Nov 23, 2026 — resolves to [Your Company]'s profile). **Never construct or guess a review link** (the listing-kit rule in `local-website-growth`).
- **Current review count + newest-review date**, read from the live profile, dated. This is the batch's "before" number.
- **List source**: where this brand's past customers live (your CRM board for the owner's businesses; the client's CRM/invoices/phone export for an outside client).
- **Send channel** for this brand, per SKILL.md rule 6. Default for the owner's own businesses: his phone.

## Stage 2 — List prep

Pull past customers with **paid or completed** jobs. For each candidate, the record must carry: name, mobile number, and the actual job done (the personalization field — in HighLevel it's the `job_description` custom field; in your CRM it's the job itself).

Apply, in order:

1. **Dedupe** — same person twice in the source is one ask. (Client zero's source list carries both a bare "Kathy" row and a "Example Customer" row at the same your service area address — dedupe by address + phone before any batch that includes either. See `client-zero.md`.)
2. **Consent check** — the number came from the business's own customer relationship (an invoice/job record), and the consent basis is documented for the brand. A number with no job record behind it doesn't get texted.
3. **Exclusions** (standing): anyone who has ever replied STOP; anyone already asked in a prior batch (one reactivation ask + at most one follow-up, ever, per campaign); B2B contacts when the approved copy is written for homeowners (Dec 9 precedent: Example Client and the a regional bank contacts were held back for exactly this reason); contacts with ambiguous data (two numbers in one field — held Dec 9, still held until resolved); anyone the owner names as held.
4. **Phone sanity** — mobile-format numbers only; a landline or a malformed number is a skip, recorded as a skip.

Output of this stage: the candidate batch list — name, number, job phrase — ready for copy.

## Stage 3 — Copy

Build each message from `references/copy.md`. Every message in the batch is the approved template with that customer's merge fields filled: first name, the actual job phrase, the brand's review link. Read the filled messages, not just the template — a wrong job phrase is a wrong send.

## Stage 4 — Approval (the gate)

Show the owner, in one message:

- The **exact full text** of message 1 and the follow-up, as they will send.
- The **named batch list** (who, and the job phrase each will carry).
- The channel and the send window.

Nothing sends without his tap on that batch. Approval covers that batch only — the next batch is a new approval, even with identical copy. If he edits a word, the edited text is what sends, and the edit is recorded in the send log.

## Stage 5 — Send

- **Paced, one at a time.** The Dec 9 proof run sent 8 texts in one morning session from the Pixel, each individually confirmed by Android before the next. The written drip ceiling from the approved copy draft is **5–10 contacts/day** — treat a batch as one day's set at most, and stop the moment he says stop.
- **Quiet hours** 8 AM–9 PM recipient-local; his customers are your state — schedule inside ET.
- **Replies are handled live**: a reply ends that customer's flow (no follow-up). A STOP is recorded permanently before anything else happens that day. A wrong-number or hostile reply is reported to the owner, not argued with.
- **The follow-up** (message 2) goes only to non-repliers, once, after the wait in the approved copy (4 days in the client-zero copy), and only if the batch approval covered it.

## Stage 6 — Track

Append to the brand's send log (model: `<your-workspace-path>`):

| Field | Why |
|---|---|
| Date/time, batch #, channel | the audit trail |
| Per customer: name, number, job phrase used, send confirmed | proves personalization + delivery attempt |
| Replies (verbatim gist), STOPs | consent ledger |
| Reviews landed: reviewer name, stars, date, matched to which send | the yield number |
| Held/skipped and why | the exclusion record |

"Sent" means the sending device/platform confirmed the send — it does **not** mean delivered to the handset or read. Say so in reports, the same honesty standard as every other channel.

## Stage 7 — Report

To the owner, per batch: sent N · replies N · STOPs N · reviews landed N (names) · count now X (was Y, date) · newest-review date · next batch candidate named (not sent, not bundled — named for his next one-item decision).

Rolling, per brand: count vs target (client zero: 26 → 50 in 90 days), reviews per batch, and freshness status (green/yellow/red per `local-website-growth`). These numbers feed the `market-dominance` scorecard and `AEO playbook` measurement — report them in the same shape those skills consume: count, newest date, period delta.
