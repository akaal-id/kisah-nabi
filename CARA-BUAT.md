# Cara membuat penggembala dan padang gembala

Catatan pembuatan. Tujuannya video, bukan game. Isinya: apa yang dikerjakan, urutannya, kenapa begitu, apa yang salah di jalan, dan apa yang masih kurang sebelum jadi video.

Perintah lengkap ada di [penggembala-3d/README.md](penggembala-3d/README.md). Catatan ini menjelaskan cara berpikirnya.

![Siang](penggembala-3d/hasil/padang.webp)
![Malam](penggembala-3d/hasil/padang_malam.webp)

## 1. Intinya

- **Tampilannya 2D, isinya 3D.** Tokoh dan tempat adalah model 3D, tapi digambar dengan aturan film gambar tangan. Jadi kamera dan tokoh bebas bergerak tanpa menggambar ulang.
- **Tiga aturan gambar**, berlaku untuk semua benda:
  1. warna rata, tanpa gradasi pada benda;
  2. satu bayangan dengan tepi tegas;
  3. garis tinta cokelat tua yang tebal-tipis.
- **Semua dibuat lewat skrip.** Bentuk ditulis sebagai angka, lalu Blender menyusunnya. Revisi berarti mengubah angka dan membangun ulang: tokoh sekitar 25 detik, set sekitar 10 detik.
- **Blender hanya untuk bentuk dan tulang.** Gambar akhir selalu dari Three.js, yaitu 3D yang berjalan di Chrome.

```text
character sheet (gambar 2D)
   -> build.py  (Blender: bentuk, tulang)       -> penggembala.glb
   -> art.py    (garis lipatan, wajah 2D)       -> www/art/
rekaman gerak CMU -> rekaman.py                 -> www/gerak/*.json
padang.py       (Blender: tempat)               -> padang.glb
                         |
                  view.js + latar.js (Three.js: warna, bayangan, tinta, malam)
                         |
                  shoot.py (Chrome tersembunyi: simpan gambar satu per satu)
                         |
                      ffmpeg -> video
```

## 3. Karakter

### 3.1 Mulai dari sheet, dan diukur

Sheet memuat muka dari dekat, plus badan dari depan, samping, dan belakang. Prompt-nya ada di [PROMPT.md](character-sheets/PROMPT.md), bagian "gaya 2D rata".

Kuncinya: **semua bentuk ditulis dalam piksel sheet.** Lebar bahu, tinggi mata, dan panjang jubah dibaca langsung dari gambar. Satu piksel = 0,0019 meter, jadi tingginya 1,79 m. Karena satuannya sama, gambar model bisa dijajarkan dengan sheet dan bedanya langsung kelihatan.

Kalau sheet bertentangan antara satu sudut dan sudut lain, pilih satu dan catat. Contoh: sabuk ada di bawah rompi dari depan, tapi di atas rompi dari belakang. Yang dipakai: di bawah rompi.

### 3.2 Bentuk

- **Jubah, rompi, serban:** irisan melingkar dari atas ke bawah, disambung jadi kulit. Kerah, lubang lengan, dan ujung kain dipotong setelahnya, lalu diberi tebal.
- **Muka:** harus punya bentuk sungguhan, yaitu tulang alis, rongga mata, tulang pipi, hidung, bibir, dagu. Percobaan pertama terlalu mengandalkan garis, hasilnya rata.
- **Tangan:** telapak dan 5 jari digabung jadi satu kulit utuh. Tiap jari punya 3 ruas, plus kuku dan garis lipatan.
- **Celana gelap:** tidak ada di sheet. Ditambahkan karena waktu jubah terangkat, kakinya kelihatan terpotong di dalam.

### 3.3 Garis dan wajah 2D

