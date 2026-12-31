"""Make the model files in www/ smaller (about a tenth of the size). The names stay the same.
   python kecilkan.py                    every .glb in www/, and the two raja.bin
   python kecilkan.py musafir gunung     only these
A file fresh from Blender also works without this step: www/lib/kecil.js looks at the first bytes. Files that are already small are skipped.

How: numbers are rounded to a fixed step (places 0.03 mm, directions 1/2048), stored as differences to the number before, split into byte planes and packed with gzip.
Packed content: 'KCL1', length of the list (uint32), list as json, the file itself with the packed regions changed. One region = [start, corners, numbers per corner, kind, step, start of the reference]; kind f = float32, i = uint32, s = uint16."""
import os, sys, json, glob, gzip, struct, numpy as np
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, 'www')
LANGKAH = {'POSITION': 2**-15, '_POS2': 2**-15, 'NORMAL': 2**-11, '_N': 2**-11, '_ARAH': 2**-11, '_SN': 2**-11, '_DATA': 2**-12, '_LAIN': 2**-12, 'WEIGHTS_0': 2**-12}
BIN = dict(pos=(3, 2**-8), pos2=(3, 2**-8), nor=(3, 2**-11), uv=(2, 2**-14), tb=(1, 2**-10), kor=(2, 2**-8), koy=(3, 2**-8))
def bidang(d, n, k, byte):
    """differences -> small positive numbers -> one plane per number and byte"""
    t = {4: np.int32, 2: np.int16}[byte]; u = {4: np.uint32, 2: np.uint16}[byte]; d = d.astype(t); z = ((d << 1) ^ (d >> (byte*8-1))).astype(u)
    return np.ascontiguousarray(z.reshape(n, k).T).view(np.uint8).reshape(k, n, byte).transpose(0, 2, 1).tobytes()
def beda(q, k): q = q.reshape(-1, k).astype(np.int64); d = q.copy(); d[1:] -= q[:-1]; return d
def kemas(isi, daerah):
    """daerah: list of (start, n, k, kind, step, starts of possible references)"""
    out = bytearray(isi); L = []; Q = {}
    for a, n, k, j, s, acuan in daerah:
        if not n: continue
        if j == 'f':
            x = np.frombuffer(isi, '<f4', n*k, a).astype(np.float64)
            if not np.isfinite(x).all() or np.abs(x).max()/s >= 2**29: continue
            q = np.rint(x/s).astype(np.int64); Q[a] = q; pilih = [(beda(q, k), -1)]+[(beda(q-Q[r], k), r) for r in acuan if r in Q and len(Q[r]) == len(q)]
            d, r = min(pilih, key=lambda p: np.log2(np.abs(p[0])+1.).sum()); byte = 4
        else: byte = 4 if j == 'i' else 2; q = np.frombuffer(isi, '<u%d' % byte, n*k, a).astype(np.int64); d, r = beda(q, 1), -1; n, k = n*k, 1
        d = (d+2**(byte*8-1)) % 2**(byte*8)-2**(byte*8-1); b = bidang(d, n, k, byte); out[a:a+len(b)] = b; L.append([a, n, k, j, s, r])
    J = json.dumps(L, separators=(',', ':')).encode(); return gzip.compress(b'KCL1'+struct.pack('<I', len(J))+J+bytes(out), 9, mtime=0)
def glb(isi):
    n = struct.unpack('<I', isi[12:16])[0]; J = json.loads(isi[20:20+n]); D = 28+n; K = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}; L = {}
    def mulai(i): A = J['accessors'][i]; return D+J['bufferViews'][A['bufferView']].get('byteOffset', 0)+A.get('byteOffset', 0)
    for m in J['meshes']:
        for p in m['primitives']:
            T = p['attributes']
            for a in ('POSITION', 'NORMAL', '_N', '_ARAH', '_SN', '_POS2', '_DATA', '_LAIN', 'WEIGHTS_0'):
                if a not in T or J['accessors'][T[a]]['componentType'] != 5126: continue
                A = J['accessors'][T[a]]; r = {'_N': ['NORMAL'], '_ARAH': ['_N', 'NORMAL'], '_SN': ['NORMAL'], '_POS2': ['POSITION']}.get(a, []); L.setdefault(mulai(T[a]), (mulai(T[a]), A['count'], K[A['type']], 'f', LANGKAH[a], [mulai(T[x]) for x in r if x in T]))
            if 'indices' in p:
                A = J['accessors'][p['indices']]; j = {5125: 'i', 5123: 's'}.get(A['componentType'])
                if j: L.setdefault(mulai(p['indices']), (mulai(p['indices']), A['count'], 1, j, 0, []))
    return kemas(isi, list(L.values()))
def bin_(isi, J):
    L = []
    for b in J['bagian']:
        for x, (k, s) in BIN.items():
            if x in b: L.append((b[x], b['n'], k, 'f', s, [b['pos']] if x == 'pos2' else []))
        L.append((b['idx'], b['m'], 1, 'i', 0, []))
    return kemas(isi, L)
def satu(f):
    isi = open(f, 'rb').read()
    if isi[:2] == b'\x1f\x8b': return f, len(isi), 0
    b = glb(isi) if f.endswith('.glb') else bin_(isi, json.load(open(f[:-4]+'.json')))
    open(f+'.baru', 'wb').write(b); os.replace(f+'.baru', f); return f, len(isi), len(b)
if __name__ == '__main__':
    F = [os.path.join(W, n+'.glb') for n in sys.argv[1:]] or sorted(glob.glob(W+'/*.glb'), key=os.path.getsize, reverse=True)+[f for f in glob.glob(W+'/*/raja.bin')]; a = b = 0
    with ProcessPoolExecutor(4) as ex:
        for f, x, y in ex.map(satu, F): print('%-22s' % os.path.relpath(f, W), 'already small' if not y else '%6.1f -> %5.1f MB' % (x/2**20, y/2**20)); a += x; b += y or x
    print('%.0f -> %.0f MB' % (a/2**20, b/2**20))
