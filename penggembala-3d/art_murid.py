"""The 2D layers for the three students: folds, beards and faces, read from character-sheets/murid_1..3.png.   python art_murid.py [murid_1 ...]  ->  www/art-murid_N/
One block of numbers per person in ORANG: folds and beards in pixels of the sheet, the face in head units (x from the middle outward, y down; eyes at about 101)."""
import os, sys, json, numpy as np
import art as A
from art import Layer, curve, Image, ImageDraw, ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); M = 710.2; I, L = 'ink', 'fill'; w1, w2 = (.1, 1.0, .6), (.1, 1.0, .8)
ORANG = {
 'murid_1': dict(u=.93, cx=(687, 1005, 1346), kep=(1.0, 1.15, 9, 91), terbuka=1,
  depan=((I, ((606, 282), (608, 320), (616, 378)), w1), (I, ((625, 288), (620, 330), (616, 378)), w1), (L, ((608, 318), (615, 338), (623, 312), (616, 375))), (L, ((599, 360), (614, 412), (607, 478), (602, 420))), (I, ((748, 288), (752, 330), (754, 372)), w1), (I, ((765, 282), (763, 320), (754, 372)), w1), (L, ((751, 318), (756, 338), (763, 316), (755, 368))), (L, ((772, 370), (758, 412), (763, 482), (769, 430))),
         (I, ((629, 490), (622, 580), (611, 680), (609, 760)), w2), (L, ((627, 520), (614, 610), (604, 690), (598, 760), (609, 760), (612, 680), (621, 590))), (I, ((745, 492), (752, 590), (762, 690), (765, 760)), w2), (L, ((747, 530), (762, 620), (772, 700), (778, 760), (765, 760), (761, 680), (752, 590)))),
  samping=((I, ((1030, 560), (1035, 660), (1037, 760)), w2), (L, ((1030, 570), (1045, 680), (1058, 760), (1037, 760), (1036, 660)))),
  tunik=((I, ((672, 435), (672, 600), (675, 815)), (.8, .8, .1)), (I, ((702, 435), (702, 490), (702, 537)), (.8, .7, .1)), (I, ((610, 750), (611, 790), (611, 850)), (.6, .7, .7)), (I, ((762, 750), (762, 790), (762, 850)), (.6, .7, .7))),
  jenggot=[(-40, 112), (-34.5, 125), (-33.5, 150), (-31, 165), (-27, 177), (-25, 184), (-22, 183), (-19, 190), (-16, 189), (-13.5, 195), (-10.5, 192), (-8, 196), (-5, 193), (-4.2, 187.5), (-6.4, 185.6), (-5, 184), (0, 184.4)], kumis=[(0, 170.8), (-5, 169.4), (-10, 171), (-14.4, 175), (-17.6, 181), (-17.6, 187), (-14, 184), (-11.6, 178.4), (-7, 175.4), (0, 174.8)],
  jenggot_s=[(1008, 110), (1001, 138), (1001, 160), (999, 176), (994, 184), (991, 183), (984, 191), (981, 189), (977, 195), (971, 196), (966, 196), (962, 190), (955, 187), (955, 212), (972, 211), (990, 203), (1003, 192), (1008, 175)], kumis_s=[(955, 169), (965, 170), (972, 174), (977, 181), (977, 188), (973, 184), (968, 177.6), (960, 175), (955, 175)],
  mata=(28.6, 9.8, 97.0, 104.8), iris=(19.0, 100.9, 4.1, 4.0), alis=[(6.8, 91.4), (8.0, 90.2), (16, 89.0), (25, 89.4), (34, 95.0)], alis2=[(34, 95.0), (24, 93.6), (15, 93.4), (6.8, 94.0)], warna_alis=(58, 45, 41), kelopak=(94.6, .6), kantung=(107.6, .5), hidung=[(7.4, 121.4), (5.4, 123.7), (2.2, 124.2)], punggung=[(1.6, 102.5), (2.3, 111), (2.6, 118)], mulut=(10.4, 136.5, 136.8), bibir=0),
 'murid_2': dict(u=.9, cx=(680, 988, 1336), kep=(1.25, 1.2, 17, 100.6), terbuka=0,
  depan=((I, ((573, 318), (580, 355), (588, 395)), w1), (I, ((594, 318), (590, 350), (588, 395)), w1), (L, ((575, 335), (585, 358), (592, 335), (588, 392))), (L, ((560, 388), (584, 432), (570, 505), (567, 440))), (I, ((760, 316), (762, 360), (764, 400)), w1), (I, ((781, 320), (772, 350), (764, 400)), w1), (L, ((762, 345), (768, 355), (778, 332), (765, 390))), (L, ((796, 390), (768, 440), (784, 520), (787, 450))),
         (I, ((609, 470), (598, 600), (590, 700), (588, 800)), w2), (L, ((602, 550), (590, 640), (580, 720), (571, 800), (588, 800), (591, 690), (598, 600))), (I, ((634, 470), (631, 520), (631, 553)), (.8, .7, .1)), (I, ((631, 605), (630, 700), (630, 800)), (.1, .8, .8)), (I, ((737, 468), (746, 520), (752, 585)), (.8, .8, .1)), (L, ((737, 470), (743, 480), (752, 575), (745, 520))), (I, ((762, 618), (770, 700), (774, 800)), w2), (L, ((764, 630), (778, 710), (790, 800), (774, 800), (770, 700))),
         (I, ((722, 243), (700, 292), (655, 352), (620, 421)), (1, 1.1, 1)), (I, ((683, 281), (650, 322), (615, 372), (596, 421)), (1, 1.1, 1)), (I, ((636, 246), (644, 272), (664, 304)), (1, 1, .9))),
  samping=((I, ((938, 470), (930, 600), (929, 800)), (.5, .9, .9)), (L, ((936, 490), (928, 620), (919, 800), (929, 800), (931, 620))), (I, ((1058, 628), (1066, 710), (1070, 800)), w2), (L, ((1059, 645), (1075, 720), (1088, 800), (1070, 800), (1066, 710)))),
  tunik=(), jenggot=[(-48, 146), (-41, 160), (-40, 178), (-39.5, 195), (-39, 208), (-36.4, 213), (-34.6, 212.6), (-31.5, 219), (-29, 218.4), (-24.6, 224), (-21.6, 223), (-16, 228), (-12, 226), (-6, 229), (0, 225.6)], kumis=None,
  jenggot_s=[(1000, 140), (990, 165), (993, 185), (992, 200), (990, 208), (986.6, 211), (985, 217), (980.6, 218), (977, 223), (972, 223), (966, 227), (958, 226), (950, 228), (940, 225), (940, 243), (962, 243), (980, 238), (994, 228), (1000, 215), (1002, 190)], kumis_s=None,
  mata=(25.8, 10.6, 94.2, 105.4), iris=(16.4, 99.9, 3.8, 5.2), alis=[(6.4, 86.6), (7.8, 81.2), (14, 78.6), (22, 79.8), (28, 84), (32.2, 92.8)], alis2=[(32.2, 92.8), (25, 88), (18, 86.9), (6.4, 87.2)], warna_alis=(84, 60, 48), kelopak=None, kantung=(108.4, .45), hidung=[(7.6, 115.2), (8.0, 118.4), (6.4, 120.6), (2.8, 120.2)], punggung=None, mulut=(15, 126.6, 129.8), bibir=136),
 'murid_3': dict(u=.94, cx=(684.5, 990, 1345), kep=(1.12, 1.02, 20, 114.4), terbuka=0,
  depan=((I, ((610, 300), (619, 340), (628, 378)), w1), (I, ((628, 290), (629, 330), (629, 380)), w1), (L, ((614, 315), (623, 342), (628, 318), (629, 376))), (I, ((584, 384), (600, 379), (614, 392)), (.1, .8, .1)), (I, ((742, 290), (741, 330), (739, 378)), w1), (I, ((757, 310), (750, 345), (740, 380)), w1), (L, ((742, 318), (746, 342), (754, 318), (740, 376))), (I, ((784, 384), (768, 379), (755, 392)), (.1, .8, .1)),
         (I, ((623, 580), (619, 650), (616, 730)), w2), (L, ((622, 590), (608, 660), (598, 730), (616, 730), (619, 650))), (I, ((751, 603), (757, 660), (760, 730)), w2), (L, ((752, 610), (764, 680), (770, 730), (760, 730))), (I, ((656, 239), (664, 245), (673, 249)), (.6, .8, .1)), (I, ((714, 239), (706, 245), (697, 249)), (.6, .8, .1))),
  samping=((I, ((995, 613), (998, 660), (1000, 730)), w2), (L, ((996, 625), (1005, 690), (1012, 730), (999, 730)))), tunik=(), jenggot=None, kumis=None, jenggot_s=None, kumis_s=None,
  mata=(29.0, 11.4, 92.2, 109.2), iris=(18.7, 101.4, 4.6, 7.0), alis=[(9.8, 82.0), (11.6, 78.6), (21, 76.8), (28, 79.8), (33.8, 88.6)], alis2=[(33.8, 88.6), (27, 83.8), (20, 81.4), (9.8, 82.6)], warna_alis=(60, 48, 44), kelopak=(88.6, .5), kantung=(114.6, .35), hidung=[(2.6, 119.4), (3.4, 120.4), (4.4, 120.2)], punggung=None, mulut=(11, 134.6, 136.9), bibir=0)}
