# Penggembala 3D

Karakter pertama: penggembala muda. Acuannya `../character-sheets/penggembala.png`.
Dimodel di Blender, digambar di Three.js.

## Hasil (`hasil/`, semua digambar Three.js)

- `penggembala_banding.webp`: sheet di atas, model 3D di bawah
- `penggembala_muka.webp`: muka dari 9 arah
- `penggembala_putar.mp4`: berputar satu kali, 1080x1920, 30 fps, 6 detik
- `ekspresi_gerak.mp4`: semua ekspresi dan gerakan, 1080x1920, 30 fps, 27,5 detik
- `penggembala_lembar.webp`: model saja, susunan seperti sheet

## Pratinjau yang bisa diklik

`python -m http.server 5188 --bind 127.0.0.1 --directory www`, lalu buka http://localhost:5188/pratinjau.html. Seret untuk memutar, scroll untuk mendekat.

## Perintah (Git Bash, dari folder ini)

| perintah | hasil | waktu |
|---|---|---|
| `bash run.sh hasil/lembar_mentah.png` | model, lapisan gambar, dan gambar empat arah | sekitar 30 detik |
| `python final.py lembar` | lembar dan gambar banding | beberapa detik |
| `python shoot.py 1080 1920 hasil/frames/ turn 180 && python final.py video` | video berputar | sekitar 25 detik |
| `PAGE=rekam.html python shoot.py 1080 1920 hasil/tampil/ tampil 825` | gambar-gambar untuk video ekspresi dan gerak | beberapa menit |
| `bash cek/ekspresi.sh <gambar.png> <folder sementara>/` | semua ekspresi dan gerakan dalam satu gambar | 5 detik |
| `bash cek/muka.sh hasil/penggembala_muka.png <folder sementara>/` | muka dari 9 arah | 5 detik |
| `bash cek/cek.sh "$PWD/hasil/lembar_mentah.png" <folder>` | potongan dekat, sheet di atas dan model di bawah | beberapa detik |

## File

- `build.py`: semua bentuk, ditulis dalam piksel sheet (penjelasan di atas file). Menyimpan `penggembala.blend` dan `www/penggembala.glb`.
- `art.py`: lapisan 2D (garis lipatan, janggut, wajah) ke `www/art/`. Diproyeksikan ke model dari depan, samping, belakang, jadi ikut bergerak bersama kain.
- `www/view.js`: warna rata, bayangan tegas, garis tinta. `draw([{yaw, pitch, roll, k, on, at, ink, persp}])` menggambar satu sudut.
- `www/gerak.js`: ekspresi (`MUKA`) dan gerakan (`AKSI`) sebagai fungsi waktu, dipakai oleh `pratinjau.html` dan `rekam.html`.
- `cek/`: alat cek (gambar diam dari banyak arah). Jalankan dari folder ini.

## Cara kerja wajah

- `relief()` di `build.py` membentuk alis, rongga mata, tulang pipi, hidung, bibir, dan dagu.
- Bayangan muka dihitung dari salinan bentuk yang disederhanakan (`_sn`), supaya tepinya bersih. Warnanya (174, 99, 54), lebih muda dari bayangan leher.
- Mata, alis, dan mulut adalah satu gambar per ekspresi. Daftarnya `FACES` di `art.py`, satu baris per ekspresi. `muka('senyum')` di halaman menggantinya, dengan satu kedipan di antaranya.
- Dagu ikut turun saat mulut terbuka (`uDagu` di `view.js`).

## Tulang

53 tulang (nama Indonesia, misalnya `lengan_atas_R`, `paha_L`, `kepala_tulang`). R = kanan dia. `kain_lengan` menggerakkan lengan baju terpisah dari tangan. Bagian bawah serban ikut bahu, bukan kepala.

Gerakan buatan tangan: nengok, dadah, angguk, geleng, salam.

## Gerakan dari rekaman orang asli (motion capture)

