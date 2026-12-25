---
name: full-gambit
description: "Use for a single-prospect campaign: research the business, build a concrete opportunity around a real gap, protect the full deliverable behind a paid unlock, and track delivery without giving the paid asset away."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# The Full Gambit — one prospect, one procedure, offer to client

**What it is:** everything Your Agency does to turn a stranger's business into a signed your CRM client, written as a single ordered runbook. A gambit run is not done when the page renders. It is done when the audit is verified, the PDF is premium, the page is live with the [your unlock price] report unlock in place (and no free PDF path anywhere), the videos are produced and posted, the job is on the your CRM board, and the owner has reviewed anything that will leave the building.

**The two lanes (Step 0 decides which one you are in):**

| | OUTBOUND lane | INBOUND lane |
|---|---|---|
| Who | A prospect the owner (or a sweep) picked | A buyer who found us |
| Entry | Step 1 research, free | Pays **[your unlock price]** at `youragency.example.com/ai-growth-audit/`, then submits the intake form |
| The report | The page's findings summary is free; the full report unlocks for **[your unlock price]** (same Stripe link, prospect-tagged) | The same full report, paid for |
| Gate | **the owner reviews everything; NOTHING sends without his tap** | Payment is the buyer's own act; delivery follows the paid order |
| your CRM start | Job created at **Prospect Found** | Job auto-created at **Audit Running** on payment + intake |
| Endgame | Same for both: Call Booked → Offer Made → Signed → Onboarding → Live Client → Review + Referral | Same |

Everything from Step 1 onward is shared machinery. The lanes differ only in how the job enters the pipeline and who approved the first touch.

---

## Step 0 — Open the job and pick the lane

1. **Outbound:** create the prospect's job in the your CRM **Your Agency pipeline** at stage **Prospect Found** (see Step 6 for the pipeline). Note the source (sweep, referral, the owner's pick) on the job.
2. **Inbound:** the [your unlock price] page does this itself — Stripe payment + intake form → job auto-created at **Audit Running**, carrying the buyer's intake answers. Your job starts at Step 1 with the intake as the first input. Never re-charge, never re-ask what the intake already answered.
3. Record the prospect's canonical facts on the job before any research: legal/trade name, website(s), town/area, trade, owner names **only as published on their own site** — never invent a contact name. (an example prospect precedent: owners Graham and Indy are named because their own testimonials name them; where a site names nobody, the materials address the business, not a guessed person.)

## Step 1 — Research + verified audit (the evidence pack)

Live checks only. Every number in every later asset traces to a dated line in this pack.

1. **Fetch the prospect's site(s) live** (curl/fetch, dated). Record: homepage byte size, meta description verbatim, JSON-LD/schema present or absent, H1 count, homepage lead-capture forms (count), robots.txt bytes, sitemap.xml bytes/URL count, llms.txt bytes. Empty files (0 bytes) and empty sitemaps are findings, not assumptions — measure them.
2. **Intent winners:** run the real searches a customer would run (their service + town, their event/category terms) and name who actually wins, with the numbers shown on the results (review counts, prices, "free" offers). The pattern to surface: who captures the lead the prospect doesn't (free offers, guide content, citation layer).
3. **Reputation surface:** review counts and ratings where publicly visible; the top result for "[name] reviews" — including a bad one if that's what's there. Report a lone complaint **factually as a review-volume problem**, never adjudicated, never repeated as established fact about their work.
4. **Market frame:** 2–4 sourced market figures (industry reports, dated) that make their gap expensive — category size/growth, typical ticket/job values, sponsor/benchmark pricing where relevant. Each figure carries its source name.
5. **What they did right:** real commendation material with their real numbers (registrant counts, ratings, credentials, years). The gambit opens with commendation — generic praise fails the run.
6. **Honesty lines are mandatory:** where a number is not publicly measurable (traffic, rankings history, revenue), the pack says so in those words ("not publicly measurable — needs Search Console access") and no later asset may upgrade it into a claim.
7. Advance the job to **Audit Running** (outbound lane) and file the evidence pack where the run's other assets can cite it.

