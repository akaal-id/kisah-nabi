"""The 2D layers for Imam As-Sarakhsi: folds, white hair on the skin, and his faces.   python art_sarakhsi.py  ->  www/art-sarakhsi/
Read from character-sheets/sarakhsi.png: the points below are pixels of that sheet, turned into our units by Fr, Sm, Bl (body) and Hf, Hs (head)."""
import os, json, numpy as np
import art as A
from art import Layer, curve, Image, ImageDraw, ProcessPoolExecutor
A.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'www', 'art-sarakhsi'); os.makedirs(A.OUT, exist_ok=True); A.J.clear(); A.JOBS.clear()
Y = lambda py: 975-(962-py)/.9; YH = lambda py: 101+(Y(py)-101.5)/1.38
Fr = lambda *p: [(707+(x-697.5)/.9, Y(y)) for x, y in p]; Sm = lambda *p: [(1020+(x-1022)/.9, Y(y)) for x, y in p]; Bl = lambda *p: [(1341+(x-1345)/.9, Y(y)) for x, y in p]
Hs = lambda *p: [(1020+((x-1022)/.9-6)/1.38, YH(y)) for x, y in p]
# ---------------------------------------------------------------- coat and sleeves: few long folds, each a line with a pointed shadow
DEPAN = (('ink', ((602, 312), (602, 345), (606, 385), (609, 415)), (.1, 1.0, .6)), ('ink', ((623, 318), (615, 365), (609, 415)), (.1, 1.0, .6)), ('fill', ((603, 346), (609, 374), (617, 350), (609, 414))), ('fill', ((587, 398), (603, 436), (595, 500), (590, 445))),
         ('ink', ((762, 318), (770, 360), (775, 412)), (.1, 1.0, .6)), ('ink', ((782, 310), (781, 350), (775, 412)), (.1, 1.0, .6)), ('fill', ((768, 345), (773, 365), (781, 335), (775, 405))), ('fill', ((797, 393), (780, 447), (787, 506), (793, 450))),
         ('ink', ((626, 510), (615, 600), (604, 740), (600, 856)), (.1, 1.0, .8)), ('fill', ((622, 545), (606, 620), (592, 720), (579, 856), (600, 856), (604, 740), (615, 600))), ('ink', ((758, 520), (770, 640), (781, 760), (783, 856)), (.1, 1.0, .8)), ('fill', ((762, 560), (778, 660), (792, 760), (801, 856), (783, 856), (780, 760), (769, 630))))
SAMPING = (('ink', ((1009, 285), (999, 320), (998, 360), (1000, 415)), (.1, 1.0, .5)), ('ink', ((1020, 320), (1008, 370), (1000, 415)), (.1, 1.0, .5)), ('fill', ((998, 345), (1003, 370), (1014, 340), (1000, 412))), ('ink', ((1067, 312), (1075, 360), (1081, 415)), (.1, 1.0, .5)), ('ink', ((1087, 340), (1084, 380), (1081, 415)), (.1, 1.0, .5)), ('fill', ((1076, 362), (1081, 378), (1087, 345), (1081, 412))), ('fill', ((1073, 443), (1082, 490), (1077, 555), (1074, 500))),
           ('ink', ((1035, 620), (1040, 700), (1045, 762)), (.1, .8, .1)), ('fill', ((1035, 630), (1043, 690), (1045, 756), (1040, 700))), ('ink', ((1103, 530), (1106, 640), (1112, 760), (1115, 856)), (.1, 1.0, .8)), ('fill', ((1104, 560), (1114, 680), (1120, 780), (1127, 856), (1115, 856), (1111, 740))))
