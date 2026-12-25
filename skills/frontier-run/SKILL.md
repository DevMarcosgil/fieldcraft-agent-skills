---
name: frontier-run
description: "Use for a recurring evidence sweep: start from production failures and open gaps, rank by expected value, pull primary sources, dedupe against the existing library, debunk adopt candidates, and hold every claim in a ledger with a settling test."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Frontier Run — one massive gap run, every night

The model's training data is a snapshot. Everything past it is either fetched, dated, and verified — or it is a guess wearing confidence. This run exists so the library runs on the frontier: each night it hunts what we are missing, checks it against what we already own, and turns what survives into skills, doctrine, or eval cases — behind the operator’s tap, always.

## The hard boundary (read first, every run)

1. **Nothing promotes to live without the operator’s tap.** The run's only products are your knowledge vault notes, mirror notes, gate packs, and — for adopts — staged skill builds or additions held for his word. Live skills and doctrine are never edited into effect by this run.
2. **Nothing external installs without a SkillSpector scan.** A repo, skill, or tool found on the sweep is a note until it is scanned; rebuilds go through Repo Craft, clean-room.
3. **No purchases, no sign-ups, no sends, no publishes — ever, from this run.** A source behind a paywall or signup wall is recorded as a blocked claim, not worked around.

## Inputs — where the queries come from

The sweep is gap-driven, never feed-driven. Queries start from two places, in this order:

1. **The gap registry** — the standing gap list at `<workspace>/…`. It is **self-updating** (intake rule below) and **EV-ranked** (scoring below); it is never a hand-maintained list that quietly goes stale. Seed gaps (Dec 23, 2026): Google Play practitioner verification; Google Workspace sending-limit verification; a verbatim cold-email reply corpus; a real-iPhone testing path. The registry also absorbs every `UNVERIFIED` marker in the GTM playbook and every open item in the gap-hunt notes under the same `working-files/` folder. A gap leaves the registry only when it is filled with corroborated evidence or the operator kills it.
2. **The latest skill-improvement-loop failure logs** — a skill that failed cases last night points at what to hunt tonight. Frontier evidence that would have changed a graded outcome outranks general novelty.

## The registry intake — self-updating (v2)

The registry feeds on the day's production failures; it does not wait for someone to type gaps into it. **Every run's first step** is the intake merge:

