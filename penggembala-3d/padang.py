"""The shepherd's pasture: a set in the same drawn style.
   blender -b --factory-startup --python-exit-code 1 --python padang.py   ->  padang.blend, www/padang.glb

Written in metres, in the axes of the web page: x = right, y = up, z = toward the camera. He stands at 0, 0, 0 and looks to +z.
Every point carries: _n (direction used for light), _arah (where the ink line grows), _data (forced shade, line thickness, how far the line is pushed back),
_lain (small colour change, distance to a colour border, -)."""
import bpy, bmesh, os, math, time, numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
T0 = time.time(); HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(11); pi = math.pi
A = lambda *p: np.array(p, float)
def unit(v): v = np.asarray(v, float); return v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def step(a, b, x): t = np.clip((np.asarray(x, float)-a)/(b-a), 0, 1); return t*t*(3-2*t)
def spline(p, n):
    p = np.asarray(p, float); q = np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]]); o = []
    for i in range(1, len(q)-2):
        t = np.linspace(0, 1, 16, endpoint=False)[:, None]; a, b, c, d = q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o = np.vstack(o+[p[-1:]]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o[:, :3], axis=0), axis=1))]; return np.stack([np.interp(np.linspace(0, L[-1], n), L, o[:, k]) for k in range(o.shape[1])], 1)
def tris(f): return np.array([(q[0], q[i], q[i+1]) for q in f for i in range(1, len(q)-1)], int)
def normals(v, f): t = tris(f); c = np.cross(v[t[:, 1]]-v[t[:, 0]], v[t[:, 2]]-v[t[:, 0]]); n = np.zeros_like(v); [np.add.at(n, t[:, k], c) for k in range(3)]; return unit(n)
def outward(v, f): t = tris(f); return [q[::-1] for q in f] if np.einsum('ij,ij->', v[t[:, 0]], np.cross(v[t[:, 1]], v[t[:, 2]])) < 0 else f

PARTS = {}
def add(mat, v, f, n=None, arah=None, gelap=0, tebal=1, mundur=0, warna=0, zona=-9, tutup=True):
    v = np.asarray(v, float); f = [tuple(int(i) for i in q) for q in f]
    if tutup: f = outward(v-v.mean(0), f)
    n = normals(v, f) if n is None else np.broadcast_to(n, v.shape); arah = n if arah is None else arah; full = lambda x: np.broadcast_to(np.asarray(x, float), (len(v),))
    PARTS.setdefault(mat, []).append((v, f, n, arah, np.stack([full(gelap), full(tebal), full(mundur)], 1), np.stack([full(warna), full(zona), full(0)], 1))); return v, f

# ------------------------------------------------------------------ shapes
def grid(n, m, wrap=False): return [(i*m+j, i*m+(j+1) % m, (i+1)*m+(j+1) % m, (i+1)*m+j) for i in range(n-1) for j in range(m if wrap else m-1)]
def tube(path, r, m=10, groove=None):
    p = np.asarray(path, float); n = len(p); r = np.broadcast_to(np.asarray(r, float), (n,)); T = unit(np.gradient(p, axis=0)); u = A(.93, .11, .35); a = np.arange(m)*2*pi/m; R = []
    for i in range(n):
        u = unit(u-T[i]*np.dot(u, T[i])); w = np.cross(T[i], u); k = 1 if groove is None else groove(a, i/(n-1)); R.append(p[i]+(np.cos(a)*r[i]*k)[:, None]*u+(np.sin(a)*r[i]*k)[:, None]*w)
    v = np.vstack(R+[p[:1]-T[0]*r[0]*.25, p[-1:]+T[-1]*r[-1]*.25]); k = n*m; return v, grid(n, m, True)+[(k, (j+1) % m, j) for j in range(m)]+[(k+1, (n-1)*m+j, (n-1)*m+(j+1) % m) for j in range(m)]
def lathe(rows, at, m=28):
    """rows go from the bottom up along the outside, then down the inside; faces look out"""
    R = np.array(rows, float); a = np.arange(m)*2*pi/m; v = np.vstack([np.stack([at[0]+np.cos(a)*r, np.full(m, at[1]+y), at[2]+np.sin(a)*r], 1) for r, y in R]); f = grid(len(R), m, True); return v, [q[::-1] for q in f]
def hull(p, bevel, seg=2):
    b = bmesh.new(); [b.verts.new(q) for q in p]; r = bmesh.ops.convex_hull(b, input=b.verts); bmesh.ops.delete(b, geom=list({e for e in r['geom_interior']+r['geom_unused'] if isinstance(e, bmesh.types.BMVert)}), context='VERTS')
    bmesh.ops.dissolve_limit(b, angle_limit=.12, verts=b.verts, edges=b.edges); bmesh.ops.bevel(b, geom=list(b.edges)+list(b.verts), offset=bevel, segments=seg, profile=.6, affect='EDGES', clamp_overlap=True); b.verts.index_update()
    v = np.array([q.co[:] for q in b.verts]); f = [tuple(q.index for q in x.verts) for x in b.faces]; b.free(); return v, f
def turned(a): c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
def garis(p, tebal=.7, mat='garis'):
    """one pen stroke: a hair-thin tube, thick in the middle, thin at the ends; its width is given on the page"""
    p = np.asarray(p, float); n = len(p); v, f = tube(p, .0006, 4); w = np.r_[np.repeat(np.sin(np.linspace(.12, pi-.05, n))**.7, 4), .1, .1]; add(mat, v, f, tebal=tebal*w, mundur=-.012)
