// Movement for the 2D-looking shepherd: faces, looking around, waving. Everything is a function of time, so page and video show the same.
//   const g = new Gerak(); g.muka('senyum', t); g.aksi('dadah', t); g.pose(t);
// Turns are in degrees round the axes of the standing man: x sideways (minus = forward/up), y upright (plus = to his left), z front.
import * as T from 'three';
import { utama } from './view.js';
const D = Math.PI / 180, ease = x => { x = Math.min(1, Math.max(0, x)); return x * x * x * (x * (6 * x - 15) + 10); }, pulse = (t, a, b, c, d) => ease((t - a) / (b - a)) * (1 - ease((t - c) / (d - c)));
const e_ = new T.Euler(), q_ = new T.Quaternion();
// the rest pose of one person, measured once before he moves
export function kerangka(o) { if (o.k) return o.k; const { rig, bones } = o, REST = {}; rig.updateMatrixWorld(true); const inv = rig.getWorldQuaternion(new T.Quaternion()).invert(); for (const [n, b] of Object.entries(bones)) { const q = inv.clone().multiply(b.getWorldQuaternion(new T.Quaternion())); const m = rig.matrixWorld.clone().invert().multiply(b.matrixWorld); REST[n] = { q, i: q.clone().invert(), l: b.quaternion.clone(), p: b.position.clone(), m, w: new T.Vector3().setFromMatrixPosition(m) }; } return o.k = { rig, bones, REST, RT: arahJari(rig, bones) }; }
// the picture for each face, and how he holds his head with it
export const MUKA = { biasa: { g: 'calm' }, buta: { g: 'buta', tunduk: -3 }, tenang: { g: 'tenang', tunduk: 3 }, lelah: { g: 'lelah', tunduk: 9, miring: 3 }, lirih: { g: 'lirih', tunduk: 7, miring: 3 }, senyum: { g: 'senyum', miring: -3 }, ketawa: { g: 'ketawa', tunduk: -7, naik: 1 }, sedih: { g: 'sedih', tunduk: 11, miring: 4 }, kaget: { g: 'kaget', tunduk: -5 }, marah: { g: 'marah', tunduk: 6 }, mikir: { g: 'mikir', tunduk: -4, miring: 8 }, kedip: { g: 'kedip', miring: -7 } };
const OPEN = { calm: 1, buta: 1, tenang: 1, lelah: 1, lirih: 1, baca: 1, senyum: 1, sedih: 1, kaget: 1, marah: 1, mikir: 1 };
export const AKSI = {
  nengok: { lama: 5, f(t, o) { const e = pulse(t, .1, .75, 1.75, 2.65) - pulse(t, 1.8, 2.7, 3.7, 4.6); o.kepala += 52 * e; o.dada[1] += 11 * e; o.miring += 3 * e; for (const s of [.18, 1.95, 3.85]) if (t > s && t < s + .13) o.merem = 1; } },
  dadah: { lama: 4.2, muka: 'senyum', f(t, o) { const e = pulse(t, .05, .75, 3.3, 4.1), w = Math.sin((t - .7) * 2 * Math.PI * 1.7) * ease((t - .6) / .4) * (1 - ease((t - 3.0) / .5));
      add(o, 'bahu_R', 0, 0, -4 * e); add(o, 'lengan_atas_R', (-18 + 5 * w) * e, -33 * e, (-55 + 2 * w) * e); add(o, 'lengan_bawah_R', -124 * e, 30 * e, (-10 - 5 * w) * e); add(o, 'kain_lengan_R', -106 * e, 25 * e, -8 * e); add(o, 'telapak_R', 8 * e, 6 * e, (-9 - 14 * w) * e); o.tangan_R = ['buka', e]; o.miring += -5 * e; o.dada[2] += 2.5 * e; } },
  angguk: { lama: 2, f(t, o) { const e = pulse(t, 0, .3, 1.5, 1.9); o.tunduk += e * (7 + 12 * Math.sin(t * 2 * Math.PI * 1.35)); } },
  geleng: { lama: 2.3, f(t, o) { const e = pulse(t, 0, .3, 1.8, 2.2); o.kepala += e * 21 * Math.sin(t * 2 * Math.PI * 1.25); } },
  salam: { lama: 3.8, muka: 'senyum', f(t, o) { const e = pulse(t, .05, .9, 2.8, 3.7), b = pulse(t, .75, 1.5, 2.4, 3.2);
      add(o, 'lengan_atas_R', -39 * e, -18 * e, -12 * e); add(o, 'lengan_bawah_R', 3 * e, 42 * e, 116 * e); add(o, 'kain_lengan_R', 0, 36 * e, 100 * e); o.dorong = [0, 0, 22 * e]; add(o, 'telapak_R', -e, 3 * e, -12 * e); o.tangan_R = ['dada', e]; o.tunduk += 14 * b; o.dada[0] += 7 * b; o.perut += 5 * b; if (t > 1.2 && t < 2.6) o.merem = 1; } },
};
// ---- hands: four fingers [sideways, bend at knuckle, middle, end] in degrees, and where the three pieces of the thumb point (along the fingers, thumb side, out of the palm)
export const TANGAN = {
  santai: [[-2, 16, 22, 12], [0, 22, 28, 14], [1, 28, 32, 16], [3, 32, 34, 16], [20, 9, 9], [15, 3, 6], [12, 0, 5]],
  buka: [[4, -2, 4, 2], [0, 0, 5, 3], [-3, 2, 6, 3], [-6, 0, 6, 3], [19, 14, 3], [15, 9, 2], [12, 6, 0]],
  genggam: [[-4, 58, 74, 40], [-1, 62, 76, 42], [2, 66, 76, 42], [6, 70, 74, 40], [19, 9, 14], [10, -2, 13], [4, -9, 8]],                       // round a stick or the handle of a jar
  pena: [[0, 38, 40, 22], [0, 50, 52, 28], [3, 62, 66, 34], [6, 68, 68, 34], [18, 11, 12], [14, 4, 11], [10, -1, 8]],                                      // a reed pen between thumb and first finger
  piring: [[-1, 7, 4, 2], [0, 8, 4, 2], [1, 8, 5, 3], [2, 9, 6, 3], [14, 8, 14], [13, -2, 8], [12, -5, 0]],                                    // something flat lies on the straight fingers, the thumb holds it from above
  pegang: [[-3, 34, 40, 22], [0, 36, 42, 24], [2, 40, 42, 24], [5, 44, 42, 24], [19, 10, 13], [14, 4, 10], [11, 0, 6]],                        // something thick: bread, a bowl
  tunjuk: [[0, 2, 4, 2], [0, 74, 100, 66], [3, 80, 102, 68], [8, 86, 100, 66], [19, 9, 13], [11, -11, 7], [0, -13, .5]],                                    // the first finger points
  tarik: [[0, 46, 62, 30], [0, 48, 64, 32], [2, 52, 64, 32], [6, 74, 86, 50], [16, 4, 8], [10, -4, 6], [4, -6, 4]],                                       // three fingers on the string
  kepal: [[-5, 78, 108, 74], [-1, 82, 108, 74], [3, 86, 106, 72], [8, 90, 102, 68], [19, 9, 13], [11, -11, 7], [0, -13, .5]],
  pisau: [[-5, 2, 4, 2], [-1, 4, 5, 3], [3, 5, 6, 3], [8, 6, 8, 4], [21, 5, 8], [14, -3, 6], [11, 0, 1]],
  cawan: [[-4, 16, 22, 12], [-1, 20, 24, 13], [2, 24, 26, 14], [6, 28, 28, 14], [20, 8, 6], [16, 4, 4], [12, 1, 2]],                  // half a bowl, for water
  dada: [[-3, 8, 10, 6], [0, 10, 12, 7], [2, 12, 14, 8], [4, 14, 16, 8], [20, 10, 4], [15, 5, 2], [12, 3, 1]] };
