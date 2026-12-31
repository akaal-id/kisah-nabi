"""A young village woman with a hijab, designed without a drawing. Same units, tools, hands, feet and bones as the shepherd (build.py); face, hijab and dress are new.
   blender -b --factory-startup --python-exit-code 1 --python perempuan.py   ->  perempuan.blend, www/perempuan.glb
She is an ordinary person, not somebody from the stories of the prophets. On the page she is drawn at .93 of his size (view.js)."""
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build.py'), encoding='utf8').read()
def bagian(a, b, *ganti):
    """a piece of build.py between two section titles"""
    i = SRC.index('- '+a) if a else 0; i = SRC.rindex('\n', 0, i)+1 if a else 0; j = SRC.index('- '+b) if b else len(SRC); j = SRC.rindex('\n', 0, j)+1 if b else j; s = SRC[i:j]
    for x, y in ganti: assert x in s, x; s = s.replace(x, y)
    return compile(s, 'build.py: '+(a or 'tools'), 'exec')
exec(bagian('', 'tunic body')); i_ = SRC.index('def join(L):'); exec(SRC[i_:SRC.index("add('rambut'", i_)]); i_ = SRC.index('def strap('); exec(SRC[i_:SRC.index('for pts in ([(14.5', i_)])
ORIG = {}; SEMPIT = 12                                                              # her shoulders are 12 px narrower on each side

# ------------------------------------------------------------------ dress
G = Table((186, 40, -20, 32, 9), (190, 50, -24, 36, 9), (198, 54, -27, 38, 11), (208, 63, -32, 42, 13), (216, 68, -36, 44, 14), (234, 72, -44, 47, 12), (260, 73, -55, 52, 10), (290, 71, -60, 53, 9), (330, 71, -62, 54, 8), (370, 74, -64, 56, 6), (420, 80, -67, 60, 4),
          (480, 88, -71, 65, 2), (550, 97, -76, 70, 0), (640, 107, -82, 77, 0), (740, 118, -88, 86, 0), (850, 129, -95, 96, 1), (940, 138, -101, 105, 1))
def gaun(phi, y, grow=0):
    a, f, b, c = G(y); x, d = sup(phi, a+grow, f-grow, b+grow, c, 2.15); w = (.5*np.cos(7*phi+.4)+.32*np.cos(11*phi-1.3)+.25*np.cos(4*phi+2))*step(330, 900, y)*7.5; return x+np.sin(phi)*w, d-np.cos(phi)*w
def bawah(phi): return 938+2.8*np.cos(5*phi+.4)+2*np.sin(3*phi+1)
M = 150; ys = np.r_[np.arange(206, 216, 2), np.arange(216, 420, 6), np.arange(420, 915, 9)]; ph = np.arange(M)*2*pi/M; rows = [np.stack([*gaun(ph, np.full(M, float(y))), np.full(M, float(y))], 1) for y in ys]
for t in np.linspace(0, 1, 4): y = 918+(bawah(ph)-918)*t; rows.append(np.stack([*gaun(ph, y), y], 1))
v, f, dt = thick(np.vstack(rows), grid_faces(len(rows), M), 1.7, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0, v[:, 2]], 1)); dt[v[:, 2] < 210, 0] = 99; add('gaun', 'anggur', v, f, dt)
P = []
for a, b in ((-40, -26), (-21, -17)):                                                # a wide and a narrow cream ribbon above the hem
    rows = [np.stack([*gaun(ph, bawah(ph)+y, 1.5), bawah(ph)+y], 1) for y in np.linspace(a, b, 4)]; v, f, dt = thick(np.vstack(rows), grid_faces(4, M), 1.2, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0, v[:, 2]], 1)); P.append((v, f, dt))
add('pita', 'krem', *join(P))

# ------------------------------------------------------------------ sleeves
rows = np.array([(-90, 215.5, -84, 215.5, 17, 5, 0), (-97, 218, -76, 220, 17, 15, 0), (-102.5, 227, -69, 230, 17, 21, 0), (-109, 248, -67, 256, 14, 26, .05), (-117, 280, -70, 300, 11, 28.5, .1), (-125, 312, -75, 340, 10, 30, .15), (-135, 346, -84, 384, 8, 31, .2),
                 (-146, 380, -93, 422, 5, 32, .25), (-158, 418, -103, 460, 0, 33, .28), (-170, 456, -113, 495, -5, 34.5, .3)])