## Step 2 — Higgsfield themed art (the prospect's brand world)

1. **Extract the prospect's brand world first** from their own site: dominant palette, accent metal/color, typography feel, imagery mood. (Precedents: an example prospect — midnight navy + brass gold, premium virtual-event; an example prospect — charcoal + copper, contractor photography.)
2. Generate in **Higgsfield, Nano Banana 3** (0.5 credits/image, plan credits — never the API wallet without flagging): one themed piece **per section** of the PDF/page (hero + one per content section, typically 5–7 images), plus the stills the videos and page need. Prompts specify the prospect's palette and world, photorealistic or photographic-art direction, 16:9 unless the slot says otherwise.
3. **the owner's presenter still** (his saved Soul element) is generated in the prospect's world for the page's presenter slot, and is captioned on-page as a **generated portrait** — never passed off as a photograph of a shoot.
4. Every generated image is captioned/alt-texted as generated wherever it ships. Download finals into the run's asset folder (`<your-workspace-path>`) with numbered names so the page and PDF builds reference stable files.

## Step 3 — The PDF (the paid full report — never given away)

The proof asset — and a product. Since the owner's Dec 17, 2026 ruling the full report is **not given away**: the prospect page shows the findings summary free, and the complete report unlocks for **[your unlock price]** (Step 4.4). The PDF is never attached to a message, never linked at a public URL, and never sent free; it moves only after a verified [your unlock price] payment, through the token-gated delivery endpoint. It is still built to be shared *by its buyer* — if the named prospect never uses it, whoever they hand it to can feed it to their AI, and the expertise still lands on Your Agency.

1. **Styled from the prospect's own website** — their palette, their typography feel, elevated to premium print standard (strong cover, real hierarchy, generous whitespace, typeset tables). It must not look like an AI template: no generic gradient clip-art look. (Precedents: an example prospect audit in their midnight navy/brass gold with serif display; an example prospect audit in their charcoal/copper with condensed uppercase display.)
2. **Structure:** commendation with their real numbers → verified findings (the Step 1 pack, nothing added) → the competitor picture, named → the fix, mapped finding-by-finding → scenario math where used, labeled **"Scenario — not a promise"** → what your CRM installs → one CTA (Book a 20-Minute Call, [your phone]).
3. **15–30 second rule:** every section conveys its whole idea in 15–30 seconds of reading — one idea per section, the section's themed art carrying it, tight scannable copy.
4. **Evidence standard:** every claim sourced and dated inside the document (a sources line/colophon is fine); honesty lines from Step 1 carried verbatim; no invented metrics, testimonials, or results.
5. **Copy-paste finale (mandatory, last section):** a clearly boxed plain-text block the reader can copy in one grab and paste into their own AI — who they are, what was found, the fixes, step by step. **Your Agency attribution lives INSIDE the paste block** ("Prepared by Your Agency, your state's AI consultant — if you want this done for you instead, that's your CRM: [your phone]") so the brand travels wherever the data travels.
6. **No your CRM/rent price anywhere in the PDF.** Price exists only at the call (Step 7).
7. Verify the built PDF: page count, file renders, spot-check pages visually. Advance the job toward **Gift + Page Ready** as the page (Step 4) completes.

## Step 4 — The youragency.example.com landing page

The prospect's page lives on the owner's own domain, in the Your Agency site system — not as a loose artifact.

