"""A traveller of about forty: wound turban, long open coat, short robe, closed leather boots, shoulder bag. Designed without a drawing.
Same units, tools, hands and bones as the shepherd (build.py); face, beard, turban, coat, sash, bag and boots are new.
   blender -b --factory-startup --python-exit-code 1 --python musafir.py   ->  musafir.blend, www/musafir.glb
He is an ordinary person, not somebody from the stories of the prophets."""
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py'), encoding='utf8').read()
def bagian(a, b, *ganti):
    """a piece of build.py between two section titles, with some words changed"""
    i = SRC.index('- '+a) if a else 0; i = SRC.rindex('\n', 0, i)+1 if a else 0; j = SRC.index('- '+b) if b else len(SRC); j = SRC.rindex('\n', 0, j)+1 if b else j; s = SRC[i:j]
    for x, y in ganti: assert x in s, x; s = s.replace(x, y)
    return compile(s, 'build.py: '+(a or 'tools'), 'exec')
exec(bagian('', 'tunic body')); i_ = SRC.index('def join(L):'); exec(SRC[i_:SRC.index("add('rambut'", i_)]); i_ = SRC.index('def strap('); exec(SRC[i_:SRC.index('for pts in ([(14.5', i_)])

# ------------------------------------------------------------------ robe to the middle of the calf, long open coat, wide sleeves
exec(bagian('tunic body', 'vest', ('return 869+', 'return 792+'), ('np.arange(424, 850, 9)', 'np.arange(424, 774, 9)'), ('y = 850+(hem(ph)-850)*t', 'y = 774+(hem(ph)-774)*t'), ("'terakota'", "'gandum'")))
exec(bagian('vest', 'sleeves', ('(560, 107, -83, 71, 0))', '(560, 107, -84, 72, 0), (610, 112, -87, 75, 0), (700, 123, -93, 85, 0), (770, 131, -98, 94, 0))'), ('np.arange(216, 556, 4.5)', 'np.arange(216, 768, 4.5)'), ('529+', '728+'), ('-sdf(hole, d, y)', '99+0*y'), ('(210, 95,', '(210, 91,'), ('(214, 100,', '(214, 92.5,'), ('(222, 101,', '(222, 91.5,'), ('(234, 98,', '(234, 89.5,'), ('(250, 94,', '(250, 86,'), ('(274, 88,', '(274, 81,'), ('(300, 83,', '(300, 78,'), ('(320, 79,', '(320, 75.5,'), ('(340, 78,', '(340, 75,'), ('(360, 78,', '(360, 76.5,'),
            ('[180, 190, 250, 310, 383, 417, 480, 545, 560], [36, 36, 35, 33.5, 33.5, 36, 40, 44, 45]', '[180, 190, 250, 310, 383, 417, 480, 560, 660, 760], [36, 36, 36, 36, 37, 39, 43, 48, 54, 60]'), ("'nila'", "'hijau'")))
exec(bagian('sleeves', 'head, neck', ("'terakota'", "'hijau'")))

# ------------------------------------------------------------------ head: broad cheekbones, square jaw, long curved nose, hollow cheeks
def UBAH(r):
    r = r.copy(); y = r[:, 1]; r[:, 4] *= 1+.045*step(60, 95, y)+.03*step(118, 140, y)*step(172, 160, y)+.05*step(165, 178, y)*step(200, 188, y); return r
exec(bagian('head, neck', 'hair', ('t = np.linspace(0, len(rows)-1, 140)', 'rows = UBAH(rows); t = np.linspace(0, len(rows)-1, 140)'), ('[0, 1.2, 3.4, 5.4, 7.4, 11.0, 14.0, 15.4, 13.6, 8.6, 2.6, 0]', '[0, 1.6, 4.8, 8.4, 11.2, 13.8, 15.6, 16.6, 15.4, 10.2, 3.2, 0]'),
            ('[6.5, 4.6, 4.5, 5.3, 6.6, 6.8, 6.4]', '[6.8, 5.2, 5.2, 5.9, 7.2, 7.5, 7.0]'), ('o = 2.5*g(y, 88.0, 4.2)', 'o = 3.3*g(y, 88.4, 4.2)'), ('o += 3.3*g(az, 40, 15)', 'o += 4.0*g(az, 42, 14)'), ('1.6*g(az, 44, 12)*g(y, 125, 6)', '2.6*g(az, 46, 12)*g(y, 125, 7)'), ("'kulit'", "'kulit_m'")))

