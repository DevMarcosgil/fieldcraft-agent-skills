---
name: render-qa
description: "Use to QA rendered media and files: compare outputs against calibrated thresholds, catch hangs and silent failures in media pipelines, and record measured values with dates instead of eyeballing quality."
---

> **Public edition.** Cleaned and generalized from a production skill library. Names, accounts, and machine details were removed; worked examples are illustrative unless a section presents them as a dated field record. Adapt thresholds, systems, and examples to your operation.

# Render QA — verify the rendered file, not the intention

## Overview
A render can "succeed" and still ship broken: silent audio, a frozen stretch, missing burned captions, a seam where the picture never changes. This skill is the gate that catches those by measuring the finished MP4 with ffprobe/ffmpeg + Pillow frame sampling. Every check reports a measured value against a stated threshold — no vibes, no "looks fine."

## The tool
`scripts/render_qa.py` — one file, stdlib + Pillow, ffmpeg/ffprobe on PATH.

```
python3 scripts/render_qa.py VIDEO.mp4 \
    [--spec spec.json] [--out REPORT.md] [--captions] [--cuts 8.6,17.2,25.8]
```

- Exit codes: **0 = PASS** (warnings allowed), **1 = FAIL**, **2 = tool/usage error**.
- Output: `<video-stem>.render-qa.md` + `.json` beside the video (or `--out` path): one row per check — status + measured values — plus the full threshold table used.
- Runtime: ~35–65s for a ~45s Short on this VM. Budget for it in a pipeline; don't skip it for time.

## Spec (optional JSON — every field optional)
```json
{
  "captions_burned": true,
  "cuts": [8.6, 17.2, 25.8, 34.4],
  "min_duration": 5, "max_duration": 90,
  "expect_width": 1080, "expect_height": 1920
}
```
No spec = the structural checks still run (integrity, black, freeze, scenes, audio, silence); cuts and captions are SKIP, and the report says so. `--captions` / `--cuts` set the same fields from the command line.

## Checks and thresholds (the code's TH table is the source of truth)
| Check | Method | FAIL when |
|---|---|---|
| Integrity | ffprobe streams/format | no video stream; degenerate dims/fps |
| Duration bounds | ffprobe | outside [3s, 185s] (spec can override) |
| Expected dimensions | ffprobe vs spec | width/height mismatch |
| Black frames | ffmpeg `blackdetect` (d=0.5s, pix_th=0.10) | any run ≥ 2.0s, or black total > 10% of duration |
| Frozen frames | frame sampling @2fps, 160px wide; run of frame-to-frame MAD < 1.0 | any run ≥ 3.0s, or frozen total > 25% of duration (WARN ≥ 2.0s) |
| Scene changes | same sampling; MAD > 25.0 between samples | never FAILs alone — WARN if 0 changes in a >10s video |
| Planned cuts | frames at cut ±(0.2/0.35/0.5)s, MAD at 320px wide | any planned cut with best MAD ≤ 20.0 (picture didn't change at the seam). Threshold calibrated on fleet renders: true cuts measure ≥ ~30, caption-line changes within a segment ≤ ~15 |
| Audio stream | ffprobe | no audio stream |
| Loudness | ffmpeg `volumedetect` | mean volume < −50 dB (near-silent render) |
| Silence | ffmpeg `silencedetect` (noise −45dB, min 1.0s) | silence > 60% of duration, or one run > 50% of duration (WARN > 35%) |
| Captions | **heuristic, no OCR** — see below | < 50% of sampled frames show caption-band text |

## The caption check is a heuristic — stated plainly
There is **no OCR engine on this box** (no tesseract), so the caption check does NOT read text. Our pipeline burns bold near-white captions into the lower third; the check samples 8 frames across the middle 8–92% of the video and, in the caption band (y = 60–93% of frame height), requires ≥ 0.4% near-white pixels AND band luma std-dev ≥ 20. A frame meeting both = "hit"; PASS needs hits in ≥ 50% of sampled frames. It proves *caption-shaped text is present in the band*, not that the words are right. If an OCR engine is ever installed, replace this check and update this section — until then, never describe a caption PASS as "captions verified correct."

## Where it slots into the your product Shorts flow (documented, not wired)
In the `your-shorts-engine` runbook, the natural slot is **immediately after assembly, before the upload step**: render → `render_qa.py <file> --captions --cuts <segment boundaries from the slot's production notes>` → post only on exit 0; on FAIL, the slot stays unposted and the verdict file names the broken check. The production recipe already hand-checks ffprobe dimensions and volumedetect means informally — this gate replaces that eyeball pass with thresholds and a saved verdict. **This pass documents the slot only** — the shorts engine and its crons are unchanged until the owner orders the wiring.

## Eval (eval-or-delete — run Dec 22, 2026, artifacts in the eval folder)
- **Real render** — `sample-render.mp4` (your product Shorts, Dec 21): **PASS, exit 0**, all 10 checks. Measured values matched the production manifest's own independent ffprobe notes exactly (43.00s, 1080×1920@30, mean −22.4 dB / max −1.4 dB); 4 scene changes found (the recipe's 5 segments); caption heuristic 8/8 frames hit (near-white 1.68–3.75% vs 0.4% threshold).
- **Planted defect 1 — audio stripped** (`defect-no-audio.mp4`): **FAIL, exit 1**, named by the right check: "audio stream: no audio stream — silent render."
- **Planted defect 2 — 6s frozen section spliced in at 15s** (`defect-frozen.mp4`): **FAIL, exit 1**, named by the right check: "frozen frames: 1 frozen run, 5.5s (12.8%), longest 5.5s" (5.5s measured vs 6.0s planted — the 2fps sampler rounds the boundary frames; still 1.8× the 3.0s FAIL line).
- **Cuts path** — verified both directions on the same real render, after two honest stumbles. First run used guessed segment boundaries (8.6/17.2/25.8/34.4s) and FAILed 2 of 4 — correctly: a MAD sweep showed the true cuts at 9/18/27/36s (MAD 31–63) and the guesses sat mid-segment. The sweep also exposed that the original 4.0 change threshold couldn't separate a true cut from a caption-line change (≤ ~15), so the threshold was recalibrated to 20.0 from the measured data. Re-run: true boundaries **PASS** (MAD 63.5 / 51.4 / 41.1 / 32.0), bogus mid-segment cut at 12.0s **FAILs** (MAD 4.3). A backgrounded run also hung on ffmpeg stdin during this eval — the script now forces `-nostdin` + `stdin=DEVNULL` on every ffmpeg call, which is the mode pipeline/cron callers actually run in.
- Verdict: **keep.**

## Hard rails
- **FAIL means do not post.** No overriding a FAIL because the render "looks fine" in a thumbnail — the file was measured, the thumbnail wasn't.
- **Never soften a verdict file after the fact.** Re-render and re-run; the new verdict replaces the old.
- Thresholds live in ONE place (the script's `TH` table). Changing a threshold = editing the table + noting it here, never passing a one-off fudge.
- The caption PASS is presence-only (heuristic above). Wrong words in captions are a script-review problem, not this gate's claim.
