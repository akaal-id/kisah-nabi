"""Build the young shepherd from numbers measured on character-sheets/penggembala.png.
   blender -b --factory-startup --python-exit-code 1 --python build.py   ->  penggembala.blend, www/penggembala.glb

All shapes are written in SHEET PIXELS, so every number can be checked on the drawing:
   X = px - 707 in the front view   (+ = right side of the picture = his left)
   D = px - 1020 in the side view   (- = front, + = back)
   Y = py                            (down; soles at 975)
"""
from mathutils.kdtree import KDTree
import bpy, os, math, time, numpy as np
T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__))
S = 0.0019                                   # metres per sheet pixel: he is 1.79 m tall
rad = np.radians; pi = math.pi
rng = np.random.default_rng(4)

# ------------------------------------------------------------------ small tools
def smooth(xs, ys, x):
    """Smooth curve through a table, without overshoot (monotone cubic)."""
    xs = np.asarray(xs, float); ys = np.asarray(ys, float); x = np.clip(np.asarray(x, float), xs[0], xs[-1])
    h = np.diff(xs); d = np.diff(ys)/h; m = np.zeros(len(xs)); m[0], m[-1] = d[0], d[-1]
    for i in range(1, len(xs)-1):
        if d[i-1]*d[i] > 0:
            w1, w2 = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (w1+w2)/(w1/d[i-1]+w2/d[i])
    i = np.clip(np.searchsorted(xs, x, side='right')-1, 0, len(h)-1); t = (x-xs[i])/h[i]
    return ((1+2*t)*(1-t)**2*ys[i] + t*(1-t)**2*h[i]*m[i] + t*t*(3-2*t)*ys[i+1] + t*t*(t-1)*h[i]*m[i+1])

class Table:
    """rows (y, col, col, ...) -> smooth columns"""
    def __init__(s, *rows): s.r = np.array(rows, float)
    def __call__(s, y): return [smooth(s.r[:, 0], s.r[:, k], y) for k in range(1, s.r.shape[1])]

def spline(p, n):
    """Catmull-Rom through points of any width, n samples, even in length."""
    p = np.asarray(p, float); q = np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]]); out = []
    for i in range(1, len(q)-2):
        t = np.linspace(0, 1, 24, endpoint=False)[:, None]; a, b, c, d = q[i-1], q[i], q[i+1], q[i+2]
        out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o = np.vstack(out+[p[-1:]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o[:, :3], axis=0), axis=1))]
    return np.stack([np.interp(np.linspace(0, L[-1], n), L, o[:, k]) for k in range(o.shape[1])], 1)