# ------------------------------------------------------------------ short hair: temples and nape only, the turban covers the rest
line = [(-60, 60), (-34, 64), (-27, 78), (-21, 86), (-16, 94), (-13.5, 104), (-14.5, 114), (-12.5, 124), (-7, 128), (-2, 123), (-1.5, 108), (4, 104), (10, 107), (13.5, 116), (13, 128), (10, 136), (11, 146), (18, 152), (30, 153), (80, 153), (80, 50), (-60, 50)]; line = np.vstack([spline(line[:19], 160), line[19:]])
rr = []
for q in R[:110]: x, d, y = head_ring(q, a, 3.0); rr.append(np.stack([x+HX, d, y], 1))
v, f = loft(rr); x, d, y = v.T; v, f = clip(v, f, sdf(line, d, y)); v, f, dt = thick(v, f, 3, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+5, v[:, 2]*0+100], 1)); dt[:, 1:2] = 0; dt[:, 0] = 99; H = [(v, f, dt)]
def lock(pts, r, flat=.62, out=None):
    p = spline([(*q, w) for q, w in zip(pts, r)], 26); p[:, 0] += HX; c = p[:, :3]-np.array([HX, 0, 95]); c[:, 2] *= .6
    v, f = tube(p[:, :3], np.stack([p[:, 3]*flat, p[:, 3]], 1), 12, flat=c/np.linalg.norm(c, axis=1)[:, None]); (H if out is None else out).append((v, f, np.tile([99., 0, 1], (len(v), 1))))
for s in (-1, 1): lock([(s*33, 14, 126), (s*34, 14, 142), (s*36, 11, 151), (s*39.5, 9, 152)], [6, 6.5, 4.5, .5]); lock([(s*25, 16, 132), (s*26, 16, 148), (s*26.5, 14, 157)], [7, 7, 1]); lock([(s*12, 21, 134), (s*12, 21, 150), (s*13, 19, 159)], [8, 8, 1])
add('rambut', 'rambut', *join(H))

# ------------------------------------------------------------------ beard: a real shape hanging from the jaw, ending in tufts
u = np.arange(80)*2*pi/80; rr = []
for y, w, fr, bk in spline([(141, 28.6, -52, -14), (148, 29.0, -57.5, -12), (156, 28.4, -60.5, -10), (164, 25.6, -61.5, -14), (171, 21.6, -61, -20), (178, 16.4, -59.5, -28), (184, 9.6, -57.5, -38), (187, 3.6, -55.5, -48)], 30):
    x, d = sup(u, w, fr, bk, (fr+bk)/2+4, 2.15); k = step(140, 152, y); d = np.where(np.cos(u) > 0, d, d); rr.append(np.stack([x*(1+.02*np.cos(9*u)*step(150, 175, y))+HX, d-1.1*np.cos(7*u+.6)*step(152, 176, y)*np.cos(u), 0*u+y+(d-fr)*(-.20)*k], 1))
v, f = loft(rr); J_ = [(v, f, np.tile([99., 0, 1], (len(v), 1)))]
for x, y0, y1, r, dd in ((-22, 158, 178, 5.5, -47), (-14, 164, 187, 6.5, -55), (-5, 168, 194, 6.8, -59), (5, 168, 196, 6.8, -59), (13.5, 164, 188, 6.5, -55), (21.5, 158, 179, 5.5, -47)):
    lock([(x*1.05, dd+4, y0-6), (x, dd-1.5, (y0+y1)/2), (x*.86, dd+1, y1-4), (x*.80+1.2, dd+3.5, y1)], [r*.9, r, r*.62, .4], .8, J_)
add('janggut', 'rambut', *join(J_))

