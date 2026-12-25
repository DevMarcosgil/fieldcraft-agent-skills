#!/usr/bin/env python3
"""
render_qa.py — verify a RENDERED mp4 against measured checks, not intentions.

Clean-room tool built for the render-qa skill. Uses ffmpeg/ffprobe + Pillow.
Nothing here is imported from any third-party skill pack.

Usage:
    render_qa.py VIDEO.mp4 [--spec spec.json] [--out REPORT.md]
                 [--captions] [--cuts 8.6,17.2,25.8]

Spec (JSON, every field optional):
    {
      "captions_burned": true,
      "cuts": [8.6, 17.2, 25.8],
      "min_duration": 5, "max_duration": 90,
      "expect_width": 1080, "expect_height": 1920
    }

Exit codes: 0 = PASS (warnings allowed), 1 = FAIL, 2 = tool/usage error.
Writes <video-stem>.render-qa.md and <video-stem>.render-qa.json beside the
video unless --out says otherwise.
"""

import argparse
import json
import math
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageChops, ImageStat

# ---------------------------------------------------------------- thresholds
# Every threshold lives here so the SKILL.md table and the code cannot drift.
TH = {
    "duration_min": 3.0,          # s — shorter is not a render, it's a stub
    "duration_max": 185.0,        # s — YouTube Shorts ceiling (3 min) + slack
    "black_min_run": 0.5,         # s — blackdetect minimum run to record
    "black_fail_run": 2.0,        # s — one black run this long = FAIL
    "black_fail_ratio": 0.10,     # black total > 10% of duration = FAIL
    "freeze_mad": 1.0,            # mean-abs-diff (0..255) below this = frozen
    "freeze_warn_run": 2.0,       # s
    "freeze_fail_run": 3.0,       # s — one frozen run this long = FAIL
    "freeze_fail_ratio": 0.25,    # frozen total > 25% of duration = FAIL
    "mean_volume_fail_db": -50.0, # mean volume below this = near-silent FAIL
    "silence_noise_db": "-45dB",  # silencedetect noise floor
    "silence_min_dur": 1.0,       # s
    "silence_fail_ratio": 0.60,   # silence > 60% of duration = FAIL
    "silence_fail_run_ratio": 0.50,  # one silence > 50% of duration = FAIL
    "silence_warn_ratio": 0.35,
    "cut_mad_change": 20.0,       # frame MAD above this at a cut = real change
                                  # (calibrated Dec 22, 2026 on fleet renders:
                                  #  true cuts measure >= ~30, caption-line
                                  #  changes within a segment <= ~15)
    "scene_mad": 25.0,            # MAD above this between samples = scene cut
    "caption_white_min": 0.004,   # >=0.4% near-white pixels in caption band
    "caption_std_min": 20.0,      # band luma std-dev floor for "text present"
    "caption_frames_needed": 0.5, # >=50% of sampled frames must show captions
    "fps_warn_below": 24.0,
}

results = []  # list of dicts: check, status(PASS/FAIL/WARN/SKIP), detail


def check(name, status, detail):
    results.append({"check": name, "status": status, "detail": detail})


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True,
                          stdin=subprocess.DEVNULL)


def probe(path):
    p = run(["ffprobe", "-v", "error", "-show_streams", "-show_format",
             "-of", "json", path])
    if p.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {p.stderr.strip()[:300]}")
    return json.loads(p.stdout)


def ffmpeg_stderr(path, vf=None, af=None):
    cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-i", path]
    if vf:
        cmd += ["-vf", vf]
    if af:
        cmd += ["-af", af]
    cmd += ["-f", "null", "-"]
    return run(cmd).stderr


# ------------------------------------------------------------------- checks
def check_integrity(info):
    fmt = info.get("format", {})
    streams = info.get("streams", [])
    vids = [s for s in streams if s.get("codec_type") == "video"]
    auds = [s for s in streams if s.get("codec_type") == "audio"]
    try:
        duration = float(fmt.get("duration", 0))
    except (TypeError, ValueError):
        duration = 0.0
    if not vids:
        check("video stream", "FAIL", "no video stream found")
        return duration, None, auds
    v = vids[0]
    w, h = int(v.get("width", 0)), int(v.get("height", 0))
    fps_raw = v.get("avg_frame_rate") or v.get("r_frame_rate") or "0/1"
    try:
        num, den = fps_raw.split("/")
        fps = float(num) / float(den) if float(den) else 0.0
    except Exception:
        fps = 0.0
    check("integrity", "PASS",
          f"duration {duration:.2f}s · {w}x{h} · {fps:.2f} fps · "
          f"video {v.get('codec_name')} · format {fmt.get('format_name')}")
    if duration < TH["duration_min"] or duration > TH["duration_max"]:
        check("duration bounds", "FAIL",
              f"{duration:.2f}s outside [{TH['duration_min']}, "
              f"{TH['duration_max']}]s")
    else:
        check("duration bounds", "PASS", f"{duration:.2f}s within bounds")
    if w == 0 or h == 0 or fps == 0:
        check("dimensions/fps", "FAIL", f"{w}x{h} @ {fps} — degenerate stream")
    elif fps < TH["fps_warn_below"]:
        check("dimensions/fps", "WARN", f"{w}x{h} @ {fps:.2f} fps (< 24)")
    else:
        check("dimensions/fps", "PASS", f"{w}x{h} @ {fps:.2f} fps")
    return duration, v, auds


