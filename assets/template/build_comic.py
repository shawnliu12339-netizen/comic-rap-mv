#!/usr/bin/env python3
"""Build the retro comic-pop lyric-video HTML (template: replace the sample panels with your own)."""
import json, math, os

ROOT = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(os.path.join(ROOT, "audio", "timeline.json"), encoding="utf-8"))
SC = TL["scenes"]
CONTENT = json.load(open(os.path.join(ROOT, "content.json"), encoding="utf-8"))
TITLE = CONTENT.get("title", "comic-video")
FONT_URL = os.environ.get("COMIC_FONT_URL", "fonts/NotoSansSC-VF.ttf")

CREAM = "#F5E7C6"
PAPER = "#FBF1DB"
INK = "#18130F"
RED = "#E3231A"
RED2 = "#B8140D"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


CSS = r"""
@font-face{font-family:"NotoSC";src:url("__FONT_URL__") format("truetype");font-weight:100 900;font-display:block;}
:root{--red:#E3231A;--red2:#B8140D;--cream:#F5E7C6;--paper:#FBF1DB;--ink:#18130F;}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{background:#111;}
body{font-family:"NotoSC","PingFang SC",sans-serif;-webkit-font-smoothing:antialiased;}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:var(--ink);}
.scene{position:absolute;inset:0;width:1080px;height:1920px;overflow:hidden;display:none;background:var(--red);color:var(--cream);}
.scene.on{display:block;}
.scene.bg-cream{background:var(--cream);color:var(--ink);}
.scene.bg-black{background:#1B1612;color:var(--cream);}
.rays{position:absolute;left:-560px;top:-620px;width:2200px;height:2200px;border-radius:50%;z-index:1;
  background:repeating-conic-gradient(from 0deg,rgba(0,0,0,.13) 0deg 5deg,rgba(0,0,0,0) 5deg 10deg);}
.bg-cream .rays{background:repeating-conic-gradient(from 0deg,rgba(227,35,26,.09) 0deg 5deg,rgba(227,35,26,0) 5deg 10deg);}
.bg-black .rays{display:none;}
.scene.bg-black:before{content:"";position:absolute;inset:0;z-index:1;
  background-image:linear-gradient(rgba(227,35,26,.34) 2px,transparent 2px),linear-gradient(90deg,rgba(227,35,26,.34) 2px,transparent 2px);
  background-size:72px 72px;}
.halftone{position:absolute;inset:0;z-index:3;pointer-events:none;
  background-image:radial-gradient(rgba(24,19,15,.30) 2.3px,transparent 2.6px);background-size:11px 11px;
  -webkit-mask-image:radial-gradient(circle at 88% 18%,#000 0%,rgba(0,0,0,.65) 22%,transparent 46%);}
.bg-cream .halftone{background-image:radial-gradient(rgba(227,35,26,.30) 2.3px,transparent 2.6px);}
.bg-black .halftone{background-image:radial-gradient(rgba(245,231,198,.22) 2.2px,transparent 2.5px);}
#grain{position:absolute;inset:0;z-index:95;pointer-events:none;opacity:.26;mix-blend-mode:multiply;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='280' height='280'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='280' height='280' filter='url(%23n)' opacity='0.6'/%3E%3C/svg%3E");}
.tag{position:absolute;left:44px;top:46px;z-index:30;background:var(--paper);color:var(--ink);border:5px solid var(--ink);
  padding:9px 20px 12px;font-size:33px;font-weight:900;letter-spacing:.02em;white-space:nowrap;box-shadow:7px 8px 0 var(--ink);}
.ep{position:absolute;right:44px;top:46px;z-index:30;background:var(--ink);color:var(--cream);font-size:29px;font-weight:900;
  letter-spacing:.08em;padding:10px 18px 12px;border:5px solid var(--ink);white-space:nowrap;box-shadow:6px 7px 0 rgba(0,0,0,.32);}
.bg-black .ep{background:var(--red);border-color:var(--cream);color:var(--cream);box-shadow:6px 7px 0 rgba(0,0,0,.55);}
.disp{position:absolute;left:0;width:1080px;overflow:visible;z-index:25;transform-origin:50% 50%;}
.ribbon{position:absolute;z-index:26;background:var(--ink);color:var(--cream);font-weight:900;text-align:center;
  padding:10px 20px 14px;line-height:1.1;letter-spacing:.02em;white-space:nowrap;box-shadow:9px 10px 0 rgba(0,0,0,.30);}
.ribbon.c{background:var(--paper);color:var(--ink);border:5px solid var(--ink);box-shadow:9px 10px 0 rgba(0,0,0,.30);}
.bg-black .ribbon{background:var(--cream);color:var(--ink);}
.paper{position:absolute;z-index:20;background:var(--paper);color:var(--ink);border:6px solid var(--ink);border-radius:8px;
  box-shadow:13px 15px 0 var(--ink);overflow:hidden;}
.stamp{position:absolute;z-index:28;border:9px solid var(--red);color:var(--red);font-weight:900;letter-spacing:.06em;
  padding:2px 18px 8px;line-height:1.1;white-space:nowrap;border-radius:10px;transform-origin:50% 50%;
  text-shadow:3px 3px 0 rgba(227,35,26,.18);}
.bg-red .stamp,.bg-black .stamp{border-color:var(--cream);color:var(--cream);text-shadow:3px 3px 0 rgba(0,0,0,.25);}
.mwrap{position:absolute;z-index:22;filter:drop-shadow(10px 12px 0 rgba(0,0,0,.30));}
.mwrap svg{display:block;width:100%;height:auto;}
.lyric{position:absolute;left:50px;right:50px;bottom:52px;z-index:40;display:flex;flex-direction:column;align-items:flex-start;gap:14px;}
.l1{display:inline-block;background:var(--ink);color:var(--cream);font-size:64px;font-weight:900;line-height:1.12;letter-spacing:.01em;
  padding:12px 30px 16px;white-space:nowrap;box-shadow:9px 9px 0 rgba(0,0,0,.30);transform-origin:0 100%;}
.l2{display:inline-block;background:var(--paper);color:var(--ink);font-size:66px;font-weight:900;line-height:1.1;letter-spacing:.01em;
  padding:9px 28px 13px;white-space:nowrap;border:5px solid var(--ink);box-shadow:9px 9px 0 var(--ink);transform-origin:0 100%;}
.bg-black .l1{border:5px solid var(--cream);box-shadow:9px 9px 0 var(--red);padding:9px 28px 13px;}
.bg-black .l2{box-shadow:9px 9px 0 var(--red);}
.l2 em{font-style:normal;position:relative;display:inline-block;color:var(--red);}
.l2 em:after{content:"";position:absolute;left:0;right:-4px;bottom:2px;height:9px;border-radius:6px;background:var(--red);transform:rotate(-1.6deg);}
.bg-black .l2 em:after,.bg-red .l2 em:after{background:var(--ink);opacity:.2;}
.t5{font-weight:900;}
.moon{position:absolute;z-index:2;border-radius:50%;background:var(--cream);box-shadow:inset -34px 18px 0 0 #1B1612,0 0 0 10px rgba(245,231,198,.10);}
.stars{position:absolute;inset:0;z-index:2;pointer-events:none;
  background-image:radial-gradient(#F5E7C6 2.6px,transparent 3px),radial-gradient(#F5E7C6 2px,transparent 2.4px),radial-gradient(#E3231A 2.6px,transparent 3px);
  background-size:170px 190px,120px 140px,230px 210px;background-position:20px 40px,70px 90px,140px 10px;opacity:.75;}
.speed{position:absolute;z-index:4;height:9px;border-radius:9px;background:var(--ink);opacity:.85;}
.pillrow{position:absolute;z-index:26;display:flex;gap:16px;}
.pill{display:inline-flex;align-items:center;justify-content:center;height:68px;padding:0 26px;border-radius:999px;border:5px solid var(--ink);
  background:var(--paper);color:var(--ink);font-size:36px;font-weight:900;white-space:nowrap;box-shadow:6px 7px 0 var(--ink);}
.pill.red{background:var(--red);color:var(--cream);border-color:var(--ink);}
.bg-red .pill{border-color:var(--ink);}
.rowline{display:flex;align-items:center;justify-content:space-between;}
.ticket-row{display:flex;align-items:center;justify-content:space-between;}
.bar-label{font-size:42px;font-weight:900;white-space:nowrap;}
.bar-track{height:34px;border-radius:12px;background:rgba(24,19,15,.12);border:4px solid var(--ink);margin-top:14px;overflow:hidden;}
.bar-fill{height:100%;background:var(--red);}
.bar-fill.dark{background:var(--ink);}
"""


