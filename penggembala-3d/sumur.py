"""The dry well of the well story: wide at the bottom, narrow above, in a green valley with walls of dried brick and a brick tower far away.
   blender -b --factory-startup --python-exit-code 1 --python sumur.py             ->  www/sumur.glb          the whole place
   blender -b --factory-startup --python-exit-code 1 --python sumur.py -- potong   ->  www/sumur_potong.glb   the earth cut open at z = 0: teacher below, students above
   blender ... --python sumur.py -- potong ramai   ->  www/sumur_ramai.glb   try-out of 2026-12-29: the cut-open well, dressed so that no picture is empty (slanting sun, plants, niches, basket, things close to the camera)
The well stands at 0, 0; its floor lies at y = -4.2. The sources only say "a pit" (jubb): shape, depth and surroundings are ours."""
import os, sys; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alat_set.py'), encoding='utf8').read())
POTONG = 'potong' in sys.argv; RAMAI = 'ramai' in sys.argv; rng = np.random.default_rng(31); DASAR = -4.2; O = A(0, 0, 0)
def Rs(y): return np.interp(y, [-4.3, -4.0, -3.4, -2.7, -2.0, -1.3, 0], [1.40, 1.44, 1.36, 1.18, .98, .88, .86])
def jalan(z): return -.5*np.sin(np.clip(-z, 0, 60)*.22)*step(1.5, 12, -z)*(1+np.clip(-z, 0, 60)*.03)
def zona(x, z): return np.max([.62+.14*np.sin(z*.9)-np.abs(x-jalan(z))-9*(z > -1), 2.25+.16*np.sin(np.arctan2(z, x)*5)-np.hypot(x*.92, z), 1.0-np.hypot((x-3.4)*.6, z+4.6)], 0)
tanah_(zona, lubang=.93, belah=0. if POTONG else None)
a = np.linspace(-pi, 0, 60) if POTONG else np.linspace(-pi, pi, 100); r_ = np.array([.90, 1.0, 1.12, 1.3]); P = np.stack([np.outer(r_, np.cos(a)), np.full((4, len(a)), .004), np.outer(r_, np.sin(a))], -1); lembar(P, 'tanah', tebal=0, zona=np.full(P.shape[0]*P.shape[1], 1.))
# ------------------------------------------------------------------ the shaft: rows of stones, larger further down
y = -.02; i = 0
while y > DASAR+.05:
    h = .19 if y > -1.6 else .235; yc = y-h/2; R_ = float(Rs(yc))+.13; nb = max(9, round(2*pi*R_/(.44 if y > -1.6 else .56))); e = (np.arange(nb+1)+(i % 2)*.5)*2*pi/nb+rng.normal(size=nb+1)*.05; e[-1] = e[0]+2*pi
    for j in range(nb):
        m = (e[j]+e[j+1])/2; s_ = math.sin(m)
        if POTONG and s_ > -.13: continue
        block(A(math.cos(m)*R_, yc, math.sin(m)*R_), A((e[j+1]-e[j])*R_*.985, h*1.02, .28*rng.uniform(.9, 1.1)), -m+pi/2, int(rng.random() < .22), 'batu' if yc > -.75 else 'batu_dalam' if yc > -2.6 else 'batu_gelap', jit=.10, tilt=.02)
    if POTONG: [block(A(q*(R_+.01), yc, -.105), A(.30, h*1.01, .21), 0, int(rng.random() < .3), 'batu' if yc > -.75 else 'batu_dalam' if yc > -2.6 else 'batu_gelap', jit=.04, tilt=.01) for q in (-1, 1)]               # stones cut through
    y -= h; i += 1
