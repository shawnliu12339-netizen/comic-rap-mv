#!/usr/bin/env python3
"""Step 2/4 — 96 BPM grid timeline + original funk-comic BGM + SFX + voice mix.

Usage:  python3 make_audio.py <project_dir>
Reads:  <project>/audio/lines.json  (from tts.py)  +  <project>/content.json (sfx hints)
Writes: <project>/audio/voice.wav, audio/mix.wav, audio/timeline.json

Timeline model (proven on a 24-line / 79 s video):
  first scene starts at 0.75 s, each line enters 0.12 s after its scene start,
  the next scene starts on the next eighth-note of the 96 BPM grid (0.3125 s),
  at least 0.30 s after speech ends and never shorter than 2.5 s;
  the last scene gets +2.2 s tail (HTML extends it to total+0.3 to cover the fade).

content.json "sfx" (all 1-based scene numbers, or "last"):
  {"dings": [7, 10], "thuds": [4, 24], "crash_scenes": ["last"]}
  dings -> bright ding on money/time/price scenes; thuds -> stamp/sticker slam;
  crash_scenes -> cymbal + big ding on the final call-to-action (default ["last"]).
"""
import json
import math
import os
import sys
import wave

import numpy as np

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
AUDIO = os.path.join(ROOT, "audio")
CONTENT = json.load(open(os.path.join(ROOT, "content.json"), encoding="utf-8"))
SR = 48000
BPM = 96.0
BEAT = 60.0 / BPM
UNIT = BEAT / 2.0  # eighth-note grid for scene cuts

with open(os.path.join(AUDIO, "lines.json"), encoding="utf-8") as f:
    LINES = json.load(f)


def read_wav(path):
    with wave.open(path, "rb") as w:
        n = w.getnframes()
        return np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0


# ---------------- timeline ----------------
scenes = []
t = 0.75
for i, l in enumerate(LINES):
    ls = t + 0.12
    end = ls + l["dur"]
    if i < len(LINES) - 1:
        nxt = math.ceil((end + 0.30 - 1e-6) / UNIT) * UNIT
        nxt = max(nxt, t + 2.5)
        nxt = math.ceil(nxt / UNIT - 1e-6) * UNIT
    else:
        nxt = end + 2.2
    scenes.append({
        "id": l["id"], "start": round(t, 4), "line_start": round(ls, 4),
        "line_end": round(end, 4), "end": round(nxt, 4),
        "a": l["a"], "b": l["b"], "words": [
            {"t0": round(ls + w["t0"], 3), "t1": round(ls + w["t1"], 3), "w": w["w"]} for w in l["words"]
        ],
    })
    t = nxt
TOTAL = round(scenes[-1]["end"], 3)

# ---------------- voice track ----------------
N = int(round((TOTAL + 0.1) * SR))
voice = np.zeros(N, dtype=np.float32)
for sc, l in zip(scenes, LINES):
    seg = read_wav(os.path.join(AUDIO, f"{l['id']}_t.wav"))
    s = int(round(sc["line_start"] * SR))
    e = min(N, s + len(seg))
    voice[s:e] += seg[: e - s]
with wave.open(os.path.join(AUDIO, "voice.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(voice, -1, 1) * 32767).astype(np.int16).tobytes())

# ---------------- instruments ----------------
rng = np.random.default_rng(7)


def add(buf, sig, t0, pan=0.0, gain=1.0):
    s = int(round(t0 * SR))
    if s >= buf.shape[0]:
        return
    e = min(buf.shape[0], s + len(sig))
    seg = sig[: e - s] * gain
    l = math.sqrt((1 - pan) / 2)
    r = math.sqrt((1 + pan) / 2)
    buf[s:e, 0] += seg * l
    buf[s:e, 1] += seg * r


def kick(dur=0.22, f0=155, f1=46):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-tt / 0.035)
    ph = 2 * np.pi * np.cumsum(f) / SR
    body = np.sin(ph) * np.exp(-tt / 0.075)
    click = rng.normal(0, 1, n) * np.exp(-tt / 0.004) * 0.25
    return np.tanh((body + click) * 1.5) * 0.9


def snare(dur=0.17):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    noise = rng.normal(0, 1, n)
    noise = np.convolve(noise, [0.25, 0.5, 0.25], mode="same")
    tone = np.sin(2 * np.pi * 185 * tt) * np.exp(-tt / 0.045)
    return (noise * np.exp(-tt / 0.055) * 0.55 + tone * 0.45) * 0.8


def clap(dur=0.2):
    n = int(dur * SR)
    out = np.zeros(n)
    for d in (0.0, 0.012, 0.026):
        k = int(d * SR)
        m = n - k
        tt = np.arange(m) / SR
        out[k:] += rng.normal(0, 1, m) * np.exp(-tt / 0.035) * (0.9 if d == 0.026 else 0.5)
    return out * 0.42


def hat(dur=0.045, open_=False):
    n = int((0.16 if open_ else dur) * SR)
    x = rng.normal(0, 1, n)
    x = np.diff(x, prepend=0)
    x = np.diff(x, prepend=0)
    tt = np.arange(n) / SR
    return x * np.exp(-tt / (0.06 if open_ else 0.014)) * 0.5


def shaker(dur=0.07):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    x = rng.normal(0, 1, n)
    x = np.diff(x, prepend=0)
    a = np.minimum(tt / 0.02, 1.0) * np.exp(-tt / 0.025)
    return x * a * 0.35


def bass(freq, dur=0.28):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    y = np.sin(2 * np.pi * freq * tt) + 0.45 * np.sin(2 * np.pi * 2 * freq * tt + 0.3) + 0.18 * np.sin(2 * np.pi * 3 * freq * tt)
    y *= np.minimum(tt / 0.008, 1.0) * np.exp(-tt / 0.16)
    return y * 0.55


def organ(freqs, dur=0.16, gain=1.0):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    y = np.zeros(n)
    for f in freqs:
        for h, a in ((1, 1.0), (2, 0.5), (3, 0.3), (4, 0.16)):
            y += a * np.sin(2 * np.pi * f * h * tt)
    y *= np.minimum(tt / 0.006, 1.0) * np.exp(-tt / 0.075)
    return y * 0.085 * gain


def lead(freq, dur=0.3):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * tt)
    ph = 2 * np.pi * np.cumsum(freq * vib) / SR
    y = np.sin(ph) + 0.5 * np.sin(3 * ph) * np.exp(-tt / 0.05) + 0.22 * np.sin(5 * ph) * np.exp(-tt / 0.03)
    y *= np.minimum(tt / 0.006, 1.0) * np.exp(-tt / 0.14)
    return y * 0.17