# ---------------- SVG helpers ----------------
def star_points(n=28, r1=50, r2=39, cx=50, cy=50):
    pts = []
    for i in range(n):
        ang = 2 * math.pi * i / n - math.pi / 2
        r = r1 if i % 2 == 0 else r2
        pts.append(f"{cx + r * math.cos(ang):.1f},{cy + r * math.sin(ang):.1f}")
    return " ".join(pts)


def disp(text, size, y, fill=CREAM, rot=-1.5, inT=-0.02, stroke=INK):
    def w1(ch):
        if ord(ch) < 128:
            if ch in " .,:": return 0.26
            if ch in "→←·+": return 0.78
            return 0.62
        if ch in "，。！？、：（）": return 0.56
        return 1.0
    tw = sum(w1(c) for c in text)
    if tw * size > 1000:
        size = int(1000 / tw)
    h = int(size * 1.34)
    y0 = int(size * 1.06)
    sw = max(10, int(size * 0.105))
    sdx, sdy = int(size * 0.055), int(size * 0.065)
    if fill.upper() == stroke.upper():
        sh = ''
        main = (f'<text x="540" y="{y0}" text-anchor="middle" font-size="{size}" font-weight="900" '
                f'fill="{fill}" letter-spacing="-0.02em">{text}</text>')
    else:
        sh = (f'<text x="{540 + sdx}" y="{y0 + sdy}" text-anchor="middle" font-size="{size}" font-weight="900" '
              f'fill="{stroke}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" letter-spacing="-0.02em">{text}</text>')
        main = (f'<text x="540" y="{y0}" text-anchor="middle" font-size="{size}" font-weight="900" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke fill" letter-spacing="-0.02em">{text}</text>')
    return (f'<svg class="disp" data-anim="slam" data-in="{round(inT * 0.5, 3)}" data-rot="{rot}" data-dur="0.26" '
            f'style="top:{y}px;" viewBox="0 0 1080 {h}" xmlns="http://www.w3.org/2000/svg">{sh}{main}</svg>')