ys = np.linspace(.08, DASAR-.1, 16); P = np.stack([np.outer(Rs(ys)+.17, np.cos(a)), np.repeat(ys[:, None], len(a), 1), np.outer(Rs(ys)+.17, np.sin(a))], -1); v = P.reshape(-1, 3); f = grid(16, len(a)); n = normals(v, f); inn = -v*A(1, 0, 1); f = f if np.sum(n*inn) > 0 else [q[::-1] for q in f]; add('dalam', v, f, gelap=1, tebal=0, tutup=False)
# floor: trodden earth, small stones, his mat, water jar, bowl
r_ = np.linspace(.001, 1.55, 14); P = np.stack([np.outer(r_, np.cos(a)), DASAR+.02*np.sin(np.outer(r_*3, np.ones(len(a)))+np.cos(a)*2)*np.minimum(1, r_)[:, None], np.outer(r_, np.sin(a))], -1); lembar(P, 'lantai', tebal=0)
for m in rng.uniform(-pi, 0 if POTONG else pi, 26): q = rng.uniform(.85, 1.32); r = rng.uniform(.03, .085); rock(A(math.cos(m)*q, DASAR+r*.3, math.sin(m)*q), A(1.2, .7, 1)*r, k=0, mat='batu_dalam', tebal=.7)
def tikar(at, w, d, a, mat='tikar', y=.018, n=26):
    X, Z = np.meshgrid(np.linspace(-w/2, w/2, n), np.linspace(-d/2, d/2, n), indexing='ij'); Y_ = y+.006*np.sin(X*9+Z*4); P = np.stack([X, Y_, Z], -1)@putar(a).T+at; e = np.minimum(w/2-np.abs(X), d/2-np.abs(Z)); lembar(P, mat, zona=np.where((e > .05) & (e < .10), 1., -1.).ravel(), tebal=.8)
    for x in np.linspace(-w/2+.03, w/2-.03, 24):
        for s in (-1, 1): q = np.array([(x, y, s*d/2), (x+rng.normal()*.006, y-.008, s*(d/2+.035))])@putar(a).T+at; garis([q[0], q.mean(0), q[1]], .5)
