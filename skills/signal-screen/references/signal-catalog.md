# Signal Catalog — governed vocabulary for signal-screen

Every signal a screening run may collect is defined here: code, definition, detection method on the owner's stack, precision class, and governance status. **Only CONFIRMED signals are collected.** New signals enter as PROPOSED and wait for the owner's confirmation. Collectors never invent codes mid-run — the catalog is the whole vocabulary.

Precision classes: **HIGH** = measured/numeric/binary from source data (the only class copy may claim, under the writer-fact rules in SKILL.md) · **MEDIUM** = real but inference-adjacent (qualifies; claimable only after a human verifies the instance) · **LOW** = known-unreliable detection (qualifies/targets only; never claimed).

## Discovery signals (listings & search)

| Code | Definition | Detection | Precision | Status |
|---|---|---|---|---|
| SERP_RANK_11_30 | Business ranks #11–30 for its money keyword in its market — visible enough to be trying, not winning yet (the striking-distance sweet spot) | SEO data API organic SERP, depth ≤30 | MEDIUM | CONFIRMED (in live use — your sweep flow AEO input) |
| NOT_IN_LOCAL_PACK | Absent from the local map pack for its money keyword while competitors hold the slots | SEO data API Maps / Places pack read | MEDIUM | CONFIRMED (your sweep flow AEO input) |
| NO_WEBSITE | Listing exists with no website attached | Places / SEO data API listing fields | MEDIUM | CONFIRMED (50-contractor screening) |
| UNCLAIMED_LISTING | Google listing appears unclaimed / owner-unverified | Places listing state | MEDIUM | CONFIRMED (50-contractor screening) |
| REVIEW_RATING | Star rating as a number, with source and date | Places | HIGH | CONFIRMED (in live use — both lanes) |
| REVIEW_COUNT | Review count as a number, with source and date | Places | HIGH | CONFIRMED (in live use — both lanes) |
| REVIEW_PAIN | Recurring complaint themes across recent reviews (responsiveness, follow-through, billing) | Places reviews, theme read | LOW | CONFIRMED — collect-only (your sweep flow input; themes are an inference, never claimed) |

## Profile signals (the prospect's own website — one Firecrawl read)

| Code | Definition | Detection | Precision | Status |
|---|---|---|---|---|
| NO_SCHEMA_MARKUP | No JSON-LD structured data on the site | Firecrawl homepage HTML | HIGH | CONFIRMED |
| STALE_SITEMAP_180 | Newest sitemap `lastmod` ≥180 days old (or no sitemap at all) | Firecrawl sitemap.xml read | HIGH | CONFIRMED |
| THIN_SITE_LE5 | Whole site is ≤5 pages | Firecrawl sitemap / crawl count | HIGH | CONFIRMED |
| BLOCKS_AI_CRAWLERS | robots.txt blocks one or more major AI crawlers (GPTBot, ClaudeBot, CCBot, …) | Firecrawl robots.txt read | HIGH | CONFIRMED |
| NO_ONLINE_BOOKING | No booking-vendor hint (Calendly, Acuity, Housecall, etc.) found on the site | Firecrawl homepage/contact read | LOW | CONFIRMED — collect-only. **Never claimed**: homepage detection measured ~50% false positives against real sites in the source system's records. Qualifies a prospect for a human look; copy stays silent. |
| HIRING_ROLE | A live job posting / careers listing for a named role | Site careers page via Firecrawl; listing job data | MEDIUM | CONFIRMED (in live use — your sweep flow job-posting input) |
| RUNNING_ADS | Google Ads / Meta pixel fingerprints present on the site | Firecrawl homepage HTML | MEDIUM | PROPOSED |
| INCUMBENT_AGENCY | A marketing agency's "site by" credit in the footer — someone is already paid to do this | Firecrawl footer read | MEDIUM | PROPOSED |
| CONTACT_FORM_ABSENT | No contact form found on homepage or contact paths | Firecrawl read | LOW | PROPOSED — collect-only (absence is hard to prove) |

## People & reachability signals

| Code | Definition | Detection | Precision | Status |
|---|---|---|---|---|
| DECISION_MAKER_NAMED | A named person with a target title (owner/GM/operator) is publicly identifiable | Site team/about pages, listing data, CRM | MEDIUM | PROPOSED (the rubric scores this from run data either way; the signal row formalizes it) |
| OWNER_ON_DOOR | The business or domain carries the owner's surname | Name/domain comparison | LOW | PROPOSED — collect-only (an inference, never claimed) |
| EMAIL_GRADE | Best email for the named contact, graded verified / risky / guess / invalid | Pattern derivation from the company's own published addresses + verifier verdict | HIGH for the *grade itself* (it is a measurement of our data quality, not a claim about their business) | CONFIRMED |

## Governance notes

- **Status changes are the owner's.** A PROPOSED → CONFIRMED move, a precision-class change, or a new code gets recorded here with a date and the reason.
- **Class changes need evidence.** A signal moves up a class only with a measured false-positive rate from our own runs (e.g. 30 human-checked instances), recorded here. NO_ONLINE_BOOKING's LOW class is evidence-based and stays until our own checks say otherwise.
- **Retirement is allowed.** A signal that stops discriminating (everyone has it, or it stops predicting replies) gets marked RETIRED with a date rather than silently dropped — the observation history stays readable.
