"""Memasang rekaman baru pada waktu narasi lama, supaya video yang sudah jadi tidak perlu dirender ulang.

    python suara/paskan.py baru.mp3 baru.json lama.json keluar.mp3

Tiap baris digeser ke detik mulai yang lama dan dipercepat atau dipelankan sedikit supaya panjangnya sama.
Volume tiap baris juga disamakan."""
import json
import subprocess
import sys
import tempfile

import numpy as np
from faster_whisper import decode_audio

from ratakan import HENING, percepat

SR = 44100
baru, jb, jl, keluar = sys.argv[1:5]
x = decode_audio(baru, sampling_rate=SR)
B, L = (json.load(open(j, encoding="utf-8")) for j in (jb, jl))
assert [b["teks"] for b in B] == [b["teks"] for b in L], "naskahnya berbeda"
y = np.zeros(int((L[-1]["selesai"] + 0.3) * SR), np.float32)
f_semua = []
with tempfile.TemporaryDirectory() as td:
    for b, l in zip(B, L):
        f = (b["selesai"] - b["mulai"]) / (l["selesai"] - l["mulai"])
        z = percepat(x[int(b["mulai"] * SR):int(b["selesai"] * SR)], SR, float(np.clip(f, 0.75, 1.35)), td)
        z = z * (0.13 / np.sqrt((z[np.abs(z) > HENING] ** 2).mean()))
        a = int(l["mulai"] * SR)
        z = z[:len(y) - a]
        y[a:a + len(z)] += z
        f_semua.append(f)
        print("%6.2f x%.2f %s" % (l["mulai"], f, l["teks"][:50]))
import soundfile as sf  # noqa: E402
with tempfile.TemporaryDirectory() as td:
    sf.write(td + "/y.wav", y, SR, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", td + "/y.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                    "-ar", str(SR), "-b:a", "192k", keluar], check=True)
print("%s: %.1f dtk, penyesuaian x%.2f sampai x%.2f" % (keluar, len(y) / SR, min(f_semua), max(f_semua)))