tikar(A(.12, DASAR, -.42), 1.15, .80, .06); kendi(A(-.88, DASAR, -.52), .62); v, f = lathe([(.001, 0), (.05, 0), (.085, .03), (.10, .06), (.092, .06), (.07, .03), (.001, .015)], A(-.62, DASAR+.01, -.30), 24); add('gerabah', v, f, tutup=False)
# light that falls in
S_ = A(-.13, .97, .175) if RAMAI and POTONG else A(-.04, .995, .06); S_ = unit(S_); geser = lambda y: A(S_[0]/S_[1]*y, y, S_[2]/S_[1]*y); b = np.linspace(-pi, 0 if POTONG else pi, 48); P = np.stack([np.stack([geser(y)[0]+r*np.cos(b), 0*b+y, geser(y)[2]+r*np.sin(b)], 1) for y, r in ((.0, .74), (-1.4, .76), (-2.8, .79), (DASAR+.03, .82))]); v = P.reshape(-1, 3); add('cahaya', v, grid(4, 48), tebal=0, tutup=False)
# ------------------------------------------------------------------ the mouth: low ring of stones, wooden bars laid aside, rope
arc = (-pi, 0) if POTONG else (0, 2*pi); tembok_bulat(O, 1.03, 1, .20, .34, .46, arc, k=.6, off=-.02)
if POTONG: papan([(-.17, -.05), (.17, -.05), (.16, .17), (-.15, .19)], .10, A(-1.03, 0, -.02), 0, 'batu'); papan([(-.17, -.05), (.17, -.05), (.15, .19), (-.16, .17)], .10, A(1.03, 0, -.02), 0, 'batu')
g = A(-2.35, 0, -1.55)
for t in np.linspace(-.62, .62, 6): kayu([g+A(t, .03, .72), g+A(t*1.02, .62, -.28)], (.032, .030), 1)
for y_, z_ in ((.17, .49), (.50, -.05)): kayu([g+A(-.74, y_, z_), g+A(.74, y_+.01, z_)], (.036, .034), 1)
for i in range(7): b = np.linspace(0, 2*pi, 26); add('tali', *tube(A(2.62, .025+i*.026, -1.35)+np.stack([np.cos(b)*(.24-.012*(i % 3)), b*.003, np.sin(b)*(.23-.012*(i % 2))], 1), .017, 6), tebal=.7)
tali([A(2.42, .05, -1.30), A(1.85, .03, -1.52), A(1.32, .05, -1.22), A(.98, .12, -.80), A(.80, .24, -.62), A(.65, .16, -.50), A(.61, -.4, -.48), A(.60, -1.05, -.48)], .016, 44)
# ------------------------------------------------------------------ the earth, cut open
if POTONG:
    x_ = np.r_[np.linspace(0, 1, 60)**1.6*9]; tepi = [lambda x: 0*x+.0, lambda x: -.34-.07*np.sin(x*1.3+.4)-.03*np.sin(x*4.1), lambda x: -1.55-.16*np.sin(x*.9+1)-.05*np.sin(x*3.3), lambda x: -3.05-.18*np.sin(x*.7+2.2)-.05*np.sin(x*2.9+1), lambda x: 0*x-7.5]
    for s in (-1, 1):
        for i in range(4):
            U = np.linspace(0, 1, 14); P = []
            for u in U:
                X0 = s*(x_+.9); yt, yb = tepi[i](X0), tepi[i+1](X0); yy = yt+(yb-yt)*u; P.append(np.stack([s*(x_+Rs(np.maximum(yy, DASAR))+.25), yy, 0*yy], 1))
            lembar(np.array(P), 'lapis%d' % (i+1), (0, 0, 1), n=unit(A(0, .4, .92)), tebal=0)
            if i: garis(np.array(P)[0]+A(0, 0, .004), .55)
    X, Yy = np.meshgrid(np.linspace(-1.80, 1.80, 30), np.linspace(DASAR+.022, -7.5, 8), indexing='ij'); lembar(np.stack([X, Yy, 0*X+.001], -1), 'lapis4', (0, 0, 1), n=unit(A(0, .4, .92)), tebal=0); x = np.linspace(-1.66, 1.66, 20); garis(np.stack([x, 0*x+DASAR+.022, 0*x+.008], 1), .9)
    for _ in range(90):
        x, y = rng.choice([-1, 1])*rng.uniform(1.0, 6), rng.uniform(-6.4, -.5); r = rng.uniform(.03, .13)*(1.3 if y < -3 else 1)
        if abs(x) > float(Rs(max(y, DASAR)))+.42 or y < DASAR-.25: rock(A(x, y, 0), A(1.25, .8, .5)*r, k=0, mat='batu_dalam' if rng.random() < .6 else 'batu', tebal=.6)
    for x in np.r_[rng.uniform(-5, -1.3, 9), rng.uniform(1.3, 5, 9)]: L = rng.uniform(.25, .6); garis([A(x+.05*math.sin(t*7+x)*t, -.03-L*t, .006) for t in np.linspace(0, 1, 9)], .7)                  # roots
    # the front half is not drawn, but it still keeps the sun out
    b = np.linspace(0, pi, 40); yy = np.linspace(.18, DASAR, 12); P = np.stack([np.outer(Rs(yy)+.05, np.cos(b)), np.repeat(yy[:, None], 40, 1), np.outer(Rs(yy)+.05, np.sin(b))], -1); lembar(P, 'gaib', (0, 0, -1), tebal=0); r_ = np.array([.9, 2, 5, 9]); P = np.stack([np.outer(r_, np.cos(b)), np.full((4, 40), .01), np.outer(r_, np.sin(b))], -1); lembar(P, 'gaib', tebal=0)
