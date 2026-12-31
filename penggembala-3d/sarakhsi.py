"""Imam As-Sarakhsi, measured from character-sheets/sarakhsi.png .
Same tools, hands, feet and bones as the shepherd (build.py), so every movement fits. Body: 1 unit = .9 px of the sheet, soles at 975.
Head: made in the head units of the shepherd, then made larger with besar(); view.js (KEPALA) turns that back to place the drawings.
   blender -b --factory-startup --python-exit-code 1 --python sarakhsi.py   ->  sarakhsi.blend, www/sarakhsi.glb
No source describes how he looked: face and clothes are our invention. He is a scholar, not a prophet."""
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py'), encoding='utf8').read()
def bagian(a, b, *ganti):
    """a piece of build.py between two section titles, with some words changed"""
    i = SRC.index('- '+a) if a else 0; i = SRC.rindex('\n', 0, i)+1 if a else 0; j = SRC.index('- '+b) if b else len(SRC); j = SRC.rindex('\n', 0, j)+1 if b else j; s = SRC[i:j]
    for x, y in ganti: assert x in s, x; s = s.replace(x, y)
    return compile(s, 'build.py: '+(a or 'tools'), 'exec')
def tabel(judul, awal, akhir, baru):
    """replace everything from `awal` up to `akhir` inside a section: gives the pair for bagian()"""
    i = SRC.index(awal, SRC.index('- '+judul)); return SRC[i:SRC.index(akhir, i)], baru
exec(bagian('', 'tunic body')); i_ = SRC.index('def join(L):'); exec(SRC[i_:SRC.index("add('rambut'", i_)]); i_ = SRC.index('def strap('); exec(SRC[i_:SRC.index('for pts in ([(14.5', i_)])
polos = lambda v: np.tile([99., 0, 1], (len(v), 1))

# ------------------------------------------------------------------ dark robe
exec(bagian('tunic body', 'vest', tabel('tunic body', 'T = Table(', 'def pleat', """T = Table((178, 31, -12, 26, 9), (186, 42, -20, 32, 9), (192, 52, -28, 38, 10), (198, 62, -34, 43, 11), (204, 72, -39, 47, 12), (212, 80, -44, 52, 12), (234, 80, -56, 58, 9), (250, 77, -64, 60, 7), (274, 73, -74, 62, 5), (300, 71, -82, 64, 3), (340, 71, -90, 68, 1), (381, 73, -95, 70, -1),
          (402, 73, -94, 70, -1), (424, 76, -97, 72, 0), (480, 84, -101, 78, 0), (573, 97, -108, 88, 0), (684, 110, -114, 99, 0), (790, 121, -117, 107, 0), (850, 126, -118, 110, 0), (902, 130, -119, 112, 0))
"""), ('return 869+', 'return 896+'), ('step(430, 860, y)*5.5', 'step(430, 860, y)*2.6'), ('np.arange(424, 850, 9)', 'np.arange(424, 876, 9)'), ('y = 850+(hem(ph)-850)*t', 'y = 876+(hem(ph)-876)*t'), ("np.where(d < 9, np.minimum(y-col, np.where(y < 262, slit, 99)), y-181)", 'y-np.where(d < 9, 194, 183)'), ("'terakota'", "'nila_s'")))
# ------------------------------------------------------------------ long open coat
exec(bagian('vest', 'sleeves', tabel('vest', 'V = Table(', 'def vest', """V = Table((168, 34, -12, 34, 13), (176, 39, -17, 39, 12), (184, 49, -24, 46, 11), (193, 64, -32, 52, 11), (204, 81, -42, 59, 11), (212, 89, -48, 63, 11), (224, 92, -54, 68, 9), (239, 90, -62, 71, 7), (260, 86, -72, 74, 5), (284, 82, -81, 77, 3), (320, 80, -90, 82, 1), (350, 81, -96, 86, 0),
          (384, 85, -101, 90, 0), (424, 93, -105, 94, 0), (480, 105, -110, 100, 0), (573, 121, -117, 111, 0), (684, 135, -124, 121, 0), (773, 146, -129, 130, 0), (870, 155, -134, 139, 0))
"""), ('w = 1.6*np.cos(7*phi+.6)*step(400, 540, y)', 'w = 1.2*np.cos(5*phi+.6)*step(480, 800, y)'), ('np.arange(180, 216, 1.2)', 'np.arange(168, 216, 1.2)'), ('np.arange(216, 556, 4.5)', 'np.arange(216, 868, 4.5)'), ('529+16*', '838+16*'), ('529+8*', '838+14*'), ('np.where(np.abs(x) > 22, -sdf(hole, d, y), 99)', 'np.where(np.abs(x) > 14, y-(165+.62*np.clip(30-d, 0, 60)*step(66, 48, np.abs(x))), 99)'),
            ('[180, 190, 250, 310, 383, 417, 480, 545, 560], [36, 36, 35, 33.5, 33.5, 36, 40, 44, 45]', '[168, 184, 234, 284, 330, 384, 440, 573, 700, 860], [32, 33, 33, 36, 39, 42, 43, 46, 48.5, 52]'), ("'nila'", "'pasir_s'")))