def crack(v, f, k=1, size=.5, tebal=.6):
    """k short pen lines lying on a stone, on the sides that can be seen"""
    B = BVHTree.FromPolygons(v.tolist(), f); c = v.mean(0); ext = np.ptp(v, axis=0)
    for _ in range(k):
        d = unit(A(rng.uniform(-1, 1), rng.uniform(.1, .9), rng.uniform(-.2, 1))); h = B.find_nearest(Vector(c+d*ext)); q, nn = np.array(h[0]), np.array(h[1]); t = unit(np.cross(nn, rng.normal(size=3))+A(0, -.5, 0)); t = unit(t-nn*np.dot(t, nn)); L = ext.min()*size*rng.uniform(.6, 1.2); s = np.cross(nn, t); path = [q+t*L*x+s*L*.13*rng.normal() for x in np.linspace(-.5, .5, 4)]
        garis([np.array(B.find_nearest(Vector(z))[0])+nn*.002 for z in spline(path, 9)], tebal)
def rock(at, size, seed_turn=None, mat='batu', k=2, warna=None, tebal=1):
    p = unit(rng.normal(size=(17, 3))); p = np.sign(p)*np.abs(p)**.72*np.asarray(size)*rng.uniform(.82, 1.05, (17, 1)); p[:, 1] = np.maximum(p[:, 1], -size[1]*.45); v, f = hull(p, min(size)*.11); v = v@turned(rng.uniform(0, 6) if seed_turn is None else seed_turn).T+at
    f = outward(v-v.mean(0), f); add(mat, v, f, warna=rng.choice([-1, 0, 0, 1]) if warna is None else warna, tebal=tebal); crack(v, f, k)
def block(at, size, a, k=0, mat='batu', jit=.13, tilt=.04):
    c = np.array([[x, y, z] for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)])*(1+rng.uniform(-jit, jit*.3, (8, 3)))*size; v, f = hull(c, min(size)*.17); t = rng.normal()*tilt; v = v@np.array([[math.cos(t), math.sin(t), 0], [-math.sin(t), math.cos(t), 0], [0, 0, 1]]); v = v@turned(a).T+at; f = outward(v-v.mean(0), f); add(mat, v, f, warna=rng.choice([-1, 0, 0, 1])); 
    if k: crack(v, f, k, .55, .5)
def remesh(parts, voxel, smooth=4):
    v = np.vstack([p[0] for p in parts]); o = np.cumsum([0]+[len(p[0]) for p in parts]); f = [tuple(int(i)+int(o[k]) for i in q) for k, p in enumerate(parts) for q in outward(p[0]-p[0].mean(0), p[1])]; me = bpy.data.meshes.new('x'); me.from_pydata(v.tolist(), [], f); ob = bpy.data.objects.new('x', me); bpy.context.scene.collection.objects.link(ob)
    m = ob.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel; s = ob.modifiers.new('s', 'SMOOTH'); s.iterations = smooth; e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); r = np.array([q.co[:] for q in e.vertices]), [tuple(q.vertices) for q in e.polygons]; bpy.data.objects.remove(ob); return r

# ------------------------------------------------------------------ ground
def noise(x, z, s): return (np.sin(x*s*1.3+.7)*np.cos(z*s*1.1-1.2)+.6*np.sin(x*s*2.3-z*s*1.7+2.1)+.35*np.cos(x*s*3.9+z*s*3.1))/1.95
def H(x, z): r = np.hypot(x, z+1); return step(5, 16, r)*(.45+.55*noise(x, z, .16))+step(18, 40, r)*(1.2+1.3*noise(x, z, .07))
SUMUR, POHON, TENDA, KANDANG = A(2.55, 0, -1.5), A(-2.9, 0, -2.3), A(-6.4, 0, -7.2), A(7.4, 0, -7.6)
def jalan(z): return np.where(z < 0, -.9*np.sin(np.clip(-z, 0, 60)*.17)*step(2, 14, -z)*(1+np.clip(-z, 0, 60)*.03), .5*np.sin(z*.2)*step(3, 14, z))
def zona(x, z):
    """distance to the edge of the bare earth, + = earth"""
    a = .82+.16*np.sin(z*.9)-np.abs(x-jalan(z)); b = 1.55-np.hypot((x-SUMUR[0])*.95, z-SUMUR[2]); c = 1.9-np.hypot((x-TENDA[0]-.7)*.6, (z-TENDA[2]-1.6)*1.1); d = 2.35-np.hypot(x-KANDANG[0], z-KANDANG[2]); e = 1.0-np.abs(z+.95+.1*np.sin(x*2))-9*(x < 0)-9*(x > 2.5); return np.max([a, b, c, d, e], 0)
s = np.linspace(-1, 1, 231); s = 46*np.sign(s)*np.abs(s)**1.75; X, Z = np.meshgrid(s, s, indexing='ij'); v = np.stack([X, H(X, Z), Z], -1).reshape(-1, 3); f = [q[::-1] for q in grid(231, 231)]; n = normals(v, f); n = n if n[:, 1].mean() > 0 else -n
add('tanah', v, f if normals(v, f)[:, 1].mean() > 0 else [q[::-1] for q in f], n=n, tebal=0, zona=zona(v[:, 0], v[:, 2]), tutup=False)