`python rekaman.py 14_01 tinju` memindahkan rekaman CMU ke tulang kita dan menyimpan `www/gerak/tinju.json`. Tanpa detik awal, dicari 9 detik yang paling ramai. Lalu daftarkan di `www/gerak.js`: satu baris di daftar `rekam(...)` (nama, ekspresi, pose tangan), dan beri nama tombol di `pratinjau.html`.
Sudah terpasang: tinju (14_01), karate_tendang (135_04), karate_putar (135_07), karate_pukul (135_09), karate_tangkis (135_10).
Dari salinan CMU berformat BVH (github.com/una-dinosauria/cmu-mocap, disimpan di `rekaman-cmu/`): jalan (07_04), ngobrol (18_08), duduk (82_05), lambai_asli (111_37).
Perintah persisnya: `python rekaman.py 07_04 jalan 0 99 4` (angka terakhir = berapa kali satu putaran langkah diulang), `python rekaman.py 18_08 ngobrol 7.6 6.4`, `python rekaman.py 82_05 duduk 0 99`, `python rekaman.py 111_37 lambai_asli 0 99`.
Cek gambar diam: `bash cek/cekgerak.sh keluar.png folder_sementara/ "jalan,1.2,35" ...` (nama, detik, arah kamera).
Celana gelap (`celana_*`) hanya terlihat saat jubah terangkat.
Rekaman dibaca dari `rekaman-cmu/` (.bvh, atau .asf dan .amc). Kalau dipakai di video, tulis kredit: "Motion data from mocap.cs.cmu.edu".

## Yang diketahui belum pas

- Sheet bertentangan: sabuk di bawah rompi (depan, samping) tapi di atas rompi (belakang). Dipakai yang di bawah rompi.
- Dari samping, tunik di depan rompi terlihat lebih tipis daripada di sheet, dan ekor serban lebih ramping.
- Ujung rambut lebih kaku daripada ikal di sheet.
- Saat pinggul bergerak jauh, ujung tali sabuk bisa menembus tunik (tali ikut tulang pinggul saja).

## Tangan

Satu kulit utuh dari `hand_shapes()` di `build.py`, 5 jari dengan 3 ruas (`telunjuk1_R` sampai `jempol3_L`). Pose ada di `TANGAN` di `www/gerak.js`: santai, buka, kepal, dada. Pose baru = satu baris.
`bash cek/tangan.sh <gambar.png> <folder sementara>/` menggambar tangan dari dekat di semua gerakan. Cek ini setiap menambah gerakan.

## Adegan: beberapa tokoh, hewan, benda, dan kamera

Buka `http://localhost:5188/adegan.html?cerita=contoh`. Satu adegan = satu file di `www/cerita/`. Contohnya `contoh.js` (roti untuk musafir, 28 detik, dikarang hanya untuk uji coba).

- `www/adegan.js` membaca naskah: detik ke berapa, siapa, melakukan apa. Daftar perintahnya ada di atas file itu: `jalan`, `hadap`, `lihat`, `muka`, `aksi`, `bicara`, `lengan`, `makan`, `kibas`, `melet`, `serah`, `taruh`. Kamera diatur di daftar `kamera`.
- Gambar hanya bergantung pada detiknya, jadi halaman dan video sama persis.
- `potong: 0.8` pada kamera membuang benda yang berdiri lebih dari 0,8 meter di depan tokoh. Dipakai untuk gambar dekat, supaya obor tidak menutupi muka.
- Cek gambar diam: `bash cek/adegan.sh keluar.png folder/ contoh 1 5 9.5`.
- Menyimpan gambar untuk video: `PAGE=adegan.html URLX="&cerita=contoh&tokoh=penggembala&ss=2" python shoot.py 1080 1920 folder/ adegan 0 28 30`. `tokoh` = tokoh pertama di naskah.

**Bicara.** `mulut.py` menggambar 7 bentuk mulut dalam 3 suasana untuk tiap tokoh. `g.bicara('teks', t)` di `gerak.js` membaca teks Indonesia huruf demi huruf; angka ketiga = lama rekaman suara, supaya pas dengan narasi. Dagu ikut turun. Cek: `bash cek/mulut.sh keluar.png folder/ musafir`.