# ------------------------------------------------------------------ surroundings
ring('bukit1', 30, 54, (2.4, 7.0), (2, 3, 5, 9), 5, .7); ring('bukit2', 72, 100, (8, 17), (2, 5, 7, 11), 9, .7); ring('bukit3', 130, 172, (24, 50), (3, 4, 9, 14, 23), 12, .6)
tembok((-6.6, 0, -5.4), (-1.55, 0, -6.6), 2.0, .42, putus=.22); tembok((1.35, 0, -6.9), (6.9, 0, -5.9), 2.1, .42, putus=.30); tembok((-6.6, 0, -5.4), (-8.4, 0, -.4), 1.8, .42, putus=.35); tembok((6.9, 0, -5.9), (8.4, 0, -1.2), 1.7, .42, putus=.45)
U = lengkung(1.75, 1.55, 2.45); papan([(-1.55, -.2), (-1.55, 3.0), (1.55, 3.0), (1.55, -.2), (.875, -.2)]+U[::-1]+[(-.875, -.2)], .62, A(-.10, 0, -6.75), .02, 'bata')
for y_ in (2.62, 2.80): garis([A(x, y_, -6.43) for x in np.linspace(-1.55, 1.35, 12)], .6)
m_ = A(-13, 0, -52); y0 = float(H(-13, -52))-1; v, f = lathe([(4.6, y0), (4.5, y0+3), (3.9, y0+3.3), (3.35, y0+12), (2.75, y0+22), (3.0, y0+22.4), (3.0, y0+23.4), (.01, y0+23.5)], m_, 26); add('bata', v, f, tebal=.7, tutup=False)                                        # brick tower
for y_ in (5, 8, 11.5, 15, 18.5, 21): r = np.interp(y_, [3.3, 12, 22], [3.93, 3.38, 2.78]); b = np.linspace(.2, pi-.2, 20); [garis(m_+np.stack([np.cos(b)*r, 0*b+y0+y_+q, np.sin(b)*r+.02], 1), .5) for q in (0, .5)]
for x, z, w, h, d in ((-20, -46, 7, 4, 6), (-7.5, -50, 6, 3.4, 5), (4, -48, 8, 3.6, 6), (13, -45, 6, 4.4, 5), (20, -50, 9, 3.4, 6)): block(A(x, float(H(x, z))+h/2-1, z), A(w, h+1, d), rng.uniform(-.3, .3), 0, 'bata', jit=.02, tilt=0)
for x, z, h in ((-5.2, -8.6, 7.4), (-3.9, -9.4, 8.6), (-7.4, -9.2, 8.0), (4.6, -9.0, 8.2), (6.0, -9.8, 7.2), (7.6, -8.4, 8.8), (-10.5, -6, 7.4), (11, -7, 8), (-9.6, 4.5, 7), (10, 5, 7.4)): poplar(x, z, h)
for x, z, r in ((-4.6, -4.9, .42), (-3.9, -5.4, .32), (3.0, -6.2, .40), (5.4, -5.2, .46), (6.2, -3.4, .34), (-6.7, -2.6, .40), (-7.6, 1.6, .5), (6.8, 2.6, .5)): semak_(x, z, r)
BATU = [((-3.3, -2.9), (.40, .28, .34)), ((-2.85, -3.15), (.20, .15, .18)), ((3.4, -2.6), (.50, .34, .42)), ((4.0, -2.2), (.22, .16, .2)), ((-5.0, -1.2), (.46, .32, .4)), ((5.2, -.8), (.34, .24, .3)), ((-4.4, 2.4), (.5, .34, .44)), ((3.8, 3.2), (.42, .3, .36))]
for (x, z), q in BATU: rock(A(x, float(H(x, z))+q[1]*.32, z), A(*q), k=2)
for _ in range(110):
    b = rng.uniform(0, 2*pi); q = rng.uniform(1.35, 4.6); x, z = math.cos(b)*q, math.sin(b)*q-.4; r = rng.uniform(.016, .05)
    if np.hypot(x, z) > 1.3 and not (POTONG and z > -.12): rock(A(x, float(H(x, z))+r*.2, z), A(1.2, .7, 1)*r, k=0, tebal=.65)
T = []
while len(T) < 260:
    q = 1.9+13*rng.random()**.9; b = rng.uniform(0, 2*pi); x, z = math.cos(b)*q, math.sin(b)*q-.8
    if float(zona(np.array(x), np.array(z))) > -.05 or (POTONG and z > -.15): continue
    T.append((x, z, rng.uniform(.10, .22)*(1+.03*q), rng.integers(4, 9)))