def sdf(poly, x, y):
    """Signed distance to a closed polygon, + inside."""
    poly = np.asarray(poly, float); x = np.asarray(x, float); y = np.asarray(y, float)
    best = np.full(x.shape, 1e9); ins = np.zeros(x.shape, bool)
    for (ax, ay), (bx, by) in zip(poly, np.roll(poly, -1, 0)):
        dx, dy = bx-ax, by-ay; t = np.clip(((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy+1e-12), 0, 1)
        best = np.minimum(best, np.hypot(x-ax-t*dx, y-ay-t*dy))
        c = (ay > y) != (by > y); ins ^= c & (x < (bx-ax)*(y-ay)/(by-ay+1e-12)+ax)
    return np.where(ins, best, -best)

def step(a, b, x):
    t = np.clip((np.asarray(x, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)

PARTS = []
def add(name, mat, v, f, data=None, bones=None):
    """data columns: distance to a drawn line, forced shadow, outline thickness"""
    v = np.asarray(v, float); d = np.tile([99., 0., 1.], (len(v), 1)) if data is None else np.asarray(data, float)
    print('  %-12s %.1f s' % (name, time.time()-T0)); PARTS.append([name, mat, v, [tuple(int(i) for i in q) for q in f], d, bones])

def grid_faces(n, m, wrap=True, off=0):
    f = []
    for i in range(n-1):
        for j in range(m if wrap else m-1):
            k = (j+1) % m; f.append((off+i*m+j, off+i*m+k, off+(i+1)*m+k, off+(i+1)*m+j))
    return f

def loft(rings, cap=(True, True), flip=False):
    """rings: n x m x 3 closed rings -> closed skin"""
    r = np.asarray(rings, float); n, m = r.shape[:2]; v = r.reshape(-1, 3); f = grid_faces(n, m)
    if cap[0]: v = np.vstack([v, r[0].mean(0)]); f += [(len(v)-1, (j+1) % m, j) for j in range(m)]
    if cap[1]: v = np.vstack([v, r[-1].mean(0)]); f += [(len(v)-1, (n-1)*m+j, (n-1)*m+(j+1) % m) for j in range(m)]
    return v, orient(v, f, flip)

def orient(v, f, flip=False):
    """All faces outward: judged by the signed volume."""
    vol = 0.
    for q in f:
        a = v[q[0]]
        for i in range(1, len(q)-1): vol += np.dot(a, np.cross(v[q[i]], v[q[i+1]]))
    # sheet space (X, D, Y down) mirrors Blender space, so the sign is turned round
    return [q[::-1] for q in f] if (vol > 0) != flip else f

def tube(path, r, m=12, flat=None, data=None):
    """Round tube with round ends. path n x 3, r n (or n x 2 with `flat` = direction of the first radius)."""
    p = np.asarray(path, float); n = len(p); r = np.asarray(r, float)
    if r.ndim == 1: r = np.stack([r, r], 1)
    T = np.gradient(p, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    U = np.zeros_like(p); u = np.array(flat if flat is not None else [1, .02, .01], float)
    for i in range(n):
        if flat is not None and np.ndim(flat) == 2: u = np.asarray(flat[i], float)
        w = u-T[i]*np.dot(u, T[i]); U[i] = w/np.linalg.norm(w)
        if flat is None: u = U[i]
    V = np.cross(T, U); a = np.arange(m)*2*pi/m; R = []
    ends = [(.0, .02), (.35, .45), (.7, .8), (.93, .97)]
    def ring(i, back, k): return p[i]+T[i]*back+(np.cos(a)[:, None]*U[i]*r[i, 0]+np.sin(a)[:, None]*V[i]*r[i, 1])*k
    e0, e1 = r[0].min(), r[-1].min()
    for k in (.05, .4, .72, .93): R.append(ring(0, -e0*math.sqrt(1-k*k), k))
    for i in range(n): R.append(ring(i, 0, 1))
    for k in (.93, .72, .4, .05): R.append(ring(n-1, e1*math.sqrt(1-k*k), k))
    return loft(R)

def clip(v, f, field, keep=None):
    """Cut a mesh along field = 0 (keeps field > 0). New points lie exactly on the cut, so edges are clean."""
    v = [tuple(p) for p in v]; fl = list(np.asarray(field, float)); cut = {}; out = []; ex = [None]*len(v)
    def mid(a, b):
        k = (min(a, b), max(a, b))
        if k not in cut:
            t = fl[a]/(fl[a]-fl[b]); t = min(max(t, .001), .999)
            cut[k] = len(v); v.append(tuple(np.array(v[a])*(1-t)+np.array(v[b])*t)); ex.append((a, b, t))
        return cut[k]
    for q in f:
        s = [fl[i] > 0 for i in q]
        if all(s): out.append(q); continue
        if not any(s): continue
        r = []
        for i in range(len(q)):
            a, b = q[i], q[(i+1) % len(q)]
            if s[i]: r.append(a)
            if s[i] != s[(i+1) % len(q)]: r.append(mid(a, b))
        if len(r) > 4: out += [(r[0], r[i], r[i+1]) for i in range(1, len(r)-1)]
        elif len(r) > 2: out.append(tuple(r))
    use = sorted({i for q in out for i in q}); m = {o: n for n, o in enumerate(use)}
    return np.array([v[i] for i in use]), [tuple(m[i] for i in q) for q in out]

def merge(v, f, eps=.05):
    k = {}; idx = []; nv = []
    for p in v:
        q = tuple(np.round(p/eps).astype(int))
        if q not in k: k[q] = len(nv); nv.append(p)
        idx.append(k[q])
    g = []
    for q in f:
        r = []
        for i in q:
            i = idx[i]
            if not r or r[-1] != i: r.append(i)
        if len(r) > 1 and r[0] == r[-1]: r.pop()
        if len(set(r)) > 2 and len(set(r)) == len(r): g.append(tuple(r))
    return np.array(nv), g

def normals(v, f):
    n = np.zeros_like(v)
    for q in f:
        p = v[list(q)]; c = np.zeros(3)
        for i in range(1, len(q)-1): c += np.cross(p[i]-p[0], p[i+1]-p[0])
        n[list(q)] += c
    L = np.linalg.norm(n, axis=1); L[L == 0] = 1; return -n/L[:, None]          # minus: sheet space is mirrored

def thick(v, f, t, center):
    """Give cloth a thickness inward. Outer side faces away from `center(v)`. Inner side gets shade = 1."""
    v, f = merge(v, f, .3); n = normals(v, f)
    if np.sum(n*(v-center(v))) < 0: f = [q[::-1] for q in f]; n = -n
    N = len(v); e = {}
    for q in f:
        for i in range(len(q)): e[(q[i], q[(i+1) % len(q)])] = 1
    rim = [(b, a, a+N, b+N) for (a, b) in e if (b, a) not in e]
    d = np.tile([99., 0., 1.], (2*N, 1)); d[N:, 1] = 1
    q = [v[a]*(1-k)+v[b]*k for (a, b) in e if (b, a) not in e for k in (0, .33, .67)]; kd = KDTree(len(q))      # distance to the edge of the cloth: the pen line there
    for i, p in enumerate(q): kd.insert(p, i)
    kd.balance(); d[:N, 0] = [min(kd.find(p)[2], 99) for p in v]; d[[i+N for (a, b) in e if (b, a) not in e for i in (a, b)], 0] = 0
    return np.vstack([v, v-n*t]), f+[tuple(i+N for i in q[::-1]) for q in f]+rim, d

def mirror(v, f): v = np.array(v); v[:, 0] *= -1; return v, [q[::-1] for q in f]

def sup(phi, a, front, back, c, n=2.2):
    """Point on a body ring. phi 0 = front, 90 = his left (+X). a = half width, front/back = D at the middle, c = D where it is widest"""
    s, k = np.sin(phi), np.cos(phi); e = 2/n
    x = a*np.sign(s)*np.abs(s)**e; h = np.where(k > 0, c-front, back-c)
    return x, c-h*np.sign(k)*np.abs(k)**e

# ------------------------------------------------------------------ tunic body (terakota)
T = Table((178, 31, -12, 26, 9), (181, 34, -14, 28, 9), (186, 44, -20, 34, 9), (192, 57, -28, 40, 10), (198, 67.5, -33, 44, 11), (204, 80, -37, 47, 12),
          (210, 88, -40, 50, 13), (216, 89, -43, 51, 14), (234, 86, -50, 53, 12), (250, 82, -56, 55, 10), (274, 77, -64, 55, 9), (300, 74, -68, 55, 8),
          (320, 71, -70, 55, 8), (340, 70, -74, 56, 7), (360, 71, -76.5, 56, 6), (376, 72, -78, 55, 5), (386, 70, -73, 52, 5), (392, 67, -64, 47, 5),
          (402, 67, -63, 47, 5), (410, 71, -66, 51, 4), (420, 75, -68, 54, 3), (480, 85, -73, 57, 0), (550, 95, -78, 60, 0), (610, 103, -80, 64, 0),
          (700, 113, -85, 74, 0), (775, 121, -89, 84, 1), (850, 128, -94, 93, 1), (882, 131, -96, 97, 1))
def pleat(phi, y):
    """big soft pleats that start at the belt and grow to the hem"""
    w = .55*np.cos(6*phi+.5)+.45*np.cos(9*phi-1.1); return w*step(430, 860, y)*5.5
def round_front(phi, y): return np.where(np.cos(phi) > 0, smooth([200, 235, 420, 520], [2.2, 1.8, 1.8, 2.2], y), 2.2)      # the chest is rounder in front
def tunic(phi, y, grow=0):
    a, f, b, c = T(y); x, d = sup(phi, a+grow, f-grow, b+grow, c, round_front(phi, y)); p = pleat(phi, y); return x+np.sin(phi)*p, d-np.cos(phi)*p
def hem(phi): return 869+2.6*np.cos(4*phi+.4)+1.8*np.sin(3*phi+1)
M = 132; ys = np.r_[np.arange(178, 216, 1.2), np.arange(216, 376, 6), np.arange(376, 424, 2), np.arange(424, 850, 9)]
ph = np.arange(M)*2*pi/M
rows = [np.stack([*tunic(ph, np.full(M, y)), np.full(M, y)], 1) for y in ys]
for t in np.linspace(0, 1, 5)[0:]:
    y = 850+(hem(ph)-850)*t; rows.append(np.stack([*tunic(ph, y), y], 1))
v = np.vstack(rows); f = grid_faces(len(rows), M)
x, d, y = v.T; X = np.abs(x-2)
col = np.where(X < 10, 208.6, smooth([10, 20, 30, 38, 46], [208.6, 205, 200, 195, 189], X))
slit = np.maximum(X-9.6*(247-y)/38, (y-247)*.3)                                 # V slit
fld = np.where(d < 9, np.minimum(y-col, np.where(y < 262, slit, 99)), y-181)
v, f = clip(v, f, fld); v, f, dt = thick(v, f, 1.6, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0, v[:, 2]], 1))
add('tunik', 'terakota', v, f, dt)

# ------------------------------------------------------------------ vest (nila)
V = Table((180, 35, -15, 30, 9), (183, 39, -18, 33, 9), (186, 47, -22, 37, 9), (192, 60, -30, 43, 10), (198, 70.5, -35, 47, 11), (204, 83, -40, 50, 12), (210, 95, -44, 53, 13),
          (214, 100, -47, 54, 14), (222, 101, -51, 56, 14), (234, 98, -55, 57, 12), (250, 94, -60, 58, 10), (274, 88, -67, 58, 9), (300, 83, -71, 58, 8),
          (320, 79, -76, 59, 8), (340, 78, -79, 60, 7), (360, 78, -81, 61, 6), (395, 81, -80, 60, 5), (412, 84, -79, 61, 4), (445, 89, -78, 63, 2),
          (484, 95, -78, 66, 0), (527, 103, -81, 69, 0), (560, 107, -83, 71, 0))
def vest(phi, y, grow=0): a, f, b, c = V(y); x, d = sup(phi, a+grow, f-grow, b+grow, c, round_front(phi, y)); w = 1.6*np.cos(7*phi+.6)*step(400, 540, y); lift = 2.6*np.exp(-((np.abs(x)-36)/13)**2)*(np.cos(phi) > .3)*step(184, 200, y); return x+np.sin(phi)*w, d-np.cos(phi)*w-lift
M2 = 200; ys = np.r_[np.arange(180, 216, 1.2), np.arange(216, 556, 4.5)]; ph = np.arange(M2)*2*pi/M2
v = np.vstack([np.stack([*vest(ph, np.full(M2, y)), np.full(M2, y)], 1) for y in ys]); f = grid_faces(len(ys), M2); x, d, y = v.T
edge = smooth([180, 190, 250, 310, 383, 417, 480, 545, 560], [36, 36, 35, 33.5, 33.5, 36, 40, 44, 45], y)
low = np.where(d < 0, 529+16*np.clip((103-np.abs(x))/60, 0, 1)**.8, 529+8*np.clip(1-(x/100)**2, 0, 1))
hole = spline([(20, 213.5), (4, 217), (-8, 229), (-15, 250), (-21, 285), (-25, 325), (-22, 360), (-8, 385), (12, 392), (30, 380), (38, 350), (40, 310), (40, 270), (38, 240), (32, 221), (20, 213.5)], 90)[:-1]
fld = np.minimum(low-y, np.where(d < 9, np.abs(x)-edge, 99)); fld = np.minimum(fld, np.where(np.abs(x) > 22, -sdf(hole, d, y), 99))
v, f = clip(v, f, fld); v, f, dt = thick(v, f, 1.7, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+5, v[:, 2]*0+400], 1)*[1, 1, 0]+np.stack([v[:, 0]*0, v[:, 0]*0, v[:, 2]], 1))
add('rompi', 'nila', v, f, dt)