1. **Build pattern:** the site source is `<your-workspace-path>` — `build.py` generates the site; **back up build.py first** (dated `.bak`), then add the page as a **NEW_PAGES tuple** so header/footer/nav/schema/sitemap come from the shared `page()` wrapper. Site design system: warm paper `#F7F4EE` / pine `#0C2B23` / emerald `#00A878`, Fraunces headlines. The page wears Your Agency clothes; the prospect's brand world appears in the art and the PDF, not by re-skinning the site.
2. **Page anatomy (in order):** opener Short (Step 5) → commendation → verified findings (Step 1) → who they're up against (named competitors) → the system we'd install (their pipelines, mapped) → themed section art throughout under the 15–30 second rule → the product video → the [your unlock price] full-report unlock → one CTA (call/text [your phone]). Any demo board shown is labeled **DEMO** with role-labeled records — no invented names on demo records.
3. **Video behavior (exact):** the opener **autoplays once, muted, NO loop**. The product video sits behind a **big CLICK PLAY call-to-action** — nothing plays until tapped.
4. **The [your unlock price] unlock (never a free form-gated download):** the full report is sold, not gated behind a form. The mechanism (live on the an example prospect page since Dec 17, 2026 — copy it exactly):
   - The PDF file lives **outside the web root** on the server (`~/youragency-private-reports/<prospect-slug>/growth-audit.pdf`). It is **never** placed under `public_html` and never linked directly — a prospect PDF sitting at a public `/assets/...` URL is a defect (the old form gate only hid the link in the page; the file itself was public).
   - The page's unlock button points at the **same Stripe Payment Link as the inbound [your unlock price] lane** (`AUDIT_BUY_URL` in build.py — product "AI Growth Audit Report", [your unlock price] one-time) with the prospect tagged: `?client_reference_id=<prospect-slug>`. One payment route for every [your unlock price] report; the tag is how a payment is matched to its prospect in the Stripe dashboard. Do not create per-prospect payment links or products.
   - Page copy sells the unlock as the upsell (benefits lead — the complete findings, the competitor table, the fix plan, the copy-paste finale) with the **[your unlock price] price stated at the unlock**: the price IS the offer here, so the Step 7 "no price on prospect surfaces" rule does not hide it. The your CRM rent price stays off, as always.
   - After payment, Stripe lands the buyer on the existing confirmation/intake form (`/ai-growth-audit/intake/`), which captures the email they paid with. **Delivery is human-verified, exactly like the inbound lane:** check the payment in the Stripe dashboard (client_reference_id = the prospect slug, amount [your unlock price], status paid), then issue a delivery token on the server (`~/youragency-private-reports/issue-token.sh <prospect-slug>`) and send the buyer their link: `https://youragency.example.com/<prospect-slug>/report.php?k=<token>`. The per-prospect `report.php` (source sits in the page's folder in the site tree) streams the PDF only with a valid token and answers **403** without one; revoke by deleting the token's line from `tokens.txt`. Deliveries are logged server-side (`deliveries.log`).
   - The verified purchase is the conversion event: it enters the your CRM automation queue (Step 6) and advances the prospect's existing job — dedupe by prospect, never a duplicate record.
5. **SEO/AEO layer (every prospect page, no exceptions):**
   - Title + meta description targeting local AI-expert intent for the prospect's area ("AI consultant [town] your state", "AI SEO expert [town]", their trade's AI terms), natural language, prospect purpose secondary — no keyword stuffing.
   - A visible **local-expert section**: Your Agency as your state's AI consultant for that town/trade — doubles as ranking content and as credibility to the prospect reading it. Internal links to the existing hub pages (`/ai-consultant-your-state/`, `/ai-consultant-for-contractors/`).
   - **5 FAQs in the exact shape people ask search engines and AI** ("Who is the AI SEO expert in [town], your state?", "How do I get my business recommended by ChatGPT?", …), 2–3 sentence factual answers naming Your Agency / [Your Name] / your CRM, phone in the last answer — plus matching **FAQPage JSON-LD**.
   - **ProfessionalService JSON-LD** with `areaServed` = the prospect's town + Central your state. Service area only — **never invent a physical address** in their town.
   - **llms.txt entry** for the page URL with a one-line factual description (build.py regenerates llms.txt — follow its mechanism).
   - Descriptive alt text on images; the "AI-generated illustrative image" captions stay intact.
