"""Narasi lengkap dari script.txt dengan satu perintah.

    python suara/rekam.py projects/<nama-kisah> [--target 7.3] [--rekam]

Tanpa --rekam: hanya menampilkan bagian mana yang harus direkam (tiap bagian = 1 permintaan Gemini).
Dengan --rekam: merekam bagian yang belum ada atau kalimatnya berubah, mencocokkan kata-katanya dengan
naskah, menyambung, meratakan tempo. Hasil: projects/<nama-kisah>/suara/narasi.mp3 dan narasi.json.

Seluruh naskah direkam satu tarikan. Pembagian baris disimpan di suara/orus/bagian.json; jangan dibagi kalau
tidak terpaksa, karena nada suara berubah di setiap sambungan.
"""
import argparse
import difflib
import json
import os
import subprocess
import sys

SINI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SINI)
from ratakan import kata, kata_berwaktu, ratakan  # noqa: E402

SUARA = "Orus"
MODEL = "gemini-3.1-flash-tts-preview"
GAYA = ("Indonesian storyteller, native Jakarta accent. Warm, calm and close, like telling a true story to one friend "
        "at night. Steady, even pace: no word rushed, no word dragged. Quoted lines a little softer. Short natural pauses.")
KATA_MAX = 400      # satu tarikan untuk seluruh naskah: direkam per bagian, suaranya berubah di sambungan


def bagi(baris, simpan):
    if os.path.exists(simpan):
        n = json.load(open(simpan))
        if sum(n) == len(baris):
            return n
        print("Jumlah baris naskah berubah, pembagian dibuat ulang.")
    n, isi = [0], 0
    for b in baris:
        k = len(b.split())
        if n[-1] and isi + k > KATA_MAX:
            n.append(0)
            isi = 0
        n[-1] += 1
        isi += k
    return n


def rekam(teks, wav):
    import gemini_tts as g
    key = g.settings.key("GEMINI_API_KEY") or g.settings.key("GOOGLE_API_KEY")
    for gaya in (GAYA, ""):     # arahan gaya kadang membuat Google menolak; naskah saja biasanya lolos
        try:
            data, _, _ = g.synth(key, teks, SUARA, MODEL, gaya)
            x, sr = g.to_pcm(data)
            g.write_wav(x, sr, wav)
            return True
        except SystemExit as e:
            print("  ditolak%s: %s" % (" (dengan arahan gaya)" if gaya else "", str(e)[:160]))
            if "429" in str(e):
                break
    return False


def main():
    p = argparse.ArgumentParser()
    p.add_argument("proyek")
    p.add_argument("--target", type=float, default=7.3)
    p.add_argument("--rekam", action="store_true")
    a = p.parse_args()
    naskah = os.path.join(a.proyek, "script.txt")
    folder = os.path.join(a.proyek, "suara", SUARA.lower())
    os.makedirs(folder, exist_ok=True)
    baris = [b.strip() for b in open(naskah, encoding="utf-8") if b.strip()]
    n, mulai, wav, kurang = bagi(baris, os.path.join(folder, "bagian.json")), 0, [], 0
    for i, jumlah in enumerate(n, 1):
        teks = "\n\n".join(baris[mulai:mulai + jumlah]) + "\n"
        mulai += jumlah
        f = os.path.join(folder, "bagian%d" % i)
        ada = os.path.exists(f + ".wav") and os.path.exists(f + ".txt") and open(f + ".txt", encoding="utf-8").read() == teks
        print("bagian %d: %d kata, %s" % (i, len(teks.split()), "sudah ada" if ada else "PERLU DIREKAM"))
        if not ada and a.rekam:
            if not rekam(teks, f + ".wav"):
                sys.exit("Berhenti di bagian %d. Yang sudah jadi tersimpan." % i)
            open(f + ".txt", "w", encoding="utf-8", newline="\n").write(teks)
        kurang += not ada and not a.rekam
        wav.append(f + ".wav")
    if kurang:
        return print("%d permintaan dibutuhkan. Tambahkan --rekam untuk merekam." % kurang)
    json.dump(n, open(os.path.join(folder, "bagian.json"), "w"))
    asing = False
    for i, f in enumerate(wav, 1):
        asli, dengar = kata(open(f[:-4] + ".txt", encoding="utf-8").read()), [k[0] for k in kata_berwaktu(f)]
        for op, p1, p2, q1, q2 in difflib.SequenceMatcher(None, asli, dengar, autojunk=False).get_opcodes():
            if op != "equal":
                print("  bagian %d: naskah '%s', terdengar '%s'" % (i, " ".join(asli[p1:p2]), " ".join(dengar[q1:q2])))
                asing |= abs((q2 - q1) - (p2 - p1)) > 2
    if asing:
        sys.exit("Ada kata tambahan atau hilang. Dengarkan bagian itu, potong atau rekam ulang, lalu jalankan lagi.")
    semua = os.path.join(folder, "semua.wav")
    subprocess.run([sys.executable, os.path.join(SINI, "sambung.py"), semua, *wav], check=True)
    ratakan(semua, naskah, os.path.join(a.proyek, "suara", "narasi.mp3"), a.target)


if __name__ == "__main__":
    main()
