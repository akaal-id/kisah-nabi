"""The hermit ("ahli ibadah"; the hadith calls him a rahib): about 70, very thin, long narrow face, long thin grey beard, a hood of rough brown cloth, one brown wool robe with a mended patch, rope belt, bare feet. No religious signs.
   bash cek/bangun.sh pertapa   ->  pertapa.blend, www/pertapa.glb        Looks and clothes are our invention."""
NAMA = 'pertapa'; KEP = (1.06, 1.18, 10, 94)
import os; SINI_ = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(SINI_, 'alat_orang.py'), encoding='utf8').read()); exec(open(os.path.join(SINI_, 'alat_raja.py'), encoding='utf8').read())
jubah([(178, 31, -20, 40, 10), (190, 38, -26, 44, 10), (200, 52, -31, 49, 10), (210, 66, -36, 54, 10), (224, 71, -42, 60, 10), (252, 69, -50, 65, 8), (300, 65, -56, 66, 5), (345, 62, -58, 62, 2), (384, 58, -57, 57, 0), (402, 58, -57, 57, 0), (412, 63, -62, 60, 0), (478, 73, -68, 68, 0), (586, 87, -76, 80, 0), (700, 99, -82, 90, 0), (800, 107, -86, 97, 0), (890, 112, -88, 101, 0)],
      'wol_cokelat_s', 868, 852, 'y-(188-.2*(d+20))')
lengan([(-74, 206, -68, 210, 12, 5, 0), (-86, 212, -63, 219, 12, 16, 0), (-94, 224, -59, 232, 12, 25, 0), (-101, 242, -58, 252, 12, 30, .03), (-109, 268, -61, 284, 11, 33, .07), (-120, 300, -66, 320, 10, 35, .1), (-133, 334, -72, 358, 9, 37, .13), (-147, 372, -81, 398, 7, 38, .17), (-162, 416, -92, 444, 3, 39, .22), (-175, 456, -104, 484, -2, 39, .27)], 'wol_cokelat_s', 58)
# narrow face, hollow cheeks, thin straight nose
def ubah(r): r = r.copy(); y = r[:, 1].copy(); r[:, 1] += 8*step(70, 42, y); r[:, 3] += 8*step(70, 42, y); r[:, 4] *= 1-.06*step(98, 122, y)*step(172, 152, y); return r
kepala(ubah, [0, 1.0, 3.0, 5.2, 7.4, 10.8, 13.6, 15.2, 14.2, 10.4, 3.6, 0], [6.2, 4.2, 3.9, 4.4, 5.8, 6.4, 6.0], 'kulit_s', ('1.6*g(az, 44, 12)*g(y, 125, 6)', '3.2*g(az, 46, 13)*g(y, 127, 9)'), ('o += 3.3*g(az, 40, 15)', 'o += 3.8*g(az, 39, 14)')); telinga(5, 116.5, 1.1, 1.24)
H = []; rambut_dasar(np.vstack([spline([(-60, 58), (-36, 62), (-27, 74), (-23, 86), (-21, 98), (-19, 110), (-14, 118), (-8, 118), (-3, 108), (4, 102), (11, 106), (14, 118), (12, 132), (18, 142)], 160), [(80, 142), (80, 0), (-60, 0)]]), 3.4, H)
for s in (-1, 1): lock([(s*28, -30, 56), (s*35, -28, 70), (s*37, -26, 86), (s*36.5, -27, 104)], [5, 6.5, 5, .4], .6, H, .3); lock([(s*32, -18, 72), (s*38, -18, 90), (s*39, -18, 106), (s*37, -21, 120)], [6, 6.5, 5, .4], .6, H, .4)
nape('uban_s', 6); add('rambut', 'uban_s', *join(H))
janggut([(124, 32, -26, -9), (130, 36, -40, -7), (137, 37.4, -48, -5), (146, 36.4, -57.5, -6), (157, 33, -64.5, -12), (170, 28.6, -67, -22), (184, 24, -67, -31), (200, 19, -68, -39), (216, 14, -71, -46), (230, 8.4, -73, -56), (239, 3.4, -73, -64)], 'uban_s',
        ((72, 142, 170, 7.8), (52, 158, 194, 7.6), (84, 172, 203, 6.6), (34, 184, 220, 6.6)), ((-6, 196, 232, 5.0, -71), (0, 204, 246, 5.2, -73), (5.4, 198, 236, 5.0, -71)), 60)
