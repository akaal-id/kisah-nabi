"""The king of the kingdom story: broad, square face, long squared black beard, tall plain gold crown, dark-purple robe to the floor, gold collar and belt, dark-red cloak.
   bash cek/bangun.sh raja   ->  raja.blend, www/raja.glb        Looks and clothes are our invention; no signs of any religion or country."""
NAMA = 'raja'; KEP = (1.22, 1.16, 15, 97)
import os; SINI_ = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(SINI_, 'alat_orang.py'), encoding='utf8').read()); exec(open(os.path.join(SINI_, 'alat_raja.py'), encoding='utf8').read())
jubah([(164, 35, -20, 44, 12), (176, 41, -26, 50, 12), (186, 54, -33, 57, 12), (196, 76, -41, 64, 12), (207, 93, -48, 71, 12), (221, 98, -58, 77, 10), (250, 96, -70, 82, 6), (300, 93, -83, 84, 1), (340, 92, -89, 83, -2), (347, 90, -88, 82, -2), (410, 90, -88, 82, -2), (420, 95, -90, 86, 0), (478, 105, -96, 96, 0), (586, 122, -108, 111, 0), (700, 138, -118, 123, 0), (800, 150, -126, 132, 0), (905, 158, -131, 137, 0)],
      'ungu_s', 892, 876, 'np.minimum(y-(174-.2*(d+24)), 999)')
baris = [(-88, 203, -80, 207, 12, 6, 0), (-104, 209, -74, 217, 12, 21, 0), (-114, 222, -68, 231, 12, 32, 0), (-122, 239, -66, 251, 12, 38, .03), (-132, 263, -68, 282, 11, 42, .07), (-143, 296, -72, 322, 10, 43, .1), (-155, 332, -80, 362, 9, 44, .13), (-168, 372, -90, 404, 7, 44, .17), (-182, 418, -103, 450, 3, 43, .2), (-195, 462, -116, 494, -2, 42, .24)]
lengan(baris, 'ungu_s', 66)
b = np.arange(60)*2*pi/60; q = np.array(baris, float); Q = []
for k in np.linspace(8.35, 9.0, 5): xo, yo, xi, yi, dc, hd, td = [np.interp(k, range(10), q[:, j]) for j in range(7)]; c, s = np.cos(b), np.sin(b); X = (xo+xi)/2+((xo-xi)/2-1.8)*np.sign(c)*np.abs(c)**.92; D = dc+(hd+1.8)*s; Q.append(np.stack([X, D, (yo+yi)/2+(X-(xo+xi)/2)*(yo-yi)/(xo-xi)+td*(D-dc)], 1))
v, f, dt = thick(np.vstack(Q), grid_faces(5, 60), 1.4, lambda v: np.stack([v[:, 0]*0-148, v[:, 0]*0, v[:, 2]], 1)); add('manset_R', 'emas_s', v, f, dt); vv, ff = mirror(v, f); add('manset_L', 'emas_s', vv, ff, dt)
# cloak: lies over both shoulders and hangs behind the arms to the floor
jubah_luar([(162, 39, -18, 50, 14), (172, 46, -24, 56, 14), (182, 62, -34, 66, 14), (192, 90, -46, 74, 14), (202, 112, -56, 81, 15), (214, 122, -64, 88, 16), (240, 128, -70, 94, 18), (300, 124, -72, 98, 18), (400, 120, -74, 104, 18), (478, 122, -78, 112, 18), (586, 138, -84, 126, 18), (700, 154, -90, 140, 18), (800, 166, -94, 150, 18), (905, 176, -98, 158, 18), (930, 178, -98, 160, 18)], 'merah_tua_s', (162, 184, 204, 230, 262, 930), (34, 46, 62, 92, 126, 260), 906, 'y-(162+.10*np.clip(30-d, 0, 50))', 3.2)
# square head, heavy brow, strong nose
def ubah(r): r = r.copy(); y = r[:, 1]; r[:, 4] *= 1+.08*step(108, 128, y)*step(172, 158, y); r[:, 0] += 5*step(76, 60, y)*step(36, 46, y); return r
kepala(ubah, [0, 1.6, 4.0, 6.4, 8.6, 12.0, 14.8, 16.0, 14.4, 9.6, 3.0, 0], [6.8, 5.0, 4.8, 5.8, 7.4, 7.8, 7.0], 'kulit_s', ('o = 2.5*g(y, 88.0, 4.2)', 'o = 3.4*g(y, 88.5, 4.6)'), ('5.6*g(ax, 7.0, 3.0)', '4.6*g(ax, 7.6, 3.0)')); telinga(5, 116, 1.1, 1.2)
H = []; rambut_dasar(np.vstack([spline([(-60, 62), (-38, 67), (-24, 78), (-16, 90), (-13, 102), (-12, 116), (-8, 128), (-2, 126), (-1, 108), (5, 102), (12, 106), (16, 116), (14, 130), (14, 140), (24, 148)], 160), [(80, 148), (80, 40), (-60, 40)]]), 4.0, H, lambda x, d, y: y-(58+.30*(d+42)))
nape('hitam_s', 14, 1.15); add('rambut', 'hitam_s', *join(H))
janggut([(124, 35, -26, -9), (130, 39.5, -40, -7), (137, 41.4, -48, -5), (146, 41.6, -58.5, -6), (157, 40.8, -65.5, -9), (170, 38.8, -68.5, -16), (184, 36.4, -69, -22), (196, 34.4, -68, -28), (205, 32.6, -66.4, -32), (210, 28.0, -64, -36), (212, 14, -60, -44)], 'hitam_s',
        ((92, 124, 150, 7.6), (72, 146, 176, 8.6), (98, 158, 188, 8.2), (50, 158, 196, 8.6), (80, 180, 211, 8.2), (28, 176, 213, 8.4)), ((-6.5, 182, 215, 6.4, -61), (6.5, 182, 215, 6.4, -61)))
