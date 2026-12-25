---
name: external-pack-intake
description: "Use to intake third-party material safely: check for migration and dialect collisions, coordinate and token handling defects, and architectural seams before anything external joins your system."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# External pack intake

## State the base and grade membership, not counts

- Record the exact base commit of live main before you read a pack, and audit the pack against that commit only.

- Walk every module in the pack against shipped code and mark each one as extends shipped code or is absent from shipped code.

- Grade membership screen by screen, route by route, and door by door, and treat a matching count as unproven until the membership matches.

- List the screens, routes, tables, and migrations the pack claims, and check each name exists in shipped code before you trust the claim.

- Report readiness only from that intake, and never merge or deploy on the pack's own say so.

## Check seams, migrations, and safety rules before wiring

- Check every migration number against the live migration ledger, and refuse a number that collides with a shipped migration or a gap the ledger does not explain.

- Check the dialect of every migration and query against the shipped database, and refuse SQLite dialect where the shipped store is MariaDB.

- Check that every new table and query carries the project or workspace scope the shipped code requires, and refuse a table or query that can read across projects.

- Check that cost, permission, and tri-state fields fail closed, and refuse a default that silently grants access or silently invents a value.

- Check that every token is stored hashed and never in plaintext, and refuse a pack that writes a raw token to the database.

## Refuse invented facts and silent defaults

- Refuse any price, rate, warranty, gauge, or deadline the pack invents, and keep each one owner supplied or absent until the owner supplies it.

- Refuse a legal deadline that arrives as a silent numeric default with no jurisdiction table and no citation, and keep it owner configured or null.

- Refuse a score built on invented weights, and keep each weight owner configured or absent until the owner supplies it.

- Refuse a null coordinate that would route to zero latitude and zero longitude, and exclude every bad coordinate flavor from routing before you test a route.

- Refuse a table, field, or overlap claim the pack names but shipped code does not contain, and name the phantom in your intake report.

## Call the Muse-owned seam once

- Build one Muse-owned adapter against shipped code for each shared seam, and require every external pack to call that adapter.

- Cover the seams that failed drop after drop, such as the Books post call, the signer binding, photo reads keyed by job, role binding, and the entitlement import.

- Refuse a pack that re-derives one of those seams with its own signature, its own balance check, or its own role names.

- Build the adapter first when it does not exist yet, and gate the pack on the adapter instead of wiring the pack around it.

- Check the adapter against shipped code with a probe that exercises the real shipped function, and refuse a suite that wires a fake version of the adapter.