def check_expected_dims(v, spec):
    ew, eh = spec.get("expect_width"), spec.get("expect_height")
    if not ew and not eh:
        return
    w, h = int(v.get("width", 0)), int(v.get("height", 0))
    if (ew and w != ew) or (eh and h != eh):
        check("expected dimensions", "FAIL",
              f"got {w}x{h}, spec expects {ew}x{eh}")
    else:
        check("expected dimensions", "PASS", f"{w}x{h} matches spec")


def check_black(path, duration):
    err = ffmpeg_stderr(path, vf=f"blackdetect=d={TH['black_min_run']}:"
                                 f"pix_th=0.10")
    runs = []
    for line in err.splitlines():
        if "black_start" in line:
            parts = {}
            for tok in line.split():
                if ":" in tok:
                    k, val = tok.split(":", 1)
                    parts[k] = val
            try:
                runs.append((float(parts["black_start"]),
                             float(parts["black_duration"])))
            except (KeyError, ValueError):
                continue
    total = sum(d for _, d in runs)
    longest = max((d for _, d in runs), default=0.0)
    ratio = total / duration if duration else 0
    detail = (f"{len(runs)} black run(s), total {total:.2f}s "
              f"({ratio:.1%} of duration), longest {longest:.2f}s")
    if longest >= TH["black_fail_run"] or ratio > TH["black_fail_ratio"]:
        check("black frames", "FAIL", detail +
              f" — limits: run < {TH['black_fail_run']}s, total "
              f"<= {TH['black_fail_ratio']:.0%}")
    elif runs:
        check("black frames", "WARN", detail)
    else:
        check("black frames", "PASS", "no black runs >= "
              f"{TH['black_min_run']}s detected")


def sample_frames(path, tmpdir, fps=2, width=160):
    out = os.path.join(tmpdir, "f_%05d.png")
    p = run(["ffmpeg", "-nostdin", "-hide_banner", "-v", "error", "-i", path,
             "-vf", f"fps={fps},scale={width}:-2", out])
    if p.returncode != 0:
        raise RuntimeError(f"frame sampling failed: {p.stderr[:200]}")
    files = sorted(f for f in os.listdir(tmpdir) if f.startswith("f_"))
    return [os.path.join(tmpdir, f) for f in files]


def frame_stats(files):
    """Return (mean_luma list, MAD-vs-previous list)."""
    lumas, mads = [], []
    prev = None
    for f in files:
        im = Image.open(f).convert("L")
        lumas.append(ImageStat.Stat(im).mean[0])
        if prev is not None:
            diff = ImageChops.difference(prev, im)
            mads.append(ImageStat.Stat(diff).mean[0])
        prev = im
    return lumas, mads


def check_freeze_and_scenes(files, duration, sample_fps=2):
    if len(files) < 2:
        check("frozen frames", "SKIP", "too few frames to sample")
        check("scene changes", "SKIP", "too few frames to sample")
        return
    _, mads = frame_stats(files)
    step = 1.0 / sample_fps
    # frozen runs: consecutive MADs below the freeze threshold
    runs, cur = [], 0.0
    for m in mads:
        if m < TH["freeze_mad"]:
            cur += step
        else:
            if cur > 0:
                runs.append(cur)
            cur = 0.0
    if cur > 0:
        runs.append(cur)
    total = sum(runs)
    longest = max(runs, default=0.0)
    ratio = total / duration if duration else 0
    detail = (f"{len(runs)} frozen run(s), total {total:.1f}s "
              f"({ratio:.1%}), longest {longest:.1f}s "
              f"(frame MAD < {TH['freeze_mad']})")
    if longest >= TH["freeze_fail_run"] or ratio > TH["freeze_fail_ratio"]:
        check("frozen frames", "FAIL", detail)
    elif longest >= TH["freeze_warn_run"]:
        check("frozen frames", "WARN", detail)
    else:
        check("frozen frames", "PASS", detail)
    scenes = sum(1 for m in mads if m > TH["scene_mad"])
    if scenes == 0 and duration > 10:
        check("scene changes", "WARN",
              f"0 scene changes detected in {duration:.0f}s "
              f"(MAD > {TH['scene_mad']}) — single static shot?")
    else:
        check("scene changes", "PASS",
              f"{scenes} scene change(s) detected (MAD > {TH['scene_mad']})")


