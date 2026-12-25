---
name: productization-lane
description: "Use to move a pilot through productization gates: prove the served surface works end-to-end, package the offer, set support and update paths, and use eval results \u2014 not demos \u2014 to decide readiness."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Productization Lane — pilot to product

A pilot that worked for one customer is evidence, not a product. This lane converts it without copying its accidents: the pilot's data model, access rules, and shortcuts were designed for exactly one tenant, and every one of them is a suspect until re-proven at general scope. Work the gates in order. A gate is blocking: do not start the next stage until the current one has produced its artifact, and name the artifact when you report.

## Gate 0 — Scope the lane before anything else

- State, in one line each: the pilot, the general audience it will serve, and what "done" means (which surfaces, which roles, which links or entry points). If the scope spans more than one shell or app, name every shell here — Gate 5 and Gate 7 checks are repeated per shell, never done once for the whole scope.
- Offer the design/mockup-first option before any build when the generalization changes what users see. If the user picks design-first, the build does not start until they rule on the design's decision list.
- Name the neighboring skills that own sub-parts and defer to them instead of restating their rules: build coordination and gate discipline → your build-coordination skill; deploy flags and env packing → your deploy-flags skill; shell parity → your shell-parity skill; write verification → your verified-writes skill. This skill owns the *sequence and the gates*; it does not re-derive theirs.

## Gate 1 — Census from source, never from summaries

- Read the pilot's actual source: its routes, services, data files, schema/migrations, settings/theme resolvers, and role/permission seeds. A prior chat summary, a design doc, or a memory entry is a pointer to source, never the evidence itself.
- Census the target domain's existing data model in the same pass: the tables, routes, and roles the generalized feature must live in. Productization fails when the pilot's model is assumed to fit a domain that already has its own.
- Re-verify every inherited audit finding against current source before repeating it. Findings go stale as other lanes ship; a finding that is now false, repeated into a brief, poisons every downstream decision.
- Check live state you can verify without writes (external fetch, health endpoints) and label every claim with its source. Anything unreachable is "unverified," never filled in from memory.
- Artifact: a census table — item, finding, source (file/route/URL) — including the explicit list of what could NOT be verified.

## Gate 2 — Data-model map and loss-check

- Build a field-by-field map: pilot concept → target-domain equivalent → gap. Every pilot concept lands in exactly one of: maps cleanly, maps with a change, has no equivalent (must be built), or must NOT carry over (pilot-specific content, wording, or data that would leak into the general product).
- Run the loss-check in the other direction: list what the target domain needs that the pilot never had (its own entities, money flows, privacy rules, roles). A generalization that only maps the pilot forward produces a pilot with more tenants, not a product.
- Check for collisions with existing general features: an existing surface that already does part of this — especially one with a deliberate policy (a view that intentionally hides data, a flow that intentionally excludes a role) — makes the new feature a policy change requiring an explicit ruling, not greenfield work.
- Test the ledger slice before designing any money or reporting view: can the domain's ledger of record actually be cut by the new entity (per property, per shop, per account)? If its lines carry no such dimension, the map must say so and Gate 3 must carry a named decision between the two remedies — bridge the dimension into the ledger, or define the view from per-entity records reconciled to the ledger total — with a to-the-cent reconciliation proof in Gate 5 either way. Never slice a view by a grouping the ledger doesn't have (e.g. by customer) and call it the entity's numbers.
- Artifact: the map plus the gap list. No design work starts from an unmapped model.

## Gate 3 — Design first, decisions numbered with defaults

