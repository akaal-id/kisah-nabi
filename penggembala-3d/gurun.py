"""The stone desert with the old well: a set in the same drawn style. Tools, units and point data come from padang.py (read the top of that file first).
   blender -b --factory-startup --python-exit-code 1 --python gurun.py   ->  gurun.blend, www/gurun.glb, www/gurun.json
The height of the ground H() is the one of the pasture, so www/kendali.js works here too. The well is really deep: a man can climb down (foot stones on the back wall, water at -3 m)."""
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'padang.py'), encoding='utf8').read(); BARIS = SRC.split('\n')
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
exec(bagian('', 'ground')); fungsi('noise', 'H', 'ring', 'ball', 'daun', 'tembok_bulat', 'kayu', 'tali', 'kendi', 'tanah'); rng = np.random.default_rng(23)
SUMUR, POHON, API_ = A(2.15, 0, -1.35), A(-3.5, 0, -3.0), A(-2.05, 0, -.55); S = SUMUR

# ------------------------------------------------------------------ ground: sand, a trodden track, a hole for the well
def jalan(z): return np.where(z < 0, 1.1*np.sin(np.clip(-z, 0, 60)*.15)*step(2, 14, -z)*(1+np.clip(-z, 0, 60)*.03), -.6*np.sin(z*.2)*step(3, 14, z))
def zona(x, z): a = .72+.18*np.sin(z*.8)-np.abs(x-jalan(z)); b = 1.65-np.hypot((x-S[0])*.9, z-S[2]); c = 1.15-np.hypot(x-API_[0], (z-API_[2])*1.2); e = .8-np.abs(z+1.05+.1*np.sin(x*2))-9*(x < 0)-9*(x > 2.2); return np.max([a, b, c, e], 0)
s = np.linspace(-1, 1, 231); s = 46*np.sign(s)*np.abs(s)**1.75; X, Z = np.meshgrid(s, s, indexing='ij'); v = np.stack([X, H(X, Z), Z], -1).reshape(-1, 3); f = grid(231, 231); f = f if normals(v, f)[:, 1].mean() > 0 else [q[::-1] for q in f]; n = normals(v, f)
jauh_ = np.hypot(v[:, 0]-S[0], v[:, 2]-S[2]); f = [q for q in f if min(jauh_[i] for i in q) > .86]; add('tanah', v, f, n=n, tebal=0, zona=zona(v[:, 0], v[:, 2]), tutup=False)
a = np.arange(72)*2*pi/72; v = np.vstack([np.stack([S[0]+np.cos(a)*r, 0*a+.005, S[2]+np.sin(a)*r], 1) for r in (.72, .9, 1.1, 1.3, 1.5)]); f = grid(5, 72, True); f = f if normals(v, f)[:, 1].mean() > 0 else [q[::-1] for q in f]; add('tanah', v, f, n=A(0, 1, 0), tebal=0, zona=zona(v[:, 0], v[:, 2]), tutup=False)
def genangan(mat, c, r, y, p):
    a = np.arange(60)*2*pi/60; q = r*(1+.16*np.sin(a*2+p)+.10*np.sin(a*3-p*2)+.06*np.sin(a*5+1)); v = np.vstack([[c+A(0, y, 0)], np.stack([c[0]+np.cos(a)*q*1.25, 0*a+y, c[2]+np.sin(a)*q*.85], 1)]); f = [(0, 1+(j+1) % 60, 1+j) for j in range(60)]; add(mat, v, f if normals(v, f)[:, 1].mean() > 0 else [z[::-1] for z in f], n=A(0, 1, 0), tebal=0, tutup=False); garis(np.vstack([v[1:32]])+A(0, .004, 0), .55)
BASAH = S+A(-1.02, 0, 1.02); genangan('lumpur', BASAH, .42, .010, .8); genangan('air', BASAH+A(.06, 0, .02), .17, .016, 2.1)                                      # wet earth beside the well