# ------------------------------------------------------------------ sleeves
rows = np.array([  # outer X, Y   inner X, Y   D middle, half depth, tilt in D
    (-90, 215.5, -84, 215.5, 17, 5, 0), (-97, 218, -76, 220, 17, 15, 0), (-102.5, 227, -68, 230, 17, 22, 0), (-110, 248, -65, 256, 14, 29, .05), (-119, 280, -67, 300, 11, 33, .1),
    (-128, 312, -70, 340, 11, 36, .15), (-139, 342, -75, 378, 10, 39, .2), (-150, 373, -81, 414, 10, 43, .27), (-162, 404, -88, 451, 10, 47, .33), (-171, 431, -94.5, 484, 10.5, 50.5, .38)])
t = np.linspace(0, len(rows)-1, 46); R = np.stack([smooth(np.arange(len(rows)), rows[:, k], t) for k in range(7)], 1); m = 72; a = np.arange(m)*2*pi/m; rr = []
for i, (xo, yo, xi, yi, dc, hd, td) in enumerate(R):
    c, s = np.cos(a), np.sin(a); g = i/45; w = 1+.035*g*np.cos(5*a+1)
    X = (xo+xi)/2+(xo-xi)/2*np.sign(c)*np.abs(c)**.92; D = dc+hd*s*w
    rr.append(np.stack([X, D, (yo+yi)/2+(X-(xo+xi)/2)*(yo-yi)/(xo-xi+1e-9)+td*(D-dc)+1.2*g*np.cos(3*a)], 1))
r = np.array(rr); v = r.reshape(-1, 3); f = grid_faces(len(r), m); v = np.vstack([v, r[0].mean(0)-[0, 0, .6]]); f += [(len(v)-1, (j+1) % m, j) for j in range(m)]
ctr = lambda v: np.stack([-88-smooth([215, 440], [0, 44], v[:, 2]), v[:, 0]*0+12, v[:, 2]+2], 1)
v, f, dt = thick(v, f, 1.8, ctr)
add('lengan_R', 'terakota', v, f, dt); vv, ff = mirror(v, f); add('lengan_L', 'terakota', vv, ff, dt)

# ------------------------------------------------------------------ head, neck, chest (kulit)
rows = np.array([  # front D, Y   back D, Y   half width, D of the widest place
    (4, 38, 12, 38, 4, 8), (-12, 42, 14, 42, 14, 4), (-28, 47, 26, 47, 23, 4), (-39, 54, 36, 54, 30, 4), (-43, 64, 42, 63, 33, 4), (-47, 74, 45, 73, 34.6, 3), (-50, 84, 47, 84, 35, 2),
    (-48.6, 92, 47, 93, 35, 1), (-46.6, 100, 46, 101, 35, 0), (-47.6, 108, 44, 108, 34.8, 0), (-50.2, 116, 41, 114, 34, 0), (-53, 124, 39, 119, 33, 0), (-55.5, 132, 33, 123, 31.8, 0), (-56, 140, 28, 126, 30.5, 0),
    (-57, 148, 24, 129, 29.4, 0), (-57.5, 155, 21, 131.5, 28.4, 0), (-54.5, 161.5, 19.5, 134, 27.2, 0), (-47, 164.6, 18.5, 137, 26, 0), (-37, 163, 17.8, 140, 25, 0), (-30, 162.5, 17.4, 143, 24.4, 0),
    (-26.5, 167, 17, 149, 24.2, 0), (-25, 174, 17, 158, 24.2, 0), (-24, 181, 18, 168, 25, 0), (-24, 188, 22, 178, 31, 2), (-26.5, 195, 28, 187, 46, 5), (-30, 203, 34, 197, 60, 8), (-35, 214, 40, 210, 74, 10),
    (-41, 230, 44, 228, 74, 9), (-47, 247, 45, 246, 70, 8), (-52, 262, 45, 262, 68, 7)])
t = np.linspace(0, len(rows)-1, 140); R = np.stack([smooth(np.arange(len(rows)), rows[:, k], t) for k in range(6)], 1); m = 120; a = np.arange(m)*2*pi/m
HX = 3.2                                                                            # the drawn head sits 3 px to the right
def head_ring(q, a, grow=0):
    fd, fy, bd, by, w, c = q; n = smooth([70, 92, 108, 128, 150], [2.25, 2.6, 2.6, 2.35, 2.2], fy) if fy < 160 else 2.25      # flat front plane at the eyes, then the side of the face
    x, d = sup(a, w+grow, fd-grow, bd+grow, c, n); k = (d-fd)/(bd-fd+1e-9); return x, d, fy+(by-fy)*np.clip(k, -.2, 1.2)
def relief(x, d, y, plain=False):
    """The shape of the face on the smooth head. plain = simplified copy, only used to decide where the shadow falls."""
    ax = np.abs(x); fr = step(-10, -28, d); az = np.degrees(np.arctan2(ax, -(d-2))); g = lambda v, m, s: np.exp(-((v-m)/s)**2)
    # nose: one ridge from the brow to a round tip, two wings, cut off underneath
    h = smooth([84, 88, 92, 96, 100, 106, 111, 115.2, 118.6, 121.2, 123.4, 125], [0, 1.2, 3.4, 5.4, 7.4, 11.0, 14.0, 15.4, 13.6, 8.6, 2.6, 0], y)
    w = smooth([84, 92, 98, 106, 113, 117, 125], [6.5, 4.6, 4.5, 5.3, 6.6, 6.8, 6.4], y)*(1.12 if plain else 1)
    f = h*np.exp(-(ax/w)**2.5)+5.6*g(ax, 7.0, 3.0)*g(y, 118.0, 3.3)*step(123.6, 120.6, y)
    f += smooth([124, 127, 129.5, 131.5, 134, 137, 141, 146, 152], [0, 1.6, 3.0, 1.0, 2.6, 2.4, -1.8, 0, 0], y)*g(x, 0, 11)*(0 if plain else 1)      # lips
    f += 1.7*g(ax, 0, 14)*g(y, 131, 8)+1.6*g(ax, 0, 11)*g(y, 155, 6)                                                                                # mouth and chin stand forward
    o = 2.5*g(y, 88.0, 4.2)*g(az, 20, 24)                                              # brow bone
    o -= 3.0*g(ax, 17.5, 9)*g(y, 98.5, 6)                                              # eye socket
    if not plain: o += 2.0*g(ax, 17.5, 7)*g(y, 100.6, 5)                               # the eyeball under the lids
    o += 3.3*g(az, 40, 15)*g(y, 111.0, 7)                                              # cheekbone
    o -= 1.5*g(az, 64, 13)*g(y, 91, 8)+1.6*g(az, 44, 12)*g(y, 125, 6)                  # temple and hollow under the cheekbone
    q = np.hypot(x, d-2)+1e-9; o = o*step(4, -10, d); return x+o*x/q, d-f*fr+o*(d-2)/q, y
