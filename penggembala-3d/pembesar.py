"""The man close to the king ("orang dekat raja"), blind at first: a little plump, soft round face, short brown-grey beard, low olive cap, olive robe to the ankles, cream cloth over the left shoulder.
   bash cek/bangun.sh pembesar   ->  pembesar.blend, www/pembesar.glb        Looks and clothes are our invention."""
NAMA = 'pembesar'; KEP = (1.24, 1.14, 17, 101)
import os; SINI_ = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(SINI_, 'alat_orang.py'), encoding='utf8').read()); exec(open(os.path.join(SINI_, 'alat_raja.py'), encoding='utf8').read())
jubah([(168, 33, -20, 46, 13), (178, 38, -25, 52, 13), (187, 49, -31, 59, 13), (197, 68, -39, 66, 13), (207, 83, -46, 72, 12), (221, 88, -56, 78, 10), (245, 88, -70, 82, 6), (275, 89, -83, 83, 3), (310, 91, -95, 82, 0), (345, 93, -103, 80, -4), (372, 93, -105, 78, -6), (382, 90, -103, 76, -6), (414, 90, -102, 76, -6), (424, 95, -104, 79, -4), (478, 104, -106, 89, -2), (586, 118, -110, 104, 0), (700, 130, -114, 114, 0), (800, 139, -118, 122, 0), (890, 145, -121, 127, 0)],
      'zaitun_s', 876, 862, 'np.minimum(y-(180-.2*(d+24)), np.where((d < 5) & (y < 240), np.abs(x)-np.interp(y, [180, 200, 236], [7.5, 6., 0.]), 99))')
lengan([(-84, 203, -78, 207, 12, 6, 0), (-100, 209, -73, 217, 12, 20, 0), (-110, 221, -67, 230, 12, 31, 0), (-118, 238, -66, 250, 12, 37, .03), (-128, 263, -68, 282, 11, 40, .07), (-140, 296, -72, 322, 10, 41, .1), (-152, 332, -79, 362, 9, 42, .13), (-165, 372, -89, 404, 7, 41, .17), (-178, 418, -102, 450, 3, 40, .2), (-189, 458, -114, 490, -2, 38, .24)], 'zaitun_s', 62)
def ubah(r): r = r.copy(); y = r[:, 1]; r[:, 4] *= 1+.07*step(104, 124, y)*step(170, 152, y); r[:, 0] += 5*step(76, 60, y)*step(36, 46, y)+2*step(126, 140, y)*step(170, 162, y); return r
kepala(ubah, [0, .3, 1.0, 2.0, 3.8, 7.6, 11.4, 13.2, 11.6, 6.2, 1.6, 0], [6.4, 4.6, 4.6, 5.8, 7.8, 8.2, 7.2], 'kulit_s', ('5.6*g(ax, 7.0, 3.0)', '4.2*g(ax, 7.8, 3.0)'), ('o += 3.3*g(az, 40, 15)', 'o += 3.2*g(az, 38, 18)'), ('1.6*g(az, 44, 12)*g(y, 125, 6)', '-1.6*g(az, 44, 14)*g(y, 128, 9)'), ('[0, 1.6, 3.0, 1.0, 2.6, 2.4, -1.8, 0, 0]', '[0, 1.2, 1.2, .6, 1.4, 1.2, -.6, 0, 0]')); telinga(5.9, 116, 1.12, 1.2)
H = []; rambut_dasar(np.vstack([spline([(-60, 60), (-36, 66), (-22, 78), (-13, 88), (-10, 98), (-10, 112), (-9.5, 124), (-6, 130), (-1, 126), (-1, 108), (5, 102), (12, 106), (16, 116), (14, 126), (14, 136), (20, 142), (26, 143)], 160), [(80, 143), (80, 40), (-60, 40)]]), 3.0, H, lambda x, d, y: y-(56+.40*(d+42)))
nape('uban_cokelat_s', -2); add('rambut', 'uban_cokelat_s', *join(H))
kubah(20, (4, 74), 0, 42.5, 53.5, [(-4, 1.0), (4, 1.03), (16, 1.03), (25, 1.0), (30, .92), (33, .76), (34.5, .5), (35.2, .22), (35.4, .01)], 'zaitun_t', 'topi')
besarkan(); ikat([(377, .4), (379, 3.2), (386, 4.4), (398, 4.6), (410, 4.4), (417, 3.2), (419, .4)], 'perunggu_s', [(388, 0), (408, 0)])
# cream cloth over his left shoulder: down in front to the thigh, behind to the hips
P_ = [(47, -101, 640), (49, -106, 520), (52, -108, 420), (53, -108, 370), (53, -103, 320), (52, -90, 268), (50, -74, 232), (49, -52, 205), (49, -20, 190), (50, 20, 187), (51, 52, 194), (52, 76, 214), (51, 88, 250), (50, 90, 310), (49, 86, 380), (50, 96, 450), (52, 104, 520)]
p = spline(P_, 150); T_ = np.gradient(p, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; w_ = np.interp(np.linspace(0, 1, 150), [0, .3, .5, .7, 1], [27, 23, 19, 23, 27]); nt = 48; b = np.arange(nt)*2*pi/nt; rr = []; dl = []
for i in range(150):
    s_ = np.sign(np.cos(b))*np.abs(np.cos(b))**.6; x = p[i, 0]+s_*w_[i]; lereng = .52*step(-70, -30, p[i, 1])*step(80, 50, p[i, 1])          # the shoulder slopes down to the outside
    o = np.cross(T_[i], [1., 0, 0]); o = o/np.linalg.norm(o); lp = 1.8*np.cos(s_*8.5+.6)+1.8*np.sign(np.sin(b))*np.abs(np.sin(b))**.7; bulat = -(s_*w_[i])**2*.0042-(s_*w_[i])*.13
    q = p[i]+np.outer(lp+bulat*(1-lereng/.52)+2.2, o*np.sign(o@(p[i]-np.array([50, 0, 400]))+1e-9)); q[:, 0] = x; q[:, 2] += lereng*s_*w_[i]; rr.append(q); dl.append(np.where(np.sin(b) > 0, np.minimum(np.abs(s_-.30), np.abs(s_+.36))*w_[i], 99))
v, f = loft(rr); dt = polos(v); dt[:150*nt, 0] = np.concatenate(dl); add('selendang', 'krem_s', v, f, dt)
BOBOT = {'selendang': lambda v: lama_('tunik', v, 0)}
tangan_kaki('kulit_s', 'krem_s'); bot('kulit_bot_s', 'sol_s', 1.12, kerut=False)
belah('tunik'); pangku('pangku_tunik', 'zaitun_s', 1, lebar=1.04, garis=GARIS_PANGKU)
selesai({'kulit_s': (242, 181, 130), 'uban_cokelat_s': (128, 104, 88), 'zaitun_s': (138, 136, 78), 'zaitun_t': (112, 112, 66), 'krem_s': (243, 217, 188), 'perunggu_s': (184, 128, 74), 'kulit_bot_s': (133, 87, 62), 'sol_s': (104, 64, 48)})