BELAKANG = (('ink', ((1258, 312), (1260, 350), (1268, 418)), (.1, 1.0, .6)), ('ink', ((1282, 320), (1274, 370), (1268, 418)), (.1, 1.0, .6)), ('fill', ((1261, 355), (1267, 378), (1277, 350), (1268, 415))), ('ink', ((1420, 320), (1427, 370), (1432, 415)), (.1, 1.0, .6)), ('ink', ((1440, 314), (1439, 350), (1432, 415)), (.1, 1.0, .6)), ('fill', ((1423, 345), (1431, 365), (1438, 350), (1432, 412))), ('fill', ((1248, 405), (1265, 442), (1255, 502), (1249, 450))), ('fill', ((1455, 403), (1437, 448), (1446, 535), (1452, 470))),
            ('ink', ((1303, 510), (1301, 620), (1297, 740), (1297, 862)), (.1, 1.0, .8)), ('fill', ((1300, 560), (1290, 660), (1280, 760), (1272, 862), (1297, 862), (1300, 640))), ('ink', ((1418, 545), (1428, 660), (1436, 780), (1438, 858)), (.1, 1.0, .8)), ('fill', ((1424, 610), (1440, 720), (1452, 858), (1438, 858), (1430, 690))), ('ink', ((1238, 670), (1233, 780), (1231, 856)), (.1, 1.0, .8)), ('fill', ((1236, 690), (1226, 770), (1219, 856), (1231, 856))))
def pasang(l, isi, ubah):
    for o in isi: l.ink(ubah(*o[1]), o[2]) if o[0] == 'ink' else l.fill(ubah(*o[1]))
    return l
pasang(Layer('rompi', 'front', (540, 165, 875, 880), 5), DEPAN, Fr); pasang(Layer('rompi', 'side', (870, 165, 1175, 880), 5), SAMPING, Sm); pasang(Layer('rompi', 'back', (1175, 165, 1510, 880), 5), BELAKANG, Bl)
for n, m in (('lengan_R', -1), ('lengan_L', 1)):
    x0 = 707-215 if m < 0 else 707+55; pasang(Layer(n, 'front', (x0, 200, x0+160, 545), 5), DEPAN[:8], Fr); pasang(Layer(n, 'side', (945, 200, 1110, 545), 5), SAMPING[6:7], Sm); x0 = 1341+55 if m < 0 else 1341-215; pasang(Layer(n, 'back', (x0, 200, x0+160, 545), 5), BELAKANG[:8], Bl)
