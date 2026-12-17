"""Transcribe a client clip with timestamps.

Usage: python3 -I transcribe.py <drive-link | drive-file-id | local-file> [out.txt]
Streams only the audio from Google Drive (file must be shared "anyone with the link"),
so multi-GB videos work. Needs ffmpeg and faster-whisper (pip install faster-whisper).
"""
import os, re, subprocess, sys, tempfile, wave
import numpy as np
from faster_whisper import WhisperModel

src = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else None
if not os.path.exists(src):
    m = re.search(r"/d/([\w-]+)|id=([\w-]+)", src)
    fid = (m.group(1) or m.group(2)) if m else src
    src = f"https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t"

wav = tempfile.mktemp(suffix=".wav")
subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-i", src,
                "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
w = wave.open(wav)
audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
os.remove(wav)

model = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = model.transcribe(audio, beam_size=5)
fmt = lambda t: f"{int(t // 60)}:{t % 60:05.2f}"
lines = [f"[{fmt(s.start)}-{fmt(s.end)}] {s.text.strip()}" for s in segs]
text = "\n".join(lines)
print(text)
if out:
    open(out, "w").write(text + "\n")