def ding(freq=1320, dur=0.8):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    y = (np.sin(2 * np.pi * freq * tt) + 0.5 * np.sin(2 * np.pi * freq * 2.01 * tt)) * np.exp(-tt / 0.22)
    return y * 0.33


def thud(dur=0.32):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = 52 + 60 * np.exp(-tt / 0.02)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.09)
    nz = rng.normal(0, 1, n) * np.exp(-tt / 0.012) * 0.3
    return (y + nz) * 0.8


def crash(dur=1.8):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    x = rng.normal(0, 1, n)
    x = np.diff(x, prepend=0)
    x = np.diff(x, prepend=0)
    return x * np.exp(-tt / 0.5) * 0.35


def scratch(dur=0.14):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    x = rng.normal(0, 1, n)
    x = np.diff(x, prepend=0)
    f = 500 + 2600 * np.exp(-((tt - dur * 0.45) / (dur * 0.25)) ** 2)
    mod = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return x * mod * np.exp(-tt / 0.12) * 1.1


bgm = np.zeros((N, 2), dtype=np.float32)

# chord definition: root freq + chord tones (F - Dm - Bb - C, 1 bar each, 4-bar loop)
CHORDS = [
    ("F", 87.31, [174.61, 220.00, 261.63, 349.23]),    # F A C F
    ("Dm", 73.42, [146.83, 174.61, 220.00, 293.66]),   # D F A D
    ("Bb", 58.27, [116.54, 146.83, 174.61, 233.08]),   # Bb D F Bb
    ("C", 65.41, [130.81, 164.81, 196.00, 261.63]),    # C E G C
]
LEAD = {
    "F": [349.23, 440.0, 523.25, 440.0, 349.23, 392.0, 440.0, None],
    "Dm": [293.66, 349.23, 440.0, 349.23, 293.66, 329.63, 349.23, None],
    "Bb": [233.08, 293.66, 349.23, 293.66, 233.08, 261.63, 293.66, None],
    "C": [261.63, 329.63, 392.0, 329.63, 392.0, 440.0, 523.25, 587.33],
}
step_len = BEAT / 4
n_bars = int(math.ceil((TOTAL + 1.0) / (BEAT * 4)))
for b in range(n_bars):
    name, root, tones = CHORDS[b % 4]
    b0 = b * BEAT * 4
    for k in range(16):
        tt = b0 + k * step_len
        if tt > TOTAL + 0.8:
            break
        # drums
        if k in (0, 6, 8, 11):
            add(bgm, kick(), tt, 0.0, 0.95 if k in (0, 8) else 0.72)
        if k == 14 and b % 4 == 3:
            add(bgm, kick(), tt, 0.0, 0.7)
        if k in (4, 12):
            add(bgm, snare(), tt, 0.05, 0.8)
            if b % 2 == 1:
                add(bgm, clap(), tt, -0.08, 0.8)
        if k == 15 and b % 2 == 0:
            add(bgm, snare(), tt, 0.05, 0.3)
        if k % 2 == 0:
            add(bgm, hat(), tt, 0.25 if k % 4 else -0.15, 0.55 if k % 4 else 0.4)
        if k % 2 == 1:
            add(bgm, shaker(), tt, -0.3, 0.5)
        if k == 6 and b % 4 == 1:
            add(bgm, hat(open_=True), tt, 0.25, 0.5)
        # bass
        if k in (0, 3, 6, 8, 11, 14):
            f = root
            if k in (3, 11):
                f = root * 1.5
            if k == 6:
                f = root * 2
            if k == 14 and b % 4 == 3:
                f = root * 1.5
            add(bgm, bass(f), tt, 0.0, 0.9 if k in (0, 8) else 0.7)
        # organ skank on offbeats
        if k in (2, 6, 10, 14):
            add(bgm, organ(tones, 0.14, 1.0), tt, 0.18 if k in (2, 10) else -0.18, 0.85)
        # lead motif (leave air every 4th bar)
        if b % 4 != 3 and k % 2 == 0:
            note = LEAD[name][k // 2]
            if note:
                add(bgm, lead(note), tt, -0.22, 0.9)
    if b % 8 == 0:
        add(bgm, crash(), b0, 0.0, 0.7)

# vinyl crackle (risograph/old-print bed)
crackle = rng.normal(0, 1, N) * 0.008
for _ in range(int(TOTAL * 22)):
    i = rng.integers(0, N - 200)
    crackle[i:i + 40] += rng.normal(0, 1) * np.linspace(1, 0, 40) * 0.05
bgm[:, 0] += crackle
bgm[:, 1] += crackle

# intro snare roll + scratch
for i, tt in enumerate(np.arange(0.02, 0.70, 0.0625)):
    add(bgm, snare(), float(tt), 0.0, 0.35 + 0.035 * i)
add(bgm, scratch(0.16), 0.52, 0.0, 0.8)
add(bgm, kick(), 0.66, 0.0, 0.9)

# ---------------- SFX aligned to scenes ----------------
SFX = CONTENT.get("sfx", {})


def sc_idx(v):
    return len(scenes) - 1 if v == "last" else int(v) - 1


for sc in scenes:  # scratch on every hard cut
    add(bgm, scratch(0.11), max(0.0, sc["start"] - 0.05), 0.0, 0.42)
for v in SFX.get("dings", []):  # bright ding on number scenes
    i = sc_idx(v)
    if 0 <= i < len(scenes):
        add(bgm, ding(1100 if i == len(scenes) - 2 else 1480), scenes[i]["line_start"] + 0.05, 0.12, 0.55)
for v in SFX.get("thuds", []):  # stamp / sticker slam
    i = sc_idx(v)
    if 0 <= i < len(scenes):
        add(bgm, thud(), scenes[i]["line_start"] + 0.4, 0.0, 0.8)
for v in SFX.get("crash_scenes", ["last"]):  # final hit
    i = sc_idx(v)
    if 0 <= i < len(scenes):
        add(bgm, crash(2.0), scenes[i]["line_start"], 0.0, 0.8)
        add(bgm, ding(1568, 1.2), scenes[i]["line_start"] + 0.3, 0.0, 0.6)

# ---------------- mix ----------------
# level BGM by RMS, then normalise voice to a consistent forward level
active = bgm[: int(TOTAL * SR)]
rms = float(np.sqrt(np.mean(active ** 2))) + 1e-9
bgm *= 0.041 / rms
vact = voice[: int(TOTAL * SR)]
vr0 = float(np.sqrt(np.mean(vact ** 2))) + 1e-9
voice *= 0.135 / vr0
mix = bgm.copy()
mix += voice[:, None]
mix = np.tanh(mix * 1.12) / 1.12  # gentle soft clip
mix *= 0.95
fade_in = int(0.02 * SR); fade_out = int(0.6 * SR)
mix[:fade_in] *= np.linspace(0, 1, fade_in)[:, None]
mix[-fade_out:] *= np.linspace(1, 0, fade_out)[:, None]
peak = float(np.max(np.abs(mix)))
if peak > 0.98:
    mix *= 0.98 / peak
out_wav = os.path.join(AUDIO, "mix.wav")
with wave.open(out_wav, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())

timeline = {"total": TOTAL, "fps": 30, "bpm": BPM, "scenes": scenes}
with open(os.path.join(AUDIO, "timeline.json"), "w", encoding="utf-8") as f:
    json.dump(timeline, f, ensure_ascii=False, indent=2)

vr = float(np.sqrt(np.mean(voice[: int(TOTAL * SR)] ** 2)))
print("total", TOTAL, "s | scenes", len(scenes))
print("voice rms", round(20 * math.log10(vr + 1e-9), 2), "dB | mix rms",
      round(20 * math.log10(float(np.sqrt(np.mean(mix ** 2))) + 1e-9), 2), "dB | peak", round(float(np.max(np.abs(mix))), 3))
for sc in scenes:
    print(sc["id"], sc["start"], "->", sc["end"], f"({sc['end'] - sc['start']:.2f}s)", sc["a"], "/", sc["b"])