---
name: gbp-optimize
description: "Use to improve a Google Business Profile from a scored audit: fix blockers first, spend effort by points-per-minute, follow a week-by-week plan, and re-audit on day 30 instead of inventing progress."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# GBP Optimize — the workflow generator

## Overview
Turns a profile's current state into a prioritized, compliance-safe 30-day optimization workflow. This skill is self-contained: the only input it needs is a fresh profile audit scored out of 100, and every rule a step depends on is stated in plain words in the step itself — no external doctrine file, checklist product, or audit brand is required.

**How priority works:** blockers first (anything unpublished, unverified, suspension-risk, or policy-violating — these can hide the whole profile), then the audit's biggest point gaps, then the standing cadence that keeps the profile current.

## Inputs (gather before generating)
1. **Profile identity** — which profile, its primary category, and its service area.
2. **Latest profile audit, scored out of 100** — from any audit tool or a manual check against Google's published profile guidelines. If none exists or it is >30 days old, audit first; a plan built on a stale audit optimizes ghosts.
3. **The audit's block breakdown** — points available and points earned per audit block. All point-recovery estimates in the plan come from these values, never from guesswork.

## Procedure
1. Rank issues: **blockers** (unpublished, unverified, suspension risk, policy violations) → **highest-point audit gaps** → **maintenance cadence**.
2. For each issue, write one workflow step: `action · owner (owner-only / assistant-doable) · minutes · the rule it satisfies, stated in plain words · success check`. A step without a stated rule and a checkable success condition is not done. The rules that recur most:
   - A service-area business does not publish a home or street address on its profile; it lists the areas it serves instead.
   - The business name on the profile is the real-world business name — no keywords, locations, or services added to it.
   - Reviews must be from real customers on their own accounts; a review the business leaves for itself is ineligible.
3. Bundle into a 30-day workflow: Week 1 = blockers + owner-only actions, Weeks 2–4 = gaps ordered by points-per-minute, plus the standing weekly cadence (posts, photos, review replies).
4. Report: top 3 fixes with owner + minutes, and the expected point recovery per audit block — labeled as estimates taken from the audit's own point values. Never a promised rank. The re-audit at day 30 is the check on every estimate.

## Worked example — two real profiles

### Profile A — audited at 31/100
Baseline record: the profile was **verified**, and its audit scored **31/100**. The named blocker: **a home address published on a service-area business**. The fix queue started from 31.

**Week 1 plan for Profile A (blockers first; ★ = owner-only step):**

| # | Action | Owner | Rule it satisfies | Success check |
|---|---|---|---|---|
| 1 | Remove the published home address; list service areas instead | ★ Owner-only — only the profile owner can change address / service-area settings | A service-area business does not publish a home or street address | Profile shows service areas and no street address |
| 2 | Sweep the rest of the blocker class: name, primary category, hours, verification state | Assistant-doable check; ★ owner applies any fix | Name = real-world name, no added keywords; category = the actual primary trade | Each field matches the rule or is queued as an owner fix |
| 3 | Freeze the Weeks 2–4 queue from the audit's block breakdown, ordered by points-per-minute | Assistant-doable | Work follows the audit's point values, not opinions | Queue exists with a point value and a minute estimate per item |
| 4 | Start the standing cadence (below) | Drafted by assistant; ★ owner publishes | A live profile posts and replies on a rhythm | First week of posts/replies out |

**Point-recovery estimates:** each fix above is credited with the point value the audit assigned to its block — the blocker fix carries the value of the block the address violation sits in, and the Weeks 2–4 items carry their blocks' values in points-per-minute order. Those are **estimates from the audit's point values**, not a predicted score. No final re-audit score is claimed for Profile A: none exists in the record. The re-audit at day 30 is what produces the real number.

### Profile B — strong photos, thin trust data
Baseline record: **5.0 stars across only 7 reviews, 84 photos, NO phone number on the profile, and a self-review that had to be deleted** (a review the business left for itself is ineligible — it never counts and is removed, not answered).

Fix queue the method produced:
- ★ Add the missing phone number (owner-only profile edit) — a profile with no phone number blocks the call action entirely.
- ★ Delete the self-review (owner-only) — self-serving reviews are ineligible under the review rules in the Hard rails.
- Grow the review base compliantly: 7 reviews is thin next to the 84 photos. Ask real customers, one job at a time, with no gating, no incentives, no pre-written text, and at most 2 follow-ups (see Hard rails).
- Photos are already the strong block at 84 — maintain the cadence with new real job photos rather than bulk-adding.

### Two practice items from real work, Dec 2026
1. **Category drift caught off-Google.** A profile's primary category showed as a generic "Home service" in Bing's synced copy of the profile. The fix is made in Google — the source of truth — and then re-synced. Check that the sync landed; do not edit the wrong surface and call it fixed.
2. **Standing content cadence.** One site post + one profile post daily, both built from the same material, so the website and the profile never drift apart. While Business Profile API access is pending, posts are drafted and the owner pastes/publishes them.

## Standing weekly cadence
- Posts on the daily rhythm above (site post + profile post from the same material).
- Real job photos added as they come in — never stock passed as real.
- Every review replied to.

## Hard rails (non-negotiable — Google's published profile and review policies, stated directly)
- No review gating, no pre-written review text, no incentives, ≤2 follow-ups. Self-serving reviews are INELIGIBLE — never solicit from your own accounts; delete your own business's self-review.
- No keyword stuffing in business name, description, or posts. Real photos only — no EXIF geotag games, no stock passed as real.
- A service-area business never publishes a home or street address on the profile; it lists service areas instead.
- Until Business Profile API access is granted: everything is **draft → owner pastes/publishes**.
- Timeline honesty: Google judges changes over weeks; proximity dominates the map pack; report measurements, never guarantees.

## Common mistakes
- Generating a plan without a fresh audit → you optimize ghosts. Audit first.
- Crediting a fix with points the audit never assigned to its block → every estimate traces to the audit's own point values, or it comes out of the plan.
- Editing a synced copy of the profile (Bing, directories) instead of fixing the data in Google and re-syncing → the drift comes back.
- Reporting an estimate as a result → the day-30 re-audit is the result; until then it is an estimate.

## Field Results — proof, not theory

Field result (verified, Dec 2026): the profile system behind a 5.0-star Google rating across 26 reviews (Google Business Profile read, Dec 14, 2026) at a single-location roofing company competing against incumbents carrying 300-720 reviews each.
