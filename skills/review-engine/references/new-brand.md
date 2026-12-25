# Standing the engine up for a new brand

The engine is per-brand: its own list, its own copy approval, its own review link, its own location. Nothing carries over silently from client zero except the method and the rules. Work this checklist in order; a brand's first batch doesn't get proposed until every box above it is true.

## 1. Brand facts (intake)

- [ ] Business name as registered, the one phone number, service area — the listing kit, verbatim (per `local-website-growth`).
- [ ] **Verified Google review link** for *this* brand — opened and confirmed to resolve to this brand's profile. Never reuse another brand's link; never construct one.
- [ ] Baseline: current review count + newest-review date, read live and dated.
- [ ] Target set with the owner: count goal + window (client zero's shape: [net-new target] in [window] — scale to the brand's job volume, and say the basis out loud).

## 2. List source

- [ ] Where the past customers live: for the owner's businesses, the your CRM board (paid/completed jobs carry name, phone, and the job itself — the personalization field is free). For an outside client: their CRM/invoice/phone export, cleaned by us.
- [ ] Consent basis documented: how the numbers were collected + the client's sign-off (for outside clients, in the service agreement — see `compliance.md`).
- [ ] Exclusions applied (playbook stage 2): prior STOPs, already-asked, B2B vs homeowner copy mismatch, ambiguous records held.

## 3. Copy instantiation

- [ ] Template adapted per `copy.md`: sender + business name, this brand's review link, and the plain job noun in place of "a repair" — the word the brand's customers would use for the work (a repair, a cleaning, an install, a remodel).
- [ ] Personalization field defined: what fills `{job_description}` for this brand, and proof it exists per record (a record without a real job phrase doesn't enter a batch).
- [ ] **the owner approves the new brand's exact text** — a fresh approval, even though the structure is proven.

## 4. Channel + HighLevel

- [ ] Channel decided: his phone (his own businesses — the default), or platform sending under a scoped authorization.
- [ ] If platform: a HighLevel location exists for the brand — **check the sub-account cap first** (it bit on Dec 9; see `highlevel.md`) — plus, before any send: A2P brand + campaign registered (client's EIN + legal name collected at onboarding), SMS sending path **verified with a real test send**, STOP handling confirmed on, the `job_description` field + batch tag created, and the drip workflow built in the UI in the client-zero shape (tag trigger → SMS 1 → wait-for-reply/4 days → SMS 2), saved draft/OFF until the first approved batch.
- [ ] If the location can't send SMS (client zero's open caveat), the personal-phone/manual route is the plan — say so, don't paper over it.

## 5. First batch + rhythm

- [ ] First batch is small (client zero used 8) and residential/homeowner-matched to the copy; the owner approves the named set.
- [ ] Send log started for the brand (playbook stage 6 shape) before the first send, not after.
- [ ] Cadence agreed: reactivation batches until the eligible backlog is worked, then the ongoing job-finish ask becomes the engine (every completed job → its ask, while the work is fresh). For your CRM-run brands, the board is the trigger source — a job marked complete/paid with no ask sent is a visible miss.
- [ ] Reporting shape set: per-batch report + rolling count vs target (playbook stage 7), feeding the `market-dominance` scorecard.

## Outside-client differences (when the brand isn't the owner's)

- The offer is [your monthly price] (Your Agency); onboarding is the sticky hour: Stripe link fast, EIN collected, GBP manager access coached, list extracted — the source SOP's Phase 3 is the detailed version.
- The monthly report is the retention system (the model's Loom formula: what you got this month + one named reviewer's story). Never skip it — the model's first churn came from skipping it.
- Their customers are texted in *their* owner's voice from *their* number — never from the owner's phone, never under Your Agency' name.
