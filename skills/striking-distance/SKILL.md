---
name: striking-distance
description: "Use to turn first-party query data into a build list: identify striking-distance queries, separate patch-existing-page work from build-new-page work, and size thresholds from your own impressions instead of borrowed promises."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Striking Distance — his own query data, two lists, measured

**What it is:** a recurring sweep of each property's Google Search Console data that answers two questions with first-party evidence: which existing pages are close enough to page 1 that a small patch can move them (PATCH), and which searches carry proven demand that no page on the site deserves yet (BUILD). It is the Google-organic twin of the AEO answer-first doctrine, run on the one dataset SEO data API cannot provide: his own query-level impressions, clicks, and positions.

**What it is not:** the video's headline. "2,000 more clicks a week" is unverifiable marketing — no site, case, or source was ever named for it, and the property this was tested on earned 64 clicks in 16 months total. On the owner's real scale this method yields a handful of small wins per cycle. Its bigger value is BUILD-list discovery: demand proven by his own impressions, with no page built for it. See Calibrated expectations.

## The live test — what your business's data actually showed (Dec 15, 2026)

yoursite.com, last 16 months, Google Search Console:

| Cut | Queries | Impressions | Clicks | Avg position |
|---|---|---|---|---|
| Whole property | 789 | 20,019 | 64 | 41.8 |
| 8+ word queries | 15 | 58 | 0 | — |
| 5+ word queries | 270 | 1,795 | 0 | 48.3 |

- **No query anywhere near "thousands of impressions."** The single largest query in either cut carried 48 impressions. Any threshold copied from the video ("find questions with thousands of impressions") returns an empty list on his properties — the thresholds in this skill are rescaled to his data, deliberately.
- **PATCH list (positions 8–15, the real striking distance):** "roof leak repair near me" 27 imp @ 11.5 · "service keyword + your service area" 25 @ 12.7 · "service keyword + town" 15 @ 12.3 · "service keyword + your service area" 12 @ 13.4 · "service keyword + town" 10 @ 11.1.
- **BUILD list (real impressions, deep positions, no page earning them):** "residential storm damage roof repair" 48 @ 37.6 · "roof repair for storm and wind damage" 45 @ 59.8 · "service keyword + your service area" 44 @ 52.5 · chimney-leak town queries at 30–35 imp @ 47–76.
- **Noise confirmed in the raw pull:** fill-in-the-blank exam queries ("for roof slopes from 2:12 to 4:12, there should be ___ layer(s)…") — test-prep traffic, not leads — and out-of-area towns (Henderson and Rochester, your state are not his; Paris, your service area, your service area, your service area are). Both get excluded by rule, below.

## The method — per property, in order

| # | Step | Notes |
|---|---|---|
| 1 | **Pull** — GSC Performance → Search results, last **16 months**, Queries table | Access is via the owner's signed-in browser session; there is no GSC API key on file. Read-only — the sweep never changes a setting. |
| 2 | **Cut** — run both regex filters (below), sort each by impressions descending | Two cuts, always both: town pages rarely see 8+ word queries, so the 5+ cut is where his data lives. |
| 3 | **Split** — sort the results into PATCH and BUILD lists by the thresholds below; apply the exclusions | Exclusions are part of the step, not an afterthought. |
| 4 | **Cross-check** — run every BUILD candidate through SEO data API search volume (the `seo-data-api` skill) before it is recommended | GSC proves demand on his property; SEO data API sizes the whole market. A build needs both signals or an explicit note that volume is negligible-but-proven. |
| 5 | **Queue** — present both lists with impressions, positions, and (for BUILD) volumes as approval drafts/findings | Applying a list is the owner's tap. The sweep itself never patches or builds a page. |
| 6 | **Re-measure** — next monthly cycle, same pull, compare positions on every patched query | Fold the verdict into the AEO re-run report (~Jan 15, 2027 cycle) so organic and answer-engine results stay one scoreboard. |

### The regex cuts — RE2 forms only

```text
8+ words:  ^(?:\S+\s+){7,}\S+$
5+ words:  ^(?:\S+\s+){4,}\S+$
```

**Warning:** the commonly circulated form `^((\S+\s+){7,}\S+$` has an unbalanced parenthesis and Error-500s in Search Console. It appears in the source video's screenshots and in the owner's own screenshot of it. Never paste it — use the RE2 forms above. In GSC: add filter → Query → Custom (regex) → Matches regex.

### The thresholds — calibrated, do not inflate

