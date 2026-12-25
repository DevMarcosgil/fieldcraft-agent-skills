---
name: keyword-page-playbook
description: "Use to plan content from real query evidence: cluster searches by intent, pair each cluster with one canonical page, apply the elements proven on ranking pages, and refuse pairings where no query evidence exists."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Keyword ↔ Page Playbook — pair the page to the proven query, build to the proven pattern

**What it is:** the method that connects the owner's own Search Console evidence to his page builds. It pairs each flagship property's top impression-earning query clusters to the actual pages in that site's inventory, distills what the ranking pages share into one page spec (three variants), and runs the pipeline that turns a striking-distance BUILD candidate into a page brief written against the nearest paired winner — keyword in, brief out, in the pattern of pages that already earn impressions.

**What it is not:** a keyword-research method. Nothing enters this pipeline from keyword tools alone — a candidate exists only because GSC showed real impressions on the owner's own property (that is the `striking-distance` skill's output, routine R-52). SEO data API sizes the market for a candidate; it never originates one.

## The living-data rule — skill is method, doc is data

- **The pairings live in the doc:** `[local path] — 51 cluster → page pairings across 11 properties (CPS: 0, by evidence), the 12-element pattern with per-element citations, the three variants, and the observed-defect list. R-52 cycles refresh the doc's pairings as new pulls land.
- **This skill is the procedure.** When the skill and the doc disagree: **the doc's dated data wins for facts** (impressions, positions, which pages exist), **the skill wins for procedure** (how a pairing, brief, or gate is done). Never carry a pairing, impression count, or page fact from this skill or from memory — read the doc, and treat its numbers as dated the day of its pull.
- **Honesty marks carry over:** in the doc, **QV** = query-verified (query, impressions, position from the pull). **Every target page is structure-matched** — paired by URL slug / page topic from the built inventory. The pull is query-level, not page-level, so no pairing claims a verified ranking page until the batch-prep check below runs.

## The pairing procedure — per property, in order

| # | Step | Notes |
|---|---|---|
| 1 | **Pull** — GSC query data via the `striking-distance` method (16-month window, both regex cuts, PATCH/BUILD split with exclusions applied) | Access via the owner's signed-in browser session only; read-only. R-52 runs this weekly; a pairing refresh starts from its latest lists. |
| 2 | **Cluster** — group the property's queries into topic clusters (variants of one intent count as one cluster, impressions combined) | Town ambiguity is resolved here, not later: an ambiguous town (your service area's "franklin ky" — Franklin County vs the town of Franklin) is AMBIGUOUS and never gets paired or built; it is surfaced to the owner as a question. |
| 3 | **Structure-match** — pair each cluster to the page(s) in the site's built inventory (`dist/` output) whose slug/topic targets it; stamp every pairing **structure-matched** | If no page targets the cluster, the pairing is a BUILD candidate (or UNPAIRED if scope is unclear — e.g. your site's 855-impression "an out-of-scope query example," held for the owner's scope call). Record nearest-pattern pages for unpaired clusters. |
| 4 | **Confirm the ranking page** — at batch prep, in GSC: query → **Pages tab**, check which page Google actually credits for the cluster's lead query | This check is what converts a structure-match into a working pairing. **No patch is applied and no brief is finalized before it.** If Google credits a different page than the structure-match, the confirmed page wins and the doc's pairing is corrected in the same pass. |
| 5 | **Watch the collisions** — where two pages pair to one cluster, run `seo-detective` procedure #2 (cannibalization scan) before strengthening either | Standing example: your site's `/closing-cost-guide/` vs `/closing-costs/`. One cluster gets one strengthened page, not two competing ones. |
| 6 | **Write it back** — updated pairings, lanes (PATCH / BUILD / HELD / UNPAIRED), and flags go into the playbook doc with the pull date | The doc is the single record. A pairing that exists only in a chat message does not exist. |

**Lane rules that fall out of pairing:** some properties' pairings change the work type. Masonry's clusters land at positions 21–75 on pages that already exist — briefs there strengthen the paired page, they don't create new ones. A property with no query evidence gets no pairings (CPS, Dec 15: zero striking-distance queries, off-topic impressions — pairing without evidence would be fabrication; it enters only after its drift/relevance lane produces real data).

## The pattern — what his ranking pages share (summary)

The full spec with per-element citations (which built pages each element was observed on) is §2 of the playbook doc. This is the working summary a brief is written against:

1. **Title formula** — `Service in Town, ST | Differentiator` (proof-flavored suffix: "Photo Quote", "Written Verdict", "Repair-First").
2. **H1 = the query family, near-verbatim** — service + town in plain words; the target query is readable from the H1 alone.
3. **Answer + action strip directly under the H1** — first screen answers the searcher's situation and puts the phone in front of them.
4. **Explicit quick-answer block** — a labelled "Quick answer:" paragraph with the sourced number up front (the fleet's best version: Your Shop's cleaning-cost page — verbatim-question H1, "(Sourced, 2026)" in the title).
5. **Cost section inside the first three H2s** — never buried.
6. **A local-specifics section naming the county/place** — pure local texture under its own H2.
7. **Question-form headings carry the structure** — H2s/H3s written as the searcher's actual questions.
8. **FAQ block** — question H3s + FAQPage schema.
9. **The verdict block** — a named promise section ("Photo First. Written Verdict Always.") stating how the job is worked and evidenced, mid-page before the FAQ (where the property uses one).
10. **Schema stack, two tiers** — Tier A (your business, your site, your site, your site): Article + FAQPage + business type + Person + WebPage/WebSite (+ Service). Tier B (template sites): business type + FAQPage only. A brief names the property's tier.
11. **Internal-link mesh** — every page joins the property's cross-link block ("Services by Town" family) and carries the mesh's link density; the back-link updates ship in the same generator pass as the new page.
12. **Depth** — ranking-shaped pages run ~600–2,100 words. Below ~600 is the fleet's weak-page signature (CPS's ~267-word, no-H1 town page is the counter-example).

**Observed fleet split (Dec 15):** the g.page review link is present on your business/your site/your site pages and absent on sampled your service area/Tree/Masonry/your service area/Gutter pages — a brief follows the property's observed treatment unless the owner directs otherwise; the `website-copy-system` brand files govern the exact CTA blocks and words.

### The three variants — a brief picks one

- **Variant S — Service × Town** (your business towns, your service area, Tree ×2, Masonry, your service area, Gutter): elements 1, 2, 3, 5, 6, 8, 11. The workhorse.
- **Variant C — Cost / Answer page** (Your Shop `/start/` + `/data/`, Masonry `-cost-` family, your business cost pages): elements 4 + 7 lead — verbatim-question H1, quick-answer block with the sourced figure, line-by-line breakdown H2s, a "what the number does not include" honesty section.
- **Variant G — Guide / Diligence page** (your site land guides, your site buyer guides, your site process guides, your business code guides): elements 3, 7, 8 + Article schema; long-form (1,400–2,100 words), checklist-ordered H2s, "Last updated" line.

**Routing rule:** a cost-question query always routes to Variant C regardless of property; a process/diligence query routes to Variant G; everything else defaults to Variant S.

## The pipeline — BUILD candidate in, page brief out

### Input contract (one record per candidate — no record, no brief)

| Field | Source | Rule |
|---|---|---|
| Query (verbatim) | GSC pull via R-52 | Exact searcher phrasing; becomes the brief's heading seed |
| Property | R-52 | One of the 12 GSC properties |
| Impressions / avg position | GSC, 16-month window | BUILD gate from the `striking-distance` skill: imp ≥ 20 AND position > 15 — do not inflate |
| Service-area verdict | R-52 exclusions | IN / OUT / AMBIGUOUS — AMBIGUOUS never enters; it goes to the owner as a question |
| SEO data API volume | `seo-data-api` skill, run at batch prep | **Gate: no volume check, no brief.** GSC proves demand on his property; SEO data API sizes the market. Negligible-but-proven is allowed only with that note written on the brief |
| Paired winner | Playbook doc §1 | Nearest existing pairing for the same property + cluster; supplies the variant and the internal-link targets |

### The matching step

1. Look the candidate up in the doc §1. Cluster already paired → the brief strengthens or extends the paired page's family (Masonry's rule: existing page, more depth). Cluster unpaired → match by property + topic to the nearest paired winner on the same property.
2. Take the variant (S / C / G) from the routing rule above.
3. Pull internal-link targets from the paired winner's mesh: the property's hub, sibling town/service pages, and the cross-link block the new page must join and be added to.

### Output contract — the page brief

One brief per approved candidate: target query verbatim + cluster variants it must also answer · heading seed (query word-for-word as H1 for Variant C; service × town formula for S) · answer block (direct answer in the first 2 sentences under the H1 — PATCH doctrine applied at birth; for C, the labelled quick-answer block with the sourced figure) · section list (the variant's elements in order) · **facts sheet** (every number the page will state, each with its source — real job records, published site facts, the brand's copy file; no invented statistics, no borrowed case-study numbers) · schema set (the property's tier) · internal-link targets (out-links + the existing pages that must link back) · CTA set (per the brand's copy file in `website-copy-system`, which governs the words).

### The five gates — none optional

1. **SEO data API cross-check before any brief is written.**
2. **the owner's tap per batch.** Briefs queue as approval drafts per property batch; the pipeline never builds on its own. Each site's batch is its own tap.
3. **Generator-only execution.** Briefs are executed through the property's own generator (`build.py` + its documented deploy path) — never a hand-edit of live HTML, never an edit on the host. Tarball deploys follow the chmod-before-tar rule in the site's README.
4. **Ranking-page verification** for any brief touching an existing page's family — GSC query → Pages tab first (pairing procedure step 4).
5. **Re-measure next cycle.** Every built page's query is re-pulled on the next R-52 cycle and folded into the monthly AEO re-run scoreboard. A build that loses ground two cycles running is flagged for the owner's call, never silently reworked or reverted.

## Cross-references — who does what

- **`striking-distance`** — the input engine: produces the PATCH/BUILD lists this skill pairs and briefs. Its thresholds, regexes, and exclusions govern; this skill does not restate or override them.
- **R-52 (Striking Distance Sweep routine)** — the refresh engine: weekly runs re-pull the data that updates the playbook doc's pairings and re-measures built pages (gate 5).
- **`seo-detective`** — procedure #2 (cannibalization scan) feeds pairing step 5; its other procedures (index truth, decay watch) can reprioritize which pairings get worked first.
- **`website-copy-system`** — governs the words: brand design + copy files, page recipes, CTA blocks, banned phrases. A brief from this skill is executed under that skill's copy rules, never around them.
- **`seo-data-api`** — the volume gate (gate 1) runs under that skill's rules and spend logging.

## What this skill is not

- Not a pairing database. The pairings, impressions, and pattern evidence live in the playbook doc and age with each pull — quoting them from this skill or from memory is how stale numbers ship.
- Not an auto-builder. It produces briefs; the owner approves per batch; the generators apply. Any version of this that builds pages on its own is out of process.
- Not a licence to pair without evidence. A property or cluster with no GSC impressions gets no pairing and no brief — absence of data is a finding, not a gap to fill with guesses.
- Your Shop rule applies to every page this pipeline produces for it: never claim a product was AI-made.

## Field Results — proof, not theory

Field result (verified, Dec 2026): run on a single-location Kentucky roofing company, this system moved money keywords in Google's top 10 from 0 of 72 to 2 of 72 in one week (Dec 14 -> Dec 21, 2026, weekly SEO data API snapshots) — both new entries landed in the top 3, including a #3 ranking for the company's emergency-repair keyword. Zero rankings that existed were lost in the same window.
