---
name: deepen-the-task
description: "Use when a request deserves more than the literal ask: identify what a top professional would add, what primary information they would start from, the exact methods and tools, and how the result will be verified."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Deepen the Task

The owner's rule, in his words: "I want a deeper version of this task, not a bigger one." A shallow run of a substantive task starts from summaries someone already made, uses whatever method comes to hand, and ends with a human saying "looks right." A deep run starts from original information, uses the methods the field's best practitioner would use, and ends with a check that could actually fail. This skill is the pass that converts the first into the second — before any work starts.

**Deeper, not bigger.** The rewrite this pass produces deepens *sources, method, and verification*. It never inflates scope: no extra deliverables, no extra lanes, no gold-plating the ask. If the rewrite is longer than the original request because it names more *things to produce*, it failed. If it is longer because it names *where the truth lives, how the work is done, and how the result is proven*, it worked.

## When this fires — and when it must not

Fire on:

- Any substantive build, audit, verification, or research task — especially one whose result the owner will act on (money, deploys, customer-facing claims, anything called "done" or "verified").
- Any task about to be delegated to a build/audit lane. This pass is the default pre-flight when scoping a lane for the owner: the lane's brief is the rewritten brief, not the raw ask.
- Whenever the owner asks for it in any form: "deeper version," "do it properly," the four questions themselves, or a complaint that a result was shallow, summary-based, or unverified.

Do NOT fire on:

- A lookup, a status answer, a fact already in memory or one tool call away.
- A send, text, or draft the owner dictated — his words are the spec; execute them.
- A one-line fix, a scheduling change, a tap he already gave on a presented option.
- Urgent work where the pass would delay the thing that matters (a live blocker, a deadline inside the hour). Do the work; offer the pass after, if the result deserves re-verification.

When in doubt, ask one thing: *would a wrong answer here cost more than the two minutes this pass takes?* If no, skip the pass silently — don't announce that you're skipping it.

## The pass

### 1. Name the field and the professional — honestly

State the field this task actually belongs to (platform architecture, deliverability engineering, forensic accounting, local SEO measurement — whatever it is) and the practitioner whose standard you're borrowing: the top person *in that field, for this task*. Not "an expert," not a celebrity name for color. The point is a standard of practice: what would the person who does this for a living, at the top, refuse to skip?

### 2. Answer the four questions — concretely, for this task

1. **What would they do that isn't being asked for?** Name the steps the current request omits that the professional treats as non-optional. (Starting from source instead of a registry; writing the check as a permanent test instead of a one-time pass; treating a new surface as a security surface.) Only steps that change the outcome — not thoroughness theater.
2. **What original information would they start from?** Primary records only: source code at a pinned commit, the live system's own introspection, first-party documents, raw data, the system's own telemetry. Never the assistant's prior summaries, reports, Spaces, or audits as ground truth — those are *claims to be tested against the source*, useful as a checklist to falsify, nothing more. Name the exact primary sources for this task. One trap inside this rule: a source read under the system's *default* configuration is still a summary. A registry enumerated with default flags on Dec 20, 2026 showed 342 pages of a 394-page product — the flag-gated third of the system simply wasn't in the "source." The primary source is the system under its full configuration state (every flag, mode, and role the production system runs), and the answer must say which configuration it read.
3. **What exact methods and tools would they use?** Named methods, named tools — the ones actually in reach here (repo test stack, live API introspection, AST/grep enumeration, the connector CLIs). Prefer two independent methods that must agree (a static enumeration and a runtime one; a ledger total and a bank total). Where the two disagree is the finding. When a method enumerates or samples the system, name the configuration it ran under (flags on/off, account role, data state) — an enumeration that doesn't state its configuration is an unverifiable claim about coverage.
4. **How would we know the result is actually right?** Verification that can fail: a machine-generated reconciliation that sums exactly; an executable test or conformance check over a one-time human read; negative tests wherever a safety property is claimed (unscoped input rejected, gated action queues instead of executing, wrong key gets 403); a post-change re-run against the real system, not the sandbox copy. "A second person read it" is the weakest acceptable form, and only when nothing stronger exists.

### 3. Rewrite the request

Produce the replacement brief: the original intent, restated as an order that asks for exactly what the four answers describe — primary sources named, methods named, verification criteria named, and the stop conditions (what a flag, a mismatch, or a failed check does to the run). Keep it as short as the depth allows; depth lives in precision, not length. The rewrite is in the requester's voice as an order, because it becomes the working brief.

### 4. Present, then execute on his go

Present the four answers and the rewrite together, compactly — he reads fast and decides fast. Then:

- On his go (a tap, "do it," "run it"), execute the **rewritten** brief. The rewrite replaces the original task; it is not an addition to it.
- If work is already running under the shallow brief, **redirect it** — send the rewritten brief to the running lane as a superseding instruction. Do not run both versions, and do not let the shallow run's summary-derived conclusions survive unexamined: whatever it produced gets re-verified against the primary sources or discarded, and the report says which.
- If he declines or edits the rewrite, his version governs — the pass advises, it doesn't veto.

### 5. The measure-first clause (when the output is measurable)

Some deepened tasks produce something with a number on it: speed, size, coverage, cost, accuracy, count. When the task has a measurable output, depth is not a method preference — it is a measurement. The rewrite for such a task must carry this clause:

1. **Measure the baseline first.** Run the current way and record the number before changing anything. A target set without a baseline is a guess wearing a goal's clothes, and an improvement claimed without one is unverifiable.
2. **Set the target explicitly.** A number, in the brief, that the ambitious version is being asked to hit — including the ambitious version the professional in step 1 would attempt, not just an increment over the baseline.
3. **Run both ways.** The current way and the ambitious way, against the same input, under the same configuration (the Q2/Q3 configuration rule applies to measurements too).
4. **Keep the winner.** By the measured number, not by effort spent or novelty. If the ambitious way loses, the baseline ships and the brief's report says so.
5. **Verify nothing was lost.** The winner must also pass the quality bar the baseline passed — the same tests, the same coverage, the same negative checks. A faster way that quietly drops a case is not a winner; it is a regression with good PR (this is Q4 applied to the comparison itself).

When the task has no measurable output, the clause does not fire — do not invent a metric to satisfy it. A judgment task stays a judgment task; the four questions still govern it.

## Anti-patterns

- **Bigger instead of deeper.** Adding deliverables, lanes, or scope and calling it depth. The test: does the rewrite change *where truth comes from, how the work is done, or how it's proven*? If it only changes *how much* is produced, redo it.
- **Generic expert cosplay.** "A world-class expert would be thorough and careful" is not an answer. Every claim in the four answers must be specific enough to be wrong — a named source, a named method, a named check.
- **Summary laundering.** Citing an earlier report, Space, or audit as the starting fact, then "verifying" the task against it. The summary is the thing under suspicion; the source is the ground truth.
- **Pass as delay.** Running the four questions on a dictated send or a burning blocker. The skill that fires on everything fires on nothing — protect the no-fire list.
- **Verification theater.** A check that cannot fail (a read-through, a screenshot glance, "looks right") presented as proof. If nothing in the plan could return "wrong," there is no verification step yet — go back to question 4.

## Worked example (the originating case, Dec 19, 2026)

Task as asked: "Do a double pass and double check and add or make the API and MCP so we can have access to all those tools as a platform as well."

- **Field/professional:** platform architecture and API-completeness auditing — a principal platform architect.
- **Q1:** They would audit from the code, not the tool catalog — the catalog only lists what someone registered, which is how zero-tool features vanished in the first place. They would also refuse a one-time human double pass and encode the check as a conformance suite in gates, permanently.
- **Q2:** The repo at a pinned commit (routes, tool registrations, tiers, schema); production's own `/api/v1/tools` and the MCP server's `tools/list`; the harness's work-log/approval telemetry; the original intent docs. Not the consolidation report or the Spaces.
- **Q3:** Mechanical static enumeration (AST/ripgrep) of routes↔tools↔tiers, diffed against runtime introspection — two independent enumerations; a feature manifest generated from source; the repo's own test stack for the conformance suite; live MCP calls in the sandbox project as execution proof.
- **Q4:** A machine-generated reconciliation that sums exactly (every route = tool / page-only-by-design / retired-with-reason); negative tests (unscoped → 400, Tier-3 → queues, agent key on owner route → 403); the suite re-run against production after deploy, catalog delta matching the predicted delta to the tool.
- **Rewrite:** "Audit harness coverage from the source, not from summaries…" — the full rewritten brief is the one the owner approved and the lane executed.

## Version log

- v1.2: measure-first clause added (step 5) — when a deepened task has a measurable output, the brief must carry baseline -> target -> run both ways -> keep the winner -> verify nothing lost.
- v1.1: Q2/Q3 hardened with the configuration-state rule — a source read under default configuration is a summary, not a source; enumerations must state the configuration they ran under.
- v1.0: created from the rule "a deeper version of this task, not a bigger one," after a live run on an API/coverage-audit task. Eval check on 3 planted tasks (deliverability audit, job-profit report, dictated send that must NOT fire): with-skill won the two substantive tasks and correctly did not fire on the send. Verdict: keep.