| List | Rule | Action it proposes |
|---|---|---|
| **PATCH** | Average position **8–15** AND impressions **≥ 10** (16-month window) | On the already-ranking page: add the query **word-for-word as a heading** and answer it directly in the **first 2 sentences** under it. Patch goes through the site's own generator + deploy path — never a hand-edit of live HTML. |
| **BUILD** | Impressions **≥ 20** AND average position **> 15** AND **in service area** | Candidate new micro page (service × town pattern the fleet already uses). Recommended only after the SEO data API cross-check (step 4). |
| **Exclude** | Exam/test-prep phrasing (fill-in-the-blank, "___ layer(s)", quiz-style), navigational junk, and **out-of-area towns** | Dropped silently from both lists; noted in the run log so the exclusion is auditable. |

**Service area (in/out rule):** your service area, your service area, Paris, your service area, your service area, your service area, and the surrounding Madison / Fayette / Clark / Bourbon county area are IN. Anything else is OUT unless the owner has named the town for that business (e.g. a site whose footprint is explicitly wider). When a query's town is ambiguous, it goes on neither list — it is surfaced as a question, not a build.

### What a patch is — and is not

- A patch adds the verbatim question heading + a direct answer built **only from real job records and published site facts** (prices he has set, services he performs, towns he serves). No invented statistics, no borrowed numbers from the video or any case study, no claim the business cannot back on the page.
- A patch is not a rewrite. One query, one heading, one tight answer, through the generator. If three PATCH queries land on the same page, they are three headings on that page in one generator pass — not three separate deploys.
- A patch that loses position two measurement cycles running is flagged as a revert candidate for the owner's call (see R-52 kill criteria). The sweep never reverts on its own.

## Calibrated expectations — printed plainly

- Per property per cycle, expect **single-digit PATCH candidates and a small BUILD list**, most carrying tens of impressions, not thousands. That is the honest yield at his scale, and it compounds: each patched page that climbs from 12 to 6 is worth more than its raw click count because it is a service × town page a homeowner lands on ready to call.
- The BUILD list is the strategic output. A query with 48 impressions at position 37.6 is Google stating, in his own data, that homeowners search this and his site has nothing for it. New pages built on proven demand beat pages built on keyword-tool guesses.
- This lane does not touch the measured AEO gaps (GBP, aggregator listings, review volume). It is the organic-search complement to that work, not a substitute — same doctrine as `stat-led-press` gate 4.

## Access and tooling notes

- **GSC access:** his signed-in browser session only (the account that owns the properties). No API key, no service account on file — do not invent one, and do not ask the owner for his Google password (never retry a saved password the provider has rejected). If the session is signed out, the sweep reports the block and stops for that property.
- **SEO data API:** volume cross-checks run under the `seo-data-api` skill's rules (his topped-up account, spend logged). Volume is a sizing signal for BUILD candidates, never a replacement for the GSC evidence. **SERP-wall rule (Dec 16, 2026):** Google walled off signed-out search past page 3 and SEO data API hard-capped Google Organic at 30 results — any third-party rank read beyond position 30 is STALE until vendors adapt; GSC positions (this sweep's evidence) are first-party and unaffected.
- **Generators:** your business patches/builds go through `[local path] (build.py + its deploy path, chmod-before-tar rule in its README). Other fleet sites use their own source folders and documented deploy paths from the WordPress-exit program. A list item is never applied by editing the live host directly.
- **Cadence:** the sweep runs weekly as routine R-52 (spec in `[local path]); the measurement verdict lands monthly with the AEO re-run.

## What this skill is not

- Not an auto-optimizer. It produces lists; the owner approves; the generators apply. Any version of this that patches pages on its own is out of process.
- Not a keyword-research tool. SEO data API-only brainstorming without GSC evidence is the old way and produces pages for demand nobody proved.
- Not a promise machine. The video's numbers ("2,000 clicks a week", "Page 2 → No. 1") are never quoted as expectations — in reports, in copy, or in conversation with the owner.
- Not a Klint AI workflow. The source video funnels to Klint (the creator's own company, undisclosed in-video); Klint's standing verdict is WATCH, SkillSpector before any trial. This skill runs entirely on his GSC session and his SEO data API account.

## Field Results — proof, not theory

Field result (verified, Dec 2026): run on a single-location Kentucky roofing company, this system moved money keywords in Google's top 10 from 0 of 72 to 2 of 72 in one week (Dec 14 -> Dec 21, 2026, weekly SEO data API snapshots) — both new entries landed in the top 3, including a #3 ranking for the company's emergency-repair keyword. Zero rankings that existed were lost in the same window.
