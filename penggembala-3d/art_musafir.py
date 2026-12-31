"""The 2D layers for the traveller: folds of robe and coat, beard, and his faces.   python art_musafir.py  ->  www/art-musafir/
Tools, robe, sleeves and ears come from art.py. Points here are x (+ = his left), y in sheet pixels; d (- = front) in the side view."""
import os, json, inspect, numpy as np
import art as A
from art import Layer, curve, tufts, Image, ImageDraw, ProcessPoolExecutor
A.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'www', 'art-musafir'); os.makedirs(A.OUT, exist_ok=True); A.J.clear()
A.JOBS[:] = [l for l in A.JOBS if l.part in ('tunik', 'lengan_R', 'lengan_L', 'telinga')]
F = lambda *p: [(707+x, y) for x, y in p]; D = lambda *p: [(1020+d, y) for d, y in p]; B = lambda *p: [(1341-x, y) for x, y in p]          # front, side, back
# ---------------------------------------------------------------- long coat
s = Layer('rompi', 'front', (575, 175, 840, 790), 5)
for m in (-1, 1):
    q = lambda *p: F(*[(m*x, y) for x, y in p])
    s.ink(q((70, 249), (71, 297), (74, 335), (76, 362)), (.1, 1.2, .5)).fill(q((70, 268), (71, 300), (74, 338), (76, 360), (87, 360), (83, 320), (76, 296)), 1, True)
    s.ink(q((66, 430), (74, 540), (86, 650), (92, 738)), (.1, 1.6, 1.5)).fill(q((71, 510), (77, 570), (86, 650), (92, 738), (104, 738), (96, 640), (84, 560)))
s.ink(F((-52, 520), (-62, 620), (-70, 700)), (.1, 1.1, .1)).ink(F((56, 600), (66, 680), (70, 738)), (.1, 1.2, 1.2)).fill(F((57, 620), (66, 680), (70, 738), (79, 738), (73, 680)))
s = Layer('rompi', 'side', (905, 175, 1130, 790), 5); s.ink(D((-16, 200), (2, 193), (20, 194), (36, 200)), (.1, .9, .1)).ink(D((-29, 250), (-35, 290), (-36, 320)), (.1, 1, .1))
s.ink(D((-14, 440), (-20, 560), (-34, 700)), (.1, 1.5, .1)).fill(D((-17, 500), (-21, 570), (-33, 690), (-20, 600))).ink(D((22, 450), (30, 590), (36, 738)), (.1, 1.6, 1.4)).fill(D((27, 560), (32, 640), (36, 738), (54, 738), (44, 640))).ink(D((52, 540), (64, 640), (74, 720)), (.1, 1.4, .1))
s = Layer('rompi', 'back', (1205, 175, 1477, 790), 5)
s.ink(B((-69, 252), (-67, 290), (-65, 335)), (.1, 1.2, .3)).ink(B((79, 251), (77, 290), (75, 330)), (.1, 1.2, .3)).ink(B((-28, 366), (-4, 371), (25, 376)), (.1, 1.2, .1)).fill(B((-19, 369), (2, 373), (23, 376.5), (4, 380), (-11, 375)))
s.ink(B((0, 420), (3, 560), (0, 738)), (.1, 1.5, 1.6)).fill(B((3, 540), (4, 640), (0, 738), (17, 738), (12, 640)))                             # a slit for walking
s.ink(B((-46, 400), (-56, 560), (-72, 738)), (.1, 1.6, 1.4)).fill(B((-53, 520), (-60, 620), (-72, 738), (-56, 738), (-52, 620))).ink(B((54, 410), (64, 560), (84, 738)), (.1, 1.6, 1.4)).fill(B((60, 520), (68, 620), (84, 738), (98, 738), (80, 620)))
s.ink(B((-84, 560), (-96, 660), (-100, 730)), (.1, 1.2, .1))
s = Layer('tas', 'back', (1355, 400, 1480, 520), 6); s.ink(B((-112, 494), (-92, 498), (-70, 494)), (.1, .7, .1))
# ---------------------------------------------------------------- beard on the cheeks, moustache; the long part is a shape of its own (musafir.py)
f = Layer('kepala', 'front', (660, 60, 760, 260), 14); M = 710.2
for m in (1, -1):
    q = lambda *p: [(M+m*(x-M), y) for x, y in p]
    f.fill(q((709.8, 126.0), (704.6, 124.2), (698, 124.4), (691.6, 126.6), (686.6, 131), (683.4, 137), (682.6, 145), (688.6, 146), (691.4, 139.4), (694, 134.8), (698.6, 131), (704.4, 130.2), (709.8, 130.2)), 2, True)
