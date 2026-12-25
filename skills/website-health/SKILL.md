---
name: website-health
description: "Use for recurring website health checks: verify HTTPS, sitemap, robots, structured data, and page integrity; apply safe maintenance procedure; and learn from documented fleet failures such as permission-caused outages and missing DNS."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Website Health

One skill for keeping a small-business WordPress site healthy: reachable, fast,
secure, indexed, readable, and honestly measured. It merges the former
site-health-audit, technical-seo, website-performance, website-accessibility,
website-security-maintenance, website-analytics, website-super-bundle, and
website-design-plugins skills. For writing/conversion copy and local Google
work, use **local-website-growth**. For trust rules that outrank everything
here, use **home-service-trust-design**.

Back up before any change to a live site.

## The audit (per site, every item pass / fail / not-checked — never blank)

Verdict per site: **green** healthy · **yellow** fix this round or next ·
**red** fix now (costing calls, trust, or security).

1. **Reachability & HTTPS** — homepage + contact/booking page return HTTPS
   200 at the final URL; cert valid (record days to expiry); one canonical
   host, HTTP→HTTPS in one hop. *Red:* site down, cert expired, booking page
   erroring. *Yellow:* cert <30 days, redirect chain >1 hop.
   *Worked example (Dec 2026):* a sister service site served two different
   homepage variants depending on how it was reached — canonical-host
   defect, caught by fetch comparison, not by looking at one URL.
2. **WordPress state** — core current (within one minor), PHP supported,
   pending update count, backup exists and dated, every admin account known.
   *Red:* unknown admin, no backup, core >1 minor behind with a security
   release pending. *Yellow:* updates pending, backup >30 days old.
3. **SEO basics** — search-engine visibility ON; sitemap returns 200 and is
   submitted in Search Console; money pages have unique title + meta, one H1,
   no `noindex`. *Red:* money page noindexed/deindexed, sitemap broken.
   *Yellow:* duplicate titles, thin page, growing "crawled not indexed" cluster.
   *Worked example (Dec 22, 2026):* the flagship roofing site passed from a
   full corpus capture — sitemap live at 393 URLs, robots.txt 200 with zero
   disallow rules, schema verified in the served HTML (see Fleet records).
4. **Speed** — mobile lab check (median of 3 runs, method stated) on homepage
   + top service page. Targets: LCP ≤2.5s, INP ≤200ms, CLS ≤0.1, page weight
   ≤2MB, hero image ≤200KB. *Red:* booking page >5s or LCP >4s. *Yellow:* any
   money page LCP >2.5s.
5. **Google & local** — business profile live and accurate (categories, hours,
   service area, phone match the listing kit); review count/average/newest
   date recorded; GA4 conversions (call taps, form submits) firing, test date
   recorded. *Red:* profile suspended, wrong phone anywhere, conversions
   broken. *Yellow:* newest review >30 days (red at >60).
6. **Trust spot-check** — above-the-fold 10-second test (trade + town, owner,
   tappable phone, proof strip matching Google exactly, real hero photo, price
   range, warranty, 3-step process, locality). Real photos only; no
   pre-content popup; no stale seasonal copy. *Red:* invented-looking proof,
   wrong phone number. *Yellow:* missing above-fold element (named gap).
7. **Conversion plumbing** — phone tappable everywhere on mobile; sticky call
   element present, not covering content; form test-submitted this round and
   delivery to the business inbox **confirmed**, test entry deleted. *Red:*
   form not delivering. *Yellow:* form >5 fields, estimator lead path untested.
8. **Accessibility floors** — body text ≥16px; contrast ≥4.5:1 body (aim 7:1
   on money pages — sunlight), ≥3:1 large text; tap targets ≥44×44px, primary
   call buttons 56px+ tall; visible focus; no information by colour alone;
   every content image has descriptive alt text (decorative = empty alt);
   motion respects `prefers-reduced-motion`; every form field has a visible
   label and plain-language errors; phone fields `type="tel"`.

## Fleet records — worked examples from real rounds

Dated findings from the owner's own fleet. Names withheld; the numbers and
failure modes are the record. Use them as the pattern for what a finding
looks like when it is real.

- **Dec 15, 2026 — platform exit.** Every site in the fleet was rebuilt from
  WordPress to hand-coded static pages in one migration: 2,118 pages total
  across the fleet, including service/town micro-pages. The audit now runs
  against static builds; the WordPress procedure below is the pre-exit
  record, kept for sites still on WordPress.
