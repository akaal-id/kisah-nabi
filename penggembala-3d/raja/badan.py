"""The whole king for the scene engine: the head of penuh.py on a body measured from character-sheets/raja.png (front, side, back).
   python raja/badan.py  ->  raja/badan.pkl      then Blender: raja2.py  ->  www/raja2.glb        Body units: x, d (minus = front), y (down, soles 975). 1 pixel of the full-body drawing = 1.5 units."""
import os, sys, pickle, numpy as np
os.environ['KASAR'] = '1'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import penuh as P
from penuh import potong, kotak, baris_, pi, sm
H = .54; ke = lambda v: np.stack([v[:, 0]*H+2, 14-v[:, 1]*H, 307.5+(v[:, 2]-694)*H], 1); OUT = []
def arah(v): return np.stack([v[:, 0], v[:, 1], -v[:, 2]], 1)     # to right-handed axes with y up, as in Blender
def normal(V, F):
    W = arah(V); _, i, k = np.unique(np.round(W, 2), axis=0, return_index=True, return_inverse=True); k = k.ravel(); n = np.cross(W[F[:, 1]]-W[F[:, 0]], W[F[:, 2]]-W[F[:, 0]]); N = np.zeros((len(i), 3)); [np.add.at(N, k[F[:, j]], n) for j in range(3)]; N = N[k]; return N/(np.linalg.norm(N, axis=1)[:, None]+1e-9)
def bagian(nama, warna, V, F, N, garis=0., tulang='', V2=None, isi=True):
    W = arah(V); fn = np.cross(W[F[:, 1]]-W[F[:, 0]], W[F[:, 2]]-W[F[:, 0]]); balik = (fn*N[F].mean(1)).sum(1) < 0; F = F.copy(); F[balik] = F[balik][:, ::-1]; OUT.append(dict(nama=nama, warna=warna, V=V, F=F, garis=garis if np.ndim(garis) else np.full(len(V), float(garis)), tulang=tulang, V2=V2, isi=isi))
# ---- head, beard, crown, collar from penuh.py
WARNA = {P.C['kulit']: 'kulit', P.C['hidung']: 'hidung', P.C['rambut']: 'rambut', P.UBAN: 'uban', P.C['emas']: 'emas', (198, 143, 72): 'emas_gelap', (66, 36, 30): 'tinta', (246, 222, 186): 'putih', (66, 36, 32): 'tinta', (92, 38, 34): 'mulut'}
for b in P.OUT:
    n = b['nama']
    if n in ('mantel', 'jubah', 'jubah_gelap', 'garis_jubah', 'tepi_mantel', 'lipat_jubah', 'lipat_mantel'): continue
    N = b['N']*[1, -1, -1]; t = 'kerah' if 'kerah' in n else 'leher' if n == 'leher' else 'kepala'; bagian(n, WARNA[tuple(int(c) for c in b['warna'])], ke(b['V']), b['F'], N, 1.*b['T'] if b['garis'] else 0, t, ke(b['V2']) if b['grup'] else None, b['isi']); OUT[-1]['grup'] = b['grup']
# ---- robe and cloak: rings from the collar over the shoulders to the hem (half width, front, back, height at the side, in front, behind)
n = 241; az = np.linspace(-pi, pi, n); sn, cs = np.sin(az), np.cos(az)
kr = ke(P.L0['kerah']['V']).reshape(33, 320, 3)[:32].mean(0); ka = np.arctan2(kr[:, 0]-2, -(kr[:, 1]-10)); o = np.argsort(ka); K0 = np.stack([np.interp(az, np.r_[ka[o]-2*pi, ka[o], ka[o]+2*pi], np.tile(kr[o, j], 3)) for j in range(3)], 1)
def cincin(hw, f, b, ys, yf=None, yb=None, p=1.): yf, yb = ys if yf is None else yf, ys if yb is None else yb; c = 5.; return np.stack([hw*np.sign(sn)*np.abs(sn)**p, np.where(cs > 0, c+(f-c)*np.abs(cs)**p, c+(b-c)*np.abs(cs)**p), ys+(yf-ys)*np.maximum(cs, 0)**1.6+(yb-ys)*np.maximum(-cs, 0)**1.6], 1)
def kain(R, baris, lipat):
    R = np.array(R); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=2).mean(1))]; s = np.linspace(0, L[-1], baris); m = np.gradient(R, L, axis=0); i = np.clip(np.searchsorted(L, s, 'right')-1, 0, len(L)-2); h = (L[i+1]-L[i])[:, None, None]; t = ((s-L[i])[:, None, None])/h
    G = (2*t**3-3*t**2+1)*R[i]+(t**3-2*t**2+t)*h*m[i]+(-2*t**3+3*t**2)*R[i+1]+(t**3-t**2)*h*m[i+1]; y = G[..., 2]; a, b, fase = lipat; w = a*sm(y, 520, 930)*np.cos(b*az[None]+fase+.6*np.sin(y*.006)); G[..., 0] += w*sn; G[..., 1] -= w*cs; return G
