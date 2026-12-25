#!/usr/bin/env python3
"""Step 1/4 — per-line TTS with word-level timestamps.

Usage:  <python-with-edge_tts> tts.py <project_dir>
Reads:  <project>/content.json  (lines[].id / .tts / .rate)
Writes: <project>/audio/lNN.mp3, lNN.wav, lNN_t.wav (trimmed+faded), audio/lines.json

Needs edge_tts + numpy + ffmpeg. Run it with an interpreter that has edge_tts
installed (see SKILL.md "环境依赖"); the other scripts run with plain python3.
"""
import asyncio
import json
import os
import shutil
import subprocess
import sys
import wave

import edge_tts
import numpy as np

ROOT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
CONTENT = json.load(open(os.path.join(ROOT, "content.json"), encoding="utf-8"))
AUDIO = os.path.join(ROOT, "audio")
os.makedirs(AUDIO, exist_ok=True)

VOICE = CONTENT.get("voice", "zh-CN-YunjianNeural")
PITCH = CONTENT.get("pitch", "+3Hz")
SR = 48000
FFMPEG = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or "/Users/liu/.local/bin/ffmpeg"
LINES = CONTENT["lines"]


def to_wav(mp3_path, wav_path):
    subprocess.run(
        [FFMPEG, "-y", "-loglevel", "error", "-i", mp3_path,
         "-ar", str(SR), "-ac", "1", "-acodec", "pcm_s16le", wav_path],
        check=True,
    )


async def synth(lid, tts_text, rate):
    mp3 = os.path.join(AUDIO, f"{lid}.mp3")
    last_err = None
    for attempt in range(3):
        try:
            comm = edge_tts.Communicate(tts_text, VOICE, rate=rate, pitch=PITCH, boundary="WordBoundary")
            words = []
            with open(mp3, "wb") as f:
                async for chunk in comm.stream():
                    if chunk["type"] == "audio":
                        f.write(chunk["data"])
                    elif chunk["type"] == "WordBoundary":
                        words.append({
                            "t": chunk["offset"] / 1e7,
                            "d": chunk["duration"] / 1e7,
                            "text": chunk["text"],
                        })
            return mp3, words
        except Exception as e:  # network hiccup -> retry
            last_err = e
            await asyncio.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"edge-tts failed for {lid}: {last_err}")


async def main():
    out = []
    for i, l in enumerate(LINES):
        lid, a, b, tts, rate = l["id"], l["a"], l["b"], l["tts"], l.get("rate", "+16%")
        mp3, words = await synth(lid, tts, rate)
        wav = os.path.join(AUDIO, f"{lid}.wav")
        to_wav(mp3, wav)
        with wave.open(wav, "rb") as w:
            n = w.getnframes()
            data = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32)
        # trim leading / trailing silence (20ms window rms threshold)
        win = int(SR * 0.02)
        env = np.sqrt(np.convolve(data ** 2, np.ones(win) / win, mode="same"))
        th = max(180.0, env.max() * 0.025)
        idx = np.where(env > th)[0]
        s = max(0, idx[0] - int(SR * 0.02))
        e = min(len(data), idx[-1] + int(SR * 0.06))
        seg = data[s:e]
        f = int(SR * 0.008)
        seg[:f] *= np.linspace(0, 1, f)
        seg[-f:] *= np.linspace(1, 0, f)
        trimmed = os.path.join(AUDIO, f"{lid}_t.wav")
        with wave.open(trimmed, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes(seg.astype(np.int16).tobytes())
        dur = len(seg) / SR
        # shift word timestamps by the trimmed head (s samples)
        ws = []
        for wd in words:
            t0 = wd["t"] - s / SR
            t1 = t0 + wd["d"]
            if t1 > 0.02 and t0 < dur:
                ws.append({"t0": round(max(0, t0), 3), "t1": round(min(dur, t1), 3), "w": wd["text"]})
        out.append({"id": lid, "a": a, "b": b, "tts": tts, "rate": rate, "dur": round(dur, 3), "words": ws})
        print(lid, f"{dur:.2f}s", len(ws), "words", "|", a, "/", b, flush=True)
    with open(os.path.join(AUDIO, "lines.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("total speech", round(sum(x["dur"] for x in out), 2), "s ->", os.path.join(AUDIO, "lines.json"))


if __name__ == "__main__":
    asyncio.run(main())