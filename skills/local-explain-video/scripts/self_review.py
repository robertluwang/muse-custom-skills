#!/usr/bin/env python3
"""Post-render self-review gate for explain-video.

Concept inspired by OpenMontage review 2026-12-21, implemented
independently. Stdlib + ffmpeg/ffprobe only; no network.

Checks: streams/resolution/duration, audio levels (volumedetect),
sampled frames for black frames (signalstats YAVG), optional SRT
presence/cue sanity/spacing, and extracts frames (incl. one at the
first caption cue start) for visual inspection. Caption readability
at cue start (fully opaque, no dim fade-in) is a visual check — the
extracted cue-start frame is where to look.

Usage:
  self_review.py final.mp4 [--srt voice.srt] [--frames-dir DIR]
                 [--expect 1920x1080] [--strict]
Exit: 0 = pass (warnings allowed unless --strict), 1 = fail.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

results = []  # (level, name, detail) level: PASS/WARN/FAIL/INFO

def report(level, name, detail=""):
    results.append((level, name, detail))
    print(f"[{level}] {name}" + (f" — {detail}" if detail else ""))

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def probe(path):
    r = run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
             "-of", "json", str(path)])
    if r.returncode != 0:
        return None
    return json.loads(r.stdout)

def frame_yavg(path, t):
    r = run(["ffmpeg", "-v", "info", "-ss", str(t), "-i", str(path),
             "-frames:v", "1", "-vf", "signalstats,metadata=print",
             "-f", "null", "-"])
    m = re.search(r"lavfi\.signalstats\.YAVG=([\d.]+)", r.stderr)
    return float(m.group(1)) if m else None

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("video")
    ap.add_argument("--srt")
    ap.add_argument("--frames-dir")
    ap.add_argument("--expect", default="1920x1080")
    ap.add_argument("--strict", action="store_true",
                    help="treat warnings as failures")
    ap.add_argument("--samples", type=int, default=6)
    a = ap.parse_args()
    v = Path(a.video)
    if not v.exists() or v.stat().st_size == 0:
        report("FAIL", "file", f"{v} missing or empty"); return 1
    info = probe(v)
    if not info:
        report("FAIL", "ffprobe", "could not probe file"); return 1
    streams = info.get("streams", [])
    vid = next((s for s in streams if s["codec_type"] == "video"), None)
    aud = next((s for s in streams if s["codec_type"] == "audio"), None)
    dur = float(info["format"].get("duration", 0))
    report("INFO", "file", f"{v.name} {v.stat().st_size/1e6:.1f} MB, {dur:.1f}s")
    if vid:
        res = f"{vid['width']}x{vid['height']}"
        lvl = "PASS" if res == a.expect else "WARN"
        report(lvl, "video stream", f"{vid['codec_name']} {res} "
               f"{eval(vid.get('r_frame_rate','0')):.0f}fps")
    else:
        report("FAIL", "video stream", "none found")
    if dur <= 0:
        report("FAIL", "duration", "zero or unreadable")
    # Audio levels
    if aud:
        r = run(["ffmpeg", "-i", str(v), "-af", "volumedetect",
                 "-f", "null", "-"])
        mean = re.search(r"mean_volume:\s*(-?[\d.]+) dB", r.stderr)
        peak = re.search(r"max_volume:\s*(-?[\d.]+) dB", r.stderr)
        if mean and peak:
            mv, pv = float(mean.group(1)), float(peak.group(1))
            if mv < -40:
                report("FAIL", "audio level", f"mean {mv} dB (near-silent?)")
            elif pv > -0.1:
                report("WARN", "audio level",
                       f"mean {mv} dB, max {pv} dB (clipping risk)")
            else:
                report("PASS", "audio level", f"mean {mv} dB, max {pv} dB")
        else:
            report("WARN", "audio level", "volumedetect unparsable")
    else:
        report("FAIL", "audio stream", "none found (narration missing?)")
    # Sampled frames: black-frame detection + extraction
    frames_dir = Path(a.frames_dir) if a.frames_dir else None
    if frames_dir:
        frames_dir.mkdir(parents=True, exist_ok=True)
    black = []
    if vid and dur > 0:
        for i in range(a.samples):
            t = dur * (i + 0.5) / a.samples
            y = frame_yavg(v, t)
            # limited-range black is Y=16; dark-but-real scenes ~30+
            if y is not None and y <= 20:
                black.append((round(t, 1), round(y, 1)))
            if frames_dir:
                run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(v),
                     "-frames:v", "1", "-y",
                     str(frames_dir / f"frame-{i+1:02d}-{t:.0f}s.png")])
        if black:
            report("FAIL", "black frames", f"near-black at {black}")
        else:
            report("PASS", "black frames",
                   f"none in {a.samples} sampled frames")
    # SRT checks
    if a.srt:
        srt = Path(a.srt)
        if not srt.exists():
            report("FAIL", "srt", f"{srt} not found")
        else:
            text = srt.read_text(errors="replace")
            cues = re.findall(
                r"(\d+):(\d+):(\d+),(\d+)\s*-->\s*(\d+):(\d+):(\d+),(\d+)",
                text)
            if not cues:
                report("FAIL", "srt", "no cues parsed")
            else:
                last = cues[-1]
                end = (int(last[4])*3600 + int(last[5])*60 +
                       int(last[6]) + int(last[7])/1000)
                lvl = "PASS" if end <= dur + 1.5 else "WARN"
                report(lvl, "srt cues",
                       f"{len(cues)} cues, last ends {end:.1f}s "
                       f"vs video {dur:.1f}s")
                # run-1 bug: missing space after punctuation
                bad = re.findall(r"[a-z][,.][a-z]", text)
                if bad:
                    report("WARN", "srt spacing",
                           f"possible missing spaces: {bad[:5]}")
                else:
                    report("PASS", "srt spacing", "no glued punctuation")
                if frames_dir and cues:
                    c = cues[0]
                    t0 = (int(c[0])*3600 + int(c[1])*60 + int(c[2]) +
                          int(c[3])/1000)
                    run(["ffmpeg", "-v", "error", "-ss", str(t0 + 0.05),
                         "-i", str(v), "-frames:v", "1", "-y",
                         str(frames_dir / "frame-cue-start.png")])
                    report("INFO", "caption cue-start frame",
                           "frame-cue-start.png — caption must be fully "
                           "opaque/readable here, no dim fade-in")
    else:
        report("INFO", "srt", "not provided; caption check skipped")
    fails = sum(1 for l, *_ in results if l == "FAIL")
    warns = sum(1 for l, *_ in results if l == "WARN")
    verdict = "FAIL" if fails or (a.strict and warns) else "PASS"
    print(f"\nSELF-REVIEW: {verdict} "
          f"({fails} fail, {warns} warn"
          + (", strict" if a.strict else "") + ")")
    if frames_dir:
        print(f"Frames for visual check: {frames_dir}")
    return 1 if verdict == "FAIL" else 0

if __name__ == "__main__":
    sys.exit(main())