# ------------------------------------------------------------------ dunes, table mountains, clouds
ring('bukit1', 30, 56, (1.8, 6.6), (2, 3, 5, 7), 5, .6)
def meja(mat, r0, r1, top, seed, tebal, tangga=(.30, .62), m=560):
    """flat-topped mountains: the height only knows a few levels"""
    a = np.arange(m)*2*pi/m; q = np.random.default_rng(seed); w = sum(q.uniform(.5, 1)*np.sin(a*k+q.uniform(0, 6))/(1+j*.35) for j, k in enumerate((3, 5, 8, 13, 19))); w = (w-w.min())/np.ptp(w); g = .10*w+sum(step(t-.018, t+.018, w)*k for t, k in zip(tangga+(.80,), (.34, .32, .24))); V = []
    for x in (0, .22, .5, .62, .82, .9, 1): r = r0+(r1-r0)*x; h = {0: 0, .22: .22, .5: .42, .62: .60, .82: .80, .9: .985, 1: 1}[x]; rib = 1+.012*np.sin(a*90+x*2)+.010*np.sin(a*147+1); y = (top[0]+(top[1]-top[0])*g)*h-1.5; V.append(np.stack([np.cos(a)*r*rib, y, np.sin(a)*r*rib], 1))
    V.append(np.stack([np.cos(a)*(r1+14), V[-1][:, 1], np.sin(a)*(r1+14)], 1)); v = np.vstack(V); f = grid(len(V), m, True); n = normals(v, f); f, n = (f, n) if n[:, 1].mean() > 0 else ([z[::-1] for z in f], -n); add(mat, v, f, n=n, tebal=tebal, tutup=False)
meja('bukit2', 76, 88, (2.5, 21), 4, .7); meja('bukit3', 138, 156, (9, 47), 15, .6, (.42, .66))
for a, el, k in ((-2.35, .23, 1.0), (-1.15, .30, .8), (-.35, .25, .9), (1.2, .24, 1.1), (2.6, .22, .9)):
    c = A(math.cos(a), math.tan(el), math.sin(a))*230; side = A(-math.sin(a), 0, math.cos(a))
    for x in np.linspace(-1, 1, 11): h = (1-abs(x)**1.7)*.55+.18; o_ = c+side*(x*36*k+rng.normal()*2)+A(0, h*5*k*rng.uniform(.7, 1.2), 0); v, f = ball(o_, A(1.25, .62, 1)*(3.5+7*h*rng.uniform(.7, 1.1))*k, 4, .03); n = unit(.3*unit(v-o_)+unit((v-c)*A(.25, 1, .25))); v[:, 1] = np.maximum(v[:, 1], c[1]-1+.12*(v[:, 1]-c[1])); add('awan', v, f, n=n, tebal=0)