- Produce the design/mockup before the build brief when Gate 0's offer was accepted: the staff surface (list, detail, editor, calendar/schedule views as applicable), any public or shared views, and the onboarding/instantiation flow as counted steps.
- Convert every open question the census surfaced into a numbered decision list. Each decision carries a recommended default and a one-line consequence. The user rules by number; a blanket "do it" after the list is presented is taken as accepting the recommended defaults — record that reading explicitly in the build brief. **One exception, with no exceptions:** a decision that would reverse or amend an existing deliberate policy (Gate 2 collision check) is never accepted by blanket approval, by silence, or by the pilot's precedent. It requires an explicit ruling that names the policy change itself; until that ruling exists, the default is that the existing policy stands.
- Design the trust model before the screens: which roles exist, what each role may see, and what must NEVER appear in a lower-trust view (money, personal data, other tenants' records). Separate audiences get separate access objects (own link/token, own revoke), never one shared view with hidden sections.
- Artifact: the design, the decision list with defaults, and the trust model.

## Gate 4 — Build flag-dark, template instantiation, idempotent

- Build behind a new feature flag, default OFF, following the deploy-flags skill for env packing. Flag-off behavior is part of the spec: new endpoints answer as if absent.
- Generalization means template instantiation, not copying the pilot: a versioned, brand-neutral starter library (content written for the general case — never the pilot's own content as the default for everyone), role mapping onto existing roles instead of duplicating them, and settings resolved through the existing settings/theme machinery.
- Instantiation must be idempotent at every level it can be re-run: applying a template to a second entity in the same container, and re-applying it to the same entity, both succeed without duplicates or collisions. Shared container-scoped objects are reused, not recreated.
- Reuse before building: an existing editor, engine, or surface that is built-but-dark gets surfaced or extended before a duplicate is written. If reuse proves impossible, stop and report why instead of silently building the duplicate.
- Money or reporting views read from the domain's actual ledger of record, reconciled against the general ledger — never computed from status fields or the pilot's ad-hoc totals.
- Artifact: branch/commit, flag name, migration(s) if any, and the suite results — reported as built, not deployed.

## Gate 5 — Discriminating verification in the test environment

- Every verification must be able to fail on the state it guards against. Before accepting any check, ask: "What does this return when the feature is ABSENT from the tree?" If it still passes, it verifies nothing — fix the check's layer before proceeding. Handler-level suites passing while the served page 404s is the canonical failure this gate exists to catch.
- Drive the served route and the real entry point through the full app stack, not only internal functions, including the flag-off case (absent behavior) and the flag-on case (rendered surface).
- Prove the product claim, not the pilot claim: instantiate on at least two dissimilar entities of the target domain, end to end, in the counted onboarding steps. One entity working proves a copy; two dissimilar entities working proves a template.
- Prove the trust model with data: the lower-trust view's served output is checked mechanically (e.g. grep) for the forbidden data class; access objects revoke immediately and selectively (one revoked, a sibling still works); public links are fetched with no session.
- Prove live-data behavior: a change to the underlying records (a charge, a payment, a status) appears on the derived view with no regeneration step, and totals reconcile to the cent against the ledger of record.
- Regression-check the original pilot, unchanged, in every view it had. The pilot is frozen unless the user explicitly ruled otherwise in Gate 3.
- Artifact: pass/fail counts per suite, the absence-failure result for each discriminating check, and a plain list of anything not exercised.

## Gate 6 — Deploy is its own tap

- Building, merging, deploying, and flag-on are separate stages, each with its own explicit user tap. A build approval is not a deploy approval; a deploy approval names the flag state it intends.
- Re-derive the current production tip and migration head immediately BEFORE merging/deploying — never from the report of an earlier lane. If a migration number or base assumption from the build no longer holds on the current tip, stop and report; do not renumber or re-base silently.
- Check that no other lane is mid-deploy before shipping; concurrent deploys from divergent trees are how features vanish from production while their suites stay green.
- Artifact: merged commit, production commit per slot, migration state, flag state — each with its source (health endpoint, env read-back, remote read-back).

## Gate 7 — Signed-in live proof is the only "live"

- After deploy, re-derive production state AGAIN (tip, migrations, flags) before verifying — a concurrent lane can land during your deploy and roll the feature back off. Confirm the feature's own files/routes are present in the tree production is actually serving, not only in the tree you deployed.
- Verify signed-in, in a real browser, from the entry point a user would actually navigate to: the staff surface renders as a page, every step of the flow can be exercised, and the write the feature exists for is completed and read back. Use a disposable, clearly labeled test entity; clean it up or report exactly what remains and why it cannot be removed.
- Discoverability check (blocking): starting from the product's home surface, a user must be able to navigate to the feature without a hand-typed URL. A route that only answers when its exact URL and parameters are known is not shipped, however correct the handler is.
- Rendered-surface check (blocking): the staff surface must render as a real page in the shell it was built for. A JSON response — however complete — is an API, not a surface; a feature whose "page" is an endpoint's raw JSON has not shipped its surface.
- Per-shell repetition (blocking, when Gate 0 named more than one shell/app): the discoverability check, the rendered-surface check, and the signed-in end-to-end exercise above are performed in EACH shell in scope, and reported per shell. A feature live and proven in one shell and merely API-reachable in another is not shipped — API-only delivery in an in-scope shell is a failed surface for that shell, however good the other shell is.
- Report per stage and per check: what rendered, what was exercised, what was only observed, what failed. Never report "live," "done," or "verified" for anything not covered by this signed-in pass; test-environment results are labeled as such and never upgrade themselves.

## Gate 8 — Cleanup and close-out

- Remove or revoke every test artifact the verification created (test entities, test contacts, test records, minted links/tokens). Where the UI offers no delete path, use the sanctioned backend path or report the exact remainder as an open cleanup item — never let test data silently become production data.
- Close the lane with a done / not-done / what-remains list the user never has to audit themselves, including bookkeeping state (e.g. whether the deployed lineage is on the canonical remote main or only on the build host) stated as plainly as the feature state.
- Record instance facts (decisions ruled, identifiers, counts, dates) in memory and the goal files — never in this skill. The skill keeps only the pattern; if a future edit wants to add a fact from a specific run, that is the signal it belongs in memory instead.

## Version log

- v1.1: refinement from stress evals — Gate 2 ledger-slice test, Gate 3 policy-reversal carve-out from blanket approval, Gate 0/7 per-shell repetition. Eval check: 3 planted tasks (auto-shop ledger-slice; law-firm policy-collision; two-shell field-inspection), refined with-skill 15/15 on all three vs plain model 5/15, 7/15, 9/15. Verdict: keep.
- v1.0: created from a live pilot-to-product run (census -> decisions -> flag-dark build -> deploy -> rollback catch -> signed-in verification). Eval check: 2 planted tasks (dental-clinic portal productization; grocery shelf-audit 1->40 stores), with-skill 12/12 on both vs plain model 5/12 and 3/12. Verdict: keep.
