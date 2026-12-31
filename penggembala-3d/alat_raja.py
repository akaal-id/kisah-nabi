"""Tools shared by the people of the kingdom story (pemuda.py, raja.py, pembesar.py, pertapa.py, tentara.py). Run with exec() after alat_orang.py.
There is no character sheet yet: shapes follow the descriptions in character-sheets/PROMPT-RAJA.md, in body units (soles 975). Looks and clothes are our invention; the hadith names none."""
def warna_isi(d):
    """data for pen lines: distance d to a line, no forced shadow"""
    return np.stack([d, 0*d, 0*d+1], 1)
def janggut(rows, warna, rumbai_=(), ujung=(), n=50):
    """a beard as a shape of its own, in head units. rows = (y, half width, front, back); rumbai_ = tufts (angle, from y, to y, radius); ujung = locks at the end (x, from y, to y, radius, depth)"""
    B_ = Table(*rows); y0, y1 = rows[0][0], rows[-1][0]; u = np.arange(110)*2*pi/110
    def jg(ph, y, grow=0.): w, fr, bk = B_(y); x, d = sup(ph, w+grow, fr-grow, bk+grow*.4, (fr+bk)/2+4, 2.15); return x+GH, d, y-(d-fr)*.20*step(134, 150, y)
    v, f = loft([np.stack(jg(u, np.full(110, y)), 1) for y in np.linspace(y0, y1, n)]); dt = polos(v); dt[:, 2] = step(y0+3, y0+13, v[:, 2]); L = [(v, f, dt)]
    for s in (-1, 1):
        for ph, a, b, r in rumbai_:
            P = []
            for t, g_ in ((0, -r*.95), (.35, -r*.48), (.72, -r*.06), (1., 2.6)): x, d, y = jg(np.array([rad(s*(ph-6*t*t))]), np.array([a+(b-a)*t]), g_); P.append((x[0]-GH, d[0], y[0]))
            lock(P, [r*.7, r, r*.72, .35], .62, L, .5)
    for x, a, b, r, dd in ujung: lock([(x*1.1, dd+6, a), (x, dd+1, (a+b)/2), (x*.9, dd, b-5), (x*.72+1., dd+2.5, b)], [r*.7, r, r*.62, .35], .7, L, .55)
    add('janggut', warna, *join(L))
def tepi_leher(rows, warna, nama='kerah', garis=()):
    """a flat band that lies on the robe round the neck and shoulders: rows = (y, distance from the robe)"""
    ikat(rows, warna, garis, nama)
def manset(Q_, warna, tebal=2.):
    """cuffs or wrist guards: rows (outer X, Y, inner X, Y, D of the middle, half depth) of his right arm"""
    b = np.arange(60)*2*pi/60; Q = [np.stack([(xo+xi)/2+(xo-xi)/2*np.cos(b), dc+hd*np.sin(b), (yo+yi)/2+(yo-yi)/2*np.cos(b)], 1) for xo, yo, xi, yi, dc, hd in Q_]; c = np.mean([((q[0]+q[2])/2, q[4]) for q in Q_], 0)
    v, f, dt = thick(np.vstack(Q), grid_faces(len(Q), 60), tebal, lambda v: np.stack([v[:, 0]*0+c[0], v[:, 0]*0+c[1], v[:, 2]], 1)); add('manset_R', warna, v, f, dt); vv, ff = mirror(v, f); add('manset_L', warna, vv, ff, dt)
def jubah_luar(V_, warna, tepi, bukaan, hem, leher, lipat=1.2):
    """a coat, cloak or armour over the robe. V_ = rows like jubah(); tepi = ([y], [half opening in front]); hem = height of the lower edge; leher = expression, kept where > 0"""
    exec(bagian('vest', 'sleeves', tabel('vest', 'V = Table(', 'def vest', 'V = Table(%s)\n' % repr(V_)[1:-1]), ('w = 1.6*np.cos(7*phi+.6)*step(400, 540, y)', 'w = %f*np.cos(7*phi+.6)*step(430, 760, y)' % lipat), ('np.arange(180, 216, 1.2)', 'np.arange(%d, 216, 1.2)' % V_[0][0]), ('np.arange(216, 556, 4.5)', 'np.arange(216, %d, 4.5)' % (V_[-1][0]-3)), ('529+16*', '%d+6*' % hem), ('529+8*', '%d+8*' % hem),
         ('np.where(np.abs(x) > 22, -sdf(hole, d, y), 99)', leher), ('[180, 190, 250, 310, 383, 417, 480, 545, 560], [36, 36, 35, 33.5, 33.5, 36, 40, 44, 45]', '%s, %s' % (list(tepi), list(bukaan))), ("'nila'", "'%s'" % warna)), globals())
def tali_pinggang(y, warna, ujung=((20, 508), (36, 532)), g=3.0):
    """rope belt with two hanging ends"""
    n = 200; ph = np.arange(n)*2*pi/n; m = 14; b = np.arange(m)*2*pi/m; x, d = tunic(ph, np.full(n, float(y)), g); c = np.stack([x, d, 0*ph+y], 1); o = np.stack([np.sin(ph), -np.cos(ph), 0*ph], 1); r = np.array([c[i]+np.outer(np.cos(b)*5.0, o[i])+np.outer(np.sin(b)*6.0, [0, 0, 1]) for i in range(n)]); v = r.reshape(-1, 3); f = grid_faces(n, m)+[((n-1)*m+j, (n-1)*m+(j+1) % m, (j+1) % m, j) for j in range(m)]; u = np.repeat(ph, m)*60; w = np.tile(np.sin(b)*6, n); dt = polos(v); dt[:, 0] = (((u+w*1.4) % 14)-7)*.8; add('sabuk', warna, v, orient(v, f), dt)
    F0 = float(tunic(np.array([.35]), np.array([float(y)]), 0)[1][0]); E = []
    for x0, y1 in ujung:
        def dp(yy): return float(tunic(np.array([math.atan2(x0, 70)]), np.array([float(yy)]), 0)[1][0])-5
        p = spline([(x0+3, dp(y)-2, y+4, 4.0), (x0+1, dp(y+26)-1, y+26, 3.8), (x0, dp(y+66), y+66, 3.8), (x0+2, dp(y1-22), y1-22, 3.8), (x0+2, dp(y1-16), y1-16, 5.2), (x0+2.5, dp(y1), y1, 5.8)], 60); v, f = tube(p[:, :3], p[:, 3], 12); E.append((v, f, polos(v)))
    v, f = tube(np.array([(21, F0-5, y), (28, F0-8, y+1), (37, F0-4, y)]), np.array([6., 8., 6.]), 14); E.append((v, f, polos(v))); add('simpul', warna, *join(E))
def nape(warna, panjang=0., r=1.):
    """locks of hair at the neck; panjang = how much longer"""
    for s in (-1, 1):
        for x, d, y0, w in ((31, 18, 118, 6.8), (22, 24, 122, 7.4), (8, 27, 122, 7.6)): lock([(s*x, d, y0), (s*(x+1.5), d+3, y0+14+panjang*.3), (s*(x+1.5), d+2, y0+23+panjang*.8), (s*(x+3), d+panjang*.12, y0+27+panjang)], [w*r, w*1.05*r, w*.72*r, .4], .62, H, .5)
GARIS_PANGKU = ([(-52, .86), (-22, .80), (12, .84), (34, .93)], [(54, .84), (36, .74), (18, .72)], [(-20, .30), (-38, .46), (-50, .62)], [(22, .28), (40, .44), (51, .60)])