t = np.linspace(0, len(rows)-1, 46); R = np.stack([smooth(np.arange(len(rows)), rows[:, k], t) for k in range(7)], 1); m = 72; a = np.arange(m)*2*pi/m
def ring(q, g, grow=0):
    xo, yo, xi, yi, dc, hd, td = q; k = 1-.30*step(276, 228, (yo+yi)/2); mx = (xo+xi)/2; xo, xi, hd = mx+(xo-mx)*k, mx+(xi-mx)*k, hd*k                  # thinner where the hijab covers it, so that it does not come through
    c, s = np.cos(a), np.sin(a); w = 1+.035*g*np.cos(5*a+1); X = (xo+xi)/2+((xo-xi)/2-grow)*np.sign(c)*np.abs(c)**.92; D = dc+(hd+grow)*s*w; return np.stack([X, D, (yo+yi)/2+(X-(xo+xi)/2)*(yo-yi)/(xo-xi+1e-9)+td*(D-dc)+1.2*g*np.cos(3*a)], 1)
ctr = lambda v: np.stack([-88-smooth([215, 440], [0, 44], v[:, 2]), v[:, 0]*0+8, v[:, 2]+2], 1); r = np.array([ring(q, i/45) for i, q in enumerate(R)]); v = np.vstack([r.reshape(-1, 3), r[0].mean(0)-[0, 0, .6]]); f = grid_faces(len(r), m)+[(46*m, (j+1) % m, j) for j in range(m)]
v, f, dt = thick(v, f, 1.8, ctr); add('lengan_R', 'anggur', v, f, dt); vv, ff = mirror(v, f); add('lengan_L', 'anggur', vv, ff, dt)
r = np.array([ring(np.array([np.interp(k, np.arange(46), R[:, j]) for j in range(7)]), k/45, 1.5) for k in np.linspace(40.2, 43.4, 5)]); v, f, dt = thick(r.reshape(-1, 3), grid_faces(5, m), 1.2, ctr); add('manset_R', 'krem', v, f, dt); vv, ff = mirror(v, f); add('manset_L', 'krem', vv, ff, dt)

# ------------------------------------------------------------------ head: rounder cheeks, small chin, small nose
rows = np.array([(4, 46, 12, 46, 4, 8), (-12, 49, 14, 49, 15, 4), (-28, 53, 26, 53, 25, 4), (-39, 59, 36, 59, 32.4, 4), (-43.5, 67, 42, 66, 35.6, 4), (-47, 75.5, 45, 75, 37.2, 3), (-49, 84, 47, 84, 38, 2), (-47.8, 92, 47, 93, 38.3, 1),
    (-46.8, 100, 46, 101, 38.4, 0), (-47.4, 108, 44, 108, 38.2, 0), (-49.2, 116, 41, 114, 37.4, 0), (-51.2, 123.5, 39, 119, 35.6, 0), (-52.4, 130.5, 33, 123, 32.8, 0), (-52.8, 136.5, 28, 126, 29.4, 0), (-52.8, 142.4, 24, 129, 25.8, 0), (-51.8, 147.8, 21, 131.5, 22.4, 0), (-48, 152.6, 19.5, 134, 20.2, 0), (-42, 155.2, 18.5, 137, 19, 0), (-34, 154.6, 17.8, 140, 18.6, 0),
    (-28, 155.4, 17.4, 143, 18.6, 0), (-24.5, 161, 17, 149, 19.2, 0), (-23, 170, 16.5, 158, 19.6, 0), (-22, 179, 17, 168, 20.5, 0), (-22, 188, 20, 178, 26, 2), (-24, 196, 25, 188, 38, 5), (-27, 205, 30, 199, 48, 8), (-30, 214, 33, 210, 54, 9)])
