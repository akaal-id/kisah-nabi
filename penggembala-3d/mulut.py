"""Mouths for talking, for every person.   python mulut.py [person ...]  ->  www/art*/mulut_<mood>_<shape>.png + mulut.json
A small picture that replaces the lower part of the face (below the nose) while somebody talks; eyes and brows stay those of the chosen face.
Shapes: diam (closed: m b p), a, e, i, o, u, k (other consonants). Moods: biasa, senyum, sedih. www/gerak.js picks them from the text."""
import os, sys, json, numpy as np
from math import pi
from PIL import Image, ImageDraw
from concurrent.futures import ProcessPoolExecutor
from art import curve
HERE = os.path.dirname(os.path.abspath(__file__)); X0, Y0, X1, Y1, R, M = 684, 123, 736, 153, 44, 710.2; INK = (38, 22, 20)
# half width, corner of the mouth, middle of the closed mouth, colours of upper and lower lip (None = only a line), mark under the lip
ORANG = {'penggembala': dict(d='art', b=16.2, c=130.8, m=134.8, bibir=None, bawah=(86, 45, 28)), 'perempuan': dict(d='art-perempuan', b=12.6, c=132.3, m=134.0, bibir=((182, 88, 74), (208, 116, 96)), bawah=None), 'musafir': dict(d='art-musafir', b=12.8, c=131.6, m=135.0, bibir=(None, (158, 84, 58)), bawah=None),
         'sarakhsi': dict(d='art-sarakhsi', b=6.9, c=136.4, m=137.6, bibir=None, bawah=None, buka=.60, pena=.62, tinta=(92, 54, 46), lipat=False),
         'murid_1': dict(d='art-murid_1', b=9.6, c=136.4, m=136.9, bibir=None, bawah=None, buka=.8, pena=.8, tinta=(88, 50, 42), lipat=False), 'murid_2': dict(d='art-murid_2', b=12.4, c=127.4, m=129.8, bibir=None, bawah=None, buka=.95, pena=.85, tinta=(88, 50, 42), lipat=False),
         'murid_3': dict(d='art-murid_3', b=10.4, c=134.8, m=136.8, bibir=None, bawah=None, buka=.95, pena=.85, tinta=(88, 50, 42), lipat=False)}; import orang_raja; ORANG.update(orang_raja.MULUT)          # buka: how far the mouth opens, small between moustache and beard