half = curve([(671.2, 104), (674.6, 115.5), (678.8, 122.6), (683.6, 126.6), (688.2, 129.6)], 10); low = curve([(688.2, 129.6), (690.6, 135), (693.4, 140), (699, 143.2), (705, 143.6), (710.2, 142.6)], 10)
rng = A.rng; lt = np.vstack([half[:26], tufts(half[26:], 2.0, 1.3), low]); rt = np.stack([2*M-lt[:, 0], lt[:, 1]], 1)[::-1]; f.fill(np.vstack([[(655, 104)], lt, rt, [(766, 104), (766, 186), (655, 186)]]), 2)
s = Layer('kepala', 'side', (950, 60, 1050, 215), 14); jaw = D((-15.6, 104), (-17.5, 111.5), (-23, 119), (-29, 124), (-34, 126.8), (-39, 128.8), (-43, 132), (-46, 137), (-52, 141), (-60, 143), (-68, 143))
s.fill(np.vstack([tufts(jaw, 2.0, 1.3), D((-68, 200), (-30, 200), (-16.6, 158), (-10.4, 145.6), (-7.8, 137), (-7.4, 106))]), 2)
# ---------------------------------------------------------------- his faces: the drawing of art.py with heavier lids, a narrower mouth and the lines of a man of forty
UMUM = dict(atas=1.5, luar_mata=1.3, bawah=-.5, iris=.93, lebar=13.4, rapat=-.4, tengah=.9)
FACES = {
 'calm': dict(sudut=.8), 'senyum': dict(bawah=-2.0, atas=1.9, alis=.6, sudut=-.9, tengah=2.2, lebar=13.2, pipi=1), 'ketawa': dict(mata='ketawa', alis=1.8, mulut='ketawa'),
 'sedih': dict(atas=2.9, luar_mata=3.4, lihat=(0, 2.2), dalam=-6.4, luar=4.0, sudut=4.0, tengah=-.6, lebar=12), 'kaget': dict(atas=-1.8, luar_mata=.4, bawah=1.0, iris=.80, alis=4.6, mulut='o'),
 'marah': dict(atas=2.0, bawah=-1.2, miring=4.6, dalam=7.4, luar=-3.0, rapat=2.2, sudut=3.6, tengah=-.4, lebar=12.4, kerut=1), 'mikir': dict(atas=1.4, lihat=(3.0, -2.2), alis_kiri=4.2, dalam=.8, sudut=.8, tengah=-.4, lebar=10.2, geser=2.6),
 'kedip': dict(mata='kedip', alis=.6, alis_kiri=2.0, sudut=-.9, tengah=2.2, lebar=13.2, pipi=1)}
FACES = {n: {**UMUM, **v} for n, v in FACES.items()}
for n in ('calm', 'senyum', 'sedih', 'kaget', 'marah', 'mikir'): FACES[n+'_merem'] = {**FACES[n], 'mata': 'merem'}
TUA = """    KER = (112, 56, 32)
    for m in (-1, 1):
        q = lambda *p: [(M+m*x, y) for x, y in p]
        line(q((12.4, 110.6), (18.0, 112.2), (24.0, 110.2)), (.1, .75, .1), KER)
        line(q((31.0, 99.6), (33.2, 98.4), (34.8, 96.6)), (.55, .5, .1), KER); line(q((31.2, 102.4), (33.4, 102.8), (35.0, 103.0)), (.5, .5, .1), KER)
        line(q((10.4, 115.6), (13.6, 119.0), (16.0, 123.2)), (.1, .85, .2), KER)
        line(q((3.4, 80.6), (3.0, 83.4), (3.6, 86.0)), (.1, .6, .1), KER)
    up_ = e('alis')*.5; line([(M-15, 76.4-up_), (M-6, 75.2-up_), (M+5, 75.6-up_), (M+14, 76.6-up_)], (.1, .7, .1), KER)
"""
src = inspect.getsource(A.face)
for x, y in (("    if mouth == 'tutup':", TUA+"    if mouth == 'tutup':"), ("(8.2, 82.2), (13.0, 80.6), (19.4, 80.6), (26.2, 84.0), (30.2, 88.4), (32.6, 93.4)", "(6.8, 83.4), (12.0, 80.6), (19.4, 79.8), (26.6, 82.4), (31.4, 86.8), (33.8, 92.4)"),
             ("(32.6, 93.4), (27.6, 90.0), (21.4, 87.4), (14.4, 87.0), (8.6, 87.7)", "(33.8, 92.4), (28.0, 90.2), (21.4, 88.6), (14.0, 88.6), (7.4, 89.8)"), ("(7.7, 87.0), (7.4, 84.6), (7.7, 82.6)", "(6.2, 88.8), (5.8, 86.2), (6.3, 84.0)"),
             ("poly([(705.6, 139.9), (710.6, 140.5), (715.8, 139.8), (713.4, 142.6), (710.6, 143.6), (707.9, 142.7)], (86, 45, 28))", "poly([(X-b*.62, 136.6+t), (X, 137.2+t), (X+b*.62, 136.6+t), (X+b*.34, 139.9+t), (X, 140.7+t), (X-b*.34, 139.9+t)], (158, 84, 58))")): assert x in src, x; src = src.replace(x, y)
G = {**vars(A), 'FACES': FACES}; exec(src, G); face = G['face']
def work(i): face(list(FACES)[-1-i]) if i < 0 else A.JOBS[i].save()
if __name__ == '__main__':
    with ProcessPoolExecutor(8) as ex: list(ex.map(work, [-1-i for i in range(len(FACES))]+list(range(len(A.JOBS)))))
    for l in A.JOBS: l.rect()
    r = [668-707, 70, 84, 82]; A.J['kepala']['face'] = {'file': 'face_calm.png', 'rect': r}; A.J['muka'] = {n: {'file': 'face_%s.png' % n, 'rect': r} for n in FACES}; json.dump(A.J, open(os.path.join(A.OUT, 'art.json'), 'w'), indent=1); print('ART', len(A.JOBS)+len(FACES), 'pictures')