- Lipatan kain, janggut, dan garis kecil digambar sebagai lapisan 2D, lalu diproyeksikan ke model dari depan, samping, dan belakang. Garisnya menempel di kain dan ikut bergerak.
- Mata, alis, dan mulut adalah **satu gambar per ekspresi**. Ada delapan: biasa, senyum, ketawa, sedih, kaget, marah, mikir, kedip sebelah. Ganti ekspresi berarti ganti gambar, dengan satu kedipan di antaranya, seperti film gambar tangan.
- Garis tepi dibuat dari salinan model yang sedikit digembungkan, berwarna tinta, dan hanya sisi belakangnya yang digambar.

### 3.4 Bayangan muka

Bayangan muka dihitung dari salinan muka yang disederhanakan. Kalau memakai bentuk aslinya, tepinya jadi compang-camping. Warnanya juga lebih muda daripada bayangan leher, supaya muka tidak terlihat kotor.

### 3.5 Tulang

Ada 53 tulang. Selain tulang badan biasa, ada tulang untuk lengan baju dan bagian bawah serban, supaya kain tidak ikut kaku. Bagian bawah serban ikut dada, bukan kepala. Kalau ikut kepala, bahu menembusnya waktu menoleh.

## 4. Gerakan

Ada dua sumber:

1. **Buatan tangan** untuk gerak kecil: nengok, dadah, angguk, geleng, salam, napas, kedip.
2. **Rekaman orang asli (motion capture)** untuk gerak badan penuh: jalan, ngobrol, duduk, lambai, tinju, karate. Sumbernya CMU, bebas dipakai termasuk komersial.

Cara memasang rekaman ke tulang kita:

1. Baca arah tiap tulang di rekaman.
2. Samakan dulu pose diamnya: rekaman mulai dengan tangan terentang, tokoh kita dengan tangan di samping.
3. Salin putarannya ke tulang kita dan sesuaikan panjang langkah dengan panjang kakinya.
4. Turunkan badan sampai kaki terendah menyentuh tanah.
5. Putar supaya rata-rata menghadap depan.

Untuk jalan, dicari satu putaran langkah yang awal dan akhirnya mirip, lalu diulang. Jadi jalannya bisa sepanjang yang dibutuhkan adegan.

**Jubah panjang adalah bagian tersulit.** Kainnya mengikuti tulang kaki, bukan simulasi kain. Yang membantu:
- peralihan antara kaki kiri dan kanan dibuat makin lebar ke arah bawah, supaya kain belakang tidak menembus kain depan;
- simpul sabuk mengikuti gerak jubah, bukan pinggul saja;
- garis tinta di sisi dalam kain ditipiskan dan digambar lebih ke belakang.

## 5. Tempat: padang gembala

### 5.1 Merancangnya seperti panggung

- Tokoh berdiri di titik tengah, di jalan setapak. Bagian tengah dibiarkan kosong untuk bergerak, dan tanahnya datar sampai 5 meter.
- Benda besar membingkai: pohon di kiri, sumur di kanan, tenda dan kandang di belakang, bukit di sekelilingnya.
- Warna tempat dibuat hijau pucat dan pasir, supaya jubah merah bata dan rompi nila menonjol.
- Makin jauh makin pucat dan garisnya makin tipis. Ini yang membuat tempatnya terasa luas.

### 5.2 Membuat bendanya

- **Batu:** titik acak dibungkus jadi bentuk bersudut, lalu tepinya ditumpulkan. Retaknya garis pena kecil.
- **Tembok sumur dan kandang:** ratusan balok batu yang ukurannya diacak sedikit.
- **Pohon dan semak:** daun ditempel satu per satu. Tiap daun mengambil cahaya dari gumpalannya, jadi batas terang-gelapnya berbentuk daun.
- **Garis tinta pada daun:** digeser sedikit ke belakang, supaya hanya muncul di tepi gumpalan dan tidak ramai di tengah.
- **Tanah:** rumput dan jalan setapak dipisah dengan tepi tegas yang bergerigi.

### 5.3 Cahaya

Matahari diam di tempatnya, tidak ikut kamera. Jadi bayangan tetap benar dari sudut mana pun. Bayangan set dihitung sekali saja karena setnya tidak bergerak; bayangan tokoh dihitung untuk setiap gambar.