def mascot(mood="smug", arms="down", w=380):
    C, K, R = CREAM, INK, RED
    f = []
    def eye(cx, cy, rx=24, ry=28, lid=0.0, lidrot=0):
        parts = [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{C}"/>']
        if lid > 0:
            h = ry * 2 * lid
            parts.append(f'<rect x="{cx - rx - 6}" y="{cy - ry - 3}" width="{rx * 2 + 12}" height="{h}" fill="{K}" transform="rotate({lidrot} {cx} {cy})"/>')
        return "".join(parts)
    if mood == "smug":
        f.append(eye(182, 140, lid=0.44, lidrot=-8)); f.append(eye(278, 140, lid=0.44, lidrot=8))
        f.append(f'<path d="M192 194 Q230 224 270 188" fill="none" stroke="{C}" stroke-width="15" stroke-linecap="round"/>')
    elif mood == "shout":
        f.append(eye(182, 136, lid=0.36, lidrot=-19)); f.append(eye(278, 136, lid=0.36, lidrot=19))
        f.append(f'<ellipse cx="230" cy="202" rx="36" ry="42" fill="{C}"/><ellipse cx="230" cy="204" rx="17" ry="22" fill="{K}"/>')
    elif mood == "wow":
        f.append(eye(182, 138, rx=27, ry=31)); f.append(eye(278, 138, rx=27, ry=31))
        f.append(f'<circle cx="184" cy="140" r="7" fill="{K}"/><circle cx="280" cy="140" r="7" fill="{K}"/>')
        f.append(f'<ellipse cx="230" cy="204" rx="23" ry="29" fill="{C}"/><ellipse cx="230" cy="206" rx="10" ry="14" fill="{K}"/>')
    elif mood == "tired":
        f.append(eye(182, 142, rx=24, ry=25, lid=0.62, lidrot=5)); f.append(eye(278, 142, rx=24, ry=25, lid=0.62, lidrot=-5))
        f.append(f'<path d="M206 212 Q230 198 254 212" fill="none" stroke="{C}" stroke-width="13" stroke-linecap="round"/>')
        f.append(f'<path d="M318 148 q16 25 0 37 q-16 -12 0 -37z" fill="#BFE7F2" stroke="{K}" stroke-width="5"/>')
    elif mood == "happy":
        f.append(f'<path d="M156 150 Q182 118 208 150" fill="none" stroke="{C}" stroke-width="15" stroke-linecap="round"/>')
        f.append(f'<path d="M252 150 Q278 118 304 150" fill="none" stroke="{C}" stroke-width="15" stroke-linecap="round"/>')
        f.append(f'<path d="M190 184 Q230 244 270 184 Z" fill="{C}" stroke="{C}" stroke-width="6" stroke-linejoin="round"/>')
    elif mood == "angry":
        f.append(eye(182, 138, lid=0.44, lidrot=-24)); f.append(eye(278, 138, lid=0.44, lidrot=24))
        f.append(f'<path d="M196 216 Q230 190 264 216" fill="none" stroke="{C}" stroke-width="15" stroke-linecap="round"/>')
    elif mood == "think":
        f.append(eye(182, 130, rx=23, ry=27)); f.append(eye(278, 130, rx=23, ry=27))
        f.append(f'<circle cx="190" cy="120" r="7" fill="{K}"/><circle cx="286" cy="120" r="7" fill="{K}"/>')
        f.append(f'<path d="M204 208 Q230 196 258 204" fill="none" stroke="{C}" stroke-width="13" stroke-linecap="round"/>')
    ARMS = {
        "down": [(126, 332, 14, 150), (334, 332, -14, 150)],
        "point": [(122, 332, 14, 150), (342, 324, -136, 168)],
        "bothup": [(112, 326, 122, 176), (348, 326, -122, 176)],
        "cheer": [(104, 330, 136, 180), (356, 330, -136, 180)],
        "shrug": [(112, 332, 100, 165), (348, 332, -100, 165)],
        "hip": [(122, 336, 44, 135), (338, 336, -44, 135)],
    }
    ag = []
    for (sx, sy, ang, ln) in ARMS[arms]:
        finger = ""
        if arms == "point" and ang < 0:
            finger = f'<rect x="-10" y="{ln + 10}" width="20" height="52" rx="10" fill="{C}" stroke="{K}" stroke-width="9"/>'
        ag.append(f'<g transform="translate({sx},{sy}) rotate({ang})">'
                  f'<rect x="-28" y="-8" width="56" height="{ln}" rx="28" fill="{C}" stroke="{K}" stroke-width="11"/>'
                  f'<circle cx="0" cy="{ln + 4}" r="33" fill="{C}" stroke="{K}" stroke-width="11"/>{finger}</g>')
    arms_svg = "".join(ag)
    return f'''<svg viewBox="0 0 460 630" style="overflow:visible" xmlns="http://www.w3.org/2000/svg">
<rect x="152" y="470" width="58" height="112" rx="26" fill="{K}"/>
<rect x="250" y="470" width="58" height="112" rx="26" fill="{K}"/>
<path d="M136 566 h84 v22 a14 14 0 0 1 -14 14 h-56 a14 14 0 0 1 -14 -14 z" fill="{C}" stroke="{K}" stroke-width="11"/>
<path d="M240 566 h84 v22 a14 14 0 0 1 -14 14 h-56 a14 14 0 0 1 -14 -14 z" fill="{C}" stroke="{K}" stroke-width="11"/>
<path d="M132 304 L328 304 L356 506 L104 506 Z" fill="{C}" stroke="{K}" stroke-width="12" stroke-linejoin="round"/>
<path d="M204 304 L230 346 L256 304 Z" fill="{C}" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>
<path d="M214 316 L246 316 L254 414 L230 452 L206 414 Z" fill="{R}" stroke="{K}" stroke-width="9" stroke-linejoin="round"/>
<circle cx="230" cy="358" r="9" fill="{K}"/><circle cx="230" cy="392" r="9" fill="{K}"/>
<rect x="200" y="264" width="60" height="50" fill="{C}" stroke="{K}" stroke-width="11"/>
<rect x="78" y="26" width="304" height="274" rx="40" fill="{C}" stroke="{K}" stroke-width="13"/>
<rect x="110" y="58" width="240" height="196" rx="26" fill="{K}"/>
<path d="M90 92 h14 M90 114 h14 M90 136 h14 M90 158 h14" stroke="{K}" stroke-width="7" stroke-linecap="round"/>
<circle cx="352" cy="268" r="11" fill="{R}" stroke="{K}" stroke-width="5"/>
<rect x="336" y="190" width="16" height="44" rx="8" fill="{K}"/>
{''.join(f)}
{arms_svg}
</svg>'''


def mwrap(mood, arms, left, top, w=380, inT=0.08, phase=0.0, flip=False):
    m = mascot(mood, arms, w)
    if flip:
        m = m.replace('<svg ', '<svg style="transform:scaleX(-1)" ', 1)
    return (f'<div class="mwrap" data-anim="rise" data-in="{ts(inT)}" data-rot="0" data-dur="0.3" '
            f'style="left:{left}px;top:{top}px;width:{w}px;"><div data-bob="{phase}">{m}</div></div>')


def paper(x, y, w, h, inner, rot=0, inT=0.10, anim="pop", style="", cls=""):
    return (f'<div class="paper {cls}" data-anim="{anim}" data-in="{ts(inT)}" data-rot="{rot}" data-dur="0.28" '
            f'style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>')


def ribbon(text, x, y, w, rot=-1.5, inT=0.16, size=56, cls="", anim="slideL"):
    return (f'<div class="ribbon {cls}" data-anim="{anim}" data-in="{ts(inT)}" data-rot="{rot}" data-dur="0.28" '
            f'style="left:{x}px;top:{y}px;width:{w}px;font-size:{size}px;">{text}</div>')


def stamp(text, x, y, rot=-8, size=76, inT=0.34):
    return (f'<div class="stamp" data-anim="slam" data-in="{ts(inT)}" data-rot="{rot}" data-dur="0.26" '
            f'style="left:{x}px;top:{y}px;font-size:{size}px;">{text}</div>')


def burst(text, x, y, w=280, rot=-8, inT=0.32, fill=CREAM, color=INK):
    fs = 25 if len(text) <= 2 else 20 if len(text) == 3 else 16
    return (f'<svg class="burst" data-anim="slam" data-in="{ts(inT)}" data-rot="{rot}" data-dur="0.26" '
            f'style="position:absolute;left:{x}px;top:{y}px;width:{w}px;z-index:29;overflow:visible;" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">'
            f'<polygon points="{star_points()}" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
            f'<text x="50" y="{50 + fs * 0.36}" text-anchor="middle" font-family="NotoSC" font-weight="900" font-size="{fs}" fill="{color}">{text}</text></svg>')


def block(x, y, w, h, inner, rot=0, inT=0.1, anim="pop", style="", cls=""):
    return (f'<div class="{cls}" data-anim="{anim}" data-in="{inT}" data-rot="{rot}" '
            f'style="position:absolute;z-index:22;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{style}">{inner}</div>')


def plane_svg(w=220, style="", fill=CREAM, rot=0):
    return (f'<svg viewBox="0 0 200 200" style="width:{w}px;{style};transform:rotate({rot}deg);overflow:visible;" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="M12 108 L190 24 Q198 20 194 30 L148 138 L116 118 L94 172 Q90 176 88 168 L74 126 Q40 122 12 108 Z" '
            f'fill="{fill}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M74 126 L192 30" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/></svg>')


def train_svg(w=920, style=""):
    return f'''<svg viewBox="0 0 920 400" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">
<rect x="20" y="330" width="880" height="14" rx="7" fill="{CREAM}"/>
<g stroke="{CREAM}" stroke-width="10"><path d="M70 344 v34 M210 344 v34 M350 344 v34 M490 344 v34 M630 344 v34 M770 344 v34 M890 344 v34"/></g>
<g transform="translate(40,20)">
<path d="M10 250 Q30 120 190 92 L660 92 Q820 92 850 250 Z" fill="{CREAM}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>
<path d="M10 250 Q30 120 190 92 L260 92 Q150 140 130 250 Z" fill="{RED}" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>
<rect x="160" y="140" width="110" height="70" rx="16" fill="{INK}"/>
<rect x="300" y="140" width="110" height="70" rx="16" fill="{INK}"/>
<rect x="440" y="140" width="110" height="70" rx="16" fill="{INK}"/>
<rect x="580" y="140" width="110" height="70" rx="16" fill="{INK}"/>
<rect x="80" y="232" width="740" height="18" fill="{RED}"/>
<circle cx="230" cy="292" r="42" fill="{INK}" stroke="{CREAM}" stroke-width="10"/><circle cx="230" cy="292" r="12" fill="{CREAM}"/>
<circle cx="580" cy="292" r="42" fill="{INK}" stroke="{CREAM}" stroke-width="10"/><circle cx="580" cy="292" r="12" fill="{CREAM}"/>
</g></svg>'''


def taxi_svg(w=860, style=""):
    return f'''<svg viewBox="0 0 460 250" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">
<rect x="176" y="22" width="112" height="38" rx="10" fill="{RED}" stroke="{INK}" stroke-width="10"/>
<text x="232" y="51" text-anchor="middle" font-family="NotoSC" font-weight="900" font-size="27" fill="{CREAM}">TAXI</text>
<path d="M52 156 L88 96 Q98 78 122 78 L300 78 Q322 78 336 96 L374 156 Z" fill="{CREAM}" stroke="{INK}" stroke-width="12" stroke-linejoin="round"/>
<path d="M106 150 L128 104 L210 104 L210 150 Z" fill="{INK}"/>
<path d="M232 104 L292 104 Q310 104 320 118 L342 150 L232 150 Z" fill="{INK}"/>
<rect x="24" y="148" width="412" height="62" rx="26" fill="{CREAM}" stroke="{INK}" stroke-width="12"/>
<rect x="26" y="166" width="70" height="16" fill="{RED}"/>
<circle cx="122" cy="208" r="36" fill="{INK}" stroke="{CREAM}" stroke-width="9"/><circle cx="122" cy="208" r="13" fill="{CREAM}"/>
<circle cx="338" cy="208" r="36" fill="{INK}" stroke="{CREAM}" stroke-width="9"/><circle cx="338" cy="208" r="13" fill="{CREAM}"/>
</svg>'''


def bookmark_svg(w=320, style=""):
    return (f'<svg viewBox="0 0 200 240" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="M24 16 H176 V224 L100 178 L24 224 Z" fill="{RED}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
            f'<path d="M24 16 H176 V64 H24 Z" fill="{CREAM}" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>'
            f'<path d="M58 110 h84 M58 140 h60" stroke="{CREAM}" stroke-width="12" stroke-linecap="round"/></svg>')


def sun_svg(w=260, style="", fill=CREAM):
    rays = "".join(
        f'<path d="M100 10 L100 30" transform="rotate({i * 30} 100 100)"/>' for i in range(12)
    )
    return f'''<svg viewBox="0 0 200 200" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">
<g stroke="{INK}" stroke-width="11" stroke-linecap="round">{rays}</g>
<circle cx="100" cy="100" r="58" fill="{fill}" stroke="{INK}" stroke-width="11"/>
</svg>'''


def suitcase_svg(w=180, style=""):
    return f'''<svg viewBox="0 0 160 200" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">
<path d="M56 58 V40 Q56 20 76 20 h8 q20 0 20 20 v18" fill="none" stroke="{INK}" stroke-width="15"/>
<rect x="14" y="54" width="132" height="126" rx="20" fill="{RED}" stroke="{INK}" stroke-width="12"/>
<rect x="40" y="86" width="18" height="64" rx="7" fill="{CREAM}" stroke="{INK}" stroke-width="8"/>
<rect x="102" y="86" width="18" height="64" rx="7" fill="{CREAM}" stroke="{INK}" stroke-width="8"/>
<circle cx="80" cy="128" r="22" fill="{CREAM}" stroke="{INK}" stroke-width="8"/>
<path d="M14 86 h132 M14 152 h132" stroke="{INK}" stroke-width="9"/>
</svg>'''


def calendar_svg(w=430, style=""):
    return f'''<svg viewBox="0 0 400 440" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">
<rect x="14" y="48" width="372" height="372" rx="18" fill="{PAPER}" stroke="{INK}" stroke-width="13"/>
<path d="M14 66 q0 -18 18 -18 h336 q18 0 18 18 v84 h-372 z" fill="{RED}" stroke="{INK}" stroke-width="13"/>
<text x="200" y="116" text-anchor="middle" font-family="NotoSC" font-weight="900" font-size="54" fill="{CREAM}">12 月</text>
<text x="200" y="342" text-anchor="middle" font-family="NotoSC" font-weight="900" font-size="230" fill="{INK}">31</text>
<g stroke="{INK}" stroke-width="14" stroke-linecap="round"><path d="M110 26 v52 M290 26 v52"/></g>
<circle cx="110" cy="26" r="17" fill="{CREAM}" stroke="{INK}" stroke-width="10"/>
<circle cx="290" cy="26" r="17" fill="{CREAM}" stroke="{INK}" stroke-width="10"/>
</svg>'''


def phone_svg(w=220, style=""):
    return f'''<svg viewBox="0 0 220 420" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">
<rect x="16" y="16" width="188" height="388" rx="34" fill="{CREAM}" stroke="{INK}" stroke-width="13"/>
<rect x="34" y="62" width="152" height="270" rx="14" fill="{INK}"/>
<rect x="54" y="92" width="112" height="60" rx="10" fill="{RED}"/>
<text x="110" y="133" text-anchor="middle" font-family="NotoSC" font-weight="900" font-size="34" fill="{CREAM}">已订</text>
<path d="M60 186 h100 M60 222 h76 M60 258 h90" stroke="{CREAM}" stroke-width="12" stroke-linecap="round"/>
<rect x="68" y="280" width="68" height="26" rx="13" fill="{RED}"/>
<circle cx="110" cy="370" r="14" fill="{INK}"/>
</svg>'''


def bridge_scene_svg(w=1020, style=""):
    waves = "".join(
        f'<path d="M{-40 + i * 130} {330 + (i % 2) * 16} q 40 -26 80 0 q 40 26 80 0" fill="none" stroke="{CREAM}" stroke-width="9" stroke-linecap="round"/>'
        for i in range(9)
    ) + "".join(
        f'<path d="M{-10 + i * 150} {382 + (i % 2) * 12} q 36 -22 72 0 q 36 22 72 0" fill="none" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
        for i in range(8)
    )
    piers = "".join(
        f'<path d="M{x} {246 - int(30 * math.sin((x + 30) / 960 * math.pi))} v104" stroke="{CREAM}" stroke-width="11"/>'
        for x in (120, 270, 420, 570, 720, 870)
    )
    return f'''<svg viewBox="0 0 960 420" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">
<circle cx="790" cy="84" r="62" fill="{CREAM}" stroke="{INK}" stroke-width="9"/>
<g fill="{CREAM}" opacity=".9"><circle cx="120" cy="70" r="4"/><circle cx="210" cy="130" r="3"/><circle cx="330" cy="56" r="4"/><circle cx="470" cy="110" r="3"/><circle cx="600" cy="48" r="4"/><circle cx="900" cy="150" r="3"/></g>
<path d="M0 300 Q240 210 480 232 T960 268 L960 420 L0 420 Z" fill="#2B211A" stroke="{CREAM}" stroke-width="9"/>
<path d="M0 278 Q240 196 480 216 T960 252" fill="none" stroke="{CREAM}" stroke-width="18" stroke-linecap="round"/>
{piers}
<g transform="translate(470,196) rotate(4)">
<rect x="-44" y="-34" width="88" height="34" rx="10" fill="{RED}" stroke="{INK}" stroke-width="8"/>
<rect x="-26" y="-56" width="52" height="24" rx="8" fill="{CREAM}" stroke="{INK}" stroke-width="7"/>
<circle cx="-22" cy="2" r="13" fill="{INK}" stroke="{CREAM}" stroke-width="5"/><circle cx="24" cy="2" r="13" fill="{INK}" stroke="{CREAM}" stroke-width="5"/>
</g>
{waves}
</svg>'''


def island_scene_svg(w=1000, style=""):
    waves = "".join(
        f'<path d="M{-40 + i * 128} {420 + (i % 2) * 18} q 40 -26 80 0 q 40 26 80 0" fill="none" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>'
        for i in range(9)
    ) + "".join(
        f'<path d="M{-10 + i * 148} {486 + (i % 2) * 14} q 36 -24 72 0 q 36 24 72 0" fill="none" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>'
        for i in range(8)
    )
    return f'''<svg viewBox="0 0 960 540" style="width:{w}px;{style};overflow:visible;" xmlns="http://www.w3.org/2000/svg">
<circle cx="690" cy="180" r="120" fill="{CREAM}" stroke="{INK}" stroke-width="10"/>
<g stroke="{CREAM}" stroke-width="10" stroke-linecap="round"><path d="M690 22 v34 M690 304 v34 M532 180 h-34 M882 180 h34 M578 68 l-24 -24 M802 292 l24 24 M802 68 l24 -24 M578 292 l-24 24"/></g>
<path d="M0 400 Q180 330 360 360 T760 360 L960 380 L960 540 L0 540 Z" fill="#2B211A" stroke="{CREAM}" stroke-width="10"/>
<path d="M540 360 Q640 250 760 300 Q820 320 900 366 Z" fill="{INK}" stroke="{CREAM}" stroke-width="10"/>
<g transform="translate(770,214)">
<path d="M-26 148 L-14 22 H14 L26 148 Z" fill="{CREAM}" stroke="{INK}" stroke-width="9"/>
<path d="M-19 84 H19 M-24 122 H24" stroke="{RED}" stroke-width="16"/>
<rect x="-26" y="0" width="52" height="28" rx="6" fill="{RED}" stroke="{INK}" stroke-width="8"/>
<path d="M-30 0 L0 -28 L30 0 Z" fill="{INK}"/>
</g>
<path d="M0 380 Q150 330 300 348 T600 352 T960 384" fill="none" stroke="{CREAM}" stroke-width="16"/>
<g><path d="M110 380 v42 M240 356 v52 M370 352 v50 M500 354 v48" stroke="{CREAM}" stroke-width="9"/></g>
<g transform="translate(120,268) rotate(-10)"><path d="M0 0 L92 -42 L64 34 L46 20 L34 54 L26 22 L8 12 Z" fill="{CREAM}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path d="M26 22 L94 -40" stroke="{INK}" stroke-width="5" fill="none"/></g>
{waves}
</svg>'''


def ts(v):
    return round(float(v) * 0.45, 3)


def lyric_html(sc, b_html=None):
    a = esc(sc["a"])
    b = b_html if b_html is not None else esc(sc["b"])
    return (f'<div class="lyric">'
            f'<div class="l1" data-anim="slideL" data-in="0.0" data-rot="-1.4" data-dur="0.24">{a}</div>'
            f'<div class="l2" data-anim="pop" data-in="0.10" data-rot="0.8" data-dur="0.26">{b}</div></div>')


# ---------------- scenes ----------------
# 每一句歌词 = 一幕，顺序与 content.json 的 lines 一一对应。
# 每幕选一种底色：red / black / cream（相邻两幕不要同色），
# 结构建议：disp 大标题（唯一视觉锚点）+ 1~2 个主体（paper 卡 / 图标 SVG / mascot）+ 可选 ribbon / stamp / burst。
# 完整 24 幕样例（panels 片段，直接替换本段即可）：skill 的 assets/example-nanao/panels.py
panels = []

# 示例 1（红底）：大标题 + 缎带 + 机器人 + 爆炸贴
panels.append(("red", "示例 · 开场", (
    disp("三步上手！", 200, 150, CREAM, -2) +
    ribbon("跑通 → 修改 → 出片", 90, 430, 900, rot=-2, inT=0.18, size=54) +
    mwrap("smug", "point", 56, 560, w=430, phase=0.4) +
    burst("开跑!", 720, 900, w=250, rot=9, inT=0.34) +
    f'<div data-anim="rise" data-in="{ts(0.26)}" data-rot="0" style="position:absolute;left:630px;top:600px;z-index:23;width:270px;" data-bob="1.4">{plane_svg(270, fill=RED, rot=-14)}</div>'
)))

# 示例 2（黑底）：大标题 + 纸卡清单 + 印章 + 机器人
panels.append(("black", "示例 · 改写", (
    disp("一句一幕！", 190, 150, CREAM, -1.5) +
    mwrap("think", "hip", 70, 720, w=360, phase=0.0) +
    paper(470, 540, 540, 560, (
        f'<div style="background:{RED};color:{CREAM};font-size:44px;font-weight:900;text-align:center;padding:14px 0 18px;border-bottom:6px solid {INK};">改两处</div>'
        f'<div style="padding:34px 34px;display:flex;flex-direction:column;gap:26px;">'
        f'<div style="font-size:36px;font-weight:900;">① content.json 写歌词</div>'
        f'<div style="font-size:36px;font-weight:900;">② build_comic.py 换分幕</div>'
        f'<div style="font-size:36px;font-weight:900;color:{RED};">③ 其余脚本不用动</div></div>'
    ), rot=3.2, inT=0.12) +
    stamp("别贪多", 210, 1180, rot=-8, size=72, inT=0.34)
)))

# 示例 3（米白底）：大标题 + 纸卡 + 机器人庆祝
panels.append(("cream", "示例 · 出片", (
    disp("交付！", 230, 140, RED, -1.5) +
    paper(90, 520, 900, 400, (
        f'<div style="padding:30px 40px;font-size:44px;font-weight:900;line-height:1.5;">预览每幕没问题 → 渲染 → 编码<br>'
        f'<span style="color:{RED};">成片 + 封面一次出齐</span></div>'
    ), rot=-2, inT=0.12) +
    mwrap("happy", "cheer", 60, 980, w=380, phase=0.2) +
    burst("冲!", 720, 1080, w=250, rot=9, inT=0.34)
)))


def build_scene(i, bg, tag, body):
    sc = SC[i]
    end = TL["total"] + 0.3 if i == len(SC) - 1 else sc["end"]
    return (f'<section class="scene bg-{bg}" data-start="{sc["start"]}" data-end="{end}">'
            f'<div class="rays"></div><div class="halftone"></div>'
            f'<div class="tag" data-anim="slap" data-in="-0.04" data-rot="-2.2" data-dur="0.28" style="z-index:30">{tag}</div>'
            f'<div class="ep" data-anim="slap" data-in="-0.04" data-rot="2" data-dur="0.28" style="z-index:30">{i + 1:02d}/{len(SC):02d}</div>'
            f'{body}{lyric_html(sc)}</section>')


assert len(panels) == len(SC), f"panels={len(panels)} 但 timeline scenes={len(SC)}：每句歌词必须对应一幕"
B_BOLD = {int(k): v for k, v in CONTENT.get("b_bold", {}).items()}

INTRO_TITLE = CONTENT.get("cover_title", TITLE[:5])
INTRO_SUB = CONTENT.get("cover_sub", "收藏这条 · 照着走")
INTRO_FOOT = CONTENT.get("cover_foot", f"{TITLE} · 收藏这条！")

intro = f'''<section class="scene bg-red intro" data-intro="1">
<div class="rays"></div><div class="halftone"></div>
<div class="tag" data-anim="slap" data-in="0.0" data-rot="-2.2" data-dur="0.25">{esc(TITLE)}</div>
<div class="ep" data-anim="slap" data-in="0.0" data-rot="2" data-dur="0.25">GO!</div>
{disp(INTRO_TITLE, 190, 150, CREAM, -2, inT=0.0)}
{ribbon(INTRO_SUB, 110, 430, 860, rot=-2, inT=0.04, size=58)}
<div style="position:absolute;left:610px;top:540px;width:350px;height:350px;border-radius:50%;background:{CREAM};border:10px solid {INK};z-index:6;"></div>
<div class="mwrap" data-anim="rise" data-in="0.0" data-rot="0" style="left:50px;top:560px;width:430px;"><div data-bob="0.4">{mascot("smug", "point", 430)}</div></div>
<div data-anim="rise" data-in="0.02" data-rot="0" style="position:absolute;left:650px;top:620px;z-index:23;width:250px;" data-bob="1.4">{plane_svg(250, fill=RED, rot=-14)}</div>
<div class="mwrap" data-anim="rise" data-in="0.02" data-rot="0" style="left:350px;top:1120px;width:230px;"><div data-bob="2.2">{suitcase_svg(230)}</div></div>
{burst("出发!", 748, 1020, w=250, rot=9, inT=0.06)}
<div class="l2" data-anim="pop" data-in="0.04" data-rot="0.8" data-dur="0.25" style="position:absolute;left:60px;bottom:70px;z-index:40;font-size:66px;">{INTRO_FOOT}</div>
</section>'''

sections = [intro]
for i, (bg, tag, body) in enumerate(panels):
    s = build_scene(i, bg, tag, body)
    if (i + 1) in B_BOLD:
        sc = SC[i]
        head, _, _ = s.rpartition('<div class="lyric">')
        s = head + '<div class="lyric">' + \
            f'<div class="l1" data-anim="slideL" data-in="0.0" data-rot="-1.4" data-dur="0.24">{esc(sc["a"])}</div>' + \
            f'<div class="l2" data-anim="pop" data-in="0.10" data-rot="0.8" data-dur="0.26">{B_BOLD[i + 1]}</div></div></section>'
    sections.append(s)

JS = r"""
const SCENES=__SCENES__;
const intro=document.querySelector('.scene.intro');
const scenes=Array.from(document.querySelectorAll('.scene:not(.intro)'));
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const easeOut=x=>1-Math.pow(1-clamp(x),3);
const easeBack=x=>{const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);};
function apply(el,lt){
  const inT=parseFloat(el.dataset.in||0)*0.5, dur=parseFloat(el.dataset.dur||0.3)*0.9;
  const anim=el.dataset.anim||'pop', rot=parseFloat(el.dataset.rot||0);
  const p=clamp((lt-inT)/dur);
  let op=1, tf=`rotate(${rot}deg)`;
  if(lt<inT){op=0;}
  else if(anim==='pop'){op=clamp(p*3);tf=`rotate(${rot}deg) scale(${0.5+0.5*easeBack(p)})`;}
  else if(anim==='slam'){op=clamp(p*4);tf=`rotate(${rot}deg) scale(${1.22-0.22*easeOut(p)})`;}
  else if(anim==='slap'){op=clamp(p*4);tf=`rotate(${rot}deg) scale(${1.3-0.3*easeOut(p)})`;}
  else if(anim==='rise'){op=easeOut(p);tf=`rotate(${rot}deg) translateY(${(1-easeOut(p))*56}px)`;}
  else if(anim==='slideL'){op=easeOut(p);tf=`rotate(${rot}deg) translateX(${(1-easeOut(p))*-170}px)`;}
  else if(anim==='slideR'){op=easeOut(p);tf=`rotate(${rot}deg) translateX(${(1-easeOut(p))*170}px)`;}
  el.style.opacity=op; el.style.transform=tf;
}
function animate(sc, lt){
  sc.querySelectorAll('[data-anim]').forEach(el=>apply(el,lt));
  sc.querySelectorAll('[data-bob]').forEach(el=>{
    const ph=parseFloat(el.dataset.bob)||0;
    el.style.transform=`translateY(${Math.sin(lt*2.6+ph)*7}px) rotate(${Math.sin(lt*1.9+ph)*1.8}deg)`;
  });
  const rays=sc.querySelector('.rays'); if(rays) rays.style.transform=`rotate(${lt*2.2}deg)`;
  sc.querySelectorAll('[data-pulse]').forEach(el=>{
    const s=1+0.05*Math.sin(lt*Math.PI*2/0.625);
    el.style.transform=`scale(${s}) rotate(${el.dataset.rot||0}deg)`;
  });
}
function renderAt(t){
  if(t < SCENES[0][0]){
    scenes.forEach(sc=>sc.classList.remove('on'));
    intro.classList.add('on');
    animate(intro, t);
    return;
  }
  intro.classList.remove('on');
  let cur=-1;
  for(let i=0;i<scenes.length;i++){
    const sc=scenes[i], a=parseFloat(sc.dataset.start), b=parseFloat(sc.dataset.end);
    if(t>=a && t<b){ if(!sc.classList.contains('on')) sc.classList.add('on'); cur=i; } else sc.classList.remove('on');
  }
  if(cur<0) return;
  const sc=scenes[cur], lt=t-parseFloat(sc.dataset.start);
  animate(sc, lt);
}
window.renderAt=renderAt;
renderAt(0.8);
"""

html = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><title>{esc(TITLE)}</title>
<style>{CSS.replace("__FONT_URL__", FONT_URL)}</style></head><body>
<div id="stage">
{''.join(sections)}
<div id="grain"></div>
</div>
<script>{JS.replace("__SCENES__", json.dumps([[s["start"], s["end"]] for s in SC]))}</script>
</body></html>'''

out = os.path.join(ROOT, "comic-video.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print("wrote", out, len(sections), "scenes")