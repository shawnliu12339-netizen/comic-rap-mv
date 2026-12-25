#!/usr/bin/env python3
"""Step 0 — scaffold a new comic-rap-mv project that runs out of the box.

Usage: python3 init_project.py <project_dir> [--font /path/to/NotoSansSC-VF.ttf] [--force]
Creates:
  <project>/content.json      demo: 3 lines -> replace with your lyrics / B_BOLD / sfx
  <project>/build_comic.py    demo: 3 panels -> replace panels with your own scenes
  <project>/fonts/NotoSansSC-VF.ttf   (copied from --font / $COMIC_FONT / known local paths / skill asset)
  <project>/audio, preview, frames, verify/
The demo content.json + demo panels are consistent, so tts -> make_audio -> build -> preview -> render -> encode
works immediately; then edit content.json + build_comic.py and re-run.
"""
import argparse
import glob
import os
import shutil

SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap = argparse.ArgumentParser()
ap.add_argument("project")
ap.add_argument("--font", default="")
ap.add_argument("--force", action="store_true", help="overwrite existing content.json / build_comic.py")
a = ap.parse_args()

ROOT = os.path.abspath(a.project)
os.makedirs(ROOT, exist_ok=True)
for d in ("audio", "preview", "frames", "verify", "fonts", "assets"):
    os.makedirs(os.path.join(ROOT, d), exist_ok=True)

for name in ("build_comic.py", "content.json"):
    dst = os.path.join(ROOT, name)
    if os.path.exists(dst) and not a.force:
        print("keep existing", dst)
        continue
    shutil.copyfile(os.path.join(SK, "assets", "template", name), dst)
    print("wrote", dst)

# ---- locate NotoSansSC variable font (not bundled in the skill: 17 MB binary) ----
cands = [a.font, os.environ.get("COMIC_FONT"),
         os.path.join(ROOT, "fonts", "NotoSansSC-VF.ttf"),
         os.path.join(SK, "assets", "fonts", "NotoSansSC-VF.ttf"),
         os.path.expanduser("~/Downloads/NotoSansSC-VF.ttf"),
         os.path.expanduser("~/Downloads/NotoSansSC-vf.ttf")]
cands += sorted(glob.glob(os.path.expanduser("~/Doubao/chats/*/*/booklet/fonts/NotoSansSC*.ttf")), reverse=True)
cands += sorted(glob.glob(os.path.expanduser("~/Doubao/chats/*/*/*/fonts/NotoSansSC*.ttf")), reverse=True)
dst_font = os.path.join(ROOT, "fonts", "NotoSansSC-VF.ttf")
if os.path.exists(dst_font):
    print("font ready:", dst_font)
else:
    src = next((c for c in cands if c and os.path.exists(c)), None)
    if src:
        shutil.copyfile(src, dst_font)
        print("font copied:", src, "->", dst_font)
    else:
        print("!! font missing. Download it once (17 MB, OFL) and re-run with --font:")
        print("   curl -L -o font.ttf https://github.com/notofonts/noto-cjk/raw/main/Sans/Variable/TTF/Subset/NotoSansSC-VF.ttf")
        print("   python3 init_project.py", ROOT, "--font font.ttf")
        print("   (without it the HTML falls back to PingFang/system sans and loses the heavy 900 weight look)")

print(f"""
next (scripts live in {SK}/scripts):
  1) edit content.json (lines / b_bold / sfx) and build_comic.py (panels)
  2) <edge-python> {SK}/scripts/tts.py  {ROOT}
  3) python3 {SK}/scripts/make_audio.py  {ROOT}
  4) python3 {ROOT}/build_comic.py
  5) python3 {SK}/scripts/preview.py     {ROOT}      # look at preview/pXX.png
  6) python3 {SK}/scripts/render.py      {ROOT}
  7) python3 {SK}/scripts/encode.py      {ROOT}
""")