ORANG['amir'] = {**ORANG['murid_1'], 'u': .9, 'cx': (670, 1002, 1340), 'kep': (1.2, 1.2, 8, 88), 'terbuka': 0, 'jenggot': None, 'jenggot_s': None, 'kumis': None, 'kumis_s': None, 'tunik': (), 'depan': tuple((o[0], tuple((x-17, y+20) for x, y in o[1]), *o[2:]) for o in ORANG['murid_1']['depan']), 'samping': (), 'penuh': 1}                    # only seen from behind
ORANG['murid_3']['penuh'] = 1; import orang_raja; ORANG.update(orang_raja.buat(ORANG))
FACES = {'calm': {}, 'baca': dict(turun=.34, lihat=(0, 2.6)), 'tenang': dict(turun=.14, alis=-.4), 'lelah': dict(turun=.34, dalam=-1.6, luar=1.6, sudut=1.2, tengah=-.6, kantung=.4), 'lirih': dict(turun=.18, luar_mata=1.4, lihat=(0, 1.4), dalam=-4, luar=2.4, sudut=2.2, tengah=-1.4), 'senyum': dict(turun=.05, naik=.12, alis=.6, sudut=-1.6, tengah=.8), 'ketawa': dict(mata='ketawa', alis=1.6, mulut='ketawa'),
 'sedih': dict(turun=.16, luar_mata=1.8, lihat=(0, 1.8), dalam=-4.6, luar=2.6, sudut=2.8, tengah=-1.8), 'kaget': dict(turun=-.16, naik=-.06, alis=3.6, mulut='o'), 'marah': dict(turun=.14, naik=.06, dalam=4.6, luar=-1.6, rapat=1.6, sudut=2.0, tengah=-1.0), 'mikir': dict(turun=.10, lihat=(2.2, -1.4), alis_kiri=2.8, sudut=.6, tengah=-.6, sempit=.75, geser=2), 'kedip': dict(mata='kedip', alis_kiri=1.4, sudut=-1.6, tengah=.8)}
