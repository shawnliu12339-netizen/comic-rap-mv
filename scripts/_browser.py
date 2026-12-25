#!/usr/bin/env python3
"""Shared Playwright/Chrome launcher for the comic-rap-mv scripts (1080x1920 frame renderer)."""
import os
import shutil


def find_chrome():
    cands = [
        os.environ.get("CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    ]
    for c in cands:
        if c and os.path.exists(c):
            return c
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge"):
        c = shutil.which(name)
        if c:
            return c
    return None


ARGS = ["--font-render-hinting=none", "--force-color-profile=srgb", "--hide-scrollbars"]


def launch(p):
    exe = find_chrome()
    if exe:
        return p.chromium.launch(executable_path=exe, headless=True, args=ARGS)
    return p.chromium.launch(headless=True, args=ARGS)


def open_page(browser, html_path):
    pg = browser.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    pg.goto("file://" + os.path.abspath(html_path))
    pg.evaluate("document.fonts.ready")
    pg.wait_for_timeout(600)
    return pg