#!/usr/bin/env python3
"""Piper offline TTS fallback for explain-video (added 2026-12-21).

Edge TTS remains the default voice. Piper is the no-network fallback
(concept noted in OpenMontage review 2026-12-21; this wrapper is
original). It never downloads anything: both the piper binary and a
voice model (.onnx + .onnx.json) must already exist locally.

Config via environment:
  PIPER_BIN    path to piper executable (default: "piper" on PATH)
  PIPER_VOICE  path to voice .onnx model (required, no default)

Usage:
  PIPER_VOICE=/path/en_US-lessac-medium.onnx \
    tts_piper.py narration.txt audio/voice.wav
  echo "text" | PIPER_VOICE=... tts_piper.py - audio/voice.wav

Optional install (Robert to approve; not done by this script):
  ~/workspace/presentations/.venv/bin/pip install piper-tts==<pin>
  then download ONE voice model deliberately, record its source/size.
"""
import os, shutil, subprocess, sys
from pathlib import Path

def main():
    if len(sys.argv) != 3:
        print(__doc__); return 2
    src, out = sys.argv[1], Path(sys.argv[2])
    piper = os.environ.get("PIPER_BIN", "piper")
    voice = os.environ.get("PIPER_VOICE", "")
    if shutil.which(piper) is None and not Path(piper).exists():
        print(f"ERROR: piper binary not found ({piper}). "
              "Set PIPER_BIN or install piper-tts (see header).")
        return 1
    if not voice or not Path(voice).exists():
        print(f"ERROR: PIPER_VOICE model not found ({voice or 'unset'}). "
              "This script never downloads voices.")
        return 1
    text = sys.stdin.read() if src == "-" else Path(src).read_text()
    if not text.strip():
        print("ERROR: empty narration text"); return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([piper, "--model", voice, "--output_file", str(out)],
                       input=text, capture_output=True, text=True)
    if r.returncode != 0 or not out.exists() or out.stat().st_size == 0:
        print(f"ERROR: piper failed rc={r.returncode}\n{r.stderr[-500:]}")
        return 1
    print(f"Wrote {out} ({out.stat().st_size/1024:.0f} KB) "
          f"voice={Path(voice).name}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