## 6. Malam

Bentuknya sama persis dengan siang. Yang berubah hanya cara menggambarnya:

1. Semua warna digeser ke biru gelap.
2. Arah cahaya pindah ke bulan, dari belakang kiri, jadi bayangannya jatuh ke arah lain.
3. Langit diganti: biru tua, bintang, dan bulan.
4. Setiap api memberi cahaya hangat dalam **dua tingkat warna datar**, sama seperti aturan bayangan. Inilah yang membuat malamnya tetap terlihat 2D.
5. Api digambar datar dengan tiga warna, dan bentuknya hanya berganti 12 kali per detik supaya terasa seperti gambar tangan.

Ada 11 obor di sepanjang jalan dan satu api unggun di depan tenda.

## 7. Cara mengecek

Setiap perubahan dicek dengan gambar diam yang dijajarkan dalam satu lembar:

- muka dari 9 arah;
- semua ekspresi sekaligus;
- tangan dari dekat di setiap pose;
- gerakan di detik-detik paling ekstrem, dari beberapa arah, **termasuk depan dan belakang**;
- set dari sekeliling, bukan hanya sudut utama.

Kesalahan hampir selalu muncul di sudut yang tidak dicek. Gambar diam tidak bisa menunjukkan sentakan, jadi gerakan tetap harus ditonton di pratinjau.

## 8. Kesalahan dan pelajarannya

| yang terjadi | sebabnya | pelajaran |
|---|---|---|
| Muka rata, hidung aneh | mengandalkan garis, kurang bentuk | muka diberi bentuk dan bayangan sejak awal, cek 9 arah |
| Gaya lukisan memakan waktu lama lalu ditolak | dikerjakan terlalu jauh sebelum ditunjukkan | tunjukkan **satu gambar awal** dulu sebelum mengerjakan semuanya |
| Tangan kaku dan kotak | empat jari digerakkan satu tulang, hanya 2 ruas | tiap jari sendiri, 3 ruas, cek dari dekat |
| Kaki terlihat terpotong waktu menendang | bagian dalam jubah kosong | isi bagian yang bisa terlihat waktu bergerak |
| Kain saling menembus waktu jalan | pembagian kaki kiri dan kanan terlalu tajam | peralihan dibuat lebar di bagian bawah |
| Lari mengangkang | hanya dicek dari samping | cek juga dari depan dan belakang |
| Kendi dan ember selalu gelap | permukaannya menghadap ke dalam | kalau benda selalu gelap, cek arah permukaannya |
| Obor menutupi muka | benda ditaruh tanpa melihat kamera | susun benda bersama sudut kamera, bukan sebelumnya |

## 9. Dari sini ke video

### Yang sudah bisa (sudah dicoba)

Adegan di dalam set bisa langsung disimpan sebagai video tegak 1080x1920. Contoh: dia berjalan malam-malam, 1,5 detik. Di laptop ini 45 gambar selesai dalam 20 detik, jadi video 30 detik kira-kira 6 menit.

Jalankan di Git Bash, dari folder `penggembala-3d`:

```bash
mkdir -p hasil/adegan; a=(); for i in $(seq 0 44); do t=$(awk "BEGIN{print 1+$i/30}"); a+=("potret('biasa',{latar:1,malam:1,t:$t,aksi:'jalan',detik:$t,ikut:470,yaw:28,pitch:3,k:1.05,persp:6,ink:2.6})"); done
PAGE=rekam.html URLX="&padang&ss=2" python shoot.py 1080 1920 hasil/adegan/ "${a[@]}"
ffmpeg -y -v error -framerate 30 -i hasil/adegan/%d.png -vf "scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 14 -colorspace bt709 -color_primaries bt709 -color_trc bt709 hasil/adegan.mp4
```

Arti angkanya: `yaw` putar kamera, `pitch` naik-turun, `k` besar tokoh di layar, `persp` jarak kamera dalam meter, `ikut` tinggi titik yang diikuti kamera, `malam` 0 atau 1, `t` waktu untuk api, `aksi` dan `detik` gerakan apa dan di detik ke berapa.