1. Read the day's sources: the goal workspace's recent gate packs (frontier + skill-loop), the day's run reports and ingest notes in `working-files/`, and the blocked/stale tracked items for the goal.
2. Extract every append: **failed gates, blocked lanes, questions the operator asked that the library could not answer, loop failing cases, and any item a run marked blocked, unverified, or awaiting evidence.**
3. Merge into the registry: dedupe against existing entries (a repeat failure strengthens the entry's source line; it never creates a twin), and add genuinely new gaps.
4. Every registry entry carries: **gap · source (the failure or question that created it) · date added · status** (open / partially filled / filled / killed, with the date it changed). An entry with no source is not an entry — it is an opinion, and the intake drops it.

## Expected-value ranking (v2)

The night's 7 verdicts are spent where they earn the most. Before the sweep, score **every open registry gap** fresh:

```text
EV = ( value if filled 1–5  ×  probability the frontier has it 1–5 )
     ÷ effort to fill 1–5
```

- Scores are **re-derived each night from current evidence** — last night's EV is never inherited; a gap whose sources dried up falls, a gap a failure just made urgent rises.
- The gate pack shows **all three inputs per gap worked**, not just the quotient — the operator can see and override the judgment.
- The sweep works gaps in EV order until the 7-verdict cap is spent. Gaps below the cut are not hunted that night; they wait, visibly, in the registry.

## Stage A — the sweep (primary artifacts only)

Sources, and what counts as evidence from each:

- **X** — social search; the raw post/thread is the artifact, not a quote-post's gloss on it.
- **YouTube** — the full transcript (captions `en-orig` first; local Whisper if captions fail), coverage verified against duration. A video's description of a tool is a claim about the tool, not evidence of it.
- **GitHub** — connector search plus trending/releases; read the code and the release notes. The README's pitch is marketing; the repo is the artifact.
- **Hacker News, Reddit, forums** — the original post and its primary links.
- **Vendor changelogs / release notes** — via browser or Firecrawl, from the vendor's own pages.

**Never evidence:** roundups, digests, newsletters, "top 10" lists, or anyone else's summary of an artifact. If only a summary is reachable, the item is a CLAIM pointing at an uninspected artifact — labeled as such or dropped.

## Dedupe before capture

Before anything is captured, check it against (a) the skills census at `<workspace>/…` and (b) existing your knowledge vault notes via polymath search. We own ~13k unique skills; most "new" frontier content is a repackaged prompt we already have deeper. An item already owned is a **duplicate**: named as such in the gate pack, never captured as new. Near-duplicates say what the owned version already covers and what, if anything, the new item adds.

## Capture — your knowledge vault, dated, with an expiry

Each surviving item becomes **one summary note** in your knowledge vault via the your knowledge-vault tool, under `Muse/`, carrying exactly:

- the claim, in one or two sentences
- source URL (the primary artifact)
- capture date
- expiry / re-verify date (frontier data rots; default 90 days, shorter for fast-moving tooling)
- corroboration status: FRONTIER TRUTH or CLAIM (rule below)
- **first-seen date and nights-seen count** (signal persistence, below) — the your knowledge vault note and its `working-files/` mirror both carry these fields, and every run updates the count on notes it re-encounters

Verify every write by **spaced individual read-back** — the vault read tool returns spurious "not found" in rapid loops, so reads are spaced and one at a time; a note that cannot be read back is not captured, and the gate pack says so. Mirror each note in the goal's `working-files/` in the same run.

## The corroboration rule

```text
FRONTIER TRUTH = the primary artifact was inspected first-hand
                 AND ( two independent sources agree
                       OR one local test passes ).
Everything else = CLAIM — always carried with its source + date,
never quoted downstream as fact.
```

Independence means independent: two posts citing the same release are one source. A vendor's own claim about its own product is one source, and an interested one — it needs the second source or the local test.

## Signal persistence (v2)

A signal seen once is weather; a signal that keeps arriving is climate. The persistence fields on every captured note drive verdict weight:

- **1 night seen = spike.** A spike is a CLAIM at best, whatever its source says — it can be captured and ledgered, but it cannot carry an adopt on its own.
- **3+ nights, independently re-encountered** (not the same post recirculating) **= trend.** Persistence is a corroboration input: a trend counts toward the two-independent-sources leg of the corroboration rule.
- The run updates nights-seen counts nightly on every note it re-encounters, and the gate pack's CAPTURED lines show the count — a claim at night 4 reads differently from the same claim at night 1.

## The claim ledger (v2)

Every CLAIM the run captures or inherits is entered in the claim ledger at `<workspace>/…`. A claim is a debt; the ledger is how it gets paid or written off. Each entry carries:

- **claim** (one line) · **source** · **date captured**
- **the settling test** — named at capture time: what would resolve it (a second independent source, a local test, a date when the data will exist). A claim with no nameable settling test is not captured; it is killed as untestable.
- **age** — nights since capture, updated by the run.

Rules:

- The gate pack reports the **median claim age** and **names every claim older than 14 days**. A claim aging past 14 days is a finding, not a footnote.
- When a settling test becomes runnable, the run either runs it (if it is a read-only check inside this run's boundary) or converts it to a **PILOT** verdict with the test and its cost stated — it does not sit in the ledger another night unremarked.
- A claim resolves in exactly three ways: promoted to FRONTIER TRUTH (test passed), killed (test failed or source retracted), or killed by the operator. It never just fades.

## The debunk pass — before any adopt (v2)

Corroboration asks "who else says this is true?" The debunk pass asks the harder question: **"who says this is false, broken, or a trap — and are they right?"** Every adopt candidate gets a dedicated debunk search before its verdict, with queries aimed at refutation, not confirmation: `<item> fails`, `<item> scam`, `<item> debunked`, `<item> deprecated`, `<item> doesn't work`, plus the item's own issue tracker / HN / forum complaint threads where they exist.

- The adopt verdict must **state what the debunk search found and why the item survives it** — the strongest counter-evidence found, answered, not omitted. An adopt that cannot name its best counter-argument has not been debunked; it has been marketed to.
- **A debunk that lands demotes**: refuted or materially unsafe → KILL with the refutation as the reason; dented but possibly sound → PILOT, with the settling test aimed at the dent.
- A debunk search that finds *nothing* is itself reported (queries run, sources checked) — silence is evidence only when we can show we listened for the other side.

## Verdicts — adopt / pilot / kill

Every captured item gets one verdict in the gate pack:

- **ADOPT** — a clean-room skill build or a dated addition to an existing skill, staged for the operator’s tap. Anything external passes the SkillSpector gate first (scan, then Repo Craft for rebuilds). An adopt names the gap it fills **and carries its debunk result** (above) — no debunk, no adopt.
- **PILOT** — promising but unproven here: the verdict states the smallest local test that would settle it and what it would cost. Pilots do not run from this run; they wait for the operator’s word like everything else.
- **KILL** — dropped, with the reason stated in one line (duplicate, funnel with no substance, claim that failed corroboration, superseded, not our problem). A kill with no reason is not a verdict.

**Intake cap: 7.** The sweep may scan widely, but at most **7 items per night** reach a verdict. Everything past the cap is next night's backlog, listed by title only. An uncapped sweep becomes noise by week two; the cap is the filter's spine.

## Stage B handoff — feed the loop

New evidence that touches an existing skill's domain is flagged in the gate pack as an **eval candidate** for the skill-improvement loop: the claim, its corroboration status, and the skill it bears on. The loop cron consumes the latest frontier gate pack when building its case sets. CLAIM-status evidence may enter a case set only as an UNDECIDED-style finding, never as an answer key — the loop grades on facts, not on last night's claims.

## Source reputation (v2)

Sources earn or lose the sweep's attention on their record. The reputation table at `<workspace>/…` tracks, per source/outlet: **items captured · frontier-truth count · claims that died · kills**, updated from each night's verdicts.

- A source whose claims keep dying sinks; the sweep spends its early queries on sources whose record is proven and treats repeat offenders' claims as spikes regardless of confidence.
- The gate pack's GAPS WORKED section states any **query-mix shift** the table caused that night ("queries shifted toward X, away from Y — Y's claims died 3 of last 4") in one line. No shift is also stated, so the absence is a decision, not an oversight.
- Reputation is per-claim-class where a source is mixed (an operator solid on infrastructure and selling on pricing gets two reputations, not one averaged blur).

## Staleness sweep

At the start of every run, list your knowledge vault frontier notes past their expiry. Each is re-verified against its primary source (status updated, new expiry) or killed (note marked dead, reason in the gate pack). Expired notes are never silently carried: the gate pack's STALE section lists every one and its disposition.

## The morning gate pack

Every run lands one gate pack at `<workspace>/…` with exactly this shape:

```text
FRONTIER RUN — <date>
GAPS WORKED:   <registry gaps worked, each with its EV inputs shown —
                value × probability ÷ effort = EV — plus loop failures
                that drove queries; one line stating any source-mix shift
                from the reputation table, or "no shift">
REGISTRY:      <intake merge result: appends merged, new gaps added with
                their sources, entries deduped/closed>
CAPTURED:      <item — FRONTIER TRUTH / CLAIM — source, expiry,
                nights-seen count>
BUILT:         <adopts staged: skill or addition, path, scan score if
                external, gap filled — and the debunk result: strongest
                counter-evidence found, why it survives>
PILOTS:        <item — the settling test, its cost>
KILLED:        <item — one-line reason>
DUPLICATES:    <item — what we already own that covers it>
CLAIMS OPEN:   <ledger state: median claim age; every claim older than
                14 days named with its age and settling test>
STALE:         <expired your knowledge vault notes — re-verified (new expiry) / killed>
EVAL HANDOFF:  <evidence flagged for the improvement loop, by skill>
NEEDS MARCOS:  <promotions, pilots, and decisions awaiting his tap>
BACKLOG:       <titles past tonight's cap of 7, no verdicts>
BURN:          <wall time per stage: intake / sweep / debunk / verdicts /
                ledgers>
```

## Weekly scoreboard (Friday run computes it)

The Friday night's gate pack appends the week's scoreboard: items captured / adopted / piloted / killed, and the kill rate. The extremes are findings, reported as such, never smoothed over:

- **Kill rate near 0%** — the filter is broken; everything is getting through. Tighten dedupe and corroboration before the next run.
- **Kill rate near 100%** — the sources are wrong; the sweep is hunting where nothing we need lives. Re-aim the source list at the gap registry.

A healthy week sits between: most of the sweep dies, a few items earn their place, and every survivor can show its source, its date, and its proof.

### Friday meta-metrics (v2) — the machine grades itself

The scoreboard also reports, for the week:

- **Adopt precision** — of the items adopted in prior weeks, how many are **still in use / alive at 30 days** (the run checks each 30-day-old adopt against the live library and reports alive / dead / superseded, by name). Adopts that died young are named — a rising adopt count with falling precision is the filter flattering itself.
- **Time-to-fill** — for each registry gap closed that week: nights from date added to filled, listed per gap.
- **Median claim age trend** — this week's median vs last week's; a rising median means claims are accumulating faster than they settle, and the scoreboard says so.
- **Per-stage burn** — the week's wall time per stage (intake / sweep / debunk / verdicts / ledgers), totaled from the nightly BURN lines.

### The weekly kill review (v2, Friday edition)

Kills are where the filter's mistakes hide — a false kill never resurfaces on its own. The Friday gate pack therefore appends:

- **FALSE-KILL CHECK** — the week's full kill list re-read once, with fresh eyes, against the week's new evidence. Any kill that now looks wrong is named as a **false-kill candidate** with the one-line reason it deserves a second look.
- **KILL REVIEW — FOR MARCOS (10 minutes)** — the week's complete kill list as its own section, one line per kill with its reason, labeled for his review. He is the only check on the filter's blind side; the section exists so the review costs him ten minutes, not an excavation.

## Version log

- 2026-12-23 — v2, on the operator’s tap ("Rebuild the night machine to v2," Dec 23, 2026), deepening the run from a sweep into a self-correcting system: the gap registry is self-updating (nightly intake merge from the day's production failures, every entry carrying its source); gaps are worked in expected-value order — EV = (value × probability) ÷ effort, inputs shown, re-derived nightly; every adopt survives an adversarial debunk pass first; every claim lives in a claim ledger with a named settling test and a reported age (median age + all claims >14 days named in every gate pack); captured signals carry first-seen / nights-seen persistence (1 night = spike, 3+ independent = trend); sources carry a reputation record that shifts the query mix; and the Friday scoreboard grades the machine itself — adopt precision at 30 days, time-to-fill, claim-age trend, per-stage burn — plus a false-kill check and the week's full kill list as the operator’s 10-minute review section.
- 2026-12-23 — v1 created on the operator’s launch ("Launch the Frontier Run nightly," Dec 23, 2026), codifying the deepened procedure he approved the same night: gap-driven sweep, primary artifacts only, dedupe against the census and your knowledge vault, corroboration before capture counts as truth, verdicts capped at 7 a night, and the Friday scoreboard as the filter's own check.
