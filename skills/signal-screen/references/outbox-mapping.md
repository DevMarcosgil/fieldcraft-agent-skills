# Outbox Mapping — a reference outbound platform's outbox mechanics vs your CRM's approval lane

Purpose: the reverse-engineering spec's outbox design (every message a row first, an approval ladder, physical double-send protection, rules-before-model reply handling) is mostly **already implemented** in your CRM's harness approval lane. This note maps the two, so nobody rebuilds what exists — and specs the two real gaps for a future gated build. **Spec only: nothing here changes your CRM production.**

## Already have (your CRM harness, live)

| Reference mechanic | your CRM equivalent |
|---|---|
| Every outgoing message is an outbox row before any provider is touched | Harness approval queue: sends queue as Tier-3 approvals and execute only from the owner's owner session |
| Approval ladder `pending_review → approved → sent`, human approves per item | Tier policy engine: sends = confirm; approvals are per-item, owner-only (API returns 403 `owner_only` on decisions — proven Dec 18, 2026) |
| Kill switch stops sending globally | Sending holds at the policy layer; your outreach flows run with external sends OFF until the owner flips them |
| Every agent action attributable | Hash-chained work log; page-route reads now log entries (Dec 18 fix); seat-scoped keys attribute calls to a seat |
| Agent may draft/propose, never approve/send | Seat-connect design input (Dec 19, 2026): agent key ≠ owner token; approving/sending/buying/resuming are the owner's clicks |
| Spend/authority ceiling per action | Policy engine `approve_above_usd` ([amount]) + 24h approval expiry |
| Stop-on-reply cancels queued follow-ups | Partially: conversation lanes are human-run today, so a reply naturally stops the sequence at the next approval. Not automated — see gap 2. |

## Gap 1 — Per-campaign idempotency key against double-sends (spec for gated build)

**What the reference platform does:** a unique index on (campaign_id, prospect_id, step) in the outbox makes a duplicate send *physically impossible* across retries, re-queues, and double-approvals — not just procedurally unlikely.

**your CRM today:** approval execution is owner-session and per-item, which keeps volume low, but there is no stored uniqueness key tying one (campaign, prospect, step) to exactly one executed send. A re-queued approval or a retried execution has no database-level guard to hit.

**Spec (when the owner orders the build):** an outbox/send-ledger table in your CRM keyed `UNIQUE(campaign_ref, prospect_ref, step)` with status ladder (queued → approved → sent / rejected / cancelled / failed), written *before* any provider call and flipped to `sent` only on provider confirmation. Any send path (harness tool, flow step, GHL lane) checks-and-inserts first; a conflict means "already handled" and the send does not happen. Migration + regression test in the gated lane, both shells unaffected (backend only).

## Gap 2 — Rules-before-model reply triage list (spec for gated build)

**What the reference platform does:** hard multilingual keyword/regex rules for opt-outs and escalations run *before* any model classification and override it; classifier failure or doubt escalates to a human, never auto-replies blind. The prospect's own quoted text is stripped first so our own footer can't trip our own opt-out detector.

**your CRM today:** replies in GHL/your CRM conversations are read and drafted by Muse with the owner approving — safe at current volume, but the ordering guarantee (rules first, model second, human on doubt) is a habit, not a written list, and there is no standing escalation-pattern list (legal threats, spam complaints) separate from opt-outs.

**Spec (when the owner orders the build):** a maintained triage list file — (a) opt-out patterns (EN + ES at minimum; "stop", "unsubscribe", bare refusals), (b) escalation patterns (legal/attorney/AG/complaint language), (c) the strip-our-own-quote rule — applied to every inbound reply in the conversation lanes *before* drafting: opt-out → suppress the contact + cancel queued follow-ups for the whole company; escalation → hand to the owner untouched, no draft; everything else → normal draft-for-approval flow. The list lives with the lane (versioned, the owner-editable), and any classifier uncertainty routes to the owner rather than to a best guess.

## Bottom line

The approval ladder, owner-only execution, attribution, and kill posture already exist — your CRM is *ahead* of the source system on identity and audit. The two gaps are narrow and mechanical: a uniqueness key so a double-send can't happen even by accident, and a written rules-first triage list so reply safety doesn't depend on whoever is drafting that day. Both are one gated build each, when the owner calls them.