exec(bagian('sleeves', 'head, neck', tabel('sleeves', '    (-90, 215.5', 't = np.linspace', """    (-84, 208, -78, 211, 14, 5, 0), (-95, 214, -72, 220, 14, 16, 0), (-104.5, 225, -65, 232, 14, 26, 0), (-111, 239, -63, 248, 14, 33, .03), (-121, 263, -66, 278, 14, 38, .07), (-131, 287, -70, 308, 14, 41, .1), (-146, 323, -77, 350, 14, 44, .14),
    (-158, 351, -84, 386, 14, 46, .18), (-180, 414, -98, 462, 15, 49, .25), (-200, 486, -116, 538, 16, 52, .32)])
"""), ('[215, 440], [0, 44]', '[215, 500], [0, 68]'), ("'terakota'", "'pasir_s'")))

# ------------------------------------------------------------------ head: round and simple, high forehead, soft cheeks, round nose
def UBAH(r):
    r = r.copy(); y = r[:, 1]; r[:, 0] += 13*step(76, 58, y)*step(36, 46, y); r[:, 4] *= 1+.03*step(60, 95, y); return r
exec(bagian('head, neck', 'hair', ('t = np.linspace(0, len(rows)-1, 140)', 'rows = UBAH(rows); t = np.linspace(0, len(rows)-1, 140)'), ('[0, 1.2, 3.4, 5.4, 7.4, 11.0, 14.0, 15.4, 13.6, 8.6, 2.6, 0]', '[0, .8, 2.0, 3.6, 5.6, 9.6, 13.4, 15.6, 14.0, 8.0, 2.2, 0]'),
            ('[6.5, 4.6, 4.5, 5.3, 6.6, 6.8, 6.4]', '[6.8, 4.8, 4.6, 5.6, 7.6, 8.0, 7.2]'), ('5.6*g(ax, 7.0, 3.0)', '4.6*g(ax, 7.8, 3.0)'), ('o -= 3.0*g(ax, 17.5, 9)', 'o -= 2.2*g(ax, 17.5, 9)'), ('o += 3.3*g(az, 40, 15)*g(y, 111.0, 7)', 'o += 3.4*g(az, 37, 17)*g(y, 112.5, 9)'), ('1.6*g(az, 44, 12)*g(y, 125, 6)', '.3*g(az, 44, 12)*g(y, 125, 6)'), ("'kulit'", "'kulit_s'")))
for q in PARTS:
    if q[0].startswith('telinga'): s = -1 if q[0][-1] == 'R' else 1; v = q[2]; q[2] = np.stack([(v[:, 0]-HX)*.96+HX, -2.7+(v[:, 1]-5)*1.12, 114+(v[:, 2]-118.5)*1.22], 1)

