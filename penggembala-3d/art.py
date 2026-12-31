"""Draw the 2D layers that sit on the 3D shepherd: fold lines, shadow shapes, beard, face.   python art.py  ->  www/art/*.png + art.json
Points are pixels on character-sheets/penggembala.png. Every layer is a flat drawing seen from the front, the side or the back;
the page projects it on the model in its rest pose, so it sticks to the cloth when he turns or moves.
Line layers hold the distance to the edge (32 steps per sheet pixel, 128 = edge), so lines stay sharp in close-ups."""
import os, json, numpy as np
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'www', 'art'); os.makedirs(OUT, exist_ok=True)
CX = {'front': 707, 'side': 1020, 'back': 1341}; J = {}; JOBS = []

def curve(p, n=14):
    p = np.asarray(p, float); q = np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]]); o = []
    for i in range(1, len(q)-2):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]; a, b, c, d = q[i-1], q[i], q[i+1], q[i+2]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.vstack(o+[p[-1:]])

class Layer:
    def __init__(s, part, view, box, res=6):
        s.x0, s.y0, s.x1, s.y1 = box; s.res = res; s.w, s.h = int((s.x1-s.x0)*res), int((s.y1-s.y0)*res); s.ops = []; s.part, s.view = part, view; JOBS.append(s)
    def win(s, p, m):
        r = s.res; a = np.floor((p.min(0)-m-[s.x0, s.y0])*r).astype(int); b = np.ceil((p.max(0)+m-[s.x0, s.y0])*r).astype(int); a = np.maximum(a, 0); b = np.minimum(b, [s.w, s.h])
        if (b <= a).any(): return None
        Y, X = np.mgrid[a[1]:b[1], a[0]:b[0]]; return (slice(a[1], b[1]), slice(a[0], b[0])), ((X+.5)/r+s.x0).astype('f4'), ((Y+.5)/r+s.y0).astype('f4')
    def ink(s, *a): s.ops.append((s._ink, a)); return s
    def fill(s, *a): s.ops.append((s._fill, a)); return s
    def _ink(s, pts, w=(.2, 1.5, .1), ch=0):
        """pen line, width at start, middle, end"""
        c = curve(pts); L = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; t = L/L[-1]; W = np.interp(t, [0, .5, 1], w)/2; g = s.win(c, 5)
        if g is None: return s
        k, X, Y = g; best = np.full(X.shape, -9., 'f4')
        for i in range(len(c)-1):
            (ax, ay), (bx, by) = c[i], c[i+1]; dx, dy = bx-ax, by-ay; u = np.clip(((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy+1e-9), 0, 1); best = np.maximum(best, W[i]+(W[i+1]-W[i])*u-np.hypot(X-ax-u*dx, Y-ay-u*dy))
        s.d[ch][k] = np.maximum(s.d[ch][k], best); return s
    def _fill(s, pts, ch=1, smooth=False):
        p = np.asarray(pts, float); p = curve(np.vstack([p, p[:1]]))[:-1] if smooth else p; g = s.win(p, 5)
        if g is None: return s
        k, X, Y = g; best = np.full(X.shape, 1e9, 'f4'); ins = np.zeros(X.shape, bool)
        for (ax, ay), (bx, by) in zip(p, np.roll(p, -1, 0)):
            dx, dy = bx-ax, by-ay; u = np.clip(((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy+1e-9), 0, 1); best = np.minimum(best, np.hypot(X-ax-u*dx, Y-ay-u*dy))
            ins ^= ((ay > Y) != (by > Y)) & (X < dx*(Y-ay)/(dy if dy else 1e-9)+ax)
        s.d[ch][k] = np.maximum(s.d[ch][k], np.where(ins, best, -best)); return s
    def rect(s):
        c = CX[s.view]; J.setdefault(s.part, {})[s.view] = {'file': '%s_%s.png' % (s.part, s.view), 'rect': [s.x0-c, s.y0, s.x1-s.x0, s.y1-s.y0]}
    def save(s):
        s.d = np.full((3, s.h, s.w), -4., 'f4')
        for fn, a in s.ops: fn(*a)
        f = '%s_%s.png' % (s.part, s.view); Image.fromarray(np.clip(np.moveaxis(s.d, 0, 2)*32+128, 0, 255).round().astype('u1')).save(os.path.join(OUT, f), compress_level=2)
def Z(ox, oy, k, *p): return [(ox+x/k, oy+y/k) for x, y in p]                      # read-off from a zoomed crop -> sheet pixels

# ---------------------------------------------------------------- tunic
t = Layer('tunik', 'front', (570, 180, 845, 900), 5)
t.ink([(710, 276), (702, 313), (690, 347), (675, 369)], (.2, 1.3, 1.7)).fill([(705, 295), (698, 326), (689, 347), (675, 370), (671, 372), (671, 361), (683, 342), (694, 318)])
t.fill([(668, 381), (675, 382), (693, 379), (703, 372), (722, 366.5), (712, 374), (717, 377), (732, 378.5), (748, 380), (748, 392), (668, 392)]).ink([(682, 386), (700, 374), (722.7, 366.5)], (1.2, 1.4, .3))
t.ink([(686, 408), (688, 437), (691.7, 468)], (1.6, 1.3, .1)).fill([(686, 409), (691, 409), (691, 440), (691.7, 460), (688, 437)])
t.ink([(650.5, 520), (651.7, 620), (653, 687), (655, 750)], (1.6, 1.6, .1)).fill([(643, 520), (651, 520), (652, 630), (648, 598), (644.5, 556)])
t.ink([(628, 655), (626.7, 720), (625.7, 803), (625, 895)], (.1, 1.3, 1.6)).fill([(628, 658), (620, 735), (611, 857), (608, 900), (625, 900), (626.7, 720)])
t.fill([(718, 500), (729, 500), (728, 550), (724, 603), (716.4, 708), (717.5, 620)]).ink([(718, 520), (717.8, 620), (716.2, 712)], (1.1, .9, .1))
t.fill([(752.7, 752), (737, 815), (716, 895), (752, 900)]).ink([(752.7, 750), (752, 820), (751.7, 900)], (.1, .7, .9))
t.ink([(780, 520), (783, 620), (788, 753), (792.5, 900)], (1.7, 1.7, 1.7)).fill([(780.5, 520), (786.5, 520), (787, 637), (800, 780), (808, 857), (813, 900), (792, 900), (787, 753)])
s = Layer('tunik', 'side', (960, 500, 1090, 900), 5)
s.fill([(1008, 520), (1020, 520), (1018, 600), (1019, 633), (1023.7, 694), (1016, 640)]).ink([(1011, 595), (1016, 640), (1023.8, 698)], (.9, .8, .1))
s.fill([(1040, 668), (1045, 753), (1050, 900), (1070, 900), (1058, 780)]).ink([(1040, 664), (1045, 753), (1050, 900)], (.1, 1, 1.4))
b = Layer('tunik', 'back', (1205, 500, 1470, 900), 5)
b.ink([(1277, 510), (1279, 603), (1285, 707), (1294.3, 798)], (1.7, 1.6, .1)).fill([(1272, 510), (1278, 510), (1279.5, 610), (1276, 570)])
b.fill([(1254, 682), (1240, 780), (1227, 900), (1246, 900), (1249.5, 780)]).ink([(1254, 680), (1249.5, 780), (1246.5, 900)], (.1, 1.2, 1.6))
b.fill([(1412, 510), (1421, 510), (1419, 550), (1410, 637), (1401.7, 750), (1406, 637)]).ink([(1412, 510), (1407, 637), (1401.6, 752)], (1.4, 1.2, .1))
b.fill([(1427.7, 764), (1427, 900), (1451, 900), (1436, 805)]).ink([(1427.7, 762), (1427, 830), (1427, 900)], (.1, 1.1, 1.4))

# ---------------------------------------------------------------- sleeves (drawn for his right arm, mirrored for the left)
for part, m in (('lengan_R', 1), ('lengan_L', -1)):
    F = lambda p: [(707+m*(x-707), y) for x, y in p]; K = lambda p: [(1341+m*(x-1341), y) for x, y in p]
    f = Layer(part, 'front', (520, 205, 650, 500) if m > 0 else (764, 205, 894, 500))
    f.ink(F([(609, 277), (613, 317), (620, 357), (627, 394)]), (.1, 1.5, 1.4)).fill(F([(610, 290), (618, 314), (634, 342), (640, 370), (628, 396), (618, 350)]))
    f.ink(F([(594, 381), (600, 413), (607.5, 443)]), (.1, 1, .2)).fill(F([(596.5, 397), (602.5, 412), (607.5, 442), (601, 426)]))
    a = Layer(part, 'side', (965, 200, 1095, 500))
    a.ink([(1016, 259), (1007.5, 300), (998, 341)], (.1, 1.4, .8)).fill([(1011, 283), (1001, 312), (990, 326), (990, 345), (998, 341), (1006, 306)])
    a.ink([(1053.5, 280), (1058, 315), (1066, 352)], (.1, 1.3, 1)).fill([(1056, 300), (1064, 326), (1070, 340), (1068, 358), (1061, 332)]).ink([(1057, 368), (1060.5, 420), (1057.5, 468)], (.1, 1.2, .2))
    c = Layer(part, 'back', (1160, 205, 1290, 500) if m > 0 else (1392, 205, 1522, 500))
    # his left arm is on the left in the back view
    K2 = (lambda p: [(2682-x, y) for x, y in p]) if m > 0 else (lambda p: p)
    c.x0, c.x1 = (1392, 1522) if m > 0 else (1160, 1290)
    c.ink(K2([(1242.5, 284), (1246, 330), (1258.5, 390)]), (.1, 1.4, 1.3)).fill(K2([(1243.5, 295), (1254, 322), (1275, 338), (1275, 392), (1258.5, 390), (1248, 340)]))

# ---------------------------------------------------------------- vest
f = Layer('rompi', 'front', (595, 175, 820, 560))
f.ink([(637.3, 249), (636, 297), (633.5, 335), (631, 360)], (.1, 1.2, .5)).fill([(637, 268), (636.3, 300), (633.5, 338), (631, 360), (620, 360), (624, 320), (631, 296)])
f.ink([(777.7, 247), (779, 295), (782, 335), (785, 360)], (.1, 1.2, .5)).fill([(778, 268), (779, 300), (782, 338), (785, 360), (795, 360), (791, 320), (784, 296)])
f.ink([(640, 440), (636, 480), (631, 534)], (.1, .9, .5)).ink([(779, 452), (783, 490), (786, 534)], (.1, .9, .4))
b = Layer('rompi', 'back', (1225, 175, 1455, 560))
b.ink([(1272, 252), (1274, 290), (1276, 335)], (.1, 1.2, .3)).ink([(1420, 251), (1418, 290), (1416, 330)], (.1, 1.2, .3))
b.ink([(1287, 400), (1282, 450), (1277.5, 505)], (.1, 1.1, .2)).ink([(1312, 405), (1315, 435), (1321, 468)], (.1, 1.1, .1)).ink([(1392.5, 402), (1394, 450), (1394, 506)], (.1, 1.2, .1))
b.ink([(1313, 368), (1337, 371), (1366, 376)], (.1, 1.2, .1)).fill([(1322, 370), (1343, 373), (1364, 376.5), (1345, 379), (1330, 375)])
s = Layer('rompi', 'side', (940, 175, 1100, 560)); s.ink([(1004, 200), (1022, 193), (1040, 194), (1056, 200)], (.1, .9, .1)).ink([(990.5, 250), (985, 290), (984, 320)], (.1, 1, .1))

# ---------------------------------------------------------------- headscarf
B = lambda *p: Z(1230, 20, 5, *p); s = Layer('serban', 'back', (1255, 30, 1430, 325))
s.ink(B((465, 440), (520, 610), (505, 720), (440, 900), (400, 1100), (355, 1168)), (1.6, 2, .2)).fill(B((462, 440), (500, 480), (524, 610), (508, 720), (490, 770), (512, 690), (512, 600)))
s.ink(B((735, 440), (700, 620), (605, 868)), (1, 1.4, .1)).fill(B((692, 635), (625, 745), (603, 868), (640, 780)))
s.ink(B((780, 788), (790, 910), (802, 1020)), (.1, 1.5, .3)).fill(B((783, 830), (822, 955), (802, 1010), (791, 920)))
s.ink(B((610, 1072), (603, 1240), (600, 1440)), (.1, 1.5, 1.8)).fill(B((608, 1130), (628, 1330), (602, 1345)))
s.ink(B((365, 420), (330, 580), (285, 690)), (.6, 1.5, .8)).ink(B((783, 485), (815, 600), (850, 720)), (.1, 1.4, .8)).ink(B((515, 308), (528, 350), (548, 400)), (.1, 1.2, .5)).ink(B((485, 1362), (520, 1385), (556, 1408)), (1.7, 1.4, .1))
s.ink(B((320, 1040), (352, 1080), (388, 1130)), (1.8, 1.8, 1.4)).fill(B((330, 1050), (388, 1130), (372, 1128), (330, 1085)))
D = lambda *p: Z(930, 20, 5, *p); s = Layer('serban', 'side', (970, 30, 1110, 325))
s.ink(D((565, 330), (600, 450), (648, 556)), (1.7, 1.6, .3)).ink(D((652, 552), (700, 700), (755, 922)), (.8, 1.6, .1))
s.ink(D((700, 905), (770, 1010), (800, 1180), (832, 1232)), (.3, 1.5, .1)).fill(D((702, 915), (765, 985), (763, 1020), (715, 950)))
F = lambda *p: Z(610, 20, 6, *p); s = Layer('serban', 'front', (620, 30, 800, 210))
s.ink(F((242, 565), (262, 520), (290, 485)), (.3, 1.2, .3)).ink(F((292, 595), (275, 650), (235, 720)), (.1, 1.2, 1)).ink(F((318, 880), (260, 940), (212, 1010)), (1, 1.2, .1)).ink(F((868, 620), (900, 710), (938, 800)), (.3, 1.4, 1)).ink(F((868, 360), (890, 385), (900, 410)), (.1, .9, .3))

# ---------------------------------------------------------------- belt and knot
K = lambda *p: Z(670, 375, 8, *p); s = Layer('sabuk', 'front', (660, 380, 755, 415), 8)
s.ink(K((130, 115), (165, 155), (215, 178)), (.6, .5, .3)).ink(K((75, 240), (115, 215), (160, 200)), (.4, .5, .2)).ink(K((190, 240), (240, 218), (305, 200)), (.4, .5, .2)).ink(K((250, 115), (290, 140), (330, 150)), (.1, .5, .1))
s = Layer('simpul', 'front', (695, 378, 750, 585), 8)
s.ink(K((390, 145), (450, 150), (490, 205)), (1, 1.2, 1)).ink(K((522, 110), (515, 170), (440, 250), (385, 320), (375, 345)), (1.2, 1.3, 1.1)).ink(K((465, 230), (510, 290), (522, 335)), (1.1, 1.2, 1)).ink(K((340, 280), (385, 225), (460, 205)), (.4, .5, .3))
for p in (((350, 525), (385, 480), (430, 425)), ((325, 785), (365, 735), (405, 695)), ((318, 975), (355, 915), (405, 850)), ((310, 1040), (355, 1075), (405, 1105)), ((482, 690), (505, 600), (530, 490)), ((485, 815), (520, 870), (550, 920)), ((470, 1140), (510, 1090), (550, 1030)), ((500, 1115), (525, 1140), (550, 1165)), ((465, 1385), (500, 1425), (535, 1435), (555, 1380))): s.ink(K(*p), (.6, .6, .4))
for x, y in ((330, 1262), (385, 1265), (480, 1592), (540, 1595)): s.ink(K((x, y+16), (x+2, y-20)), (1.4, 1, .2))

# ---------------------------------------------------------------- skin: neck, collarbones, beard, ears
f = Layer('kepala', 'front', (660, 60, 760, 260), 14)
f.ink(F((372, 1062), (440, 1056), (505, 1062), (550, 1090)), (.2, .55, .5)).ink(F((640, 1085), (690, 1062), (750, 1056), (802, 1062)), (.5, .55, .2)).ink(F((440, 915), (440, 935), (437, 955)), (.2, .9, .2)).ink(F((742, 915), (742, 935), (745, 955)), (.2, .9, .2))
# edge between beard and skin: one smooth line with small tufts pointing up
rng = np.random.default_rng(7)
def tufts(base, step, h):
    """turn a line into tufts of hair; normal points to the bare skin (left of the walking direction)"""
    c = curve(base, 40); L = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]; at = lambda q: np.array([np.interp(q, L, c[:, 0]), np.interp(q, L, c[:, 1])]); o = []; q = 0
    while q < L[-1]-.4:
        w = step*rng.uniform(.65, 1.4); a, b = at(q), at(min(q+w, L[-1])); d = (b-a)/(np.linalg.norm(b-a)+1e-9); n = np.array([d[1], -d[0]]); o += [a, a+(b-a)*.45+n*h*rng.uniform(.45, 1.25)+np.array([0, -h*.35])]; q += w
    return np.array(o+[c[-1]])
half = [(672, 108), (675.6, 116), (678.6, 123), (683, 129), (687.5, 134), (690.5, 140), (694, 145.4), (699, 149.6), (704.5, 151), (708, 149.6)]
# plain on the cheek, where the front drawing is stretched; tufts from the corner of the mouth down
half = curve(half[:5], 6).tolist()[:-1]+half[4:]; k0 = 24; lt = np.vstack([half[:k0], tufts(half[k0:], 2.3, 2.9)]); mid = [(709.2, 146.6), (710.8, 144.4), (712.4, 147)]; rt = [(1420.4-x, y) for x, y in half][::-1]; rt = np.vstack([tufts(rt[:-k0], 2.3, 2.9), rt[-k0:]])
f.fill(np.vstack([[(655, 108)], lt, mid, rt, [(766, 108), (766, 186), (655, 186)]]), 2)
for m in (1, -1):
    f.fill([(710.2+m*(x-710.2), y) for x, y in ((709.4, 127.6), (704.5, 126.3), (698, 126), (691.5, 127.6), (687.2, 130.6), (685.2, 135), (686, 142), (690.6, 142), (690, 135), (691.6, 132), (694.6, 130.4), (700, 130.3), (705.5, 130), (709.4, 129))], 2, True)   # moustache, falls into the beard
s = Layer('kepala', 'side', (950, 60, 1050, 215), 14)
jaw = D((372, 455), (378, 500), (362, 540), (335, 565), (312, 574), (290, 577), (270, 584), (256, 602), (240, 628), (215, 652), (190, 636), (165, 632), (140, 630))
s.fill(np.vstack([tufts(jaw, 2.3, 2.9), D((100, 640), (100, 760), (300, 770), (372, 690), (398, 628), (411, 585), (413, 455))]), 2)
s.ink(D((398, 725), (385, 790), (362, 848)), (.1, .8, .1))
E3 = lambda *p: [(1020+13.4-16.8*(x-278)/200, 106+25*(y-840)/230) for x, y in p]; s = Layer('telinga', 'side', (1010, 100, 1040, 136), 16)
s.ink(E3((318, 930), (328, 888), (355, 868), (385, 892), (402, 925)), (.2, 1, .8)).ink(E3((403, 926), (380, 932), (374, 960), (392, 992), (430, 1006)), (.8, 1.1, .2))

# ---------------------------------------------------------------- the face itself, a flat picture
# One line per expression. Numbers are sheet pixels.
#  mata: buka, merem (blink), ketawa (closed, smiling), kedip (his right eye closed)     atas/bawah: how far the lids move (+ = down)     miring: inner end of the upper lid down
#  lihat: iris moved (x, y)    iris: size    alis: brow up    dalam/luar: inner/outer end of the brow down    rapat: brows closer    alis_kiri: extra lift of his left brow
#  mulut: tutup, ketawa, o     sudut: corners down (- = up)   tengah: middle down   lebar: half width   geser: mouth moved sideways
FACES = {
 'calm': {}, 'senyum': dict(bawah=-1.6, atas=.6, alis=.8, sudut=-2.2, tengah=.9, lebar=20.4, pipi=1), 'ketawa': dict(mata='ketawa', alis=2.2, mulut='ketawa'),
 'sedih': dict(atas=2.0, luar_mata=2.8, lihat=(0, 2.2), dalam=-6.4, luar=4.0, sudut=7.4, tengah=-2.4, lebar=14.5), 'kaget': dict(atas=-2.4, bawah=1.4, iris=.80, alis=5.0, mulut='o'),
 'marah': dict(atas=1.4, bawah=-1.2, miring=5.4, dalam=8.2, luar=-3.4, rapat=2.4, sudut=6.2, tengah=-2.0, lebar=15, kerut=1), 'mikir': dict(atas=.4, lihat=(3.2, -2.6), alis_kiri=4.6, dalam=.8, sudut=.6, tengah=-1.6, lebar=11.5, geser=3.4),
 'kedip': dict(mata='kedip', alis=.6, alis_kiri=2.2, sudut=-2.4, tengah=.9, lebar=20.4, pipi=1)}
for n in ('calm', 'senyum', 'sedih', 'kaget', 'marah', 'mikir'): FACES[n+'_merem'] = {**FACES[n], 'mata': 'merem'}
def face(name='calm', R=44):
    E = FACES[name]; e = lambda k, d=0.: E.get(k, d); eyes = e('mata', 'buka'); mouth = e('mulut', 'tutup')
    x0, y0, x1, y1 = 668, 70, 752, 152; w, h = (x1-x0)*R, (y1-y0)*R; INK = (38, 22, 20); HAIR = (43, 29, 24)
    lay = Image.new('RGBA', (w, h), INK+(0,)); d = ImageDraw.Draw(lay)
    P = lambda p: [((x-x0)*R, (y-y0)*R) for x, y in p]
    def line(p, wd, c=INK):
        k = curve(p, 60); L = np.r_[0, np.cumsum(np.hypot(*np.diff(k, axis=0).T))]/1; W = np.interp(L/L[-1], np.linspace(0, 1, len(wd)), wd)
        for (x, y), r in zip(P(k), W*R/2): d.ellipse([x-r, y-r, x+r, y+r], fill=c+(255,))
    def poly(p, c, smooth=True): d.polygon(P(curve(np.vstack([p, p[:1]]), 30) if smooth else p), fill=c+(255,))
    def oval(x, y, a, b, c): d.ellipse([(x-a-x0)*R, (y-b-y0)*R, (x+a-x0)*R, (y+b-y0)*R], fill=c+(255,))
    M = 710.2                                                                       # middle of the face
    for m in (-1, 1):
        q = lambda *p: [(M+m*x, y) for x, y in p]                                    # x counted from the middle, outward
        kind = {'kedip': 'ketawa' if m < 0 else 'buka'}.get(eyes, eyes)
        if kind == 'ketawa':                                                         # pressed shut by the smile, lines at the corner, cheek under it
            line(q((9.2, 102.6), (12.6, 98.8), (17.8, 97.0), (23.2, 98.6), (28.2, 103.2)), (.8, 2.0, 2.3, 2.1, .9)); line(q((27.2, 101.6), (29.6, 101.4), (31.4, 100.2)), (1.1, .8, .1)); line(q((12.8, 94.4), (17.8, 92.6), (23.2, 94.0)), (.1, .6, .1)); line(q((13.2, 106.6), (18.6, 105.4), (24.0, 107.2)), (.1, .7, .1))
        elif kind == 'merem':
            line(q((9.6, 101.6), (13.4, 104.6), (18.6, 105.8), (23.8, 104.8), (28.4, 101.4)), (.7, 1.8, 2.2, 2.1, 1.2)); line(q((27.4, 102.4), (29.8, 102.8)), (1.0, .2)); line(q((11.2, 97.0), (17.0, 95.2), (24.6, 97.0)), (.1, .6, .1))
        else:
            ta, tb = e('atas'), e('bawah'); mi, lu = e('miring'), e('luar_mata'); T = lambda x, y, k: (x, y+k*(ta+mi*(1-np.clip((x-9)/19, 0, 1))+lu*np.clip((x-9)/19, 0, 1))); B = lambda x, y, k: (x, y+k*tb)
            top = [(9.4, 103.6), T(11.2, 98.2, .8), T(15.4, 94.6, 1), T(20.6, 94.8, 1), T(25.4, 97.8, .8), (27.6, 101.8)]; bot = [(27.6, 101.8), B(26.0, 105.2, .7), B(20.4, 107.2, 1), B(13.8, 106.4, 1), (9.4, 103.6)]
            shape = np.vstack([curve(q(*top), 30), curve(q(*bot), 30)]); mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).polygon(P(shape), fill=255)
            eye = Image.new('RGBA', (w, h), (240, 217, 192, 255)); keep = d; d = ImageDraw.Draw(eye); lx, ly = e('lihat', (0, 0)); g = e('iris', 1.); ix, iy = M+m*18.0+.5+lx, 100.4+ly
            oval(ix, iy, 5.0*g, 6.3*g, (40, 24, 20)); oval(ix, iy+.7, 4.2*g, 5.2*g, (66, 41, 30)); oval(ix, iy, 2.9*g, 3.9*g, (24, 14, 13)); oval(ix+1.7*g, iy-3.0*g, 1.15, 1.35, (246, 236, 224)); d = keep
            lay.paste(eye, (0, 0), mask); d = ImageDraw.Draw(lay)
            line(q((28.6, 103.6), T(27.5, 99.8, .6), T(25.2, 96.8, .9), T(20.6, 94.0, 1), T(15.4, 93.9, 1), T(11.4, 96.9, .9), T(9.6, 99.6, .7)), (.5, 1.6, 1.9, 1.7, 1.5, .9, .3))      # upper lid
            line(q(T(12.4, 94.6, 1), T(16.8, 91.8, .8), T(22.0, 92.3, .8), T(25.6, 94.8, 1)), (.1, .55, .55, .1)); line(q(B(25.4, 105.6, 1), B(19.6, 107.3, 1), B(13.4, 106.4, 1)), (.2, .6, .2))
        if e('pipi'): line(q((14.5, 111.2), (19.5, 109.8), (25.0, 111.0)), (.1, .6, .1))
        up = e('alis')+(e('alis_kiri') if m > 0 else 0); q0 = q; q = lambda *p: q0(*[(x-e('rapat')*(1-(x-7)/26), y-up+e('dalam')*(1-(x-7)/26)+e('luar')*(x-7)/26) for x, y in p])
        poly(np.vstack([curve(q((8.2, 82.2), (13.0, 80.6), (19.4, 80.6), (26.2, 84.0), (30.2, 88.4), (32.6, 93.4)), 20), curve(q((32.6, 93.4), (27.6, 90.0), (21.4, 87.4), (14.4, 87.0), (8.6, 87.7)), 20), q((7.7, 87.0), (7.4, 84.6), (7.7, 82.6))]), HAIR, False); q = q0
        if e('kerut'): line(q((3.0, 85.5), (2.4, 89.0), (3.4, 92.0)), (.1, .9, .1))
        line(q((6.4, 115.6), (7.7, 117.4), (7.7, 119.8)), (.1, .5, .35)); line(q((6.0, 121.3), (4.2, 120.9), (2.4, 122.0)), (.35, .7, .15))   # nostrils
    if mouth == 'tutup':
        b = e('lebar', 17.7); c, t, X = e('sudut'), e('tengah'), M+e('geser'); line([(X-b, 130.3+c), (X-b*.73, 133.0+c*.45+t*.35), (X-b*.36, 134.6+c*.1+t*.85), (X, 135.0+t), (X+b*.36, 134.6+c*.1+t*.85), (X+b*.73, 133.0+c*.45+t*.35), (X+b, 130.2+c)], (.3, .9, 1.0, 1.0, 1.0, .9, .3))
        if c < -1:
            for m in (-1, 1): line([(X+m*(b-.8), 126.6+c*.2), (X+m*(b+1.0), 128.4+c*.3), (X+m*(b+.9), 131.0+c*.3)], (.1, .8, .1))
        poly([(705.6, 139.9), (710.6, 140.5), (715.8, 139.8), (713.4, 142.6), (710.6, 143.6), (707.9, 142.7)], (86, 45, 28))
    elif mouth == 'o':
        oval(M, 139.4, 7.6, 7.6, INK); oval(M, 139.4, 6.5, 6.5, (84, 30, 26)); mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).ellipse([(M-6.5-x0)*R, (132.9-y0)*R, (M+6.5-x0)*R, (145.9-y0)*R], fill=255); t_ = Image.new('RGBA', (w, h), (84, 30, 26, 255)); keep = d; d = ImageDraw.Draw(t_); oval(M, 131.6, 7.4, 3.6, (244, 232, 214)); oval(M, 147.0, 5.4, 4.4, (190, 88, 72)); d = keep; lay.paste(t_, (0, 0), mk); d = ImageDraw.Draw(lay); line([(M-4, 149.2), (M, 149.8), (M+4, 149.2)], (.1, .7, .1), (86, 45, 28))
    else:                                                                              # open laugh: dark mouth, one row of teeth, tongue
        up = curve([(M-18.6, 129.4), (M-10, 131.6), (M, 132.4), (M+10, 131.6), (M+18.6, 129.4)], 40); lo = curve([(M+18.6, 129.4), (M+15.4, 137.6), (M+8, 144.0), (M, 145.8), (M-8, 144.0), (M-15.4, 137.6), (M-18.6, 129.4)], 40); sh = np.vstack([up, lo]); mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).polygon(P(sh), fill=255)
        ins = Image.new('RGBA', (w, h), (84, 30, 26, 255)); keep = d; d = ImageDraw.Draw(ins); oval(M, 147.5, 10.5, 6.6, (190, 88, 72)); poly(np.vstack([[(M-19, 126)], [(M+19, 126)], curve([(M+17.6, 131.6), (M+9, 135.4), (M, 136.6), (M-9, 135.4), (M-17.6, 131.6)], 30)]), (244, 232, 214), False); d = keep; lay.paste(ins, (0, 0), mk); d = ImageDraw.Draw(lay)
        line(up, (.7, 1.2, 1.3, 1.2, .7)); line(lo, (.7, 1.3, 1.5, 1.3, .7)); line([(M-5.5, 148.6), (M, 149.4), (M+5.5, 148.6)], (.1, .8, .1), (86, 45, 28))
        for m in (-1, 1): line([(M+m*18.4, 127.6), (M+m*20.2, 129.2), (M+m*20.4, 131.6)], (.1, .8, .1))
    im = lay.convert('RGBa').resize((w//2, h//2), Image.LANCZOS)                                             # stored premultiplied: no light fringe round the lines
    Image.frombytes('RGBA', im.size, im.tobytes()).save(os.path.join(OUT, 'face_%s.png' % name), compress_level=2)
def work(i):
    if i < 0: face(list(FACES)[-1-i]); return
    JOBS[i].save()
if __name__ == '__main__':
    with ProcessPoolExecutor(6) as ex: list(ex.map(work, [-1-i for i in range(len(FACES))]+sorted(range(len(JOBS)), key=lambda i: -JOBS[i].w*JOBS[i].h)))
    for l in JOBS: l.rect()
    J['kepala']['face'] = {'file': 'face_calm.png', 'rect': [668-707, 70, 84, 82]}; J['muka'] = {n: {'file': 'face_%s.png' % n, 'rect': [668-707, 70, 84, 82]} for n in FACES}
    json.dump(J, open(os.path.join(OUT, 'art.json'), 'w'), indent=1); print('ART', len(JOBS)+1, 'pictures')