# ------------------------------------------------------------------ turban: a cap and long turns of cloth that cross in front, one end down the back
KP = Table((22, 1, -1, 1, 0), (24, 12, -14, 14, 1), (29, 23, -27, 26, 1), (37, 32, -37, 37, 2), (48, 38, -44.5, 45, 3), (60, 41, -48, 50, 4), (75, 42.5, -51, 52, 4), (90, 42, -50.5, 51, 4), (112, 40, -48, 46, 4))
def kepala_luar(ph, y, grow=0): a_, f_, b_, c_ = KP(y); return sup(ph, a_+grow, f_-grow, b_+grow, c_, 2.1)
ph = np.arange(120)*2*pi/120; rr = []
for y in np.r_[22, 22.6, 23.6, 25, 27, np.linspace(30, 74, 20)]: yy = y+step(30, 74, y)*(4-13*np.cos(ph)); x, d = kepala_luar(ph, yy, 1.2); rr.append(np.stack([x+HX, d, yy], 1))
v, f = loft(rr); W_ = [(v, f, np.tile([99., 0, 1], (len(v), 1)))]
def lilit(c, t, s, out, ra, rb, geser=0., n=200, m=24):
    """one turn of cloth. c = middle height, t = higher in front, s = higher on one side, out = away from the head, ra x rb = thickness"""
    ph = np.arange(n)*2*pi/n; y = c-t*np.cos(ph)-s*np.sin(ph+geser)+1.0*np.sin(3*ph+c); x, d = kepala_luar(ph, y, out); p = np.stack([x+HX, d, y], 1); T_ = np.roll(p, -1, 0)-np.roll(p, 1, 0); T_ /= np.linalg.norm(T_, axis=1)[:, None]
    o = np.stack([np.sin(ph), -np.cos(ph), 0*ph-.45*step(70, 40, y)], 1); o -= T_*np.sum(o*T_, 1)[:, None]; o /= np.linalg.norm(o, axis=1)[:, None]; w = np.cross(T_, o); b = np.arange(m)*2*pi/m; k = 1+.12*np.cos(2*ph+c)
    r = np.array([p[i]+np.outer(np.sign(np.cos(b))*np.abs(np.cos(b))**.8*ra, o[i])+np.outer(np.sin(b)*rb*k[i], w[i]) for i in range(n)]); v = r.reshape(-1, 3); f = grid_faces(n, m)+[((n-1)*m+j, (n-1)*m+(j+1) % m, (j+1) % m, j) for j in range(m)]
    e = np.sin(b)[None]*rb; q_ = ph[:, None]; lp = np.abs(e+rb*.22+1.6*np.sin(2*q_+c))*(1+5*step(.1, -.5, np.cos(2*q_+c*1.7))); lp = np.minimum(lp, np.abs(np.abs(e)-rb*.90)*(1.5+.7*np.cos(3*q_+c))); lp = np.where(np.cos(b) > -.05, lp, 99.)     # the edges of the turn, thick and thin, and one fold along it
    gl_ = np.where(np.cos(b) > -.3, np.clip(.5+(np.abs(e)-rb*(.80+.10*np.cos(2*q_+c)))/(rb*.35), 0, 1), 0.); W_.append((v, orient(v, f), np.stack([lp.ravel(), gl_.ravel(), 0*lp.ravel()+1], 1)))
for q in ((83.5, 18, 2, 1.5, 5.4, 8.5), (73, 16, -14, 4.0, 6.0, 9.5), (68, 14, 15, 7.4, 6.0, 9.5), (57, 11, -11, 4.6, 6.0, 9), (52, 11, 11, 7.0, 5.6, 8.5), (40, 7, -6, 2.4, 5.4, 7.5)): lilit(*q)
E_ = spline([(16, 52, 88, 9), (22, 62, 112, 12), (30, 68, 150, 15), (36, 72, 196, 17), (38, 76, 240, 18.5), (37, 76, 286, 20)], 46)                                       # the loose end
nt = 26; b = np.arange(nt)*2*pi/nt; rr = []
for i, (x, d, y, w) in enumerate(E_): g = i/45; sx = np.sign(np.cos(b))*np.abs(np.cos(b))**.55*w; wv = 2.6*g*np.cos(sx*.30+.6); rr.append(np.stack([x+sx, d+np.sin(b)*2.0+wv, 0*b+y+(3.5*np.cos(sx*.55) if i == 45 else 0)], 1))
v, f = loft(rr); W_.append((v, f, np.tile([99., 0, 1], (len(v), 1)))); add('serban', 'kunyit', *join(W_))

# ------------------------------------------------------------------ sash of cloth, knot, two ends
n = 160; ph = np.arange(n)*2*pi/n; rows_ = []
for y, g in ((376, .6), (378, 4.0), (384, 6.2), (388.5, 5.0), (393, 6.6), (399, 6.8), (403.5, 5.4), (408, 6.4), (414, 4.2), (416, .6)): yy = y+1.8*np.sin(2*ph+.5); x, d = tunic(ph, yy, g); rows_.append(np.stack([x, d, yy], 1))
v = np.vstack(rows_); f = grid_faces(len(rows_), n); f = f if np.sum(normals(v, f)*(v*[1, 1, 0])) > 0 else [q[::-1] for q in f]; dt = np.tile([99., 0, 1], (len(v), 1)); y = v[:, 2]; k = np.tile(ph, len(rows_)); dt[:, 0] = np.minimum(np.abs(y-388.5-1.8*np.sin(2*k+.5))*(1+3*step(.2, .9, np.cos(k*3+1))), np.abs(y-403.5-1.8*np.sin(2*k+.5))*(1+3*step(.2, .9, np.cos(k*4-1)))); add('sabuk', 'bata', v, f, dt)
rr = []
for u in np.linspace(.03, pi-.03, 22): b = np.arange(32)*2*pi/32; rr.append(np.stack([-17+13*np.sin(u)*np.cos(b), -76+9*np.cos(u)+0*b, 396+17*np.sin(u)*np.sin(b)], 1))
v, f = loft(rr); E = [(v, f, np.tile([99., 0, 1], (len(v), 1)))]
for pts, w in (([(-20, -77, 404), (-23, -83, 440), (-25, -87, 490), (-25, -91, 548)], 10), ([(-14, -76, 404), (-10, -82, 436), (-7, -86, 474), (-6.5, -89, 512)], 9)): v, f = strap(pts, w, 2.6, (1, 0, 0), ([0, .15, .5, 1], [.55, .8, .95, 1.15]), True); E.append((v, f, np.tile([99., 0, 1], (len(v), 1))))
add('simpul', 'bata', *join(E))