# ------------------------------------------------------------------ hills, small trees far away, clouds
def ring(mat, r0, r1, top, fr, seed, tebal, rows=12, m=420):
    a = np.arange(m)*2*pi/m; q = np.random.default_rng(seed); w = sum(q.uniform(.4, 1)*np.sin(a*k+q.uniform(0, 6))/(1+j*.55) for j, k in enumerate(fr)); w = (w-w.min())/np.ptp(w); t = np.linspace(0, 1, rows); V = []
    for i, x in enumerate(t):
        r = r0+(r1-r0)*x; bump = sum(q2*np.sin(a*k+x*s2+p2) for q2, k, s2, p2 in ((.10, 23, 3, 1), (.07, 41, -4, 2), (.045, 67, 6, 4))); y = (top[0]+(top[1]-top[0])*w)*np.sin(x*pi/2)**.85*(1+bump*np.sin(x*pi)*.9+bump*.25)-1.5; V.append(np.stack([np.cos(a)*r, y, np.sin(a)*r], 1))
    V.append(np.stack([np.cos(a)*(r1+4), np.full(m, -4.), np.sin(a)*(r1+4)], 1)); v = np.vstack(V); f = grid(len(V), m, True); n = normals(v, f); f, n = (f, n) if n[:m*rows, 1].mean() > 0 else ([z[::-1] for z in f], -n); add(mat, v, f, n=n, tebal=tebal, tutup=False); return a, V, w
a1, V1, _ = ring('bukit1', 34, 58, (3.4, 8.2), (2, 3, 5, 9), 3, .8); ring('bukit2', 72, 104, (9, 19), (2, 5, 7, 11), 8, .7); ring('bukit3', 130, 172, (20, 43), (3, 4, 9, 14, 23), 21, .6)
def ball(c, r, sub=2, rough=.12):
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1); v = np.array([q.co[:] for q in b.verts]); f = [tuple(q.index for q in x.verts) for x in b.faces]; b.free(); p = rng.uniform(0, 6, 3); return v*(1+rough*np.sin(v[:, :1]*5+p[0])*np.sin(v[:, 1:2]*5+p[1])*np.sin(v[:, 2:]*5+p[2])*1.6)*r+c, f
for _ in range(120):
    i, j = rng.integers(420), rng.integers(2, 11); p = V1[j][i]; k = rng.uniform(.7, 1.35)
    for _ in range(rng.integers(1, 4)): v, f = ball(p+A(rng.normal()*.8, .5*k, rng.normal()*.8), A(1, .8, 1)*k, 3, .16); add('pohon_jauh', v, f, tebal=.6, mundur=.4)
for a, el, k in ((-2.2, .20, 1.25), (-1.35, .155, .9), (-1.02, .27, .55), (-.45, .2, 1.2), (.6, .19, 1), (1.6, .2, 1.3), (2.5, .17, 1), (3.3, .24, .8)):
    c = A(math.cos(a), math.tan(el), math.sin(a))*230; side = A(-math.sin(a), 0, math.cos(a))
    for x in np.linspace(-1, 1, 11): h = (1-abs(x)**1.7)*.8+.25; o_ = c+side*(x*30*k+rng.normal()*2)+A(0, h*6.5*k*rng.uniform(.7, 1.2), 0); v, f = ball(o_, A(1, .85, 1)*(4+8*h*rng.uniform(.7, 1.1))*k, 4, .03); n = unit(.3*unit(v-o_)+unit((v-c)*A(.25, 1, .25))); v[:, 1] = np.maximum(v[:, 1], c[1]-1+.12*(v[:, 1]-c[1])); add('awan', v, f, n=n, tebal=0)

# ------------------------------------------------------------------ leaves
def daun(mat, c, r, n, L, W, squash=.8, push=.22, keep=lambda p: True):
    """a clump of leaves: every leaf takes the light of the clump, so the shadow border is made of leaf shapes"""
    v, f = ball(c, A(1, squash, 1)*r*.80, 2, .1); add(mat, v, f, gelap=1, tebal=0); d = unit(rng.normal(size=(n, 3))); V, F, N, R = [], [], [], []
    for q in d:
        p = c+q*A(1, squash, 1)*r*rng.uniform(.8, 1.03); ax = unit(q*.75+rng.normal(size=3)*.55+A(0, -.15, 0)); w = unit(np.cross(ax, q+rng.normal(size=3)*.5)); l, b = L*rng.uniform(.7, 1.2), W*rng.uniform(.8, 1.15); k = len(V); V += [p-ax*l*.5, p-ax*l*.08+w*b*.5, p+ax*l*.25+w*b*.38, p+ax*l*.5, p+ax*l*.25-w*b*.38, p-ax*l*.08-w*b*.5]; R += [-ax, w, unit(w+ax*.4), ax, unit(-w+ax*.4), -w]; F += [(k, k+1, k+5), (k+1, k+2, k+4, k+5), (k+2, k+3, k+4)]; N += [unit(q*A(1, 1.15, 1)+rng.normal(size=3)*.16)]*6
    w = np.repeat(rng.choice([-1, 0, 0, 0, 1], n), 6); add(mat, V, F, n=np.array(N), arah=np.array(R), tebal=.9, mundur=push, warna=w, tutup=False)