BENTUK = {'diam': None, 'a': (.86, -1.3, 8.6, 2.5, 1), 'e': (.98, -.8, 5.2, 2.4, 0), 'i': (1.05, -.6, 3.8, 2.3, 0), 'o': (.56, -1.6, 6.8, 0, 0), 'u': (.40, -.9, 4.4, 0, 0), 'k': (.92, -.3, 2.6, 1.6, 0)}          # width, upper lip up, lower lip down, teeth, tongue
RASA = {'biasa': (0, 1.), 'senyum': (-1.9, 1.10), 'sedih': (2.3, .94)}                       # corners down, width
def gambar(orang, rasa, nama):
    O = ORANG[orang]; INK = O.get('tinta', (38, 22, 20)); bk = O.get('buka', 1.); w, h = (X1-X0)*R, (Y1-Y0)*R; im = Image.new('RGBA', (w, h), INK+(0,)); d = ImageDraw.Draw(im); P = lambda p: [((x-X0)*R, (y-Y0)*R) for x, y in p]; dc, kw = RASA[rasa]; dc *= bk; b, c, m = O['b']*kw, O['c']+dc, O['m']+(.5 if dc < 0 else -.6 if dc > 0 else 0)
    def garis(d, p, wd, col=None):
        col = col or INK
        k = curve(p, 60); L = np.r_[0, np.cumsum(np.hypot(*np.diff(k, axis=0).T))]; W = np.interp(L/L[-1], np.linspace(0, 1, len(wd)), wd)
        for (x, y), r in zip(P(k), W*O.get('pena', 1.)*R/2): d.ellipse([x-r, y-r, x+r, y+r], fill=col+(255,))
    isi = lambda d, p, col: d.polygon(P(p), fill=col+(255,)); q = BENTUK[nama]; l1, l2 = O['bibir'] or (None, None); mid = lambda b, c, m: [(M-b, c), (M-b*.7, c+(m-c)*.62), (M-b*.34, m-.25), (M, m), (M+b*.34, m-.25), (M+b*.7, c+(m-c)*.62), (M+b, c)]
    if q is None:
        k = mid(b, c, m)
        if l1: isi(d, np.vstack([curve(k, 20), curve([k[-1], (M+b*.52, m-3.4+dc*.25), (M+b*.24, m-4.8), (M, m-3.9), (M-b*.24, m-4.8), (M-b*.52, m-3.4+dc*.25), k[0]], 20)]), l1)
        if l2: isi(d, np.vstack([curve(k, 20)[8:-8], curve([(M+b*.72, m+1.2+dc*.2), (M+b*.3, m+4.4), (M, m+4.9), (M-b*.3, m+4.4), (M-b*.72, m+1.2+dc*.2)], 20)]), l2)
        garis(d, k, (.4, .95, 1.0, 1.05, 1.0, .95, .4)); lo = m+1.6
    else:
        f, up, dn, gigi, lidah = q; up, dn, gigi = up*bk, dn*bk, gigi*bk; B = b*f; bulat = f < .7; cc = m+(dn+up)*.42 if bulat else c+(m-c)*.35+dn*.10; yu, yl = m+up-(1.2 if bulat else 0), m+dn
        U = curve([(M-B, cc), (M-B*.78, yu+(cc-yu)*.36), (M-B*.36, yu+.1), (M, yu+.45), (M+B*.36, yu+.1), (M+B*.78, yu+(cc-yu)*.36), (M+B, cc)], 40); Lw = None if bulat else curve([(M+B, cc), (M+B*.80, yl-(yl-cc)*.34), (M+B*.42, yl-.35), (M, yl), (M-B*.42, yl-.35), (M-B*.80, yl-(yl-cc)*.34), (M-B, cc)], 40)
        if bulat: a = np.linspace(pi, 2*pi, 60); ry1, ry2 = cc-yu+.6, yl-cc; U = np.stack([M+B*np.cos(a), cc+ry1*np.sin(a)+.5*np.exp(-((np.cos(a))/.22)**2)], 1); Lw = np.stack([M+B*np.cos(a[::-1]), cc-ry2*np.sin(a)], 1)                      # round mouth
        if l1: garis(d, U, (1.6, 3.4, 3.4, 3.6, 3.4, 3.4, 1.6), l1)
        if l2: garis(d, Lw, (1.4, 3.2, 3.9, 4.1, 3.9, 3.2, 1.4), l2)
        t = Image.new('RGBA', (w, h), (84, 30, 28, 255)); e = ImageDraw.Draw(t); mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).polygon(P(np.vstack([U, Lw])), fill=255)
        if lidah: e.ellipse([(M-B*.62-X0)*R, (yl-3.2-Y0)*R, (M+B*.62-X0)*R, (yl+4-Y0)*R], fill=(192, 92, 78, 255))
        if gigi: isi(e, np.vstack([[(M-B-2, yu-6), (M+B+2, yu-6)], curve([(M+B*.95, cc+gigi*.2), (M+B*.5, yu+gigi*.95), (M, yu+gigi*1.12), (M-B*.5, yu+gigi*.95), (M-B*.95, cc+gigi*.2)], 30)]), (246, 236, 220))
        im.paste(t, (0, 0), mk); d = ImageDraw.Draw(im); garis(d, U, (.6, 1.05, 1.15, 1.2, 1.15, 1.05, .6)); garis(d, Lw, (.6, .9, .95, 1.0, .95, .9, .6)); lo = yl
    if O['bawah']: garis(d, [(M-4.6, lo+4.3), (M, lo+5.1), (M+4.6, lo+4.3)], (.1, 1.5, .1), O['bawah'])
    if dc < 0 and O.get('lipat', True):
        for s in (-1, 1): garis(d, [(M+s*(b-.3), c-2.6), (M+s*(b+1.2), c-1.2), (M+s*(b+1.1), c+.8)], (.1, .75, .1))
    im = im.convert('RGBa').resize((w//2, h//2), Image.LANCZOS); Image.frombytes('RGBA', im.size, im.tobytes()).save(os.path.join(HERE, 'www', O['d'], 'mulut_%s_%s.png' % (rasa, nama)), compress_level=2)
def kerja(a): gambar(*a)
if __name__ == '__main__':
    ORANG_ = {o: v for o, v in ORANG.items() if len(sys.argv) < 2 or o in sys.argv[1:]}
    with ProcessPoolExecutor(6) as ex: list(ex.map(kerja, [(o, r, n) for o in ORANG_ for r in RASA for n in BENTUK]))
    for o in ORANG_.values(): json.dump({'rect': [X0-707, Y0, X1-X0, Y1-Y0], 'nama': ['%s_%s' % (r, n) for r in RASA for n in BENTUK]}, open(os.path.join(HERE, 'www', o['d'], 'mulut.json'), 'w'))
    print('MOUTHS', len(ORANG_)*len(RASA)*len(BENTUK))
