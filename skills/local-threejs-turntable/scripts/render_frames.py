#!/usr/bin/env python3
"""Render deterministic frames from a three.js turntable scene.

Stages the scene HTML next to this skill's vendor/ in a temp dir and serves
it over 127.0.0.1 HTTP (ES modules are CORS-blocked from file://), then
steps window.setTime(t) for t = i/frames in headless Playwright Chromium
(SwiftShader WebGL) and screenshots each frame.

Run with the presentations venv python (has Playwright):
  ~/workspace/presentations/.venv/bin/python render_frames.py \
      [--html templates/turntable.html] [--frames 48] [--fps 24] \
      [--width 1280] [--height 720] [--out frames] [--mp4 turntable.mp4]
"""
import argparse
import functools
import http.server
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--html", default=os.path.join(SKILL_DIR, "templates", "turntable.html"),
                    help="scene HTML honoring window.setTime(t) / window.ready")
    ap.add_argument("--frames", type=int, default=48)
    ap.add_argument("--fps", type=int, default=24, help="fps for --mp4 assembly")
    ap.add_argument("--width", type=int, default=1280)
    ap.add_argument("--height", type=int, default=720)
    ap.add_argument("--out", default="frames", help="output dir for frame_*.png")
    ap.add_argument("--mp4", default=None, help="also assemble frames to this MP4 via ffmpeg")
    args = ap.parse_args()

    from playwright.sync_api import sync_playwright

    os.makedirs(args.out, exist_ok=True)
    stage = tempfile.mkdtemp(prefix="threejs-turntable-")
    shutil.copyfile(args.html, os.path.join(stage, "index.html"))
    os.symlink(os.path.join(SKILL_DIR, "vendor"), os.path.join(stage, "vendor"))

    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=stage)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()

    msgs = []
    t0 = time.time()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(
                args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--no-sandbox"])
            page = browser.new_page(viewport={"width": args.width, "height": args.height})
            page.on("console", lambda m: msgs.append(f"{m.type}: {m.text}"))
            page.on("pageerror", lambda e: msgs.append(f"pageerror: {e}"))
            page.goto(f"http://127.0.0.1:{port}/index.html?w={args.width}&h={args.height}")
            page.wait_for_function("window.ready===true", timeout=30000)
            if page.evaluate("typeof window.glInfo === 'function'"):
                print("GLINFO", json.dumps(page.evaluate("window.glInfo()")))
            print(f"startup+load: {time.time()-t0:.2f}s")
            times = []
            for i in range(args.frames):
                ts = time.time()
                page.evaluate(f"window.setTime({i / args.frames})")
                page.screenshot(path=os.path.join(args.out, f"frame_{i:03d}.png"))
                times.append(time.time() - ts)
            browser.close()
    finally:
        server.shutdown()
        shutil.rmtree(stage, ignore_errors=True)

    total = sum(times)
    print(f"frames={args.frames} {args.width}x{args.height} total={total:.2f}s "
          f"per-frame avg={total/args.frames*1000:.0f}ms min={min(times)*1000:.0f}ms "
          f"max={max(times)*1000:.0f}ms first={times[0]*1000:.0f}ms")
    print("CONSOLE:", msgs if msgs else "(none)")
    if any(m.startswith("pageerror") for m in msgs):
        sys.exit(1)

    if args.mp4:
        subprocess.run(
            ["ffmpeg", "-y", "-framerate", str(args.fps),
             "-i", os.path.join(args.out, "frame_%03d.png"),
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", args.mp4],
            check=True, capture_output=True, text=True)
        print(f"mp4: {args.mp4} ({os.path.getsize(args.mp4)} bytes, "
              f"{args.frames/args.fps:.2f}s at {args.fps}fps)")


if __name__ == "__main__":
    main()