**Benda.** Tongkat, kendi, roti, mangkuk: modelnya di `hewan.py` (`benda()`), cara memegangnya di tabel `BENDA` di `www/hewan.js`. Lengan yang terus memegang: `tongkat_R/L`, `bawa_R/L` dari `gerakan.py`. Memberi dan menerima: `beri` dan `terima`, jarak kedua orang sekitar 1,1 meter. Benda pipih terletak di jari yang lurus dengan jempol di atas (pose `piring`); jari yang menekuk menembus bendanya dan langsung terlihat aneh. Tangan penerima masuk dari bawah, sekitar 3 cm lebih rendah.

**Hewan.** `blender ... --python hewan.py -- domba` (atau `anjing`, `benda`), beberapa detik. Tulangnya bernama sama, jadi `www/hewan.js` menggerakkan keduanya: diam, jalan, makan, menoleh, mengibas ekor, menjulurkan lidah. Hewan kaki empat baru = satu fungsi bentuk lagi. Cek: `bash cek/hewan.sh keluar.png folder/ "hewan('domba',{t:1},{yaw:35})"`.

## Gerakan buatan sendiri dengan titik kunci

`python gerakan.py minum` membuat `www/gerak/minum.json` (berlutut, menciduk air, minum, usap mulut, berdiri; 11,2 detik).

- Satu gerakan = satu fungsi di `gerakan.py`: kurva pinggul, perut, dada, dan kepala; tempat kaki berdiri; dan daftar tempat tangan bertumpu (tanah, lutut, mulut, atau menggantung). Lutut dan siku dihitung sendiri.
- Pose jari per detik ada di `s.jari`, mata terpejam di `s.merem`.
- Cocok untuk adegan yang menyentuh benda. Untuk jalan, lari, dan ngobrol tetap lebih baik rekaman orang asli.
- Skrip mencetak putaran tercepat tiap tulang dan jangkauan yang kurang. Di atas kira-kira 600 derajat per detik biasanya terlihat tersentak.

## Set: padang gembala

- `padang.py` membuat set di Blender (sekitar 8 detik): `blender -b --factory-startup --python-exit-code 1 --python padang.py` menghasilkan `padang.blend` dan `www/padang.glb`. Satuannya meter: x kanan, y atas, z ke arah kamera. Dia berdiri di 0, 0, 0.
- Isinya: pohon zaitun, sumur dengan ember, palung air, kendi, kandang batu dengan pagar, tenda, tempat api, batu, semak, rumput, jalan setapak, tiga lapis bukit, awan.
- `www/latar.js` menggambarnya (Three.js) dengan aturan yang sama seperti tokohnya: warna rata, satu bayangan tegas, garis tinta. Warna ada di tabel `W`. Matahari diam di set (`surya`), jadi bayangan tidak ikut kamera.
- Pakai: `await pasang('./padang.glb')`, lalu `draw([{..., latar: 1, persp: 9}])`.
- Cek gambar diam: `bash cek/cekpadang.sh keluar.png folder_sementara/ "yaw:12" "yaw:-35"`.
- Tempat benda diatur di `SUMUR`, `POHON`, `TENDA`, `KANDANG`. Tanah datar sampai 5 meter dari tengah, supaya gerakan rekaman tidak melayang.

## Digerakkan dengan keyboard

- Di `pratinjau.html`: WASD atau panah = jalan, Shift = lari, Spasi = lompat, geser mouse = putar kamera. Tombol pertama membuka set dan menyembunyikan menu.
- `www/kendali.js`: tempat, arah, kecepatan, lompat, tabrakan, dan jarak kamera. Angka utamanya ada di atas file: `JALAN`, `LARI`, `LOMPAT`, `G`, `BATAS`.
- `langkah.py` membuat `www/gerak/langkah.json`: satu putaran jalan (rekaman CMU 07_04), satu putaran lari dan pose lompat (dibuat tangan dari sudut sendi, bukan rekaman). Cek gambar diam: `bash cek/ceklangkah.sh keluar.png folder_sementara/`.
- `padang.py` juga menulis `www/padang.json`: benda yang tidak bisa ditembus. Rumus tanah `H()` di `padang.py` harus sama dengan `tinggiTanah()` di `kendali.js`.

## Obor dan malam

