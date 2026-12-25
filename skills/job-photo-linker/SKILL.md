---
name: job-photo-linker
description: "Use to organize job photos from device libraries: read timestamps and location metadata carefully, cluster likely site visits, handle edge cases explicitly, and attach photos to jobs with an auditable trail."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Job Photo Linker

Joins three things on the **job ID**: the invoice line in the books sheet, the
photos of that job, and the content generated from both.

**Skill root:** `[your skills folder]`
**Sheet (READ ONLY):** `[your sheet ID]` — "[Your Company] Roofing Books", tab *2. Customer / Job Master List*
**Photo root:** `[your photo folder] Project Bids and Completed Work\`

## Hard rules

- **NEVER write to the Google Sheet.** `books.py` has no write path by design.
- **`--apply` copies, never moves or deletes.** Originals stay where they are.
- Never assign photos to a job on a guess. Below the confidence threshold the
  shoot is reported UNMATCHED for a human to resolve. A wrong photo on a
  customer's job is worse than a gap.
- Many job rows may lack a Repair Price; if it is
  blank, the content pack says so rather than estimating.

## Why Google Photos is not in this picture

A common first ask is Google Photos albums named by invoice number. **That
is not buildable and will not become buildable.** Google removed the
`photoslibrary.readonly`, `photoslibrary.sharing`, and `photoslibrary` scopes
after 2025-03-31; the surviving read scope is `readonly.appcreateddata`, so an
app can only ever see media *it uploaded itself*. `albums.list` now returns
"albums created by your app" only. Google Photos also does not support service
accounts. So no script can enumerate your existing albums, by name or otherwise.

This skill therefore uses **Drive**, which has no such restriction — the full
`drive` scope still reads all of a user's own content from a signed-in
Google account you control. See
`[your design notes]` for the full reasoning.

## Usage

```bash
cd [your skills folder]

python link_photos.py                              # report only, touches nothing
python link_photos.py --json out\manifest.json     # + write the manifest
python link_photos.py --job JOB-001       # one job
python link_photos.py --apply                      # COPY photos into per-job folders
```

## How the matching works

Photos carry an EXIF timestamp and sometimes GPS; jobs carry a date and an
address. Neither is decisive alone, so three signals combine:

1. **Site-visit clustering** — photos within ~120 m and ~3 h are one visit.
   GPS splits visits when present; time gaps do it when not. 3 h, not 12 —
   a whole workday covers several sites.
2. **Date proximity** — shoot date against the job's received/completed window.
   This is a *weighted signal, not a veto*: job photos routinely precede Date
   Completed by days. Only a gap over 60 days rejects outright.
3. **Filename address tokens** — the strongest signal, because a human typed
   the address when naming the file. `123 Example St 1.heic` → the job at
   "123 Example St".

A shoot is assigned only when the score clears `MIN_SCORE` **and** beats the
runner-up. Every match prints its evidence, so a wrong link is visible rather
than silent.

**Same-address siblings.** One address may be billed as several sequential jobs
(for example, two different job IDs at 123 Example St). A tie between jobs at the same
address is one site with several invoice lines, not ambiguity — the shoot
attaches to the best-dated job and the siblings are recorded.

## Known data limits — measure these in your own library first

Do not assume your data is cleaner than it is. Count these before you run:

| Reality to measure | How to count it | Consequence |
|---|---|---|
| Real job rows vs. bookkeeping rows | Rows in your master list whose Job ID matches your job-ID pattern | Bookkeeping labels (Office, Marketing, vendor names) sit in the Job ID column; a `JOB_ID_RE` filter keeps them out |
| Photos with an EXIF timestamp | Sample your photo dump and read EXIF | Photos from folders that were re-encoded (for example by a messaging app) may have **no EXIF at all** — unmatchable by this method |
| Photos with GPS | Same EXIF sample | GPS refines clustering; absence is not fatal |
| Photos already in a per-job folder | Folder audit | Per-job folders often hold invoices only, with photos in one undifferentiated dump |
| Job rows with a Repair Price | Count non-blank price cells | Content packs must not invent the missing ones |
| Job rows with an address | Count non-blank address cells | No address = no token matching for that job |

Watch for parallel job-numbering schemes (for example a short form and a
long form with a name suffix). They are **different sequences** — a short-form
ID is not the same job as the similar-looking long-form ID. `normalize_job_id`
preserves the year part exactly and only fixes spacing and case.

## Parked blockers

- **Geocoding needs a valid key.** If your maps API key is invalid or
  restricted, geocoding returns a request-denied error and stays off. With a
  valid key, job addresses could be geocoded and GPS would become the decisive
  signal, matching GPS-bearing photos directly. Until then, clustering only.
- **Photos without EXIF cannot be recovered by this method.** A batch of
  re-encoded pictures needs a human to say which job they belong to.

## Files

- `scripts/exif_read.py` — dependency-free HEIC/JPEG EXIF reader. The reader is dependency-free by design —
  no third-party EXIF packages to install or vet.
  Note `find_tiff`: HEIF puts a 4-byte offset before the `Exif\0\0` marker, so
  the TIFF header is *not* at marker+6 as it is in JPEG — assuming that silently
  returns zero tags on most HEIC files.
- `scripts/books.py` — read-only sheet access. Columns matched by header name,
  never position.
- `scripts/link_photos.py` — clustering, scoring, manifest, optional copy.

## Feeding content

The manifest is the input to the `content-factory` skill: each matched job gives
real photos plus the real Repair Description, Type, Status, and (when present)
price. Do not restate the customer's name or exact address in public content —
`content-factory` carries your legal gates.