# crown: a plain wide band that opens upward into eight broad points
n = 320; ph = np.arange(n)*2*pi/n; c0, s0 = math.cos(rad(9)), math.sin(rad(9)); L_ = []; tri = lambda p: 1-np.abs(((p*8/(2*pi)) % 1)*2-1)
for t in np.linspace(0, 1, 26): h = -6+t*(26+30*tri(ph+pi/8)**.85); w = 1+.0022*np.clip(h, 0, 99); a_, b_ = 40.5*w, 51*w; L_.append(np.stack([GH+a_*np.sin(ph), 2+c0*(-b_*np.cos(ph))+s0*h, 66+s0*(-b_*np.cos(ph))-c0*h], 1))
v, f, dt = thick(np.vstack(L_), grid_faces(26, n), 2.4, lambda v: np.stack([v[:, 0]*0+GH, v[:, 0]*0+2, v[:, 2]], 1)); N_ = 26*n
add('topi', 'emas_s', v, f, dt); besarkan(('rambut', 'topi', 'telinga', 'janggut'))
ikat([(174, .3), (175, 2.4), (182, 3.2), (190, 3.4), (198, 3.4), (204, 3.0), (206, .4)], 'emas_s', [(185, 0)], 'kerah')
ikat([(343, .4), (345, 3.4), (352, 4.6), (378, 4.8), (404, 4.6), (411, 3.4), (413, .4)], 'emas_s', [(354, 0), (402, 0)])
BOBOT = {'kerah': lambda v: {'dada': np.ones(len(v))}}
belah('rompi'); tangan_kaki('kulit_s', 'gelap_s'); bot('hitam_s', 'sol_s', 1.2, kerut=False)
selesai({'kulit_s': (242, 181, 130), 'hitam_s': (62, 50, 46), 'ungu_s': (84, 58, 112), 'merah_tua_s': (138, 44, 50), 'emas_s': (222, 170, 82), 'gelap_s': (70, 50, 48), 'sol_s': (50, 40, 42)})
