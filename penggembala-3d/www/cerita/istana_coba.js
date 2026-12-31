// Try-out of the throne hall of the kingdom story. The people are stand-ins (murid_3 = the youth, musafir = the king, murid_1 and murid_2 = guards) until their own sheets exist.
export default {
  judul: 'Istana (uji coba)', tempat: 'istana', malam: 0, lama: 30, tanpaTeks: 1,
  orang: { pemuda: { tokoh: 'murid_3', di: [0, 9.2, 0], hadap: 180 }, raja: { tokoh: 'musafir', di: [0, -5.95, .66], hadap: 0 }, j1: { tokoh: 'murid_1', di: [-1.42, -.2, 0], hadap: 90 }, j2: { tokoh: 'murid_2', di: [1.42, -.2, 0], hadap: -90 } }, hewan: {}, benda: {},
  naskah: [[0, 'raja', 'muka', 'marah'], [.3, 'pemuda', 'jalan', [0, 3.0]], [6, 'raja', 'muka', 'kaget'], [12, 'pemuda', 'pindah', [0, -2.9, 0, 180]], [12, 'raja', 'muka', 'marah'], [12, 'pemuda', 'muka', 'tenang'], [12, 'j1', 'pindah', [-1.42, -2.9, 0, 90]], [12, 'j2', 'pindah', [60, 60, 0, 0]], [16, 'j1', 'pindah', [-1.42, -.2, 0, 90]], [16, 'j2', 'pindah', [1.42, -.2, 0, -90]]],
  kamera: [
    [0, { lihat: [0, 2.75, 0], tinggi: 7.0, yaw: 0, pitch: 1, jarak: 8.6, ke: { tinggi: 6.2 } }], [4, { lihat: [0, 1.35, 4.6], tinggi: 5.0, yaw: 180, pitch: -2, jarak: 9, ke: { tinggi: 3.5 } }], [8, { lihat: [0, 2.35, -6.2], tinggi: 3.6, yaw: 9, pitch: -11, jarak: 6, ke: { tinggi: 3.2 } }],
    [12, { lihat: [0, 1.5, -4.4], tinggi: 3.6, yaw: 16, pitch: 3, jarak: 5, ke: { tinggi: 3.3 } }], [16, { lihat: [0, 2.5, -2.5], tinggi: 6.2, yaw: 0, pitch: 2, jarak: 8.5, malam: 1, ke: { tinggi: 4.5 } }], [20, { lihat: 'pemuda', y: 1.25, tinggi: 1.7, yaw: 196, pitch: 0, jarak: 5, ke: { tinggi: 1.5 } }],
  ],
};
