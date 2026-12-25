---
name: skill-improvement-loop
description: "Use to improve a skill safely: lock production and synthetic cases plus a grader before editing, work only on copies, keep edits that raise measured pass rates, prove held-out performance, and stage the result for approval."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Skill Improvement Loop — one skill a night, proof before promotion

A skill that never gets tested rots quietly: models change, edge cases accumulate, dead rules pile up. This loop improves skills the way the gates improve code — measured, reversible, and never self-approved. One run improves **one** skill. The live skill is never edited by the loop; the run's only product is a gate pack the operator can tap or kill.

## The hard boundary (read first, every run)

1. **The loop works on a copy.** The target skill is copied to the run folder as `skill-v0.md`. Every edit lands on versioned copies (`skill-v1.md`, `skill-v2.md`, …). The live file under `<workspace>/…` is never opened for writing during a run.
2. **Nothing self-promotes.** The run ends in a gate pack: the proposed replacement diff, before/after pass rates, and the held-out result. Only the operator’s tap replaces the live skill, and the replacement is a separate, verified write — never part of the loop.
3. **Excluded targets.** Skills that send, spend, deploy, publish, price, or message people are out of the loop's rotation until the operator names one explicitly. The rotation is judgment/copy/method skills with checkable rules.

## Step 1 — Lock the case set and the grader (before any edit)

No edit happens until both of these exist in writing in the run folder:

- **Case set, two partitions.** *Tuning cases* (10–15): inputs the skill must handle, drawn from (a) the skill's own stated rules and worked examples, (b) any recorded real failures of the skill, (c) edge cases at the skill's scope boundaries — especially inputs the skill should refuse or rule out of scope. *Held-out cases* (5–8): same construction rules, sealed until Step 4. The runner never sees the held-out set during iteration.
- **Production-failure cases (v2 — required, not optional).** Whenever real production failures exist for the target skill — the day's bad outputs, the operator’s corrections of the skill's work, gate failures in the skill's domain — cases mined from them **must** be in the set. A loop that grades only on cases it wrote itself is grading its own homework; production failures are the ground truth the synthetic set cannot invent. Every case is labeled by origin:
  - **PRODUCTION** — mined from a real failure record (the case file cites the record: date, where it happened, what went wrong).
  - **SYNTHETIC** — authored for this run from the skill's rules, examples, or scope edges.
  The gate pack reports the mix (counts and %). **A set that is 100% SYNTHETIC must state why no production cases existed** — "none recorded" is an acceptable answer only if the run actually looked (day's outputs, corrections, gate reports) and says where it looked.
- **Case authorship (v2).** The set states, per case, **who/what authored it**: a production record (quoted or cited), or authored-for-this-run (by the run itself, from the skill's text). Authorship is locked with the set in Step 1 — a case's origin label never changes mid-run.
- **Answer key.** Every case carries the expected outcome, derived from the skill's text as written — not from what the editor wishes the skill said. Where the skill's text genuinely doesn't decide a case, the key rules it **UNDECIDED** and the case is excluded from scoring (it is still run; its result is reported as a finding, because an undecidable case is a defect in the skill).
- **Grader.** One fixed rubric, applied identically every iteration: a case passes only if the run's outcome matches the key on every scored element. The grader and the runner are different passes — the runner applies the skill copy to the cases cold (no key, no prior runs); the grader compares outputs to the key. Same model family is acceptable; same *context* is not.

The set, key, and rubric are **locked** once the baseline is graded. Changing a key mid-run to make a score move is the one unforgivable move — if a key is genuinely wrong, the run stops, the error is reported in the gate pack, and a fresh run starts with a corrected key.

## Step 2 — Grade the baseline

Run the tuning set against `skill-v0.md` (the untouched live copy). Record: cases passed / total, pass rate, and the per-element failure list. The baseline is the number every later edit must beat — an edit that cannot beat it has no reason to exist.

## Step 3 — Iterate: fix the biggest failure, keep only gains

Each iteration:

1. **Name the biggest failure** — the failing case or failure pattern costing the most cases (ties: the one closest to the skill's core purpose).
2. **Make ONE edit** to the working copy aimed at that failure: one rule clarified, one missing case handled, one dead rule cut. One edit per iteration — a bundle of fixes can't be attributed, and unattributable gains can't be trusted.
3. **Re-grade the full tuning set** against the edited copy, cold.
4. **Keep or revert, by the number:**
   - Pass rate **rises** → keep the edit; it becomes the new working copy.
   - Pass rate **falls or stays flat** → revert to the previous copy. No lateral moves: an edit that trades one failure for another is a revert, however elegant it reads.
5. Log the iteration: the failure targeted, the edit in one line, before/after rates.

**Caps and stops:** at most **20 iterations**. Stop early at **95%** pass on the tuning set — the last 5% is where overfitting lives. Stop and report if three consecutive iterations revert (the set and the skill have told you what they can; more pressure only teaches to the test).

**Flakiness discipline:** a single case flipping is weather, not climate. If a re-grade contradicts the previous grade on cases the edit didn't touch, re-run those cases once before scoring the iteration; judge the edit on the trend across the set, never on one case. No run is ever gated at 100% — a perfect tuning score is a warning sign, not a trophy.

## Step 4 — Held-out proof

Run the sealed held-out set once against the final working copy, cold, same grader. Report its pass rate beside the tuning rate. A held-out rate far below the tuning rate means the edits taught to the test — the gate pack says so plainly and recommends against promotion. The held-out set is never iterated against; a second held-out run with a fresh set is a new run, not a retry.

## Step 5 — The gate pack

Every run, pass or fail, lands one gate pack file with exactly this shape:

```text
SKILL:        <name> — live version <vN>, untouched
CASES:        tuning <n> (locked <date>), held-out <n> (sealed)
CASE MIX:     <p> PRODUCTION / <s> SYNTHETIC across tuning + held-out —
              or, if 100% synthetic, why no production cases existed and
              where the run looked for them
AUTHORSHIP:   <per-case origin: production record (cited) vs
              authored-for-this-run — stated in the case file>
BASELINE:     <passed>/<total> = <rate>% on skill-v0 (live copy)
FINAL:        <passed>/<total> = <rate>% after <k> kept edits, <r> reverts
HELD-OUT:     <passed>/<total> = <rate>%
ITERATIONS:   <one line each: failure targeted → edit → rate before→after,
               kept or REVERTED>
DIFF:         <the full diff, live skill → final copy>
UNDECIDED:    <cases the skill's text couldn't decide, if any — findings>
RECOMMEND:    PROMOTE / DO NOT PROMOTE — <one line why>
SCHEDULE:     <if this run was a pilot or rotation change, the proposed
               schedule for the operator’s confirmation>
```

**The self-authorship cap (v2).** A case set authored entirely for this run can make a skill look better without making it better. Therefore: **self-authored (SYNTHETIC-only) evidence caps the recommendation at PROMOTE WITH CAUTION**, however high the scores run. A clean **PROMOTE** requires the held-out set to pass **and** at least one PRODUCTION case in the graded evidence to pass — real-world failure, fixed and proven, is the only currency that buys an unqualified recommendation. The gate pack's RECOMMEND line states which rule produced it.

Promotion happens only on the operator’s tap, as its own step, verified by read-back of the live file afterward.

## Rotation (for scheduled runs)

One skill per night, no repeats until the rotation clears: order the eligible skills by (days since last run × recorded-failure count), worst first. A skill that hits 95%+ held-out twice running drops to monthly. Every scheduled run still lands as a gate pack — the schedule automates the *improving*, never the *promoting*.

## Version log

- 2026-12-23 — v2, on the operator’s tap ("Rebuild the night machine to v2," Dec 23, 2026): case sets must mine real production failures whenever any exist — every case labeled PRODUCTION (mined from a real failure record, cited) or SYNTHETIC (authored for the run), the mix reported in the gate pack, and a 100%-synthetic set must justify itself by naming where it looked. Case authorship is stated per case and locked with the set. And the self-authorship cap: synthetic-only evidence caps the recommendation at PROMOTE WITH CAUTION — a clean PROMOTE requires held-out pass plus at least one passing PRODUCTION case.
- 2026-12-23 — v1 created on the operator’s go, clean-room from the eval-locked overnight skill-improvement loop in a public video he sent for ingest (Dec 23, 2026). Pilot run same night on three-checks; see the gate pack in the launch goal files.
