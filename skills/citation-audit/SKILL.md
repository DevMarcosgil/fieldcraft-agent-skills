---
name: citation-audit
description: "Use to check business listings across directories and aggregators: find missing, unclaimed, and contaminated records; rank fixes by impact; and enforce one ruling for hours and address across every surface."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Citation Audit — the 9 surfaces beyond GBP

## Overview
Google Business Profile is only halfway. Consistent business info across trusted directories is the confidence signal Google and AI tools use before recommending a business. This skill audits one business across the 9 surfaces that matter, **read-only**, and produces the fix list. Claiming/editing is a separate, gated job — this skill never does it.

**Why each surface matters (mechanism, not hype):**
- **Bing Places** — feeds the index ChatGPT draws on for recommendations. An AI feeder.
- **Yelp** — its data surfaces in Apple Maps and in AI answers. An AI feeder.
- **Apple Maps (Apple Business Connect)** — huge user base, almost nobody claims it; also consumes Yelp/Foursquare data.
- **BBB** — basic listing is free; a pure trust signal.
- **Nextdoor** — where neighbors ask for recommendations by name.
- **Foursquare** — location data licensed into Apple, Uber, and many apps; claim once, propagate.
- **Yellow Pages (yp.com) / Manta** — older directories; still indexed, still signals.
- **The AI surface** — there is NO standalone "ChatGPT Business Profile." AI answers are assembled from Bing + the open web, so this surface = Bing consistency (above) + the business's own site schema and llms.txt.

**Honest caveat, always stated in the report:** citations are table stakes, not a "#1 on Maps" guarantee. They remove a reason to be skipped; they don't outrank reviews, proximity, or the GBP itself.

## Inputs (gather before auditing — the canonical anchors)
1. **Business name** — exact, as it should appear everywhere.
2. **Phone, website, email** — the canonical versions.
3. **Founded year + licence number** (where applicable).
4. **Address policy** — does this business publish a street address? (A service-area business may deliberately publish none; an address shown anyway — or its absence where policy says publish — is a finding to record, not something to assume either way.)
5. **Google baseline** — rating + review count, for comparison against what directories show.

## Procedure
1. **Check each surface live** — search and open the actual listing page (web search + the directory's own search). Per surface record:
   - Status: claimed / unclaimed / missing / unchecked (with reason).
   - The exact name, phone, website, and address shown — verbatim, not paraphrased.
   - Review count and rating shown, where the surface displays them.
   - Every mismatch against the canonical anchors, named field by field.
2. **The 9 checks, in order:** Apple Maps · BBB · Nextdoor · Foursquare · Yellow Pages (yp.com) · Manta · Yelp · Bing Places · AI surface (Bing search for the business returns consistent data? + the business's own site serves schema and llms.txt — verify what's actually live, don't assume the fleet build included it).
3. **Build the fix list, ordered by impact:**
   - First: AI feeders — Bing Places, Yelp, Apple Maps.
   - Next: trust signals — BBB.
   - Then: Nextdoor, Foursquare, Yellow Pages, Manta.
   - Each fix = one line: the action + **owner-step** (claiming, verification, anything behind a login — the owner's step) vs **agent-doable** (research, draft copy, preparing the exact values to paste).
4. **Save the report** with the per-surface verdict table first, fix list second. Report the summary + fix list back; never bury a mismatch in prose.

## Hard rails
- **Read-only.** No claiming, editing, submitting, or creating accounts on any surface during an audit. Fixes happen only on a separate order.
- **Verify live, never guess a listing's state.** A bot wall or login wall = "unchecked" with what was tried — never an assumed present/absent.
- **Address policy is an input, not an afterthought.** Never recommend publishing an address the business hasn't approved as public.
- **One canonical NAP set.** Every comparison is against the anchors gathered in Inputs; if two sources disagree on what the anchor should be, flag the conflict for the owner — don't pick one silently.
- No promised rankings. Report measurements and states, never outcomes.

## Common mistakes
- Treating the checklist as a ranking guarantee → it's a hygiene audit; say so.
- Marking a surface "missing" from a failed search → re-check via the directory's own search before calling it absent; otherwise it's "unchecked."
- Recommending the AI-surface "profile" as a signup → it doesn't exist; the work is Bing + the site's own schema/llms.txt.

## Field record — a real audit, Dec 22, 2026

One full run of this procedure against the author's own single-location roofing company (service-area business; no published street address by policy). Anonymized — per-surface results and mismatches only.

**Per-surface results:**

| Surface | Result |
|---|---|
| Apple Maps | **Unknown** — no evidence of a claimed listing; claim state is only confirmable inside Apple's business portal |
| BBB | **MISSING** — no profile at all, while two local competitors hold accredited profiles |
| Nextdoor | No evidence of a page (login-walled; absence is not proof) |
| Foursquare | No venue page found — but see the headline finding below |
| Yellow Pages | **MISSING** |
| Manta | **MISSING** |
| Yelp | **MISSING** (bot-wall caveat recorded — checked, not assumed) |
| Bing Places | Not found / never claimed — despite Bing being the index AI answers draw on |
| AI surface | The business's OWN house was in order: llms.txt live (8,466 bytes), rich JSON-LD verified live, sitemap of 393 URLs, robots.txt returning 200 with zero disallow rules, and site schema carrying city-only location per its no-published-street-address policy |

**Headline finding:** an aggregator record carried the business's correct name, phone, and website — pinned to a **dissolved sister company's street address** and **wrong hours (Wed–Fri 8–4)** — while its own profile said "open 24 hours" and its site schema said 09:00–17:00 daily. Three different hours sets and two different locations across sources. Until the aggregator record is corrected at the source, the wrong data re-propagates downstream no matter how clean the site is.

**Also found:**
- A manufacturer contractor page carrying a street address that had been approved for a **different business line** of the same owner — a decision item for the owner, not an automatic fix.
- The company's LinkedIn page displaying a **competitor's** description, website, and HQ — a reclaim item.
- One healthy non-Google surface: a home-services platform showing **4.9 stars across 9 reviews**, background-checked.

**Fix list, as executed/queued — AI feeders first, then trust, then the rest** (each tagged owner-step vs agent-doable):
1. Bing Places claim — owner-step (claiming/verification sits behind the owner's login); listing values prepared agent-side.
2. Yelp claim — owner-step; values prepared agent-side.
3. Apple Maps claim — owner-step (claim state and claim both live inside Apple's business portal).
4. Aggregator correction at the source — the dissolved-company address and Wed–Fri 8–4 hours; agent-doable submission prep, owner confirms the canonical values.
5. BBB free profile — trust signal; owner-step to create, agent-doable to draft.
6. Then the rest: Nextdoor, Foursquare, Yellow Pages, Manta.

**Standing rule this audit produced:** hours get ONE ruling and are aligned everywhere. Three conflicting hours sets across sources is how a business looks unreliable to both customers and AI answers — pick the true hours once, then make every surface match them.

## Field Results — proof, not theory

Field result (verified, Dec 2026): in an AI-answer audit, ChatGPT named the test company in 6 of 10 local buyer queries and ranked it #1 in 4 — measured against a starting AI-citation baseline of 0 of 82 (Dec 20, 2026 read). The playbook starts by measuring your baseline the same way, because 0 is a number you can climb from.