def check_audio(path, duration, auds):
    if not auds:
        check("audio stream", "FAIL", "no audio stream — silent render")
        check("loudness", "SKIP", "no audio stream")
        check("silence", "SKIP", "no audio stream")
        return
    check("audio stream", "PASS",
          f"{len(auds)} stream(s), codec {auds[0].get('codec_name')}")
    err = ffmpeg_stderr(path, af="volumedetect")
    mean_v = max_v = None
    for line in err.splitlines():
        if "mean_volume" in line:
            try:
                mean_v = float(line.split(":")[-1].replace("dB", "").strip())
            except ValueError:
                pass
        if "max_volume" in line:
            try:
                max_v = float(line.split(":")[-1].replace("dB", "").strip())
            except ValueError:
                pass
    if mean_v is None:
        check("loudness", "FAIL", "volumedetect produced no mean_volume")
    elif mean_v < TH["mean_volume_fail_db"]:
        check("loudness", "FAIL",
              f"mean volume {mean_v:.1f} dB < {TH['mean_volume_fail_db']} dB "
              f"— near-silent render (max {max_v} dB)")
    else:
        check("loudness", "PASS",
              f"mean {mean_v:.1f} dB, max {max_v:.1f} dB")
    err = ffmpeg_stderr(
        path, af=f"silencedetect=noise={TH['silence_noise_db']}:"
                 f"d={TH['silence_min_dur']}")
    starts, silences = [], []
    for line in err.splitlines():
        if "silence_start" in line:
            try:
                starts.append(float(line.split(":")[-1].strip()))
            except ValueError:
                pass
        if "silence_duration" in line:
            try:
                silences.append(
                    float(line.split("silence_duration:")[-1].strip()))
            except ValueError:
                pass
    total = sum(silences)
    longest = max(silences, default=0.0)
    ratio = total / duration if duration else 0
    detail = (f"{len(silences)} silence run(s) >= {TH['silence_min_dur']}s "
              f"below {TH['silence_noise_db']}, total {total:.1f}s "
              f"({ratio:.1%}), longest {longest:.1f}s")
    if ratio > TH["silence_fail_ratio"] or \
            (duration and longest / duration > TH["silence_fail_run_ratio"]):
        check("silence", "FAIL", detail)
    elif ratio > TH["silence_warn_ratio"]:
        check("silence", "WARN", detail)
    else:
        check("silence", "PASS", detail)


def grab_frame(path, t, width, dest):
    p = run(["ffmpeg", "-nostdin", "-hide_banner", "-v", "error", "-ss", f"{t:.3f}",
             "-i", path, "-frames:v", "1", "-vf", f"scale={width}:-2", dest])
    return p.returncode == 0 and os.path.exists(dest)


def mad_between(a_path, b_path):
    a = Image.open(a_path).convert("L")
    b = Image.open(b_path).convert("L")
    if a.size != b.size:
        b = b.resize(a.size)
    return ImageStat.Stat(ImageChops.difference(a, b)).mean[0]


def check_cuts(path, cuts, tmpdir):
    if not cuts:
        return
    bad = []
    details = []
    for i, t in enumerate(cuts):
        best = 0.0
        for off in (0.2, 0.35, 0.5):
            a = os.path.join(tmpdir, f"cut{i}_a.png")
            b = os.path.join(tmpdir, f"cut{i}_b.png")
            if grab_frame(path, max(0.0, t - off), 320, a) and \
                    grab_frame(path, t + off, 320, b):
                best = max(best, mad_between(a, b))
        ok = best > TH["cut_mad_change"]
        details.append(f"{t:.2f}s MAD {best:.1f} {'ok' if ok else 'NO CHANGE'}")
        if not ok:
            bad.append(t)
    if bad:
        check("planned cuts", "FAIL",
              f"{len(bad)}/{len(cuts)} cut(s) show no frame change "
              f"(MAD <= {TH['cut_mad_change']}): " + "; ".join(details))
    else:
        check("planned cuts", "PASS",
              f"all {len(cuts)} cut(s) change: " + "; ".join(details))


