"""The 2D layers for the woman: folds of hijab and dress, and her faces.   python art_perempuan.py  ->  www/art-perempuan/
Uses the tools of art.py. Points here are x (+ = her left), y in sheet pixels; d (- = front) in the side view."""
import os, json, numpy as np
import art as A
from art import Layer, curve, Image, ImageDraw, ProcessPoolExecutor
A.OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'www', 'art-perempuan'); os.makedirs(A.OUT, exist_ok=True); A.JOBS.clear(); A.J.clear()
rata = Layer.fill; Layer.fill = lambda s, p, ch=1, smooth=True: rata(s, p, ch, smooth)                 # soft corners on every shadow shape
F = lambda *p: [(707+x, y) for x, y in p]; D = lambda *p: [(1020+d, y) for d, y in p]; B = lambda *p: [(1341-x, y) for x, y in p]          # front, side, back
# ---------------------------------------------------------------- hijab
s = Layer('hijab', 'front', (597, 28, 817, 335), 7)
s.ink(F((-41, 134), (-35, 158), (-14, 181), (18, 196), (52, 199), (84, 212)), (.3, 1.9, 1.2)).fill(F((-34, 156), (-14, 181), (18, 196), (52, 199), (76, 207), (48, 206), (12, 203), (-20, 187)))      # the end laid over her left shoulder
s.ink(F((40, 138), (34, 160), (20, 177)), (.2, 1.3, .2)).ink(F((-49, 186), (-34, 214), (-4, 231), (34, 230)), (.2, 1.5, .1)).fill(F((-46, 190), (-34, 214), (-4, 231), (30, 231), (-4, 236), (-36, 220)))
s.ink(F((-74, 206), (-58, 240), (-24, 264), (16, 268)), (.2, 1.5, .1)).ink(F((70, 214), (58, 240), (36, 256)), (.2, 1.3, .1)).fill(F((70, 216), (58, 240), (38, 255), (56, 250), (69, 232)))
s.ink(F((-84, 238), (-66, 274), (-34, 297)), (.2, 1.4, .1)).fill(F((-83, 240), (-66, 274), (-36, 296), (-66, 284), (-82, 256))).ink(F((80, 240), (68, 272), (40, 292), (10, 298)), (.2, 1.4, .1))
s.ink(F((-33, 58), (-41, 72), (-44, 92)), (.1, 1.0, .1)).ink(F((27, 50), (38, 60), (44, 76)), (.1, 1.0, .1))
s = Layer('hijab', 'side', (955, 28, 1105, 340), 7)
s.ink(D((-30, 66), (-6, 74), (18, 96), (30, 128)), (.1, 1.4, .1)).ink(D((-24, 128), (0, 150), (18, 178), (26, 214)), (.2, 1.6, .2)).fill(D((-4, 146), (18, 178), (26, 212), (12, 186))).ink(D((34, 150), (44, 196), (47, 250)), (.1, 1.5, .2)).ink(D((6, 196), (12, 226), (10, 258)), (.1, 1.3, .1)).ink(D((-34, 176), (-22, 204), (-20, 236)), (.1, 1.3, .1))
s = Layer('hijab', 'back', (1231, 28, 1451, 345), 7)
s.ink(B((-30, 96), (-22, 150), (-34, 220), (-42, 300)), (.1, 1.7, .4)).fill(B((-24, 150), (-34, 220), (-42, 300), (-30, 270), (-22, 200))).ink(B((8, 110), (12, 180), (4, 262)), (.1, 1.6, .1)).ink(B((34, 120), (40, 190), (52, 290)), (.1, 1.7, .4)).fill(B((38, 170), (43, 220), (52, 290), (38, 250))).ink(B((-62, 210), (-68, 250), (-66, 290)), (.1, 1.3, .1))
# ---------------------------------------------------------------- dress
s = Layer('gaun', 'front', (555, 300, 860, 940), 5)
s.ink(F((-36, 330), (-42, 470), (-54, 640), (-60, 790)), (.1, 1.7, .1)).fill(F((-39, 400), (-43, 480), (-54, 640), (-59, 760), (-49, 640), (-40, 500)))
s.ink(F((8, 420), (6, 560), (-6, 720), (-12, 886)), (.1, 1.6, 1.4)).fill(F((6, 600), (-6, 720), (-12, 886), (12, 886), (8, 740))).ink(F((44, 340), (50, 500), (64, 660), (70, 780)), (.1, 1.6, .1)).fill(F((47, 420), (51, 510), (64, 660), (69, 760), (72, 660), (58, 500)))
s.ink(F((-86, 700), (-94, 800), (-98, 886)), (.1, 1.4, 1.4)).fill(F((-88, 720), (-94, 800), (-98, 886), (-84, 886), (-86, 800))).ink(F((36, 740), (42, 820), (44, 886)), (.1, 1.3, 1.3)).ink(F((92, 690), (102, 790), (106, 886)), (.1, 1.4, 1.4)).fill(F((93, 700), (102, 790), (106, 886), (118, 886), (108, 780)))
s = Layer('gaun', 'side', (910, 300, 1135, 940), 5)
s.ink(D((-22, 420), (-26, 600), (-40, 780)), (.1, 1.6, .1)).fill(D((-24, 500), (-26, 600), (-39, 770), (-30, 640))).ink(D((14, 480), (20, 680), (18, 886)), (.1, 1.6, 1.4)).fill(D((18, 640), (20, 740), (18, 886), (36, 886), (30, 740))).ink(D((48, 560), (60, 720), (66, 860)), (.1, 1.5, .1))
s = Layer('gaun', 'back', (1190, 300, 1492, 940), 5)
s.ink(B((-34, 340), (-40, 520), (-52, 700), (-54, 880)), (.1, 1.7, 1.3)).fill(B((-38, 480), (-41, 540), (-52, 700), (-54, 880), (-38, 880), (-42, 700))).ink(B((14, 420), (20, 600), (16, 780)), (.1, 1.6, .1)).ink(B((52, 380), (62, 580), (80, 760), (86, 886)), (.1, 1.7, 1.3)).fill(B((58, 500), (63, 590), (80, 760), (86, 886), (98, 886), (88, 740)))
# ---------------------------------------------------------------- sleeves
for part, m in (('lengan_R', -1), ('lengan_L', 1)):
    s = Layer(part, 'front', (537, 205, 657, 490) if m < 0 else (757, 205, 877, 490)); s.ink(F((m*84, 285), (m*92, 330), (m*98, 382)), (.1, 1.5, .4)).fill(F((m*85, 296), (m*92, 330), (m*98, 380), (m*86, 356))).ink(F((m*118, 372), (m*124, 408), (m*128, 440)), (.1, 1.2, .1)).ink(F((m*101, 392), (m*110, 420), (m*114, 446)), (.1, 1.1, .1))
    s = Layer(part, 'side', (965, 205, 1075, 490)); s.ink(D((-8, 280), (-14, 330), (-22, 370)), (.1, 1.4, .3)).fill(D((-10, 300), (-14, 330), (-22, 368), (-24, 340))).ink(D((26, 300), (32, 340), (30, 388)), (.1, 1.3, .1)).ink(D((6, 392), (2, 428), (4, 452)), (.1, 1.1, .1))
    s = Layer(part, 'back', (1391, 205, 1511, 490) if m < 0 else (1171, 205, 1291, 490)); s.ink(B((m*86, 290), (m*94, 340), (m*104, 392)), (.1, 1.5, .4)).fill(B((m*88, 300), (m*94, 340), (m*104, 390), (m*114, 380), (m*104, 340)))