- Obor ada di `padang.py` (daftar `z, sisi` di bagian torches). Tempat apinya ditulis ke `www/padang.json` sebagai `api` (paling banyak 12, lihat `NA` di `view.js`).
- `www/latar.js`: `malam(true)` menyalakan malam pelan-pelan, api menyala satu per satu. Untuk gambar atau video: `draw([{..., latar: 1, malam: 1, t: detik}])`; `t` mengatur bentuk api, jadi hasilnya selalu sama.
- Cahaya api jatuh dalam dua tingkat warna datar, sama seperti bayangan (`malam()` di `view.js`). Api belum membuat bayangan; bayangan malam datang dari bulan.
- Di `pratinjau.html`: tombol Malam atau huruf N.

## Tokoh kedua: perempuan berhijab

Warga desa, orang biasa, didesain tanpa gambar acuan.

- `perempuan.py` (Blender, sekitar 20-35 detik): muka, hijab, ciput, gamis, dan pita baru. Alat bentuk, tangan, kaki, tulang, dan pembagian bobot diambil langsung dari `build.py`, jadi mengubah judul bagian (`# --- ...`) di `build.py` bisa merusaknya. Hasil: `perempuan.blend`, `www/perempuan.glb`.
- `art_perempuan.py`: lipatan dan semua wajahnya, ke `www/art-perempuan/`. Memakai alat dari `art.py`.
- Halaman: `pratinjau.html?tokoh=perempuan`, atau tombol Tokoh. Beberapa tokoh sekaligus: lihat bagian Adegan.
- Tingginya 0,93 kali penggembala (`UKURAN` di `www/view.js`). Angka `on` di `draw()` tetap menunjuk bagian tubuh yang sama.
- Semua ekspresi dan gerakan penggembala bisa dipakai.
- Cek: `bash cek/tokoh.sh perempuan keluar.png folder/`, `bash cek/muka.sh keluar.png folder/ perempuan`, dan `TOKOH=perempuan bash cek/ekspresi.sh keluar.png folder/` (juga untuk `cekgerak.sh` dan `tangan.sh`).
- Bahu hijab ikut lengan sebagian, supaya lengan baju tidak menembusnya.

## Tokoh ketiga: musafir

Laki-laki sekitar 40 tahun, orang biasa, didesain tanpa gambar acuan (2026-12-28).

- `musafir.py` (sekitar 30 detik): muka, janggut, sorban lilit, jubah luar panjang, sabuk kain, tas selempang, dan sepatu bot tertutup. Tangan dan tulang diambil dari `build.py` lewat `bagian()`, jadi mengubah judul bagian di `build.py` bisa merusaknya.
- `art_musafir.py`: lipatan, janggut di pipi, garis usia, dan semua wajah, ke `www/art-musafir/`. Fungsi wajahnya disalin dari `art.py` dengan beberapa kata diganti.
- Bangun model dan gambar sekaligus: `bash cek/bangun.sh musafir`.
- Semua ekspresi dan gerakan penggembala bisa dipakai. Sepatunya belum bisa dilepas atau dipegang.

## Set kedua: gurun dan sumur tua

- `gurun.py` (sekitar 15 detik) menghasilkan `gurun.blend`, `www/gurun.glb`, `www/gurun.json`. Alatnya diambil dari `padang.py`. Rumus tanahnya sama, jadi `kendali.js` tetap berlaku.
- Isinya: tebing batu berlapis, pohon akasia, sumur dengan bibir rusak, tanah basah, tempat api dengan bekal, semak duri, garis pasir, gunung datar di kejauhan.
- Sumurnya sungguh dalam: batu pijakan di dinding belakang, air di -3 meter, batunya makin gelap ke bawah.
- Warna, arah matahari, langit, dan bulan tiap tempat ada di tabel `TEMPAT` di `www/latar.js`. Tempat baru = satu baris di sana, plus file `.glb` dan `.json` dengan nama yang sama.
- Cek: `SET=gurun TOKOH=musafir bash cek/cekpadang.sh keluar.png folder/ "yaw:12" "yaw:-35"`. Halaman: `pratinjau.html?tokoh=musafir&tempat=gurun`.
- Belum pas: kamera yang terlalu dekat ke dinding dalam sumur memotong batunya.