# ------------------------------------------------------------------ olive tree
gro = lambda a, t: 1+.13*np.cos(a*4+t*5)+.08*np.cos(a*7-t*7+1)
W_ = [([(0, -.15, 0, .46), (.03, .12, .02, .33), (.10, .5, .03, .25), (.02, .95, -.04, .225), (-.06, 1.35, .0, .22)], 1), ([(-.05, 1.15, 0, .18), (-.32, 1.65, .10, .14), (-.78, 2.12, .16, .10), (-1.22, 2.5, .25, .055)], 0), ([(0, 1.2, 0, .18), (.24, 1.72, -.10, .145), (.42, 2.25, -.12, .10), (.92, 2.72, -.05, .05)], 0), ([(-.03, 1.25, 0, .15), (-.05, 1.8, -.22, .12), (-.22, 2.4, -.42, .08), (-.15, 3.05, -.4, .04)], 0), ([(.38, 2.1, -.11, .08), (.62, 2.4, .3, .06), (.8, 2.72, .65, .035)], 0), ([(-.55, 1.92, .13, .08), (-.62, 2.4, .42, .055), (-.5, 2.85, .6, .03)], 0)]
batang = [tube(spline(np.array(p)+np.r_[POHON, 0], 26)[:, :3], spline(np.array(p), 26)[:, 3], 20, gro) for p, _ in W_]
for a in np.linspace(0, 2*pi, 7)[:-1]+.3: d = A(math.cos(a), 0, math.sin(a)); batang.append(tube(spline([POHON+d*.12+A(0, .33, 0), POHON+d*.36+A(0, .1, 0), POHON+d*rng.uniform(.6, .85)+A(0, -.05, 0)], 12), np.linspace(.15, .05, 12), 10))
tv, tf = remesh(batang, .022, 3); add('batang', tv, tf); B = BVHTree.FromPolygons(tv.tolist(), tf); c0 = spline(np.array(W_[0][0])[:, :3]+POHON, 30)
for _ in range(34):
    a, y0, L, tw = rng.uniform(0, 2*pi), rng.uniform(.1, 1.05), rng.uniform(.12, .42), rng.uniform(-.5, .9); path = []
    for t in np.linspace(0, 1, 10): y = y0+L*t; c = c0[np.argmin(abs(c0[:, 1]-y))]; b = a+tw*t*.6+.05*math.sin(t*9); d = A(math.cos(b), 0, math.sin(b)); h = B.ray_cast(Vector(A(c[0], y, c[2])+d*1.2), Vector(-d)); path.append(np.array(h[0])+d*.003 if h[0] else c)
    garis(path, rng.uniform(.45, .85))
v, f = ball(POHON+A(.12, .83, .215), A(.055, .085, .05), 2, 0); add('garis_lubang', v, f, tebal=.3)
for p, r in (((-1.3, 2.62, .25), .66), ((-.95, 2.95, -.25), .7), ((-1.75, 2.35, .1), .46), ((-.62, 2.9, .62), .6), ((-.2, 3.45, -.35), .78), ((.35, 3.3, .1), .72), ((.95, 2.95, -.1), .7), ((.85, 2.82, .68), .6), ((1.45, 2.6, .15), .5), ((.45, 2.95, -.75), .68), ((-.55, 3.1, -.85), .62), ((.1, 3.05, .7), .56), ((1.35, 2.35, .5), .34), ((-1.5, 2.2, .62), .36)): daun('daun', POHON+A(*p), r, int(520*r*r/.42), .185, .055)

# ------------------------------------------------------------------ the well
def tembok_bulat(c, r, courses, h, wide, L, arc=(0, 2*pi), k=.35, off=0):
    for i in range(courses):
        n = max(3, int((arc[1]-arc[0])*r/L)); w = rng.uniform(.75, 1.25, n); e = arc[0]+(arc[1]-arc[0])*np.r_[0, np.cumsum(w)/w.sum()]+(i % 2)*.5*(arc[1]-arc[0])/n*(arc[1]-arc[0] > 6.2)
        for j in range(n): m = (e[j]+e[j+1])/2; l = (e[j+1]-e[j])*r; g = c+A(math.cos(m)*r, 0, math.sin(m)*r); block(g+A(0, H(g[0], g[2])+h*(i+.5)+off, 0), A(l*1.0, h*1.04, wide*rng.uniform(.88, 1.06)), -m+pi/2, int(rng.random() < k), tilt=.03)
tembok_bulat(SUMUR, .74, 3, .19, .26, .40); tembok_bulat(SUMUR, .73, 1, .12, .40, .50, k=.8, off=.57)
add('dalam', *lathe([(.80, -.05), (.80, .60), (.56, .60), (.56, -.02), (.001, -.02)], SUMUR), tebal=0, tutup=False); add('air', *lathe([(.001, .30), (.60, .30)], SUMUR), tebal=0, tutup=False, n=A(0, 1, 0))
def kayu(p, r, g=3, mat='kayu', m=10):
    p = spline(p, 14) if len(p) > 2 else np.linspace(p[0], p[1], 14); r = np.broadcast_to(np.interp(np.linspace(0, 1, 14), np.linspace(0, 1, np.size(r)), np.atleast_1d(r)), (14,)); add(mat, *tube(p, r, m))
    for _ in range(g): i = rng.integers(1, 6); j = i+rng.integers(4, 8); a = rng.uniform(-.6, pi*.9); T = unit(p[-1]-p[0]); u = unit(np.cross(T, A(0, 0, 1)) if abs(T[2]) < .9 else A(1, 0, 0)); w = np.cross(T, u); d = u*math.cos(a)+w*math.sin(a); d = d if d[2] > -.2 else -d; garis(p[i:j]+d*(r[i:j, None]*1.01), .5)