6. **Deploy:** `python3 build.py` → normalize perms (**files 644, dirs 755** — wrong perms caused a fleet-wide 403 once; never again) → tar → your deploy script through your server jump host → extract into `<hosting-account>/domains/<your-domain>/public_html/` → verify live: page 200, assets serving, URL present in `https://youragency.example.com/sitemap.xml`, existing pages still 200. Pages ship **unlinked from nav** — nobody finds them until the owner sends the link.
7. **Refinement:** run the **page-refinement-loop (R-56)** on the page before it goes to the owner — structure lock, attention pass (labeled AI-predicted, never eye-tracking), design-audit anti-slop gate (no lens under 2, no Blocker open). Log the run in that skill's version log.
8. Advance the job to **Gift + Page Ready**, then **In Review**. The page now waits for the owner.

## Step 5 — Videos (AI Shorts — the standard route)

**The standard (the owner's ruling, Dec 17, 2026):** prospect videos are produced with the **AI Shorts skills** — the `your-crm-shorts-engine` skill is the production standard for an example prospect and **every future gambit run**. the owner is NOT the face of these videos: Muse narrates; no twin, no face footage. The HeyGen twin trilogy is the **alternate route** (end of this step), used only when the owner names it for a specific prospect.

The engine's format rules govern production — do not restate or improvise them: **Muse narration in the your narration voice** (generate_podcast pipeline; the voice_id is confirmed in the helper's output — a substituted voice is a failed build, not a ship), **animated B-roll with a new visual at least every ~10 seconds**, **SFX synthesized and mixed low under narration**, **bold burned-in captions with the hook on frame 1**, **vertical 1080×1920**, and verification by **ffprobe (1080×1920, H.264 + AAC) + volumedetect (mean ≈ −22 dB)** before anything uploads. A file that fails either check is rebuilt, not uploaded.

1. **Scripts first — the gambit argument in Shorts form.** The three-beat argument survives the format change:
   - **Intro:** the prospect named + the harness in one breath (jobs, customers, estimates, money, follow-up on one board; *you bring the brain, your CRM is the body*) → "Here's what we found — and how to fix it."
   - **Findings (roasty):** commend a bit, roast the gaps, **name the competitors** who are beating them, with their numbers from the Step 1 pack.
   - **The Fix (hopeful):** the system we'd install, then the mandatory ending: the full picture is in the full report on this page; it unlocks for [your unlock price]; it's written so they can hand it to **their own AI** and fix half of it — or get your CRM and we take care of the rest. Close: Book a 20-Minute Call.
   The beats may ship as one assembled prospect Short or a short sequence of Shorts; either way every piece meets the engine standard and carries **no your CRM/rent price**.