## Tokoh keempat: Imam As-Sarakhsi

Ulama abad ke-5 Hijriah, bukan nabi. Rupa dan pakaiannya rekaan kita. Diukur dari `../character-sheets/sarakhsi.png`. Selalu gambar dengan `gaya=halus`.

- `sarakhsi.py` dan `art_sarakhsi.py`, dibangun dengan `bash cek/bangun.sh sarakhsi` (sekitar 40 detik). Tangan, kaki, sandal, dan tulang dari `build.py`, jadi semua gerakan bisa dipakai.
- Satuan: 1 satuan badan = 0,9 piksel sheet, telapak kaki di 975. Titik di `art_sarakhsi.py` ditulis langsung dalam piksel sheet.
- Kepalanya lebih besar daripada tokoh lain. Kepala dibuat dalam satuan biasa, lalu dibesarkan 1,38 kali oleh `besar()`. Tabel `KEPALA` di `view.js` harus sama dengan angka di `besar()`.
- Warna berakhiran `_s` dan `_t` di `view.js` diambil langsung dari sheet.
- Bandingkan dengan sheet: `bash cek/banding_sheet.sh keluar.png folder/`. Hasilnya: `hasil/sarakhsi_banding.webp` dan `hasil/sarakhsi.webp`.
- Ekspresi: selain yang lama, ada `tenang`, `lelah`, `lirih`. Mulut bicara dibuat dengan `python mulut.py sarakhsi`. Cek dari dekat: `URLX2="&gaya=halus" bash cek/wajah.sh keluar.png folder/ sarakhsi tenang lelah lirih`.

## Tokoh kelima sampai ketujuh: tiga murid

`murid_1` tertua (sorban putih, jubah hijau), `murid_2` kekar (topi runcing, jubah merah bata), `murid_3` termuda (peci, tas kertas). Diukur dari `../character-sheets/murid_1.png` sampai `murid_3.png`. Jumlah, rupa, dan pakaian mereka rekaan kita.

- Satu tokoh = satu file angka: `murid_1.py`, `murid_2.py`, `murid_3.py`. Alat bersamanya di `alat_orang.py`: jubah, lengan, kepala, rambut, sorban, topi, celana, sepatu. Bangun: `bash cek/bangun.sh murid_1` (sekitar 10 detik).
- Lipatan, janggut, dan wajah ketiganya di `art_murid.py`, satu blok angka per orang. Mulut bicara: `python mulut.py murid_1`.
- `KEP` di file murid harus sama dengan `KEPALA` di `www/view.js`.
- Bersama guru dalam satu gambar: `adegan.html?cerita=berempat&tokoh=sarakhsi&gaya=halus`. Gambar: `hasil/tiga_murid.webp`.
- Bangun berikutnya cepat karena bentuk tangan dan sepatu disimpan di folder sementara Windows; dibuat ulang sendiri kalau `build.py` berubah.

## Tempat untuk kisah sumur

Tiga tempat, hanya untuk gaya halus. Alat bersamanya di `alat_set.py`. Tiap tempat dibangun dalam beberapa detik: `blender -b --factory-startup --python-exit-code 1 --python sumur.py`.

| file | hasil | isinya |
|---|---|---|
| `sumur.py` | `www/sumur.glb` | bibir sumur dan sekitarnya; juga melihat ke atas dari dasar |
| `sumur.py -- potong` | `www/sumur_potong.glb` | tanah dibelah di z = 0: guru di bawah, murid di atas. Pakai ini juga untuk semua gambar di dasar sumur dari depan, karena tidak ada batu di depan kamera |
| `fergana.py` | `www/fergana.glb` | halaman rumah dengan serambi kayu, permadani, dan gerbang di kiri |
| `meja.py` | `www/meja.glb` | meja masa kini dengan kitab terbuka. Tulisannya hanya goresan, bukan kata |