ma = 200; u = np.arange(ma)*2*pi/ma; af = u-.72*np.sin(u)                              # more points at the front, where the face is
tt = np.r_[np.linspace(0, 5, 26)[:-1], np.linspace(5, 17.5, 118)[:-1], np.linspace(17.5, len(rows)-1, 52)]
RF = np.stack([smooth(np.arange(len(rows)), rows[:, k], tt) for k in range(6)], 1); rr = []; rp = []
for q in RF:
    x, d, y = head_ring(q, af); X, D, Y = relief(x, d, y); rr.append(np.stack([X+HX, D, Y], 1)); X, D, Y = relief(x, d, y, True); rp.append(np.stack([X+HX, D, Y], 1))
v, f = loft(rr); dt = np.tile([99., 0., 1.], (len(v), 1)); dt[:len(rr)*ma, 1] = np.repeat(np.where(tt > 18.6, -1., 0.), ma)
vp, fp = loft(rp); FACE_N = normals(vp, fp); FACE_N *= np.sign(np.sum(FACE_N*(vp-[HX, 0, 0])*[1, 1, 0])); add('kepala', 'kulit', v, f, dt)

# ears
for s, n in ((-1, 'telinga_R'), (1, 'telinga_L')):
    m1, m2 = 20, 28; rr = []
    for i in range(m1+1):
        u = i/m1*pi; r_ = math.sin(u)**.8; b = np.arange(m2)*2*pi/m2; ex = np.cos(b)*r_; ey = np.sin(b)*r_
        D = 5+ex*8.4*(1-.18*ey)-ey*1.5; Y = 118.5+ey*12.6; O = 40.5+(D-5)*.42-ey*1.6+math.cos(u)*2.1-(1-ex*ex-ey*ey)*1.2*(1 if u < pi/2 else 0)
        rr.append(np.stack([s*O+HX, D, Y], 1))
    v, f = loft(rr); add(n, 'kulit', v, f)

# ------------------------------------------------------------------ hair
line = [(-49, 62), (-33, 67), (-27, 78), (-21, 84), (-16, 92), (-13.5, 102), (-16, 112), (-13, 121), (-7, 126), (-2, 122), (-1.5, 108), (4, 104), (10, 107), (13.5, 116), (13, 128), (9, 134), (8, 146), (10, 154), (17, 158), (30, 160), (80, 160), (80, 60), (30, 60), (10, 50), (-60, 50), (-60, 62)]
line = np.vstack([spline(line[:20], 160), line[20:]])
rr = []
for q in R[:110]:
    x, d, y = head_ring(q, a, 4.2); rr.append(np.stack([x+HX, d, y], 1))
v, f = loft(rr); x, d, y = v.T; v, f = clip(v, f, sdf(line, d, y)); v, f, dt = thick(v, f, 4, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+5, v[:, 2]*0+100], 1)); dt[:, 1:2] = 0; dt[:, 0] = 99
H = [(v, f, dt)]
def lock(pts, r, flat=.62):
    p = spline([(*q, w) for q, w in zip(pts, r)], 26); p[:, 0] += HX; c = p[:, :3]-np.array([HX, 0, 95]); c[:, 2] *= .6
    v, f = tube(p[:, :3], np.stack([p[:, 3]*flat, p[:, 3]], 1), 12, flat=c/np.linalg.norm(c, axis=1)[:, None]); H.append((v, f, np.tile([99., 0, 1], (len(v), 1))))
# fringe: clumps swept to his right, parting above his left eye
lock([(18, -42, 60), (11, -56, 60), (3, -62, 63), (-4, -63, 70), (-7, -61, 75), (-12, -58, 79)], [5, 6.5, 6.5, 5, 3, .3])
lock([(8, -42, 59), (-6, -52, 61), (-18, -52, 66), (-28, -45, 73), (-34, -36, 83)], [5, 6.5, 7, 6, 3])
lock([(-4, -38, 60), (-18, -44, 64), (-29, -37, 72), (-35, -30, 84)], [6, 7, 7, 5])
lock([(-28, -39, 71), (-33, -35.5, 78), (-34.5, -33.5, 84), (-32.8, -35, 90)], [4, 4.2, 2.8, .3])
lock([(18, -42, 60), (14, -57, 58), (8, -66, 61), (4, -67, 67), (2, -66, 72), (-3, -65, 76)], [4.5, 6, 6, 4.8, 3, .3])
lock([(14, -50, 60), (10, -62, 62), (7, -68, 68), (8, -70, 74), (6, -73, 77)], [4, 4.5, 4, 2.4, .3])
lock([(16, -42, 59), (23, -46, 60), (30, -41, 66), (34, -34, 76), (35, -28, 88)], [4, 5, 6, 5, .4])
for q in (-1, 1): lock([(q*28, -30, 62), (q*36.5, -22, 74), (q*39, -15, 90), (q*38, -11, 104), (q*34.5, -12, 116)], [6, 8, 8, 6, 1])
lock([(28, -28, 61), (40, -29, 66), (47, -27, 72), (51.5, -26, 78), (54.5, -28, 83)], [4, 6, 5.5, 3, .3]); lock([(32, -22, 74), (43, -20, 83), (47.5, -18, 90), (50.5, -17, 94.5), (54, -18.5, 95)], [5, 6, 5, 3, .3])
lock([(-28, -28, 64), (-40, -24, 78), (-46, -19, 90), (-48, -17, 96), (-52.5, -17, 100)], [5, 7, 5.5, 3, .3]); lock([(-34, -19, 84), (-43, -15, 95), (-46, -12, 104), (-43, -10, 111)], [5, 6, 5, .5])
for s, j in ((-1, 0), (1, 1.5)):                                                     # curls at the nape
    lock([(s*33, 13, 118), (s*37, 12, 131), (s*42, 8, 138+j), (s*47, 5, 136+j)], [6, 6.5, 5, .5]); lock([(s*31, 13, 126), (s*34, 12, 142), (s*37, 9, 152-j), (s*42, 6, 151-j)], [6, 7, 5, .5])
    lock([(s*26, 14, 130), (s*27, 13, 148), (s*28, 11, 157+j), (s*32, 8, 160+j)], [6, 7, 5, .5]); lock([(s*17, 20, 132), (s*17, 20, 150), (s*17, 18, 162)], [8, 8, 1])
def join(L):
    vs, fs, ds, o = [], [], [], 0
    for v, f, d in L: vs.append(v); ds.append(d); fs += [tuple(i+o for i in q) for q in f]; o += len(v)
    return np.vstack(vs), fs, np.vstack(ds)
add('rambut', 'rambut', *join(H))

# ------------------------------------------------------------------ headscarf (serban)
Q = Table((34, 1, -1, 1, 0), (35, 12, -8, 12, 1), (37, 20, -14, 19, 1), (41, 28, -23, 27, 1), (46, 35.5, -33, 36, 2), (52, 40.5, -44.5, 43, 3), (58, 44, -46, 48, 5), (66, 46.5, -45, 52, 7), (76, 49, -38, 55, 13),
          (86, 51.5, -22, 57, 21), (102, 56, -8, 58, 25), (118, 58, 3, 60, 27), (140, 60, 6, 64, 30), (160, 63, 7, 66, 32), (178, 71, 9, 70, 38), (188, 78, 11, 75, 42), (198, 82, 14, 81, 46), (205, 78, 15, 84, 45), (212, 71, 16, 86, 43),
          (219, 66, 16, 87, 41.5), (226, 62, 16, 87, 40), (240, 57, 16, 85.5, 39), (262, 53.5, 16, 83, 38), (285, 54, 16, 79, 38), (300, 54, 16, 73, 38), (322, 54, 16, 68, 38))
def scarf(phi, y, grow=0):
    a, f, b, c = Q(y); x, d = sup(phi, a+grow, f-grow, b+grow, c, 2.1); g = step(105, 215, y)
    w = g*(3.4*np.cos(8*phi+.7)+2*np.cos(13*phi-.5))*step(60, 125, np.abs(np.degrees((phi+pi) % (2*pi)-pi))); return x+np.sin(phi)*w, d-np.cos(phi)*w
