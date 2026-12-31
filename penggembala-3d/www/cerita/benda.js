// Everything the students use, laid out by the well, and in the hand. To judge the things; not a scene of the story.   adegan.html?cerita=benda&tokoh=murid_1&gaya=halus
export default {
  judul: 'Benda di bibir sumur', tempat: 'sumur', malam: 0, lama: 20,
  orang: { m1: { tokoh: 'murid_1', di: [-1.9, .55], hadap: 25 }, m2: { tokoh: 'murid_2', di: [1.75, .35], hadap: -20 } },
  hewan: {},
  benda: {
    belasan: { jenis: 'kitab_belasan', di: [-.60, 1.70, 0, 6] }, buka: { jenis: 'kitab_terbuka', di: [.02, 2.12, 0, -4] }, satu: { jenis: 'kitab', di: [.42, 1.78, 0, 20] }, tipis: { jenis: 'tumpukan_tipis', di: [.40, 2.22, 0, -8] }, sedang: { jenis: 'tumpukan_sedang', di: [.74, 2.0, 0, 5] }, tinggi: { jenis: 'tumpukan_tinggi', di: [1.0, 1.72, 0, -6] },
    tinta: { jenis: 'tinta', di: [.10, 1.80, 0, 0] }, pena1: { jenis: 'pena', di: [.62, 2.36, .001, 28] }, kosong: { jenis: 'kertas', di: [-.32, 2.30, .004, 14] }, lampu: { jenis: 'lampu_minyak', di: [-.12, 1.62, 0, -30] }, gulung: { jenis: 'gulungan_tali', di: [-1.02, 2.12] },
    papan: { jenis: 'papan_tulis', tangan: ['m1', 'L'] }, pena: { jenis: 'pena', tangan: ['m1', 'R'] }, jilid: { jenis: 'kitab', tangan: ['m2', 'R'] },
  },
  naskah: [[0, 'm1', 'lengan', 'bawa_L'], [0, 'm1', 'lengan', 'bawa_R'], [0, 'm2', 'lengan', 'bawa_R'], [0, 'm1', 'muka', 'mikir']],
  kamera: [[0, { lihat: [.02, .06, 1.98], tinggi: 1.86, yaw: 0, pitch: 40, jarak: 4 }], [5, { lihat: 'm1', y: 1.26, tinggi: 1.15, yaw: -8, pitch: 14, jarak: 4 }], [10, { lihat: 'm2', y: 1.15, tinggi: 1.05, yaw: 24, pitch: 10, jarak: 4 }], [15, { lihat: [.02, .04, 2.12], tinggi: .62, yaw: -4, pitch: 52, jarak: 2.5 }]],
};
