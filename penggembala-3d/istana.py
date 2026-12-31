"""The throne hall of the kingdom story: two rows of painted columns, a red runner from the gate to the throne, sun falling through high windows, braziers, banners.
   blender -b --factory-startup --python-exit-code 1 --python istana.py   ->  www/istana.glb
The hadith names no country, year or building: all of this is our invention. No religious signs, no figures. The throne stands at z = -6.7, the gate at z = +8; the hall must look good both ways."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alat_set.py'), encoding='utf8').read()); rng = np.random.default_rng(12)
LX, ZB, ZD, T_ = 3.9, -8.0, 8.0, 6.6; S_ = unit(A(-.72, .62, .25)); JEN = (-5.2, -2.6, 0., 2.6, 5.2); JY0, JY1, JW = 3.45, 5.55, .95
tanah_(lambda x, z: np.where(z > 8, 1.9-np.abs(x), -1.), turun=.30)
# ---- floor of large slabs
s = np.linspace(-LX, LX, 30); X, Z = np.meshgrid(s, np.linspace(ZB, ZD+1.6, 50), indexing='ij'); lembar(np.stack([X, 0*X, Z], -1), 'ubin', tebal=0)
for z in np.arange(ZB+.5, ZD+1.4, 1.05): [garis([A(a, .004, z), A((a+b)/2, .004, z+.004), A(b, .004, z)], .6, 'garis_pasir') for a, b in ((-LX, -1.0), (1.0, LX))]
for i, z in enumerate(np.arange(ZB+.5, ZD+.4, 1.05)): [garis([A(x+(i % 2)*.5, .004, z), A(x+(i % 2)*.5+.003, .004, z+.5), A(x+(i % 2)*.5, .004, z+1.05)], .55, 'garis_pasir') for x in (-4.2, -3.1, -2.0, 1.5, 2.6, 3.7)]
# ---- runner: red with a cream border and diamonds
n, m = 34, 420; X, Z = np.meshgrid(np.linspace(-.92, .92, n), np.linspace(-4.75, ZD-.1, m), indexing='ij'); e = .92-np.abs(X); z_ = np.maximum(.035-np.abs(e-.16), .10-(np.abs(X)*.8+np.abs((Z+.45) % .9-.45))); lembar(np.stack([X, .016+.004*np.sin(X*6+Z*2), Z], -1), 'permadani', zona=z_.ravel()*8, tebal=.9)
# ---- walls: painted foot, gold line, a band of triangles under the roof
kotak_((LX+.25, T_/2, 0), (.5, T_, 16.6), 'plester'); kotak_((0, T_/2, ZB-.25), (2*LX+1, T_, .5), 'plester')
kotak_((-LX-.25, JY0/2, 0), (.5, JY0, 16.6), 'plester'); kotak_((-LX-.25, (JY1+T_)/2, 0), (.5, T_-JY1, 16.6), 'plester'); ez = [-8.3]+[q for z in JEN for q in (z-JW/2, z+JW/2)]+[8.3]
for a, b in zip(ez[::2], ez[1::2]): kotak_((-LX-.25, (JY0+JY1)/2, (a+b)/2), (.5, JY1-JY0+.02, b-a), 'plester')
for z in JEN:
    kotak_((-LX+.04, JY0-.05, z), (.20, .10, JW+.34), 'emas'); garis([A(-LX+.012, y, z+q) for y, q in ((JY0, -JW/2-.09), (JY1+.09, -JW/2-.09), (JY1+.09, JW/2+.09), (JY0, JW/2+.09))], .8)
    for q in (-.16, .16): kotak_((-LX-.2, (JY0+JY1)/2, z+q), (.05, JY1-JY0, .045), 'kayu', tebal=.6)
U = lengkung(2.9, 3.0, 4.6, 18); papan([(-LX-.5, -.3), (-LX-.5, T_), (LX+.5, T_), (LX+.5, -.3), (1.45, -.3)]+U[::-1]+[(-1.45, -.3)], .7, A(0, 0, ZD+.1), 0, 'plester')
for w, k in ((3.2, 1.), (3.6, .7)): garis([A(x, y, ZD-.262) for x, y in lengkung(w, 3.0, 4.6+(w-2.9)*.55, 18)], k)
def dinding_(f, L, atas):                                    # painted parts of a wall: f(u, y) -> point just in front of it
    for y0, y1, mat, pola in ((0, 1.15, 'merah_d', None), (1.15, 1.25, 'emas', None), (T_-.98, T_-.42, 'pita', 1)):
        nu = int(L*(22 if pola else 2)); U_, Y_ = np.meshgrid(np.linspace(-L/2, L/2, nu), np.linspace(y0, y1, 14 if pola else 3), indexing='ij'); lembar(f(U_, Y_), mat, atas, zona=(((Y_-y0)/(y1-y0)*.92-np.abs((U_/.42) % 1-.5)*2+.02).ravel() if pola else -9), tebal=0)
    for y in (1.15, 1.25, T_-.98, T_-.42): U_ = np.linspace(-L/2, L/2, 30); garis(f(U_, 0*U_+y), .7)
dinding_(lambda u, y: np.stack([0*u+LX-.012, y, u], -1), 16, (-1, 0, 0)); dinding_(lambda u, y: np.stack([0*u-LX+.012, y, u], -1), 16, (1, 0, 0)); dinding_(lambda u, y: np.stack([u, y, 0*u+ZB+.012], -1), 9.2, (0, 0, 1))
for s in (-1, 1): X, Y_ = np.meshgrid(np.linspace(1.9, LX, 4)*s, np.linspace(0, 1.15, 3), indexing='ij'); lembar(np.stack([X, Y_, 0*X+ZD-.262], -1), 'merah_d', (0, 0, -1), tebal=0); garis([A(1.9*s, 1.15, ZD-.27), A(3.2*s, 1.15, ZD-.27), A(LX*s, 1.15, ZD-.27)], .8)
# ---- roof and beams
kotak_((0, T_+.15, 0), (2*LX+1.2, .3, 17), 'kayu')
for z in np.arange(-7.4, 7.6, 1.3): kotak_((0, T_-.14, z), (2*LX, .26, .24), 'kayu'); garis([A(x, T_-.20, z+.125) for x in np.linspace(-LX, LX, 12)], .55); garis([A(x, T_-.20, z-.125) for x in np.linspace(-LX, LX, 12)], .55)
for x in (-2.02, 2.02): kotak_((x, T_-.42, 0), (.36, .32, 16), 'kayu')
# ---- columns: dark red shaft with gold rings, cream above
TIANG = [(s*2.02, z) for z in (-4.0, -1.35, 1.3, 3.95, 6.6) for s in (-1, 1)]
for x, z in TIANG:
    g = A(x, 0, z); kotak_((x, .11, z), (.92, .22, .92), 'batu'); v, f = lathe([(.44, .22), (.47, .30), (.44, .40), (.36, .46)], g, 26); add('emas', v, f, tutup=False); v, f = lathe([(.36, .46), (.355, 1.6), (.345, 2.35)], g, 26); add('merah_d', v, f, tutup=False); v, f = lathe([(.345, 2.35), (.38, 2.38), (.38, 2.50), (.345, 2.53)], g, 26); add('emas', v, f, tutup=False)
    v, f = lathe([(.335, 2.53), (.31, 4.0), (.30, 5.05)], g, 26); add('tiang', v, f, tutup=False); v, f = lathe([(.30, 5.05), (.34, 5.08), (.34, 5.18), (.31, 5.22), (.40, 5.42), (.56, 5.62), (.58, 5.72)], g, 26); add('emas', v, f, tutup=False); kotak_((x, 5.86, z), (1.16, .28, 1.16), 'batu')
    b = np.linspace(0, 2*pi, 30); [garis(g+np.stack([np.cos(b)*r, 0*b+y, np.sin(b)*r], 1), .6) for r, y in ((.361, .47), (.352, 2.34), (.382, 2.44), (.341, 2.54), (.343, 5.13), (.565, 5.62))]
    for a in np.arange(0, 2*pi, pi/7): garis([g+A(math.cos(a)*(.337-.036*(y-2.6)/2.4), y, math.sin(a)*(.337-.036*(y-2.6)/2.4)) for y in np.linspace(2.62, 4.98, 8)], .42)
# ---- the throne on three steps
for i, (w, d) in enumerate(((4.6, 3.1), (3.9, 2.65), (3.1, 2.2))): kotak_((0, .11+.22*i, ZB+d/2), (w, .22, d), 'batu'); kotak_((0, .205+.22*i, ZB+d+.012), (w-.02, .035, .03), 'emas', tebal=.7)
Y0 = .66; X, Z = np.meshgrid(np.linspace(-.62, .62, 12), np.linspace(ZB+.3, ZB+2.2, 20), indexing='ij'); lembar(np.stack([X, 0*X+Y0+.012, Z], -1), 'permadani', zona=((.03-np.abs(.62-np.abs(X)-.10))*8).ravel(), tebal=.8)
for i in range(3): y = Y0-.22*i; q = ZB+(2.2, 2.65, 3.1)[i]; P = np.array([[A(x, y+.012, q-.44), A(x, y+.012, q+.022), A(x, y-.21, q+.030)] for x in np.linspace(-.62, .62, 8)]); lembar(P, 'permadani', (0, .7, .7), zona=np.repeat((.03-np.abs(.62-np.abs(np.linspace(-.62, .62, 8))-.10))*8, 3), tebal=0)
g = A(0, Y0, ZB+1.05); kotak_(g+A(0, .24, 0), (1.12, .48, .86), 'batu'); kotak_(g+A(0, .50, .0), (1.20, .07, .92), 'emas'); v, f = ball(g+A(0, .575, .05), A(.50, .075, .39), 3, .02); add('kain1', v, f)
papan([(a, b) for a, b in lengkung(1.36, 1.75, 2.75)], .16, g+A(0, 0, -.42), 0, 'emas'); papan([(a, b+.55) for a, b in lengkung(1.02, 1.05, 1.88)], .05, g+A(0, 0, -.33), 0, 'kain1'); garis([g+A(a, b+.55, -.298) for a, b in lengkung(.86, 1.02, 1.74)], .7, 'garis_emas')
for s in (-1, 1): kotak_(g+A(s*.56, .78, .03), (.15, .11, .84), 'emas'); kotak_(g+A(s*.56, .62, .40), (.13, .24, .10), 'emas'); [add('emas', *ball(g+A(s*.56, .87, .44), A(.085, .085, .085), 3, 0))]; [add('emas', *ball(g+A(s*.68, 1.82, -.42), A(.10, .13, .10), 3, 0))]
kotak_(g+A(0, .09, .80), (.72, .18, .34), 'emas'); v, f = ball(g+A(0, .20, .80), A(.33, .05, .15), 3, .02); add('kain1', v, f)
U = lengkung(3.3, 3.3, 4.9, 18); papan([(a, b) for a, b in U], .05, A(0, Y0-.1, ZB+.05), 0, 'relung'); [garis([A(a*k, (b)*(1+(k-1)*.7)+Y0-.1, ZB+.09) for a, b in U], .9) for k in (1.03, 1.10)]
for i in range(15): a = pi*(i+.5)/15; p = lambda r: A(math.cos(a)*r, Y0+2.0+math.sin(a)*r*1.05, ZB+.085); garis([p(.95), p(1.1), p(1.28)], 1.1, 'garis_emas')            # plain rays of gold behind the throne
# ---- cloth: curtains beside the throne, banners between the columns
def tirai(x0, x1, y0, y1, mat, at, a, lip=8, dalam=.07, naik=0.):
    U_, V_ = np.meshgrid(np.linspace(0, 1, 44), np.linspace(0, 1, 26), indexing='ij'); X = x0+(x1-x0)*U_; Y_ = y1-(y1-(y0+naik*np.abs(U_-.5)*2))*V_; D = dalam*np.sin(U_*lip*2*pi)*(.45+.55*V_); P = np.stack([X, Y_, D], -1)@putar(a).T+at; w = np.maximum(np.where((V_ > .86) & (V_ < .93), 1., -1.), np.where(np.minimum(U_, 1-U_) < .035, 1., -1.)); lembar(P, mat, tuple(putar(a)@A(0, 0, 1)), zona=w.ravel(), tebal=.9)
for s in (-1, 1): tirai(-.55, .55, .75, 5.3, 'kain1', A(s*2.15, 0, ZB+.55), 0, 5, .10); add('emas', *tube(np.array([A(s*1.5, 5.32, ZB+.55), A(s*2.8, 5.32, ZB+.55)]), .035, 8)); v, f = lathe([(.33, 0), (.36, .05), (.33, .10)], A(s*2.15, 2.05, ZB+.55), 18); add('emas', v*A(1, 1, .45)+A(0, 0, (ZB+.55)*.55), f, tutup=False)
for z, m_ in ((-2.68, 'kain2'), (-.03, 'kain1'), (2.62, 'kain2'), (5.28, 'kain1')):
    for s in (-1, 1): tirai(-.46, .46, 2.75, 5.35, m_, A(s*2.02, 0, z), -s*pi/2, 2.5, .035, .32); add('emas', *tube(np.array([A(s*2.02, 5.37, z-.62), A(s*2.02, 5.37, z+.62)]), .03, 8)); [garis([A(s*2.02, 5.38, z+q), A(s*2.02, 5.7, z+q), A(s*2.02, 6.05, z+q)], .7) for q in (-.4, .4)]
# ---- braziers, hanging lamps
API = []
def tungku(x, z, k=1., y=0.):
    g = A(x, y, z); [add('besi', *tube(np.array([g+A(math.cos(a)*.27, 0, math.sin(a)*.27)*k, g+A(math.cos(a)*.10, .52, math.sin(a)*.10)*k, g+A(math.cos(a)*.24, .86, math.sin(a)*.24)*k]), .024*k, 7)) for a in (.5, .5+2*pi/3, .5+4*pi/3)]; v, f = lathe(np.array([(.001, .78), (.16, .80), (.30, .92), (.34, 1.02), (.30, 1.02), (.25, .94), (.001, .90)])*k, g, 26); add('emas', v, f, tutup=False); [rock(g+A(rng.uniform(-.17, .17), .96, rng.uniform(-.17, .17))*k, A(.07, .05, .07)*k, k=0, mat='arang', tebal=.5) for _ in range(9)]
for x, z, k, w in ((-1.36, -4.55, 1.0, .78), (1.36, -4.55, 1.0, .78), (-1.36, 5.3, .92, .6), (1.36, 5.3, .92, .6)): tungku(x, z, k); API.append((x, 1.06*k, z, w))
for z in (-1.7, 2.6):
    g = A(0, 4.05, z); v, f = lathe([(.001, -.10), (.16, -.08), (.30, .02), (.34, .10), (.31, .10), (.26, .04), (.001, .0)], g, 26); add('emas', v, f, tutup=False); [garis([g+A(math.cos(a)*.32, .10, math.sin(a)*.32), g+A(math.cos(a)*.16, .55, math.sin(a)*.16), g+A(0, 1.0, 0)], 1.1) for a in (0, 2.1, 4.2)]; garis([g+A(0, 1.0, 0), g+A(0, 1.7, 0), g+A(0, 2.45, 0)], 1.3); API.append((0., 4.10, z, .45))
# ---- things along the walls and close to the camera
def tombak(x, z, a):
    for i in range(4): p = A(x, 0, z)+putar(a)@A(-.45+i*.3, .02, .32); q = A(x, 0, z)+putar(a)@A(-.42+i*.28, 2.45, .05); add('kayu', *tube(np.array([p, q]), .018, 7), tebal=.7); d = unit(q-p); papan([(-.05, 0), (0, .26), (.05, 0), (0, -.06)], .02, q+d*.02, a, 'besi', tebal=.7)
    M = putar(a); kotak_(A(x, 1.45, z)+M@A(0, 0, .13), (1.5, .07, .07), 'kayu', a)
for s, z in ((1, -2.9), (1, 2.4), (-1, 5.0), (-1, -.6)): tombak(s*(LX-.05), z, -s*pi/2)
for s, z in ((1, -.4), (-1, 1.9), (1, 5.4), (-1, -3.4)):               # round shields on the wall
    v, f = lathe([(.001, .13), (.10, .12), (.13, .06), (.36, .035), (.44, 0), (.44, -.03), (.001, -.03)], A(0, 0, 0), 30); R_ = np.array([[0, s*-1., 0], [0, 0, 1.], [-1. if s < 0 else 1., 0, 0]]); add('emas' if z > 0 else 'merah_d', v@np.array([[0, 0, 1.], [-s*1., 0, 0], [0, 1., 0]])+A(s*(LX-.05), 2.25, z), f if s < 0 else f, tutup=False)
for x, z, k in ((2.75, -4.55, 1.35), (3.35, -4.9, 1.6), (-2.75, -4.5, 1.35), (-3.35, -4.9, 1.6), (3.3, .9, 1.25), (-3.3, 3.4, 1.3), (1.25, 7.35, 1.15), (-1.25, 7.4, 1.0), (3.1, 4.4, 1.0)): kendi(A(x, 0, z), k)
for s in (-1, 1): x = s*3.30; z = -1.75 if s > 0 else -2.1; kotak_((x, .62, z), (.62, .06, 1.35), 'kayu'); [kotak_((x+a, .30, z+b), (.07, .60, .07), 'kayu', tebal=.7) for a in (-.24, .24) for b in (-.58, .58)]; v, f = lathe([(.001, 0), (.10, 0), (.06, .06), (.19, .13), (.24, .20), (.22, .20), (.001, .12)], A(x, .65, z-.25), 24); add('emas', v, f, tutup=False); [add('delima', *ball(A(x+a, .65+h, z-.25+b), A(.06, .06, .06), 2, .03), tebal=.7) for a, b, h in ((-.09, .02, .20), (.08, .05, .20), (0, -.09, .20), (.0, .02, .29))]; kendi(A(x, .65, z+.34), .5)
for x, z, r in ((-1.18, 3.05, .30), (1.18, 2.2, .30), (-3.2, .6, .36), (3.2, 3.2, .34)): v, f = lathe([(.001, 0), (.20, 0), (.28, .22), (.30, .46), (.33, .50), (.27, .50), (.001, .42)], A(x, 0, z), 24); add('gerabah', v, f, tutup=False); daun('daun', A(x, .50+r*.9, z), r, 300, .24, .06, 1.15, .22)
# ---- doors standing open, steps, and the town outside
D = lengkung(2.9, 3.0, 4.6, 18); daun_ = [(x+1.45, y) for x, y in D if x <= .001]+[(1.45, 0)]
for s in (1, -1):
    a = -pi/2+.30 if s > 0 else -pi/2-.30; q = daun_ ; at = A(-s*1.47, .02, ZD-.30); M = putar(-a if False else a); papan(q, .10, at, a, 'kayu')
    for y in (.5, 1.5, 2.5): [garis([at+M@A(x, y+o, z_) for x in np.linspace(.06, 1.38, 6)], .8) for z_ in (.055, -.055) for o in (0, .12)]
    for y in np.arange(.35, 2.9, .5): [add('emas', *ball(at+M@A(x, y+.06, z_), A(.035, .035, .035), 1, 0), tebal=.5) for x in (.3, .72, 1.14) for z_ in (.06, -.06)]
for i in range(4): kotak_((0, -.10-.12*i, ZD+1.75+.42*i), (5.2+.5*i, .20, .5), 'batu')
for x, z, w, h, d in ((-9, 20, 5, 3.2, 4), (-15, 26, 7, 4.4, 5), (9.5, 22, 6, 3.6, 5), (16, 28, 7, 5, 5), (-5.5, 33, 6, 4.2, 4), (5, 36, 7, 3.6, 5), (-24, 34, 8, 5, 6), (25, 36, 8, 4.4, 6), (-1, 44, 9, 5.4, 5)): block(A(x, float(H(x, z))+h/2-1, z), A(w, h+1, d), rng.uniform(-.2, .2), 0, 'bata', jit=.02, tilt=0); [kotak_((x+q*w, float(H(x, z))+h*.42, z-d/2-.02), (.55, .9, .05), 'relung', tebal=.6) for q in (-.25, .2)]
for s in (-1, 1): kotak_((s*4.6, .55, ZD+5.0), (.5, 2.0, 9), 'plester')
for x, z, h in ((-6.5, 13, 7), (6.8, 14, 8), (-7.5, 17.5, 8), (8, 18.5, 7), (-3.8, 27, 8), (12, 32, 8)): poplar(x, z, h)
for x, z, r in ((-3.7, 10.4, .5), (3.8, 10.8, .55), (-3.9, 13.2, .45), (3.7, 13.8, .5)): semak_(x, z, r)
ring('bukit1', 48, 66, (3, 8), (2, 3, 5, 9), 8, .7); ring('bukit2', 80, 104, (10, 20), (2, 5, 7, 11), 4, .7); ring('bukit3', 130, 172, (28, 58), (3, 4, 9, 14, 23), 17, .6)
# ---- beams of sun from the windows down to the floor
for z in JEN:
    c = np.array([A(-LX, y, z+q) for y, q in ((JY0+.05, -JW/2), (JY1-.05, -JW/2), (JY1-.05, JW/2), (JY0+.05, JW/2))]); L = np.linspace(0, 1, 6); P = np.stack([c-S_*((c[:, 1]-.01)/S_[1])[:, None]*t for t in L]); add('berkas', P.reshape(-1, 3), [tuple(q) for q in (np.array([[i*4+j, i*4+(j+1) % 4, (i+1)*4+(j+1) % 4, (i+1)*4+j] for i in range(5) for j in range(4)])).tolist()], tebal=0, tutup=False)
simpan_set('istana', API)
