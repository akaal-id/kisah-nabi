"""The open ground of the kingdom story: one tree trunk on a low stone step in the middle, the king's people all round it, the town behind; and at z = +34 the burning trench.
   blender -b --factory-startup --python-exit-code 1 --python lapangan.py   ->  www/lapangan.glb
The hadith names one plain, a trunk and the trench; town, step, banners and clothes are our invention. The youth stands at 0, .36, .42 in front of the trunk and looks to +z; the king shoots from about z = +8.
The crowd is part of the place: light copies of our own people without faces, only to be seen from behind, from above or far away. Real people stand in front of them."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alat_set.py'), encoding='utf8').read()); rng = np.random.default_rng(5)
# ---- light copies of our people, read first: one shape per kind of cloth
def ringan(nama, sasaran, skala):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=os.path.join(SINI, 'www', nama+'.glb')); G = {}
    for ob in [o for o in bpy.data.objects if o.type == 'MESH']:
        n, mat = ob.name.split('.')[0], ob.data.materials[0].name.split('.')[0] if ob.data.materials else ''
        if n.startswith(('pangku', 'celana', 'sol', 'telinga', 'kaki', 'kumis', 'simpul', 'ciput')) or 'garis' in n: continue
        if not mat: continue                                                       # the ball Blender adds to show bones
        k = 'o_kulit' if mat.startswith('kulit') and 'bot' not in mat else 'o_hitam' if mat.startswith(('hitam', 'rambut')) else 'o_uban' if mat.startswith(('uban', 'abu_rambut')) else 'o_putih' if mat.startswith(('putih', 'wol_s')) else 'o_krem' if mat.startswith(('krem', 'linen')) else 'BAJU' if n.split('_')[0] in ('tunik', 'rompi', 'lengan', 'gaun', 'hijab', 'tudung', 'manset') else 'o_cokelat'
        if n.split('_')[0] in ('gaun', 'hijab') : k = 'BAJU' if n.startswith('gaun') else 'BAJU2'
        G.setdefault(k, []).append((ob, n))
    H_ = []
    for k, L in G.items():
        for ob, n in L:
            M = np.array(ob.matrix_world); me = ob.data; t = sum(len(p.vertices)-2 for p in me.polygons); mau = {'tangan': 46, 'kepala': 170, 'rambut': 110, 'serban': 110, 'lengan': 60, 'hijab': 170, 'gaun': 220}.get(n.split('_')[0], 120)*sasaran
            for m_ in list(ob.modifiers): ob.modifiers.remove(m_)
            d = ob.modifiers.new('d', 'DECIMATE'); d.ratio = min(1, mau/max(t, 1)); d.use_collapse_triangulate = True; e = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.array([q.co[:] for q in e.vertices]); f = [tuple(q.vertices) for q in e.polygons]
            if not len(f): continue
            v = v@M[:3, :3].T+M[:3, 3]; v = np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1)*skala; nn = normals(v, f); c = v.mean(0)*A(1, 0, 1); s_ = np.sum(nn*(v-c-A(0, v[:, 1].mean(), 0))); H_.append((k, v, f, nn if s_ > 0 else -nn) if s_ > 0 else (k, v, [q[::-1] for q in f], -nn))
    W_ = []; K_ = [h for h in H_ if h[0] == 'o_kulit']; v = np.vstack([h[1] for h in K_]); o = np.cumsum([0]+[len(h[1]) for h in K_]); B = BVHTree.FromPolygons(v.tolist(), [tuple(int(i)+int(o[i_]) for i in q) for i_, h in enumerate(K_) for q in h[2]])          # eyes, brows and mouth as small flat marks
    x0, y0, k = MUKA_[nama]; g = lambda y: (975-y)*.0019*skala; u = .0019*skala; c8 = np.arange(9)*2*pi/9
    def tanda(P):
        q = []
        for x, y in P: h = B.ray_cast(Vector((x*u, g(y), .6)), Vector((0, 0, -1))); q.append((x*u, g(y), (h[0][2] if h[0] else q[-1][2] if q else 0)+.0035))
        q = np.array(q); f = [tuple(range(len(q)))]; f = f if normals(q, f)[0, 2] > 0 else [f[0][::-1]]; H_.append(('o_mata', q, f, np.tile([0., .2, 1.], (len(q), 1))))
    for s in (-1, 1): tanda([(HX_+s*x0+4.4*k*math.cos(a), y0+5.4*k*math.sin(a)) for a in c8]); tanda([(HX_+s*x0+a*k, y0+b*k) for a, b in ((-9, -13.5), (0, -16.5), (9, -13), (9, -10.5), (0, -13.5), (-9, -10.8))])
    tanda([(HX_+a*k, y0+b*k) for a, b in ((-9, 34.5), (0, 36), (9, 34.5), (0, 38.4))]); return H_
HX_ = 1.5; MUKA_ = {'murid_1': (19, 91, 1.05), 'murid_2': (20.5, 99, 1.2), 'murid_3': (21, 115, 1.1), 'perempuan': (17.5, 99.5, 1.0), 'pembesar': (21, 100, 1.18)}
ORANG_ = [ringan(n, s, k) for n, s, k in (('murid_1', 1, 1.0), ('murid_2', 1, .94), ('murid_3', 1, .90), ('perempuan', 1, .93), ('pembesar', 1, .95), ('perempuan', 1, .90))]; print('people', [sum(len(h[2]) for h in o) for o in ORANG_])
def berdiri(x, z, a, y=0.):
    o = ORANG_[rng.choice(len(ORANG_), p=[.2, .19, .17, .17, .10, .17])]; b1, b2 = 'o_baju%d' % rng.integers(1, 9), 'o_baju%d' % rng.integers(1, 9); s = rng.uniform(.93, 1.06); M = putar(a+rng.normal()*.10)
    for k, v, f, n in o: add({'BAJU': b1, 'BAJU2': b2}.get(k, k), (v*s)@M.T+A(x, y, z), f, n=n@M.T, tebal=0 if k == 'o_mata' else .75, warna=rng.choice([-1, 0, 1]), tutup=False)
# ---- ground: trodden earth, paler round the trunk, grass outside
def Hh(x, z): return float(H(np.array(x*.45), np.array(z*.45)))
_H = H
def H(x, z): return _H(np.asarray(x)*.40, np.asarray(z)*.40)
tanah_(lambda x, z: 13.5+1.5*np.sin(np.arctan2(z, x)*5)-np.hypot(x, z*.42))
for _ in range(230):
    a, r = rng.uniform(0, 2*pi), 1.9+13*rng.random()**.7; x, z = r*math.sin(a), r*math.cos(a); s = rng.uniform(.012, .05); rock(A(x, float(H(x, z))+s*.2, z), A(1.2, .7, 1)*s, k=0, tebal=.6)
for _ in range(150): a, r = rng.uniform(0, 2*pi), 1.8+11*rng.random()**.7; x, z = r*math.sin(a), r*math.cos(a); l, b = rng.uniform(.2, .7), rng.uniform(0, pi); garis([A(x+math.cos(b)*l*t, float(H(x, z))+.008, z+math.sin(b)*l*t+.03*math.sin(t*7+x)) for t in np.linspace(-.5, .5, 8)], rng.uniform(.5, 1.0), 'garis_pasir')
# ---- two round steps of stone and the trunk
for r, y0, h, nb in ((1.75, 0, .18, 22), (1.22, .18, .18, 16)):
    e = np.arange(nb+1)*2*pi/nb+.1
    for j in range(nb): m_ = (e[j]+e[j+1])/2; block(A(math.sin(m_)*(r-.17), y0+h/2-.02, math.cos(m_)*(r-.17)), A(2*pi*r/nb*.97, h+.04, .36), m_, int(rng.random() < .3), 'batu', jit=.05, tilt=.01)
    v, f = lathe([(.001, y0+h-.012), (r-.12, y0+h-.012)], A(0, 0, 0), 40); add('batu_d', v, f, n=A(0, 1, 0), tebal=0, tutup=False)
gro = lambda a, t: 1+.10*np.cos(a*5+t*6)+.06*np.cos(a*9-t*9+1); W_ = [[(0, .25, 0, .25), (.02, .7, 0, .185), (-.03, 1.6, .02, .165), (.03, 2.5, -.02, .15), (.0, 3.25, 0, .13), (.02, 3.62, .02, .10)], [(.02, 2.55, 0, .09), (.32, 2.95, .04, .065), (.50, 3.35, .02, .03)], [(-.01, 2.85, 0, .08), (-.30, 3.12, -.05, .055), (-.62, 3.24, -.06, .025)], [(.0, 3.2, 0, .07), (.10, 3.7, -.2, .045), (.05, 4.05, -.3, .015)]]
tv, tf = remesh([tube(spline(np.array(p), 26)[:, :3], spline(np.array(p), 26)[:, 3], 18, gro) for p in W_]+[tube(spline([(0, .55, 0), (math.cos(a)*.26, .38, math.sin(a)*.26), (math.cos(a)*.44, .33, math.sin(a)*.44)], 10), np.linspace(.12, .04, 10), 8) for a in (.3, 1.7, 2.9, 4.2, 5.4)], .018, 2); add('batang', tv, tf); B_ = BVHTree.FromPolygons(tv.tolist(), tf)
for _ in range(38):
    a, y0, L, tw = rng.uniform(0, 2*pi), rng.uniform(.6, 2.6), rng.uniform(.2, .8), rng.uniform(-.5, .5); p = []
    for t in np.linspace(0, 1, 10): b = a+tw*t; d = A(math.cos(b), 0, math.sin(b)); h = B_.ray_cast(Vector(A(0, y0+L*t, 0)+d*1.2), Vector(-d)); h[0] and p.append(np.array(h[0])+d*.003)
    len(p) > 4 and garis(p, rng.uniform(.5, .9))
# ---- the crowd: half rings that look at the trunk; an aisle for the king in front
n_ = 0
for r in np.arange(4.6, 15.2, .92):
    k = int(2*pi*r/.74)
    for j in range(k):
        a = 2*pi*(j+.5*(int(r*10) % 2))/k+rng.normal()*.012; q = r+rng.normal()*.10; x, z = q*math.sin(a), q*math.cos(a)
        if (abs(x) < 1.55+.03*r and z > 0) or (z < 0 and r < 6.4 and abs(x) < 2.6) or rng.random() < .07 or (z < -7.5) or np.hypot(x, z-8) < 2.7 or (r > 12.5 and rng.random() < .35): continue
        berdiri(x, z, math.atan2(-x, -z), float(H(x, z))); n_ += 1
print('crowd', n_)
# ---- poles with banners round the ground, in front of the town
API = []
def tiang(x, z, h, mat, a=0.):
    y = float(H(x, z)); add('kayu', *tube(np.array([(x, y-.1, z), (x, y+h/2, z), (x, y+h, z)]), (.045, .04, .032), 9)); M = putar(a); add('kayu', *tube(np.array([A(-.05, h-.12, .03), A(.72, h-.12, .03)])@M.T+A(x, y, z), .02, 7)); U_, V_ = np.meshgrid(np.linspace(0, 1, 26), np.linspace(0, 1, 30), indexing='ij')
    P = np.stack([.06+.62*U_, h-.14-(1.95-.34*np.abs(U_-.5)*2)*V_, .03+.05*np.sin(U_*9)*(.3+V_)], -1)@M.T+A(x, y, z); lembar(P, mat, tuple(M@A(0, 0, 1)), zona=np.where((np.minimum(U_, 1-U_) < .06) | ((V_ > .80) & (V_ < .87)), 1., -1.).ravel(), tebal=.9)
for i, (x, z, a) in enumerate(((-3.0, -3.4, .15), (2.6, -3.6, -.1), (-6.6, -7.2, .2), (6.2, -7.4, -.15), (-11, -4, .5), (11, -3.6, -.6), (-2.3, 9.6, .3), (2.3, 9.6, 2.9), (-13, 3, 1.2), (13, 3.4, -1.2))): tiang(x, z, 4.3+.25*(i % 3), 'kain%d' % (1+i % 2), a)
# ---- the town: wall with a gate, towers, flat houses, the palace on a rise
def rumah(x, z, w, h, d, a=0., mat='plester'):
    y = float(H(x, z))-.3; kotak_((x, y+h/2, z), (w, h, d), mat, a); M = putar(a); kotak_(A(x, y+h+.07, z), (w+.22, .20, d+.22), 'bata', a)
    for q in np.arange(-w/2+.7, w/2-.3, 1.25): hh = rng.choice([.45, .62, .78]); hh*h > 1 and kotak_(A(x, y+h*hh, z)+M@A(q, 0, d/2+.01), (.42, .66, .06), 'jendela', a, tebal=.7)
tembok((-26, 0, -15.5), (-2.5, 0, -14.5), 3.6, .7, 'bata', .03, .35); tembok((2.5, 0, -14.5), (26, 0, -15.5), 3.6, .7, 'bata', .03, .35)
for x in np.arange(-25, 26, 1.3): abs(x) > 2.9 and block(A(x, 3.75+float(H(x, -15)), -14.95-.035*abs(x)), A(.62, .55, .62), 0, 0, 'bata', jit=.05, tilt=.01)
for s in (-1, 1): kotak_((s*2.55, 2.5+float(H(0, -14.5)), -14.5), (1.7, 5.4, 1.7), 'plester'); kotak_((s*2.55, 5.3+float(H(0, -14.5)), -14.5), (1.95, .3, 1.95), 'bata'); kotak_((s*2.55, 4.0, -13.62), (.5, .95, .06), 'jendela', tebal=.7)
U = lengkung(3.4, 2.4, 3.9, 16); papan([(-1.8, -.3), (-1.8, 4.9), (1.8, 4.9), (1.8, -.3), (1.68, -.3)]+[(a*.985, b) for a, b in U[::-1]]+[(-1.68, -.3)], .9, A(0, float(H(0, -14.5)), -14.5), 0, 'plester')
for x, z, w, h, d, a in ((-7, -19, 4.5, 4.6, 4, .1), (-13, -20, 5, 5.4, 4.6, -.1), (-19.5, -21, 5.5, 4.4, 5, .15), (7.5, -19.5, 4.8, 5.0, 4, -.12), (14, -20.5, 5.4, 4.4, 4.6, .1), (20.5, -22, 5, 5.6, 5, -.1), (-9.5, -26, 6, 6.6, 5, .05), (10.5, -26.5, 6, 6.2, 5, -.05), (-24, -28, 6, 6, 5, .1), (25, -29, 6, 6.4, 5, 0), (-17, -30, 6, 7.4, 5, 0), (18, -31, 6, 7.8, 5, .1)): rumah(x, z, w, h, d, a)
yk = float(H(0, -36))-.3
for x, w, h in ((0, 15, 9.5), (-9.6, 4.2, 13), (9.6, 4.2, 13), (0, 7, 13.5)): z = -37 if w != 7 else -38; kotak_((x, yk+h/2, z), (w, h, 6), 'plester'); kotak_((x, yk+h+.2, z), (w+.6, .5, 6.6), 'emas'); [kotak_((x+q, yk+h*.70, z+3.03), (.7, 1.7, .06), 'jendela', tebal=.7) for q in np.arange(-w/2+1.1, w/2-.6, 1.7)]
for x, z, h in ((-5, -17, 8), (4.9, -17.4, 7.4), (-16, -17.5, 7.6), (17, -18, 8.4), (-22, -12, 7.6), (22.5, -11.5, 8), (-12, -33, 11), (13, -34, 11)): poplar(x, z, h, y=float(H(x, z)))
for x, z, r in ((-15.5, -12.6, .8), (15.6, -12.4, .8), (-19, -6, .8), (19, -5, .9), (-18, 8, .9), (18.5, 9, .8), (-9, -13, .6), (9.5, -13, .6)): semak_(x, z, r, float(H(x, z)))
rumput_([(q*math.sin(a), q*math.cos(a), rng.uniform(.14, .28), 7) for a, q in zip(rng.uniform(0, 2*pi, 150), rng.uniform(15.5, 26, 150)) if q*math.cos(a) > -13])
ring('bukit1', 50, 68, (4, 10), (2, 3, 5, 9), 8, .7); ring('bukit2', 84, 108, (12, 24), (2, 5, 7, 11), 4, .7); ring('bukit3', 132, 174, (28, 60), (3, 4, 9, 14, 23), 17, .6)
# ---- the trench: 12 m long, earth thrown up on both sides, fire in it
ZP = 34.; y0 = max(float(H(x, ZP+q)) for x in (-6, 0, 6) for q in (-1, 0, 1)); X, Z = np.meshgrid(np.linspace(-8.5, 8.5, 90), np.linspace(-3.6, 3.6, 60), indexing='ij'); u = np.abs(Z)-.12*np.sin(X*2.1)-.06*np.sin(X*5.3); ujung = step(7.6, 6.4, np.abs(X)); Y_ = y0+.05+(.34*np.exp(-((u-1.12)/.34)**2)-1.15*step(.86, .52, u))*ujung-.35*step(2.2, 3.5, np.abs(Z)); lembar(np.stack([X, Y_, ZP+Z], -1), 'galian', zona=((.92-u)*4*ujung-2*(1-ujung)).ravel(), tebal=0)
for _ in range(90): x, e = rng.uniform(-6.6, 6.6), rng.choice([-1, 1]); s = rng.uniform(.05, .15); rock(A(x, y0+.33, ZP+e*(1.15+rng.normal()*.16)), A(1.2, .8, 1)*s, k=1, mat='batu', tebal=.7)
for x in np.arange(-6, 6.1, .55): d = rng.normal()*.5; add('arang', *tube(np.array([(x-.5, y0-.72, ZP+d*.5-.2), (x+.5, y0-.45+rng.uniform(0, .2), ZP-d*.5+.2)]), (.07, .05), 7), tebal=.7)
for x in np.linspace(-5.6, 5.6, 11): API.append((x+rng.normal()*.08, y0-.22, ZP+rng.normal()*.12, rng.uniform(1.3, 1.8)))
print('TRENCH y', round(y0, 3)); simpan_set('lapangan', API)
