"""Meratakan tempo narasi: potongan yang ngebut dibiarkan, yang lambat dipercepat.

    python ratakan.py masuk.wav naskah.txt keluar.mp3 [target] [target lain ...]

target = suku kata per detik yang dituju (6.5 santai, 7.5 cepat). Nada suara tidak berubah.
Lebih dari satu target: nama file diberi akhiran _t6.5, _t7.5, dan seterusnya.
Di samping suara ditulis juga .json: detik mulai dan selesai setiap baris naskah.
"""
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf

sys.stdout.reconfigure(encoding="utf-8")
HENING = 0.006         # batas keras suara yang dianggap diam
KUAT = 0.8             # 1 = semua potongan persis sama cepat, 0 = tidak diratakan
BATAS = (0.95, 1.6)    # percepatan paling kecil dan paling besar per potongan
JEDA_BAGI = 1.6        # jeda ikut dipendekkan
JEDA_MIN, JEDA_MAX = 0.08, 0.75
JEDA_KHUSUS = {}  # jeda lebih panjang setelah kata tertentu, dalam detik. Contoh: {"kata terakhir": 1.0}


def kata(teks):
    return re.findall(r"[a-z]+", teks.lower().replace("-", " "))


def suku(teks):
    return max(1, len(re.findall(r"ai\b|au\b|[aeiou]", teks.lower())))


def kata_berwaktu(wav):
    """Waktu setiap kata menurut Whisper. Disimpan, supaya mencoba target lain tidak menunggu lagi."""
    simpan = wav + ".kata.json"
    if os.path.exists(simpan) and os.path.getmtime(simpan) >= os.path.getmtime(wav):
        return json.load(open(simpan, encoding="utf-8"))
    from concurrent.futures import ThreadPoolExecutor
    from faster_whisper import WhisperModel, decode_audio
    x = decode_audio(wav, sampling_rate=16000)
    potong, batas = [0], 45 * 16000     # rekaman panjang dibagi di jeda, lalu dikerjakan bersamaan
    for a, z in potongan(x, 16000):
        if a * 16000 - potong[-1] > batas:
            potong.append(int((a - 0.08) * 16000))
    potong.append(len(x))
    m = WhisperModel("medium", device="cpu", compute_type="int8", local_files_only=True, cpu_threads=4, num_workers=3)

    def dengar(ab):
        seg, _ = m.transcribe(x[ab[0]:ab[1]], language="id", beam_size=1, word_timestamps=True,
                              condition_on_previous_text=False)
        return [[k, float(v.start) + ab[0] / 16000, float(v.end) + ab[0] / 16000]
                for s in seg for v in s.words for k in kata(v.word)]
    with ThreadPoolExecutor(3) as pool:
        w = [k for bagian in pool.map(dengar, zip(potong, potong[1:])) for k in bagian]
    json.dump(w, open(simpan, "w", encoding="utf-8"))
    return w


def potongan(x, sr):
    """Bagian bersuara yang dipisah hening 0,15 detik atau lebih."""
    h = int(sr * 0.01)
    keras = np.array([np.sqrt((x[i:i + h] ** 2).mean()) for i in range(0, len(x) - h, h)]) >= HENING
    hasil, mulai = [], None
    for i, v in enumerate(list(keras) + [False]):
        if v and mulai is None:
            mulai = i
        if not v and mulai is not None:
            if hasil and mulai - hasil[-1][1] < 15:
                hasil[-1][1] = i
            else:
                hasil.append([mulai, i])
            mulai = None
    return [(a * 0.01, z * 0.01) for a, z in hasil if z - a > 8]


