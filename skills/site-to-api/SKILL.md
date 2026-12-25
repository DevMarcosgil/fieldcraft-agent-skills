---
name: site-to-api
description: "Use when a tool you rely on has no usable API: inventory every function, separate documented from internal endpoints, capture request shapes safely, prove a client against UI baselines, and document refusals instead of guessing."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Site-to-API — map a logged-in web app into a verified client

Turn any website the owner uses into a mapped, callable surface: full function inventory, the API behind it (documented or internal), and a working client whose numbers are proven against the site itself. Written from the a production CRM build on Dec 24, 2026 (1,156 functions mapped, 113 endpoints verified live, a read client proven against the UI, an export reconciled to the record). The sibling skill `connector setup guide` covers services with a documented API or MCP server; this skill is for everything else — the apps whose only interface is the website.

## Gate zero: pick the path, get the risk call

- A documented or partner API is always the first path. Read its actual terms before building: some prohibit AI analysis or automated communication, price only through negotiated agreements, or cap liability at nothing. Summarize the gate chain and the prohibitions for the owner before anyone files anything.
- Building on an undocumented internal API is the owner's explicit risk decision, never a default. State what it rests on (his own signed-in session, his own data) and what could break (the contract can change without notice; the provider may treat it as out-of-terms). Record his words. No acceptance, no client — recon and mapping may still proceed.
- Read-only recon is not the build. Mapping what a site does costs nothing and commits nothing; the client is the step that needs the call.

## Recon: the map before the client

- Build the route registry from the app itself: its JS bundles name every route and API path. Mine them, then walk the app module by module and applet by applet — the bundle inventory is a lead list, never proof.
- Classify every function into exactly one layer: partner/documented API, internal API (verified live), internal API (inventory only, unverified), or UI-only. Keep the layers separate in the catalog; a path found in a bundle is `verified: false` until a live call or capture proves it.
- Redirects and bounces are findings: applets that bounce to another shell or vanish for the owner's role are recorded as such, not chased.
- Check for a sanctioned key surface before assuming none exists (developer settings, API pages). If there is none, say so from evidence, not assumption.

## Differential capture — the fast path for repeated reads

For a read whose page takes one visible input (a search box, a filter, an id in the URL), don't start with a manual capture pass. Automate the diff (technique proven by the open-source tool api-anything, MIT, goodnight000/api-anything; assessed Dec 25, 2026):

1. Load the same page twice in the owner's signed-in session with two different input values, recording request *shapes* only (per capture hygiene below — field names, never values).
2. Diff the two request sets. The request whose shape changed is the data request; the fields that changed are the parameters; everything else is template, kept byte-for-byte.
3. Verify with a third input the capture didn't learn from: replay with it and check the response answers that input (the response names the queried item). A template that fails its third-value check is not catalogued as verified.
4. No language model is involved in the diff — it is mechanical, which is why it's fast (minutes, not the day a manual capture pass took on the CRM).

Limits, stated plainly: this learns single reads, one page at a time — it is not a function inventory and never replaces the module walk for coverage. It does not apply to writes (writes are learned only via the test-object protocol below), multi-step flows, or requests that are signed/encrypted per-call (nothing stable to diff). When it fails, fall back to the full capture pass; the failure is recorded, not worked around.

## Capture hygiene — hard rules, no exceptions

- Capture shapes only: methods, URL templates, query keys, header names, body field names. Never payload values.
- Cookies, tokens, and credentials are never recorded in any file, note, or report — not masked, not partial, not "just the prefix."
- Personal data from the account (contact names, emails, phones) never enters evidence files. Counts and aggregates are the record; rows are not.
- The client outputs summaries, never full records, unless the owner explicitly asks for an export — and an export's aggregates (total, fetched, unique) are what get reported.

## Baselines before building

- Read the account's key numbers off the UI first: record counts, health percentages, queue sizes, totals. The client is only trusted when it reproduces those numbers exactly.
- Prove headline numbers two independent ways when the surface allows it (a stats endpoint and a filtered-list total, for example). One path agreeing with itself is not verification.
- Baselines get dates. A drift check (daily cron) re-runs the core commands against the baseline and reports only on drift or session death.

## The client: ride the session, never extract it

- The client runs inside the owner's already-signed-in browser session (page-context requests with the session's own credentials). No cookie or token ever leaves the browser; there is nothing to leak because nothing is copied.
- Every catalogued endpoint carries a `replay_tier`: 1 = synthesized HTTP replay verified against the baseline, 2 = in-page fetch only, 3 = app-mediated only. Try tiers in order when building; a refusal at a lower tier is recorded in the catalog (it is data, per the next section), never silently routed around, and the client reports which tier answered each call. (the CRM sits at tier 3 for contacts search — its unidentified discriminator refuses tier 1; a public read may sit at tier 1. The tier is per-endpoint, not per-site.)
- Discover required headers from the API's own error messages and live captures, one at a time. Each header in the client carries its evidence (which error or capture named it). Context headers (org, role, client id) often differ per module — per-applet values are normal.
- Session lifecycle is part of the spec: measure the access token's lifetime, the session cookie's expiry, and prove the session survives a browser restart before calling the client dependable.

## Refusals are data

- When synthesized calls are refused while the app's identical calls succeed, work the dimensions with evidence: URL, body bytes, headers, cookies, origin, timing, field order. Eliminate what you can prove.
- If a discriminator survives elimination, document it as unidentified, stop, and use the app-mediated path instead (ride the app's own requests — e.g., intercept and re-page them). Do not re-litigate a documented refusal without new evidence, and never brute-force around it.
- A first-call anomaly (all-zero stats, empty results) is a warm-up suspect, not a scoping theory, until it reproduces under controlled header experiments. Retract theories the experiment kills, in writing.

## Writes: the test-object protocol

- Write shapes are learned only on one synthetic object: an obviously fake name, a `.invalid` email, no real phone number. Create, edit, and delete it under capture in a single run.
- Cleanup is part of the proof: UI-delete the object and re-count, showing the account returned to its baseline numbers in the same report. A write test without a cleanup proof is unfinished.
- Send functions (email, text, campaign starts, anything that messages a real person) may be mapped and built, but are never fired at a real contact without the owner's specific order for that send. Building the command is not permission to use it.

## Deliverables — the run is not done without them

- A connector doc: the layers, the auth model, the observed account state with its date, the hard limits, and a reread-before-use instruction at the top.
- A machine-readable catalog: every function with its layer and a verified flag. Verified and inventory counts are always stated separately.
- The client itself: named commands, summaries-only output, a zero-anomaly guard where the data supports one, and a cold-start test (a fresh session following only the docs reaches working commands).
- A written report for the owner: what was mapped, what was proven and how, what is refused or UI-only, and the open decisions — with numbers that trace to the evidence.
- Coverage is stated honestly as verified-over-total. "Mapped" never gets reported as "working."

## Rollout order for a new site

1. Gate zero (documented path? terms? owner's risk call for internal).
2. Recon + catalog (routes, bundles, module walk).
3. Baselines from the UI.
4. Capture pass (shapes only) — differential capture first for single-input reads; full manual pass for everything else.
5. Read client + verification battery + drift check.
6. Function inventory (every control on every route, with its backing call).
7. Gap analysis: every function without a client path, classified read / write / send / UI-only.
8. Write client via the test-object protocol; send commands built, never fired.
9. Report + connector doc update. The next site starts at step 1.