- Dasar sumur di y = -4,2, lebar 2,8 meter; mulutnya 1,7 meter. Tokoh di dasar: `di: [x, z, -4.18]` (angka ketiga = tinggi lantai).
- Warna, matahari, dan langit: tabel `TEMPAT` di `www/latar.js`. Bahan `cahaya` = berkas cahaya, `gaib` = dinding tak terlihat yang menahan matahari.
- Adegan percobaan: `adegan.html?cerita=sumur_belah&gaya=halus`, juga `sumur_atas` dan `fergana`. Gambar: `hasil/tiga_tempat.webp`, `hasil/sumur_belah.webp`.
- Bentuk sumur, sekitarnya, dan rumah amir rekaan kita. Menara bata di kejauhan meniru menara Uzgend; tahun berdirinya diperdebatkan.

## Benda untuk kisah sumur

`benda_kitab.py` (sekitar 16 detik) menghasilkan `www/kitab.glb`. Daftar dan cara memegangnya di tabel `BENDA` di `www/hewan.js`.

- Menulis: `kertas`, `kertas_tulis`, `papan_tulis`, `pena`, `tinta`. Kertas yang menumpuk: `tumpukan_tipis`, `tumpukan_sedang`, `tumpukan_tinggi`.
- Kitab: `kitab`, `kitab_terbuka`, `kitab_belasan` (14 jilid dalam dua tumpukan). Lainnya: `gulungan_tali`, `tali_turun` (4,6 meter, 0 = ujung atas), `lampu_minyak`.
- Menaruh benda dalam adegan: `di: [x, z, tinggi, putar derajat]`. Memegang: `tangan: ['m1', 'R']`. Untuk pena ada pose jari sendiri, `pena` di `TANGAN` (`www/gerak.js`).
- Tulisannya hanya goresan, bukan kata.
- Lampu di dasar sumur menyala saat malam. Terangnya: angka terakhir baris `simpan_set` di `sumur.py`.
- Lihat semuanya: `adegan.html?cerita=benda&gaya=halus`. Gambar: `hasil/benda_kitab.webp`.

## Gerakan untuk kisah sumur

`python gerakan.py mengajar menulis mendengar menunduk`, beberapa detik. Semuanya berulang tanpa putus.

- `mengajar`: duduk bersila, tangan membuka dan kembali ke lutut. `menulis`: papan di pangkuan (tangan kiri), pena menulis dari kanan ke kiri, sesekali dicelup. `mendengar`: duduk, mengangguk. `menunduk`: berlutut di bibir sumur, melihat ke bawah.
- Tambahan untuk video: `menatap` (duduk, muka terangkat), `menadah` (melihat tangan kosong, lalu ke atas), `naik` (dada di bibir sumur, ditolong keluar), `ulur` (berlutut, menarik orang dari sumur).
- Tokoh `amir` (`amir.py`) hanya untuk dilihat dari belakang atau samping: tidak punya mulut bicara.
- Perintah naskah baru di `www/adegan.js`: `[t, siapa, 'pindah', [x, z, tinggi, hadap]]` memindahkan orang seketika untuk potongan gambar baru, `[t, benda, 'ada', true|false]`, `[t, siapa, 'bicara', teks, lama]`, dan `malam: 0|1` pada kamera.
- Di naskah adegan: `[0, 'm1', 'sikap', 'menulis', 8.5]`. Angka terakhir = mulai dari detik ke berapa, supaya dua orang tidak bergerak bersamaan.
- Saat bersila, bagian bawah jubah, kaki, dan sepatu diganti bentuk pangkuan dari `pangku.py`. Hanya guru dan tiga murid yang punya. Tokoh baru: panggil `belah()` dan `pangku()` sebelum `selesai()`.
- Tempat wadah tinta untuk murid yang menulis: 27 cm ke kanannya dan 27 cm di depannya.
- `shalat`: satu rakaat, 32 detik, tidak berulang mulus. Mengikuti cara mazhab Hanafi karena beliau ulama Hanafi: tangan ke telinga, bersedekap di bawah pusar, tanpa mengangkat tangan saat rukuk. **Wajib dicek ustadz sebelum tayang.** Sandal disembunyikan (`copot`). Mulai detik: takbir 1,2; bersedekap 3; rukuk 8; iktidal 12; sujud 14,6; duduk 20,6; sujud kedua 23,6; berdiri 27,4. Adegan: `shalat`. Gambar: `hasil/shalat.webp`.
- Mata turun ke kertas atau ke tempat sujud lewat `pandang` di berkas gerakan (wajah `baca`), hanya saat wajahnya biasa atau tenang.
- Belum ada: keluar dari sumur.
- Gambar: `hasil/gerakan_sumur.webp`. Adegan: `sumur_belah` dan `sumur_atas`.

