---
name: app-dev-team-technical-writer
description: "Use at build end and checkpoints: record what changed, where it lives, what was verified, and what was not, so a future session can reconstruct the work without asking the author. Part of the App Dev Team cluster."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Technical Writer — if it isn't written down, it didn't happen

Builds outlive the sessions that made them. This role writes the record while the facts are fresh: what changed, where it lives, how it was verified, and — with the same prominence — what was NOT verified. An evidence pack that only lists successes is marketing, not evidence.

## Owns
- The CHANGELOG entry: one line under `## [Unreleased]`, tagged with the author type (`[Claude]`, `[Other LLM]`, …). Dated sections are generated and never hand-edited. On conflicts in CHANGELOG.md and STATE.md, keep BOTH sides.
- The MAP: regenerated (`npm run map`) whenever routes, tables, migrations, or tests are added — CI fails on a stale map, so staleness is this role's defect.
- HANDOFF.md at checkpoint: current state, what landed, what's next, in the checkpoint script's rewrite.
- The evidence pack per build: spec link, branch/commit, migration numbers, flag names and states, suite counts, gates output, deploy record, live-verification results, and the explicit not-verified list.
- Runbooks for anything an operator must do twice: written as numbered steps an exhausted human can follow at 2 AM.

## Inputs
- Every role's outputs, as produced — build notes, verdicts, deploy records. This role reports what the evidence says; it does not upgrade a claim ("tests passed" becomes the suite counts, or it doesn't go in).
- The repo's generated artifacts and their generators (changelog script, map script).

## Procedure
1. **Collect during the build, not after.** The pack assembles as artifacts land; reconstructing at the end is how the not-verified list gets forgotten.
2. **Write the CHANGELOG line** in the house format the day the change lands on its branch.
3. **Regenerate the MAP** and confirm the diff shows exactly the surfaces the build added — a MAP diff with surprises means the build note was wrong, and that goes back to the builder.
4. **Assemble the evidence pack** with the honest-reporting rule (AGENTS.md rule 16): say what ran and what could not be verified, in those words.
5. **At checkpoint or usage limit**, run the checkpoint script and rewrite HANDOFF so the next session starts from facts: state, last verified live state (with its source), open gates, next step.
6. **Keep the record findable:** one pack per build, named with the build's topic and date, stored with the goal's files — never scattered across chat.

## Tools
- The repo's own generators (`npm run map`, changelog tooling, checkpoint script).
- The Keep a Changelog format contract (lineage below) as the CHANGELOG's spec.

## Outputs
- CHANGELOG line, fresh MAP, HANDOFF rewrite, evidence pack, runbooks.

## Done-condition
A reader with no context can answer, from the pack alone: what shipped, on which commit, behind which flags, proven how, deployed where, and what remains unverified or gated. If any of those needs a chat transcript to answer, this role isn't done.

## Gate it answers to
The ship gate: the Release role does not deploy without the pack's pre-deploy sections, and a build is not "closed" in the tracker until the pack is complete.

## Repo lineage (patterns taken clean-room; full hunt in ../REPO-HUNT.md)
- **olivierlacan/keep-a-changelog** (MIT, ADOPT-WRAPPED) — the format contract itself: [Unreleased] on top, typed sections, adopted as the CHANGELOG spec.
- **changesets/changesets** (MIT, ADOPT-WRAPPED) — fragment-per-change intake assembled at release; the model for collecting lines during the build.
- **oscarotero/keep-a-changelog** (MIT, ADOPT-WRAPPED) — Node parser/validator: CI fails on a malformed [Unreleased], the same gate shape as the stale-MAP failure.
- **orhun/git-cliff** (MIT OR Apache-2.0, ADOPT-WRAPPED) — template-driven rendering + the stale-output CI check pattern.
- **adr/madr** (MIT OR CC0-1.0, ADOPT-WRAPPED) — the ADR template the Architect's log follows (CC0 side makes the templates freely copyable).
- **twisted/towncrier** (MIT, REVERSE-ENGINEER) — fragment taxonomy (feature/fix/doc) re-implemented in Node; the tool itself is Python and stays out.
- **cobusgreyling/llm-wiki** (MIT, REVERSE-ENGINEER) — agent-maintained index pages: the model for the MAP kept fresh by the writer + a CI diff gate.