S = SUMUR
for x in (-1.0, 1.0): kayu([S+A(x, -.1, .02), S+A(x*.97, .9, 0), S+A(x*.93, 1.78, -.02)], (.065, .055, .05)); kayu([S+A(x*.94, 1.62, 0), S+A(x*1.06, 1.96, .02)], (.045, .03), 1); kayu([S+A(x*.94, 1.62, 0), S+A(x*.80, 1.96, .0)], (.04, .028), 1)
kayu([S+A(-1.25, 1.80, 0), S+A(0, 1.755, 0), S+A(1.28, 1.82, 0)], (.05, .048, .045), 4)
def tali(p, r=.013, n=30): add('tali', *tube(spline(p, n), r, 6), tebal=.75)
for i in range(5): a = np.linspace(0, 2*pi, 18); add('tali', *tube(S+np.stack([-.12+i*.035+a*.004, 1.762+np.cos(a)*.062, np.sin(a)*.062], 1), .016, 6), tebal=.7)
tali([S+A(.02, 1.72, .06), S+A(.03, 1.4, .05), S+A(.02, 1.13, .04)])
em = S+A(.02, .84, .04); a = np.linspace(0, pi, 14); add('kulit_ember', *lathe([(.001, 0), (.10, .0), (.135, .05), (.15, .14), (.158, .20), (.145, .205), (.13, .15), (.001, .13)], em), tutup=False); add('tali', *tube(em+np.stack([np.cos(a)*.15, .2+np.sin(a)*.10, a*0], 1), .010, 6), tebal=.7)
def kendi(at, k=1, w=0): v, f = lathe(np.array([(.001, 0), (.085, 0), (.10, .015), (.165, .12), (.195, .23), (.175, .33), (.105, .41), (.072, .45), (.070, .50), (.098, .535), (.098, .55), (.075, .55), (.055, .50), (.001, .46)])*k, at); add('gerabah', v, f, warna=w, tutup=False); q = np.linspace(0, pi, 14); [add('gerabah', *tube(spline(at+k*np.array([(x*.072, .50, .0), (x*.17, .49, .0), (x*.205, .40, .0), (x*.172, .32, 0)]), 14), .016*k, 8), warna=w) for x in (-1, 1)]; b = np.linspace(.35, 2.6, 16); [garis(at+k*np.stack([np.cos(b)*r_, b*0+y_, np.sin(b)*r_], 1), .55) for r_, y_ in ((.1985, .245), (.196, .265))]
kendi(S+A(-1.32, 0, .55)); kendi(S+A(-1.68, 0, .28), .72, -1)
# trough
def kotak(at, w, d, y): t = np.arange(32)*2*pi/32; c, q = np.cos(t), np.sin(t); return np.stack([at[0]+np.sign(c)*np.abs(c)**.35*w/2, np.full(32, y), at[2]+np.sign(q)*np.abs(q)**.35*d/2], 1)
P_ = S+A(.35, 0, 1.28); R_ = [kotak(P_, *q) for q in ((1.05, .42, -.03), (1.12, .47, .1), (1.13, .48, .27), (1.10, .45, .30), (.94, .30, .30), (.90, .27, .27), (.88, .25, .12))]; v = np.vstack(R_); f = grid(7, 32, True); vv = v-P_-A(0, .12, 0); nn = normals(v, f); f = f if np.einsum('ij,ij->i', nn[:64], vv[:64]).mean() > 0 else [q[::-1] for q in f]; add('batu', v, f, tutup=False); w = np.vstack([kotak(P_, .95, .32, .225), [P_+A(0, .225, 0)]]); add('air', w, [(32, (j+1) % 32, j) for j in range(32)], n=A(0, 1, 0), tebal=0, tutup=False)
for x, y, l in ((-.35, .2, .2), (.1, .1, .28), (.3, .22, .15)): garis([P_+A(x+l*t, y+.012*math.sin(t*7), .243) for t in np.linspace(0, 1, 8)], .5)

# ------------------------------------------------------------------ fold of dry stones, with a gate
arc = (-3.75, 1.75); C = KANDANG; tembok_bulat(C, 2.55, 5, .185, .42, .44, arc, k=.22); a = np.linspace(arc[0]+.05, arc[1]-.05, 70); v = np.vstack([np.stack([C[0]+np.cos(a)*r, H(C[0]+np.cos(a)*r, C[2]+np.sin(a)*r)+y, C[2]+np.sin(a)*r], 1) for r, y in ((2.42, -.1), (2.42, .84), (2.68, .84), (2.68, -.1))]); add('dalam', v, grid(4, 70), tebal=0, tutup=False)
for m in np.linspace(arc[0]+.1, arc[1]-.1, 15): g = C+A(math.cos(m)*2.55, 0, math.sin(m)*2.55); rock(g+A(0, H(g[0], g[2])+.99, 0), A(.2, .11, .19)*rng.uniform(.8, 1.3), k=1)
def G(a, r=2.55): g = C+A(math.cos(a)*r, 0, math.sin(a)*r); return A(g[0], H(g[0], g[2]), g[2])
e0, e1 = G(arc[1]+.05), G(arc[0]+2*pi-.05)
for e in (e0, e1): kayu([e+A(0, -.1, 0), e+A(.02, 1.32, 0)], (.065, .05), 3)
for y in (.35, .68, 1.0): kayu([e0+A(0, y, .07), e1+A(0, y+rng.normal()*.05, .07)], (.036, .03), 2)
kayu([e0+A(.0, .28, .11), e1+A(0, 1.05, .11)], (.032, .028), 1)