JB = kain([K0*[.97, .97, 1], cincin(110, -108, 90, 236, 338, 236), cincin(138, -132, 108, 236, 362, 256), cincin(150, -152, 112, 300, 392, 300), cincin(152, -170, 114, 440), cincin(158, -184, 116, 570), cincin(166, -188, 118, 740), cincin(184, -195, 122, 890), cincin(190, -199, 124, 953)], 90, (4, 9, .4))
MT = kain([K0*[1.0, 1.0, 1]-[0, 0, 3], cincin(120, -116, 98, 224, 330, 226), cincin(150, -138, 122, 220, 350, 240), cincin(174, -150, 138, 246, 376, 272), cincin(172, -156, 148, 330, 412, 340), cincin(172, -162, 154, 440), cincin(186, -167, 160, 560), cincin(208, -170, 165, 650), cincin(236, -174, 171, 760), cincin(262, -178, 180, 890), cincin(270, -180, 184, 958)], 96, (6, 8, 1.1))
def rata(G): V = G.reshape(-1, 3); F = kotak(len(G), G.shape[1]); N = normal(V, F); N = N if (N*arah(V-[0, 5, 0])*[1, 1, 0]).sum() > 0 else -N; return V, F, N
V, F, N = rata(JB); JV, JN = V, N; bagian('jubah', 'jingga', V, F, N, 1., 'kain'); OUT[-1]['tepi_bayang'] = 1
V, F, N = rata(MT); MV, MN = V, N; buka = lambda y: np.interp(y, [300, 330, 440, 560, 740, 958], [122, 126, 140, 150, 160, 172]); (mv, mn, mf), _ = potong(V, N, F, np.where(V[:, 1] < -8, np.abs(V[:, 0])-buka(V[:, 2]), 40)); bagian('mantel', 'mantel', mv, mf, mn, 1., 'kain')
dalam = mv-np.stack([mn[:, 0], mn[:, 1], -mn[:, 2]], 1)*3; bagian('mantel_dalam', 'mantel_gelap', dalam, mf[:, ::-1], -mn, 0, 'kain')
# ---- pen strokes on the cloth, in pixels of the full-body drawing
def tempel(V, N, Q, muka, up=1.2):                        # Q = (place across, height) seen from the front (muka 'd'), the side ('s', his left; 'S', his right) or behind ('b')
    Q = np.array(Q, float); k, j, tanda = dict(d=(0, 1, -1), b=(0, 1, 1), s=(1, 0, 1), S=(1, 0, -1))[muka]; a = V[N[:, j]*tanda > .15]; q = np.stack([Q[:, 0], Q[:, 1]], 1); d = (a[None, :, k]-q[:, None, 0])**2+(a[None, :, 2]-q[:, None, 1])**2; i = np.argpartition(d, 5, 1)[:, :5]; w = 1/(np.take_along_axis(d, i, 1)+2); z = (a[i, j]*w).sum(1)/w.sum(1)+tanda*up; r = np.empty((len(Q), 3)); r[:, k] = Q[:, 0]; r[:, j] = z; r[:, 2] = Q[:, 1]; return r
def pena(warna, Q, w, tulang):
    T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; a = np.cross(T, [.03, 1., .02]); a /= np.linalg.norm(a, axis=1)[:, None]+1e-9; c = np.cross(T, a); r = np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(w)), w)/2; k = np.arange(7)*pi/3; q = np.cos(k)[None, :, None]*a[:, None]+np.sin(k)[None, :, None]*c[:, None]; bagian('garis', warna, (Q[:, None]+r[:, None, None]*q).reshape(-1, 3), kotak(len(Q), 7), arah(q.reshape(-1, 3)), 0, tulang)
yb = lambda s: 975-(857-s)*1.5; dp = lambda L: [((x-687)*1.5, yb(y)) for x, y in L]; bl = lambda L: [(-(x-1325)*1.5, yb(y)) for x, y in L]; sp = lambda L: [((x-1018)*1.5+14, yb(y)) for x, y in L]
for L_, w in (([(645, 440), (625, 470), (611, 505)], (.4, 2.2, .4)), ([(726, 440), (738, 455), (748, 472)], (.4, 2, .4)), ([(616, 655), (620, 730), (636, 790), (658, 822)], (.4, 2.2, 2.4, .4)), ([(762, 590), (758, 660), (735, 752)], (.4, 2.2, .4)), ([(778, 720), (764, 780), (742, 815)], (.4, 2.2, .4)), ([(690, 700), (694, 760), (690, 830)], (.4, 1.6, .4))): pena('tinta', tempel(JV, JN, baris_(dp(L_), 22), 'd'), w, 'kain')
for L_, w in (([(1262, 440), (1228, 520), (1192, 700), (1184, 820)], (.5, 3, 6, 1)), ([(1300, 520), (1272, 640), (1262, 740)], (.4, 2.6, .5)), ([(1400, 440), (1418, 560), (1448, 700), (1466, 820)], (.5, 3, 6, 1)), ([(1385, 600), (1382, 700), (1366, 780)], (.4, 2.4, .5)), ([(1335, 640), (1340, 740), (1332, 830)], (.4, 2.4, .5))): pena('mantel_gelap', tempel(MV, MN, baris_(bl(L_), 26), 'b'), np.array(w)*1.4, 'kain')
for m in 'sS':
    for L_, w in (([(1062, 640), (1078, 740), (1096, 835)], (.5, 5, 1)), ([(985, 660), (992, 760), (1004, 835)], (.5, 5, 1)), ([(1090, 470), (1098, 600), (1104, 700)], (.4, 3, .5))): pena('mantel_gelap', tempel(MV, MN, baris_(sp(L_), 22), m), np.array(w)*1.4, 'kain')
