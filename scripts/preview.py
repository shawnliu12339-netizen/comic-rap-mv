#!/usr/bin/env python3
"""QA helper — snapshot stills of each scene -> preview/pXX.png

Usage: python3 preview.py <project_dir> [scene numbers...]   e.g. preview.py myproj 1 5 9
Snapshot time = scene.start + min(scene duration - 0.15, 1.15) so entrance animations have landed.
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _browser import launch, open_page  # noqa: E402

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
sel = sys.argv[2:]  # optional scene numbers (1-based)
OUT = os.path.join(ROOT, "preview")
os.makedirs(OUT, exist_ok=True)
TL = json.load(open(os.path.join(ROOT, "audio", "timeline.json"), encoding="utf-8"))

with sync_playwright() as p:
    b = launch(p)
    pg = open_page(b, os.path.join(ROOT, "comic-video.html"))
    for i, sc in enumerate(TL["scenes"]):
        if sel and str(i + 1) not in sel:
            continue
        t = sc["start"] + min(sc["end"] - sc["start"] - 0.15, 1.15)
        pg.evaluate(f"renderAt({t:.3f})")
        pg.wait_for_timeout(40)
        pg.screenshot(path=os.path.join(OUT, f"p{i + 1:02d}.png"), clip={"x": 0, "y": 0, "width": 1080, "height": 1920})
    b.close()
print("preview stills ->", OUT)