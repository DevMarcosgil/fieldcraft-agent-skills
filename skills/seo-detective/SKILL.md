---
name: seo-detective
description: "Use when rankings or traffic move: separate stale third-party reads from first-party data, date every finding, check decay against seasonality, and state the procedure behind every number."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# SEO Detective — evidence first, verdict second

**What it is:** the investigation layer for the whole fleet. Striking-distance answers "which queries deserve a patch or a build." This skill answers the questions around it: Is Google even holding our pages? Are our own pages fighting each other? What died, when, and what did we ship that week? What do the winners of a query have that we don't? Where is the evidence — GSC, SEO data API, the server logs, the generators' own output — and what verdict does it actually support?

**The detective rule:** every procedure below names its evidence source and the verdict that evidence can produce. A procedure that cannot point to its numbers does not produce a finding — it produces a question, labelled as one. Holmes didn't guess; neither does this skill.

**What it is not:** a second striking-distance. The long-query regex method, the PATCH/BUILD thresholds, and routine R-52 live in `striking-distance` and are not restated here. This skill feeds that one (absence gaps, decay flags, winner deltas all land as R-52 inputs) and consumes its outputs (patched queries are this skill's decay-watch subjects).

## Data honesty — read before quoting any number

- GSC data is **delayed ~2–3 days** and the most recent days are partial. Never present a current-week dip as a finding until the window has closed.
- GSC **samples and anonymizes**: rare queries are withheld ("anonymized queries"), so query-table totals never fully reconcile with chart totals. Report the gap when it matters; never force the numbers to match.
- Positions are **averages** across devices, locations, and days. An average position of 11.5 is a distribution, not a rank. Say "average position" every time.
- **Third-party rank reads beyond position 30 are STALE** (Dec 16, 2026): Google walled off signed-out search past page 3 and SEO data API hard-capped Google Organic at 30 results (see the `seo-data-api` skill's SERP-wall section). Until vendors adapt, any vendor position >30 is unreliable — GSC and Map Pack data are first-party, unaffected, and are the trusted source.
- **The GSC Generative AI report is first-party too** (procedure 17): AI Overviews + AI Mode performance by page, impressions since June 2026 and **clicks + CTR since Dec 1, 2026**. It is Google-only (it says nothing about ChatGPT/Perplexity/Claude) and carries no question-level data — it complements the `AEO playbook` prompt sampling, never replaces it.
- Every findings list carries: property, date window, pull date, and the procedure number that produced it. A number without those four is not a finding.

## Core repertoire — the seven standard procedures

### 1. Index truth audit

- **Navigation:** GSC → Indexing → Pages. Then Indexing → Sitemaps.
- **Method:** record Indexed count vs Not indexed count and the full Not indexed breakdown by reason (Crawled – currently not indexed · Discovered – currently not indexed · Duplicate without user-selected canonical · Alternate page with proper canonical tag · Excluded by 'noindex' · Not found (404) · Page with redirect · Soft 404 · Blocked by robots.txt — whichever appear), with counts and up to 15 example URLs per material reason. From Sitemaps: each submitted sitemap, URLs discovered, errors.
- **Verdict it produces:** per-property **indexed %** (indexed ÷ submitted/discovered) and the ranked list of rejection reasons. "Crawled, not indexed" at scale on generated town pages = Google judging them thin/duplicative — a template problem, not a submission problem. A high Duplicate-without-canonical count = the generator is emitting near-identical pages and Google is picking its own winner.
- **Fleet stakes:** your generated pages exist; if a third were never indexed, every other SEO tactic is polishing two-thirds of the fleet. This audit runs first on any property that has never had one, your business first.

### 2. Cannibalization scan

- **Navigation:** GSC → Performance → Search results → Queries tab → click a query → Pages tab.
- **Method:** for every query with meaningful impressions (≥10 in 16 months, or top 50 by impressions, whichever is wider), list every one of his pages ranking for it with per-page impressions, clicks, and average position. Flag every query where **2+ of his own pages** hold real impressions.
- **Verdicts, one per flagged query:** **Merge** (two pages want the same intent and neither is strong — combine into the better URL, redirect the other), **Differentiate** (the pages serve genuinely different intents that the copy fails to separate — sharpen titles/headings until each owns its query), or **Canonical-fix** (a duplicate/canonical defect is splitting the signal — a generator fix, not a content fix). A query with one dominant page and a second page under ~5% of its impressions is not cannibalization — it's noise; say so.
- **Output:** the flagged-query table with the verdict and the evidence for it. Merges and redirects are gated fixes (Governance).

### 3. Decay watch

- **Navigation:** GSC → Performance → Search results → Compare (last 3 months vs previous 3 months).
- **Method:** Queries and Pages tabs, sorted by clicks difference (then impressions difference where clicks are too sparse to read — on his scale they usually are). Flag anything down ≥30% on impressions with a real base (≥20 impressions in the earlier period), plus any page that fell out of the top 20 average positions entirely.
- **Verdict it produces:** the dying-before-they're-dead list — pages/queries losing ground while recovery is still cheap. This is also the **re-measure instrument for R-52**: every patched query from `striking-distance` is a named decay-watch subject the following cycle; a patch that loses position two cycles running is flagged as a revert candidate for the owner's call, never reverted by the sweep.
- **Caution:** seasonality is real in roofing (storm season vs winter). A decline that matches the same period last year is weather, not decay — check the 16-month view before flagging.

### 4. Title-vs-content diagnosis

- **Navigation:** GSC → Performance → Search results → Pages tab (and Queries tab for the page's main query).
- **Method:** for pages averaging position **1–10** over the window, compare CTR against the rough norm for that position band. A page holding position 3–5 with CTR near zero is not losing on content — searchers see it and skip it.
- **Verdicts, kept as two separate queues:** **Title queue** — position is fine, CTR is not → the fix is a title + meta description rewrite (cheap, generator-level, no new content). **Content queue** — CTR is proportionate but position is stuck → the page itself must earn more (that's striking-distance PATCH territory or a rebuild). Never let a title problem consume a content budget, or vice versa.
- **Output:** two queues, each page with position, CTR, impressions, and the norm it was judged against.

### 5. Links report read

- **Navigation:** GSC → Links → Top linked pages (internal) · Top linking sites + Top linking text (external).
- **Method:** internal — list the pages Google weights most by internal-link count and compare against the money pages (the roof estimator, the pricing pages, the contact/quote paths). External — inventory every real linking site and the anchor text used.
- **Verdicts:** **Starved money pages** — a money page sitting far below template pages in internal links is a generator fix (nav, footer, and in-content link rules), because internal links are the one ranking input entirely in his control. **Anchor reality** — external anchors show what the world thinks the site is; a mismatch between anchor themes and target services is a positioning finding, not a link-building task. This procedure never produces an outreach list — link buying and outreach campaigns are out of scope here.

### 6. Branded vs non-branded split

- **Navigation:** GSC → Performance → Search results → Queries → filter: Query → Custom (regex) → Matches regex, using the brand pattern for the property (e.g. your business: `acme roofing|acmesite` — build the pattern per business from its real name variants, including common misspellings found in the raw query list).
- **Method:** pull the window twice — branded filter in, branded filter excluded (Doesn't match regex) — and record clicks/impressions for each side.
- **Verdict it produces:** the **non-branded number is the growth metric**. Branded traffic measures reputation he already has; non-branded measures discovery. Report per property per period as a two-line scoreboard (branded / non-branded, with the delta vs the prior period). A property whose growth is all branded is not growing — it's being remembered.

### 7. Post-deploy index verification

- **Navigation:** GSC → URL inspection (per URL).
- **Method:** after any micro-page batch deploy on any fleet site, sample the new URLs (all of them if ≤10, else a random 10 + every money page in the batch) **3–7 days after deploy** and inspect each: indexed, crawled-not-indexed, or not found. Record the batch, the sample, and the hit rate.
- **Verdict it produces:** a per-batch **index hit rate**. A sample that comes back unindexed is not shrugged off — it escalates in order: (a) is the URL in the submitted sitemap? (b) does any live page link to it (see procedure 11)? (c) does procedure 1 show the same rejection reason property-wide? The escalation result, not the assumption "Google will get to it," is the finding.

## The detective section — nine advanced procedures

### 8. Timeline forensics

- **Evidence:** his deploy history — dated builds and deploys recorded in `[local path] each site's README (e.g. `[local path]), and the WordPress-exit baselines in `[local path] — overlaid on GSC period comparisons (procedure 3 at multiple window widths).
- **Method:** for any material impressions/clicks movement, pull the deploy log for the 2 weeks before the movement starts and line the dates up. GSC has no native annotations; **the correlation is the procedure**, and it is labelled correlation, never causation, until a second property or a second occurrence repeats the pattern.
- **Verdict it produces:** "deploy X on <date> is associated with +/−N impressions beginning <date>" — the fleet's institutional memory of what its own changes do, so winning moves get repeated and losing moves get rolled back instead of forgotten.

### 9. The dog that didn't bark — competitor absence gap

- **Evidence:** SEO data API (per the `seo-data-api` skill) — competitor keyword/ranked-keyword pulls for the named rivals per market (from the AEO/market baselines, e.g. your business's competitor set in its Your Platform baseline).
- **Method:** build the union of queries rivals earn impressions/clicks on; subtract every query where his property has *any* GSC presence. What remains is absence: demand he is not even in the room for. Rank the remainder by SEO data API volume, filter to service area and services he actually performs.
- **Verdict it produces:** the **outer ring of the BUILD list** — striking-distance BUILD finds demand he already touches; this finds demand he has never touched. Absence items enter the same gate: volume check, then the owner's tap, then a build. Absence is not automatically opportunity — a rival ranking for a service he doesn't offer is a dog that shouldn't bark.

### 10. SERP winner profiling

- **Evidence:** SEO data API live SERP pull for the target query (top 10 organic + map pack + AI features present), then the winners' pages themselves.
- **Method:** for each winner record: page type (service page, location page, blog, directory), approximate length, schema types present, review count/rating where shown, GBP presence for local winners. Lay his page beside the median winner on the same fields.
- **Verdict it produces:** the **delta list** — the specific, evidenced differences between his page and the pages Google already chose (missing schema type, no reviews surface, wrong page type entirely). The delta list is the fix list; "write better content" is not a finding and never appears.

### 11. Internal-link graph autopsy

- **Evidence:** the site generators' own output — the fleet is generated (build.py per site), so the link graph is **exactly knowable** from the built HTML, no crawler estimates needed.
- **Method:** parse the built site: inlinks per URL, outlinks per URL, click depth from the homepage. Flag: **orphans** (zero internal inlinks — only reachable via sitemap), **starved money pages** (estimator/pricing/contact with fewer inlinks than the median content page), **hub concentration** (a few pages hoarding links that template rules could spread).
- **Verdict it produces:** the generator-level fix list (nav/footer/in-content link rules) that procedures 1, 5, and 7 keep pointing at. An orphan micro page explains its own "crawled, not indexed" — Google was never shown a door.

### 12. Crawl-log forensics

- **Evidence:** Hostinger server access logs for the domain (hPanel log download or the host's log files — read-only pull, his hosting).
- **Method:** filter to Googlebot user-agents; per URL: visit count in the window, last visit, status codes returned. Cross against procedure 1's reasons and the sitemap.
- **Verdict it produces:** **ground truth behind "crawled, not indexed"** — whether Googlebot visits a page weekly and declines it (a quality/verdict problem) or hasn't visited in months (a discovery problem — see procedures 7 and 11). Also catches status-code lies: pages returning 404/500 to Googlebot while looking fine in a browser, and crawl budget burned on parameter/junk URLs.

### 13. Legacy-URL archaeology

- **Evidence:** GSC → Indexing → Pages (Not found 404 examples), GSC Links (external links pointing at dead URLs), and the pre-migration WordPress URL inventories in the WordPress-exit site sources/baselines.
- **Method:** collect legacy WordPress-era URLs that still (a) receive impressions in GSC, or (b) hold external links per the Links report, or (c) return 404 while matching a service/town the fleet still serves. Map each to the nearest live page by intent — not by string similarity.
- **Verdict it produces:** the **redirect recovery list** — old equity (links, residual rankings) currently dying on 404s, recovered with redirects to the nearest live equivalent. A legacy URL with no impressions, no links, and no live equivalent is left dead, on the record, deliberately.

### 14. Citation-chain forensics (AEO side)

- **Evidence:** the AI answer itself (ChatGPT/AI Overviews, per the `AEO playbook` run method) + the source pages it cites, fetched and read.
- **Method:** for a prompt where an AI names a rival and not him: capture the answer, list every cited source, and profile those pages (what fact, number, or framing the answer lifted). Compare against his nearest page on the same fields. This extends the Dec 15 claims audit method from his pages to the pages that beat him.
- **Verdict it produces:** the **citation delta** — the specific asset the cited page has that his doesn't (a quotable stat, a thorough About fact block, a directory listing, a review count), which becomes a claims-audit-style fix list. "AI doesn't know us" is not a finding; the named missing asset is.

### 15. Storm correlation

- **Evidence:** `[local path] (county storm history — Madison Co. is the storm county) × GSC impressions on storm queries (storm damage, emergency repair, tarp, leak) by week.
- **Method:** align historical storm dates per county with the impression spikes on matching queries; establish the lag (event → search spike → how many days it lasts) per service area.
- **Verdict it produces:** the **publish-ahead calendar** — storm and emergency pages for a county get built/refreshed *before* its pattern season and re-verified (procedure 7) so they are indexed and waiting when the spike comes, instead of being built during it. A spike with no indexed page is recorded as a miss with a date on it.

### 16. Identity consistency sweep

- **Evidence:** the citation targets and listings per business (Your Platform Citations tool records, GBP, the major directories) read against the business's canonical NAP (name, address, phone) as published on its own site.
- **Method:** list every variant found — old names, split identities, wrong phone, suite/format drift — with where each variant lives. The standing example: **Your Business's split identity** (flagged in the WordPress-exit owner rollup) — one business presenting as two is a ranked-signal leak, because every citation system splits the credit.
- **Verdict it produces:** the **variant burn-down list** — each variant, its locations, and the correction for each, ranked by the authority of the source carrying the wrong version. Corrections are outward changes and stay gated.

### 17. Generative AI report read

- **Evidence:** GSC → Performance → Generative AI report (AI Overviews + AI Mode combined), exported by page: impressions, clicks, CTR. Companion: GSC Insights → AI query groups (topic-level impression-share bands, added Dec 1, 2026).
- **Method:** pull the report for the property's current measurement window alongside the standard Search results export, same dates. Compare per-page AI impressions/clicks against the page's organic line: pages earning AI impressions but no clicks are citation-without-visit (the answer used the page and kept the user); pages with AI clicks are the ones the answer actually sends traffic to. For core-update reads, use **two closed windows** — a full week after the rollout completes vs the pre-update baseline — never a mid-rollout window (Google's own guidance: wait at least a week after completion; the Dec 2026 update completed Dec 18, 2026). Triage losses by shape: impressions + position both down = a competitor's page got picked instead; impressions flat + clicks down = the title/snippet stopped earning the click — fix the title first.
- **Verdict it produces:** the **AI-visibility delta list** — per page, whether Google's AI surfaces are gaining or losing him, with the loss shape named, feeding the fix list (customer/money pages first). This is the Google half of the AEO scoreboard; the ChatGPT sampling in `AEO playbook` remains the other half.
- **Adopted:** Dec 18, 2026, from a studied short-form video breakdown, on the owner's go-ahead.

## Governance — how findings become fixes

- **Access:** GSC only through the owner's signed-in browser session, read-only. No API key or service account exists for GSC — do not invent one, do not ask for his Google password, and **never retry a saved password the provider has rejected**. A signed-out session ends the run for that property with the block reported, not worked around.
- **SEO data API** work (procedures 9, 10) runs under the `seo-data-api` skill's rules on his account, spend logged. Server logs (procedure 12) are read-only pulls from his own hosting.
- **Output law:** every procedure outputs a **findings list** — items with numbers, sources, windows, and a named verdict each. No vibes, no "SEO health" scores, no borrowed benchmarks presented as his data.
- **Fixes are separate, gated steps.** Generator patches, redirects, title rewrites, canonical fixes, and citation corrections each need the owner's tap per batch unless he has pre-approved that batch in words. A findings list is never its own authorization — the same doctrine as R-52 (findings queue; application is his call).
- **Sibling map:** query/regex method + PATCH/BUILD lists → `striking-distance` (routine R-52). AI-answer visibility → `AEO playbook`. Citation submissions themselves → the Your Platform Citations tool and the listing kit (`[local path]). This skill investigates; those execute.

## What this skill is not

- Not an auto-optimizer, a rank tracker, or a reporting dashboard. It produces evidence and verdicts; the owner decides; the generators and tools execute.
- Not a substitute for the AEO program. Organic evidence and answer-engine evidence are different scoreboards (procedure 14 is the bridge, not a merger).
- Not a link-building or outreach skill. The Links report is read as evidence; nothing here buys, begs, or brokers links.
- Not a promise machine. No procedure in this skill outputs a forecast of clicks, ranks, or revenue — it outputs what the evidence shows and what to fix, in that order.

## Field Results — proof, not theory

Field result (verified, Dec 2026): run on a single-location Kentucky roofing company, this system moved money keywords in Google's top 10 from 0 of 72 to 2 of 72 in one week (Dec 14 -> Dec 21, 2026, weekly SEO data API snapshots) — both new entries landed in the top 3, including a #3 ranking for the company's emergency-repair keyword. Zero rankings that existed were lost in the same window.