HX = 3.2
def head_ring(q, a, grow=0):
    fd, fy, bd, by, w, c = q; n = smooth([70, 92, 108, 128, 150], [2.25, 2.5, 2.45, 2.25, 2.1], fy) if fy < 160 else 2.2; x, d = sup(a, w+grow, fd-grow, bd+grow, c, n); k = (d-fd)/(bd-fd+1e-9); return x, d, fy+(by-fy)*np.clip(k, -.2, 1.2)
def relief(x, d, y, plain=False):
    ax = np.abs(x); fr = step(-10, -28, d); az = np.degrees(np.arctan2(ax, -(d-2))); g = lambda v, m, s: np.exp(-((v-m)/s)**2)
    h = smooth([88, 92, 96, 100, 106, 110.5, 114.4, 117.4, 119.8, 122, 123.6], [0, 1.2, 2.6, 4.2, 7.0, 10.2, 12.2, 11.4, 7.2, 2.0, 0], y); w = smooth([88, 92, 98, 106, 112, 116, 123], [5.2, 4.0, 3.8, 4.4, 5.5, 5.8, 5.4], y)*(1.12 if plain else 1)
    f = h*np.exp(-(ax/w)**2.4)+3.7*g(ax, 6.0, 2.6)*g(y, 117.2, 2.9)*step(122.4, 119.6, y)
    f += smooth([124.5, 127.5, 130.2, 133.2, 136.4, 140, 144, 150], [0, 1.6, 3.2, 1.3, 3.4, 1.8, -1.5, 0], y)*g(x, 0, 9.5)*(0 if plain else 1)+1.5*g(ax, 0, 13)*g(y, 132, 8)+1.5*g(ax, 0, 9)*g(y, 147.4, 4.6)
    o = 1.3*g(y, 87.5, 4.6)*g(az, 20, 24)-2.5*g(ax, 18.8, 9)*g(y, 99, 6.5)
    if not plain: o += 2.0*g(ax, 18.8, 7.4)*g(y, 100.8, 5.6)
    o += 2.6*g(az, 36, 17)*g(y, 113.5, 9)-.8*g(az, 64, 13)*g(y, 91, 8); q = np.hypot(x, d-2)+1e-9; o = o*step(4, -10, d); return x+o*x/q, d-f*fr+o*(d-2)/q, y
ma = 200; u = np.arange(ma)*2*pi/ma; af = u-.72*np.sin(u); tt = np.r_[np.linspace(0, 5, 26)[:-1], np.linspace(5, 17.5, 118)[:-1], np.linspace(17.5, len(rows)-1, 46)]; RF = np.stack([smooth(np.arange(len(rows)), rows[:, k], tt) for k in range(6)], 1); rr = []; rp = []
for q in RF: x, d, y = head_ring(q, af); X, D, Y = relief(x, d, y); rr.append(np.stack([X+HX, D, Y], 1)); X, D, Y = relief(x, d, y, True); rp.append(np.stack([X+HX, D, Y], 1))
v, f = loft(rr); dt = np.tile([99., 0., 1.], (len(v), 1)); dt[:len(rr)*ma, 1] = np.repeat(np.where(tt > 18.6, -1., 0.), ma); vp, fp = loft(rp); FACE_N = normals(vp, fp); FACE_N *= np.sign(np.sum(FACE_N*(vp-[HX, 0, 0])*[1, 1, 0])); add('kepala', 'kulit_p', v, f, dt)

# neck and shoulders are covered by the inner cloth, also when she bends
u = np.arange(60)*2*pi/60; rr = []
for k in np.linspace(19.6, len(rows)-1, 26): x, d, y = head_ring(np.array([np.interp(k, np.arange(len(rows)), rows[:, i]) for i in range(6)]), u, 2.4); rr.append(np.stack([x+HX, d, y], 1))
v, f = loft(rr); add('dalaman', 'toska', v, f, np.tile([99., 1, .3], (len(v), 1)))

