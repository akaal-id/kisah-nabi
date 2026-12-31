"""Menyambung rekaman per bagian jadi satu WAV: python sambung.py keluar.wav bagian1.wav bagian2.wav ...
Volume tiap bagian disamakan. Waktu kata (.kata.json) ikut digabung, jadi ratakan.py tidak perlu menunggu Whisper."""
import json
import sys

import numpy as np
import soundfile as sf

from ratakan import HENING, kata_berwaktu

keluar, masuk = sys.argv[1], sys.argv[2:]
bagian, semua, t = [], [], 0.0
for f in masuk:
    x, sr = sf.read(f, dtype="float32")
    keras = np.sqrt((x[np.abs(x) > HENING] ** 2).mean())
    semua += [[k, a + t, b + t] for k, a, b in kata_berwaktu(f)]
    bagian += [x * (0.09 / keras), np.zeros(int(sr * 0.8), np.float32)]
    t += len(x) / sr + int(sr * 0.8) / sr
    print("%s: %.1f dtk, volume x%.2f" % (f, len(x) / sr, 0.09 / keras))
y = np.concatenate(bagian[:-1])
sf.write(keluar, y / max(1.0, np.abs(y).max() / 0.97), sr)
json.dump(semua, open(keluar + ".kata.json", "w", encoding="utf-8"))