t = Layer('tunik', 'front', (570, 180, 845, 910), 5); t.ink(Fr((674, 468), (673, 600), (672, 748)), (.9, .9, .1)).ink(Fr((716, 468), (717, 490), (717, 515)), (1, .8, .1)).fill(Fr((714, 466), (720, 466), (717, 492))).ink(Fr((690, 427), (705, 423.5), (719, 420)), (.6, .8, .1)).ink(Fr((598, 846), (598, 870), (599, 898)), (.6, .8, .8)).ink(Fr((780, 846), (780, 870), (780, 898)), (.6, .8, .8))
t = Layer('tunik', 'side', (890, 500, 1140, 910), 5); t.ink(Sm((929, 760), (929, 830), (930, 898)), (.1, .8, .8))
t = Layer('tunik', 'back', (1205, 500, 1477, 910), 5); t.ink(Bl((1264, 840), (1264, 870), (1264, 900)), (.8, .8, .8)).ink(Bl((1427, 840), (1427, 870), (1427, 900)), (.8, .8, .8))
# ---------------------------------------------------------------- white hair on the skin: cheeks down to the beard, free place for the mouth
M = 710.2; f = Layer('kepala', 'front', (660, 60, 760, 260), 14)
kiri = [(-36.5, 84), (-33.4, 90), (-33.0, 101), (-31.8, 112), (-30.2, 121), (-28.8, 127.6), (-26.8, 125.2), (-24.6, 129.6), (-22.4, 126.6), (-20, 130), (-13.4, 130), (-12.4, 134.6), (-9.8, 138.6), (-7.0, 142.2), (-5.8, 139.8), (-1.6, 140.6), (0, 140.4)]
f.fill([(655, 84)]+[(M+x, y) for x, y in kiri]+[(M-x, y) for x, y in kiri[::-1]]+[(766, 84), (766, 158), (655, 158)], 2)
s = Layer('kepala', 'side', (950, 60, 1050, 215), 14)
s.fill(Hs((1003, 150), (1001, 180), (1005, 190), (999, 200), (996.5, 207), (992, 202), (989.5, 212), (985, 207), (980, 211), (968, 214))+[(1020-46, 138), (1020-50, 141), (1020-60, 142), (1020-68, 142), (1020-68, 158), (1020-26, 158), (1020-18, 150), (1020-9, 140), (1020-8, 100)], 2)
s = Layer('telinga', 'side', (1000, 92, 1036, 136), 16); s.ink(Hs((1018.5, 188), (1020, 183), (1024.5, 180), (1029.5, 182.5), (1031.5, 188)), (.2, .8, .2)).ink(Hs((1023.5, 185.5), (1027, 189), (1026.5, 195.5), (1021, 201)), (.5, .8, .3)).ink(Hs((1023.5, 185.5), (1021.5, 191), (1023.5, 195.5), (1021, 201)), (.3, .6, .3)).fill(Hs((1023.5, 185.5), (1027, 189), (1026.5, 195.5), (1021, 201), (1023.5, 195.5), (1021.5, 191)), 1, True)
# ---------------------------------------------------------------- his faces. One line each
#  mata: buka, merem, ketawa, kedip   atas/bawah: lids move (+ = down)   luar_mata: outer end of the lid down   lihat: iris moved   alis: brow up   dalam/luar: inner/outer end of the brow down   rapat: brows closer   alis_kiri: extra lift of his left brow
#  mulut: tutup, ketawa, o   sudut: corners down (- = up)   tengah: middle down   lebar: half width   geser: mouth sideways   kantung: heavier bags under the eyes
FACES = {
 'calm': {}, 'baca': dict(atas=3.0, luar_mata=.6, lihat=(0, 2.4)), 'tenang': dict(atas=1.5, luar_mata=.5, bawah=-.5, alis=-.4, sudut=-.7, tengah=.3), 'lelah': dict(atas=2.9, luar_mata=1.0, lihat=(0, 1.3), alis=-.8, dalam=-2.4, luar=2.2, sudut=1.0, tengah=-.4, kantung=1),
 'lirih': dict(atas=1.7, luar_mata=1.5, lihat=(0, 1.7), dalam=-5.0, luar=3.0, sudut=1.6, tengah=-1.0, lebar=5.6, kantung=.5), 'senyum': dict(bawah=-.9, atas=.6, alis=.6, sudut=-1.4, tengah=.5, lebar=7.4, pipi=1), 'ketawa': dict(mata='ketawa', alis=1.6, mulut='ketawa'),
 'sedih': dict(atas=1.3, luar_mata=1.6, lihat=(0, 1.4), dalam=-4.0, luar=2.4, sudut=1.6, tengah=-.8), 'kaget': dict(atas=-1.8, bawah=.6, alis=3.4, mulut='o'),
 'marah': dict(atas=1.2, bawah=-.5, dalam=4.4, luar=-1.6, rapat=1.6, sudut=1.4, tengah=-.6), 'mikir': dict(atas=.8, lihat=(2.0, -1.2), alis_kiri=2.8, sudut=.4, tengah=-.4, lebar=5.2, geser=1.6), 'kedip': dict(mata='kedip', alis_kiri=1.4, sudut=-1.4, tengah=.5, lebar=7.4, pipi=1)}
