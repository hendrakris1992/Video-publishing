"""Pilot Mimi song test: Piper id_ID chant + original synthesized backing track.
Usage: python -I make_song.py OUTDIR
Voice: Piper id_ID-news_tts-medium (dataset licence CC BY-NC-SA 4.0: TEST ONLY, not for monetised videos).
Backing track is generated here from simple sine/exp-decay notes (original, no samples)."""
import json, subprocess, sys, wave, os
import numpy as np
from piper_tts import PiperVoice, SynthesisConfig

OUT = sys.argv[1]
VOICE = os.path.join(OUT, "..", "..", "voices", "id_ID-news_tts-medium.onnx")
SR = 44100
BPM = 90
BEAT = 60 / BPM            # 0.667 s
SLOT = 6 * BEAT            # 4.0 s per line
INTRO = 4 * BEAT
LINES = [
    "Halo, halo, aku Pilot Mimi!",
    "Memakai seragam dan topi.",
    "Pilot menerbangkan pesawat tinggi.",
    "Sebelum terbang, periksa dulu.",
    "Bicara lewat radio ke menara bandara.",
    "Terbang di atas awan putih.",
    "Hore, hore! Mendarat dengan selamat.",
    "Mimi senang! Kamu mau jadi pilot juga?",
]
TOTAL = INTRO + SLOT * len(LINES) + 4 * BEAT

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def read_wav(path):
    with wave.open(path) as w:
        sr = w.getframerate(); n = w.getnframes()
        x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
        if w.getnchannels() > 1: x = x.reshape(-1, w.getnchannels()).mean(1)
    return sr, x

# ---- 1. voice lines ----
voice = PiperVoice.load(VOICE)
cfg = SynthesisConfig(length_scale=1.12, noise_scale=0.5, noise_w_scale=0.4)
timeline = []
voice_mix = np.zeros(int(TOTAL * SR) + SR, dtype=np.float32)
for i, text in enumerate(LINES):
    raw = os.path.join(OUT, f"line{i+1}_raw.wav")
    pit = os.path.join(OUT, f"line{i+1}.wav")
    with wave.open(raw, "wb") as w:
        voice.synthesize_wav(text, w, syn_config=cfg)
    # cute cat voice: raise pitch (rubberband, formants shifted too), resample to 44.1k mono
    run(["ffmpeg", "-y", "-i", raw, "-af", "rubberband=pitch=1.22,highpass=f=120,aresample=44100", "-ac", "1", pit])
    sr, x = read_wav(pit)
    dur = len(x) / sr
    # keep inside the slot: speed up gently if longer than 3.7 s
    if dur > 3.7:
        f = min(dur / 3.7, 1.3)
        sped = os.path.join(OUT, f"line{i+1}_fast.wav")
        run(["ffmpeg", "-y", "-i", pit, "-af", f"atempo={f:.3f}", sped])
        sr, x = read_wav(sped); dur = len(x) / sr
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.85
    start = INTRO + i * SLOT + 0.25
    a = int(start * SR)
    voice_mix[a:a + len(x)] += x
    timeline.append({"line": i + 1, "text": text, "start": round(start, 2), "end": round(start + dur, 2), "duration": round(dur, 2)})

# ---- 2. backing track (original) ----
def note(freq, dur, amp=0.3, decay=3.0, harm=(1.0, 0.35, 0.12)):
    t = np.arange(int(dur * SR)) / SR
    y = sum(h * np.sin(2 * np.pi * freq * (k + 1) * t) for k, h in enumerate(harm))
    return (amp * y * np.exp(-decay * t) * np.minimum(1, t * 200)).astype(np.float32)

def midi(n): return 440 * 2 ** ((n - 69) / 12)
CH = {"C": [60, 64, 67], "F": [65, 69, 72], "G": [67, 71, 74]}
PROG = ["C", "C", "F", "C", "G", "C", "G", "C"]   # one chord per line
bass_root = {"C": 36, "F": 41, "G": 43}
back = np.zeros_like(voice_mix)
def put(y, t):
    a = int(t * SR); back[a:a + len(y)] += y[: len(back) - a]
# intro: sparkle up the C scale
for k, n in enumerate([72, 74, 76, 79]):
    put(note(midi(n), 0.9, 0.22, 4.0), k * BEAT)
for i, ch in enumerate(PROG):
    t0 = INTRO + i * SLOT
    tones = CH[ch]
    for e in range(18):          # eighth notes across 6 beats
        n = tones[[0, 1, 2, 1][e % 4]] - 12
        put(note(midi(n), 0.5, 0.16, 5.0), t0 + e * BEAT / 2)
    put(note(midi(bass_root[ch]), 1.2, 0.30, 2.2, (1.0, 0.2)), t0)
    put(note(midi(bass_root[ch]), 1.2, 0.26, 2.2, (1.0, 0.2)), t0 + 3 * BEAT)
    put(note(midi(tones[2] + 12), 0.9, 0.12, 4.0), t0 + 4 * BEAT)   # glockenspiel sparkle
# outro: resolve on C
for k, n in enumerate([79, 76, 72]):
    put(note(midi(n), 1.2, 0.2, 3.0), INTRO + SLOT * len(LINES) + k * BEAT)
put(note(midi(48), 2.5, 0.3, 1.4, (1.0, 0.3)), INTRO + SLOT * len(LINES))
back *= 0.55

mix = voice_mix + back * (1.0)
mix = np.clip(mix / max(1.0, np.max(np.abs(mix)) / 0.95), -1, 1)
mix = mix[: int(TOTAL * SR)]
wav = os.path.join(OUT, "pilot_mimi_song_test.wav")
with wave.open(wav, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype(np.int16).tobytes())
mp3 = os.path.join(OUT, "pilot_mimi_song_test.mp3")
run(["ffmpeg", "-y", "-i", wav, "-af", "loudnorm=I=-16:TP=-1.5:LRA=9", "-ac", "2", "-b:a", "160k", mp3])
json.dump({"total_seconds": round(TOTAL, 2), "lines": timeline}, open(os.path.join(OUT, "timeline.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps({"total_seconds": round(TOTAL, 2), "lines": timeline}, ensure_ascii=False))