Dalam percobaan itu, obor lewat tepat di depan mukanya. Gambar tegak sempit, jadi benda di depan cepat menutupi tokoh.

### Yang belum ada

Diperbarui 2026-12-28. Naskah adegan, mulut bicara, memegang benda, dua tokoh, domba, dan anjing sudah ada; caranya di [penggembala-3d/README.md](penggembala-3d/README.md), bagian Adegan. Sisanya:

1. **Arah mata.** Kepala sudah bisa menoleh ke seseorang, tapi bola matanya belum melirik.
2. **Angin.** Rumput, daun, dan kain belum bergerak sendiri.
3. **Suara.** Narasi, musik, dan efek belum disentuh.


## 10. Resep untuk yang berikutnya

**Tokoh baru**
1. Sheet: muka dari dekat, depan, samping, belakang.
2. Ukur dalam piksel, buat bentuknya. Kerangka, tangan, kaki, dan gerakan dipakai lagi.
3. Tunjukkan satu gambar muka. Tunggu komentar.
4. Baru lanjutkan ekspresi, baju, dan cek 9 arah.

Contoh tanpa sheet: `perempuan.py` dan `musafir.py`. Keduanya mengambil bagian yang sama dari `build.py`.

**Tempat baru**
1. Tentukan adegannya dulu: tokoh di mana, kamera dari mana.
2. Susun benda besar sebagai bingkai, kosongkan bagian tengah.
3. Tunjukkan satu gambar awal.
4. Rapikan, lalu cek siang, malam, dan sekeliling. Batu, kayu, daun, api, dan malam bisa dipakai lagi.

**Gerakan yang menyentuh benda** (minum, berlutut, memegang)
1. Tulis satu fungsi di `penggembala-3d/gerakan.py`: pinggul dulu, dada dan kepala menyusul sedikit, lalu tempat kaki dan tangan bertumpu. Contoh lengkapnya `minum()`.
2. Jalankan, lalu cek gambar diam tiap setengah detik dari samping dan depan. Lihat tangan dan muka dari dekat.
3. Baca angka yang dicetak: jangkauan yang kurang dan putaran yang terlalu cepat.
4. Daftarkan di `www/gerak.js` dan beri nama tombol di `www/pratinjau.html`.

**Gerakan baru dari rekaman** (jalan, lari, ngobrol)
1. Cari rekamannya di CMU. Catat nama dan sumbernya.
2. Pasang, lalu cek dari samping, depan, dan belakang.
3. Tonton di pratinjau.

## 11. Peta file (`penggembala-3d/`)

| file | isinya |
|---|---|
| `build.py` | bentuk, tulang, dan baju tokoh |
| `art.py` | garis lipatan, janggut, dan semua wajah |
| `rekaman.py`, `rekaman-cmu/` | memindahkan rekaman gerak ke tulang kita |
| `padang.py` | semua benda di padang, termasuk obor |
| `www/view.js` | aturan gambar tokoh |
| `www/latar.js` | aturan gambar tempat, langit, malam, api |
| `www/gerak.js` | ekspresi, gerakan, pose tangan |
| `www/pratinjau.html` | halaman untuk melihat |
| `www/rekam.html`, `shoot.py` | menyimpan gambar untuk video |
| `cek/` | alat cek: muka, ekspresi, tangan, gerakan, set |

`www/kendali.js` dan `langkah.py` hanya untuk percobaan WASD. Tidak dibutuhkan untuk video dan boleh diabaikan. Satu bagian yang mungkin berguna: gerak lari di `langkah.py`, tapi itu buatan tangan. Untuk video lebih baik memakai rekaman lari asli.

## 12. Kredit

Kalau video memakai gerakan dari rekaman (jalan, ngobrol, duduk, lambai, tinju, karate), tulis di deskripsi: "Motion data from mocap.cs.cmu.edu".
