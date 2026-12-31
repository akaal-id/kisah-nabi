# Alkisah

Alat untuk membuat video pendek (9:16) bergaya gambar tangan. Tokoh dan tempatnya model 3D dari Blender, digambar oleh Three.js supaya terlihat 2D.

![Padang](penggembala-3d/hasil/padang.webp)

## Coba dulu

Dari folder ini:

```bash
python -m http.server 5188 --bind 127.0.0.1 --directory penggembala-3d/www
```

- http://localhost:5188/pratinjau.html : semua tokoh, ekspresi, gerakan, dan tempat
- http://localhost:5188/adegan.html?cerita=contoh : contoh adegan
- http://localhost:5188/raja.html : tokoh dan tempat kerajaan

Untuk melihat saja cukup Python dan browser.

## Isi folder

| tempat | isinya |
|---|---|
| [CARA-BUAT.md](CARA-BUAT.md) | cara membuat tokoh, gerakan, tempat, malam, dan video. Baca ini dulu |
| [penggembala-3d/](penggembala-3d/README.md) | mesinnya: semua tokoh, tempat, benda, gerakan, dan daftar perintah |
| [CARA-MENULIS-NASKAH.md](CARA-MENULIS-NASKAH.md) | cara menulis naskah, dan ceklis sebelum rekam suara |
| [suara/](suara/CATATAN.md) | narasi otomatis dari naskah (Gemini) |
| [character-sheets/](character-sheets/PROMPT.md) | gambar acuan tokoh dan prompt untuk membuatnya |
| [projects/](projects/README.md) | satu folder per video, masih kosong |

## Yang perlu dipasang

- **Menyimpan gambar untuk video:** Windows, Git Bash, Google Chrome, ffmpeg, Python 3.12, lalu `pip install -r requirements.txt`. Letak Chrome ditulis di `penggembala-3d/shoot.py`.
- **Mengubah tokoh atau tempat:** Blender 5.3. Letaknya ditulis di `penggembala-3d/run.sh` dan `penggembala-3d/cek/bangun.sh`. File `.blend` tidak disertakan; skripnya membuatnya lagi, misalnya `bash cek/bangun.sh musafir` dari folder `penggembala-3d`.
- **Setelah membangun ulang model:** jalankan `python kecilkan.py` dari folder `penggembala-3d` sebelum commit. Ukurannya turun jadi sekitar sepersepuluh. Tanpa langkah ini halaman tetap jalan.
- **Suara narator:** salin `keys.example.env` menjadi `keys.env` dan isi kunci Gemini sendiri. Pengecekan kata memakai Whisper, unduh sekali: `python -c "from faster_whisper import download_model; download_model('medium')"`.

## Kredit

- Gerakan jalan, ngobrol, duduk, lambai, tinju, dan karate memakai rekaman CMU. Tulis di deskripsi video: "Motion data from mocap.cs.cmu.edu".
- Three.js, lisensi MIT.