for n in ('calm', 'baca', 'tenang', 'lelah', 'lirih', 'senyum', 'sedih', 'kaget', 'marah', 'mikir'): FACES[n+'_merem'] = {**FACES[n], 'mata': 'merem'}
def face(name='calm', R=44):
    E = FACES[name]; e = lambda k, d=0.: E.get(k, d); x0, y0, x1, y1 = 668, 70, 752, 152; w, h = (x1-x0)*R, (y1-y0)*R; INK, GARIS, ALIS, PUTIH, IRIS = (62, 38, 34), (150, 92, 66), (234, 220, 208), (243, 229, 213), (56, 37, 37)
    lay = Image.new('RGBA', (w, h), INK+(0,)); d = ImageDraw.Draw(lay); P = lambda p: [((x-x0)*R, (y-y0)*R) for x, y in p]
    def line(p, wd, c=INK):
        k = curve(p, 60); L = np.r_[0, np.cumsum(np.hypot(*np.diff(k, axis=0).T))]; W = np.interp(L/L[-1], np.linspace(0, 1, len(wd)), wd)
        for (x, y), r in zip(P(k), W*R/2): d.ellipse([x-r, y-r, x+r, y+r], fill=c+(255,))
    line([(M-12.4, 77.4-e('alis')*.4), (M, 75.9-e('alis')*.4), (M+13.2, 77.5-e('alis')*.4)], (.1, .7, .1), GARIS)
    for m in (-1, 1):
        q = lambda *p: [(M+m*x, y) for x, y in p]; kind = {'kedip': 'ketawa' if m < 0 else 'buka'}.get(e('mata', 'buka'), e('mata', 'buka')); ta, tb, lu = e('atas'), e('bawah'), e('luar_mata')
        if kind == 'buka':
            T = lambda x, y, k: (x, y+k*(ta+lu*np.clip((x-11)/14, 0, 1))); top = [(25.8, 104.8), T(23.4, 100.5, .8), T(18.8, 97.2, 1), T(14.4, 96.9, 1), T(11.2, 99.9, .8), (10.4, 102.4)]; bot = [(10.4, 102.4), (12.2, 105.2+tb*.7), (16.2, 106.6+tb), (22.0, 106.1+tb), (25.8, 104.8)]
            mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).polygon(P(np.vstack([curve(q(*top), 30), curve(q(*bot), 30)])), fill=255); eye = Image.new('RGBA', (w, h), PUTIH+(255,)); ed = ImageDraw.Draw(eye); lx, ly = e('lihat', (0, 0)); ix, iy = M+m*16.2+lx, 101.7+ly
            ov = lambda x, y, a, b, c: ed.ellipse([(x-a-x0)*R, (y-b-y0)*R, (x+a-x0)*R, (y+b-y0)*R], fill=c+(255,)); ov(ix, iy, 3.95, 5.1, IRIS); ov(ix+1.2, iy-2.0, 1.1, 1.45, (250, 242, 232)); lay.paste(eye, (0, 0), mask); d = ImageDraw.Draw(lay)
            line(q(*top[:-1]), (.7, 1.3, 1.75, 1.8, .9)); line(q((23.0, 95.6+ta*.6), (17.4, 93.2+ta*.6), (12.2, 95.4+ta*.6)), (.1, .7, .1), GARIS)
        elif kind == 'merem': line(q((25.8, 103.6), (20.4, 106.2), (15.4, 106.0), (10.8, 103.6)), (.6, 1.5, 1.5, .6)); line(q((23.0, 97.4), (17.4, 95.6), (12.2, 97.4)), (.1, .6, .1), GARIS)
        else: line(q((26.0, 105.0), (21.6, 100.8), (16.2, 100.0), (10.8, 104.2)), (.7, 1.6, 1.7, .7))
        kt = e('kantung'); line(q((23.0, 110.2), (18.0, 111.9+kt*.5), (12.8, 109.6)), (.1, .75+kt*.35, .1), GARIS)
        if kt >= 1: line(q((22.0, 113.4), (17.4, 114.8), (13.4, 113.2)), (.1, .55, .1), GARIS)
        line(q((28.2, 104.7), (31.2, 103.8)), (.7, .2), GARIS); line(q((27.6, 109.8), (31.2, 106.8)), (.2, .7), GARIS)
        if e('pipi'): line(q((14.0, 114.0), (19.0, 112.9), (24.0, 114.2)), (.1, .6, .1), GARIS)
        up = e('alis')+(e('alis_kiri') if m > 0 else 0); G_ = lambda p: (p[0]-e('rapat')*(1-(p[0]-7)/26), p[1]-up+e('dalam')*(1-(p[0]-7)/26)+e('luar')*(p[0]-7)/26); bw = lambda *p: q(*[G_(k) for k in p])
        ua, ub = bw((7.5, 89.0), (8.4, 86.0), (14.0, 83.3), (22.0, 83.4), (28.6, 86.6), (31.6, 90.8), (33.0, 95.8)), bw((33.0, 95.8), (30.6, 93.2), (24.0, 90.4), (14.4, 89.4), (7.5, 89.0)); d.polygon(P(np.vstack([curve(ua, 20), curve(ub, 20)])), fill=ALIS+(255,)); line(ua, (.5, .62, .6, .4), (112, 78, 66)); line(ub, (.4, .6, .55), (112, 78, 66)); line(bw((26.4, 86.4), (29.4, 88.8), (31.8, 91.4)), (.1, .6, .2), (92, 60, 52)); line(bw((26.4, 91.6), (29.4, 91.8), (31.6, 93.6)), (.1, .5, .1), (92, 60, 52))
        line(q((8.0, 113.9), (8.8, 116.6), (7.4, 118.8), (4.8, 118.9)), (.1, .7, .75, .1), (112, 66, 50))
    line([(M-3.8, 119.6), (M, 121.0), (M+3.8, 119.6)], (.1, .8, .1), (112, 66, 50)); line([(M+4.6, 104.4), (M+5.2, 108), (M+5.4, 111)], (.1, .6, .1), GARIS); mt = e('mulut', 'tutup'); X = M+e('geser')
    if mt == 'tutup': b, c, t = e('lebar', 6.6), e('sudut'), e('tengah'); line([(X-b, 136.6+c), (X-b*.4, 137.7+c*.2+t), (X+b*.4, 137.7+c*.2+t), (X+b, 136.6+c)], (.4, .95, .95, .4), (92, 54, 46))
    else:
        a, b, cy = (4.4, 4.4, 138.6) if mt == 'o' else (9.0, 5.6, 136.2); k = np.linspace(0, 2*np.pi, 90); sh = [(X+a*np.cos(t), cy+b*np.sin(t)*(1 if mt == 'o' or np.sin(t) > 0 else .22)) for t in k]; d.polygon(P(sh), fill=(104, 44, 42, 255)); mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).polygon(P(sh), fill=255); t_ = lay.copy(); td = ImageDraw.Draw(t_); td.ellipse([(X-a*.7-x0)*R, (cy+b*.45-y0)*R, (X+a*.7-x0)*R, (cy+b*1.6-y0)*R], fill=(200, 108, 94, 255)); lay.paste(t_, (0, 0), mk); d = ImageDraw.Draw(lay); line(sh[::6]+[sh[0]], (.8, .8), (92, 54, 46))
    im = lay.convert('RGBa').resize((w//2, h//2), Image.LANCZOS); Image.frombytes('RGBA', im.size, im.tobytes()).save(os.path.join(A.OUT, 'face_%s.png' % name), compress_level=2)
def work(i): face(list(FACES)[-1-i]) if i < 0 else A.JOBS[i].save()
if __name__ == '__main__':
    with ProcessPoolExecutor(6) as ex: list(ex.map(work, [-1-i for i in range(len(FACES))]+list(range(len(A.JOBS)))))
    for l in A.JOBS: l.rect()
    r = [668-707, 70, 84, 82]; A.J['kepala']['face'] = {'file': 'face_calm.png', 'rect': r}; A.J['muka'] = {n: {'file': 'face_%s.png' % n, 'rect': r} for n in FACES}; json.dump(A.J, open(os.path.join(A.OUT, 'art.json'), 'w'), indent=1); print('ART', len(A.JOBS)+len(FACES), 'pictures')