besarkan(('rambut', 'telinga', 'janggut')); PARTS[:] = [q for q in PARTS if not q[0].startswith('telinga')]
# hood: one cloth from the crown to the shoulders, open round the face
TD = Table((10, 2, 0, 5, 3), (11, 14, -10, 18, 4), (15, 25, -21, 33, 5), (22, 35, -32, 46, 6), (34, 43, -42, 57, 8), (52, 47.5, -48, 65, 9), (84, 49, -50, 68, 10), (118, 48, -48, 66, 10), (146, 46, -44, 62, 9), (164, 47, -40, 59, 9), (178, 53, -40, 59, 9), (190, 65, -43, 62, 10), (202, 79, -48, 67, 11), (216, 86, -53, 72, 12), (240, 88, -60, 77, 12), (262, 88, -66, 80, 11))
def TDG(ph, y): a_, f_, b_, c_ = TD(y); x, d = sup(ph, a_, f_, b_, c_, 2.1); w = (2.2*np.cos(5*ph+.4)+1.5*np.cos(9*ph-.8))*step(110, 215, y); return x+np.sin(ph)*w, d-np.cos(ph)*w
n = 220; ph = np.arange(n)*2*pi/n; ys = np.r_[10+5*np.linspace(0, 1, 8)**2, np.arange(16, 44, 1.6), np.arange(44, 262, 2.6)]; v = np.vstack([np.stack([*TDG(ph, np.full(n, y)), 0*ph+y], 1) for y in ys]); f = grid_faces(len(ys), n); x, d, y = v.T
muka_ = smooth([10, 24, 34, 44, 60, 90, 120, 146, 164, 182, 196, 270], [-95, -80, -52, -41, -34, -29, -25, -22, -22, -34, -95, -95], y); bawah_ = 240-24*step(10, -40, d)+7*np.cos(ph.repeat(1)[np.arange(len(v)) % n]*2)-.12*np.abs(x)
v, f = clip(v, f, np.minimum(d-muka_, bawah_-y)); v, f, dt = thick(v, f, 2.4, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+8, np.maximum(v[:, 2], 70)], 1)); add('tudung', 'tudung_s', v, f, dt)
tali_pinggang(394, 'tali_s', ((-26, 520), (-14, 552)))
# mended patch near the hem
ph = np.linspace(rad(24), rad(48), 16); ys = np.linspace(742, 806, 14); P = np.array([[*[float(q) for q in tunic(np.array([a_]), np.array([y_]), 1.6)], y_] for y_ in ys for a_ in ph]); f = grid_faces(14, 16, False); f = f if np.sum(normals(P, f)*(P*[1, 1, 0])) > 0 else [q[::-1] for q in f]; i_ = np.arange(14*16); r_, c_ = i_//16, i_ % 16; e_ = np.minimum(np.minimum(r_, 13-r_)*4.9, np.minimum(c_, 15-c_)*4.0); add('tambal', 'tambal_s', P, f, warna_isi(np.where(np.abs(e_-6) < 5, e_-6., np.where(e_ < 1, e_, 99))))
_u = lambda v: step(166, 200, v[:, 2]); BOBOT = {'tudung': lambda v: {'kepala_tulang': 1-_u(v), 'leher': _u(v)*(1-_u(v)), 'dada': _u(v)**2}, 'tambal': lambda v: lama_('tunik', v, 0), 'janggut': lambda v: (lambda a: {'kepala_tulang': 1-a, 'dada': a})(.5*step(178, 262, v[:, 2]))}
tangan_kaki('kulit_s', 'gelap_s', 'sandal_s'); PARTS[:] = [q for q in PARTS if q[0].split('_')[0] != 'sandal']
belah('tunik'); PARTS[:] = [q for q in PARTS if q[0] != 'tambal']+[[q[0]+'_bawah', *q[1:]] for q in PARTS if q[0] == 'tambal']; pangku('pangku_tunik', 'wol_cokelat_s', 0, lebar=.94, garis=GARIS_PANGKU); BOBOT['tambal_bawah'] = BOBOT['tambal']
selesai({'kulit_s': (242, 181, 130), 'uban_s': (233, 218, 204), 'wol_cokelat_s': (146, 108, 78), 'tudung_s': (122, 90, 68), 'tambal_s': (176, 140, 104), 'tali_s': (207, 158, 98), 'gelap_s': (120, 84, 64), 'sandal_s': (143, 92, 69)})