# ------------------------------------------------------------------ hijab: close round the face, under the chin, wide over shoulders and chest; under it the edge of a cream cap
K = Table((38.5, .5, -.5, .5, 0), (39, 8, -7, 8, 0), (40.5, 15.5, -14, 15.5, 1), (43.5, 23, -21.5, 23, 1), (48, 31, -30, 32, 2), (54, 38, -39.5, 41, 3), (61, 43.4, -47.4, 48.5, 5), (70, 47.6, -52, 55, 6), (80, 49.8, -51.8, 58.5, 7), (92, 50.2, -50.4, 60, 8), (104, 49.8, -50.4, 59.5, 8), (117, 48.2, -51.8, 56.5, 8), (129, 45.6, -53.6, 52, 8), (141, 42.4, -54.6, 48, 8),
          (152, 40.4, -55, 46.5, 9), (162, 43, -54, 48, 10), (175, 54, -53, 54, 12), (190, 68, -54, 61, 13), (204, 82, -57, 66, 14), (216, 92, -61, 69, 14), (230, 101, -66, 71, 14), (250, 107, -72, 72, 13), (280, 111, -79, 72, 12), (320, 112, -84, 72, 11), (352, 112, -87, 72, 11))
MUKA_Y = [q[1] for q in rows[4:17]]; MUKA_W = [q[4] for q in rows[4:17]]; MUKA_F = [q[0] for q in rows[4:17]]
def lubang(): p = np.array([(0, 62), (15, 63.8), (27.4, 71), (35.2, 83.5), (37.8, 98.5), (37, 113.5), (33.2, 128), (25.4, 141.5), (13.6, 152), (0, 155.6)]); p = np.vstack([p, p[1:-1][::-1]*[-1, 1]]); p[:, 0] += HX; return spline(np.vstack([p, p[:1]]), 120)[:-1]
LUB = lubang()
def kerudung(phi, y, grow=0, lipat=1):
    a, f, b, c = K(y); x, d = sup(phi, a+grow, f-grow, b+grow, c, 2.12); az = np.degrees(np.abs((phi+pi) % (2*pi)-pi)); fr = step(100, 40, az)
    s = y-46*np.cos(phi)-9*np.sin(phi); w = 2.5*fr*np.sin(2*pi*(s-150)/31)*step(168, 200, y)*step(345, 260, y)                       # swags hanging from shoulder to shoulder
    w = w+step(80, 130, az)*step(150, 250, y)*(3.0*np.cos(7*phi+.7)+1.8*np.cos(12*phi-.5))+step(70, 110, az)*step(60, 100, y)*step(190, 150, y)*1.1*np.cos(9*phi+y*.03); w = w*lipat; x, d = x+np.sin(phi)*w, d-np.cos(phi)*w
    # round the opening the cloth lies on the cheeks: there it follows the head
    fw_ = np.interp(y, MUKA_Y, MUKA_W)+2.6+grow; ff = np.interp(y, MUKA_Y, MUKA_F)-3.0-grow; u_ = np.clip(np.abs(x-HX)/fw_, 0, 1); df = 2+(ff-2)*(1-u_**2.4)**(1/2.4); q_ = sdf(LUB, x, y); near = np.where(q_ > 0, 1, np.exp(-(np.minimum(q_, 0)/7.5)**2))*step(168, 154, y)*step(12, -8, d)
    return x, d+(np.maximum(d, df)-d)*near