# ------------------------------------------------------------------ sandstone cliffs: towers of layers, hard ones stick out, soft ones are worn away
def menara(x, z, r, h, putar=0., lapis=7):
    """one tower: flat sides that meet in upright edges, cut across by ledges; darker bands follow the layers"""
    y0 = float(H(x, z))-.5; nc = 15; sd = np.linspace(0, 2*pi, nc+1)[:-1]+rng.uniform(-.14, .14, nc)+putar; jr = rng.uniform(.80, 1.07, nc); jr[rng.choice(nc, 3, False)] *= .84; w = rng.uniform(.6, 1.6, lapis); w = np.cumsum(np.r_[0, w/w.sum()])*(h+.5); lv = []
    for i in range(lapis):
        k = 1-.30*(i/lapis)**1.5-.05*(i % 2); a, b = w[i], w[i+1]; keras = i % 2 == 0; lv += [(a, k*1.02 if keras else k*.985, i), (a+(b-a)*(.86 if keras else .97), k*.985 if keras else k*.95, i), (b, k*.93 if keras else k*.95, i)]
    lv += [(w[-1]+.10, lv[-1][1]*.80, lapis), (w[-1]+.16, .02, lapis)]; g = {i: rng.uniform(.95, 1.04, nc) for i in range(lapis+1)}; miring = rng.normal(size=2)*.02
    P = np.array([[[x+math.cos(b)*r*k*q*e+miring[0]*y, y0+y+(.10*math.sin(b*2+i) if 0 < y < h else 0), z+math.sin(b)*r*k*q*e*.86+miring[1]*y] for b, q, e in zip(sd, jr, g[i])] for y, k, i in lv]); f = outward(P.reshape(-1, 3)-[x, y0+h/2, z], grid(len(lv), nc, True)); halus = normals(P.reshape(-1, 3), f); v0 = P.reshape(-1, 3)
    V = np.array([v0[i] for q in f for i in q]); Rr = np.array([halus[i] for q in f for i in q]); fn = np.array([unit(np.cross(v0[q[2]]-v0[q[0]], v0[q[3]]-v0[q[1]])) for q in f]); fn = fn*np.sign(np.sum(fn*np.array([halus[list(q)].mean(0) for q in f]), 1))[:, None]; pita = np.array([1. if lv[i//nc][2] % 2 == 1 and lv[i//nc][2] < lapis else -1. for q in f for i in [min(q)]*4])
    F4 = [tuple(range(i*4, i*4+4)) for i in range(len(f))]; add('tebing', V, F4, n=np.repeat(fn, 4, 0), arah=Rr, zona=pita, warna=np.repeat(rng.choice([-.6, 0, 0, .6], len(f)), 4), tebal=1.1, tutup=False); luar = lambda p: p+unit(p-A(x, p[1], z))*.015
    for i in range(1, len(lv)-2):                                                          # pen lines on the ledges, broken here and there
        if lv[i][0] == lv[i-1][0]: continue
        for c in range(nc):
            if rng.random() < .62: a, b = P[i, c], P[i, (c+1) % nc]; t0, t1 = sorted(rng.uniform(0, 1, 2)); garis([luar(a+(b-a)*(t0+(t1-t0)*t)+A(0, .02*math.sin(t*9), 0)) for t in np.linspace(0, 1, 6)] if t1-t0 > .25 else [luar(a+(b-a)*t) for t in np.linspace(.05, .95, 6)], .7)
    for i in range(0, len(lv)-3, 3):                                                       # upright cracks from a ledge down
        for c in range(nc):
            if rng.random() < .5: t = rng.uniform(.15, .85); a, b = P[i+1, c]+(P[i+1, (c+1) % nc]-P[i+1, c])*t, P[i, c]+(P[i, (c+1) % nc]-P[i, c])*t; L = rng.uniform(.35, .95); s_ = rng.normal()*.12; garis([luar(a+(b-a)*L*q+A(1, 0, 0)*s_*math.sin(q*5)*.5) for q in np.linspace(0, 1, 9)], rng.uniform(.5, .9))
TEBING = [(-10.5, -10.5, 3.6, 7.4), (-7.4, -13.2, 2.9, 5.2), (-13.6, -6.0, 3.2, 5.6), (-5.0, -15.4, 1.9, 2.8), (9.8, -12.4, 3.4, 9.2), (12.8, -8.4, 3.0, 6.4), (7.2, -14.8, 2.3, 5.4), (14.4, -3.4, 2.4, 3.6), (5.4, -16.6, 1.5, 2.3), (-15, 3, 2.6, 3.8), (15, 6, 2.4, 3.2), (-9, 14, 2.6, 3.4), (8, 15, 2.6, 4.2)]
for i, (x, z, r, h) in enumerate(TEBING): menara(x, z, r, h, i*1.7, 9 if h > 5 else 5)

# ------------------------------------------------------------------ the old well: a broken rim, a shaft of dry stones, foot stones, water far down
tembok_bulat(S, .80, 2, .20, .30, .42, k=.5, off=-.03); tembok_bulat(S, .80, 1, .17, .32, .42, (-3.5, .35), k=.7, off=.36)
for i in range(17):
    nb = 10; e = (np.arange(nb+1)+(i % 2)*.5)*2*pi/nb+rng.normal(size=nb+1)*.04; e[-1] = e[0]+2*pi
    for j in range(nb): m = (e[j]+e[j+1])/2; block(S+A(math.cos(m)*.76, -.16-i*.19, math.sin(m)*.76), A((e[j+1]-e[j])*.72, .197, .28*rng.uniform(.92, 1.08)), -m+pi/2, int(rng.random() < .25), 'batu' if i < 5 else 'batu_dalam' if i < 11 else 'batu_gelap', tilt=.02)
for i in range(8): m = -pi/2+(-1)**i*.34; block(S+A(math.cos(m)*.60, -.30-i*.36, math.sin(m)*.60), A(.27, .115, .30), -m+pi/2, 1, 'batu' if i < 3 else 'batu_dalam' if i < 6 else 'batu_gelap', jit=.08, tilt=.03)                                 # foot stones
add('dalam', *lathe([(.001, -3.5), (.86, -3.5), (.86, .10)], S, 40), gelap=1, tebal=0, tutup=False); add('air', *lathe([(.001, -3.0), (.70, -3.0)], S), tebal=0, tutup=False, n=A(0, 1, 0))
for x, z, k, t in ((-.62, 1.02, .30, .5), (.35, 1.22, .34, 1.1), (1.18, .42, .28, 2.0), (1.35, .02, .22, .3), (-1.12, -.35, .30, 1.6), (.72, 1.42, .18, 2.6)): block(S+A(x, k*.27, z), A(1.35, .66, .9)*k, t, 1, jit=.16, tilt=.14)
kayu([S+A(1.02, -.1, -.55), S+A(1.05, .7, -.56), S+A(1.12, 1.28, -.60)], (.062, .055, .045), 4)                                             # what is left of the frame
kayu([S+A(1.55, .05, -.9), S+A(.9, .07, -1.35), S+A(.25, .05, -1.62)], (.045, .05, .038), 3)
for i in range(4): a = np.linspace(0, 2*pi, 18); add('tali', *tube(S+A(1.075, .92+i*.030, -.575)+np.stack([np.cos(a)*.062, a*.003, np.sin(a)*.062], 1), .014, 6), tebal=.65)
tali([S+A(1.12, .93, -.53), S+A(1.18, .66, -.44), S+A(1.12, .40, -.42)], .012)

# ------------------------------------------------------------------ umbrella thorn tree
gro = lambda a, t: 1+.12*np.cos(a*3+t*6)+.09*np.cos(a*7-t*9+1)
W_ = [[(0, -.15, 0, .34), (.04, .25, .02, .225), (.14, .75, .04, .18), (.10, 1.25, .0, .165)], [(.10, 1.1, 0, .14), (-.30, 1.65, .10, .105), (-.95, 2.20, .20, .07), (-1.65, 2.62, .28, .03)], [(.10, 1.1, 0, .14), (.50, 1.70, -.05, .11), (1.10, 2.25, -.12, .07), (1.85, 2.66, -.1, .03)], [(.10, 1.15, 0, .12), (.12, 1.8, -.35, .09), (.0, 2.4, -.85, .055), (-.15, 2.8, -1.2, .025)],
      [(.45, 1.62, -.03, .08), (.72, 2.1, .42, .06), (.95, 2.6, .95, .028)], [(-.28, 1.62, .09, .08), (-.38, 2.15, .55, .055), (-.42, 2.68, 1.0, .028)], [(-.8, 2.08, .17, .05), (-1.0, 2.45, -.25, .035), (-1.25, 2.75, -.6, .02)], [(.95, 2.1, -.1, .05), (1.15, 2.45, -.5, .035), (1.3, 2.75, -.85, .02)]]
batang = [tube(spline(np.array(p)+np.r_[POHON, 0], 26)[:, :3], spline(np.array(p), 26)[:, 3], 18, gro) for p in W_]
for a in np.linspace(0, 2*pi, 6)[:-1]+.5: d = A(math.cos(a), 0, math.sin(a)); batang.append(tube(spline([POHON+d*.10+A(0, .26, 0), POHON+d*.30+A(0, .07, 0), POHON+d*rng.uniform(.5, .75)+A(0, -.05, 0)], 12), np.linspace(.11, .035, 12), 10))
tv, tf = remesh(batang, .020, 3); add('batang', tv, tf); B = BVHTree.FromPolygons(tv.tolist(), tf); c0 = spline(np.array(W_[0])[:, :3]+POHON, 30)
for _ in range(26):
    a, y0, L, tw = rng.uniform(0, 2*pi), rng.uniform(.1, .95), rng.uniform(.12, .40), rng.uniform(-.5, .9); path = []
    for t in np.linspace(0, 1, 10): y = y0+L*t; c = c0[np.argmin(abs(c0[:, 1]-y))]; b = a+tw*t*.6+.05*math.sin(t*9); d = A(math.cos(b), 0, math.sin(b)); h = B.ray_cast(Vector(A(c[0], y, c[2])+d*1.2), Vector(-d)); path.append(np.array(h[0])+d*.003 if h[0] else c)
    garis(path, rng.uniform(.45, .8))
for x, y, z, r in ((-1.75, 2.74, .28, .66), (-1.15, 2.95, -.55, .74), (-.95, 2.98, .55, .74), (-.25, 3.10, -.05, .86), (-.35, 2.88, 1.05, .60), (-.15, 3.0, -1.1, .72), (.55, 3.12, -.45, .84), (.55, 3.02, .55, .78), (1.0, 2.80, 1.0, .56), (1.25, 2.98, -.75, .72), (1.40, 2.96, .15, .76), (2.0, 2.76, -.15, .60), (-2.2, 2.62, .0, .42), (2.42, 2.66, .15, .36)): daun('daun', POHON+A(x, y, z), r, int(620*r*r/.42), .125, .042, .36, .20)

# ------------------------------------------------------------------ where he slept: fire place, bundle, rolled blanket, jar
o = tanah(API_)
for a in np.linspace(0, 2*pi, 10)[:-1]: rock(o+A(math.cos(a)*.31, .04, math.sin(a)*.31), A(.10, .08, .09)*rng.uniform(.85, 1.25), k=0)
for a in (.3, 1.4, 2.5): d = A(math.cos(a)*.24, 0, math.sin(a)*.24); kayu([o-d+A(0, .04, 0), o+d+A(0, .11, 0)], (.030, .024), 0, 'arang')
v, f = ball(A(-3.0, .19, -1.55), A(.30, .235, .26), 3, .10); add('karung', v, f); v, f = ball(A(-2.98, .43, -1.55), A(.075, .085, .07), 2, .1); add('karung', v, f)
for i in range(3): a = np.linspace(0, 2*pi, 18); add('tali', *tube(A(-2.98, .375+i*.018, -1.55)+np.stack([np.cos(a)*.082, a*.002, np.sin(a)*.076], 1), .011, 6), tebal=.6)
p = np.linspace(A(-2.62, .125, -1.42), A(-1.86, .125, -1.62), 22); t = np.linspace(-1, 1, 22); v, f = tube(p, .125*(1-.05*np.cos(t*9)), 22); add('tikar', v, f, zona=np.r_[np.repeat(.10-np.abs(np.abs(t)-.62), 22), -.3, -.3], tutup=True)
for q in (p[0], p[-1]): d = unit(q-p[10]); u_ = unit(np.cross(d, A(0, 1, 0))); a = np.linspace(0, 4.6*pi, 46); garis(q+d*.034+np.outer(np.cos(a)*a/a[-1]*.10, u_)+np.outer(np.sin(a)*a/a[-1]*.10, A(0, 1, 0)), .6)
for t in (.24, .76): c = p[0]+(p[-1]-p[0])*t; d = unit(p[-1]-p[0]); u_ = np.cross(d, A(0, 1, 0)); a = np.linspace(0, 2*pi, 20); add('tali', *tube(c+np.outer(np.cos(a)*.128, u_)+np.outer(np.sin(a)*.128, A(0, 1, 0)), .011, 6), tebal=.6)
kendi(A(-1.42, 0, -1.62), .78, 1)

# ------------------------------------------------------------------ stones, thorn bushes, dry grass, ripples in the sand
BATU = [((-1.6, 2.3), (.36, .24, .30)), ((-2.05, 2.05), (.17, .12, .15)), ((4.3, .7), (.48, .36, .42)), ((4.85, .35), (.22, .17, .2)), ((-5.4, -.6), (.62, .5, .5)), ((-5.95, .05), (.26, .2, .24)), ((1.5, -5.2), (.5, .36, .42)), ((-1.7, -6.4), (.62, .46, .5)), ((-2.35, -5.9), (.24, .18, .2)), ((6.2, -3.4), (.8, .7, .66)), ((5.3, -2.9), (.3, .22, .26)), ((-7.6, -5.6), (.8, .6, .7)), ((3.0, 4.6), (.34, .24, .28)), ((-4.2, 4.4), (.5, .34, .42)), ((6.4, 4.6), (.6, .46, .5)), ((-8, 4.6), (.7, .5, .56)), ((2.6, -10.5), (.9, .7, .8)), ((-2.4, -11.6), (.8, .56, .7)), ((4, 10.5), (.8, .56, .7)), ((-4, 11), (.8, .56, .7))]
for (x, z), q in BATU: rock(A(x, H(x, z)+q[1]*.32, z), A(*q), k=3)
for _ in range(150):
    if rng.random() < .55: z = rng.uniform(-13, 7); x = float(jalan(np.array(z)))+rng.choice([-1, 1])*rng.uniform(.45, 1.5)
    else: (cx, cz), q = BATU[rng.integers(len(BATU))]; b = rng.uniform(0, 2*pi); x, z = cx+math.cos(b)*q[0]*rng.uniform(1.1, 2.2), cz+math.sin(b)*q[2]*rng.uniform(1.1, 2.2)
    r = rng.uniform(.018, .06)
    if np.hypot(x-S[0], z-S[2]) > 1.1 and (abs(x) > .45 or abs(z) > 3): rock(A(x, H(x, z)+r*.2, z), A(1.2, .7, 1)*r, k=0, tebal=.65)
def duri(x, z, r):
    """a dry thorn bush: thin branches, few leaves"""
    g = A(x, H(x, z)-.02, z)
    for b in rng.uniform(0, 2*pi, 13):
        d = A(math.cos(b), 0, math.sin(b)); up = rng.uniform(.35, 1.0); q = spline([g+d*.03*r, g+d*r*.42+A(0, r*up*.62, 0), g+d*r*rng.uniform(.75, 1.05)+A(0, r*up, 0)], 10); add('ranting', *tube(q, np.linspace(.016, .005, 10)*max(1, r/.45), 6), tebal=.7)
        for i in (4, 6, 8): e = unit(d+rng.normal(size=3)*.8+A(0, .5, 0)); add('ranting', *tube(np.linspace(q[i], q[i]+e*r*rng.uniform(.18, .34), 5), np.linspace(.008, .003, 5)*max(1, r/.45), 5), tebal=.6)
    daun('semak', g+A(0, r*.55, 0), r*.62, int(60*max(1, r/.4)), .085*max(1, r/.45), .034*max(1, r/.45), .62, .10)
DURI = [((-4.7, -4.4), .42), ((3.85, -2.7), .44), ((4.4, -3.2), .3), ((-1.2, -4.6), .36), ((-6.2, 1.9), .46), ((5.6, 1.9), .42), ((2.3, -7.6), .55), ((-5.6, -8.4), .6), ((7.6, -7.2), .6), ((-3.4, 7.4), .55), ((7.4, 8), .6), ((3.6, 2.9), .3)]
for (x, z), r in DURI: duri(x, z, r)
V, F, N, R, Wn, k = [], [], [], [], [], 0; fungsi('rumpun')
for (x, z), q in BATU:
    for a in rng.uniform(0, 2*pi, 5): rumpun(x+math.cos(a)*q[0]*1.05, z+math.sin(a)*q[2]*1.05, rng.uniform(.13, .25)*(1+q[0]*.4), 6)
for (x, z), r in DURI:
    for a in rng.uniform(0, 2*pi, 4): rumpun(x+math.cos(a)*r*.8, z+math.sin(a)*r*.8, rng.uniform(.12, .2), 6)
for a in rng.uniform(0, 2*pi, 10): rumpun(POHON[0]+math.cos(a)*.55, POHON[2]+math.sin(a)*.5, rng.uniform(.13, .24), 7)
n_ = 0
while n_ < 150:
    r = 2+15*rng.random()**.8; a = rng.uniform(0, 2*pi); x, z = math.cos(a)*r, math.sin(a)*r-1.5
    if float(zona(np.array(x), np.array(z))) > -.15 or np.hypot(x-S[0], z-S[2]) < 1.3 or any(np.hypot(x-p[0], z-p[1]) < p[2] for p in TEBING): continue
    rumpun(x, z, rng.uniform(.12, .24)*(1+.03*r), rng.integers(4, 9)); n_ += 1
add('rumput', V, F, n=np.array(N), arah=np.array(R), tebal=.75, mundur=.10, warna=np.array(Wn), tutup=False)
for _ in range(170):                                                                 # the wind has drawn ripples in groups of two to four lines
    r = 1.6+15*rng.random()**.75; a = rng.uniform(0, 2*pi); x, z = math.cos(a)*r, math.sin(a)*r-1.5; L = rng.uniform(.35, 1.1)*(1+.03*r); p = rng.uniform(0, 6)
    if float(zona(np.array(x), np.array(z))) > -.2 or np.hypot(x-S[0], z-S[2]) < 1.5 or np.hypot(x-BASAH[0], z-BASAH[2]) < .9: continue
    for i in range(rng.integers(1, 4)): l, g = L*rng.uniform(.5, 1), rng.normal()*.12; garis([A(x+g+l*(t-.5), H(x+g+l*(t-.5), z+i*.13+.045*math.sin(t*6+p))+.007, z+i*.13+.045*math.sin(t*6+p)) for t in np.linspace(0, 1, 12)], .9, 'garis_pasir')

# ------------------------------------------------------------------ save, and tell the page what is solid
exec(bagian('into Blender', 'where he can not walk', ("'padang.blend'", "'gurun.blend'"), ("'padang.glb'", "'gurun.glb'")))
import json
def bulat(x, z, r, h): return [round(float(q), 3) for q in (x, z, r, h)]
besar = [bulat(x, z, r*1.02, h) for x, z, r, h in TEBING]
halang = {'bulat': [bulat(S[0], S[2], 1.0, .55), bulat(POHON[0], POHON[2], .34, 9), bulat(API_[0], API_[2], .42, .18), bulat(-3.0, -1.55, .28, .45), bulat(-2.24, -1.52, .34, .25), bulat(-1.42, -1.62, .16, .42)]+besar+[bulat(x, z, (q[0]+q[2])*.47, q[1]*1.25) for (x, z), q in BATU]+[bulat(x, z, r*.6, r*.9) for (x, z), r in DURI], 'kotak': [],
          'kamera': {'tabung': [bulat(S[0], S[2], .95, .55), bulat(POHON[0], POHON[2], .34, 2.3)]+besar+[bulat(x, z, (q[0]+q[2])*.5, q[1]*1.25) for (x, z), q in BATU], 'bola': [[float(POHON[0]), 2.95, float(POHON[2]), 2.6, .5]]}, 'api': [[*map(float, tanah(API_)+A(0, .10, 0)), 1.2]]}
json.dump(halang, open(os.path.join(HERE, 'www', 'gurun.json'), 'w'), separators=(',', ':')); print('obstacles', len(halang['bulat']))
