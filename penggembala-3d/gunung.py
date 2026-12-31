"""The mountain top of the kingdom story: a narrow ledge high above the clouds, a crag behind it, a bent dead tree, peaks all round.
   blender -b --factory-startup --python-exit-code 1 --python gunung.py   ->  www/gunung.glb
The hadith only says "a mountain" and its top: this mountain is our invention. The youth stands at 0, 0, 0; the edge lies 1.1 m in front of him (+z). The top is flat (y = 0) within about 4 m."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alat_set.py'), encoding='utf8').read()); rng = np.random.default_rng(21)
# ---- the outline of the top: th = 0 in front (+z), 90 = right
def Rt(th): c = np.cos(th); return np.interp(-c, [-1, -.75, -.3, .2, 1], [1.12, 1.55, 3.1, 5.0, 9.5])*(1+.07*np.sin(th*5+.7)+.045*np.sin(th*11+2)+.03*np.sin(th*17))
def Yt(x, z): r = np.hypot(x, z+1.5); return .03*np.sin(x*2.1)*np.cos(z*1.7)*step(.6, 2, r)+step(5, 9, r)*(.5+.5*np.sin(x*.8+1)*np.cos(z*.7))
m = 420; th = np.arange(m)*2*pi/m; q = np.linspace(.002, 1, 34)**.8; X, Z = np.outer(q, Rt(th)*np.sin(th)), np.outer(q, Rt(th)*np.cos(th)); v = np.stack([X, Yt(X, Z), Z], -1).reshape(-1, 3); f = grid(34, m, True); n = normals(v, f); f, n = (f, n) if n[:, 1].mean() > 0 else ([k[::-1] for k in f], -n)
zn = .55*noise(v[:, 0], v[:, 2], 1.5)+.35*np.sin(v[:, 0]*3.1+v[:, 2]*1.3)-.15; add('tanah_batu', v, f, n=n, tebal=0, zona=zn, tutup=False)
# ---- the cliff: hard steps and ledges, buttresses that grow downward, bands of a second colour
tepi_ = np.array([(0, 0), (.07, .05), (.55, .06), (.70, .22), (1.7, .24), (1.95, .52), (3.6, .60), (3.9, 1.1), (6.4, 1.2), (6.9, 1.9), (10.5, 2.2), (11.5, 3.6), (17, 4.4), (19, 7.0), (28, 9.0), (46, 17)]); d_ = np.unique(np.r_[tepi_[:, 0], np.linspace(0, 1, 40)**1.9*46]); P = []
for d in d_:
    keluar = np.interp(d, tepi_[:, 0], tepi_[:, 1]); k = step(0, 5, d); tajam = lambda f_, p: np.abs(((th*f_/(2*pi)+p) % 1)*2-1)
    r = Rt(th+.05*np.sin(d*.6))+keluar*(1+.35*np.sin(th*3+1))+k*(.9*tajam(9, .1)+.5*tajam(23, .3)+.25*tajam(51, .7))*(1+d*.06)+.10*np.sin(th*31+d*5)*step(0, .4, d); P.append(np.stack([r*np.sin(th), -d+.12*np.sin(th*13)*step(.05, .8, d), r*np.cos(th)], 1))
v = np.vstack(P); f = grid(len(P), m, True); n = normals(v, f); luar = np.sum(n*(v*A(1, 0, 1))) > 0; f, n = (f, n) if luar else ([k[::-1] for k in f], -n); zn = np.sin(v[:, 1]*2.3+.9*np.sin(np.arctan2(v[:, 0], v[:, 2])*4)+.5*np.sin(np.arctan2(v[:, 0], v[:, 2])*11))-.62; add('tebing', v, f, n=n, zona=zn, tebal=.9, tutup=False)
for _ in range(90):                                                                  # cracks down the face
    a = rng.uniform(-1.6, 1.6); d0 = rng.uniform(.1, 7); i = int(np.searchsorted(d_, d0)); j = min(len(P)-1, i+rng.integers(3, 9)); k = int((a % (2*pi))/(2*pi)*m) % m; w = np.cumsum(rng.integers(-2, 3, j-i)); garis([P[i+t][(k+w[t]) % m]*A(1.004, 1, 1.004)+A(0, 0, .004) for t in range(j-i)], rng.uniform(.6, 1.2))
# ---- stones along the edge, loose blocks, gravel
for a in np.r_[np.linspace(-1.5, -.42, 7), np.linspace(.42, 1.5, 7)]: r = float(Rt(np.array([a]))[0])-.12; s = rng.uniform(.10, .30); rock(A(r*math.sin(a), s*.35, r*math.cos(a)), A(1.2, .8, 1)*s, k=2, mat='batu')
for x, z, s in ((-2.9, .5, .55), (-3.5, -.3, .8), (3.4, .1, .62), (3.9, -.9, .5), (-2.3, 1.05, .28), (2.5, .95, .34), (-3.0, -2.2, .4), (1.9, -3.6, .35)): rock(A(x, s*.36, z), A(1.1, .85, 1)*s, k=4, mat='batu', tebal=1.1)
for _ in range(120): a, r = rng.uniform(0, 2*pi), rng.uniform(.5, 5); x, z = r*math.sin(a), r*math.cos(a); s = rng.uniform(.015, .055); (r < float(Rt(np.array([a]))[0])-.08 and np.hypot(x, z) > .45) and rock(A(x, float(Yt(x, z))+s*.2, z), A(1.2, .7, 1)*s, k=0, mat='batu', tebal=.6)
for _ in range(46): x, z = rng.uniform(-2.8, 2.8), rng.uniform(-4.5, .8); l, b = rng.uniform(.12, .45), rng.uniform(0, pi); garis([A(x+math.cos(b)*l*t, float(Yt(x, z))+.012, z+math.sin(b)*l*t+.03*math.sin(t*7+x)) for t in np.linspace(-.5, .5, 8)], rng.uniform(.4, .8), 'garis_pasir')
# ---- the crag behind: slabs leaning on each other, higher to the left
def tugu(x, z, w, h, a, y=0.):
    n = max(2, round(h/.95)); g = A(x, y, z)
    for i in range(n): k = 1-.52*i/n; [rock(g+A(rng.normal()*.10*w+e*w*.24*k, h*(i+.5)/n-.1+rng.normal()*.12, rng.normal()*.10*w-abs(e)*.1), A(w*.40*k, h/n*.86, w*.42*k)*rng.uniform(.86, 1.14), k=4, mat='tebing_d', tebal=1.1) for e in (-1, 1)]
for q_ in ((-4.6, -3.2, 2.2, 4.6, .3), (-3.4, -5.6, 2.6, 6.8, .8), (-5.9, -5.2, 2.8, 8.2, .1), (-1.2, -7.6, 2.4, 3.6, .5), (1.6, -8.0, 2.6, 2.4, 1.0), (4.6, -5.6, 2.0, 2.6, .2), (5.9, -4.0, 1.7, 1.5, .7), (4.0, -8.2, 2.8, 4.2, .4), (-7.6, -3.0, 2.4, 4.4, .9)): tugu(*q_)
# ---- a dead juniper, bent by the wind
g = A(3.05, -.05, -1.7); W_ = [[(0, -.1, 0, .20), (.10, .45, .04, .15), (-.02, 1.0, .02, .125), (.22, 1.55, -.05, .10), (.62, 1.98, .0, .07), (1.15, 2.2, .1, .03)], [(-.02, 1.0, .02, .10), (-.35, 1.42, .15, .075), (-.52, 1.95, .1, .05), (-.95, 2.3, .22, .02)], [(.22, 1.55, -.05, .08), (.18, 2.05, -.28, .055), (.45, 2.6, -.4, .02)], [(.62, 1.98, 0, .05), (.92, 2.42, .2, .035), (1.32, 2.72, .22, .012)], [(-.35, 1.42, .15, .05), (-.75, 1.55, .42, .03), (-1.1, 1.5, .5, .012)], [(.10, .45, .04, .08), (.48, .72, .3, .045), (.75, 1.0, .38, .014)]]
gro = lambda a, t: 1+.15*np.cos(a*3+t*9)+.08*np.cos(a*7-t*6); bt = [tube(spline(np.array(p), 24)[:, :3]+g, spline(np.array(p), 24)[:, 3], 14, gro) for p in W_]+[tube(spline([g+A(0, .22, 0), g+A(math.cos(a)*.28, .06, math.sin(a)*.28), g+A(math.cos(a)*.6, -.06, math.sin(a)*.6)], 10), np.linspace(.10, .03, 10), 8) for a in (.4, 1.9, 3.3, 4.9)]; tv, tf = remesh(bt, .018, 2); add('batang', tv, tf)
for x, y, z, r in ((1.12, 2.25, .1, .34), (-.95, 2.35, .22, .30), (.42, 2.66, -.4, .26), (1.30, 2.75, .2, .22)): daun('daun', g+A(x, y, z), r, int(480*r*r/.2), .10, .026, .42, .2)
rumput_([(x, z, h, 7) for x, z, h in ((-2.6, .95, .2), (-3.2, .3, .24), (2.8, .7, .22), (3.4, -.3, .24), (2.7, -1.4, .26), (3.4, -1.9, .24), (-2.6, -2.0, .22), (-1.6, -3.4, .24), (1.7, -3.3, .22), (.9, .72, .14), (-.95, .66, .15), (-1.6, .72, .18), (1.6, .55, .18), (-3.9, -1.2, .26), (2.1, -4.4, .25))])
# ---- peaks: a tent of ridges with snow above; three distances
def puncak(mat, x, z, h, r, seed, dasar=-42., salju=.62):
    q = np.random.default_rng(seed); n, m = 60, 260; th = np.arange(m)*2*pi/m; t = np.linspace(.002, 1, n)**.85; X, Z = np.outer(t, np.sin(th)), np.outer(t, np.cos(th)); F = q.uniform(0, 6, 8)
    Xw = X+.10*np.sin(Z*5.1+F[0])+.05*np.sin(Z*11.7+X*4+F[1])+.02*np.sin(Z*27+F[2]); Zw = Z+.10*np.sin(X*4.7+F[3])+.05*np.sin(X*12.3-Z*5+F[4])+.02*np.sin(X*25+F[5]); P = [(0, 0, 1., 1.)]+[(q.uniform(.22, .52)*math.cos(a), q.uniform(.12, .40)*math.sin(a), q.uniform(.52, .84), q.uniform(.5, .74)) for a in q.uniform(0, 2*pi, 5)]
    Y_ = np.full(X.shape, -1.)
    for px, pz, ph, pr in P:
        dx, dz = Xw-px, Zw-pz; a = np.arctan2(dx, dz); d = np.hypot(dx, dz)/pr; rs = np.abs(((a*q.integers(2, 4)/pi+q.uniform(0, 1)+.22*np.sin(d*7+F[6])) % 1)*2-1); Y_ = np.maximum(Y_, ph*(1-np.minimum(d*(.80+.42*rs), 1.6)**.92))
    kasar = np.abs(np.sin(Xw*13+Zw*7+F[7]))*.5+np.abs(np.sin(Zw*17-Xw*9+F[0]))*.3+np.abs(np.sin(Xw*31+Zw*23))*.2; Y_ = np.maximum(Y_-.085*kasar*step(.02, .30, 1-t[:, None])*step(1.02, .7, Y_), 0)*step(1, .90, t[:, None])
    v = np.stack([x+X*r, dasar+(h-dasar)*Y_, z+Z*r], -1).reshape(-1, 3); f = grid(n, m, True); nn = normals(v, f); f, nn = (f, nn) if nn[:, 1].mean() > 0 else ([k[::-1] for k in f], -nn)
    s_ = (Y_-salju+.16*(kasar-.5)+.05*np.sin(Xw*19)*np.sin(Zw*16)).ravel()+.10*(nn[:, 1]-.55); add(mat, v, f, n=nn, zona=s_*9, tebal=.6, tutup=False)
for i, (mat, x, z, h, r) in enumerate((('bukit1', -30, -44, 17, 34), ('bukit1', 27, -40, 9, 30), ('bukit1', 4, -62, 6, 34), ('bukit2', -66, -80, 26, 52), ('bukit2', 46, -88, 34, 56), ('bukit2', -8, -112, 28, 58), ('bukit2', 92, -60, 18, 48), ('bukit2', -104, -40, 20, 54), ('bukit3', 14, -190, 62, 96), ('bukit3', -92, -180, 46, 90), ('bukit3', 118, -170, 50, 92), ('bukit3', -190, -90, 48, 90),
     ('bukit1', -44, 20, 4, 30), ('bukit1', 46, 16, 6, 30), ('bukit2', -70, 70, 14, 50), ('bukit2', 72, 64, 20, 52), ('bukit2', 0, 96, 10, 54), ('bukit3', -60, 180, 44, 92), ('bukit3', 70, 178, 52, 94), ('bukit3', 190, 20, 46, 90))): puncak(mat, x, z, h, r, 40+i, salju=(.66, .56, .50)[int(mat[-1])-1])
# ---- a sea of clouds below the ledge
def mega(x, z, y, w, k):
    c = A(x, y, z); a = rng.uniform(0, pi)
    for t in np.linspace(-1, 1, k): h = (1-abs(t)**1.8)*.8+.22; o_ = c+A(math.cos(a)*t*w, 0, math.sin(a)*t*w)+A(rng.normal()*.08*w, h*w*.14, rng.normal()*.10*w); v, f = ball(o_, A(1, .62, 1)*w*(.20+.22*h)*rng.uniform(.85, 1.15), 4, .05); n = unit(unit((v-o_)*A(1, 1.5, 1))+.35*unit((v-c)*A(.3, 1, .3))); v[:, 1] = np.maximum(v[:, 1], y-.05*w+.15*(v[:, 1]-y)); add('mega', v, f, n=n, tebal=0)
for _ in range(74):
    a, r = rng.uniform(0, 2*pi), 13+75*rng.random()**1.1; mega(r*math.sin(a), r*math.cos(a), -12.5-.03*r+rng.normal()*1.6, 3.4+.10*r, 8)
for x, z, y, w in ((-9, 6, -7.5, 3.0), (8.5, 9, -8.5, 3.4), (3, 13, -9.5, 4.0), (-13, -6, -6.0, 3.2), (13, -8, -5.5, 3.6), (-4, 16, -10, 4.4)): mega(x, z, y, w, 9)
X, Z = np.meshgrid(np.linspace(-170, 170, 40), np.linspace(-170, 170, 40), indexing='ij'); lembar(np.stack([X, -20+1.2*np.sin(X*.09)*np.cos(Z*.11), Z], -1), 'mega_dasar', tebal=0)
for x, y, z, s in ((-9, 7.4, -26, .5), (-6.8, 8.3, -28, .42), (-7.9, 9.0, -30, .36), (10, 5.6, -24, .5), (12, 6.4, -27, .4)): [garis([A(x, y, z), A(x+e*s*.55, y+s*.42, z), A(x+e*s*1.25, y+s*.12, z)], 1.3) for e in (-1, 1)]            # birds
simpan_set('gunung')