M3 = 220; ys = np.r_[34+7*np.linspace(0, 1, 9)**2, np.arange(42, 70, 1.5), np.arange(70, 325, 3.)]; ph = np.arange(M3)*2*pi/M3
v = np.vstack([np.stack([*scarf(ph, np.full(M3, y)), np.full(M3, y)], 1) for y in ys]); f = grid_faces(len(ys), M3); x, d, y = v.T
front = smooth([34, 50, 54, 58, 66, 75, 86, 94, 102, 110, 118, 135, 160, 180, 190, 200, 330], [-90, -60, -47, -38, -25, -15, -4, 2.5, 8, 11, 12.5, 13.5, 14, 17, 20, 24, 30], y)
tail = [(-110, 196), (-82, 196), (-58, 215), (-52, 230), (-52, 260), (-10, 289), (-9.5, 305), (11, 314), (13, 294), (49, 261), (46, 227), (66, 213), (82, 196), (110, 196), (110, -50), (-110, -50)]
tail = np.vstack([tail])
below = smooth([10, 24, 42, 61, 70, 74], [201, 200, 199, 217, 232, 420], d)                           # lower edge of the side flap, read from the side view
fld = np.minimum(np.where(y < 50, 9, d-front), np.minimum(np.where(d > 34, sdf(tail, x, y), 99), np.where(np.abs(x) > 63, below-y, 99)))
v, f = clip(v, f, fld); v, f, dt = thick(v, f, 2.4, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+np.where(v[:, 2] > 90, 0, 8), np.maximum(v[:, 2], 80)], 1)); dt[v[:, 2] < 40, 0] = 99; add('serban', 'serban', v, f, dt)

# ------------------------------------------------------------------ twisted band (tali)
n = 360; ph = np.arange(n)*2*pi/n; y = np.full(n, 70.)
for _ in range(60): x, d = scarf(ph, y, 3.2); y = .5*y+.5*(46+(d+40)*.54)
c = np.stack([x, d, y], 1); Tn = np.roll(c, -1, 0)-np.roll(c, 1, 0); Tn /= np.linalg.norm(Tn, axis=1)[:, None]
out = c-c.mean(0); out -= Tn*np.sum(out*Tn, 1)[:, None]; out /= np.linalg.norm(out, axis=1)[:, None]; up = np.cross(Tn, out)
L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([c, c[:1]]), axis=0), axis=1))][:-1]; tot = L[-1]+np.linalg.norm(c[0]-c[-1]); m = 28; TURN = 6; rr = []; dd = []
for i in range(n):
    tw = 2*pi*TURN*L[i]/tot; b = np.arange(m)*2*pi/m+tw; p = (b-tw)/pi                            # two strands: a groove at every whole number
    lobe = np.abs(np.sin(pi*p)); r_ = 4.5+1.9*lobe**.6
    rr.append(c[i]+np.outer(np.cos(b)*r_*.78, out[i])+np.outer(np.sin(b)*r_*1.02, up[i])); dd.append(np.stack([np.sin(pi*p)*4.6, b*0, b*0+1], 1))
r = np.array(rr); v = r.reshape(-1, 3); f = grid_faces(n, m); f += [((n-1)*m+j, (n-1)*m+(j+1) % m, (j+1) % m, j) for j in range(m)]
add('tali_kepala', 'tali', v, orient(v, f), np.vstack(dd))

# ------------------------------------------------------------------ belt, knot, hanging ends (sabuk)
B = []; n = 160; ph = np.arange(n)*2*pi/n; m = 14
for yc in (391.6, 402.6):
    x, d = tunic(ph, np.full(n, yc), 3.2); c = np.stack([x, d, np.full(n, yc)], 1); o = np.stack([np.sin(ph), -np.cos(ph), 0*ph], 1); b = np.arange(m)*2*pi/m
    r = np.array([c[i]+np.outer(np.cos(b)*4.6, o[i])+np.outer(np.sin(b)*5.7, [0, 0, 1]) for i in range(n)]); v = r.reshape(-1, 3); f = grid_faces(n, m)
    f += [((n-1)*m+j, (n-1)*m+(j+1) % m, (j+1) % m, j) for j in range(m)]; B.append((v, orient(v, f), np.stack([np.tile(np.cos(b)*5, n), np.zeros(n*m), np.ones(n*m)], 1)))
add('sabuk', 'sabuk', *join(B))
rr = []
for u in np.linspace(.03, pi-.03, 22):
    b = np.arange(32)*2*pi/32; rr.append(np.stack([19.5+16*np.sin(u)*np.cos(b), -73+9.5*np.cos(u)+0*b, 401+15.5*np.sin(u)*np.sin(b)], 1))