# ---------------------------------------------------------------- her face: large eyes with lashes, thin brows, small nose, soft lips. The words are those of FACES in art.py
FACES = {
 'calm': dict(atas=.9, sudut=-1.0), 'senyum': dict(bawah=-1.7, atas=.6, alis=.8, sudut=-2.4, tengah=.9, lebar=16.4, pipi=1), 'ketawa': dict(mata='ketawa', alis=2.2, mulut='ketawa'),
 'sedih': dict(atas=2.2, luar_mata=2.6, lihat=(0, 2.2), dalam=-5.6, luar=3.4, sudut=4.6, tengah=-1.8, lebar=11.4), 'kaget': dict(atas=-2.0, bawah=1.2, iris=.82, alis=4.6, mulut='o'),
 'marah': dict(atas=1.6, bawah=-1.2, miring=4.6, dalam=6.4, luar=-2.6, rapat=1.6, sudut=4.0, tengah=-1.6, lebar=11.6, kerut=1), 'mikir': dict(atas=.4, lihat=(3.2, -2.6), alis_kiri=4.2, dalam=.8, sudut=.5, tengah=-1.2, lebar=9.6, geser=2.8), 'kedip': dict(mata='kedip', alis=.6, alis_kiri=2.0, sudut=-2.4, tengah=.9, lebar=16.4, pipi=1)}