- **Dec 15, 2026 — deploy incident, proven restore.** A deployment tarball
  carried wrong file permissions (dirs 2770 / files 660); extraction applied
  them and the site served 403 on every page for ~30 minutes. Fix proven in
  production: normalize permissions (dirs 755 / files 644) before tarring,
  every time. Standing deploy rule since.
- **Dec 21, 2026 — down found by the round, not by a customer.** One fleet
  site was found DOWN from a server-side fault during a routine check. Same
  round: a photos subdomain on another business found with no DNS record at
  all. Reachability checks cover subdomains, not just the apex.
- **Dec 2026 — two homepages, one site.** A sister service site served two
  different homepage variants depending on how it was reached. Canonical-host
  defect; caught by fetching both ways and comparing, per audit item 1.
- **Dec 22, 2026 — flagship verified from capture, not settings.** The
  flagship roofing site, checked from a full corpus capture: homepage HTTPS
  200; llms.txt live (8,466 bytes); sitemap live at 393 URLs; robots.txt 200
  with zero disallow rules; JSON-LD (RoofingContractor + Organization +
  FAQPage) verified in the served HTML, not in a settings screen.
- **Flagship scale, dated measurement.** 114 service/town micro-pages on the
  flagship roofing site. Fleet AEO (AI-answer) re-measurement is a dated,
  scheduled round, not a vibe — a result without a date and a prior round to
  compare against is not a measurement.

## Technical SEO detail

- **Baseline:** permalink structure stable (never change live without a
  redirect plan); exactly one SEO plugin; robots.txt returns 200, blocks no
  money page or uploads, names the sitemap.
- **Crawl health:** status-sweep every sitemap URL; flatten redirect chains
  >2 hops; every indexable page self-canonicalizes; every money page ≤3
  clicks from home with ≥1 contextual in-content link; orphan pages get
  linked or leave the sitemap; archive/search pages noindexed or excluded.
- **On-page:** title unique, ~50–60 chars, keyword + town on service/town
  pages; meta unique, ~150–160 chars, service + town + one concrete proof or
  offer; exactly one H1 matching the page's service + town; hierarchical
  headings; real file names and alt text on images; service/town pages under
  ~300 words of unique copy are thin — flag, never pad.
- **Indexation:** compare sitemap count vs indexed count. Money page not
  indexed after 14 days: check robots → canonical → noindex → internal links,
  in that order, then request indexing. "Duplicate without user-selected
  canonical" clusters mean thin/near-duplicate town pages — merge or
  differentiate.
- **Schema:** LocalBusiness/trade type on the homepage with name, phone,
  service area, hours matching the listing kit; FAQPage schema only where the
  FAQ is visible and identical in substance; review/aggregate-rating schema
  ONLY from real on-platform reviews. Validate in the rendered HTML — schema
  in a settings screen is not schema.
- **Mechanics:** read state before writing (post/meta lists); writes are
  escaping-safe with a byte-check read-back; scripts and structured data go in
  external files (e.g. a must-use plugin), never inline in page content.

## Speed fixes, in payoff order

