---
name: missing-input-live-check
description: "Use before listing an account, enrollment, plan, or credential as missing: check the records an existing account would leave, read the live configuration, distinguish never-created from wrong-account or dead-credential states, and correct false blockers."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Missing Input Live Check

## Verify the account exists before calling it missing

- Check whether the user already has the account, enrollment, subscription, or paid plan before you list it as missing, as a blocker, or as a step only the user can do. Treat memory, a launch board, and a pasted report as leads to verify, not as proof of absence.

- Search the records an existing account would leave behind, starting with the connected inbox for the welcome, receipt, renewal, and agreement messages, then saved memory and prior work that only an account holder could have produced, such as builds, listings, or filings under that account.

- Read the provider account itself when a sign-in or connector reaches it, and match what you find to the exact entity, team, or workspace the work needs. An account under the wrong entity is a different problem from no account, and the fix differs.

- Separate the four states that get collapsed into missing. Name which one the evidence supports out of never created, created but not reachable from here, reachable but lapsed or unpaid, and active and usable.

## Verify the configured account before asking for a credential

- Read the live configuration that will consume the credential before you ask the user to create, paste, or replace one. Name the account, sender, workspace, or tenant the configuration actually points at, and check that any in-app field you plan to use really exists. A credential created for a neighboring account the user also owns fixes nothing.

- Check whether a credential is already stored and whether it still works, without exposing its value. Separate never stored, stored but rejected or revoked, stored for the wrong account, and stored and working. A dead stored credential is not a missing one, and the remedy and the proof differ.

- Check that the target account can issue the credential type you are asking for before sending the user to create it. Confirm prerequisites such as a required security setting, plan tier, or admin role from the provider account itself, so the user is not sent to a form their account cannot use.

- Explain an unfamiliar credential term in plain words the first time you use it, including whether the user already has one or the provider creates it during the step. Name the single action that is theirs and what you will do with the result, including the proof step that shows it works.

## Present an unverified absence honestly

- Label the input unverified when the checks above find nothing, and say where you looked. Absence in one inbox or one note proves only that it was not found there.

- Ask the user to confirm before you send them to buy, enroll, or create anything on an unverified absence. Phrase it as a check on your search, not as a purchase step, so an account they already paid for surfaces before money moves.

- Keep unverified inputs below verified blockers on a status board, and never let one anchor the next step. A board that mixes proven blockers with unchecked absences sends the user shopping for things they own.

- Correct the record everywhere the false missing input was written when a check overturns it, and say plainly in the reply that the earlier blocker was wrong. Leave no board, brief, or reminder still asking the user to create what already exists.


