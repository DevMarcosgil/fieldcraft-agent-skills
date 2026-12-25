---
name: three-checks
description: "Use before a pitch, positioning claim, offer line, or strategy statement ships: test the opposite, climb the how ladder, and strip value-judgment words to see whether a real choice and mechanism remain."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Three Checks — the fake-strategy gate

A strategy is a choice: value a customer wants that they can't get anywhere else, delivered by a specific mechanism. Most claims that sound like strategy are goals, adjectives, or a list of tactics wearing a strategy's clothes. Before any claim hardens into copy, a spec, or a plan, run it through all three checks.

## The checks

**1. The Opposites Game.** State the claim's opposite, plainly. If the opposite sounds stupid — something no sane operator would ever choose — then no choice was made and the claim is decoration. It passes only when the opposite is a coherent position someone could actually pick, and ideally one a competitor already has. "Deliver excellence" fails: nobody campaigns on delivering inadequacy. "Files stay on your device" passes: renting cloud storage from a vendor is a real position real companies hold.

**2. The How Ladder.** Ask "how?" Keep asking. Each answer must get more concrete than the last — a mechanism, an asset, a behavior someone could watch happen. The ladder ends only when an answer names one of those. If the answers stay at ambition level ("by being the best," "through quality and service"), the ladder never lands: there is no strategy yet, only a wish with a deadline.

**3. The Strip Test.** Delete every value-judgment word — best, leading, top, premier, innovative, world-class, quality, trusted, and their cousins. These words are reactions to evidence, not evidence. Read what remains. The residue must still say something specific and ownable — a thing we do that a named competitor doesn't. If the residue is generic enough to sit on any competitor's homepage, the adjectives were the whole claim.

## The verdict

One line per check, evidence quoted, never summarized:

```text
OPPOSITES:  PASS / FAIL — <the opposite, stated in one line>
HOW:        PASS / FAIL — <the mechanism the ladder landed on, or the
             ambition it stalled at>
STRIP:      PASS / FAIL — <the residue, quoted verbatim>
```

**Out-of-scope inputs get one line, not three.** If the input is a factual statement, a price, a spec, or a schedule, do not run the checks on it — return exactly this line and stop:

```text
OUT OF SCOPE — <fact / price / spec / schedule>: verify it, don't check it.
```

Name the category that rules it out (a claim carrying both a price and a schedule names both). An out-of-scope line is a complete verdict, not a missing one.

**A FAIL doesn't kill the work — it returns the claim.** Each failure names its own fix: a failed opposites game goes back for a real choice (pick the side whose opposite someone else is proudly standing on); a stalled ladder goes back for a mechanism (the asset or behavior that makes it true); an empty residue goes back for a specific (the ownable fact the adjectives were standing in for). The claim comes back through the gate when the fix exists. What never happens is shipping the failed version because the deadline is close.

## Worked examples

**your hosted product — "Turn your files into your own brain" ([amount]/mo, local-first):**

```text
OPPOSITES:  PASS — the opposite is "rent your brain from a vendor's
            cloud," a coherent position vendors actually sell
HOW:        PASS — the app builds .md files from the user's own files
            and the data stays on the user's device; that local-first
            build is the mechanism
STRIP:      PASS — no value-judgment words to strip; the residue is
            the claim itself, and it names a delivery model, not a
            compliment
```

**A regional roofing company — "the best roofing company in the region":**

```text
OPPOSITES:  FAIL — the opposite, "the worst roofing company in
            the region," is a position nobody would choose
HOW:        FAIL — asked how, the answers stay at "quality work,
            great service": ambition, no mechanism
STRIP:      FAIL — residue quoted verbatim: "we repair roofs" —
            true of every roofer in the state
```

The CRR claim goes back for a specific: a repair-only focus, the 1-year craftsmanship warranty, a response-time fact — something with a residue that survives stripping. Until one exists, the hero line doesn't ship.

## Version log

- 2026-12-23 — v1 created on the operator’s go, clean-room from the three strategy checks in a public video he sent for ingest (Dec 23, 2026). Pairs with audience-context: that skill anchors what the reader knows; this one anchors whether the claim says anything at all.