# ---- sleeves (his left arm, x > 0), shoulder of the cloak over them, ivory cuffs
def tabung(rows, nb, nk=57, p=.94):
    q = np.array(rows, float); s = np.linspace(0, len(q)-1, nb); q = np.stack([np.convolve(np.pad(np.interp(np.linspace(0, len(q)-1, nb*4), range(len(q)), q[:, j]), 9, mode='reflect', reflect_type='odd'), np.hanning(21)[1:-1]/np.hanning(21).sum(), 'valid')[::4] for j in range(6)], 1); a = np.linspace(-pi, pi, nk); c, s_ = np.cos(a), np.sin(a); f = lambda t: np.sign(t)*np.abs(t)**p
    return np.stack([np.stack([(xo+xi)/2+(xo-xi)/2*f(c), d+h*f(s_), (yo+yi)/2+(yo-yi)/2*f(c)], 1) for xo, yo, xi, yi, d, h in q])
LG = tabung([(182, 216, 160, 216, 14, 8), (212, 224, 146, 230, 14, 30), (234, 246, 146, 256, 14, 44), (248, 292, 156, 300, 13, 52), (257, 350, 170, 352, 12, 55), (268, 410, 185, 412, 11, 55), (282, 470, 196, 474, 8, 53), (289, 512, 202, 520, 3, 49), (287, 534, 206, 541, 0, 45)], 60); ujung = LG[0].mean(0)[None, None].repeat(57, 1); LG = np.concatenate([ujung, LG])
def lengan(G): V = G.reshape(-1, 3); F = kotak(len(G), G.shape[1]); N = normal(V, F); c = G.mean(1)[:, None].repeat(G.shape[1], 1).reshape(-1, 3); return V, F, (N if (N*arah(V-c)).sum() > 0 else -N)
V, F, N = lengan(LG); (tv, tn, tf), (lv, ln, lf) = potong(V, N, F, 286+(V[:, 0]-150)*.50-V[:, 2]); MS = tabung([(294, 510, 200, 517, 3, 53), (296, 522, 199, 529, 2, 54), (294, 548, 201, 555, 0, 53), (290, 566, 206, 572, -2, 49), (276, 566, 220, 572, -2, 36)], 24); cv, cf, cn = lengan(MS)
for s in (1, -1):
    z = np.array([s, 1, 1]); k = 'L' if s > 0 else 'R'; pt = np.stack([np.linspace(-.92*pi, .92*pi, 40)]*1)[0]; tp = tv+np.stack([tn[:, 0], tn[:, 1], -tn[:, 2]], 1)*3
    for nm, wr, v, f, nn, g in (('lengan', 'jingga', lv, lf, ln, 1.), ('bahu', 'mantel', tp, tf, tn, 1.), ('manset', 'gading', cv, cf, cn, 1.)): bagian(nm+'_'+k, wr, v*z, f, nn*z, g, 'lengan_'+k)
    for L_, w in (([(846, 470), (842, 500), (832, 532)], (.4, 2.2, .4)), ([(866, 500), (862, 520), (852, 540)], (.4, 2, .4))): Q = tempel(lv, ln, baris_(dp(L_), 16), 'd'); pena('tinta', Q*z, w, 'lengan_'+k)
# ---- few meshes: same bones, colour, movement and outline together
G = {}
for b in OUT: G.setdefault((b['tulang'], b['warna'], b.get('grup', ''), b['isi'], bool(b['garis'].max() > 0), b['nama'] if b['nama'].startswith(('mantel', 'jubah')) else ''), []).append(b)
R = []
for (t, w, g, isi, ink, _), L_ in G.items():
    o = np.cumsum([0]+[len(b['V']) for b in L_]); V = np.concatenate([b['V'] for b in L_]); R.append(dict(nama='%s_%s_%s%s%s' % (t or 'x', w, g or 'diam', '' if isi else '_tepi', '_ink' if ink else ''), warna=w, tulang=t, grup=g, isi=isi, V=V, F=np.concatenate([b['F']+a for b, a in zip(L_, o)]), Z=np.concatenate([b['garis'] for b in L_]), V2=np.concatenate([b['V2'] for b in L_]) if g else None))
    if _ : R[-1]['nama'] = _
pickle.dump(R, __import__('gzip').open('raja/badan.pkl', 'wb')); print(len(R), 'bagian', sum(len(r['F']) for r in R), 'segitiga')
