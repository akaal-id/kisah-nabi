// Example scene: a tired traveller gets bread from a shepherd. Ordinary people, made up to show what the engine can do; not a story from a source.
export default {
  judul: 'Contoh: roti untuk musafir', tempat: 'padang', malam: 0, lama: 28,
  orang: { gembala: { tokoh: 'penggembala', di: [-.62, 2.9], hadap: -20 }, musafir: { tokoh: 'musafir', di: [4.3, 2.0], hadap: -75 } },
  hewan: { domba1: { jenis: 'domba', di: [-2.05, 1.9], hadap: 105 }, domba2: { jenis: 'domba', di: [-2.6, 3.8], hadap: 30 }, domba3: { jenis: 'domba', di: [-4.3, 2.3], hadap: 80 }, anjing: { jenis: 'anjing', di: [-1.42, 3.45], hadap: 60 } },
  benda: { tongkat: { jenis: 'tongkat', tangan: ['gembala', 'L'] }, roti: { jenis: 'roti', tangan: ['gembala', 'R'], mulai: 12.4 } },
  naskah: [
    [0, 'gembala', 'lengan', 'tongkat_L'], [0, 'gembala', 'lihat', 'domba1'], [0, 'domba1', 'makan', 7], [.4, 'domba2', 'makan', 15], [1, 'domba3', 'jalan', [-3.2, 2.7]], [6.4, 'domba3', 'makan', 9], [0, 'anjing', 'melet', true],
    [.3, 'musafir', 'jalan', [.50, 2.9]], [0, 'musafir', 'muka', 'sedih'], [2.2, 'anjing', 'lihat', 'musafir'], [2.8, 'gembala', 'lihat', 'musafir'], [3.6, 'gembala', 'hadap', 'musafir'], [4.6, 'musafir', 'hadap', 'gembala'], [4.6, 'musafir', 'lihat', 'gembala'],
    [5.0, 'musafir', 'muka', 'senyum'], [5.1, 'musafir', 'aksi', 'salam'], [5.5, 'musafir', 'bicara', 'Assalamualaikum.'], [5.6, 'anjing', 'kibas', 1],
    [7.4, 'gembala', 'muka', 'senyum'], [7.6, 'gembala', 'bicara', 'Waalaikumsalam. Kamu kelihatan lelah sekali.'], [8, 'domba1', 'lihat', 'musafir'],
    [11.2, 'musafir', 'muka', 'sedih'], [11.4, 'musafir', 'bicara', 'Saya sudah berjalan tiga hari. Bekal saya habis.'],
    [12.2, 'gembala', 'lengan', 'bawa_R'], [12.2, 'gembala', 'muka', 'sedih'],
    [15.6, 'gembala', 'muka', 'senyum'], [15.7, 'gembala', 'bicara', 'Ini, makanlah. Saya masih punya roti.'], [16.6, 'gembala', 'lengan', 'bebas_R'], [16.6, 'gembala', 'aksi', 'beri'], [16.5, 'musafir', 'aksi', 'terima'], [17.4, 'musafir', 'muka', 'kaget'], [19.0, 'roti', 'serah', ['musafir', 'R']], [19.3, 'musafir', 'muka', 'senyum'], [21.4, 'musafir', 'lengan', 'bawa_R'],
    [21.6, 'musafir', 'bicara', 'Terima kasih. Semoga Allah membalas kebaikanmu.'], [24.6, 'gembala', 'muka', 'ketawa'], [24.8, 'gembala', 'aksi', 'angguk'], [25.2, 'anjing', 'lihat', 'gembala'],
  ],
  kamera: [
    [0, { lihat: [-1.35, .95, 2.9], tinggi: 4.3, yaw: 10, pitch: 5, jarak: 8, ke: { dx: .75, tinggi: 4.0, yaw: 4 } }],
    [4.3, { lihat: ['gembala', 'musafir'], y: 1.0, tinggi: 3.0, yaw: 6, pitch: 3, jarak: 7, ke: { tinggi: 2.75 } }],
    [7.3, { lihat: 'gembala', y: 1.50, tinggi: .95, yaw: -50, pitch: 1, jarak: 4, potong: .8 }],
    [11.1, { lihat: 'musafir', y: 1.52, tinggi: .95, yaw: 54, pitch: 1, jarak: 4, potong: .8, ke: { tinggi: .82 } }],
    [15.4, { lihat: ['gembala', 'musafir'], y: 1.12, tinggi: 2.7, yaw: 2, pitch: 4, jarak: 6, potong: 1.4, ke: { tinggi: 2.45 } }],
    [18.3, { lihat: ['gembala', 'musafir'], y: 1.09, tinggi: .86, yaw: 12, pitch: 8, jarak: 4, potong: 1.2 }],
    [19.8, { lihat: 'musafir', y: 1.42, tinggi: 1.2, yaw: 46, pitch: 1, jarak: 4, potong: .9 }],
    [24.5, { lihat: ['gembala', 'musafir'], y: .95, tinggi: 3.1, yaw: -6, pitch: 5, jarak: 8, ke: { tinggi: 5.0, dx: -.55, yaw: 6 } }],
  ],
};