# ------------------------------------------------------------------ shoulder bag: strap over his left shoulder, bag behind the right hip
P_ = spline([(-112, 424), (-140, 372), (-180, 296), (-222, 214), (-250, 193), (-270, 188.5), (-292, 193), (-316, 214), (-360, 298), (-404, 372), (-458, 424)], 120); ph = np.radians(P_[:, 0]); x, d = vest(ph, P_[:, 1], 3.2); p = np.stack([x, d, P_[:, 1]], 1)
T_ = np.gradient(p, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; N_ = np.stack([np.sin(ph), -np.cos(ph), -2.2*step(222, 190, P_[:, 1])], 1); v, f = strap(p, 6.2, 1.8, np.cross(T_, N_)); L_ = [(v, f, np.tile([99., 0, 1], (len(v), 1)))]; add('tali_tas', 'kulit_tas', *join(L_))
C_ = np.array([-86., 44., 464.]); ax = np.array([.62, .78, 0]); no = np.array([-.78, .62, 0]); b = np.arange(44)*2*pi/44; L_ = []
def kantong(rows):
    rr = []
    for t, y, w, z in rows: c = np.sign(np.cos(b))*np.abs(np.cos(b))**.6; s = np.sign(np.sin(b))*np.abs(np.sin(b))**.7; rr.append(C_+np.outer(c*w, ax)+np.outer(s*z+t, no)+np.array([0, 0, 1.])*y)
    v, f = loft(rr); L_.append((v, f, np.tile([99., 0, 1], (len(v), 1))))
kantong([(6, -39, 22, 4), (6, -36, 26, 7), (7, -20, 28, 10), (8, 6, 31, 13), (8, 28, 31, 13.5), (7, 40, 27, 10), (6, 43, 20, 5)]); kantong([(12, -41, 25, 7), (13, -37, 28.5, 10), (15.5, -18, 30.5, 9.6), (18, 2, 30, 7.4), (18.5, 12, 26, 6), (18.5, 17, 16, 5), (18.4, 19, 6, 4)])        # the pouch and its flap
o_ = C_+no*25.5+np.array([0, 0, 12.]); v, f = tube(np.array([o_-no*3, o_, o_+no*2.4]), np.array([4.2, 4.4, 3.4]), 14); L_.append((v, f, np.tile([99., 0, 1], (len(v), 1)))); add('tas', 'kulit_tas', *join(L_))

# ------------------------------------------------------------------ hands from the shepherd; closed boots instead of feet and sandals
exec(bagian('arms and hands', 'legs, feet', ("'kulit'", "'kulit_m'"))); exec(bagian('legs, feet', 'bones', ("'kulit'", "'kulit_m'"), ("'terakota'", "'celana'"))); PARTS[:] = [q for q in PARTS if q[0].split('_')[0] not in ('kaki', 'sandal')]
def cincin(side, y, gx, gd, w=1., dd=0., miring=0.): b = np.arange(40)*2*pi/40; return np.stack([side*(AX+(15.2*w+gx)*np.cos(b)), AD+dd+(19*w+gd)*np.sin(b), 0*b+y+miring*np.sin(b)], 1)
F = [loft([cincin(1, *q) for q in ((834, 6.5, 6.5, 1.06, -1), (850, 5.4, 5.4, 1.04, -1), (872, 4.4, 4.6, 1.0, 0), (896, 3.8, 4.6, .99, 0), (916, 4.0, 5.2, 1.0, 1), (934, 4.4, 5.6, 1.06, 0), (948, 4.2, 5.0, 1.1, -1))])]; rr = []
for s in np.r_[-24.6, np.linspace(-22, 92, 60), 95, 97.5]:
    s0 = min(s, 97.); u = np.linspace(0, 1, 60); sf, tf, yf = foot(np.full(60, s0), u, 3.4); yf = yf-1.6*step(60, 96, s)-2*step(5, 40, s)*np.sin(pi*u); a1 = fw(np.full(60, s), tf, yf, 1); u2 = np.linspace(1, 0, 14)[1:-1]; rr.append(np.vstack([a1, a1[-1]+(a1[0]-a1[-1])*(1-u2)[:, None]]))
F.append(loft(rr)); bv, bf = one_skin(F, 1.15, .30); bf = orient(bv, bf); oc = spline([(-29, 0), (-26, -14), (-8, -20.5), (14, -21), (38, -23), (64, -25), (86, -24), (99, -15), (103.5, -2), (99, 13), (86, 26), (66, 30.5), (42, 26.5), (12, 21.5), (-10, 21), (-26, 14), (-29, 0)], 81)[:-1]; ce = oc.mean(0)
def tegak(side, rows):
    """a turned-over cuff or a strap round the shaft"""
    v, f = loft([cincin(side, *q) for q in rows]); return v, f, np.tile([99., 0, 1], (len(v), 1))
for side, n_ in ((1, 'R'), (-1, 'L')):
    v, f = (bv, bf) if side > 0 else mirror(bv, bf); y = v[:, 2]; s_ = -np.sin(TOE)*(v[:, 0]*side-AX)-np.cos(TOE)*(v[:, 1]-AD); t_ = -np.cos(TOE)*(v[:, 0]*side-AX)+np.sin(TOE)*(v[:, 1]-AD)
    jahit = np.abs(s_-(56+.018*t_**2*-1)); jahit = np.where((y < 962) & (s_ > 30), jahit, 99.); jahit = np.minimum(jahit, np.where((np.abs(t_) > 9) & (y > 900), np.abs(s_+1-.35*(y-930)), 99.))                                             # seams: across the toes, up the side
    dt = np.stack([jahit, 0*y, 0*y+1], 1); rr = []
    for yy, k in ((963.4, -.6), (964.4, .8), (970.5, 1.2), (975.6, .8), (976.4, -.6)): o = oc-ce; o = o*(1+k/np.linalg.norm(o, axis=1))[:, None]+ce; rr.append(fw(o[:, 0], o[:, 1], yy, side))
    add('sepatu_'+n_, 'kulit_sepatu', v, f, dt); sv, sf = loft(rr); Z_ = [(sv, sf, np.tile([99., 0, 1], (len(sv), 1)))]; add('sol_'+n_, 'sandal', *join(Z_))
    add('lipatan_'+n_, 'kulit_tas', *join([tegak(side, ((830, 5.5, 5.5, 1.06, -1), (831, 8.4, 8.4, 1.06, -1), (840, 9.4, 9.4, 1.06, -1, 1.5), (852, 9.2, 9.2, 1.05, -1, 3), (854, 6.0, 6.0, 1.05, -1, 3))), tegak(side, ((909, 3.0, 3.6, 1., 1), (910, 6.0, 7.2, 1., 1), (917, 6.2, 7.6, 1., 1), (918, 3.4, 4.6, 1., 1)))]))

# ------------------------------------------------------------------ bones from the shepherd
exec(bagian('bones', 'into Blender')); lama = weights
def weights(name, v, cnt):
    b, s = name.split('_')[0], name[-1]; one = np.ones(len(v))
    if name == 'janggut': return {'kepala_tulang': one}
    if name == 'tali_tas': return lama('rompi', v, cnt)
    if name == 'sabuk': return lama('tunik', v, cnt)                                     # stays under the coat when he twists
    if name == 'tas': return {'pinggul': one}
    if b in ('sepatu', 'lipatan', 'sol'): a = step(905, 928, v[:, 2]) if b != 'sol' else one; return {'betis_'+s: 1-a, 'telapak_kaki_'+s: a}
    return lama(name, v, cnt)
exec(bagian('into Blender', '', ("'penggembala.blend'", "'musafir.blend'"), ("'penggembala.glb'", "'musafir.glb'"), ("COL = {", "COL = {'kulit_m': (190, 113, 66), 'gandum': (226, 203, 160), 'hijau': (66, 96, 84), 'kunyit': (214, 154, 68), 'bata': (158, 68, 50), 'celana': (112, 92, 74), 'kulit_sepatu': (122, 74, 46), 'kulit_tas': (142, 92, 56), ")))
