#!/usr/bin/env python3
"""Step 4/4 — encode frames + mix.wav into the final MP4, export cover + 6 verify frames.

Usage: python3 encode.py <project_dir> [--crf 22] [--fps 30] [--cover-t 2.15] [--no-cover] [--no-verify]
Reads:  <project>/frames/f00000.jpg..., <project>/audio/mix.wav, <project>/audio/timeline.json, comic-video.html
Writes: <project>/<title>.mp4, <project>/<title>-封面.jpg, <project>/verify/v_XX.jpg

Colour notes (verified): convert full->tv range and tag bt709; H.264 High yuv420p + AAC 192k/48k stereo + faststart.
CRF vs size on a 79 s 1080x1920 comic video: CRF17 ~56MB, CRF20 ~34MB, CRF22 ~26MB.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _browser import launch, open_page  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("project")
ap.add_argument("--crf", type=int, default=22)
ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--cover-t", type=float, default=2.15)
ap.add_argument("--no-cover", action="store_true")
ap.add_argument("--no-verify", action="store_true")
a = ap.parse_args()

ROOT = os.path.abspath(a.project)
FFMPEG = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or "/Users/liu/.local/bin/ffmpeg"
CONTENT = json.load(open(os.path.join(ROOT, "content.json"), encoding="utf-8"))
TL = json.load(open(os.path.join(ROOT, "audio", "timeline.json"), encoding="utf-8"))
TITLE = CONTENT.get("title") or os.path.basename(ROOT)
FRAMES = os.path.join(ROOT, "frames")
if not os.path.exists(os.path.join(FRAMES, "f00000.jpg")):
    sys.exit("no frames/: run render.py first")
out_mp4 = os.path.join(ROOT, f"{TITLE}.mp4")

cmd = [
    FFMPEG, "-y", "-hide_banner", "-loglevel", "error",
    "-framerate", str(a.fps), "-i", os.path.join(FRAMES, "f%05d.jpg"),
    "-i", os.path.join(ROOT, "audio", "mix.wav"),
    "-vf", "scale=in_range=full:out_range=tv,format=yuv420p",
    "-c:v", "libx264", "-preset", "slow", "-crf", str(a.crf),
    "-color_range", "tv", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
    "-movflags", "+faststart",
    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
    out_mp4,
]
subprocess.run(cmd, check=True)
dur = subprocess.run([FFMPEG, "-hide_banner", "-i", out_mp4], capture_output=True, text=True).stderr
dur = [l for l in dur.splitlines() if "Duration" in l]
print("MP4:", out_mp4, f"{os.path.getsize(out_mp4) / 1e6:.1f} MB", dur[0].strip() if dur else "")

# ---- cover: freeze the first scene after its entrance animations land ----
if not a.no_cover:
    cover = os.path.join(ROOT, f"{TITLE}-封面.jpg")
    with sync_playwright() as p:
        b = launch(p)
        pg = open_page(b, os.path.join(ROOT, "comic-video.html"))
        pg.evaluate(f"renderAt({a.cover_t})")
        pg.wait_for_timeout(60)
        pg.screenshot(path=cover, type="jpeg", quality=95)
        b.close()
    print("COVER:", cover, f"{os.path.getsize(cover) / 1e3:.0f} KB")

# ---- verify: 6 frames pulled from the encoded MP4, evenly spread across scenes ----
if not a.no_verify:
    VD = os.path.join(ROOT, "verify")
    os.makedirs(VD, exist_ok=True)
    sc = TL["scenes"]
    idxs = sorted(set(int(round(k * (len(sc) - 1) / 5)) for k in range(6)))
    for i in idxs:
        t = sc[i]["start"] + min(sc[i]["end"] - sc[i]["start"] - 0.15, 1.15)
        subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", out_mp4,
                        "-frames:v", "1", "-q:v", "2", os.path.join(VD, f"v_{i + 1:02d}.jpg")], check=True)
    print("VERIFY frames:", VD, idxs and [i + 1 for i in idxs])