# ------------------------------------------------------------------ tent of woven goat hair
c = TENDA; nu, nw = 61, 34; U, Wd = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nw), indexing='ij'); tu = turned(.38)
def tenda(u, w, off=0):
    pole = np.cos(u*pi*1.5)**2; y = np.interp(w, [0, .36, 1], [1.62, 2.12, .10]); y = y+.10*np.exp(-((w-.36)/.10)**2)*pole-.20*(1-pole)*np.exp(-((w-.34)/.35)**2); y = y*(1-.62*step(.68, 1, np.abs(u))**1.2)-.10*np.sin(w*pi)*(w > .36); y = y-.05*(1-pole)*(w < .05)
    x = u*2.5; z = 1.5-w*3.3-.12*np.cos(u*pi*1.5*2)*step(.8, 1, w); return np.stack([x, y-off, z], -1)
ga = H(c[0], c[2]); vo = tenda(U, Wd).reshape(-1, 3)@tu.T+c+A(0, ga, 0); vi = tenda(U, Wd, .035).reshape(-1, 3)@tu.T+c+A(0, ga, 0); f = grid(nu, nw); f = f if normals(vo, f)[:, 1].mean() > 0 else [q[::-1] for q in f]; k = nu*nw; loop = [i*nw for i in range(nu)]+[(nu-1)*nw+j for j in range(1, nw)]+[i*nw+nw-1 for i in range(nu-2, -1, -1)]+[j for j in range(nw-2, 0, -1)]
rim = [(loop[i], loop[(i+1) % len(loop)], loop[(i+1) % len(loop)]+k, loop[i]+k) for i in range(len(loop))]; v = np.vstack([vo, vi]); w = Wd.ravel(); zo = np.max([.022-abs(w-.12), .012-abs(w-.175), .03-abs(w-.62), .012-abs(w-.69)], 0)*3.3; F = f+[tuple(i+k for i in q[::-1]) for q in f]; no = normals(vo, f)
add('tenda', v, F+rim, n=np.vstack([no, -no]), gelap=np.r_[np.zeros(k), np.ones(k)], zona=np.r_[zo, np.full(k, -9.)], tutup=False)
def at(u, w, d=0): return tenda(np.array(u, float), np.array(w, float), d)@tu.T+c+A(0, ga, 0)
for u in (-.667, 0, .667):
    garis([at(u+.012*math.sin(t*20), t, -.004) for t in np.linspace(.02, .95, 26)], .55)
    for w_ in (.02, .36): p = at(u, w_); kayu([A(p[0], H(p[0], p[2])-.05, p[2]), p+A(0, .10, 0)], (.035, .03), 0)
for u in (-.35, .33): garis([at(u+.03*math.sin(t*3), t, -.004) for t in np.linspace(.4, .85, 14)], .45)
def tanah(p): return A(p[0], H(p[0], p[2]), p[2])
for u, w_, d in ((-.667, .0, (-.3, 1.5)), (0, .0, (0, 1.6)), (.667, 0, (.3, 1.5)), (-1, .36, (-1.5, .1)), (1, .36, (1.5, .1))):
    p = at(u, w_); g = tanah(p+tu@A(d[0], 0, d[1])); tali([p, (p+g)/2-A(0, .07, 0), g+A(0, .10, 0)], .011); kayu([g+A(0, -.05, 0), g+A(0, .17, 0)+unit(g-p)*.05], (.025, .02), 0)
g = lambda x, z: tanah(c+tu@A(x, 0, z))
for x, z, s_, w in ((-1.35, -.2, .30, 0), (-.95, -.45, .26, 1), (1.45, -.1, .27, -1)): v, f = ball(g(x, z)+A(0, s_*.55, 0), A(s_, s_*.75, s_*.85), 3, .1); add('karung', v, f, warna=w)
kendi(g(.75, .25), .85, 1); R_ = np.array([tu@A(x, 0, z) for x in np.linspace(-.8, .5, 9) for z in np.linspace(-.5, .75, 9)])+c; R_[:, 1] = H(R_[:, 0], R_[:, 2])+.025; f = grid(9, 9); f = f if normals(R_, f)[:, 1].mean() > 0 else [q[::-1] for q in f]; xx = np.repeat(np.linspace(-1, 1, 9), 9); zz = np.tile(np.linspace(-1, 1, 9), 9); add('tikar', R_, f, zona=.12-np.abs(np.maximum(abs(xx), abs(zz))-.62), tutup=False, mundur=.02)
# fire place in front of the tent
o = tanah(c+tu@A(1.5, 0, 2.55))
for a in np.linspace(0, 2*pi, 10)[:-1]: rock(o+A(math.cos(a)*.33, .04, math.sin(a)*.33), A(.10, .08, .09)*rng.uniform(.85, 1.2), k=0)
for a in (.3, 1.4, 2.5): d = A(math.cos(a)*.25, 0, math.sin(a)*.25); kayu([o-d+A(0, .04, 0), o+d+A(0, .11, 0)], (.032, .026), 0, 'arang')

