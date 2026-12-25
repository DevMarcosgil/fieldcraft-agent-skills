---
name: signal-screen
description: "Use to qualify prospect lists before outreach: score sector fit, decision-maker access, reachability, and live buying signals; apply hard disqualifiers; and keep precision classes honest with measured false-positive rates."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Signal Screen

The cheap, honest front end of prospecting: discover who exists, read their public signals, score them on a fixed rubric, and — the discipline that protects the sender — control exactly which observed facts may be *claimed* in outreach copy and which may only *qualify* a prospect.

Why this exists: an automated "no online booking" read was measured wrong about half the time against real sites in the source system's own records. A screening lane that states false facts about a prospect's business burns the owner's name. So signals carry a **precision class**, and the class — not enthusiasm — decides what copy may say.

## The governed catalog

The full catalog lives in `references/signal-catalog.md`: every signal has a code, a plain-language definition, a detection method on our stack (Google Places / SEO data API / Firecrawl), a precision class, and a governance status.

- **Only CONFIRMED signals are ever collected.** A signal starts PROPOSED; the owner confirms it (or it was already in live use by a lane) before any run collects it. Collectors never invent signals mid-run — a new idea goes in as PROPOSED and waits.
- Precision classes:
  - **HIGH** — measured, numeric, or binary from source data (review counts, schema presence, sitemap age). The only class copy may claim, and only under the writer-fact rules below.
  - **MEDIUM** — real but inference-adjacent (local-pack absence, unclaimed listing, an agency footer credit). Qualifies a prospect; may be claimed only after a human verifies that specific instance, with the verification noted on the observation row.
  - **LOW** — known-unreliable detection (no-online-booking, review-pain themes, surname-on-the-door). Qualifies and targets only. **Never claimed as fact in any copy, ever.**

## The screening procedure

1. **Confirm the target set.** Trade + area + count from the calling lane (a your sweep flow sweep definition, a contractor wave, a gambit shortlist). State the spend estimate before any paid call; SEO data API/Places pulls carry the calling lane's cap.
2. **Discover.** Google Places and SEO data API listings are the primary sources (rating, review count, website presence, claimed status, local-pack position). OpenStreetMap is a free cross-reference only — it structurally under-maps service-area trades, so never let an OSM absence read as "business doesn't exist."
3. **Profile.** For each candidate with a website, one Firecrawl read of the site (homepage + sitemap + robots.txt) extracts the profile signals: schema markup, sitemap freshness, page count, AI-crawler blocks, ads pixels, agency credit, booking hint, careers/postings. One pass per business; a profile older than **90 days** is stale and gets re-read on the next run — that re-read is what turns signals into a time series.
4. **People + reachability.** Record whether a decision maker is named (site team/about pages, listing data, CRM) and the best verified contact route. Email grading is honest: verified / risky / guess / invalid — a guess is never presented as verified, and a candidate address that could belong to a different named person at the company is not used for this person.
5. **Write observation rows** (below) for every confirmed signal observed — including absences that matter (no website, not in pack). An unobserved signal is not a negative; don't fabricate rows.
6. **Score on read** with the fit rubric (below). Scores are computed from the current observations whenever a board is built, never stored as a frozen number — when targeting changes, the same observations re-score instantly.
7. **Hand off.** The calling lane gets: the scored sheet, the observation rows, and for each prospect the **claimable-fact line** (the single HIGH-precision fact, if any, that copy may use). Drafting happens in the calling lane, under the writer-fact rules.

## Observation rows

One row per observation, never overwritten — re-scans append:

```
prospect · signal_code · value · precision_class · confidence · evidence (URL/listing id) · observed_at · run_id
```

Storage homes, by lane: your sweep flow → rows appended on the `ai_allergic_prospects` record set in your prospect project (restating that table to observation form is a gated production step — see "Wiring" below); contractor waves → the wave board file; Full Gambit → the prospect's research file. Wherever they live, the shape above is the contract.

## The fit rubric (deterministic, 0–100, computed on read)