1. **Images** (the #1 cause): resize to display size (hero ≤1920px wide),
   compress (~quality 80), WebP where the stack supports it, width/height
   attributes set, lazy-load below the fold only — never the hero.
2. **Cache:** page cache on for public pages; purge after any content change
   and re-warm money pages; confirm the cache HIT header on a live fetch
   before claiming caching works.
3. **Asset weight:** audit what CSS/JS actually loads on a money page;
   dequeue what the page doesn't use. One optimisation stack only —
   overlapping cache/minify plugins are a finding.
4. **Fonts:** self-host or system stack where possible; `font-display: swap`;
   preload only the one hero-critical file; verify visually that the intended
   font renders (no silent fallback).
5. **Third-party embeds** (maps, review widgets, chat): lazy- or click-to-load;
   an always-on widget costing ~1s of INP is removed, not optimised around.
6. **Motion:** animation libraries load only on pages that use them, reduced
   on touch and `prefers-reduced-motion`, never delaying LCP.

Report speed honestly: same pages, same method, before/after, median of 3,
lab vs field labelled, cache state declared. Never report a "fix" without the
paired measurement.

## Safe WordPress maintenance

*Note (Dec 15, 2026): the owner's fleet exited WordPress on Dec 15, 2026 —
every site was rebuilt as hand-coded static pages. This procedure is the
pre-exit record, kept for WordPress clients/sites still on it.*

1. **Back up first:** database export + the files being touched, to a dated
   backup folder. Verify the dump is non-trivial in size — a 0-byte backup is
   no backup. Keep the pre-change copy of any edited page content alongside.
   A backup never test-restored is a hope: prove one restore per site and
   record the date.
2. **Record current versions** (core, plugins, theme) before touching anything.
3. **Update in order:** plugins (small related batches, never all-at-once on a
   money site) → theme → core last.
4. **Verify after each batch:** homepage, one service page, booking page all
   200; no PHP errors in the served HTML; form still renders; purge cache and
   re-fetch. Any failure → roll back from backup immediately and report.
   *Worked example (Dec 15, 2026):* a deploy tarball carried wrong
   permissions (dirs 2770 / files 660) and the site served 403 on every page
   for ~30 minutes — proven fix: normalize to dirs 755 / files 644 before
   tarring, every time.
5. **Hygiene (monthly):** every active plugin is used, maintained, and the
   only one doing its job; inactive plugins/themes deleted (inactive code is
   attack surface); no `admin` username; credentials only from the password
   vault, never in files or chat; check uploads for PHP files (never
   legitimate — red); checksum-verify core after any suspicion. No
   nulled/pirated plugins or themes, ever. No live PHP edits without this
   procedure — child-theme/mu-plugin is the only customisation route.
6. **Forms & mail:** test-submit monthly; delivery confirmed in the business
   inbox, not assumed; delete the test entry.
7. Host outage ≠ site defect — check whether the site still serves before
   reporting a site problem.

## Analytics without vanity

- **Setup (once, then quarterly):** one analytics property per business, tag
  firing on every page (verify in served HTML + realtime view), the property
  is the one reports are read from; Search Console domain property verified,
  sitemap submitted; conversions defined and **test-fired** (call taps, form
  submits, estimator completions). Analytics with traffic but no conversion
  events is a finding, fixed before any reporting.
- **Monthly read (the only standing report):** (1) outcomes first — calls,
  form submits, bookings, this month vs last; (2) search — clicks, impressions,
  top 5 queries/pages, striking-distance queries (positions 5–15 with real
  impressions) into the fix queue, coverage errors; (3) reviews — count,
  average, newest date; (4) Core Web Vitals pass/fail per template, not a
  sitewide average; (5) changes log beside the numbers, movement attributed
  honestly or labelled unattributed.
- **Rules:** every figure carries source + period + comparison. No vanity
  headlines (raw pageviews, follower counts, bounce alone). Small numbers
  reported as small numbers. Bad news same format and prominence as good —
  a tracking break is reported the day it's found, with the valid/invalid
  ranges stated. No fake precision on sampled data. Never add trackers,
  pixels, or heatmaps without the owner's word — each is a speed cost and a
  privacy surface.
- Every monthly read ends in fixes, a filed gap, or an explicit "healthy"
  verdict per site — a read with no outcome was not a read.

## Building or redesigning a page (workflow)

1. **Brief:** business, trade, towns, listing-kit facts, real assets on hand
   (photos, prices, reviews). Missing facts are named gaps from the start.
2. **Design:** one coherent design system and one theme direction per site;
   components from a maintained library; restrained motion per the speed
   rules; all inside the accessibility floors above and
   human-centered design reference limits where they apply.
3. **Copy:** local-website-growth structures, owner voice; titles/metas per
   the on-page checks.
4. **Local wiring:** profile services/areas match the site, review link
   verified, citations queued (local-website-growth).
5. **Build:** back up first, hand-coded HTML/CSS, scripts external, escaping-
   safe writes, byte-check read-backs, purge cache.
6. **Pre-ship passes:** generic-slop audit (would this page pass for any
   business? then it's filler — rewrite) → trust audit → accessibility floors
   → speed check → conversion checklist (local-website-growth).
7. **Verify:** real screenshot + interaction pass, desktop and mobile.
8. **Instrument:** analytics setup verification before calling it launched;
   full audit (this skill) within 7 days.

## Monthly round (workflow)

For each live site: run the audit → fix reds in the round with the owning
section above → schedule yellows with an owner and a date → monthly analytics
read → one report: per site — verdict, reds fixed, reds open (blocker named),
outcome numbers with source + period. Audit records are the source of truth,
never memory.