FACES['buta'] = dict(turun=.10, iris=(196, 190, 184), alis=.6, tengah=-.2)                    # blind: clouded eyes
for n in ('calm', 'buta', 'baca', 'tenang', 'lelah', 'lirih', 'senyum', 'sedih', 'kaget', 'marah', 'mikir'): FACES[n+'_merem'] = {**FACES[n], 'mata': 'merem'}
def lapisan(nama):
    O = ORANG[nama]; u = O['u']; a, b, c = O['cx']; kx, ky, od, e = O['kep']; A.OUT = os.path.join(HERE, 'www', 'art-'+nama); os.makedirs(A.OUT, exist_ok=True); A.J.clear(); A.JOBS.clear(); Y = lambda p: 975-(962-p)/u; YH = lambda p: 101+(Y(p)-e)/ky
    Fr = lambda P: [(707+(x-a)/u, Y(y)) for x, y in P]; Sm = lambda P: [(1020+(x-b)/u, Y(y)) for x, y in P]; Bl = lambda P: [(1341+(2*a-x-a)/u, Y(y)) for x, y in P]; Hs = lambda P: [(1020+((x-b)/u-od)/kx, YH(y)) for x, y in P]
    def pasang(l, isi, f):
        for o in isi: l.ink(f(o[1]), o[2]) if o[0] == I else l.fill(f(o[1]))
    K = 'rompi' if O['terbuka'] else 'tunik'; D_ = O['depan']
    pasang(Layer(K, 'front', (530, 165, 884, 910), 5), D_, Fr); pasang(Layer(K, 'side', (880, 165, 1170, 910), 5), O['samping'], Sm); pasang(Layer(K, 'back', (1164, 165, 1518, 910), 5), D_[:12] if O['terbuka'] or O.get('penuh') else D_[:10]+D_[14:16], Bl)
    if O['tunik']: pasang(Layer('tunik', 'front', (590, 165, 824, 910), 5), O['tunik'], Fr)
    for n, m in (('lengan_R', -1), ('lengan_L', 1)): x0 = 707-215 if m < 0 else 707+50; pasang(Layer(n, 'front', (x0, 200, x0+165, 520), 5), D_[:8], Fr); x0 = 1341+50 if m < 0 else 1341-215; pasang(Layer(n, 'back', (x0, 200, x0+165, 520), 5), D_[:8], Bl)
    f = Layer('kepala', 'front', (660, 60, 760, 260), 14); s = Layer('kepala', 'side', (950, 60, 1050, 215), 14)
    for q, tutup in ((O['jenggot'], [(45, 60), (45, 166), (-45, 166), (-45, 60)]), (O['kumis'], [])):
        if q: k = [(x/(u*kx), YH(y)) for x, y in q]; r = [(-x, y) for x, y in k[::-1]]; f.fill([(M+x, y) for x, y in k+r+[(p[0], min(p[1], 166)) for p in tutup if p[1] > 100 or 1]], 2)
    for q in (O['jenggot_s'], O['kumis_s']):
        if q: s.fill(Hs(q), 2)
    t = Layer('telinga', 'side', (1000, 92, 1048, 140), 16); ex, ey = {'murid_1': (4, 116.5), 'murid_2': (5.9, 116), 'murid_3': (8.7, 116.8), 'amir': (4, 116)}.get(nama) or O['kuping']; z = lambda *p: [(1020+ex+x, ey+y) for x, y in p]
    t.ink(z((-5.4, -4), (-3.6, -8.6), (.8, -10.6), (5.0, -8.0), (6.4, -3)), (.2, .85, .2)).ink(z((-.6, -5), (2.0, -1), (1.4, 4.6), (-3.4, 9.4)), (.5, .8, .3)).fill(z((-.6, -5), (2.0, -1), (1.4, 4.6), (-3.4, 9.4), (-1.4, 4.4), (-2.6, .4)), 1, True)