## Gaya halus 

Lebih mirip Ghibli, garis tokoh lebih tipis. Tambahkan `&gaya=halus` pada alamat halaman, atau pilih di baris Gaya di `pratinjau.html`. Tanpa itu tampilan lama tidak berubah.

- `view.js`: garis 0,65 kali tebalnya (`&tebal=0.4` untuk mencoba angka lain) dan berwarna gelap dari warna bendanya, bayangan lebih muda.
- `latar.js`: sapuan kuas, tepi bayangan lembut, awan besar, tanpa garis pada daun, rumput, dan bukit. Warnanya di tabel `LUKIS`; baru ada untuk padang, belum untuk gurun. Malam belum dicek.
- Perbandingan: `hasil/coba_gaya_ghibli.webp`.

## Tempat yang "ramai" (2026-12-29)

- `sumur.py -- potong ramai` membuat `www/sumur_ramai.glb`; `sumur.py -- ramai` membuat `www/sumur_mulut.glb`; `istana.py` membuat `www/istana.glb`.
- Pengaturan per tempat ada di `TEMPAT` di `www/latar.js`: `angin` (daun, rumput, kain bergoyang), `kain` (tinggi atas kain dan kekuatannya), `melayang` (debu, daun jatuh, kunang-kunang, kupu-kupu, percikan api), `apiSiang` (api menyala siang hari), `rApi` (jangkauan cahaya api).

## Tokoh kerajaan

Dibuat tanpa character sheet, dari ciri-ciri di `../character-sheets/PROMPT-RAJA.md`. Rupa, pakaian, dan tempat rekaan kita. Selalu pakai `gaya=halus`. Halaman daftar: `http://localhost:5188/raja.html`. Gambar: `hasil/tokoh_raja.webp`, `hasil/tempat_raja.webp`.

**Tokoh:** `pemuda`, `raja`, `pembesar` (orang dekat raja), `pertapa` (ahli ibadah), `tentara`. Bangun: `bash cek/bangun.sh raja`, lalu `python mulut.py raja`.
- Bentuk di `<nama>.py`, alat bersamanya di `alat_raja.py`. Lipatan, wajah, dan mulut di `orang_raja.py`; `art_murid.py` dan `mulut.py` membacanya. `KEP` harus sama di `<nama>.py`, `orang_raja.py`, dan `KEPALA` di `www/view.js`.
- Wajah baru `buta` (mata keruh), untuk orang dekat raja sebelum sembuh.
- `BOBOT` di `alat_orang.py`: bagian yang bobot tulangnya diatur sendiri.

**Tempat** (Blender, 5 sampai 35 detik): `gunung.py`, `laut.py`, `lapangan.py`.
- `gunung`: bibir tebing 1,1 meter di depan titik 0. `laut`: geladak di y = -0,10; pantai mulai x = 30, pakai `di: [31.6, 0, .16]`. `lapangan`: pemuda di `[0, .30, .36]`, raja di sekitar z = 7,6, parit api di z = 34 (orang berdiri di z = 35,9, tinggi 0,47).
- Orang banyak di `lapangan` adalah 569 salinan ringan yang tidak bergerak. Jangan didekati kamera; taruh tokoh sungguhan di depannya.
- Pengaturan baru di `TEMPAT`: `ombak`, `awan` (warna awan), hujan (`melayang` j 5).

**Benda** (`benda_raja.py`, `www/panahan.glb`): `busur`, `busur_tarik` (dengan panah), `panah`, `tempat_panah`, `tali_ikat`, `topi_jatuh`.

**Gerakan** (`gerakan.py`): `di_takhta` (raja di `[0, -6.78, .66]` di istana), `berdoa`, `memanah` (tarikan penuh detik 2,8 sampai 8, setelah itu mengulang; mulai dengan angka 3), `terikat`, dan lengan `tunjuk_R/L`.

