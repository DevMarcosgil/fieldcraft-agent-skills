---
name: lead-intake
description: "Use for lead intake from forms, calls, and messages: normalize names, phones, and emails; guard against spreadsheet formula injection; dedupe before creating records; and keep imports dry-run safe."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# lead-intake

Takes raw web-form posts and turns them into clean, deduped, scored rows in a Google Sheet.

Converted from n8n templates **17175** (validation + spreadsheet safety) and **17618**
(field aliasing + dedupe key). Pure Node built-ins, **zero npm dependencies**, no n8n
instance. Script: `scripts/lead-intake.mjs`.

## Run it

```bash
node ~/.claude/skills/lead-intake/scripts/lead-intake.mjs --self-test
node ~/.claude/skills/lead-intake/scripts/lead-intake.mjs --in leads.json
node ~/.claude/skills/lead-intake/scripts/lead-intake.mjs --in leads.json --sheet <id> --write
```

`--in` takes a JSON array (or single object) of raw form bodies. **Dry-run is the default** —
nothing is written without `--write`.

| flag | meaning |
|---|---|
| `--self-test` | 16 regression assertions, no network |
| `--sheet <id>` | spreadsheet id (or set `LEADS_SHEET_ID` in secrets.env) |
| `--tab <name>` | worksheet tab, default `Leads` |
| `--write` | actually append |
| `--json` | machine-readable output |

## ⚡ Scoring is yours to set

`qualifyLead()` in the script has every weight at `0`, so today every lead scores 0 and the
sort order is meaningless. **This is a business call, not a technical one** — the same open
question as `qualifyLead()` in the [Your Service Area] Lead Engine.

Signals already computed and waiting:

| signal | meaning |
|---|---|
| `lead.phone` | a callable number vs email-only |
| `lead.business_email` | domain is not a free provider → commercial vs residential |
| `lead.address` / `.city` | they gave a job location |
| `lead.job_type` | "TPO", "shingle", "repair", "replacement" |
| `lead.urgency` | "emergency", "this month", "just researching" |
| `lead.message.length` | how much they actually wrote |
| `lead.source` | which form / site / utm |

Set the integers, re-run `--self-test`, and the note about unset weights disappears.

## What it does, in order

1. **Alias** the field names — `your-name`, `your-phone`, `contact_name`, `job_description`…
   Contact Form 7 / WPForms naming is already covered. Add site-specific names to `ALIASES`.
2. **Junk-filter with a written reason** — honeypot, disposable domain, unreachable,
   too-short-with-no-phone, link spam. Nothing is discarded silently; every rejection
   carries the reason into the sheet.
3. **Normalize** — name casing that survives `o'brien` and `anna-maria`, US phone to E.164,
   business-vs-free email domain.
4. **De-formula** — see below.
5. **Dedupe** against keys already in the sheet, incrementing `enquiry_count`.
6. **Score** — `qualifyLead()`, above.

## Traps this encodes (each cost someone a real bug)

**Spreadsheet formula injection.** Sheets writes with `valueInputOption=USER_ENTERED`: the
cell is interpreted as if you typed it. A lead named `=HYPERLINK("http://evil","Click")`
becomes a live link in your sheet. The guard prefixes `'` to anything starting `= + - @ \t \r`
and does it **recursively through nested objects and arrays** — forms post nested bodies, and
first-level-only sanitizing leaves exactly the cases nobody inspects.

**Every phone is stored as `'[your phone]`, and that is correct.** E.164 starts with `+`, which
Sheets reads as unary-plus — `[your phone]` would be stored as the *number* 18,595,550,142,
losing the format and breaking the dedupe lookup. Sheets consumes the apostrophe as a text
marker and never displays it.

**Dedupe keys are prefixed `p:` / `e:`, never a bare number.** A digits-only key gets stored
by Sheets as a number and the lookup then silently stops matching.

**`website` is NOT a honeypot field.** Plenty of real forms ask for one. Using it as a trap
discards every lead who fills it in, invisibly. The trap names are `_gotcha`, `hp_field`,
`nickname_confirm`.

**A short message is not junk if they left a phone.** "Call me" + a number is a real lead.
Only the combination of short-message *and* no-phone is rejected.

**Disposable-domain matching includes subdomains** — `mail.tempmail.com` is `tempmail.com`.

## Conversion notes (what changed vs the originals)

- **17175 is Italian-authored and hardcoded `+39`** with a trunk-zero rule that is wrong for
  North America. Re-based on `+1` with 17618's leading-1 strip `/^1(?=\d{10}$)/`.
- **Merging the two templates created a bug neither had.** 17175's junk check read raw
  property names (`raw.email`); 17618's aliasing maps `your-email` → `email`. Merged, a
  Contact Form 7 lead hit the junk filter before aliasing ran, was judged unreachable, and
  was binned. `classifyJunk()` now resolves through the same `ALIASES`. Regression-tested.
- Dropped: the n8n webhook/respond transport, the Telegram notify branch, and 17175's
  shared-secret header check (that guards a public webhook URL; this runs from a file).

## Limits — stated, not hidden

- **Repeat enquiries are detected but NOT written.** `enquiry_count` increments in the report;
  updating an existing row is not implemented. They print as `AGAIN` for manual review.
- Needs `GOOGLE_REFRESH_TOKEN_WORKSPACE` (scope `spreadsheets`) for any sheet operation.
  Without it the script fails with the exact mint command to run.
- No email/SMS is sent. Intake only.

## Related

`invoice-reconcile` (same conversion lineage, money path) · `google-maps-scraper` (outbound
lead sourcing — this skill handles *inbound*) · `[your-lead-source]` memory note.

## Field Results — proof, not theory

Field result (verified, Dec 2026): a governed lead-mining run on this system pulled 194 prospects at [amount] per contact and pushed 161 new contacts into the CRM with zero failed records. Lists ship stamped not-outreach-ready until enrichment and a DNC scrub clear them — the system treats consent as a gate, not a garnish.