# ------------------------------------------------------------------ torches along the path: a crooked post, rope, an iron bowl with charred wood; the fire itself is drawn by www/latar.js
OBOR, API = [], []
for z, s_ in ((9.8, -1), (5.0, 1), (1.45, -1), (-.1, 1), (-3.9, -1), (-7.2, 1), (-10.6, -1), (-14.2, 1), (-18, -1), (-22, 1), (-26.2, -1)):
    x = float(jalan(np.array(z)))+s_*1.42; g = A(x, float(H(x, z)), z); m = rng.normal(size=2)*.035; top = g+A(m[0], 1.62, m[1]); OBOR.append(g); API.append([*(top+A(0, .20, 0)), 1.])
    kayu([g+A(0, -.12, 0), g+A(m[0]*.2-.02, .8, m[1]*.4), top], (.058, .05, .043), 4)
    for i in range(4): a = np.linspace(0, 2*pi, 16); add('tali', *tube(top+np.stack([np.cos(a)*.054, -.20+i*.026+a*.003, np.sin(a)*.054], 1), .013, 6), tebal=.65)
    add('besi', *lathe([(.001, -.03), (.055, -.02), (.12, .05), (.155, .14), (.168, .15), (.168, .175), (.148, .175), (.135, .13), (.001, .09)], top), tutup=False)
    for a in np.linspace(0, 2*pi, 5)[:-1]+rng.random(): d = A(math.cos(a), 0, math.sin(a)); add('besi', *tube(spline([top+d*.05+A(0, -.12, 0), top+d*.11+A(0, -.03, 0), top+d*.158+A(0, .12, 0)], 10), .011, 6), tebal=.6)
    for a in rng.uniform(0, pi, 3): d = A(math.cos(a), 0, math.sin(a)); add('arang', *tube(np.linspace(top-d*.10+A(0, .13, 0), top+d*.10+A(0, .21, 0), 6), .026, 7), tebal=.6)
    for a in rng.uniform(0, 2*pi, 5): q = rng.uniform(.06, .11); rock(g+A(math.cos(a)*.13, q*.35, math.sin(a)*.13), A(1.1, .8, 1)*q, k=0, tebal=.8)
API.append([*(tanah(c+tu@A(1.5, 0, 2.55))+A(0, .10, 0)), 1.15])

# ------------------------------------------------------------------ stones, bushes, grass
BATU = [((-1.75, 1.0), (.34, .24, .28)), ((-2.15, .78), (.18, .13, .16)), ((3.9, .9), (.42, .3, .36)), ((4.4, .65), (.2, .15, .2)), ((-4.6, -.4), (.5, .4, .42)), ((-5.1, .1), (.24, .18, .22)), ((1.75, -4.6), (.36, .26, .3)), ((-1.9, -6.4), (.45, .32, .4)), ((-2.35, -6.0), (.2, .15, .2)), ((7.2, -2.4), (.6, .5, .5)), ((-8.4, -3.1), (.6, .42, .5)), ((2.4, 4.4), (.3, .2, .25)), ((-3.6, 3.7), (.42, .28, .36)), ((5.8, 4.5), (.5, .38, .45)), ((-7, 5), (.6, .45, .5)), ((1.6, -11), (.7, .5, .6)), ((-3, -14), (.9, .7, .8)), ((9.5, -9), (.8, .6, .7)), ((-11, -11), (1, .7, .8)), ((12, 1), (.9, .7, .7)), ((3, 10), (.7, .5, .6)), ((-4, 12), (.9, .6, .8))]
for (x, z), q in BATU: rock(A(x, H(x, z)+q[1]*.32, z), A(*q), k=3)
for _ in range(90):
    z = rng.uniform(-13, 7); x = jalan(z)+rng.choice([-1, 1])*rng.uniform(.35, 1.15); r = rng.uniform(.018, .05)
    if abs(x) > .45 or abs(z) > 3: rock(A(x, H(x, z)+r*.2, z), A(1.2, .7, 1)*r, k=0, tebal=.65)
SEMAK = [((-3.75, -3.2), .34), ((-2.0, -3.3), .26), ((4.0, -2.7), .36), ((4.45, -2.5), .27), ((2.2, -5.6), .4), ((-4.4, -4.6), .42), ((8.6, -5), .5), ((-9.2, -5.4), .5), ((-5.2, 1.6), .33), ((5.2, 2.2), .36), ((1.4, -13), .7), ((-6, -12.5), .7), ((8, -13), .8), ((-10, 1), .5), ((7, 8), .6), ((-8, 9), .6)]
for (x, z), r in SEMAK: daun('semak', A(x, H(x, z)+r*.45, z), r, int(230*max(1, r/.4)), .13*max(1, r/.5), .045*max(1, r/.5), .75, .16); daun('semak', A(x+r*.9, H(x, z)+r*.26, z+r*.35), r*.62, 110, .11, .04, .75, .14)
V, F, N, R, Wn, k = [], [], [], [], [], 0
def rumpun(x, z, s_, nb):
    y = H(x, z); w = rng.choice([-1, 0, 0, 1])
    for _ in range(nb):
        a = rng.uniform(0, 2*pi); d = A(math.cos(a), 0, math.sin(a)); e = unit(A(rng.uniform(-1, 1), 0, rng.uniform(-.3, .3))); L = s_*rng.uniform(.6, 1.15); b = .011+.05*s_; o_ = A(x, y-.01, z)+d*s_*.18*rng.random(); lean = rng.uniform(.15, .6); m = len(V); p1 = o_+A(0, L*.55, 0)+d*L*lean*.35; p2 = o_+A(0, L*(1-.25*lean), 0)+d*L*lean
        V.extend([o_-e*b*.5, o_+e*b*.5, p1-e*b*.4, p1+e*b*.4, p2]); R.extend([-e, e, -e, e, unit(p2-p1)]); F.extend([(m, m+1, m+3, m+2), (m+2, m+3, m+4)]); N.extend([A(0, 1, 0)]*5); Wn.extend([w]*5)