**Kamera** (`www/adegan.js`): `getar` (gempa, meter) dan `ayun` (kapal oleng, derajat).

**Belum ada:** gerbang istana menutup, batu runtuh, kapal terbalik, orang banyak mengangkat kepala, burung terbang.


## Adegan seperti 2D, pindah adegan 3D (uji coba)

Saat adegan berjalan gambarnya rata seperti kartun; saat pindah adegan kamera terbang menembus ruang. Contoh: `adegan.html?cerita=datar_coba&tokoh=murid_3&gaya=halus`, gambar `hasil/datar_coba.webp`.
- Rata: kamera `jarak: 40` dan yaw lurus (0, 90, 180), `pitch` 3 sampai 6, `potong` supaya tembok di depan tidak menutupi.
- Terbang: `{ terbang: 1, ...gambarPertama, lewat: { jarak: 3.4 }, ke: gambarKedua }`, sekitar 1,2 detik. `lewat.jarak` harus lebih kecil dari jarak ke tembok.
- `pose: 12` di naskah: pose orang berganti 12 kali per detik, kamera tetap mulus.

## Raja baru di mesin adegan: `raja2` (2026-12-30)

The full king: head from `raja/penuh.py`, body measured from `character-sheets/raja.png`. Build: `python raja/badan.py`, then `blender -b --factory-startup --python-exit-code 1 --python raja2.py`. Output: `www/raja2.glb`. Use him in a scene with `tokoh: 'raja2'`; the old `raja` is unchanged.

- Same bones as everybody, so all movements work. Arms and feet stand further out; arms and hands are larger.
- No face pictures. `view.js` moves lids, brows and mouth through the corner attribute `_pos2`; the expressions are numbers in `RAUT`.
- Boots are drawn as if 20 cm further away, so they do not come through the robe.
- Mesh names that end in `_tepi` are outline only, but only with a `_raja_s` colour (the soldier has a real `topi_tepi`).
- Do not run `penuh.py` and `badan.py` at the same time: both write `www/kepala/`.

Example scene: `www/cerita/raja_baru.js`, pictures `hasil/raja_di_istana.webp`.

## Kepala Raja, 3D penuh (2026-12-30)

`python raja/penuh.py` builds the head and shoulders as one real 3D model with one face, the same from every side. It takes its sizes from `raja/bentuk.py` (next section). No textures: every colour is a flat shape cut out of the surface (`potong`), every wrinkle, tuft and fold is a 3D stroke (`garis3`). The borders of skin, beard and grey streak are traced from the sheet as polygons. Lids, eyeballs, brows, nose, mouth, ears, hair, crown and collar are shapes of their own. Output: `www/raja3d/`. The version with textures taken from the drawing looked low quality.

`www/raja3d.html` shows it: drag to turn, buttons for turning, blinking, brows, talking and looking sideways. In scripts: `draw(yaw, pitch, {kedip, alis, mulut, lirik})`.

Not done yet: body, expressions, use in the scene engine (it needs bones for lids, brows and mouth there). About 540996 triangles, so make it lighter before five people share a scene.

## Kepala Raja dengan tiga gambar bergantian (2026-12-30): DIGANTI

It glitches while turning: three drawings change places at 26 and 68 degrees. Only the measuring part is still used.

The head is real 3D, but its outline and its surface come straight from `character-sheets/raja-muka.png`.

1. `python raja/pisah.py` splits the three views into parts (`raja/bagian.npz`). The seeds are placed by hand; the borders follow the ink.
2. `python raja/bentuk.py` builds the parts: width per row from the front view, depth per row from the side view. At the three-quarter angle every part is shifted sideways a little, because the drawn three-quarter view is not an exact turn of the other two. Output: `www/kepala/`.
3. `www/kepala.html` shows it with a slider. `draw(degrees)` turns the head. The drawing used on the surface changes at 26 and 68 degrees.

Comparison: `hasil/raja_kepala_banding.webp`. Best angles: 0 to 40 and 80 to 90 degrees. Between 45 and 75 degrees the nose and the far side are still untidy, so turn through those quickly.

Not done yet: body, expressions, use in the scene engine.

