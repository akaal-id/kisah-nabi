// Walk him with the keyboard: W A S D (or the arrows), Shift = run, Space = jump.
//   const k = await Kendali.buat(gerak);  k.tombol(event.code, true / false);  k.maju(dt, cameraYaw in degrees);  then gerak.pose(t)
// His place is k.x, k.y, k.z (metres in the set), k.arah = where he looks (radians, 0 = toward +z).
import { rig } from './view.js';
const jepit = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), halus = x => { x = jepit(x); return x * x * (3 - 2 * x); }, step = (a, b, x) => halus((x - a) / (b - a)), sudut = a => Math.atan2(Math.sin(a), Math.cos(a));
const noise = (x, z, s) => (Math.sin(x * s * 1.3 + .7) * Math.cos(z * s * 1.1 - 1.2) + .6 * Math.sin(x * s * 2.3 - z * s * 1.7 + 2.1) + .35 * Math.cos(x * s * 3.9 + z * s * 3.1)) / 1.95;
export const tinggiTanah = (x, z) => { const r = Math.hypot(x, z + 1); return step(5, 16, r) * (.45 + .55 * noise(x, z, .16)) + step(18, 40, r) * (1.2 + 1.3 * noise(x, z, .07)); };          // the same ground as H() in padang.py
const JALAN = 1.45, LARI = 3.9, G = 10.5, LOMPAT = 3.5, BADAN = .24, BATAS = 27;
const KUNCI = { KeyW: 'w', ArrowUp: 'w', KeyS: 's', ArrowDown: 's', KeyA: 'a', ArrowLeft: 'a', KeyD: 'd', ArrowRight: 'd', ShiftLeft: 'lari', ShiftRight: 'lari', Space: 'lompat' };
export class Kendali {
  static async buat(gerak) { const k = new Kendali(), ambil = f => fetch(f).then(r => r.json()); [k.L, k.H] = await Promise.all([ambil('./gerak/langkah.json'), ambil('./padang.json')]); k.g = gerak; return k; }
  async tempat(n) { this.H = await fetch(`./${n}.json`).then(r => r.json()); }                    // what is solid in this place
  constructor() { this.x = this.y = this.z = this.arah = this.v = this.fase = this.vy = this.miring = 0; this.t = {}; this.w = { jongkok: 0, udara: 0, naik: 0 }; this.st = 'tanah'; this.ts = 0; this.minta = 0; }
  kenal(code) { return KUNCI[code]; }
  tombol(code, turun) { const n = KUNCI[code]; if (!n) return false; if (n === 'lompat' && turun && !this.t.lompat) this.minta = .14; this.t[n] = turun; return true; }
  lepas() { this.t = {}; }
  get gerakTombol() { const t = this.t; return !!((t.w ? 1 : 0) - (t.s ? 1 : 0) || (t.d ? 1 : 0) - (t.a ? 1 : 0)); }
  get sibuk() { return this.gerakTombol || this.v > .05 || this.st !== 'tanah'; }
  ulang() { Object.assign(this, { x: 0, y: 0, z: 0, arah: 0, v: 0, vy: 0, st: 'tanah', miring: 0 }); }
  maju(dt, yaw) {
    const t = this.t, a = yaw * Math.PI / 180, f = (t.w ? 1 : 0) - (t.s ? 1 : 0), r = (t.d ? 1 : 0) - (t.a ? 1 : 0), jalan = f || r, udara = this.st === 'udara';
    let belok = 0; if (jalan) { const dx = f * Math.sin(a) + r * Math.cos(a), dz = -f * Math.cos(a) + r * Math.sin(a), d = sudut(Math.atan2(dx, dz) - this.arah); belok = d * (1 - Math.exp(-dt * (udara ? 3 : 11))); this.arah = sudut(this.arah + belok); }
    const mau = jalan ? (t.lari ? LARI : JALAN) : 0; if (!udara) this.v += (mau - this.v) * (1 - Math.exp(-dt * (mau > this.v ? 6 : 10))); if (!mau && this.v < .03) this.v = 0;
    // place; slides along whatever stands in the way
    const x0 = this.x, z0 = this.z; this.x += Math.sin(this.arah) * this.v * dt; this.z += Math.cos(this.arah) * this.v * dt; this.tabrak(dt);
    const nyata = dt > 0 ? Math.hypot(this.x - x0, this.z - z0) / dt : 0; if (this.v > .1 && nyata < this.v * .5 && !udara) this.v = Math.max(nyata, this.v * (1 - dt * 9));
    // jump
    const tanah = tinggiTanah(this.x, this.z); this.ts += dt; this.minta -= dt;
    if ((this.st === 'tanah' || (this.st === 'darat' && this.ts > .12)) && this.minta > 0) { this.st = 'ancang'; this.ts = 0; this.minta = 0; }
    if (this.st === 'ancang' && this.ts > .09) { this.st = 'udara'; this.ts = 0; this.vy = LOMPAT; }
    if (this.st === 'udara') { this.y += this.vy * dt; this.vy -= G * dt; if (this.y <= tanah && this.vy < 0) { this.y = tanah; this.st = 'darat'; this.ts = 0; } } else this.y += (tanah - this.y) * (1 - Math.exp(-dt * 20));
    if (this.st === 'darat' && this.ts > .34) this.st = 'tanah';
    const lari = halus((this.v - JALAN) / (LARI - JALAN) * 1.15), k = halus(this.v / .8), tuju = { jongkok: this.st === 'ancang' ? .75 : this.st === 'darat' && this.ts < .10 ? .75 - .35 * lari : 0, udara: this.st === 'udara' ? 1 : 0, naik: this.st === 'udara' ? halus((this.vy + 1.6) / 3.4) : 0 };
    for (const n in tuju) this.w[n] += (tuju[n] - this.w[n]) * (1 - Math.exp(-dt * (n === 'jongkok' ? (tuju[n] ? 26 : 11) : 17)));
    const L = this.L, langkah = L.jalan.maju + (L.lari.maju - L.jalan.maju) * lari; this.fase = (this.fase + this.v * dt / langkah * (udara ? .25 : 1)) % 1; if (!this.v) this.fase = 0;
    const u = j => this.fase * (j.n - 1) / j.fps; this.g.lapis = [[L.jalan, u(L.jalan), k], [L.lari, u(L.lari), lari, 'kepal', .6], [L.jongkok, 0, this.w.jongkok], [L.turun, 0, this.w.udara, 'buka', .6], [L.naik, 0, this.w.naik * this.w.udara, 'buka', .6]];
    this.miring += (jepit(-belok / Math.max(dt, .001) * .035 * lari, -.16, .16) - this.miring) * (1 - Math.exp(-dt * 7)); this.pasang();
  }
  pasang() { rig.position.set(this.x, this.y, this.z); rig.rotation.set(0, this.arah, this.miring, 'YXZ'); }
  tabrak() {
    for (let i = 0; i < 2; i++) {
      for (const [x, z, r, h] of this.H.bulat) { if (this.y > tinggiTanah(x, z) + h) continue; const dx = this.x - x, dz = this.z - z, d = Math.hypot(dx, dz), m = r + BADAN; if (d < m) { const e = d || 1; this.x = x + dx / e * m; this.z = z + dz / e * m; } }
      for (const [x, z, w, l, a, h] of this.H.kotak) { if (this.y > tinggiTanah(x, z) + h) continue; const c = Math.cos(a), s = Math.sin(a), dx = this.x - x, dz = this.z - z; let p = c * dx - s * dz, q = s * dx + c * dz; const W = w + BADAN, D = l + BADAN; if (Math.abs(p) < W && Math.abs(q) < D) { if (W - Math.abs(p) < D - Math.abs(q)) p = Math.sign(p || 1) * W; else q = Math.sign(q || 1) * D; this.x = x + c * p + s * q; this.z = z - s * p + c * q; } }
    }
    const R = Math.hypot(this.x, this.z); if (R > BATAS) { this.x *= BATAS / R; this.z *= BATAS / R; }
  }
  // how far back the camera can stand (metres) before something is in the way; on = [x, y, z] it looks at
  jarak(on, yaw, pitch, d) {
    const a = yaw * Math.PI / 180, b = pitch * Math.PI / 180, vx = -Math.sin(a) * Math.cos(b), vy = Math.sin(b), vz = Math.cos(a) * Math.cos(b), K = this.H.kamera, isi = (x, y, z) => { for (const [i, o] of K.tabung.entries()) if (Math.hypot(x - o[0], z - o[1]) < o[2] + .15 && y < tinggiTanah(o[0], o[1]) + o[3] + .1) return 1 + i; for (const [i, o] of K.bola.entries()) if (((x - o[0]) / o[3]) ** 2 + ((y - o[1]) / o[4]) ** 2 + ((z - o[2]) / o[3]) ** 2 < 1) return 100 + i; return y < tinggiTanah(x, z) + .15 ? -1 : 0; }, awal = isi(...on);
    for (let s = .5; s < d; s += .12) { const q = isi(on[0] + vx * s, on[1] + vy * s, on[2] + vz * s); if (q && q !== awal) return Math.max(1.5, s - .25); } return d;
  }
}
