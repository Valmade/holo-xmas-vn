#!/usr/bin/env python3
"""Synthesize cozy original CC0 winter BGM loops, ambience beds, and SFX as lean OGG files."""
import math
import os
import random
import struct
import subprocess
import tempfile
import wave

OUT = "/workspace/projects/holo-xmas-vn/game/audio"
os.makedirs(OUT, exist_ok=True)
SR = 22050

def write_ogg(samples, path, bitrate="64k", mono=False):
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tf:
        wav_path = tf.name
    try:
        with wave.open(wav_path, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(SR)
            peak = max(1e-6, max(abs(s) for s in samples))
            scale = min(1.0, 0.85 / peak)
            buf = bytearray()
            for s in samples:
                v = max(-32767, min(32767, int(s * scale * 32767)))
                buf += struct.pack("<h", v)
            wf.writeframes(buf)
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", wav_path, "-c:a", "libvorbis", "-b:a", bitrate]
        if mono:
            cmd += ["-ac", "1"]
        cmd.append(path)
        subprocess.run(cmd, check=True)
    finally:
        if os.path.exists(wav_path):
            os.unlink(wav_path)

def midi_hz(m):
    return 440.0 * (2.0 ** ((m - 69) / 12.0))

def add_note(buf, start_s, dur_s, freq, amp=0.25, timbre="bell"):
    n0 = int(start_s * SR)
    n1 = min(len(buf), int((start_s + dur_s) * SR))
    for i in range(n0, n1):
        t = (i - n0) / SR
        env = min(1.0, t / 0.015) * math.exp(-t * (2.8 if timbre == "bell" else 1.6))
        if timbre == "pad":
            env = min(1.0, t / 0.25) * min(1.0, max(0.0, (dur_s - t) / 0.35))
        elif timbre == "pluck":
            env = min(1.0, t / 0.008) * math.exp(-t * 4.5)
        w = math.sin(2 * math.pi * freq * t)
        if timbre == "bell":
            w = 0.72 * w + 0.22 * math.sin(2 * math.pi * freq * 2.0 * t) + 0.06 * math.sin(2 * math.pi * freq * 3.0 * t)
        elif timbre == "pluck":
            w = 0.65 * w + 0.25 * math.sin(2 * math.pi * freq * 2.0 * t) + 0.10 * math.sin(2 * math.pi * freq * 3.0 * t)
        elif timbre == "pad":
            w = 0.80 * w + 0.20 * math.sin(2 * math.pi * freq * 2.0 * t)
        buf[i] += amp * env * w

def apply_loop_fade(buf, fade_s=0.04):
    nf = min(len(buf) // 4, int(fade_s * SR))
    for i in range(nf):
        g = i / max(1, nf)
        buf[i] *= g
        buf[-1 - i] *= g

# 1. bgm_hearth (cozy 3/4 music-box + warm pad waltz, 16 bars @ 84 BPM ~ 22.8s)
def make_bgm_hearth():
    beat = 60.0 / 84.0
    dur = 12 * 3 * beat
    buf = [0.0] * int(dur * SR)
    chords = [
        [50, 57, 62], [45, 52, 57], [47, 54, 59], [42, 49, 54],
        [43, 50, 55], [50, 57, 62], [43, 50, 55], [45, 52, 57],
        [50, 57, 62], [47, 54, 59], [43, 50, 55], [45, 52, 57],
    ]
    mel = [74, 78, 81, 76, 74, 73, 71, 74, 78, 73, 71, 69,
           71, 74, 79, 78, 74, 69, 71, 74, 76, 73, 76, 81,
           74, 78, 81, 79, 78, 74, 71, 74, 78, 76, 73, 74]
    for bar, ch in enumerate(chords):
        t0 = bar * 3 * beat
        for note in ch:
            add_note(buf, t0, 3 * beat, midi_hz(note), 0.11, "pad")
        for b in range(3):
            m = mel[bar * 3 + b]
            add_note(buf, t0 + b * beat, beat * 1.4, midi_hz(m), 0.22, "bell")
    apply_loop_fade(buf)
    write_ogg(buf, os.path.join(OUT, "bgm_hearth.ogg"), "64k")

# 2. bgm_banter (lively folk tavern pluck, 12 bars @ 112 BPM ~ 19.3s)
def make_bgm_banter():
    beat = 60.0 / 112.0
    dur = 12 * 3 * beat
    buf = [0.0] * int(dur * SR)
    bass = [43, 43, 48, 50, 43, 47, 48, 50, 43, 48, 50, 43]
    mel = [67, 71, 74, 76, 74, 71, 72, 76, 79, 74, 72, 71,
           67, 71, 74, 71, 74, 79, 76, 74, 72, 74, 71, 69,
           67, 71, 74, 76, 79, 76, 74, 71, 69, 67, 71, 67]
    for bar, bn in enumerate(bass):
        t0 = bar * 3 * beat
        add_note(buf, t0, beat * 1.2, midi_hz(bn), 0.24, "pluck")
        add_note(buf, t0 + 1.5 * beat, beat * 0.9, midi_hz(bn + 7), 0.16, "pluck")
        for b in range(3):
            add_note(buf, t0 + b * beat, beat * 0.85, midi_hz(mel[bar * 3 + b]), 0.22, "pluck")
    apply_loop_fade(buf)
    write_ogg(buf, os.path.join(OUT, "bgm_banter.ogg"), "64k")

# 3. bgm_winter_solitude (sparse B-minor piano/cello feel, ~20s)
def make_bgm_solitude():
    beat = 60.0 / 72.0
    dur = 8 * 3 * beat
    buf = [0.0] * int(dur * SR)
    chords = [[47, 54, 59], [43, 50, 55], [45, 52, 57], [42, 49, 54]] * 2
    mel = [71, 0, 74, 73, 0, 71, 69, 0, 71, 66, 0, 69,
           71, 74, 78, 76, 0, 74, 73, 0, 71, 71, 0, 0]
    for bar, ch in enumerate(chords):
        t0 = bar * 3 * beat
        for note in ch:
            add_note(buf, t0, 3 * beat, midi_hz(note), 0.12, "pad")
        for b in range(3):
            m = mel[bar * 3 + b]
            if m:
                add_note(buf, t0 + b * beat, beat * 1.9, midi_hz(m), 0.20, "bell")
    apply_loop_fade(buf)
    write_ogg(buf, os.path.join(OUT, "bgm_winter_solitude.ogg"), "64k")

# 4. bgm_silent_night (reverent slow 6/8 hymn progression in C major, ~22s)
def make_bgm_silent_night():
    beat = 60.0 / 66.0
    dur = 8 * 3 * beat
    buf = [0.0] * int(dur * SR)
    chords = [
        [48, 55, 60], [48, 55, 60], [43, 50, 55], [48, 55, 60],
        [41, 48, 53], [48, 55, 60], [43, 50, 55], [48, 55, 60],
    ]
    mel = [67, 69, 67, 64, 0, 64, 74, 0, 71, 72, 0, 67,
           69, 69, 72, 71, 69, 67, 74, 74, 77, 72, 0, 67]
    for bar, ch in enumerate(chords):
        t0 = bar * 3 * beat
        for note in ch:
            add_note(buf, t0, 3 * beat, midi_hz(note), 0.14, "pad")
        for b in range(3):
            m = mel[bar * 3 + b]
            if m:
                add_note(buf, t0 + b * beat, beat * 1.6, midi_hz(m), 0.18, "bell")
    apply_loop_fade(buf)
    write_ogg(buf, os.path.join(OUT, "bgm_silent_night.ogg"), "64k")

# 5. bgm_christmas_morning (bright tender reprise in D major, ~18s)
def make_bgm_morning():
    beat = 60.0 / 96.0
    dur = 8 * 3 * beat
    buf = [0.0] * int(dur * SR)
    chords = [[50, 57, 62], [43, 50, 55], [45, 52, 57], [50, 57, 62]] * 2
    mel = [74, 78, 81, 86, 81, 78, 79, 81, 83, 81, 78, 74,
           78, 81, 86, 83, 81, 79, 76, 79, 81, 74, 78, 81]
    for bar, ch in enumerate(chords):
        t0 = bar * 3 * beat
        for note in ch:
            add_note(buf, t0, 3 * beat, midi_hz(note), 0.10, "pad")
        for b in range(3):
            add_note(buf, t0 + b * beat, beat * 1.3, midi_hz(mel[bar * 3 + b]), 0.22, "bell")
            add_note(buf, t0 + (b + 0.5) * beat, beat * 0.6, midi_hz(ch[b % 3] + 12), 0.10, "pluck")
    apply_loop_fade(buf)
    write_ogg(buf, os.path.join(OUT, "bgm_christmas_morning.ogg"), "64k")

# Ambience beds (8s loops, filtered noise)
def make_ambience():
    rng = random.Random(42)
    n = int(8.0 * SR)
    # Hearth crackle: low warm rumble + occasional soft pops
    hearth = [0.0] * n
    lp = 0.0
    for i in range(n):
        lp = 0.96 * lp + 0.04 * rng.uniform(-1, 1)
        pop = rng.uniform(-0.45, 0.45) if rng.random() < 0.0007 else 0.0
        hearth[i] = 0.22 * lp + pop
    apply_loop_fade(hearth, 0.2)
    write_ogg(hearth, os.path.join(OUT, "amb_hearth_crackle.ogg"), "48k", mono=True)

    # Winter wind: slow-modulated airy noise
    wind = [0.0] * n
    lp = 0.0
    for i in range(n):
        t = i / SR
        lp = 0.94 * lp + 0.06 * rng.uniform(-1, 1)
        swell = 0.45 + 0.35 * math.sin(2 * math.pi * t / 4.0)
        wind[i] = 0.24 * lp * swell
    apply_loop_fade(wind, 0.2)
    write_ogg(wind, os.path.join(OUT, "amb_winter_wind.ogg"), "48k", mono=True)

    # Chapel quiet: very soft warm air + faint low drone
    chapel = [0.0] * n
    lp = 0.0
    for i in range(n):
        t = i / SR
        lp = 0.98 * lp + 0.02 * rng.uniform(-1, 1)
        chapel[i] = 0.12 * lp + 0.05 * math.sin(2 * math.pi * 130.81 * t)
    apply_loop_fade(chapel, 0.2)
    write_ogg(chapel, os.path.join(OUT, "amb_chapel_quiet.ogg"), "48k", mono=True)

# SFX one-shots
def make_sfx():
    rng = random.Random(7)
    # sfx_ui_hover: tiny wooden tick
    b = [0.0] * int(0.08 * SR)
    add_note(b, 0.0, 0.06, 620.0, 0.3, "pluck")
    write_ogg(b, os.path.join(OUT, "sfx_ui_hover.ogg"), "48k", mono=True)

    # sfx_ui_click: soft warm chime
    b = [0.0] * int(0.22 * SR)
    add_note(b, 0.0, 0.20, 880.0, 0.32, "bell")
    write_ogg(b, os.path.join(OUT, "sfx_ui_click.ogg"), "48k", mono=True)

    # sfx_choice_select: clear bell-harmonic
    b = [0.0] * int(0.45 * SR)
    add_note(b, 0.0, 0.35, 587.33, 0.28, "bell")
    add_note(b, 0.06, 0.38, 880.0, 0.25, "bell")
    write_ogg(b, os.path.join(OUT, "sfx_choice_select.ogg"), "48k", mono=True)

    # sfx_ending_unlock: 3-note music-box flourish
    b = [0.0] * int(1.35 * SR)
    add_note(b, 0.00, 0.55, midi_hz(74), 0.30, "bell")
    add_note(b, 0.20, 0.55, midi_hz(78), 0.30, "bell")
    add_note(b, 0.42, 0.85, midi_hz(86), 0.35, "bell")
    write_ogg(b, os.path.join(OUT, "sfx_ending_unlock.ogg"), "48k", mono=True)

    # sfx_snow_door: wood thud + small brass bell
    b = [0.0] * int(1.1 * SR)
    add_note(b, 0.0, 0.25, 110.0, 0.42, "pluck")
    add_note(b, 0.14, 0.75, 1318.5, 0.26, "bell")
    add_note(b, 0.24, 0.70, 1568.0, 0.20, "bell")
    write_ogg(b, os.path.join(OUT, "sfx_snow_door.ogg"), "48k", mono=True)

    # sfx_mug_clink: bright ceramic clink
    b = [0.0] * int(0.55 * SR)
    add_note(b, 0.0, 0.40, 1980.0, 0.28, "bell")
    add_note(b, 0.02, 0.35, 2450.0, 0.22, "bell")
    write_ogg(b, os.path.join(OUT, "sfx_mug_clink.ogg"), "48k", mono=True)

    # sfx_church_bell: distant warm midnight bell peal
    b = [0.0] * int(2.6 * SR)
    for k, f in enumerate([261.63, 523.25, 622.25, 783.99]):
        add_note(b, 0.0, 2.4, f, 0.28 / (k + 1), "bell")
    write_ogg(b, os.path.join(OUT, "sfx_church_bell.ogg"), "48k", mono=True)

    # sfx_snow_steps: two soft crunches
    b = [0.0] * int(0.9 * SR)
    for start in [0.05, 0.45]:
        n0, n1 = int(start * SR), int((start + 0.18) * SR)
        for i in range(n0, n1):
            t = (i - n0) / SR
            env = math.sin(math.pi * t / 0.18)
            b[i] += 0.30 * env * rng.uniform(-1, 1)
    write_ogg(b, os.path.join(OUT, "sfx_snow_steps.ogg"), "48k", mono=True)

    # sfx_tail_poof: subtle soft rustle
    b = [0.0] * int(0.35 * SR)
    lp = 0.0
    for i in range(len(b)):
        t = i / SR
        lp = 0.85 * lp + 0.15 * rng.uniform(-1, 1)
        b[i] = 0.35 * math.sin(math.pi * t / 0.35) * lp
    write_ogg(b, os.path.join(OUT, "sfx_tail_poof.ogg"), "48k", mono=True)

make_bgm_hearth()
make_bgm_banter()
make_bgm_solitude()
make_bgm_silent_night()
make_bgm_morning()
make_ambience()
make_sfx()
print("Generated 5 BGM loops, 3 ambience beds, and 9 SFX in game/audio/.")