M3 = 260; ph = np.arange(M3)*2*pi/M3; ys = np.r_[38.5+11.5*np.linspace(0, 1, 20)**2, np.arange(51.2, 60, 1.3), np.arange(60, 166, 1.8), np.arange(166, 350, 3.)]
v = np.array([np.stack([*kerudung(ph, np.full(M3, y)), np.full(M3, y)], 1) for y in ys])
for _ in range(7): v[2:-1, :, :2] = .4*v[2:-1, :, :2]+.15*(v[1:-2, :, :2]+v[3:, :, :2]+np.roll(v, 1, 1)[2:-1, :, :2]+np.roll(v, -1, 1)[2:-1, :, :2])                       # iron out the crease beside the face
v = v.reshape(-1, 3); x, d, y = v.T; az = np.degrees(np.arctan2(np.abs(x), -(d-12))); low = smooth([0, 40, 78, 100, 140, 180], [322, 310, 272, 266, 302, 330], az)+2.5*np.sin(x*.11+1)
v, f = clip(v, grid_faces(len(ys), M3), np.minimum(np.where(d < 6, -sdf(LUB, x, y), 99), low-y)); v, f, dt = thick(v, f, 2.3, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+6, np.maximum(v[:, 2], 80)], 1)); dt[v[:, 2] < 45, 0] = 99; add('hijab', 'toska', v, f, dt)
ys = np.arange(52, 150, 1.6); v = np.vstack([np.stack([*kerudung(ph, np.full(M3, y), -2.2, 0), np.full(M3, y)], 1) for y in ys]); x, d, y = v.T; v, f = clip(v, grid_faces(len(ys), M3), np.minimum(np.where(d < 6, -sdf(LUB, x, y-4.2), 99), -d-4)); v, f, dt = thick(v, f, 1.4, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+6, np.maximum(v[:, 2], 80)], 1)); add('ciput', 'krem', v, f, dt)

# ------------------------------------------------------------------ hands, feet, bones from the shepherd
exec(bagian('arms and hands', 'legs, feet', ("'kulit'", "'kulit_p'"))); exec(bagian('legs, feet', 'bones', ("'kulit'", "'kulit_p'"), ("'terakota'", "'anggur'"))); exec(bagian('bones', 'into Blender'))
def lengan(p, s):
    """arm of the shepherd -> her arm: closer to the body, smaller hand. s = -1 right, 1 left"""
    p = np.array(p, float); w = WR*[-s, 1, 1]; a = (p-w)@(_a*[-s, 1, 1]); k = 1-.11*step(-45, 5, a); return w+(p-w)*k[..., None]+[-s*SEMPIT, 0, 0]
def telapak(p, s): p = np.array(p, float); c = np.array([s*66., 8, 975]); k = 1-.12*step(860, 900, p[..., 2]); return np.where(np.array([1, 1, 0]) > 0, c+(p-c)*k[..., None], p)
for q in PARTS:
    n, s = q[0], (-1 if q[0].endswith('_R') else 1); ORIG[n] = q[2]
    if n.split('_')[0] in ('lengan', 'manset', 'tangan'): q[2] = lengan(q[2], s) if n.startswith('tangan') else q[2]+[-s*SEMPIT, 0, 0]
    if n.split('_')[0] in ('kaki', 'sandal'): q[2] = telapak(q[2], s)
for n, (h, t, p) in list(J.items()):
    s = -1 if n.endswith('_R') else 1; b = n.split('_')[0]
    if b == 'bahu': J[n] = (h, tuple(lengan(t, s)), p)
    elif b in ('lengan', 'kain') or n[:-2] == 'telapak' or b[:-1] in CHAIN: J[n] = (tuple(lengan(h, s)), tuple(lengan(t, s)), p)
lama = weights
def weights(name, v, cnt):
    v = ORIG.get(name, v); x, d, y = v.T; b = name.split('_')[0]
    if name in ('gaun', 'pita'): return lama('tunik', v, cnt)
    if name == 'dalaman': return lama('kepala', v, cnt)
    if b == 'manset': return lama('lengan'+name[-2:], v, cnt)
    if name == 'ciput': return {'kepala_tulang': np.ones(len(v))}
    if name == 'hijab':
        a = step(156, 216, y); l = .86*step(52, 88, np.abs(x))*step(204, 246, y)*step(74, 34, np.abs(d-8)); return {'kepala_tulang': 1-a, 'serban_bawah': a*(1-l)*.5, 'dada': a*(1-l)*.5, 'lengan_atas_R': a*l*(x < 0), 'lengan_atas_L': a*l*(x >= 0)}
    return lama(name, v, cnt)
exec(bagian('into Blender', '', ("'penggembala.blend'", "'perempuan.blend'"), ("'penggembala.glb'", "'perempuan.glb'"), ("COL = {", "COL = {'kulit_p': (220, 150, 102), 'toska': (92, 148, 143), 'anggur': (128, 62, 76), 'krem': (238, 214, 176), ")))