v, f = loft(rr); E = [(v, f, np.tile([99., 0, 1], (len(v), 1)))]
def strap(pts, w, t, flat, taper=None, fray=False):
    p = spline(pts, 40); m = 20; b = np.arange(m)*2*pi/m; T_ = np.gradient(p, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; rr = []
    F = np.asarray(flat, float); F = np.tile(F, (len(p), 1)) if F.ndim == 1 else F
    for i in range(len(p)):
        U = F[i]-T_[i]*np.dot(F[i], T_[i]); U /= np.linalg.norm(U); N = np.cross(T_[i], U); k = 1 if taper is None else np.interp(i/(len(p)-1), *taper)
        cb, sb = np.cos(b), np.sin(b); q = p[i]+np.outer(np.sign(cb)*np.abs(cb)**.45*w*k, U)+np.outer(np.sign(sb)*np.abs(sb)**.7*t, N)
        if fray and i == len(p)-1: q = q+np.outer(1.8*np.cos(cb*w*1.15), T_[i])
        rr.append(q)
    return loft(rr)
for pts in ([(14.5, -74, 408), (11, -80, 440), (8.5, -84, 480), (7.5, -87.5, 533)], [(21, -73, 408), (24, -78.5, 440), (26.5, -82, 500), (27.5, -86, 575)]):
    v, f = strap(pts, 7, 2.6, (1, 0, 0), ([0, .15, .5, 1], [.62, .8, .92, 1.05]), True); E.append((v, f, np.tile([99., 0, 1], (len(v), 1))))
add('simpul', 'sabuk', *join(E))

# ------------------------------------------------------------------ arms and hands
def tubeR(pts, n=30, m=16, flat=(1, 0, 0)):
    p = spline(pts, n); return tube(p[:, :3], p[:, 3:5], m, flat=np.array(flat, float))
# The hand is built in its own space: a = along the fingers, b = towards the thumb side, c = out of the palm. Straight fingers, a little spread, so that every joint can bend cleanly.
WR = np.array([-149., -11.5, 497.]); _a = np.array([-7., -6.5, 48.]); _a /= np.linalg.norm(_a); _c = np.array([1., 0, 0]); _c -= _a*np.dot(_a, _c); _c /= np.linalg.norm(_c); _b = np.cross(_a, _c); _b *= -np.sign(_b[1])
def hand(p): p = np.asarray(p, float); return WR+p[..., :1]*_a+p[..., 1:2]*_b+p[..., 2:3]*_c
FINGER = {  # knuckle place, spread (degrees to the thumb side), lengths of the three pieces, radius at knuckle, middle, end, tip
    'telunjuk': ((49.5, 14.6, -.6), 5.5, (20, 13, 10.5), (5.5, 5.0, 4.5, 3.7)), 'tengah': ((52, 4.6, -1.4), 1.0, (22, 14.5, 11), (5.6, 5.1, 4.6, 3.8)),
    'manis': ((50, -5.4, -1.0), -4.0, (20.5, 13.5, 11), (5.3, 4.8, 4.4, 3.6)), 'kelingking': ((45.5, -14.4, .4), -9.5, (16, 10, 9.5), (4.7, 4.2, 3.8, 3.1))}
THUMB = np.array([(7, 11, 3.5), (27.5, 23.5, 8.0), (42.5, 30.5, 10.5), (54.5, 34.5, 11.5)]); THUMB_R = (8.2, 6.6, 5.6, 4.3)
CHAIN = {}
for k, (p, sp, L_, r_) in FINGER.items(): d_ = np.array([math.cos(rad(sp)), math.sin(rad(sp)), 0.]); CHAIN[k] = (np.array([np.array(p)+d_*q for q in np.r_[0, np.cumsum(L_)]]), r_)
CHAIN['jempol'] = (THUMB, THUMB_R)
def blob(c, r, n=14, m=22):
    a = np.arange(m)*2*pi/m; return loft([hand(np.stack([c[0]+r[0]*math.cos(t)+0*a, c[1]+r[1]*math.sin(t)*np.cos(a), c[2]+r[2]*math.sin(t)*np.sin(a)], 1)) for t in np.linspace(.05, pi-.05, n)])
def hand_shapes():
    A = [tubeR([(-121, 8.5, 397, 8.5, 9.5), (-124, 6.5, 412, 12.2, 14.4), (-131, 0, 447, 12.8, 15.2), (-140.5, -6.5, 474, 11, 13.2), (-146, -10, 489, 9.9, 11.9), (-149, -11.5, 498, 9.6, 11.8), (-150.2, -12.6, 506, 9.2, 12.4)], 44, 24)]; b = np.arange(36)*2*pi/36; rr = []
    for u, hb, hc, cb, cc in spline([(-12, 11.0, 9.0, 0, 0), (-2, 11.8, 8.8, -.2, 0), (8, 14.0, 8.6, -.4, 0), (19, 16.8, 8.4, -.2, 0), (31, 19.0, 8.0, 0, -.2), (43, 20.2, 7.2, -.2, -.6), (50, 18.8, 6.2, -.2, -1.0), (55, 14.5, 4.6, -.3, -1.0)], 34):
        cb_, sb_ = np.cos(b), np.sin(b); rr.append(hand(np.stack([u-1.6*np.abs(cb_)**2*(u > 40), cb+hb*np.sign(cb_)*np.abs(cb_)**.8, cc+hc*np.sign(sb_)*np.abs(sb_)**.85], 1)))
    A += [loft(rr), blob((23, 12.5, 5.2), (19, 9.6, 7.0)), blob((25, -11.5, 3.6), (24, 6.8, 6.0)), blob((46, 0, 2.6), (7.5, 18, 4.4))]                       # palm, ball of the thumb, outer edge, pads under the fingers
    for k, (q, r_) in CHAIN.items():
        t = np.linspace(0, 1, 34); L_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; L_ /= L_[-1]; c = np.stack([np.interp(t, L_, q[:, i]) for i in range(3)], 1); r = smooth(L_, r_, t)
        for x in L_[1:3]: r = r+.32*np.exp(-((t-x)/.045)**2)                          # joints are a touch thicker
        r = r-.25*np.exp(-((t-(L_[0]+L_[1])/2)/.10)**2); A.append(tube(hand(c), np.stack([r*1.0, r*.94], 1), 18, flat=_b))
        if k != 'jempol': A.append(tube(hand(np.array([(18, q[0][1]*.55, -1.2), (34, q[0][1]*.82, -1.8), tuple(q[0]+[0, 0, -.6])])), np.array([4.0, 4.6, r_[0]+.35]), 14, flat=_b))   # bones on the back of the hand, knuckles
    return A
def one_skin(shapes, voxel, ratio):
    """grow separate shapes into one skin (Blender: voxel remesh, smooth, thin out)"""
    v, f, _ = join([(v, f, v[:, :1]*0) for v, f in shapes]); me = bpy.data.meshes.new('x'); me.from_pydata((v*.01).tolist(), [], f); ob = bpy.data.objects.new('x', me); bpy.context.scene.collection.objects.link(ob)
    a = ob.modifiers.new('a', 'REMESH'); a.mode = 'VOXEL'; a.voxel_size = voxel*.01; b = ob.modifiers.new('b', 'SMOOTH'); b.factor = .5; b.iterations = 9; c = ob.modifiers.new('c', 'DECIMATE'); c.ratio = ratio
    m = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); V_ = np.empty(len(m.vertices)*3, 'f4'); m.vertices.foreach_get('co', V_); F_ = [tuple(p.vertices) for p in m.polygons]; bpy.data.objects.remove(ob); return V_.reshape(-1, 3).astype(float)*100, F_
