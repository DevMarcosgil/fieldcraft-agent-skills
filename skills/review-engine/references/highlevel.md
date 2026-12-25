# HighLevel — live state and mechanics (read before claiming anything)

HighLevel sending is **OFF by standing rule**. This offer is one of the scoped exceptions: the owner authorized HighLevel for the Review Engine on Dec 9, 2026 (the your service area outreach is the other). The authorization covers this business's workflows — it does not generalize to other sending.

## Locations

| Location | ID | Role |
|---|---|---|
| [Your Company] | `[your location ID]` | Client zero — the reactivation campaigns run against [Your Company]'s customers |
| Your Agency | `[your location ID]` | The operator brand (agency "[Your Company]") |
| [Your Company] | `[your location ID]` | Not a Review Engine location today; listed so nobody improvises with it |

**Sub-account cap caution:** on Dec 9, 2026 the plan's 3-location cap was reported as full ([Your Company], two other locations) and the Your Agency location's creation was recorded as blocked — yet the Your Agency location exists and ran the your service area drip. Treat the location IDs above as current and the cap as a live constraint: **before standing the engine up for a new client, verify a location slot exists** (see `new-brand.md`).

## The drip workflow — what actually exists

Built Dec 9, 2026 in the [Your Company] location (via the HighLevel **browser UI**):

- **Name:** "Review Engine — Client Reactivation Drip" · **ID:** `[your workflow ID]`
- **State: Draft · publishing OFF · 0 enrolled · nothing has ever sent from it.** Do not describe it as running.
- **Shape:** trigger = Contact Tag **`review-engine`** (tag exists; no contacts tagged) → SMS 1 (the approved copy, `{{contact.first_name}}` + `{{contact.job_description}}`) → wait-until-reply with a 4-day timeout (a reply ends the flow) → SMS 2 on the no-reply path only.
- **Custom field:** "Job Description" (key `job_description`) exists in the location — the personalization field the copy needs.

### To arm it (all steps, in order — arming is the owner's call, not a default)

1. Resolve the SMS question below — do not enroll anyone into an SMS workflow whose sending path is unverified.
2. Load a batch's contacts, set each contact's `job_description` from the real job record, apply the `review-engine` tag to **that batch only**.
3. the owner approves the exact batch (playbook stage 4) — the tag application *is* enrollment once the workflow is published.
4. Publish the workflow; verify the first sends in the workflow's execution log; read back the enrollment count.
5. When the batch completes, unpublish or leave published with zero tagged — and record the state in the send log either way.

### The SMS caveat (unresolved on the record)

- The [Your Company] location had **no phone number / Twilio account attached** as of Dec 9, 2026 — that is *why* the Dec 9 sends went from the owner's phone instead of the platform.
- When the SMS steps were added to the workflow, HighLevel showed **no missing-number warning** — so whether the location can actually send SMS was **unverified**, and it still is on the record. Verify live before relying on it; never report the workflow as send-capable until a real test send lands.
- **The Workflow API is disabled for the [Your Company] location** (verified Nov 22, 2026: 403 `WORKFLOW_API_NOT_ENABLED_FOR_LOCATION`). Workflows for this location are built and managed in the **UI**, not via API. Don't design an API-built workflow for it.

## The contractor-outreach side (blocked — not part of a reactivation run)

The offer's sales sequence (Email 1–4 in `<your-workspace-path>` §B) requires a real GBP audit score + top-2 gaps per prospect. On Dec 9 it sent **zero** emails, correctly: your CRM's GBP Audit tool then accepted only its two saved profiles ([Your Company], [Your Realty Brand]) and could not audit an outside business, and most prospect rows had no email on file. No score may ever be invented to unblock it. Re-check both blockers live before attempting that sequence again; they are recorded in `<your-workspace-path>` Part 2.