def isi_potongan(pot, dengar, asli):
    """Kata naskah untuk setiap potongan, lewat waktu kata yang didengar Whisper."""
    waktu = [None] * len(asli)
    for op, a, b, c, d in difflib.SequenceMatcher(None, asli, [k[0] for k in dengar], autojunk=False).get_opcodes():
        for n in range(a, b):
            if d > c:
                k = dengar[min(d - 1, c + (n - a) * (d - c) // max(1, b - a))]
                waktu[n] = (k[1] + k[2]) / 2
    for n in range(len(waktu)):
        if waktu[n] is None:
            waktu[n] = waktu[n - 1] if n else 0.0
    isi = [[] for _ in pot]
    for k, t in zip(asli, waktu):
        isi[min(range(len(pot)), key=lambda i: max(pot[i][0] - t, t - pot[i][1], 0))].append(k)
    return [" ".join(i) for i in isi]


def simpan_waktu(waktu, naskah, keluar):
    """Mulai dan selesai setiap baris naskah, untuk menyusun gambar."""
    per_kata = [(a, z) for a, z, n in waktu for _ in range(n)]
    hasil, i = [], 0
    for b in (b.strip() for b in open(naskah, encoding="utf-8")):
        n = len(kata(b))
        if n:
            hasil.append({"mulai": round(per_kata[i][0], 2), "selesai": round(per_kata[i + n - 1][1], 2), "teks": b})
            i += n
    json.dump(hasil, open(keluar, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def percepat(y, sr, f, td):
    a, b = os.path.join(td, "a.wav"), os.path.join(td, "b.wav")
    sf.write(a, y, sr, subtype="FLOAT")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a, "-af", "atempo=%.4f" % f, "-c:a", "pcm_f32le", b], check=True)
    return sf.read(b, dtype="float32")[0]


def ratakan(wav, naskah, keluar, target):
    x, sr = sf.read(wav, dtype="float32")
    pot = potongan(x, sr)
    isi = isi_potongan(pot, kata_berwaktu(wav), kata(open(naskah, encoding="utf-8").read()))
    bagian, laju_baru, akhir, waktu, sebelum = [], [], None, [], ""
    with tempfile.TemporaryDirectory() as td:
        for (a, z), t in zip(pot, isi):
            laju = suku(t) / (z - a) if t else target
            f = float(np.clip((target / laju) ** KUAT * (target / 5.3) ** (1 - KUAT), *BATAS))
            if akhir is not None:
                jeda = next((d for k, d in JEDA_KHUSUS.items() if sebelum.endswith(k)), None)
                jeda = jeda or np.clip((a - akhir) / JEDA_BAGI, JEDA_MIN, JEDA_MAX)
                bagian.append(np.zeros(int(sr * jeda), np.float32))
            y = x[int(max(0, a - 0.03) * sr):int((z + 0.05) * sr)].copy()
            n = int(sr * 0.01)
            y[:n] *= np.linspace(0, 1, n)
            y[-n:] *= np.linspace(1, 0, n)
            bagian.append(percepat(y, sr, f, td))
            laju_baru.append(laju * f)
            waktu.append((sum(map(len, bagian[:-1])) / sr, sum(map(len, bagian)) / sr, len(t.split())))
            akhir, sebelum = z, (sebelum + " " + t).strip()
            print("  %5.2f %4.1f -> %4.1f suku/dtk (x%.2f) %s" % (a, laju, laju * f, f, t))
        hasil = os.path.join(td, "hasil.wav")
        y = np.concatenate(bagian)
        sf.write(hasil, y, sr, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", hasil, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                        "-ar", "44100", "-b:a", "192k", keluar], check=True)
    simpan_waktu(waktu, naskah, os.path.splitext(keluar)[0] + ".json")
    print("%s: %.1f dtk, laju %.1f-%.1f suku/dtk" % (keluar, len(y) / sr, min(laju_baru), max(laju_baru)))


if __name__ == "__main__":
    masuk, naskah, keluar = sys.argv[1:4]
    target = [float(t) for t in sys.argv[4:]] or [6.8]
    for t in target:
        nama, ext = os.path.splitext(keluar)
        ratakan(masuk, naskah, keluar if len(target) == 1 else "%s_t%g%s" % (nama, t, ext), t)
