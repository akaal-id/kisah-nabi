// Try-out 2026-12-29 : while a scene plays it looks like a flat 2D cartoon; when the scene changes the camera flies through the room and shows that it is 3D.
// Stand-ins: murid_3 = the youth, musafir = the king.
const A = { lihat: [0, 1.95, -.02], tinggi: 4.1, yaw: 90, pitch: 6, jarak: 40, potong: 3.1 }, B = { lihat: [0, 2.15, -6.1], tinggi: 3.7, yaw: 0, pitch: 3, jarak: 40, potong: 4.6 }, C_ = { lihat: [0, 1.95, 0], tinggi: 4.1, yaw: 180, pitch: 5, jarak: 40, potong: 5.2 }, D = { lihat: [0, 3.15, -3], tinggi: 7.2, yaw: 360, pitch: 3, jarak: 40, potong: 9 };
export default {
  judul: 'Seperti 2D, lalu 3D saat pindah adegan', tempat: 'istana', malam: 0, lama: 15.5, tanpaTeks: 1, pose: 12,
  orang: { pemuda: { tokoh: 'murid_3', di: [0, 3.2, 0], hadap: 180 }, raja: { tokoh: 'musafir', di: [0, -5.95, .66], hadap: 0 } }, hewan: {}, benda: {},
  naskah: [[0, 'pemuda', 'muka', 'tenang'], [0, 'raja', 'muka', 'biasa'], [0, 'pemuda', 'jalan', [0, 0]], [5.0, 'raja', 'muka', 'kaget'], [6.0, 'raja', 'muka', 'marah'], [6.1, 'raja', 'aksi', 'geleng'], [8.8, 'pemuda', 'muka', 'senyum'], [9.0, 'pemuda', 'bicara', 'Tuhanku dan Tuhanmu adalah Allah.', 2.0]],
  kamera: [[0, A], [3.4, { terbang: 1, ...A, lewat: { jarak: 3.4, potong: 3.1 }, ke: B }], [4.6, B], [7.3, { terbang: 1, ...B, lewat: { jarak: 3.3 }, ke: C_ }], [8.5, C_], [11.6, { terbang: 1, ...C_, lewat: { jarak: 3.6 }, ke: D }], [12.9, D]],
};