2. **Produce per the engine recipe** (your-crm-shorts-engine Step 2): narration → visuals → captions → SFX → assembly → verification, exactly as that skill specifies — with the visuals drawn from this run's Step 2 themed art and generated clips in the **prospect's brand world** in place of the channel's your CRM-world slots.
3. **Page placement:** the opener Short is the page opener; the full prospect video is the product video behind the CLICK PLAY call-to-action (Step 4.2–4.3 behavior unchanged).
4. **YouTube:** upload to **BOTH channels** — Your Agency (https://www.youtube.com/@yourchannel) and the product channel (https://www.youtube.com/@yourchannel) — with the engine's metadata + cover standard (Step 4 of that skill): full title formula (hook | search phrase), the description template with the call CTA, 3 display hashtags, misspelling-only tags, category set, **"No, it's not made for kids,"** comments on, the AI-use disclosure answered per the engine's realism rule, and the designed first frame as the cover. **Cloud browser only** for uploads — the device browser cannot drive YouTube Studio's file input (settled Dec 16, 2026). Channel creation is done (Dec 16, 2026); never claim subscribers/views that don't exist.
5. **Captions:** burned in by design; if a transcript is added, it comes from the known script text verbatim — never fabricate one, never leave an old script under a video it no longer matches.

### Alternate route — HeyGen twin trilogy (only when the owner names it for a prospect)

Format source of truth for this route: `<your-workspace-path>`. One assembled vertical video per prospect.

1. **Scripts first, all three, each clip ≤ 840 characters** (HeyGen web cap ≈ 1 minute per clip — split long parts into Part 1 / Part 2 clips rather than trimming the argument):
   - **Intro Short:** "Hi, my name is the owner, with your CRM. We shot this product demo for [NAME]." + the harness in one breath (jobs, customers, estimates, money, follow-up on one board; *you bring the brain, your CRM is the body*) → "Here's what we found — and how to fix it."
   - **Video 1 — Findings (roasty):** commend a bit, roast the gaps, **name the competitors** who are beating them, with their numbers from the Step 1 pack.
   - **Video 2 — The Fix (hope):** the system we'd install, then the mandatory ending: the full picture is in the full report on this page; it unlocks for [your unlock price]; it's written so they can hand it to **their own AI** and fix half of it — or get your CRM and we take care of the rest. Close: Book a 20-Minute Call.
2. **Render on the website, on plan minutes** (never the API wallet without flagging — it auto-reloads real money): the owner's **Digital Twin** ("[Your Name]", black-suit look), his **cloned voice**, **Confident tone, 1080p** (both are Pro-tier; if a render comes back 720p or default-tone, that's a deviation to disclose, not ship silently). Free-plan renders carry the **HeyGen watermark** — disclose it wherever a free render ships.
3. **4K upscale pass** (the owner approved Dec 16, 2026): HeyGen Apps → **Upscale Video**, Precise engine (Topaz Starlight), 4K output, ≈2 credits/second from the plan balance. If credits run out mid-pass, stop and report which videos made it — never buy credits to finish.
4. **Stitch** Intro + V1 + V2 with **ffmpeg** into the single vertical video; verify streams with ffprobe (real audio track or it isn't done). The opener on the page is the twin opener itself; the stitched trilogy is the product video behind CLICK PLAY.
5. **YouTube:** upload the stitched video to **BOTH channels** — Your Agency (https://www.youtube.com/@yourchannel) and the product channel (https://www.youtube.com/@yourchannel) — with the kit from the Offer to Client System board (3-word-max thumbnails, navy/amber, description template with the call CTA). Channel creation is done (Dec 16, 2026); never claim subscribers/views that don't exist.
6. Captions: if a transcript is added, it comes from the known script text verbatim — never fabricate one, never leave an old script under a video it no longer matches.

## Step 6 — your CRM: pipeline, automation queue, conversion flows

The machine that converts. Built once in your CRM for Your Agency; every gambit run uses it.

1. **The Your Agency pipeline — 12 stages:**
   **Prospect Found → Audit Running → Gift + Page Ready → In Review → Sent → Call Booked → Call Done → Offer Made → Signed → Onboarding (First 7 Days) → Live Client → Review + Referral.**
   Outbound jobs enter at Prospect Found (Step 0); inbound [your unlock price] jobs enter at Audit Running (payment + intake). A job moves only on a real event — a stage is never advanced to make the board look busy.
2. **The purchase is the queue:** a verified [your unlock price] report unlock (Step 4.4) — and the buyer's post-payment confirmation form — enters the automation queue and **creates or advances the prospect's job** (dedupe by prospect) with a follow-up task for the owner. A TEST fill is labeled TEST and closed/deleted per your CRM norms after verification.
3. **Conversion Flows — APPROVAL-DRAFT ONLY, always.** AI drafts, human approves; nothing in any flow auto-sends. The set:
   - *Form Filled* → thank-you + audit-walkthrough offer, queued as drafts; follow-up task on the job.
   - *Call Booked* → pre-call brief task for the owner (their numbers, their competitors, the offer stack for this prospect).
   - *Offer Made* → follow-up cadence drafts (the bid-follow-up pattern — value first, no pressure scripts).
   - *Signed* → onboarding checklist fires: the First-7-Days tasks (workspace setup, their pipelines configured, their AI connected, first routine live).
   - *Live Client* → review ask + referral ask drafts after a delay (review asks say "a repair"-style plain language adapted to their trade; personalize with the actual work done).
4. **Verify every your CRM write by re-reading the board** — job codes, stage, flow names/ids recorded in the run's notes. A write that can't be read back didn't happen.
5. Standing routines that feed and tend this pipeline: **R-55 AI-Allergic Prospect Sweep** (finds prospects who'd never search for this — feeds Prospect Found), **R-56 Page Refinement Loop** (Step 4.7), Speed-to-Lead, Follow-Up Cadence, Dormant Mining, Review→Referral, Morning Board.

## Step 7 — The offer (offer stack, price at the call only)

1. **Dream outcome in the prospect's words** (events: a sold-out, sponsor-funded event machine; contractors: the most-reviewed shop in their town, every lead on one board). Specific outcome language leads every asset.
2. **The named stack** — each component presented as its own product, never one blur of "software": the Growth Audit · the Demo Board built on *their* business · the Your Agency micro-site/page with prospect video · their pipelines configured · Speed-to-Lead · the Review Engine · Follow-Up Cadence + Dormant Mining · the First-7-Days done-with-you build · the Marketplace listing (they set their price; platform takes 5%).
3. **Value equation, all four levers:** outcome ↑ (named, theirs), likelihood ↑ (the audit itself is the proof — real evidence, sourced), time delay ↓ (working board in 7 days), effort ↓ (they bring their own AI; the build is done with them).
4. **Scarcity is structural and real: max 3 businesses per trade per area.** State it as a fact of the model wherever the offer appears. Urgency only from the prospect's own real deadline (an exhibitor cutoff, a review-volume race) — never a manufactured countdown.
5. **The your CRM rent price is NEVER on a prospect page, PDF, or video.** It is given at the call: **[your monthly price] self-hosted / [your monthly price] hosted** (the harness is a rental; self-hosted = their own AI, their own container/VPS, self-setup, adapt freely). These figures are INTERNAL — they appear in operator materials only, never in anything a prospect can see before the call. The one price that does appear on a prospect page is the report's own **[your unlock price] unlock** (Step 4.4) — that price is the offer at that button, not the rent.
6. **Guarantee:** none is published until the owner approves the exact wording. The standing proposal (his call, Dec 16, 2026): "Board live with your pipelines in 7 days, or the setup work continues free until it is." Until he says the word, materials carry no guarantee.

### The decoy-pitch opener — the conversation that builds the stack

The stack above is not pitched cold. In the first real conversation (the call, or the walk-in), it gets built from the prospect's own problem list, surfaced by the decoy-pitch opener (Deseno, HL Pro Tools — steal logged Dec 23, 2026):

1. **Open with the decoy:** pitch one small, binary offer you expect them to refuse — Deseno's example is **missed-call text-back**. The right decoy is a have-it/don't-have-it problem (the stack is full of them — Speed-to-Lead is the same family): small enough that "no" costs them nothing, real enough that "yes" is a fine outcome.
2. **The "no" is the mechanism, not a failure.** A refused decoy drops their guard — you asked for something small and took no for an answer gracefully — and they start volunteering what is actually bothering them. The transition line pattern: *"Fair enough — that's not the thing for most [trade]s I talk to. What have you been meaning to take care of, marketing-wise?"* Then stop talking. Their list, in their words, is the raw material for item 1 above (dream outcome in the prospect's words) and decides which stack components lead.
3. **Build the offer from their list, not your pitch.** Every problem they named maps to a stack component in item 2; lead with the components that answer *their* list, in *their* order. A component they didn't ask about stays in the stack but doesn't lead. If their list names a problem the stack doesn't solve, say so — the honesty-lines rule (Step 1.6) applies to conversations too.
4. **Honesty floor — the decoy is a genuine offer, never bait.** It must be real, deliverable, and priced as stated: if they say yes, you deliver it gladly at those terms, full stop. A decoy you wouldn't want to sell is a fake offer, and a fake offer makes the whole gambit a bait-and-switch — prohibited. Pick decoys you'd be happy to have accepted (that's why stack components make the best decoys: a yes is just the offer starting early).

## Step 8 — The Send gate and measurement

1. **In Review means STOP.** Outbound: the owner reviews the page, PDF, and videos; only his tap moves the job to **Sent** and anything leaves. Inbound: the paid lane delivers the report per the paid order — that delivery is the product working as sold, not an outbound send.
2. After send/delivery, the pipeline runs on real events (Step 6.1) and the conversion flows draft; the owner approves every outbound message.
3. **Measure/Compound (Cold Outreach Engine's last stage):** log the run — what was verified, what shipped, gate scores, video ids, job code — into the run notes and the relevant skill version logs (page-refinement-loop for the page pass). A lesson learned goes into this skill or the format spec the same day; an unlogged run did not happen.

---

## Hard rules (no exceptions, either lane)

- **the owner reviews before any send.** Nothing — page link, PDF, video, message — goes to an outbound prospect without his tap. Approval unlocks a DRAFT/send step; it never widens scope.
- **Verified facts only.** Every number sourced and dated from the Step 1 pack; scenario math labeled "Scenario — not a promise"; attention output labeled "AI-predicted attention — not eye-tracking."
- **The full report is never given away.** No free PDF on any prospect page, no public PDF URL, no free attachment — the complete report moves only after a verified [your unlock price] payment, delivered through the token-gated endpoint (Step 4.4). The page's findings summary stays free; the report is the product.
- **No your CRM/rent price** on any prospect page, PDF, video, or description. Price at the call only. (The report's own [your unlock price] unlock price is the one price that DOES appear on a prospect page — it is the offer at that button.)
- **DEMO labels** on every demo board/record; no invented names, testimonials, screenshots, reviews, subscribers, or results anywhere.
- **Premium design standard:** prospect-styled PDFs, themed art captioned as generated, the design-audit ship bar (no lens under 2, no Blocker open). If it looks like AI slop, it fails and gets rewritten.
- **Spend discipline:** Higgsfield generations spend plan credits (Nano Banana 3 = 0.5 cr/image); Shorts narration and video run on Muse's own tools per `your-crm-shorts-engine`. On the alternate HeyGen route only: renders run on plan minutes, the 4K upscale spends plan credits (~2 cr/sec), and the **HeyGen API wallet auto-reloads real money — flag before any API-route generation**. Never buy credits/plans mid-run to finish a pass; report the gap instead.
- **Forms never promise email delivery** on youragency.example.com until the Hostinger DNS fix lands (the owner's own sign-in step); fills are read from the server log / your CRM queue.
- **your CRM writes are verified by re-reading the board.** Flows are approval-draft only — a flow that sends on its own is a defect, not a feature.

## Run checklist (tear-off)

```
Lane: outbound / inbound ([your unlock price])     Prospect: ____________     Job code: ________
[ ] Step 0  Job open in Your Agency pipeline, canonical facts recorded
[ ] Step 1  Evidence pack complete — live checks dated, honesty lines in
[ ] Step 2  Higgsfield art in prospect's brand world, captioned, downloaded
[ ] Step 3  PDF — prospect-styled, 15–30s sections, copy-paste finale w/ attribution, no price
[ ] Step 4  Page live on youragency.example.com — autoplay-once opener, CLICK PLAY product video,
            [your unlock price] report unlock (Stripe link + client_reference_id; PDF off the public web;
            token-gated delivery endpoint 403s unpaid), SEO/AEO layer complete,
            R-56 pass logged, job at In Review
[ ] Step 5  Shorts produced to the your-crm-shorts-engine standard (your narration narration,
            animated B-roll, burned captions, ffprobe + volumedetect verified) → both channels, full metadata
[ ] Step 6  Pipeline/flows verified by board re-read; form-fill path tested (TEST labeled)
[ ] Step 7  Offer stack on assets; scarcity stated; zero price on prospect surfaces
[ ] Step 8  the owner review → his tap → Sent; run logged
```

## Version log
- **v1.3 — Dec 23, 2026 — Decoy-pitch opener added to Step 7** (steal from the Deseno / HL Pro Tools interview ingest, Dec 23, 2026): the offer conversation opens with a small genuine offer pitched expecting a "no" (Deseno's example: missed-call text-back); the refusal drops the prospect's guard and surfaces their real problem list, and the Step 7 stack is then built and ordered from their list, not the pitch. Honesty floor stated in the section: the decoy must be real, deliverable, and gladly delivered if accepted — a fake decoy is bait-and-switch and is prohibited.
- **v1.2 — Dec 17, 2026 — the owner's ruling: the full report becomes a [your unlock price] unlock upsell; PDFs are not given away anymore.** Step 3 rewritten (the PDF is a paid product — never attached, never publicly linked, never sent free); Step 4.4 replaces the form gate with the [your unlock price] unlock: the PDF lives outside the web root, the unlock button reuses the inbound lane's Stripe Payment Link (`AUDIT_BUY_URL`) tagged `?client_reference_id=<prospect-slug>`, delivery is human-verified (Stripe dashboard check → server-issued token → per-prospect `report.php` that 403s without a valid token). Step 4.2 anatomy, both Step 5 video-script endings, Step 6.2 (the purchase is the queue), Step 7.5 (rent price still call-only; the [your unlock price] report price is the stated exception), the hard rules, and the tear-off checklist updated to match. First page converted: an example prospect business (live + verified Dec 17, 2026 — page 200, old public PDF URL 404, delivery endpoint 403 unpaid / 200 with a test token, token revoked after the test). The already-sent pages (an example prospect, an example prospect, an example prospect, an example prospect) were NOT retrofitted in this change — they still promise the report free behind a form; retrofitting them is the owner's separate call. Note: the your CRM pipeline stage is still named "Gift + Page Ready" on the board; the name is a board artifact and was not renamed here.
- **v1.1 — Dec 17, 2026 — the owner's ruling: the AI Shorts skills are the video standard for an example prospect and ALL future gambit runs.** Step 5 rewritten around `your-crm-shorts-engine` (Muse narration in the your narration voice, animated B-roll with a new visual at least every ~10 seconds, SFX low under narration, bold burned-in captions, vertical 1080×1920, ffprobe + volumedetect verification, engine metadata/cover rules) with the gambit's Intro → Findings (roasty) → Fix (hopeful) argument kept in Shorts form. The HeyGen twin trilogy is demoted to an alternate route, used only when the owner names it for a specific prospect, with its plan-minutes / watermark-and-720p-disclosure / no-API-wallet rules preserved under that label. First run under the new standard: an example prospect.
- **v1.0 — Dec 16, 2026 — Skill created on the owner's order** ("update the workflow and skill so it's all one big easy-to-do step"), the same day the gambit ran twice end-to-end (an example prospect/an example prospect and an example prospect) and the [your unlock price] inbound lane was added. Synthesizes the prospect-video-format spec, the page-refinement-loop (R-56), the routine board notes (R-55/R-56), and the Cold Outreach Engine stages into one procedure with the tear-off checklist.

## Field Results — proof, not theory

Built and run inside a working trades business: 38 open jobs and [amount] in submitted bids on the board the week these playbooks were documented (Dec 21, 2026).