# ------------------------------------------------------------------ hair: temples and nape
line = [(-60, 60), (-34, 64), (-24, 76), (-20.5, 84), (-20.0, 94), (-19.0, 104), (-18.6, 114), (-15.5, 124), (-10, 130), (-5, 126), (-3.5, 110), (2, 104), (7, 107), (10, 116), (10, 126), (8, 134), (12, 139), (18, 141), (30, 141), (80, 141), (80, 50), (-60, 50)]; line = np.vstack([spline(line[:19], 160), line[19:]])
rr = []
for q in R[:110]: x, d, y = head_ring(q, a, 3.0); rr.append(np.stack([x+HX, d, y], 1))
v, f = loft(rr); x, d, y = v.T; v, f = clip(v, f, sdf(line, d, y)); v, f, dt = thick(v, f, 3, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+5, v[:, 2]*0+100], 1)); dt[:, 1:2] = 0; dt[:, 0] = 99; H = [(v, f, dt)]
def lock(pts, r, flat=.62, out=None, pudar=0.):
    """one lock of hair. pudar = the part of its length, from above, where it has no pen line: there it melts into the rest"""
    p = spline([(*q, w) for q, w in zip(pts, r)], 26); p[:, 0] += HX; c = p[:, :3]-np.array([HX, 0, 95]); c[:, 2] *= .6
    v, f = tube(p[:, :3], np.stack([p[:, 3]*flat, p[:, 3]], 1), 12, flat=c/np.linalg.norm(c, axis=1)[:, None]); dt = polos(v)
    if pudar: dt[:, 2] = step(pudar-.12, pudar+.12, np.clip(np.r_[np.repeat(np.r_[0, 0, 0, 0, np.linspace(0, 1, 26), 1, 1, 1, 1], 12), 0, 1], 0, 1))
    (H if out is None else out).append((v, f, dt))
for s in (-1, 1):
    lock([(s*31, 12, 116), (s*34, 13, 128), (s*34.5, 12, 136), (s*36.5, 9, 140)], [6, 6.5, 4.5, .4], pudar=.5); lock([(s*26, 17, 118), (s*28, 19, 131), (s*28, 18, 139), (s*29.5, 15, 143.5)], [7, 7, 4.6, .4], pudar=.5)
    lock([(s*18, 22, 120), (s*19, 24, 133), (s*19, 22, 141), (s*20, 19, 145)], [7, 7.4, 4.8, .4], pudar=.5); lock([(s*7, 24, 120), (s*8, 26, 134), (s*8, 24, 142), (s*9, 21, 145.5)], [7, 7.4, 4.8, .4], pudar=.5)
add('rambut', 'uban_s', *join(H))

# ------------------------------------------------------------------ beard: one soft shape, with tufts that make the edge
BJ = Table((124, 33.5, -26, -9), (130, 38.4, -40, -7), (137, 40.8, -48, -5), (146, 41.6, -58.5, -6), (157, 41.2, -67, -9), (168, 38.8, -70.4, -16), (178, 34.6, -70.4, -24), (187, 28.4, -68, -32), (194, 21.0, -64.6, -39), (200, 13.0, -61, -45), (204, 5.0, -58, -50))
u = np.arange(110)*2*pi/110
def jg(ph, y, grow=0.):
    w, fr, bk = BJ(y); x, d = sup(ph, w+grow, fr-grow, bk+grow*.4, (fr+bk)/2+4, 2.15); k = step(134, 150, y); return x+HX, d, y-(d-fr)*.20*k
rr = [np.stack(jg(u, np.full(110, y)), 1) for y in np.linspace(124, 205, 50)]
v, f = loft(rr); dt = polos(v); dt[:, 2] = step(127, 137, v[:, 2]); J_ = [(v, f, dt)]
def rumbai(ph, y0, y1, r, keluar=3.0, geser=0., pudar=.5):
    """a tuft lying on the beard, its point a little away from it"""
    P = []
    for t, g_ in ((0, -r*.95), (.35, -r*.48), (.72, -r*.06), (1., keluar)): x, d, y = jg(np.array([rad(ph+geser*t*t)]), np.array([y0+(y1-y0)*t]), g_); P.append((x[0]-HX, d[0], y[0]))
    lock(P, [r*.7, r, r*.72, .35], .62, J_, pudar)
for s in (-1, 1):
    for ph, y0, y1, r in ((92, 124, 147, 7.8), (110, 134, 155, 7.6), (88, 140, 165, 9.0), (66, 150, 173, 8.6), (100, 156, 178, 8.4), (76, 160, 185, 9.4), (50, 168, 193, 9.2), (86, 172, 193, 7.6), (26, 174, 200, 9.0)): rumbai(s*(ph+(3 if s > 0 else 0)), y0+(2 if s > 0 else 0), y1+(1 if s > 0 else 0), r, geser=-s*6)