occ = [(S, 1.0), (POHON, .45), (C, 2.0), (TENDA, 2.3)]+[(g, .16) for g in OBOR]; n_ = 0
while n_ < 900:
    r = 1+17*rng.random()**.8; a = rng.uniform(0, 2*pi); x, z = math.cos(a)*r, math.sin(a)*r-1.5; q = float(zona(np.array(x), np.array(z)))
    if q > -.06 or (q < -.5 and rng.random() < .55) or any(np.hypot(x-p[0], z-p[2]) < l for p, l in occ): continue
    rumpun(x, z, rng.uniform(.09, .20)*(1+.03*r), rng.integers(4, 9)); n_ += 1
for (x, z), q in BATU[:20]:
    for a in rng.uniform(0, 2*pi, 7): rumpun(x+math.cos(a)*q[0]*1.0, z+math.sin(a)*q[2]*1.0, rng.uniform(.12, .22)*(1+q[0]*.4), 6)
for a in rng.uniform(0, 2*pi, 14): rumpun(POHON[0]+math.cos(a)*.62, POHON[2]+math.sin(a)*.6, rng.uniform(.12, .22), 7)
add('rumput', V, F, n=np.array(N), arah=np.array(R), tebal=.75, mundur=.10, warna=np.array(Wn), tutup=False)
for _ in range(260):                                                                 # small pen marks on the ground
    r = 1+13*rng.random()**.7; a = rng.uniform(0, 2*pi); x, z = math.cos(a)*r, math.sin(a)*r-1.5; L = rng.uniform(.06, .22); garis([A(x+L*t, H(x+L*t, z)+.006, z+.02*math.sin(t*4)) for t in np.linspace(0, 1, 6)], .5)

# ------------------------------------------------------------------ into Blender
bpy.ops.wm.read_factory_settings(use_empty=True); tot = 0
for mat, L in PARTS.items():
    o = np.cumsum([0]+[len(p[0]) for p in L]); v = np.vstack([p[0] for p in L]); f = [tuple(i+int(o[k]) for i in q) for k, p in enumerate(L) for q in p[1]]; me = bpy.data.meshes.new(mat); me.from_pydata(np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1).tolist(), [], f); m = bpy.data.materials.new(mat); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    for name, i in (('_n', 2), ('_arah', 3), ('_data', 4), ('_lain', 5)): at_ = me.attributes.new(name, 'FLOAT_VECTOR', 'POINT'); at_.data.foreach_set('vector', np.vstack([p[i] for p in L]).astype('f').ravel())
    me.update(); ob = bpy.data.objects.new(mat, me); bpy.context.scene.collection.objects.link(ob); t = sum(len(q)-2 for q in f); tot += t; print('%-14s points %7d  triangles %7d' % (mat, len(v), t))
print('triangles', tot); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'padang.blend')); bpy.ops.export_scene.gltf(filepath=os.path.join(HERE, 'www', 'padang.glb'), export_format='GLB', export_attributes=True, export_apply=False, export_animations=False, export_texcoords=False, export_yup=True); print('SAVED %.1f s' % (time.time()-T0))

# ------------------------------------------------------------------ where he can not walk, for www/kendali.js
import json
def bulat(x, z, r, h): return [round(float(q), 3) for q in (x, z, r, h)]
t_ = lambda x, z: TENDA+tu@A(x, 0, z)
halang = {'bulat': [bulat(S[0], S[2], 1.0, .75), bulat(POHON[0], POHON[2], .5, 9), bulat(C[0], C[2], 2.8, 1.3), bulat(S[0]-1.32, S[2]+.55, .2, .55), bulat(S[0]-1.68, S[2]+.28, .15, .4), bulat(S[0]-1.0, S[2], .09, 2), bulat(S[0]+1.0, S[2], .09, 2), bulat(*t_(1.5, 2.55)[[0, 2]], .42, .18)]
          +[bulat(x, z, (q[0]+q[2])*.47, q[1]*1.25) for (x, z), q in BATU]+[bulat(x, z, r*.75, r*1.15) for (x, z), r in SEMAK]+[bulat(g[0], g[2], .10, 2) for g in OBOR],
          'kotak': [[*map(float, t_(0, -.15)[[0, 2]]), 2.5, 1.65, .38, 2.2], [float(P_[0]), float(P_[2]), .56, .24, 0., .3]],
          'kamera': {'tabung': [[float(POHON[0]), float(POHON[2]), .5, 2.3], [float(S[0]), float(S[2]), .85, .75], [float(C[0]), float(C[2]), 2.75, 1.2], [float(t_(0, -.15)[0]), float(t_(0, -.15)[2]), 2.4, 2.2]]+[bulat(x, z, (q[0]+q[2])*.5, q[1]*1.25) for (x, z), q in BATU], 'bola': [[float(POHON[0]-.1), 3.05, float(POHON[2]), 2.1, 1.25]]}}
halang['api'] = [[round(float(q), 3) for q in a] for a in API]
for g in OBOR: d, n = min((math.hypot(g[0]-x, g[2]-z)-r, (x, z)) for x, z, r, h in halang['bulat'] if math.hypot(g[0]-x, g[2]-z) > .02); print('torch %.1f %.1f  nearest %.2f m %s' % (g[0], g[2], d, n) if d < .35 else '', end='')
json.dump(halang, open(os.path.join(HERE, 'www', 'padang.json'), 'w'), separators=(',', ':')); print('obstacles', len(halang['bulat']))
