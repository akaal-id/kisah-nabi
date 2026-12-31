"""Shared tools for the places of the soft style (sumur.py, fergana.py, meja.py): run with exec() inside Blender. Units and point data: see the top of padang.py."""
import os
SINI = os.path.dirname(os.path.abspath(__file__)); SRC = open(os.path.join(SINI, 'padang.py'), encoding='utf8').read(); BARIS = SRC.split('\n')
def bagian(a, b, *ganti):
    i = SRC.index('- '+a) if a else 0; i = SRC.rindex('\n', 0, i)+1 if a else 0; j = SRC.index('- '+b) if b else len(SRC); j = SRC.rindex('\n', 0, j)+1 if b else j; s = SRC[i:j]
    for x, y in ganti: assert x in s, x; s = s.replace(x, y)
    return compile(s, 'padang.py: '+(a or 'tools'), 'exec')
def fungsi(*nama):
    """single functions out of padang.py"""
    for n in nama:
        i = next(k for k, l in enumerate(BARIS) if l.startswith('def %s(' % n)); j = i+1
        while j < len(BARIS) and BARIS[j].startswith((' ', '\t')): j += 1
        exec(compile('\n'.join(BARIS[i:j]), 'padang.py: '+n, 'exec'), globals())
exec(bagian('', 'ground')); fungsi('noise', 'H', 'ring', 'ball', 'daun', 'tembok_bulat', 'kayu', 'tali', 'kendi', 'rumpun')
from mathutils.geometry import tessellate_polygon
def putar(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def lembar(P, mat, atas=(0, 1, 0), **k):
    """a surface from a net of points (n x m x 3), turned towards `atas`"""
    n, m = P.shape[:2]; v = P.reshape(-1, 3); f = grid(n, m); nn = normals(v, f); f, nn = (f, nn) if (nn@A(*atas)).mean() > 0 else ([q[::-1] for q in f], -nn); add(mat, v, f, n=k.pop('n', nn), tutup=False, **k)
def papan(garis2, t, at, a=0., mat='plester', tebal=1., warna=0):
    """a flat board: an outline (x, y), t thick, at a place, turned by a. Its sides keep hard edges."""
    p = np.array(garis2, float); s_ = np.sum(p[:, 0]*np.roll(p[:, 1], -1)-np.roll(p[:, 0], -1)*p[:, 1]); p = p if s_ > 0 else p[::-1]; m = len(p); T = [q if np.cross(p[q[1]]-p[q[0]], p[q[2]]-p[q[0]]) > 0 else q[::-1] for q in map(tuple, tessellate_polygon([[Vector((*q, 0)) for q in p]]))]
    e = unit(np.roll(p, -1, 0)-p); nl = np.stack([e[:, 1], -e[:, 0]], 1); bi = unit(nl+np.roll(nl, 1, 0)); V, F, N, R = [], [], [], []
    for z, s in ((t/2, 1), (-t/2, -1)): k = len(V); V += [(x, y, z) for x, y in p]; N += [(0, 0, s)]*m; R += [(*(q*.75), s*.65) for q in bi]; F += [tuple(k+i for i in (q if s > 0 else q[::-1])) for q in T]
    for i in range(m): j = (i+1) % m; k = len(V); V += [(*p[i], t/2), (*p[i], -t/2), (*p[j], -t/2), (*p[j], t/2)]; N += [(*nl[i], 0)]*4; R += [(*(bi[q]*.75), z*.65) for q, z in ((i, 1), (i, -1), (j, -1), (j, 1))]; F.append((k, k+1, k+2, k+3))
    M = putar(a).T; add(mat, np.array(V)@M+at, F, n=np.array(N, float)@M, arah=unit(np.array(R, float))@M, tebal=tebal, warna=warna, tutup=False)
def kotak_(c, uk, mat, a=0., **k): w, h = uk[0]/2, uk[1]/2; papan([(-w, -h), (w, -h), (w, h), (-w, h)], uk[2], A(*c), a, mat, **k)
def lengkung(w, h0, h1, n=14, x=0.):
    """pointed arch from the left foot over the top to the right foot"""
    t = np.linspace(0, 1, n)*1.15; xs = -(w/2)*(np.cos(t)-math.cos(1.15))/(1-math.cos(1.15)); ys = h0+(h1-h0)*np.sin(t)/math.sin(1.15); L = [(x-w/2, 0)]+[(x+q, y) for q, y in zip(xs, ys)]; return L+[(2*x-q, y) for q, y in L[-2::-1]]
def tembok(p0, p1, h, t, mat='bata', putus=.0, bata=.5):
    """wall of dried brick: rounded pieces, a crooked top, here and there some brick lines"""
    p0, p1 = A(*p0), A(*p1); L = np.linalg.norm(p1-p0); d = (p1-p0)/L; a = math.atan2(-d[2], d[0]); n = max(1, round(L/1.5)); e = np.linspace(0, L, n+1); s = np.cross(d, A(0, 1, 0))
    for i in range(n):
        hh = h*(1-putus*rng.random()**1.5)*rng.uniform(.97, 1.02); c = p0+d*(e[i]+e[i+1])/2; block(c+A(0, hh/2-.12+float(H(c[0], c[2])), 0), A((e[i+1]-e[i])*1.10, hh+.24, t), a, 0, mat, jit=.02, tilt=.0)
        for _ in range(int((e[i+1]-e[i])*hh*bata*4)):
            u, y = rng.uniform(e[i], e[i+1]), rng.uniform(.12, hh-.15); w = rng.uniform(.18, .4)
            for g in (-1, 1): q = p0+d*u+s*g*(t/2+.004)+A(0, y+float(H(c[0], c[2])), 0); garis([q-d*w/2, q, q+d*w/2] if rng.random() < .75 else [q, q+A(0, .05, 0), q+A(0, .10, 0)], .5)
def tanah_(zona, r=231, luas=46, turun=0., lubang=None, belah=None):
    s = np.linspace(-1, 1, r); s = luas*np.sign(s)*np.abs(s)**1.75; X, Z = np.meshgrid(s, s, indexing='ij'); v = np.stack([X, H(X, Z)-turun, Z], -1).reshape(-1, 3); f = grid(r, r); f = f if normals(v, f)[:, 1].mean() > 0 else [q[::-1] for q in f]; n = normals(v, f)
    if lubang: j = np.hypot(v[:, 0], v[:, 2]); f = [q for q in f if min(j[i] for i in q) > lubang]
    if belah is not None: f = [q for q in f if max(v[i, 2] for i in q) <= belah+1e-6]
    add('tanah', v, f, n=n, tebal=0, zona=zona(v[:, 0], v[:, 2]), tutup=False)
def poplar(x, z, h, r=.55, y=None):
    """tall narrow poplar, the tree of the valleys there"""
    g = A(x, float(H(x, z)) if y is None else y, z); add('batang', *tube(spline([g+A(0, -.2, 0), g+A(.03, h*.3, 0), g+A(-.02, h*.7, .02), g+A(0, h*.97, 0)], 14), np.linspace(.13, .02, 14)*h/7, 10))
    for t in np.linspace(.16, .98, 8): k = math.sin(min(1, (1-t)*1.5+.12)*pi/2)*(.55+.45*min(1, t*4)); daun('daun', g+A(rng.normal()*.08, h*t, rng.normal()*.08), r*k, int(190*k), .20*h/7, .075*h/7, 1.75, .30)
def semak_(x, z, r, y=None): daun('semak', A(x, (float(H(x, z)) if y is None else y)+r*.45, z), r, int(170*r/.4), .13, .05, .72, .15)
def rumput_(titik):
    global V, F, N, R, Wn, k; V, F, N, R, Wn, k = [], [], [], [], [], 0
    for x, z, h, n in titik: rumpun(x, z, h, n)
    add('rumput', V, F, n=np.array(N), arah=np.array(R), tebal=.75, mundur=.10, warna=np.array(Wn), tutup=False)
def simpan_set(nama, api=()):
    import json; exec(bagian('into Blender', 'where he can not walk', ("'padang.blend'", "'%s.blend'" % nama), ("'padang.glb'", "'%s.glb'" % nama)), globals()); json.dump({'bulat': [], 'kotak': [], 'kamera': {'tabung': [], 'bola': []}, 'api': [list(map(float, q)) for q in api]}, open(os.path.join(SINI, 'www', nama+'.json'), 'w'), separators=(',', ':'))
