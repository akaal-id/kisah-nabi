# Suara narator

Bawaan: **Orus (Gemini), tempo diratakan, target 7,3 suku kata per detik ("versi B")**. Gratis.

## Membuat narasi video baru

Dari folder utama, setelah `projects/<nama-kisah>/script.txt` dikunci:

```bash
python suara/rekam.py projects/<nama-kisah>           # lihat dulu: berapa permintaan yang dibutuhkan
python suara/rekam.py projects/<nama-kisah> --rekam   # rekam, cek kata, sambung, ratakan
```

Hasilnya di `projects/<nama-kisah>/suara/`:
- `narasi.mp3`: suara jadi.
- `narasi.json`: detik mulai dan selesai tiap baris, untuk menyusun gambar dan mulut bicara.
- `orus/`: rekaman mentah per bagian. Jangan dihapus. Kalau satu kalimat berubah, rekam ulang semuanya dalam satu tarikan.

Video sudah jadi tapi suaranya diganti: `python suara/paskan.py` memasang rekaman baru pada waktu yang lama, jadi gambar tidak perlu dirender ulang.

Lebih santai: `--target 6.5` (versi A). Tidak perlu merekam lagi.

## Yang dipelajari

| yang terjadi | sebabnya | yang dilakukan |
|---|---|---|
| Kokoro seperti "orang bule ngomong indo" | Kokoro tidak punya bahasa Indonesia | jangan dipakai |
| Dipercepat 1,4x, beberapa kata jadi ngebut | rekaman aslinya tidak rata, 2 sampai 7 suku kata per detik | `ratakan.py`: tiap potongan punya kecepatan sendiri |
| Gemini membacakan arahan gaya, atau menambah "Halo teman-teman" | model `gemini-3.8-flash-tts` | pakai `gemini-3.1-flash-tts-preview`; `rekam.py` berhenti kalau ada kata tambahan |
| Google menolak teks dengan kode `SAFETY` | tidak jelas; isinya hanya soal shalat dan dikurung | kirim bagian itu tanpa arahan gaya. Kata-katanya tidak perlu diubah |
| Jatah habis | gratis hanya 10 permintaan per hari per model | lihat dulu jumlah permintaan. Satu tarikan = 1 |
| **Suara berubah di tengah jalan** | direkam 5 bagian; nada tengahnya melompat 121 sampai 169 Hz di sambungan | rekam **satu tarikan**; ini sekarang bawaan `rekam.py` |
| Pengecekan lama sekali | dua Whisper `medium` jalan bersama render lain | cek satu per satu; waktu kata disimpan di `.kata.json` |

- Durasi: kira-kira 2 kata per detik di versi B. 290 kata = 2 menit 22 detik.
- Jeda setelah kutipan penting diatur di `JEDA_KHUSUS` di `ratakan.py`. Isinya kata terakhir sebelum jeda; tambahkan untuk kisah baru.
- Alat cek hanya membandingkan kata. Logat, rasa, dan nama Arab harus didengar orang.
- Kunci API dibaca dari `keys.env` di folder utama (contoh: `keys.example.env`). Naskah dikirim ke Google.

Suara yang sudah dicoba dan tidak dipilih: Fenrir, Charon, Algieba, Enceladus (Gemini), Ardi (Edge), dan enam suara Kokoro.