| Component | Points | Rule |
|---|---|---|
| Sector fit | 20 | Trade matches the lane's target trade **and** the business is in the target area. Partial (right trade, edge of area) = 10, operator's call, reason noted. |
| Decision maker | 30 | Named person whose title matches the target titles (owner/GM/operator) = 30 · a named person, non-target title = 15 · only a general inbox / main phone = 5 |
| Reachable | 25 | Verified email or verified direct phone = 25 · risky email = 12 · guess email = 5 · contact-form-only = 5 |
| Buying signal | 25 | A currently-open hiring role matching a target role, or the lane's strongest confirmed buying signal present = 25 · a weaker confirmed signal (careers page with no matching role, stale site alone) = 5 |

On the do-not-contact list → **0**, regardless of everything else. One score, one rubric — no second model score layered on top; a model may write the personalization *note*, never adjust the number.

## Writer-fact discipline (hard rules for any copy that cites a prospect fact)

1. **Only HIGH-precision signals may be claimed**, and only the fact actually observed, with its number/date attached (e.g. the review count as of the observation date).
2. **Max one claimed fact per message.** One specific finding, what it likely costs them in one plain sentence, then the offer as the single question — the rest of the message earns no other factual claims about their business.
3. **Hedge the claim.** Automated reads can miss things; the copy says so in plain words ("an automated look at your site…" style — write it fresh each lane, in that lane's voice). A hedged true fact beats a confident false one every time.
4. **LOW-precision signals are never claimed** — not softened, not implied, not hinted. They decide *who gets contacted and what a human checks first*, nothing else. NO_ONLINE_BOOKING is the standing example: it qualifies; a human verifies; copy stays silent about it until a human has actually seen the site.
5. **MEDIUM signals** follow the same rule until a human verifies the specific instance; the verification (who/when) goes on the observation row, and only then may that instance be claimed, as HIGH.
6. If no HIGH fact exists for a prospect, the copy makes **no factual claim about their business** — it leads with the offer and the audience, not an invented finding.

## Wiring — how the existing lanes call this skill

- **your sweep flow (AI-Allergic sweep, your prospect project):** the sweep's three scoring inputs (AEO undersaturation, review pain, job postings) restate as catalog signals — AEO undersaturation = SERP_RANK_11_30 + NOT_IN_LOCAL_PACK; review pain = REVIEW_RATING / REVIEW_COUNT (HIGH) with REVIEW_PAIN themes held LOW; job postings = HIRING_ROLE. The sweep's stored score becomes observation rows so re-runs show change over time instead of overwriting. **Production step (gated, not done by this skill):** restating the `ai_allergic_prospects` table to observation-row form and re-pointing the flow's scoring step — ships through the normal your CRM gate on the owner's word.
- **50-contractor wave screening:** each wave is screened here before its board is built — discovery + profile + rubric — and the wave board carries the rubric score with its reasons, plus each prospect's claimable-fact line for the wave's texts. DNC check and the 10 AM–8 PM window still apply at send time, in the campaign lane.
- **Full Gambit:** the gambit stays the deep per-prospect pass; signal-screen is its cheap front end (which prospects earn a gambit at all) and the source of the one claimable fact the gambit page may cite.
- **Outbox/reply semantics:** see `references/outbox-mapping.md` — what your CRM's approval lane already implements and the two gaps specced for a future gated build.

## Hard limits

- No sends, ever — this skill screens and scores; sending lives in the calling lane under its own gates (exact copy shown, DNC + window, Tier approvals).
- No production changes: no your sweep flow edits, no your CRM writes. Wiring steps that need them are specced above as gated next steps.
- No invented signals, facts, or scores. An empty observation set is a valid result; report it as one.

## Version log

- v1.0 — 2026-12-19 — Created clean-room. Eval-or-delete check (2026-12-19): two planted tasks, with-skill vs plain model — the skill claimed one hedged HIGH fact with the exact rubric and zeroed a DNC record, and collected none of two proposed or one invented signal; the baseline failed both. **Verdict: KEEP.**

## Field Results — proof, not theory

Field result (verified, Dec 2026): a governed lead-mining run on this system pulled 194 prospects at [amount] per contact and pushed 161 new contacts into the CRM with zero failed records. Lists ship stamped not-outreach-ready until enrichment and a DNC scrub clear them — the system treats consent as a gate, not a garnish.