for n in ('calm', 'senyum', 'sedih', 'kaget', 'marah', 'mikir'): FACES[n+'_merem'] = {**FACES[n], 'mata': 'merem'}
def face(name, R=44):
    E = FACES[name]; e = lambda k, d=0.: E.get(k, d); eyes = e('mata', 'buka'); mouth = e('mulut', 'tutup'); x0, y0, x1, y1 = 668, 70, 752, 152; w, h = (x1-x0)*R, (y1-y0)*R; INK = (38, 22, 20); LASH = (30, 18, 18); BROW = (66, 40, 32); M = 710.2; LIP1, LIP2, INSIDE = (182, 88, 74), (208, 116, 96), (88, 30, 30)
    lay = Image.new('RGBA', (w, h), INK+(0,)); d = ImageDraw.Draw(lay); P = lambda p: [((x-x0)*R, (y-y0)*R) for x, y in p]
    def line(p, wd, c=INK):
        k = curve(p, 60); L = np.r_[0, np.cumsum(np.hypot(*np.diff(k, axis=0).T))]; W = np.interp(L/L[-1], np.linspace(0, 1, len(wd)), wd)
        for (x, y), r in zip(P(k), W*R/2): d.ellipse([x-r, y-r, x+r, y+r], fill=c+(255,))
    def poly(p, c, smooth=True): d.polygon(P(curve(np.vstack([p, p[:1]]), 30) if smooth else p), fill=c+(255,))
    def oval(x, y, a, b, c, al=255): d.ellipse([(x-a-x0)*R, (y-b-y0)*R, (x+a-x0)*R, (y+b-y0)*R], fill=c+(al,))
    for m in (-1, 1): oval(M+m*25.0, 114.2-(1.4 if e('pipi') or mouth == 'ketawa' else 0), 6.6, 3.1, (226, 96, 78), 105 if e('pipi') or mouth == 'ketawa' else 70)          # warm cheeks
    for m in (-1, 1):
        q = lambda *p: [(M+m*(x+1.3*np.clip((x-6)/3, 0, 1)), y) for x, y in p]; kind = {'kedip': 'ketawa' if m < 0 else 'buka'}.get(eyes, eyes)
        if kind == 'ketawa':
            line(q((9.6, 103.4), (12.8, 99.0), (18.2, 96.8), (23.8, 98.4), (28.8, 103.2)), (.8, 2.1, 2.5, 2.4, 1.1), LASH); line(q((27.2, 100.8), (30.0, 99.8), (32.2, 97.6)), (1.5, 1.0, .1), LASH); line(q((28.6, 103.0), (31.4, 102.8), (33.4, 101.4)), (1.3, .9, .1), LASH); line(q((13.0, 94.0), (18.2, 92.0), (23.8, 93.6)), (.1, .6, .1))
        elif kind == 'merem':
            line(q((9.6, 102.0), (13.4, 105.4), (18.6, 106.8), (24.0, 105.6), (28.8, 101.8)), (.8, 1.9, 2.5, 2.4, 1.4), LASH); line(q((11.2, 96.6), (17.4, 94.4), (25.0, 96.4)), (.1, .6, .1))
            for a, b in (((28.2, 102.6), (32.4, 103.6)), ((25.4, 105.0), (28.8, 107.8)), ((21.8, 106.6), (23.6, 110.0))): line(q(a, tuple(np.add(a, b)/2+[.2, .3]), b), (1.3, .9, .1), LASH)
        else:
            ta, tb = e('atas'), e('bawah'); mi, lu = e('miring'), e('luar_mata'); T = lambda x, y, k: (x, y+k*(ta+mi*(1-np.clip((x-9)/19, 0, 1))+lu*np.clip((x-9)/19, 0, 1))); Bo = lambda x, y, k: (x, y+k*tb)
            top = [(10.0, 102.8), T(11.8, 97.4, .8), T(15.6, 93.4, 1), T(20.8, 93.0, 1), T(25.6, 96.0, .8), (28.4, 100.2)]; bot = [(28.4, 100.2), Bo(26.6, 105.6, .7), Bo(20.8, 108.4, 1), Bo(14.4, 107.0, 1), (10.0, 102.8)]
            mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).polygon(P(np.vstack([curve(q(*top), 30), curve(q(*bot), 30)])), fill=255); eye = Image.new('RGBA', (w, h), (247, 231, 212, 255)); keep = d; d = ImageDraw.Draw(eye); lx, ly = e('lihat', (0, 0)); g = e('iris', 1.); ix, iy = M+m*19.7+.4+lx, 100.6+ly
            oval(ix, iy, 5.9*g, 7.4*g, (44, 25, 20)); oval(ix, iy+.9, 5.0*g, 6.1*g, (104, 62, 38)); oval(ix, iy+.1, 3.2*g, 4.3*g, (28, 16, 14)); oval(ix+2.0*g, iy-3.4*g, 1.45, 1.75, (252, 244, 232)); oval(ix-2.2*g, iy+3.6*g, .8, .9, (182, 124, 84)); d = keep; lay.paste(eye, (0, 0), mask); d = ImageDraw.Draw(lay)
            line(q((29.2, 102.2), T(28.0, 98.6, .6), T(25.4, 95.2, .9), T(20.8, 92.4, 1), T(15.6, 92.6, 1), T(11.4, 96.2, .9), T(9.6, 99.8, .7)), (.9, 2.3, 2.6, 2.2, 1.7, 1.0, .3), LASH)
            for a, b in ((T(27.6, 98.2, .6), T(32.6, 94.4, .6)), (T(28.6, 100.6, .5), T(33.4, 98.4, .5)), (T(25.2, 95.4, .9), T(28.8, 91.4, .9))): line(q(a, tuple(np.add(a, b)/2+[.3, .5]), b), (1.6, 1.0, .1), LASH)      # lashes
            line(q(T(12.6, 92.6, 1), T(17.2, 89.7, .8), T(22.4, 90.0, .8), T(26.2, 92.4, 1)), (.1, .55, .55, .1)); line(q(Bo(26.4, 105.8, 1), Bo(20.6, 108.6, 1), Bo(14.6, 107.8, 1)), (.3, .65, .1))
        up = e('alis')+(e('alis_kiri') if m > 0 else 0); k = lambda *p: q(*[(x-e('rapat')*(1-(x-8)/25), y-up+e('dalam')*(1-(x-8)/25)+e('luar')*(x-8)/25) for x, y in p])
        poly(np.vstack([curve(k((8.8, 83.6), (14.4, 80.6), (21.2, 79.4), (27.6, 81.6), (32.8, 86.4)), 20), curve(k((32.8, 86.4), (27.2, 83.6), (21.0, 82.2), (14.8, 83.6), (9.2, 86.6)), 20)]), BROW, False)
        if e('kerut'): line(q((2.8, 85.5), (2.3, 88.6), (3.1, 91.2)), (.1, .8, .1))
        line(q((5.0, 114.8), (6.0, 116.4), (5.9, 118.4)), (.1, .45, .3)); line(q((4.6, 119.7), (3.2, 119.3), (1.9, 120.2)), (.3, .65, .15))
    if mouth == 'tutup':
        b = e('lebar', 12.6); c, t, X = e('sudut'), e('tengah'), M+e('geser'); mid = [(X-b, 132.4+c), (X-b*.7, 133.3+c*.45+t*.35), (X-b*.34, 133.6+c*.1+t*.85), (X, 134.2+t), (X+b*.34, 133.6+c*.1+t*.85), (X+b*.7, 133.3+c*.45+t*.35), (X+b, 132.3+c)]; k = curve(mid, 20)
        poly(np.vstack([k, curve([mid[-1], (X+b*.52, 130.7+c*.25+t*.6), (X+b*.24, 129.3+t*.8), (X, 130.2+t*.8), (X-b*.24, 129.3+t*.8), (X-b*.52, 130.7+c*.25+t*.6), mid[0]], 20)]), LIP1, False); poly(np.vstack([k, curve([mid[-1], (X+b*.62, 136.4+c*.3+t*.6), (X+b*.28, 138.7+t*.9), (X, 139.1+t*.9), (X-b*.28, 138.7+t*.9), (X-b*.62, 136.4+c*.3+t*.6), mid[0]], 20)]), LIP2, False)
        line(mid, (.5, .95, .9, 1.0, .9, .95, .5))
        if c < -1:
            for m in (-1, 1): line([(X+m*(b-.2), 129.8+c*.5), (X+m*(b+1.3), 131.2+c*.6), (X+m*(b+1.2), 133.2+c*.6)], (.1, .75, .1))
    elif mouth == 'o':
        oval(M, 136.4, 6.9, 7.3, LIP1); oval(M, 136.4, 5.6, 6.0, INK); oval(M, 136.4, 4.9, 5.3, INSIDE); mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).ellipse([(M-4.9-x0)*R, (131.1-y0)*R, (M+4.9-x0)*R, (141.7-y0)*R], fill=255); t_ = Image.new('RGBA', (w, h), INSIDE+(255,)); keep = d; d = ImageDraw.Draw(t_); oval(M, 130.4, 5.6, 3.0, (246, 236, 220)); oval(M, 142.6, 4.2, 3.6, (196, 94, 80)); d = keep; lay.paste(t_, (0, 0), mk); d = ImageDraw.Draw(lay)
    else:
        up = curve([(M-15.6, 129.6), (M-8.4, 131.2), (M, 131.8), (M+8.4, 131.2), (M+15.6, 129.6)], 40); lo = curve([(M+15.6, 129.6), (M+13, 136.8), (M+7, 142.2), (M, 143.8), (M-7, 142.2), (M-13, 136.8), (M-15.6, 129.6)], 40); mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).polygon(P(np.vstack([up, lo])), fill=255)
        ins = Image.new('RGBA', (w, h), INSIDE+(255,)); keep = d; d = ImageDraw.Draw(ins); oval(M, 145.4, 8.8, 5.8, (196, 94, 80)); poly(np.vstack([[(M-16, 126)], [(M+16, 126)], curve([(M+14.8, 131.2), (M+7.6, 134.6), (M, 135.6), (M-7.6, 134.6), (M-14.8, 131.2)], 30)]), (247, 238, 222), False); d = keep; line(up, (1.8, 2.8, 2.6, 2.8, 1.8), LIP1); line(lo, (1.8, 3.2, 3.6, 3.2, 1.8), LIP2); lay.paste(ins, (0, 0), mk); d = ImageDraw.Draw(lay); line(up, (.7, 1.0, 1.1, 1.0, .7)); line(lo, (.7, 1.0, 1.1, 1.0, .7))
        for m in (-1, 1): line([(M+m*15.8, 127.6), (M+m*17.4, 129.2), (M+m*17.4, 131.4)], (.1, .75, .1))
    lay.convert('RGBa').resize((w//2, h//2), Image.LANCZOS).convert('RGBA').save(os.path.join(A.OUT, 'face_%s.png' % name), compress_level=2)
def work(i): face(list(FACES)[-1-i]) if i < 0 else A.JOBS[i].save()
if __name__ == '__main__':
    with ProcessPoolExecutor(6) as ex: list(ex.map(work, [-1-i for i in range(len(FACES))]+list(range(len(A.JOBS)))))
    for l in A.JOBS: l.rect()
    r = [668-707, 70, 84, 82]; A.J['kepala'] = {'face': {'file': 'face_calm.png', 'rect': r}}; A.J['muka'] = {n: {'file': 'face_%s.png' % n, 'rect': r} for n in FACES}; json.dump(A.J, open(os.path.join(A.OUT, 'art.json'), 'w'), indent=1); print('ART', len(A.JOBS)+len(FACES), 'pictures')