for x, y0, y1, r, dd in ((-9.5, 182, 203.5, 5.6, -60), (-3.4, 184, 206.5, 5.8, -61), (2.8, 184, 209.5, 6.0, -61), (9.4, 181, 202.5, 5.6, -60)): lock([(x*1.1, dd+6, y0), (x, dd+1, (y0+y1)/2), (x*.9, dd, y1-5), (x*.72+1.0, dd+2.5, y1)], [r*.7, r, r*.62, .35], .7, J_, .55)
add('janggut', 'uban_s', *join(J_)); K_ = []
for s in (-1, 1):                                                                   # moustache
    lock([(s*.8, -61.6, 124.4), (s*7.5, -62.2, 124.6), (s*14.5, -57.6, 127.0), (s*20.4, -50.2, 131.6), (s*24.4, -43.6, 138.2)], [2.8, 4.3, 4.6, 3.5, .35], .72, K_)
    lock([(s*3, -61.0, 126.4), (s*9.6, -60.6, 128.4), (s*15.4, -55.6, 131.8), (s*19.4, -50.4, 136.4)], [2.2, 3.4, 2.8, .3], .7, K_, .2)
add('kumis', 'uban_s', *join(K_))

# ------------------------------------------------------------------ turban: a full, soft ring that leans back; the pen lines are the edges of the turns
def dunia(e, h): return 5+.819*e+.574*h, 75+.574*e-.819*h                             # e = backward along the ring, h = up out of it
def TB(ph, v):
    s, c = np.sin(ph), np.cos(ph); B_ = np.stack([38.6*s, 9-46*c], -1); O_ = np.stack([65*s, 0-60.5*c], -1); A_ = np.stack([33*s, -5.5-30.5*c], -1); dp = np.maximum(c, 0)
    P = [(B_, -14.5), (B_*.5+O_*.5, -20-2*dp), (B_*.12+O_*.88, -14-5*dp), (O_, 2-8*dp), (O_*.90+A_*.10, 18-7*dp), (O_*.58+A_*.42, 32-6*dp), (O_*.18+A_*.82, 39.5-5*dp), (A_*.98, 34.-4*dp)]
    n = len(P); q = np.clip(v, 0, 1)*(n-1); i = np.minimum(q.astype(int), n-2); t = (q-i)[..., None]; L_ = [np.concatenate([p, np.broadcast_to(np.asarray(h, float), ph.shape)[..., None]], -1) for p, h in P]; L_ = np.stack([2*L_[0]-L_[1]]+L_+[2*L_[-1]-L_[-2]]); g = np.indices(ph.shape)
    a_, b_, c_, d_ = [L_[(i+k,)+tuple(g)] for k in range(4)]; o = .5*(2*b_+(c_-a_)*t+(2*a_-5*b_+4*c_-d_)*t*t+(3*b_-a_-3*c_+d_)*t**3); D_, Y_ = dunia(o[..., 1], o[..., 2]); return np.stack([o[..., 0]+HX, D_, Y_], -1)
LIPAT = [  # edge of each turn: angle round the head (0 = front, 90 = his left), height on the ring 0..1
    [(-15, .02), (4, .15), (24, .33), (46, .50), (66, .60), (92, .63), (124, .54), (152, .40), (178, .31), (200, .295), (218, .30)],
    [(-84, .05), (-70, .24), (-52, .44), (-32, .62), (-10, .77), (12, .87), (34, .93)],
    [(15, .19), (32, .265), (56, .33), (84, .31), (112, .22), (134, .12), (146, .04)],
    [(-134, .22), (-116, .42), (-100, .56), (-84, .66)],
    [(98, .86), (122, .72), (152, .62), (184, .60), (214, .66), (240, .80), (252, .93)],
    [(184, .345), (198, .43), (214, .56), (226, .72), (230, .86)],
    [(58, .10), (80, .165), (100, .14), (116, .05)], [(-166, .04), (-146, .15), (-124, .20), (-106, .18), (-94, .09)]]
