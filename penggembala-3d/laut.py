"""The sea of the kingdom story: a small boat (the hadith: qurqur) between high waves in dark weather, and 30 m to the right a strip of beach where the youth comes ashore.
   blender -b --factory-startup --python-exit-code 1 --python laut.py   ->  www/laut.glb
Water level y = 0. The boat lies along x, its middle at 0, 0; people stand on the boards at y = -.10. Shore line at about x = 30. The waves move by themselves (OMBAK in www/latar.js)."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alat_set.py'), encoding='utf8').read()); rng = np.random.default_rng(8)
def laut(x, z):
    """height of the water"""
    d = np.hypot(x*.62, z*1.15); y = .26*np.sin(x*.62+z*.35)+.20*np.sin(x*.35-z*.95+1.4)+.10*np.sin(x*1.7+z*1.1+.6)+.06*np.sin(x*2.9-z*2.3); y = y*step(1.0, 5, d)*1.35
    r = lambda jarak, tebal, h: h*np.exp(-np.where(jarak > 0, (jarak/tebal)**2, (jarak/(tebal*2.6))**2))                             # a wave: steep in front, long behind
    y = y+r(z+6.4+.9*np.sin(x*.32+.5), 1.25, 2.6*(.55+.45*np.sin(x*.30+2.4)))+r(z+13+1.4*np.sin(x*.22), 2.0, 4.0*(.6+.4*np.sin(x*.17+.9)))+r(z+24+2*np.sin(x*.13+2), 3.2, 5.0*(.6+.4*np.sin(x*.11+3)))
    y = y+r(-(x+8.5)+.8*np.sin(z*.4), 1.5, 2.4*(.5+.5*np.sin(z*.35+.6)))-.5*np.exp(-((z-3.2)/1.6)**2)*step(9, 4, np.abs(x))+r(-(z-7.6)+.6*np.sin(x*.5), 1.2, .9*(.5+.5*np.sin(x*.42)))
    pantai = step(20, 27, x); return y*(1-pantai)+pantai*(.10*np.sin(x*2.2+.8*np.sin(z*.6))-.02)
sx = np.linspace(-1, 1, 300); sx = 60*np.sign(sx)*np.abs(sx)**1.9; X, Z = np.meshgrid(np.r_[sx[sx < 29], 29.3, 30.2], sx, indexing='ij'); Y_ = laut(X, Z); P = np.stack([X, Y_, Z], -1); gx, gz = np.gradient(Y_, axis=0)/np.maximum(np.gradient(X, axis=0), 1e-6), np.gradient(Y_, axis=1)/np.maximum(np.gradient(Z, axis=1), 1e-6)
punc = lambda jarak, tebal, h: np.exp(-((jarak+.10*tebal)/(.42*tebal))**2)*np.clip(h, 0, 1.2); lari = lambda jarak, tebal, h: step(0, .25*tebal, jarak)*step(1.15*tebal, .3*tebal, jarak)*np.clip(h, 0, 1); garis_ = np.sin(X*2.3+Z*3.1+1.8*np.sin(Y_*2.6+X*.7))*.45+.35*np.sin(X*6.1-Y_*5+Z*2)+.45*noise(X, Z, 1.6); buih = np.full(X.shape, -1.05)
for j_, t_, h_ in ((Z+6.4+.9*np.sin(X*.32+.5), 1.25, 2.0*(.55+.45*np.sin(X*.30+2.4))), (Z+13+1.4*np.sin(X*.22), 2.0, 2.2*(.6+.4*np.sin(X*.17+.9))), (Z+24+2*np.sin(X*.13+2), 3.2, 2.2*(.6+.4*np.sin(X*.11+3))), (-(X+8.5)+.8*np.sin(Z*.4), 1.5, 1.8*(.5+.5*np.sin(Z*.35+.6))), (-(Z-7.6)+.6*np.sin(X*.5), 1.2, .8*(.5+.5*np.sin(X*.42)))): buih = np.maximum(buih, -1.05+1.35*punc(j_, t_, h_)+.45*garis_+.62*lari(j_, t_, h_)*(garis_ > .25))
buih = np.maximum(buih, -1.35+.75*garis_+.6*noise(X, Z, 3.1)); buih = np.maximum(buih, np.where(X > 27, 1.5-np.abs(X-29.6-.35*np.sin(Z*1.3)-.15*np.sin(Z*3.7))*3.2, -9)); lembar(P, 'ombak', zona=buih.ravel(), tebal=0)
for _ in range(420):                                                                 # drawn lines along the waves
    x, z = rng.uniform(-13, 13), rng.uniform(-17, 9); L = rng.uniform(.35, 1.5)*(1+.05*abs(z)); p = rng.uniform(0, 6); q = np.array([(x+L*(t-.5), z+.10*math.sin(t*5+p)) for t in np.linspace(0, 1, 12)])
    if np.hypot(x*.5, z) > 1.35: garis(np.stack([q[:, 0], laut(q[:, 0], q[:, 1])+.018, q[:, 1]], 1), rng.uniform(.6, 1.4), 'garis_buih' if rng.random() < .62 else 'garis_ombak')
for _ in range(150):                                                                 # flecks of foam
    x, z = rng.uniform(-9, 9), rng.uniform(-9, 6)
    if np.hypot(x*.5, z) > 1.2: r = rng.uniform(.008, .026); v, f = ball(A(x, float(laut(np.array(x), np.array(z)))+.01, z), A(1.8, .3, 1)*r, 2, .1); add('buih', v, f, tebal=0)
# ---- the boat: 5.2 m, planks, a mast with a torn sail
PJ, GELADAK = 2.6, -.10
def lambung(u, s, k=0.):
    """u -1..1 along the boat, s 0 (keel) .. 1 (gunwale), k = thinner towards the inside"""
    l = np.maximum(1-np.abs(u)**2.6, 0)**.62*(.86-k); atas = .60+.42*np.abs(u)**2.6; bawah = -.50+.58*np.abs(u)**3.2+k*.8; a = s*pi/2; return np.stack([u*(PJ-k*.8)*(1+.05*s*np.abs(u)), bawah+(atas-bawah)*(1-np.cos(a))**.85, l*np.sin(a)**.62], -1)
miring = lambda v: np.asarray(v)@np.array([[math.cos(.09), math.sin(.09), 0], [-math.sin(.09), math.cos(.09), 0], [0, 0, 1]])@np.array([[1, 0, 0], [0, math.cos(.10), math.sin(.10)], [0, -math.sin(.10), math.cos(.10)]])
U_, S_ = np.meshgrid(np.linspace(-.995, .995, 70), np.linspace(0, 1, 26), indexing='ij')
for e in (-1, 1):
    for k, mat in ((0., 'kayu_k'), (.055, 'kayu_d')): P = lambung(U_, S_, k)*A(1, 1, e); lembar(miring(P), mat, (0, -.2, e) if k == 0 else (0, .3, -e), tebal=.9 if k == 0 else .5)
    add('kayu', *tube(miring(lambung(np.linspace(-.995, .995, 60), np.full(60, 1.), .02)*A(1, 1, e)+A(0, .01, 0)), .045, 10))
    for s in (.28, .42, .55, .68, .80, .90): garis(miring(lambung(np.linspace(-.97, .97, 40), np.full(40, s))*A(1, 1, e*1.006)+A(0, 0, e*.004)), .9); garis(miring(lambung(np.linspace(-.9, .9, 40), np.full(40, s), .055)*A(1, 1, e*.994)), .6)
    for u in np.linspace(-.78, .78, 9): add('kayu', *tube(miring(lambung(np.full(12, u), np.linspace(.25, .99, 12), .075)*A(1, 1, e)), .022, 7), tebal=.7)
for u in (-1, 1): add('kayu', *tube(miring(spline([(u*2.05, -.42, 0), (u*2.52, .10, 0), (u*2.70, .72, 0), (u*2.72, 1.30, 0), (u*2.60, 1.52, 0)], 16)), np.linspace(.07, .05, 16), 10))
lebar_ = lambda u: float(np.maximum(1-abs(u)**2.6, 0)**.62*.70)
for x in np.arange(-1.9, 1.95, .235): w = lebar_(x/PJ); v, f = hull(np.array([[x+a, GELADAK-.02+b, c*w] for a in (-.105, .105) for b in (-.018, .018) for c in (-1, 1)]), .006); add('kayu', miring(v), f, tebal=.7, warna=rng.choice([-1, 0, 1]))
for x in (-1.35, 1.25): w = lebar_(x/PJ)*1.14; v, f = hull(np.array([[x+a, .30+b, c*w] for a in (-.13, .13) for b in (-.025, .025) for c in (-1, 1)]), .008); add('kayu', miring(v), f)
add('kayu', *tube(miring(np.array([(.42, -.4, 0), (.43, 1.2, 0), (.45, 2.6, 0), (.46, 3.7, 0)])), (.075, .07, .055, .04), 12)); yard = np.array([(-.95, 3.05, .10), (.45, 3.28, .09), (1.75, 3.62, .08)]); add('kayu', *tube(miring(spline(yard, 14)), .035, 9))
Uu, Vv = np.meshgrid(np.linspace(0, 1, 46), np.linspace(0, 1, 40), indexing='ij'); atas_ = np.stack([np.interp(Uu, [0, .52, 1], yard[:, k]) for k in range(3)], -1); P = atas_+np.stack([-.18*Vv+.10*np.sin(Vv*3), -(.74+.20*np.sin(Uu*7+1)+.12*np.sin(Uu*17))*Vv, .10+.26*np.sin(Vv*pi*.8)*np.sin(Uu*pi)**.6+.05*np.sin(Uu*22)], -1); P = miring(P); v = P.reshape(-1, 3); f = grid(46, 40); fu, fv = Uu.ravel(), Vv.ravel()
robek = [(.24, .62, .05, .5), (.70, .74, .045, .4), (.48, .92, .07, .2)]; buang = lambda i: any(abs(fu[i]-a-.02*math.sin(fv[i]*20)) < w*max(0, (fv[i]-b)/.4+.12) and fv[i] > b for a, b, w, _ in robek); f = [q for q in f if not all(buang(i) for i in q)]; n = normals(v, f); n = n if n[:, 2].mean() > 0 else -n; add('layar', v, f, n=n, zona=(np.where((fv > .52) & (fv < .70), 1., -1.)), tebal=.8, tutup=False)
for a, b in (((.46, 3.68, 0), (-2.55, 1.35, 0)), ((.46, 3.68, 0), (2.58, 1.40, 0)), ((.45, 3.3, 0), (.10, .62, .84)), ((.45, 3.3, 0), (.10, .62, -.84)), ((-.95, 3.05, .1), (-1.7, .66, .74)), ((1.75, 3.62, .08), (1.9, .74, .66))): p = np.linspace(a, b, 14); p[:, 1] -= .10*np.sin(np.linspace(0, pi, 14)); add('tali', *tube(miring(p), .011, 6), tebal=.7)
for x, z, r in ((-2.0, .12, .15), (1.75, -.10, .13)):
    for i in range(3): a = np.linspace(0, 2*pi, 22); add('tali', *tube(miring(np.stack([x+np.cos(a)*r*(1-.1*i), 0*a+GELADAK+.03+.035*i, z+np.sin(a)*r*(1-.1*i)], 1)), .016, 6), tebal=.6)
for e, x in ((1, -.9), (-1, .9)): p = np.array([(x+.2, .45, e*.35), (x, .66, e*.80), (x-.5, .12, e*1.85), (x-.62, -.10, e*2.15)]); add('kayu', *tube(miring(spline(p, 16)), .026, 8)); v, f = hull(miring(np.array([p[2]+A(a, b-.02, e*c) for a in (-.09, .09) for b in (-.012, .012) for c in (-.05, .55)])+A(-.08, -.10, 0)), .006); add('kayu', v, f)
g = np.array([-1.72, .92, .02]); add('kayu', *tube(miring(np.array([(-1.72, .30, .02), (-1.72, 1.35, .02), (-1.5, 1.42, .02)])), .022, 7)); L_ = miring(np.array([(-1.5, 1.10, .02)]))[0]; v, f = lathe([(.001, 0), (.07, 0), (.075, .02), (.05, .04), (.001, .03)], L_, 14); add('besi', v, f, tutup=False); [garis([L_+A(math.cos(a)*.065, .03, math.sin(a)*.065), L_+A(math.cos(a)*.07, .13, math.sin(a)*.07), L_+A(0, .25, 0)], 1.1) for a in np.arange(5)*2*pi/5]
# ---- far waves, rocks in the sea, a dark coast
ring('bukit3', 130, 165, (5, 15), (3, 5, 9, 14), 12, .5)
for x, z, s in ((-15, -19, 2.2), (-13.4, -20, 1.3), (17, -25, 2.8), (14.8, -24, 1.2)): rock(A(x, float(laut(np.array(x), np.array(z)))+s*.3, z), A(1, 1.3, 1)*s, k=6, mat='karang')
# ---- the beach (x > 28)
sx = np.linspace(27.5, 60, 90); sz = np.linspace(-1, 1, 140); sz = 45*np.sign(sz)*np.abs(sz)**1.6; X, Z = np.meshgrid(sx, sz, indexing='ij'); Yp = lambda x, z: np.interp(x, [27, 29.6, 31, 34, 40, 60], [-.55, -.03, .10, .34, .8, 3.2])+.035*np.sin(x*2.3+z*1.1)*step(30, 32, x)+.5*step(36, 46, x)*noise(x, z, .5)
basah = 31.0+.3*np.sin(Z*1.1)+.15*np.sin(Z*2.9)-X; lembar(np.stack([X, Yp(X, Z), Z], -1), 'pasir', zona=basah.ravel()*3, tebal=0)
for x, z, s in ((32.6, -2.2, .34), (33.3, -2.7, .55), (31.4, 2.6, .24), (34.6, 2.4, .7), (35.4, 1.6, .4), (30.5, -3.6, .3), (36.8, -4.4, 1.1), (38, 4.8, 1.3)): rock(A(x, float(Yp(np.array(x), np.array(z)))+s*.3, z), A(1.2, .8, 1)*s, k=4, mat='karang')
for x, z, a, l in ((31.5, .95, .5, 1.3), (32.3, 1.2, 1.2, .9), (31.0, -1.5, 2.6, 1.1), (33.0, -.9, .2, .7)): v, f = hull(np.array([[p*l/2, q, r] for p in (-1, 1) for q in (-.018, .018) for r in (-.09, .09)])@putar(a).T+A(x, float(Yp(np.array(x), np.array(z)))+.03, z), .006); add('kayu_k', v, f); crack(v, f, 3, .5)
P = np.stack(np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, 1, 16), indexing='ij'), -1); lembar(np.stack([31.7+P[..., 0]*1.0+.1*np.sin(P[..., 1]*6), Yp(31.7+P[..., 0], -.4+P[..., 1])+.05+.05*np.abs(np.sin(P[..., 0]*8+P[..., 1]*5)), .3+P[..., 1]*.8+.12*np.sin(P[..., 0]*7)], -1), 'layar', zona=-9, tebal=.8)
for _ in range(90): x, z = rng.uniform(30.4, 38), rng.uniform(-6, 6); s = rng.uniform(.012, .04); rock(A(x, float(Yp(np.array(x), np.array(z)))+s*.2, z), A(1.3, .6, 1)*s, k=0, mat='karang', tebal=.6)
for _ in range(60): x, z = rng.uniform(31, 38), rng.uniform(-6, 6); l = rng.uniform(.3, .9); garis([A(x+.04*math.sin(t*6), float(Yp(np.array(x), np.array(z+l*(t-.5))))+.008, z+l*(t-.5)) for t in np.linspace(0, 1, 9)], .8, 'garis_pasir')
simpan_set('laut', [(*L_+A(0, .06, 0), .50)])