T += [(x+rng.normal()*.3, z+.35, rng.uniform(.12, .2), 6) for x, z in ((-5.5, -5.6), (-4.4, -5.9), (-3.2, -6.1), (-2.2, -6.3), (2.2, -6.6), (3.3, -6.4), (4.6, -6.2), (5.8, -6.0))]
if POTONG: T += [(x, -.06, rng.uniform(.08, .16), 6) for x in np.r_[rng.uniform(-5, -2.4, 12), rng.uniform(2.4, 5, 12)]]
rumput_(T)
API = [(1.42, .16, .34 if not POTONG else -.30, .34), (-1.5, .16, -.55, .30), (-.36, DASAR+.13, -.16, .56)]
if RAMAI and POTONG:
    # ------------------------------------------------------------------ the dressing
    dinding = lambda m, y, d=.03: A(math.cos(m)*(float(Rs(y))-d), y, math.sin(m)*(float(Rs(y))-d)); hadap = lambda m: math.atan2(-math.cos(m), -math.sin(m))
    for m, yb in ((-2.95, -2.7), (-2.62, -3.35), (-1.98, -3.05), (-1.30, -3.25), (-.62, -3.30), (-.34, -2.5)):                       # vines hanging down the wall
        y_ = np.arange(.10, yb, -.12); p = np.array([dinding(m+.07*math.sin(q*3+m*5), min(q, -.02), .04 if q < 0 else -.10)+A(0, max(q, -.02)+.02, 0)*(q > 0) for q in y_]); add('batang', *tube(spline(p, 40), np.linspace(.013, .005, 40), 6), tebal=.6)
        for j, q in enumerate(p[1:]): daun('semak', q+A(rng.normal()*.03, 0, .02), rng.uniform(.045, .085)*(1-.35*j/len(p)), 13, .085, .045, .8, .10)
    for _ in range(30): m, y = rng.uniform(-pi+.12, -.12), -4.16+.34*rng.random()**2; daun('semak', dinding(m, y, .05), rng.uniform(.06, .13), 46, .075, .034, .75, .08)      # moss and small ferns in the joints
    for _ in range(18): m, y = rng.uniform(-pi+.15, -.15), rng.uniform(-3.9, -1.4); block(dinding(m, y, -.07), A(rng.uniform(.26, .46), rng.uniform(.15, .21), .26), -m+pi/2, 1, 'batu_dalam', jit=.10, tilt=.03)     # stones that stick out
    for m, y, w in ((-.80, -3.20, .34), (-2.30, -3.02, .30)):                             # niches in the wall
        papan([(a*1.28, b*1.16-.03) for a, b in lengkung(w, w*.62, w*1.05)], .05, dinding(m, y, .035), hadap(m), 'batu_dalam', tebal=.8); papan(lengkung(w, w*.62, w*1.05), .03, dinding(m, y, .062), hadap(m), 'dalam', tebal=.6); block(dinding(m, y-.03, .07), A(w*1.5, .06, .20), -m+pi/2, 0, 'batu_dalam', jit=.05, tilt=.01)
    kendi(dinding(-.80, -3.20, .13), .40); v, f = lathe([(.001, 0), (.05, 0), (.075, .03), (.07, .05), (.05, .03), (.001, .015)], dinding(-2.30, -3.02, .13), 20); add('gerabah', v, f, tutup=False)
    g = A(-.80, -3.38, -.62); tali([A(-1.0, .22, -.30), A(-.84, .20, -.52), A(-.80, -.3, -.62), g+A(0, .42, 0)], .011, 40)                       # a basket let down on a rope
    v, f = lathe([(.001, 0), (.11, 0), (.15, .06), (.165, .15), (.16, .17), (.14, .16), (.12, .05), (.001, .03)], g, 26); add('tikar', v, f, tutup=False)
    for a_ in (0, pi/2, pi, 3*pi/2): tali([g+A(math.cos(a_+.4)*.155, .16, math.sin(a_+.4)*.155), g+A(math.cos(a_+.4)*.07, .30, math.sin(a_+.4)*.07), g+A(0, .42, 0)], .006, 10)
    for y_ in (.05, .09, .13): b = np.linspace(.1, pi-.1, 16); r = np.interp(y_, [0, .06, .15], [.11, .15, .165])+.003; garis(np.stack([np.cos(b)*r, 0*b+y_, np.sin(b)*r], 1)+g, .5)
    kendi(A(1.02, DASAR, -.62), .46); kendi(A(.80, DASAR, -.86), .34); [block(A(-1.02, DASAR+.035+i*.055, -.88), A(.36-.02*i, .055, .26), .3+.08*i, 0, m_, jit=.05, tilt=.02) for i, m_ in enumerate(('tikar', 'gerabah', 'tikar'))]          # more jars, folded blankets
    H_asli = H; H = lambda x, z: 0*np.asarray(x, float)+DASAR                                                      # grass on the floor; then stones and plants close to the camera
    rumput_([(math.cos(m)*q, math.sin(m)*q, rng.uniform(.10, .20), 6) for m, q in zip(rng.uniform(-pi, 0, 20), rng.uniform(1.12, 1.34, 20))]+[(x, .12+.1*rng.random(), rng.uniform(.20, .40), 8) for x in (-1.32, -1.15, -.98, .98, 1.12, 1.28)]+[(x, z, h, 9) for x, z, h in ((-.66, -.07, .24), (-.76, -.12, .32), (.74, -.06, .22), (.83, -.12, .30))])
    for x, z, r in ((-1.22, .10, .17), (-.98, .16, .10), (1.20, .08, .20), (.95, .16, .11), (1.02, .30, .07)): rock(A(x, DASAR+r*.35, z), A(1.2, .75, .9)*r, k=1, mat='batu_dalam')
    daun('semak', A(-1.36, DASAR+.16, .20), .22, 90, .13, .055, .8, .12); daun('semak', A(1.38, DASAR+.14, .16), .19, 80, .12, .05, .8, .12); H = H_asli
    q = dinding(-2.30, -3.02, .13); API[:3] = [(1.42, .16, -.30, .46), (-1.5, .16, -.55, .44), (-.36, DASAR+.13, -.16, .54)]; API.append((q[0], q[1]+.09, q[2], .30))                       # at night: a smaller lamp on the floor, a second one in the niche