def check_captions(path, duration, tmpdir):
    # HEURISTIC — no OCR engine on this box. Burned captions in our pipeline
    # are bold near-white text in the lower third. We sample frames across the
    # middle of the video and measure near-white pixel fraction + luma
    # variance inside the caption band (y 60%..93% of frame height).
    n = 8
    hits, details = 0, []
    for i in range(n):
        t = duration * (0.08 + 0.84 * (i + 0.5) / n)
        f = os.path.join(tmpdir, f"cap{i}.png")
        if not grab_frame(path, t, 480, f):
            continue
        im = Image.open(f).convert("RGB")
        w, h = im.size
        band = im.crop((0, int(0.60 * h), w, int(0.93 * h)))
        gray = band.convert("L")
        std = ImageStat.Stat(gray).stddev[0]
        px = band.load()
        bw, bh = band.size
        white = 0
        total = 0
        for y in range(0, bh, 2):
            for x in range(0, bw, 2):
                r, g, b = px[x, y]
                total += 1
                if r > 205 and g > 205 and b > 205:
                    white += 1
        frac = white / total if total else 0
        hit = frac >= TH["caption_white_min"] and std >= TH["caption_std_min"]
        hits += 1 if hit else 0
        details.append(f"{t:.0f}s white {frac:.2%} std {std:.0f} "
                       f"{'hit' if hit else 'miss'}")
    need = math.ceil(n * TH["caption_frames_needed"])
    if hits >= need:
        check("captions (heuristic)", "PASS",
              f"{hits}/{n} sampled frames show caption-band text: " +
              "; ".join(details))
    else:
        check("captions (heuristic)", "FAIL",
              f"only {hits}/{n} sampled frames show caption-band text "
              f"(need {need}): " + "; ".join(details))


# --------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="Render QA gate for mp4 files")
    ap.add_argument("video")
    ap.add_argument("--spec", help="JSON spec file")
    ap.add_argument("--out", help="report path (default: beside the video)")
    ap.add_argument("--captions", action="store_true",
                    help="spec says captions are burned in — run the check")
    ap.add_argument("--cuts", help="comma-separated cut timestamps (seconds)")
    args = ap.parse_args()

    if not os.path.isfile(args.video):
        print(f"error: no such file: {args.video}", file=sys.stderr)
        return 2
    spec = {}
    if args.spec:
        with open(args.spec) as fh:
            spec = json.load(fh)
    if args.captions:
        spec["captions_burned"] = True
    if args.cuts:
        spec["cuts"] = [float(x) for x in args.cuts.split(",") if x.strip()]
    if "min_duration" in spec:
        TH["duration_min"] = float(spec["min_duration"])
    if "max_duration" in spec:
        TH["duration_max"] = float(spec["max_duration"])

    try:
        info = probe(args.video)
    except RuntimeError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    duration, vstream, auds = check_integrity(info)
    if vstream is not None:
        check_expected_dims(vstream, spec)
        check_black(args.video, duration)
        with tempfile.TemporaryDirectory() as td:
            files = sample_frames(args.video, td)
            check_freeze_and_scenes(files, duration)
            check_cuts(args.video, spec.get("cuts") or [], td)
            if spec.get("captions_burned"):
                check_captions(args.video, duration, td)
            else:
                check("captions (heuristic)", "SKIP",
                      "spec does not claim burned-in captions")
    check_audio(args.video, duration, auds)

    failed = [r for r in results if r["status"] == "FAIL"]
    verdict = "FAIL" if failed else "PASS"

    stem = os.path.splitext(os.path.abspath(args.video))[0]
    md_path = args.out or (stem + ".render-qa.md")
    json_path = os.path.splitext(md_path)[0] + ".json"
    lines = [f"# Render QA — {os.path.basename(args.video)}",
             f"\n**Verdict: {verdict}**\n",
             "| Check | Status | Measured |",
             "|---|---|---|"]
    for r in results:
        lines.append(f"| {r['check']} | {r['status']} | "
                     f"{r['detail'].replace('|', '/')} |")
    lines.append("\nThresholds: " + json.dumps(TH))
    lines.append("Method: ffprobe + ffmpeg (blackdetect, silencedetect, "
                 "volumedetect) + Pillow frame sampling. Caption check is a "
                 "documented heuristic (no OCR engine on this box).")
    with open(md_path, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(json_path, "w") as fh:
        json.dump({"video": os.path.abspath(args.video), "verdict": verdict,
                   "results": results, "thresholds": TH}, fh, indent=2)

    print(f"Render QA: {verdict} — report: {md_path}")
    for r in results:
        print(f"  [{r['status']}] {r['check']}: {r['detail']}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
