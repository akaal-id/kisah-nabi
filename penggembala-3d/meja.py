"""A desk of today with the old book open on it: for the line that Al-Mabsuth is still studied. Seen from close by; the top of the desk lies at y = .76, the book at 0, 0.
   blender -b --factory-startup --python-exit-code 1 --python meja.py   ->  www/meja.glb        The writing is only pen strokes, not real words."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alat_set.py'), encoding='utf8').read()); rng = np.random.default_rng(3); T = .76
X, Z = np.meshgrid(np.linspace(-4, 4, 20), np.linspace(-1.9, 4, 20), indexing='ij'); lembar(np.stack([X, 0*X, Z], -1), 'lantai_kayu', tebal=0)
kotak_((0, T-.022, 0), (1.9, .044, .92), 'meja_kayu'); kotak_((0, T-.10, -.02), (1.74, .11, .78), 'meja_kayu', tebal=.8)
for x in (-.84, .84):
    for z in (-.36, .36): kotak_((x, .33, z), (.07, .68, .07), 'meja_kayu')
for _ in range(26): x, z, L = rng.uniform(-.9, .6), rng.uniform(-.44, .44), rng.uniform(.12, .5); garis([A(x+L*t, T+.0015, z+.006*math.sin(t*5+x*9)) for t in np.linspace(0, 1, 9)], .45, 'garis_pasir')
# ------------------------------------------------------------------ the open book
w, d = .185, .27
def halaman(s, dy, k=0., mat='kertas', **q):
    u = np.linspace(0, 1, 22); y = .034*np.sin(np.minimum(u*2.2, 1)*pi/2)*(1-.55*u)+.010*(1-u); P = np.stack([np.stack([s*(.002+u*(w-k)), y+dy+T, 0*u+z], 1) for z in np.linspace(-d/2+k, d/2-k, 8)]); lembar(P, mat, **q); return u, y
for s in (-1, 1):
    kotak_((s*(w/2+.006), T+.004, 0), (w+.020, .007, d+.022), 'sampul')
    for i in range(5): halaman(s, .004+i*.0035, .0012*(5-i), 'kertas_tepi' if i < 4 else 'kertas', tebal=.7)
    u, y = halaman(s, .0225, .004)
    top = lambda q: np.interp(q, u, y)+.0236+T
    for r in range(17):
        z = -d/2+.032+r*.0128; a = .13; b = .93 if r < 16 else .55; q = a
        while q < b: L = rng.uniform(.035, .12); e = min(q+L, b); t = np.linspace(q, e, 7); garis(np.stack([s*(t if s > 0 else (a+b-t))*(w-.004), top(t if s > 0 else (a+b-t)), z+.0016*np.sin(t*170+r)*(1+(np.sin(t*60) > .4))], 1), .75, 'garis_tinta'); q = e+.014
    for k in (0, .0045): e = np.array([(.085, -d/2+.018), (.965, -d/2+.018), (.965, d/2-.018), (.085, d/2-.018), (.085, -d/2+.018)])+0*k; [garis(np.stack([s*np.linspace(p[0], r[0], 12)*(w-.004)*(1-k*.8), top(np.linspace(p[0], r[0], 12)), np.linspace(p[1], r[1], 12)*(1-k*2)], 1), .45, 'garis_merah') for p, r in zip(e[:-1], e[1:])]
add('pita', *tube(spline([A(.004, T+.036, -.10), A(.012, T+.040, .05), A(.02, T+.034, .135), A(.03, T+.006, .175), A(.055, T+.004, .215)], 24), .0032, 6), tebal=.7)
# ------------------------------------------------------------------ the volumes of the same book, tea, lamp, glasses
def jilid(c, uk, mat, a=0.):
    kotak_(c, uk, mat, a); M = putar(a); kotak_(A(*c)+M@A(.006, 0, .004), (uk[0]-.006, uk[1]-.012, uk[2]+.001), 'kertas_tepi', a, tebal=.5)
y = T
for i, (h, a) in enumerate(((.046, .10), (.044, -.05), (.048, .16), (.042, .02))): jilid((-.50, y+h/2, -.17), (.27, h, .20), 'buku1' if i % 2 == 0 else 'buku2', a); M = putar(a); [garis([A(-.50, y+h/2, -.17)+M@A(q, r, .1025) for q in np.linspace(-.125, .125, 5)], .5, 'garis_emas') for r in (-h*.30, h*.30)]; y += h
for i in range(9): h = .235; q = .58+i*.050; kotak_((q, T+h/2, -.30), (.046, h, .17), 'buku1', warna=0, a=0); [garis([A(q-.019, T+k_, -.214), A(q, T+k_, -.213), A(q+.019, T+k_, -.214)], .6, 'garis_emas') for k_ in (.04, .055, .17, .185)] if q < .93 else None
c = A(.40, T, .12); add('piring', *lathe([(.001, .004), (.045, .004), (.068, .012), (.070, .015), (.045, .009), (.001, .008)], c, 30), tutup=False); add('kaca', *lathe([(.001, .010), (.026, .010), (.031, .05), (.029, .085), (.034, .105), (.031, .105), (.026, .085), (.001, .083)], c, 26), tutup=False); add('teh', *lathe([(.001, .0835), (.0275, .0835)], c, 24), tutup=False, tebal=0, n=A(0, 1, 0))
c = A(-.80, T, -.30); add('lampu', *lathe([(.085, 0), (.085, .012), (.02, .022), (.001, .022)], c, 28), tutup=False); add('lampu', *tube(spline([c+A(0, .015, 0), c+A(-.03, .20, 0), c+A(.02, .38, .02), c+A(.12, .43, .05)], 24), .008, 10)); q = c+A(.16, .40, .07); v, f = lathe([(.085, -.055), (.050, .03), (.025, .05), (.001, .052)], A(0, 0, 0), 26); b_ = .42; Rz = np.array([[math.cos(b_), -math.sin(b_), 0], [math.sin(b_), math.cos(b_), 0], [0, 0, 1]]); add('lampu', v@Rz.T+q, f, tutup=False)
c = A(.27, T, -.10); [add('besi', *tube(c+np.stack([s*.034+np.cos(b)*.027, 0*b+.004+.012*(1-np.sin(b))/2, np.sin(b)*.021], 1), .0018, 6), tebal=.6) for s in (-1, 1) for b in [np.linspace(0, 2*pi, 26)]]; [add('besi', *tube(spline([c+A(s*.061, .010, -.004), c+A(s*.058, .006, -.06), c+A(s*.045, .004, -.12)], 10), .0018, 6), tebal=.6) for s in (-1, 1)]
kotak_((.24, T+.005, .24), (.17, .010, .23), 'buku3', -.22); kotak_((.24, T+.0115, .24), (.16, .003, .222), 'kertas', -.22, tebal=.6); add('besi', *tube(np.linspace(A(.19, T+.019, .30), A(.30, T+.019, .19), 10), .0045, 8), tebal=.7)
# ------------------------------------------------------------------ wall with a window, shelf
z = -1.35
for c, uk in (((-2.6, 1.5, z), (2.1, 3.0, .16)), ((1.75, 1.5, z), (3.6, 3.0, .16)), ((-.8, .53, z), (1.5, 1.06, .16)), ((-.8, 2.72, z), (1.5, .56, .16))): kotak_(c, uk, 'dinding', tebal=0)
for c, uk in (((-1.53, 1.75, z+.06), (.07, 1.42, .16)), ((-.07, 1.75, z+.06), (.07, 1.42, .16)), ((-.8, 2.43, z+.06), (1.53, .07, .16)), ((-.8, 1.07, z+.10), (1.62, .06, .26)), ((-.8, 1.75, z+.02), (.045, 1.34, .05)), ((-.8, 1.78, z+.02), (1.4, .04, .05))): kotak_(c, uk, 'kusen')
for s, x0 in ((-1, -1.62), (1, .02)):
    u = np.linspace(0, 1, 40); P = np.stack([np.stack([x0+s*(u-.5)*.34*(1+.25*t), 0*u+2.62-t*1.75, 0*u+z+.17+.035*np.sin(u*24)*(1-.2*t)], 1) for t in np.linspace(0, 1, 12)]); lembar(P, 'gorden', (0, 0, 1))
kotak_((1.45, 1.55, z+.20), (1.7, .035, .24), 'meja_kayu'); kotak_((1.45, 2.02, z+.20), (1.7, .035, .24), 'meja_kayu')
for y0 in (1.57, 2.04):
    x = .68
    while x < 2.2: wd, h = rng.uniform(.030, .062), rng.uniform(.22, .34); kotak_((x+wd/2, y0+h/2, z+.21), (wd-.003, h, .17), ('buku1', 'buku2', 'buku3', 'kertas_tepi')[rng.integers(4)], warna=rng.choice([-1, 0, 1]), tebal=.8); x += wd+(.12 if rng.random() < .06 else 0)
v = A(1.95, 1.05, 0)
ring('bukit1', 30, 54, (-1.0, 3.0), (2, 3, 5, 9), 8, .7); ring('bukit2', 72, 100, (5, 14), (2, 5, 7, 11), 4, .7); poplar(-3.6, -9, 6.5, y=-3); poplar(-5.4, -11, 7.5, y=-3); poplar(-1.6, -12, 7, y=-3)
simpan_set('meja', [])
