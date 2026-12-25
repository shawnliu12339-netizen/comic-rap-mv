#!/usr/bin/env python3
"""Step 4/4 — render comic-video.html frame by frame -> frames/f00000.jpg ...

Usage: python3 render.py <project_dir> [--fps 30] [--quality 93]
Needs: playwright (python) + a Chrome/Chromium binary + <project>/comic-video.html
"""
import argparse
import json
import math
import os
import sys
import time

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _browser import launch, open_page  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("project")
ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--quality", type=int, default=93)
ap.add_argument("--dur", type=float, default=0.0)
a = ap.parse_args()

ROOT = os.path.abspath(a.project)
TL = json.load(open(os.path.join(ROOT, "audio", "timeline.json"), encoding="utf-8"))
DUR = a.dur or (TL["total"] + 0.30)  # HTML keeps the last scene on until total+0.3
FPS = a.fps
N = math.ceil(FPS * DUR)
FR = os.path.join(ROOT, "frames")
os.makedirs(FR, exist_ok=True)
for f in os.listdir(FR):  # drop stale frames from a previous (longer) render
    if f.startswith("f") and f.endswith(".jpg"):
        os.remove(os.path.join(FR, f))

t0 = time.time()
with sync_playwright() as p:
    b = launch(p)
    pg = open_page(b, os.path.join(ROOT, "comic-video.html"))
    for i in range(N):
        t = i / FPS
        pg.evaluate(f"renderAt({t:.4f})")
        pg.screenshot(path=os.path.join(FR, f"f{i:05d}.jpg"), type="jpeg", quality=a.quality)
        if i % 300 == 0:
            print(f"{i}/{N} {time.time() - t0:.1f}s", flush=True)
    b.close()
print("frames done", N, f"{time.time() - t0:.1f}s ->", FR)