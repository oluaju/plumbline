#!/usr/bin/env python3
"""A plain 120 bpm beat, made in code, so the timing of this practice film can be checked.
It is a draft. A finished film uses a song its owner chose and licensed.
  python3 draft_beat.py draft-beat.wav"""
import array, math, sys, wave

RATE, SECONDS, BEAT = 48000, 14.5, 0.5
ACCENTS = {4.0: 1.8, 10.0: 1.3}  # the reveal and the end card
mix = [0.0] * int(RATE * SECONDS)


def note(at, hz, seconds, level):
    for i in range(int(seconds * RATE)):
        k = int(at * RATE) + i
        if k >= len(mix):
            break
        t = i / RATE
        mix[k] += level * min(1, t / 0.004) * math.exp(-5 * t / seconds) * (math.sin(2 * math.pi * hz * t) + 0.3 * math.sin(4 * math.pi * hz * t))


for b in range(int(SECONDS / BEAT)):
    at = b * BEAT
    lift = ACCENTS.get(at, 1.0)
    note(at, 70, 0.3, 0.25 * lift)
    for hz in ((220, 277.2, 329.6), (196, 246.9, 293.7))[(b // 4) % 2]:
        note(at, hz * 2, 0.6, 0.06 * lift)

with wave.open(sys.argv[1] if len(sys.argv) > 1 else "draft-beat.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
    w.writeframes(array.array("h", (int(max(-1, min(1, v)) * 32000) for v in mix)).tobytes())