const campur = (a, n, w) => a.map((v, i) => v.map((x, k) => x + (TANGAN[n][i][k] - x) * w)), JARI = ['telunjuk', 'tengah', 'manis', 'kelingking'];
function arahJari(rig, bones) { const RT = {}; for (const s of ['R', 'L']) {
  const p = n => rig.worldToLocal(bones[n + s].getWorldPosition(new T.Vector3())), w = p('telapak_'), a = p('tengah1_').sub(w).normalize(), b = p('telunjuk1_').sub(p('kelingking1_')), c = new T.Vector3().crossVectors(a, b).normalize(); if ((c.x > 0) !== (s === 'R')) c.negate(); b.crossVectors(c, a); if (b.z < 0) b.negate();
  const ruas = (n, i) => i < 3 ? p(n + (i + 1) + '_').sub(p(n + i + '_')).normalize() : p(n + '3_').sub(p(n + '2_')).normalize(); RT[s] = { a, b, c, arah: Object.fromEntries([...JARI, 'jempol'].map(n => [n, [1, 2, 3].map(i => ruas(n, i))])), putar: Math.sign(new T.Vector3().crossVectors(a, b).dot(c)) };
} return RT; }
function jemari({ bones, REST, RT }, s, P) {
  const R = RT[s], set = (n, q) => { const r = REST[n]; bones[n].quaternion.copy(r.l).multiply(r.i.clone().multiply(q).multiply(r.q)); };
  JARI.forEach((n, i) => { const [sp, f1, f2, f3] = P[i], d = R.arah[n][0], ax = new T.Vector3().crossVectors(d, R.c).normalize(), side = new T.Quaternion().setFromAxisAngle(R.c, R.putar * sp * D), a1 = ax.clone().applyQuaternion(side); set(n + '1_' + s, new T.Quaternion().setFromAxisAngle(a1, f1 * D).multiply(side)); set(n + '2_' + s, new T.Quaternion().setFromAxisAngle(ax, f2 * D)); set(n + '3_' + s, new T.Quaternion().setFromAxisAngle(ax, f3 * D)); });
  let G = new T.Quaternion(); for (let i = 0; i < 3; i++) { const [x, y, z] = P[4 + i], t = new T.Vector3().addScaledVector(R.a, x).addScaledVector(R.b, y).addScaledVector(R.c, z).normalize(), g = new T.Quaternion().setFromUnitVectors(R.arah.jempol[i], t); set('jempol' + (i + 1) + '_' + s, G.clone().invert().multiply(g)); G = g; }
}
// recorded human movement (rekaman.py): plays on all bones, feet and hips too
const REKAM = {}; export async function rekam(n, muka, tangan, naik = .45) { const j = await (await fetch('./gerak/' + n + '.json')).json(); REKAM[n] = j; j.tangan = tangan; j.naik = naik; /* seconds to get into it */ AKSI[n] = { lama: j.n / j.fps, muka, rekam: j, f(t, o) { for (const [a, b] of j.merem || []) if (t > a && t < b) o.merem = 1; } }; }
// hand poses that change during a movement (gerakan.py): j.jari = { R: [[second, pose], ...], L: ... }
const jariDi = (K, u) => { let i = 0; while (i < K.length - 1 && u >= K[i + 1][0]) i++; const a = K[i], b = K[i + 1]; return b ? campur(TANGAN[a[1]], b[1], ease((u - a[0]) / (b[0] - a[0]))) : TANGAN[a[1]]; }, campurKe = (a, b, w) => a.map((v, i) => v.map((x, k) => x + (b[i][k] - x) * w));
for (const n of ['minum', 'jalan', 'ngobrol', 'duduk', 'lambai_asli', 'tinju', 'karate_tendang', 'karate_putar', 'karate_pukul', 'karate_tangkis']) AKSI[n] = null;                       // keeps the order of the buttons
await Promise.all([['minum', null, null, .25], ['jalan', null, null, .6], ['ngobrol', null, null, .6], ['duduk', null, null, 1.3], ['lambai_asli', 'senyum', 'buka', .4], ['tinju', 'marah', 'kepal'], ['karate_tendang', 'marah', 'kepal'], ['karate_putar', 'marah', 'kepal'], ['karate_pukul', 'marah', 'kepal'], ['karate_tangkis', 'marah', 'pisau']].map(a => rekam(...a)));
const qa = new T.Quaternion(), qb = new T.Quaternion(), qi = new T.Quaternion(), va = new T.Vector3(), vb = new T.Vector3();
function mainkan({ bones, REST }, j, u, k, hanya) {                                                                 // u = seconds into the recording, k = 0..1 how much of it
  const x = Math.min(j.n - 1.001, Math.max(0, u * j.fps)), i = Math.floor(x), f = x - i, ambil = n => { const a = j.tulang[n]; return qa.fromArray(a, i * 4).slerp(qb.fromArray(a, i * 4 + 4), f); }, pasang = (n, q) => { const b = bones[n], r = REST[n]; b.quaternion.slerp(q_.copy(r.l).multiply(qi.copy(r.i)).multiply(q).multiply(r.q), k); };
  for (const n in j.tulang) if (!hanya || hanya.includes(n)) pasang(n, ambil(n));
  for (const s of ['R', 'L']) { if (hanya && !hanya.includes('lengan_bawah_' + s)) continue; pasang('kain_lengan_' + s, qa.identity().slerp(qb.copy(ambil('lengan_bawah_' + s)), .9)); }
  if (hanya) return;                                                                       // only an arm: the body stays where it is
  va.fromArray(j.geser, i * 3).lerp(vb.fromArray(j.geser, i * 3 + 3), f); bones.pinggul.position.lerp(va.applyQuaternion(REST.akar.i).add(REST.pinggul.p), k);
}
function add(o, n, x, y, z) { const a = (o.b[n] ||= [0, 0, 0]); a[0] += x; a[1] += y; a[2] += z; }
function putar({ bones, REST }, n, x, y, z) { const b = bones[n], r = REST[n]; if (!b) return; q_.setFromEuler(e_.set(x * D, y * D, z * D, 'ZXY')); b.quaternion.copy(r.l).multiply(r.i.clone().multiply(q_).multiply(r.q)); }
export const terap = (...a) => putar(kerangka(utama), ...a), sisa = n => kerangka(utama).REST[n].i;
const blink = t => { for (let k = Math.floor(t / 3.1) - 1; k <= t / 3.1; k++) { const d = t - (k * 3.1 + 1.2 + 1.3 * Math.abs(Math.sin(k * 12.9898) * 43758.5453 % 1)); if (d > 0 && d < .13) return true; } return false; };
const kosong = () => ({ b: {}, kepala: 0, tunduk: 0, miring: 0, dada: [0, 0, 0], perut: 0, merem: 0, dorong: [0, 0, 0], tangan: [] });
// ---- talking: Indonesian is written almost as it is spoken, so the letters give the mouth shapes
const HURUF = { a: 'a', e: 'e', i: 'i', o: 'o', u: 'u', m: 'diam', b: 'diam', p: 'diam' }, DAGU = { a: 3.2, e: 2, i: 1.2, o: 2.3, u: 1.2, k: .9, diam: 0 }, RASA = { lirih: 'sedih', senyum: 'senyum', ketawa: 'senyum', kedip: 'senyum', sedih: 'sedih', marah: 'sedih' }, DAGU_MUKA = { ketawa: 4.2, kaget: 3.4 };
export function ucapan(teks, lama) {                                                        // -> [[start, shape], ...] and the length in seconds; lama = fit to a recorded voice
  const K = []; let t = 0; const w = teks.toLowerCase().replace(/ng|ny|sy|kh/g, 'k').replace(/ai\b/g, 'ae').replace(/au\b/g, 'ao');
  for (let i = 0; i < w.length; i++) { const c = w[i], v = 'aeiou'.includes(c); if (/[,;:–-]/.test(c)) { K.push([t, 'diam']); t += 2.6; } else if (/[.?!…]/.test(c)) { K.push([t, 'diam']); t += 4.6; } else if (/\s/.test(c)) t += .12; else if (c === 'h' || !/[a-z]/.test(c)) continue; else { K.push([t, HURUF[c] || 'k']); t += v ? (/^[^a-z]*[.,?!]/.test(w.slice(i + 1).replace(/^[a-z]{0,1}/, '')) ? 1.7 : 1.05) : c === 'm' || c === 'b' || c === 'p' ? .62 : .5; } }
  K.push([t, 'diam']); const s = lama ? lama / Math.max(t, .1) : .118; return { k: K.map(([a, b]) => [a * s, b]), lama: t * s };
}
const bentukDi = (U, u) => { let i = 0; while (i < U.k.length - 1 && u >= U.k[i + 1][0]) i++; return U.k[i][1]; };
export class Gerak {
  constructor(orang = utama) { this.o = orang; this.K = kerangka(orang); this.m = [{ t: -9, n: 'biasa' }]; this.a = []; this.b = []; this.beda = orang === utama ? 0 : 1.37; }
  // he says this text from second t on; gives back how long it takes
  bicara(teks, t, lama) { const u = ucapan(teks, lama); this.b.push({ t, u }); return u.lama; }
  muka(n, t) { this.m.push({ t, n }); return this; }
  aksi(n, t) { for (const a of this.a) if (a.s === undefined && t < a.t + AKSI[a.n].lama) a.s = t; this.a.push({ t, n }); return this; }        // a new action takes over softly from the running one
  henti(t) { for (const a of this.a) if (a.s === undefined && t < a.t + AKSI[a.n].lama) a.s = t; }
  pose(t) {
    const K = this.K, { bones, REST } = K, apply = (...a) => putar(K, ...a), o = kosong(); let g = 'calm', ganti = 9;
    for (const { t: s, n } of this.m) { if (t < s) continue; const k = ease((t - s) / .32), p = MUKA[n]; for (const c of ['tunduk', 'miring']) o[c] += ((p[c] || 0) - o[c]) * k; g = p.g; ganti = t - s; }
    for (const a of this.a) { const u = t - a.t, A = AKSI[a.n]; if (u < 0 || u > A.lama) continue; let k = 1; if (a.s !== undefined && t > a.s) k = 1 - ease((t - a.s) / .45); if (k <= 0) continue; const p = kosong(); A.f(u, p); for (const c of ['kepala', 'tunduk', 'miring', 'perut']) o[c] += p[c] * k; p.dada.forEach((x, i) => o.dada[i] += x * k); p.dorong.forEach((x, i) => o.dorong[i] += x * k); if (p.tangan_R) o.tangan.push([p.tangan_R[0], p.tangan_R[1] * k]); for (const [n, v] of Object.entries(p.b)) add(o, n, ...v.map(x => x * k)); if (p.merem && k > .5) o.merem = 1; if (A.muka && g === 'calm' && u > .15 && u < A.lama - .35 && k > .5) g = A.muka; }
    // talking: the mouth changes 12 times a second, the head goes along a little
    let mulut = null, dagu = DAGU_MUKA[g] || 0; for (const { t: s, u } of this.b) { const x = t - s; if (x < 0 || x > u.lama) continue; mulut = (RASA[g] || 'biasa') + '_' + bentukDi(u, Math.floor(x * 12) / 12 + .03); dagu = 0; for (const d of [-.05, 0, .05]) dagu += DAGU[bentukDi(u, x + d)] / 3; const e = Math.min(1, x / .3, (u.lama - x) / .3); o.tunduk += e * (2.4 * Math.sin(x * 4.1) + 1.5 * Math.sin(x * 7.3 + 1)); o.kepala += e * 2.6 * Math.sin(x * 2.3 + .5); o.miring += e * 1.8 * Math.sin(x * 1.7); }
    o.kepala += this.toleh || 0; o.tunduk += this.tundukan || 0;                              // looks at somebody (adegan.js)
    t += this.beda;                                                                        // two people do not blink and breathe together
    // alive while standing: breath and weight
    const br = Math.sin(t * 2 * Math.PI / 4.2), sw = Math.sin(t * 2 * Math.PI / 7.3); o.dada[0] -= .9 * br; o.kepala += 1.1 * Math.sin(t * .83) + .7 * sw; o.tunduk += .7 * br; o.miring += .6 * sw; add(o, 'lengan_atas_L', 0, 0, .8 * br); add(o, 'lengan_atas_R', 0, 0, -.8 * br); add(o, 'lengan_bawah_L', -1.2 + sw * .6, 0, 0); add(o, 'lengan_bawah_R', -1.2 - sw * .6, 0, 0);
    apply('perut', o.perut - .3 * br, o.dada[1] * .4, o.dada[2] * .4); apply('dada', ...o.dada); apply('leher', o.tunduk * .35, o.kepala * .38, o.miring * .4); apply('kepala_tulang', o.tunduk * .65, o.kepala * .62, o.miring * .6); apply('serban_bawah', o.tunduk * .12, o.kepala * .10, o.miring * .1);
    for (const n of ['bahu_R', 'bahu_L', 'lengan_atas_R', 'lengan_atas_L', 'lengan_bawah_R', 'lengan_bawah_L', 'kain_lengan_R', 'kain_lengan_L', 'telapak_R', 'telapak_L']) apply(n, ...(o.b[n] || (n.startsWith('kain') ? o.b['lengan_bawah_' + n.slice(-1)] : null) || [0, 0, 0]));
    this.akar = [0, 0, 0];                                                                       // where he stands now (sheet pixels), so that the camera can follow
    let TR = TANGAN.santai, TL = TANGAN.santai; for (const [n, w] of o.tangan) TR = campur(TR, n, w);
    for (const n of ['pinggul', 'paha_R', 'paha_L', 'betis_R', 'betis_L', 'telapak_kaki_R', 'telapak_kaki_L']) apply(n, 0, 0, 0); bones.pinggul.position.copy(REST.pinggul.p);
    t -= this.beda;
    for (const a of this.a) { const u = t - a.t, A = AKSI[a.n]; if (!A.rekam || u < 0 || u > A.lama) continue; let k = pulse(u, 0, A.rekam.naik, A.lama - A.rekam.naik - .05, A.lama); if (a.s !== undefined && t > a.s) k *= 1 - ease((t - a.s) / .45); if (k > 0) { mainkan(K, A.rekam, u, k); if (A.rekam.tangan) { TR = campur(TR, A.rekam.tangan, k); TL = campur(TL, A.rekam.tangan, k); } if (A.rekam.jari) { TR = campurKe(TR, jariDi(A.rekam.jari.R, u), k); TL = campurKe(TL, jariDi(A.rekam.jari.L, u), k); } const j = A.rekam, i = Math.min(j.n - 1, Math.round(u * j.fps)) * 3; this.akar[0] += j.geser[i] / .0019 * k; this.akar[1] -= j.geser[i + 2] / .0019 * k; this.akar[2] -= j.geser[i + 1] / .0019 * k; } }
    if (this.lapis) for (const [j, u, k, tg, w, hanya] of this.lapis) if (k > .001) { mainkan(K, j, u, Math.min(1, k), hanya); if (tg) { TR = campur(TR, tg, k * w); TL = campur(TL, tg, k * w); } else if (j.jari && !hanya) { if (j.pandang && k > .5 && (g === 'calm' || g === 'tenang') && this.o.punya('baca') && j.pandang.filter(p => p[0] <= u).at(-1)?.[1]) g = 'baca';  TR = campurKe(TR, jariDi(j.jari.R, u), k); TL = campurKe(TL, jariDi(j.jari.L, u), k); if ((j.merem || []).some(([a, b]) => u > a && u < b) && k > .5) o.merem = 1; } }                       // walking with the keyboard (kendali.js)
    if (this.jariTetap) { const j = this.jariTetap; if (j.R) TR = TANGAN[j.R]; if (j.L) TL = TANGAN[j.L]; }                // something is in the hand
    jemari(K, 'R', TR); jemari(K, 'L', TL);
    if (this.tambah) for (const [n, w] of [['leher', .4], ['kepala_tulang', .6]]) bones[n].quaternion.multiply(REST[n].i.clone().multiply(q_.setFromEuler(e_.set((this.tundukan || 0) * w * D, (this.toleh || 0) * w * D, 0, 'YXZ'))).multiply(REST[n].q));                    // looks at somebody on top of a movement of the whole body
    if (this.toleh) { const b = bones.dada; b.quaternion.multiply(REST.dada.i.clone().multiply(q_.setFromEuler(e_.set(0, this.toleh * .16 * D, 0))).multiply(REST.dada.q)); }
    bones.kain_lengan_R.position.copy(REST.kain_lengan_R.p).add(new T.Vector3(...o.dorong).multiplyScalar(.0019).applyQuaternion(REST.lengan_atas_R.i));      // the body pushes the sleeve outward
    this.o.muka(OPEN[g] && (o.merem || ganti < .07 || (g !== 'kaget' && blink(t + this.beda))) ? g + '_merem' : g); this.o.mulut(mulut, dagu);                    // like in a drawn film: the picture changes with a blink
  }
}