def wajah(nama, name, R=44):
    O = ORANG[nama]; E = FACES[name]; e = lambda k, d=0.: E.get(k, d); x0, y0, x1, y1 = 668, 70, 752, 152; w, h = (x1-x0)*R, (y1-y0)*R; INK, GARIS, PUTIH, IRIS = (58, 38, 33), (176, 112, 80), (246, 231, 216), E.get('iris') or O.get('warna_iris', (62, 43, 38))
    lay = Image.new('RGBA', (w, h), INK+(0,)); d = ImageDraw.Draw(lay); P = lambda p: [((x-x0)*R, (y-y0)*R) for x, y in p]
    def line(p, wd, c=INK):
        k = curve(p, 60); L_ = np.r_[0, np.cumsum(np.hypot(*np.diff(k, axis=0).T))]; W = np.interp(L_/L_[-1], np.linspace(0, 1, len(wd)), wd)
        for (x, y), r in zip(P(k), W*R/2): d.ellipse([x-r, y-r, x+r, y+r], fill=c+(255,))
    ox, ix, yt, yb = O['mata']; icx, icy, rx, ry = O['iris']; H_ = yb-yt; ex = lambda x: ix+(x-10.4)/15.4*(ox-ix); ey = lambda y: yt+(y-96.9)/9.7*H_
    for m in (-1, 1):
        q = lambda *p: [(M+m*x, y) for x, y in p]; kind = {'kedip': 'ketawa' if m < 0 else 'buka'}.get(e('mata', 'buka'), e('mata', 'buka')); ta, tb, lu = e('turun')*H_, -e('naik')*H_, e('luar_mata')
        if kind == 'buka':
            T = lambda x, y, k: (ex(x), ey(y)+k*(ta+lu*np.clip((x-11)/14, 0, 1))); B = lambda x, y, k: (ex(x), ey(y)+k*tb); top = [(ox, ey(104.6)), T(23.4, 100.4, .8), T(18.8, 97.1, 1), T(14.4, 96.9, 1), T(11.2, 99.9, .8), (ix, ey(102.4))]; bot = [(ix, ey(102.4)), B(12.2, 105.2, .7), B(16.2, 106.6, 1), B(22, 106.1, 1), (ox, ey(104.6))]
            mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).polygon(P(np.vstack([curve(q(*top), 30), curve(q(*bot), 30)])), fill=255); eye = Image.new('RGBA', (w, h), PUTIH+(255,)); ed = ImageDraw.Draw(eye); lx, ly = e('lihat', (0, 0)); cx, cy = M+m*icx+lx, icy+ly
            ov = lambda x, y, a, b, c: ed.ellipse([(x-a-x0)*R, (y-b-y0)*R, (x+a-x0)*R, (y+b-y0)*R], fill=c+(255,)); ov(cx, cy, rx, ry, IRIS); ov(cx+rx*.3, cy-ry*.38, rx*.27, ry*.27, (250, 242, 232)); lay.paste(eye, (0, 0), mask); d = ImageDraw.Draw(lay); line(q(*top[:-1]), (.7, 1.25, 1.6, 1.6, .8))
        elif kind == 'merem': yy = yb-H_*.12; line(q((ox, yy-2), (ex(20.4), yy+.4), (ex(15.4), yy+.2), (ix+.4, yy-2)), (.6, 1.45, 1.45, .6))
        else: yy = yb-H_*.15; line(q((ox, yy), (ex(21.6), yy-4.2), (ex(16.2), yy-5), (ix+.4, yy-.8)), (.7, 1.5, 1.6, .7))
        if O['kelopak'] and kind == 'buka': y, k = O['kelopak']; line(q((ex(22.4), y+2+ta*.5), (ex(17.2), y+ta*.5), (ex(12.4), y+1.8+ta*.5)), (.1, k, .1), GARIS)
        if O['kantung']: y, k = O['kantung']; line(q((ex(22), y), (ex(17.6), y+.8), (ex(13.4), y)), (.1, k+e('kantung'), .1), GARIS)
        up = e('alis')+(e('alis_kiri') if m > 0 else 0); G_ = lambda p: (p[0]-e('rapat')*(1-(p[0]-7)/26), p[1]-up+e('dalam')*(1-(p[0]-7)/26)+e('luar')*(p[0]-7)/26); d.polygon(P(np.vstack([curve(q(*[G_(k) for k in O['alis']]), 20), curve(q(*[G_(k) for k in O['alis2']]), 20)])), fill=O['warna_alis']+(255,))
        line(q(*O['hidung']), (.1, .8, .8, .2), (120, 70, 52))
    if O['punggung']: line([(M+x, y) for x, y in O['punggung']], (.1, .6, .2), GARIS)
    b, c, t = O['mulut']; mt = e('mulut', 'tutup'); X = M+e('geser'); b *= e('sempit', 1.)
    if mt == 'tutup': line([(X-b, c+e('sudut')), (X-b*.45, t-(t-c)*.2+e('sudut')*.2+e('tengah')*.8), (X, t+e('tengah')), (X+b*.45, t-(t-c)*.2+e('sudut')*.2+e('tengah')*.8), (X+b, c+e('sudut'))], (.5, .95, 1.0, .95, .5), (88, 50, 42))
    else:
        a, bb, cy = (4.6, 5, t+.6) if mt == 'o' else (b*.92, 6.6, t-1.6); k = np.linspace(0, 2*np.pi, 90); sh = [(X+a*np.cos(q), cy+bb*np.sin(q)*(1 if mt == 'o' or np.sin(q) > 0 else .16)) for q in k]; mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).polygon(P(sh), fill=255); t_ = Image.new('RGBA', (w, h), (104, 44, 42, 255)); td = ImageDraw.Draw(t_)
        if mt != 'o': td.rectangle([(X-a-x0)*R, (cy-3-y0)*R, (X+a-x0)*R, (cy+1.5-y0)*R], fill=(247, 236, 222, 255))
        td.ellipse([(X-a*.62-x0)*R, (cy+bb*.5-y0)*R, (X+a*.62-x0)*R, (cy+bb*1.7-y0)*R], fill=(200, 108, 94, 255)); lay.paste(t_, (0, 0), mk); d = ImageDraw.Draw(lay); line(sh[::6]+[sh[0]], (.8, .8), (88, 50, 42))
    if O['bibir'] and mt == 'tutup': line([(M-4, O['bibir']), (M, O['bibir']+.8), (M+4, O['bibir'])], (.1, .7, .1), GARIS)
    im = lay.convert('RGBa').resize((w//2, h//2), Image.LANCZOS); Image.frombytes('RGBA', im.size, im.tobytes()).save(os.path.join(HERE, 'www', 'art-'+nama, 'face_%s.png' % name), compress_level=2)
def kerja(t):
    nama, i = t
    if isinstance(i, str): wajah(nama, i)
    else: lapisan(nama); A.JOBS[i].save()
if __name__ == '__main__':
    N = [n for n in sys.argv[1:] if n in ORANG] or list(ORANG); T = []
    for n in N: lapisan(n); T += [(n, k) for k in FACES]+[(n, i) for i in range(len(A.JOBS))]
    with ProcessPoolExecutor(8) as ex: list(ex.map(kerja, T, chunksize=2))
    for n in N:
        lapisan(n)
        for l in A.JOBS: l.rect()
        r = [668-707, 70, 84, 82]; A.J['kepala']['face'] = {'file': 'face_calm.png', 'rect': r}; A.J['muka'] = {k: {'file': 'face_%s.png' % k, 'rect': r} for k in FACES}; json.dump(A.J, open(os.path.join(A.OUT, 'art.json'), 'w'), indent=1)
    print('ART', len(T), 'pictures')