n1, n2 = 440, 116; ph = np.arange(n1)*2*pi/n1; vv = np.linspace(0, 1, n2); PH, VV = np.meshgrid(ph, vv); P0 = TB(PH, VV); RR, LL = 60., 112.; best = np.full(PH.shape, 999.); alur = np.zeros(PH.shape)
for nc, c in enumerate(LIPAT):
    c = spline([(np.radians(p)*RR, h*LL) for p, h in c], 90); T_ = np.gradient(c, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]
    for off in (-2*pi, 0, 2*pi):
        q = np.stack([(PH.ravel()+off)*RR, VV.ravel()*LL], 1); m_ = np.nonzero(((q > c.min(0)-9) & (q < c.max(0)+9)).all(1))[0]
        if not len(m_): continue
        d = q[m_][:, None]-c[None]; k = np.argmin((d**2).sum(2), 1); d = d[np.arange(len(m_)), k]; s_ = d[:, 0]*T_[k, 1]-d[:, 1]*T_[k, 0]; e = np.minimum(k, 89-k); ds = np.linalg.norm(d, axis=1); s2 = np.where((ds < 6) & (e > 0), s_*(1+1.6*np.exp(-e/4.)), np.where(s_ < 0, -999., 999.)); b_ = best.ravel(); b_[m_] = np.where(np.abs(s2) < np.abs(b_[m_]), s2, b_[m_]); best = b_.reshape(PH.shape)
        a_ = alur.ravel(); a_[m_] = np.maximum(a_[m_], np.exp(-(ds/5.6)**2)*np.clip(e/14., 0, 1)*(.25 if nc > 5 else 1)); alur = a_.reshape(PH.shape)
v = P0.reshape(-1, 3); f = grid_faces(n2, n1); nn = normals(v, f); pusat_ = np.stack([HX+0*v[:, 0], 0*v[:, 0]+5, 0*v[:, 0]+78], 1); sg = np.sign(np.sum(nn*(v-pusat_))); f = f if sg > 0 else [q[::-1] for q in f]; nn = nn*sg
v = v-nn*(3.4*alur.ravel())[:, None]; add('serban', 'putih_s', v, f, np.stack([best.ravel()*.80, 0*best.ravel(), 0*best.ravel()+1], 1))
rr = []; ph = np.arange(90)*2*pi/90
for h, r in ((24, .99), (36, 1.0), (44, .965), (51, .87), (57, .71), (61.4, .50), (63.8, .27), (64.6, .05)): D_, Y_ = dunia(-5.5-31.5*r*np.cos(ph), h+0*ph); rr.append(np.stack([HX+34*r*np.sin(ph), D_, Y_], 1))
v, f = loft(np.array([np.stack([np.interp(t, range(8), [q[j, k] for q in rr]) for k in range(3)], 0) for t in np.linspace(0, 7, 8) for j in range(90)]).reshape(8, 90, 3)[[0, 1, 2, 3, 4, 5, 6, 7]]); add('kopiah', 'nila_t', v, f, polos(v))

# ------------------------------------------------------------------ the head becomes larger; the neck goes over into the body
BK = 1.38
def besar(v): return np.stack([(v[:, 0]-HX)*BK, v[:, 1]*BK+6, 101.5+(v[:, 2]-101)*BK], 1)
for q in PARTS:
    v = q[2]
    if q[0] in ('rambut', 'janggut', 'kumis', 'serban', 'kopiah') or q[0].startswith('telinga'): q[2] = besar(v)
    if q[0] == 'kepala': w = 1-step(146, 186, v[:, 2]); k = 1+(BK-1)*w; q[2] = np.stack([(v[:, 0]-HX*w)*k, v[:, 1]*k+6*w, np.where(v[:, 2] < 150, 101.5+(v[:, 2]-101)*BK, smooth([150, 168, 186, 262], [169.1, 181, 192, 262], v[:, 2]))], 1)

