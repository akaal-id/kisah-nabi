// Reads files made small by kecilkan.py, and also plain files straight from Blender. The format is described in kecilkan.py.
import { GLTFLoader } from './loaders/GLTFLoader.js';
export async function muatBuffer(url) {
  const r = await fetch(url); if (!r.ok) throw new Error(`tidak ada: ${url}`); const isi = await r.arrayBuffer(), m = new Uint8Array(isi, 0, 2); if (m[0] !== 0x1f || m[1] !== 0x8b) return isi;
  const B = await new Response(new Blob([isi]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), n = new DataView(B).getUint32(4, true), L = JSON.parse(new TextDecoder().decode(new Uint8Array(B, 8, n))), out = B.slice(8 + n), Q = new Map();
  for (const [a, N, k, j, s, acuan] of L) {
    const byte = j === 's' ? 2 : 4, src = new Uint8Array(out.slice(a, a + N * k * byte)), q = new Int32Array(N * k);
    for (let c = 0; c < k; c++) { const p = c * N * byte; let v = 0; for (let i = 0; i < N; i++) { let z = src[p + i] | src[p + N + i] << 8; if (byte === 4) z |= src[p + 2 * N + i] << 16 | src[p + 3 * N + i] << 24; v = v + ((z >>> 1) ^ -(z & 1)) | 0; q[i * k + c] = v; } }
    if (acuan >= 0) { const r = Q.get(acuan); for (let i = 0; i < q.length; i++) q[i] = q[i] + r[i] | 0; }
    if (j === 'f') { Q.set(a, q); const x = new Float32Array(out, a, q.length); for (let i = 0; i < q.length; i++) x[i] = q[i] * s; } else (j === 's' ? new Uint16Array(out, a, N) : new Uint32Array(out, a, N)).set(q);
  }
  return out;
}
export const muatGlb = async url => new GLTFLoader().parseAsync(await muatBuffer(url), '');