def pen(v, nrm, line, front, thin=1.):
    """signed distance to a drawn line on the skin; 99 away from it. The line thins out at both ends."""
    c = hand(spline(line, 40)); all_, all_n = v, nrm; cand = np.nonzero(((v > c.min(0)-5) & (v < c.max(0)+5)).all(1))[0]; v, nrm = v[cand], nrm[cand]; res = np.full(len(all_), 99.); T_ = np.gradient(c, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; d = v[:, None]-c[None]; k = np.argmin((d**2).sum(2), 1); d = d[np.arange(len(v)), k]; s = np.cross(nrm, T_[k]); s /= np.linalg.norm(s, axis=1)[:, None]+1e-9; lat = (d*s).sum(1); e = np.minimum(k, 39-k)
    res[cand] = np.where((nrm@front > .25) & (np.linalg.norm(d, axis=1) < 5) & (e > 0), lat*thin*(1+2.2*np.exp(-e/3.)), 99.); return res
v, f = one_skin(hand_shapes(), .62, .22); f = orient(v, f); nn = normals(v, f); nn *= np.sign(np.sum(nn*(v-hand(np.array([30., 0, 0]))))); hl = [((8, 9, 9), (20, 4.6, 12), (31, 6.0, 12), (37, 11.0, 11)), ((39.5, 7, 10), (35.5, 0, 11), (31, -8, 11), (28.5, -14, 10)), ((38, -17, 9), (41, -6, 10), (46.5, 3, 9), (49.5, 8.6, 7))]
ink = np.full(len(v), 99.); PALM = _c; near = lambda a, b: np.where(np.abs(a) < np.abs(b), a, b)
for q in hl: ink = near(ink, pen(v, nn, q, PALM, 1.7))                                 # lines of the palm
for k, (q, r_) in CHAIN.items():
    dq = (q[3]-q[2])/np.linalg.norm(q[3]-q[2]); sdw = np.array([-dq[1], dq[0], 0.]); up_ = np.array([0, 0, 1.]) if k != 'jempol' else np.array([-.30, .50, .80])/np.linalg.norm([-.30, .50, .80])
    if k == 'jempol': sdw = np.cross(up_, dq); sdw /= np.linalg.norm(sdw)
    for x in ((1, 2) if k != 'jempol' else (2,)): c = q[x]+up_*r_[x]; ink = near(ink, pen(v, nn, [c-sdw*r_[x]*.62, c+dq*.5, c+sdw*r_[x]*.62], up_@np.stack([_a, _b, _c]), 2.0))      # creases where the fingers bend
    tip = q[3]+dq*r_[3]*.15; w = r_[3]*.74; bk = -up_; c = lambda t, s_: tip+dq*t+sdw*s_*w+bk*r_[3]*.8; ink = near(ink, pen(v, nn, [c(1.2, -1), c(-3.4, -1.02), c(-5.6, -.55), c(-6.2, 0), c(-5.6, .55), c(-3.4, 1.02), c(1.2, 1)], bk@np.stack([_a, _b, _c]), 1.9))       # nail
HAND = (v, f, ink)
for s, n in ((1, 'R'), (-1, 'L')):
    vv, ff = (v, f) if s > 0 else mirror(v, f); add('tangan_'+n, 'kulit', vv, ff, np.stack([ink, 0*ink, 0*ink+1], 1))

# ------------------------------------------------------------------ legs, feet, sandals
TOE = rad(20); AX, AD = -66., 8.
def fw(s, t, y, side):
    """foot space (s forward from the ankle, t outward, y) -> sheet space, for his right foot (left in the picture)"""
    s = np.asarray(s, float); t = np.asarray(t, float); X = AX-np.sin(TOE)*s-np.cos(TOE)*t; D = AD-np.cos(TOE)*s+np.sin(TOE)*t; return np.stack([X*side, D, np.broadcast_to(y, X.shape)+0.], -1)
FT = np.array([(-23, 8, 6, 0), (-21, 13, 14, 0), (-16, 16, 26, 0), (-8, 17.4, 40, 0), (2, 17.6, 45, 0), (13, 18, 41, .5), (26, 19.4, 33.5, 1), (40, 21.4, 26.5, 2), (54, 23, 20, 3), (68, 23.6, 14.5, 4.6), (80, 23, 11.8, 3.6), (89, 19.5, 10, 0), (95, 13, 7.6, -4.5), (98, 6, 4, -8)])
TOES = ((-4.4, 74, 94), (5, 76, 94), (13.6, 74, 90), (21, 69, 84))                 # lines between the toes: t, start, end
def foot(s, u, grow=0):
    """surface of the foot: u 0 = inner ground, 1 = outer ground, over the top"""
    w, h, c = [smooth(FT[:, 0], FT[:, k], s) for k in (1, 2, 3)]; b = pi*np.asarray(u); cb, sb = np.cos(b), np.sin(b)
    return s, c-(w+grow)*np.sign(cb)*np.abs(cb)**.75, 965.5-(h+grow)*np.abs(sb)**.85
LG = ((800, 1.12, -2), (850, 1.05, -1), (880, 1.0, 0), (887, .99, 0), (888, .99, 0), (900, .98, 1), (915, 1.0, 1), (930, 1.06, 0), (942, 1.1, -1)); LEG = [q[0] for q in LG]
for side, n in ((1, 'R'), (-1, 'L')):
    F = []; b = np.arange(30)*2*pi/30
    rr = [np.stack([side*(AX+15.2*w*np.cos(b)), AD+dd+19*w*np.sin(b), 0*b+y], 1) for y, w, dd in LG]
    F.append(loft(rr)); rr = []
    dt = [np.stack([0*b+99, np.full(30, 1. if y < 887.5 else 0.), 0*b+1], 1) for y in LEG for _ in (0,)]; dt = np.vstack(dt+[[[99, 1, 1]], [[99, 0, 1]]]); F = [(*F[0], dt)]; ds = []
    for s in np.r_[-22.8, -22, np.linspace(-21, 60, 28), np.linspace(61, 97, 40), 97.8]:
        u = np.linspace(0, 1, 90); sf, tf, yf = foot(np.full(90, s), u); a1 = fw(sf, tf, yf, side); u2 = np.linspace(1, 0, 8)[1:-1]; g = a1[-1]+(a1[0]-a1[-1])*(1-u2)[:, None]; rr.append(np.vstack([a1, g]))
        tb = np.array([q[0] for q in TOES]); k = np.argmin(np.abs(tf[:, None]-tb), 1); l = (tf-tb[k])*(-1.)**k*(1+3*step(8, 0, s-np.array([q[1] for q in TOES])[k])); l = np.where((yf > 964.6) | (s < np.array([q[1] for q in TOES])[k]), 99, l); ds.append(np.r_[l, np.full(6, 99.)])
    d = np.r_[np.concatenate(ds), 99, 99]; F.append((*loft(rr), np.stack([d, d*0, d*0+1], 1)))
    add('kaki_'+n, 'kulit', *join(F), bones=[len(q[0]) for q in F])
    Z = []; oc = spline([(-27, 0), (-24, -13), (-8, -19), (14, -19.5), (38, -21.5), (64, -23.5), (88, -23), (100, -14), (101.5, -3), (97, 13), (85, 27), (66, 33.5), (42, 28.5), (12, 20.5), (-10, 19.5), (-24, 13), (-27, 0)], 81)[:-1]
    rr = []; ce = oc.mean(0)
    for y, k in ((964.6, -.9), (965.2, 0), (970.5, .3), (975.6, 0), (976.4, -1)):
        o = oc-ce; o = o*(1+k/np.linalg.norm(o, axis=1))[:, None]+ce; rr.append(fw(o[:, 0], o[:, 1], y, side))
    sole = loft(rr)
    def band(s0, s1, w, t=1.9, u0=0., u1=1., bend=0.):
        u = np.linspace(u0, u1, 40); s = s0+(s1-s0)*u+bend*np.sin(pi*u); P = fw(*foot(s, u, 1.2), side); P[:, 2] = np.minimum(P[:, 2], 968); P2 = fw(*foot(s+2, u, 1.2), side); fl = P2-P
        return strap(P, w, t, fl)
    Z.append(band(58, 38, 6.8, bend=2))
    # strap round the ankle, lower at the heel; its two legs down to the sole
    b = np.arange(48)*2*pi/48; m = 14; e = np.arange(m)*2*pi/m; rr = []
    for q in b:
        yb = 921+6.5*np.sin(q); c = np.array([side*(AX+18.6*np.cos(q)), AD+.5+21.6*np.sin(q)-1.5, yb]); o = np.array([side*np.cos(q), np.sin(q), 0]); rr.append(c+np.outer(np.cos(e)*2.4, o)+np.outer(np.sign(np.sin(e))*np.abs(np.sin(e))**.6*5.6, [0, 0, 1]))
    r = np.array(rr); v = r.reshape(-1, 3); f = grid_faces(48, m)+[(47*m+j, 47*m+(j+1) % m, (j+1) % m, j) for j in range(m)]; Z.append((v, orient(v, f)))
    for t in (-1, 1):
        top = fw(-12, t*18.4, 929, side); low_ = fw(8, t*18.8, 966, side); mid_ = fw(-3, t*19.6, 947, side); Z.append(strap([top, mid_, low_], 4.4, 1.7, fw(10, 0, 0, side)-fw(0, 0, -4, side)))
    Z = [(v, f, np.tile([99., 0, 1], (len(v), 1))) for v, f in Z]; dt = np.tile([99., 0, 1], (len(sole[0]), 1)); dt[:, 0] = np.abs(sole[0][:, 2]-965.4)         # a line along the top edge of the sole
    add('sandal_'+n, 'sandal', *join(Z+[(*sole, dt)]))

# trousers in the dark tone of the robe: only seen when the robe flies up
for side, n in ((1, 'R'), (-1, 'L')):
    q = spline([(-47, 4, 556, 20, 22), (-49, 3, 590, 23, 26), (-55, 1, 670, 23, 26), (-57, 2, 705, 21.5, 24.5), (-61, 6, 770, 20.5, 24), (-64.5, 8, 835, 18.6, 22.4), (-65.2, 8, 846, 18.2, 22)], 60); b = np.arange(30)*2*pi/30
    v, f = loft([np.stack([side*(p[0]+p[3]*np.cos(b)), p[1]+p[4]*np.sin(b), p[2]+0*b], 1) for p in q]); add('celana_'+n, 'terakota', v, f, np.tile([99., 1, .8], (len(v), 1)))

# ------------------------------------------------------------------ bones
J = {  # name: (head, tail, parent)
    'akar': ((0, 0, 975), (0, 0, 940), None), 'pinggul': ((0, 2, 470), (0, 2, 405), 'akar'), 'perut': ((0, 2, 405), (0, 4, 320), 'pinggul'), 'dada': ((0, 4, 320), (0, 6, 205), 'perut'),
    'leher': ((2, 2, 192), (2, -4, 150), 'dada'), 'kepala_tulang': ((2, -4, 150), (2, 0, 40), 'leher'), 'serban_bawah': ((0, 55, 150), (0, 70, 300), 'dada')}
for s, n in ((-1, 'R'), (1, 'L')):
    J['bahu_'+n] = ((s*20, 8, 215), (s*78, 14, 224), 'dada'); J['lengan_atas_'+n] = ((s*84, 14, 232), (s*120, 9, 390), 'bahu_'+n); J['lengan_bawah_'+n] = ((s*120, 9, 390), (s*149, -11.5, 497), 'lengan_atas_'+n)
    J['kain_lengan_'+n] = ((s*120, 9, 390), (s*133, 10, 458), 'lengan_atas_'+n)                  # the wide sleeve hangs by itself
    J['telapak_'+n] = ((s*149, -11.5, 497), tuple(hand(np.array([44., 0, 0]))*[-s, 1, 1]), 'lengan_bawah_'+n)
    for k, (q, _) in CHAIN.items():
        for i in range(3): J['%s%d_%s' % (k, i+1, n)] = (tuple(hand(q[i])*[-s, 1, 1]), tuple(hand(q[i+1])*[-s, 1, 1]), 'telapak_'+n if i == 0 else '%s%d_%s' % (k, i, n))
    J['paha_'+n] = ((s*42, 2, 480), (s*56, 2, 700), 'pinggul'); J['betis_'+n] = ((s*56, 2, 700), (s*66, 8, 925), 'paha_'+n); J['telapak_kaki_'+n] = ((s*66, 8, 925), (s*88, -62, 965), 'betis_'+n)
def weights(name, v, cnt):
    """which bone moves which point: {bone: weight per point}"""
    x, d, y = v.T; n = len(v); one = np.ones(n); base = name.split('_')[0]; s = name[-1]
    if name in ('telinga_L', 'telinga_R', 'rambut', 'tali_kepala'): return {'kepala_tulang': one}
    if name == 'kepala': a = step(178, 150, y+(d+10)*.25); b = step(196, 180, y); return {'kepala_tulang': a, 'leher': (1-a)*b, 'dada': (1-a)*(1-b)}
    if name == 'serban': a = step(112, 192, y); return {'kepala_tulang': 1-a, 'serban_bawah': a}
    if name == 'sabuk': a = step(415, 540, y); return {'pinggul': one}
    if base in ('tunik', 'rompi', 'simpul'):
        up = step(345, 285, y); lo = step(395, 420, y); w = {'dada': up, 'perut': (1-up)*(1-lo)}
        leg = step(440, 640, y); q_ = 35+43*step(480, 700, y); L_ = step(-q_, q_, x); sh = step(620, 760, y); w['pinggul'] = lo*(1-leg)
        for k, q in (('R', 1-L_), ('L', L_)): w['paha_'+k] = lo*leg*q*(1-sh); w['betis_'+k] = lo*leg*q*sh
        return w
    if base == 'lengan': a = step(355, 425, y); return {'lengan_atas_'+s: 1-a, 'kain_lengan_'+s: a}
    if base == 'tangan':
        p = v*[-1, 1, 1] if s == 'L' else v; q = np.stack([(p-WR)@_a, (p-WR)@_b, (p-WR)@_c], 1); h = step(-11, 9, q[:, 0]); a = step(365, 415, y)*0+1; W = {'lengan_bawah_'+s: 1-h, 'telapak_'+s: h.copy()}; best = np.full(n, 1e9); who = np.full(n, -1); names = list(CHAIN)
        for i, k in enumerate(names):                                                  # nearest finger, measured from its bones
            c, r_ = CHAIN[k]; d = np.full(n, 1e9)
            for e in range(3): ab = c[e+1]-c[e]; t = np.clip(((q-c[e])@ab)/(ab@ab), 0, 1); d = np.minimum(d, np.linalg.norm(q-c[e]-t[:, None]*ab, axis=1)-np.interp(e+t, range(4), r_))
            m = d < best; best[m] = d[m]; who[m] = i
        for i, k in enumerate(names):
            c, r_ = CHAIN[k]; m = who == i; D_ = [(c[e+1]-c[e])/np.linalg.norm(c[e+1]-c[e]) for e in range(3)]; soft = (4.2, 3.2, 2.8) if k != 'jempol' else (9, 4.0, 3.2)
            bend = [c[0]+D_[0]*(3.0 if k != 'jempol' else 4), c[1], c[2]]; ax = [D_[0], D_[0]+D_[1], D_[1]+D_[2]]; g = [step(-soft[e], soft[e], (q-bend[e])@(ax[e]/np.linalg.norm(ax[e])))*m for e in range(3)]
            if k == 'jempol': g[0] = g[0]*step(9, 1.5, np.linalg.norm(q-c[0]-np.clip((q-c[0])@D_[0], 0, 99)[:, None]*D_[0], axis=1)-7.5)
            tot = g[0]*W['telapak_'+s]; W['telapak_'+s] = W['telapak_'+s]-tot; W['%s1_%s' % (k, s)] = tot*(1-g[1]); W['%s2_%s' % (k, s)] = tot*g[1]*(1-g[2]); W['%s3_%s' % (k, s)] = tot*g[1]*g[2]
        return W
    if base == 'celana': a = step(690, 712, y); return {'paha_'+s: 1-a, 'betis_'+s: a}
    if base in ('kaki', 'sandal'): a = step(905, 928, y) if base == 'kaki' else one; return {'betis_'+s: 1-a, 'telapak_kaki_'+s: a}
    raise ValueError(name)

# ------------------------------------------------------------------ into Blender
bpy.ops.wm.read_factory_settings(use_empty=True)
def B3(p): p = np.asarray(p, float); return np.stack([p[..., 0]*S, p[..., 1]*S, (975-p[..., 2])*S], -1)
COL = {'kulit': (207, 125, 70), 'rambut': (47, 32, 26), 'serban': (240, 210, 175), 'tali': (168, 120, 78), 'terakota': (175, 80, 49), 'nila': (62, 58, 80), 'sabuk': (184, 136, 84), 'sandal': (85, 52, 37)}
MAT = {}
for k, c in COL.items():
    m = bpy.data.materials.new(k); lin = [((q/255+.055)/1.055)**2.4 for q in c]; m.diffuse_color = (*lin, 1); m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value = (*lin, 1); b.inputs['Roughness'].default_value = 1; MAT[k] = m
arm = bpy.data.armatures.new('rangka'); rig = bpy.data.objects.new('rangka', arm); bpy.context.scene.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
for k, (h, t, p) in J.items():
    e = arm.edit_bones.new(k); e.head = B3(h); e.tail = B3(t)
    if p: e.parent = arm.edit_bones[p]
bpy.ops.object.mode_set(mode='OBJECT'); tot = 0
for name, mat, v, f, data, cnt in PARTS:
    me = bpy.data.meshes.new(name); me.from_pydata(B3(v).tolist(), [], f); me.materials.append(MAT[mat]); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    at = me.attributes.new('_data', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', data.astype('f').ravel())
    if name == 'kepala':                                              # direction of the simplified face, for a clean shadow (already in glTF axes)
        at = me.attributes.new('_sn', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', np.stack([FACE_N[:, 0], -FACE_N[:, 2], -FACE_N[:, 1]], 1).astype('f').ravel())
    me.update(); bad = me.validate(verbose=False)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); ob.parent = rig; mo = ob.modifiers.new('rangka', 'ARMATURE'); mo.object = rig
    W = weights(name, v, cnt); s = sum(W.values()); assert np.all(np.abs(s-1) < 1e-6), (name, s.min(), s.max())
    for b, w in W.items():
        g = ob.vertex_groups.new(name=b)
        for i in np.nonzero(w > 1e-4)[0]: g.add([int(i)], float(w[i]), 'REPLACE')
    tri = sum(len(q)-2 for q in f); tot += tri; print('%-12s %-9s points %6d  triangles %6d%s' % (name, mat, len(v), tri, '  REPAIRED' if bad else ''))
print('triangles', tot)
bpy.context.scene.render.engine = 'BLENDER_WORKBENCH'
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'penggembala.blend'))
bpy.ops.export_scene.gltf(filepath=os.path.join(HERE, 'www', 'penggembala.glb'), export_format='GLB', export_attributes=True, export_apply=False, export_animations=False, export_texcoords=False, export_yup=True)
print('SAVED %.1f s' % (time.time()-T0))