if RAMAI and not POTONG:
    # ------------------------------------------------------------------ the mouth of the well, dressed: a tree over it, things close to the camera, cloth on a line, torches
    add('batang', *tube(spline([A(-3.1, -.2, -2.7), A(-2.95, .9, -2.6), A(-2.55, 1.8, -2.2), A(-1.9, 2.5, -1.6), A(-1.0, 2.78, -1.0), A(-.2, 2.86, -.6)], 26), np.linspace(.17, .025, 26), 10)); add('batang', *tube(spline([A(-2.75, 1.4, -2.4), A(-3.3, 2.4, -2.6), A(-3.7, 3.1, -2.9)], 14), np.linspace(.10, .03, 14), 8))
    for x, y, z, r in ((-.45, 2.92, -.75, .34), (-.95, 2.95, -1.0, .42), (-1.35, 2.72, -1.2, .46), (-1.95, 2.95, -1.6, .55), (-2.6, 2.8, -2.0, .55), (-3.4, 3.1, -2.7, .7), (-2.7, 3.5, -2.5, .7), (-1.2, 3.2, -1.7, .5)): daun('daun', A(x, y, z), r, int(230*r/.45), .17, .075, .62, .22)
    for _ in range(30): m = rng.uniform(0, 2*pi); q = rng.uniform(1.42, 2.15); rock(A(math.cos(m)*q, .006, math.sin(m)*q), A(rng.uniform(.14, .26), .022, rng.uniform(.11, .20)), k=0, mat='batu', tebal=.6)                      # flat stones trodden into the ground
    T = [(x, z, rng.uniform(.13, .30), int(rng.integers(6, 11))) for x, z in zip(rng.uniform(-2.4, 2.4, 110), rng.uniform(1.75, 3.6, 110)) if abs(x) > .62 or z > 2.35]+[(x, z, rng.uniform(.16, .34), 9) for x, z in zip(rng.uniform(-5.5, 5.5, 60), rng.uniform(-5.6, -3.4, 60)) if abs(x) > 1.0]; rumput_(T)
    for i in range(64):                                                                     # flowers on thin stems
        dekat_ = i < 44; x, z = (rng.choice([-1, 1])*rng.uniform(.62, 1.75), rng.uniform(1.8, 2.9)) if dekat_ else (rng.choice([-1, 1])*rng.uniform(1.2, 4.6), rng.uniform(-5.3, -3.2)); h = rng.uniform(.16, .36); y0 = float(H(x, z)); p = A(x+rng.normal()*.04, y0+h, z+rng.normal()*.04); add('rumput', *tube(spline([A(x, y0-.02, z), A(x, y0+h*.5, z), p], 6), .004, 5), tebal=.4)
        m_ = 'bunga1' if rng.random() < .55 else 'bunga2'
        for k in range(5): a_ = k*2*pi/5+i; c = p+A(math.cos(a_)*.020, .004, math.sin(a_)*.020); v, f = ball(c, A(.017, .007, .017), 1, 0); add(m_, v, f, n=np.tile(A(0, 1, 0), (len(v), 1)), tebal=.4)
        v, f = ball(p+A(0, .010, 0), A(.010, .008, .010), 1, 0); add('bunga3', v, f, tebal=.3)
    for x, z, r in ((-1.75, 2.35, .24), (1.85, 2.2, .26), (2.3, -3.6, .42), (1.7, -5.6, .5), (-2.0, -5.5, .46), (-4.2, -3.9, .5), (3.6, -4.4, .5)): semak_(x, z, r)
    tikar(A(-1.02, .004, 1.78), .80, .56, .28); kendi(A(-1.22, .02, 1.72), .52); v, f = lathe([(.001, 0), (.05, 0), (.085, .03), (.10, .06), (.092, .06), (.07, .03), (.001, .015)], A(-.90, .025, 1.86), 24); add('gerabah', v, f, tutup=False); [block(A(-.86, .05+i*.05, 1.62), A(.26-.02*i, .05, .19), .4+.1*i, 0, w_, jit=.05, tilt=.02) for i, w_ in enumerate(('kain1', 'kain2'))]        # mat with jar, bowl, folded cloth
    v, f = lathe([(.001, 0), (.13, 0), (.18, .07), (.20, .18), (.195, .20), (.17, .19), (.15, .06), (.001, .04)], A(1.32, .01, 1.72), 28); add('tikar', v, f, tutup=False); [add('roti', *ball(A(1.32+a_, .17, 1.72+b_), A(.075, .035, .06), 2, .05), tebal=.6) for a_, b_ in ((-.06, .02), (.06, .05), (.01, -.06))]                  # basket of bread
    for x in (.95, 3.35): kayu([A(x, -.1, -3.25), A(x+.03, 1.95, -3.25)], (.045, .035), 3)                                                      # cloth drying on a line
    t = np.linspace(0, 1, 20); add('tali', *tube(np.stack([.97+2.4*t, 1.88-.16*np.sin(t*pi), 0*t-3.25], 1), .008, 5), tebal=.5)
    for i, (x, w, h) in enumerate(((1.08, .62, .92), (1.78, .56, .74), (2.44, .74, 1.0))):
        U, V_ = np.meshgrid(np.linspace(0, 1, 16), np.linspace(0, 1, 12), indexing='ij'); X = x+U*w; Y_ = 1.88-.16*np.sin((X-.97)/2.4*pi)-V_*h; lembar(np.stack([X, Y_, -3.24+.035*np.sin(U*14+i)*(.3+V_)], -1), 'kain%d' % (i+1), (0, 0, 1), tebal=.8, zona=np.where((V_ > .80) & (V_ < .90), 1., -1.).ravel())
    v, f = tube(np.array([A(-2.05, 1.05, -5.95), A(-2.02, 1.62, -5.86)]), .035, 8); add('kayu', v, f); v, f = tube(np.array([A(1.75, 1.05, -6.30), A(1.72, 1.62, -6.22)]), .035, 8); add('kayu', v, f)
    API = [(1.42, .16, .34, .30), (-1.5, .16, -.55, .27), (-.60, .16, 1.62, .27), (-2.02, 1.66, -5.86, .46), (1.72, 1.66, -6.22, .46)]
    for x, y, z, _ in API[:3]: v, f = lathe([(.001, 0), (.055, 0), (.03, .03), (.028, .07), (.07, .10), (.085, .13), (.07, .125), (.001, .11)], A(x, float(H(x, z)), z), 22); add('gerabah', v, f, tutup=False)
simpan_set(('sumur_ramai' if POTONG else 'sumur_mulut') if RAMAI else 'sumur_potong' if POTONG else 'sumur', API)