# ------------------------------------------------------------------ collar of the robe, the loose end of the turban, belt
ph = np.arange(120)*2*pi/120; rows_ = []
for t, a_, f_, b_, dy in ((0, 48, -47, 43, 20), (1, 43, -46, 39, 11), (2, 37, -44, 34.5, 3), (3, 33, -40, 31.5, -4), (4, 31, -37, 30, -11)): y = 190+21*np.cos(ph)+dy; x, d = sup(ph, a_, f_, b_, 0, 2.1); rows_.append(np.stack([x, d, y], 1))                  # from the neck out under the coat, so that no gap shows
v, f, dt = thick(np.vstack(rows_), grid_faces(5, 120), 1.8, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0, v[:, 2]], 1)); add('kerah', 'nila_s', v, f, dt)
E_ = spline([(-3, 44, 118, 12.5), (-3, 57, 142, 14.5), (-4, 67, 180, 18), (-5, 77, 225, 21.5), (-6, 86, 275, 25), (-7, 93, 318, 28.5)], 50); nt = 40; b = np.arange(nt)*2*pi/nt; rr = []; dl = []
for i, (x, d, y, w) in enumerate(E_): g = i/49; sx = np.sign(np.cos(b))*np.abs(np.cos(b))**.6*w; u_ = sx/w; rr.append(np.stack([x+sx, d+np.sin(b)*2.0-5*u_**2+2.4*g*np.sin(u_*4.4+.6), y-sx*.62*step(.55, 1, g)+0*b], 1)); dl.append(np.where((np.sin(b) > 0) & (g < .55), (sx-w*.18)*(1+4*step(.35, .55, g)), 99.))
v, f = loft(rr); dt = polos(v); dt[:50*nt, 0] = np.concatenate(dl); add('ekor', 'putih_s', v, f, dt)
n = 160; ph = np.arange(n)*2*pi/n; rows_ = []
for y, g in ((379, .4), (381, 2.6), (388, 4.0), (396, 4.3), (402, 3.7), (409, 4.3), (418, 4.0), (425, 2.8), (427, .4)): x, d = tunic(ph, np.full(n, y), g); rows_.append(np.stack([x, d, 0*ph+y], 1))
v = np.vstack(rows_); f = grid_faces(len(rows_), n); f = f if np.sum(normals(v, f)*(v*[1, 1, 0])) > 0 else [q[::-1] for q in f]; dt = polos(v); a1, a2 = v[:, 2]-(398-.07*v[:, 0]), v[:, 2]-(403.5+.085*v[:, 0]); dt[:, 0] = np.where(np.abs(a1) < np.abs(a2), a1, a2); add('sabuk', 'cokelat_s', v, f, dt)

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pangku.py'), encoding='utf8').read())
belah('tunik', 'rompi'); pangku('pangku_tunik', 'nila_s', garis=([(-52, .86), (-22, .80), (12, .84), (34, .93)], [(54, .84), (36, .74), (18, .72)], [(-20, .30), (-38, .46), (-50, .62)], [(22, .28), (40, .44), (51, .60)])); pangku('pangku_rompi', 'pasir_s', 6, (32, 48, 70), garis=([(84, .35), (92, .62), (88, .9)], [(-84, .35), (-92, .62), (-88, .9)], [(150, .3), (146, .9)], [(-150, .3), (-146, .9)]), lebar=1.04)
# ------------------------------------------------------------------ hands, feet, sandals and bones from the shepherd
exec(bagian('arms and hands', 'legs, feet', ("'kulit'", "'kulit_s'"))); exec(bagian('legs, feet', 'bones', ("'kulit'", "'kulit_s'"), ("'terakota'", "'nila_s'"), ("'sandal', *join", "'sandal_s', *join")))
exec(bagian('bones', 'into Blender')); lama = weights
def weights(name, v, cnt):
    one = np.ones(len(v))
    if name.startswith('pangku'): return {'pinggul': one}
    if name.endswith('_bawah'): return lama(name.split('_')[0], v, cnt)
    if name in ('kopiah', 'kumis', 'serban'): return {'kepala_tulang': one}
    if name == 'janggut': a = .5*step(178, 246, v[:, 2]); return {'kepala_tulang': 1-a, 'dada': a}                   # the end of the beard stays a little behind when he turns or looks down
    if name == 'kepala': a = step(190, 170, v[:, 2]+(v[:, 1]+10)*.15); b = step(204, 190, v[:, 2]); return {'kepala_tulang': a, 'leher': (1-a)*b, 'dada': (1-a)*(1-b)}
    if name == 'kerah': return {'dada': .75*one, 'leher': .25*one}
    if name == 'ekor': a = step(122, 190, v[:, 2]); return {'kepala_tulang': 1-a, 'serban_bawah': a}
    if name == 'sabuk': return lama('tunik', v, cnt)
    return lama(name, v, cnt)
exec(bagian('into Blender', '', ("'penggembala.blend'", "'sarakhsi.blend'"), ("'penggembala.glb'", "'sarakhsi.glb'"), ("COL = {", "COL = {'kulit_s': (236, 178, 131), 'uban_s': (233, 218, 204), 'putih_s': (238, 220, 194), 'pasir_s': (214, 173, 132), 'nila_s': (78, 78, 106), 'nila_t': (86, 87, 121), 'cokelat_s': (138, 88, 62), 'sandal_s': (143, 92, 69), ")))
