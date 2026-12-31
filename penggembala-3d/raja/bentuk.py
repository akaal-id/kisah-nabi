"""Build the king's head in 3D from the split drawing: width per row from the front view, depth per row from the side view, and a small sideways correction so that the three-quarter view gets its drawn outline too. The drawing itself becomes the surface colour.
   python raja/bentuk.py  ->  www/kepala/raja.json, raja.bin, <part>.png      Units: X right (0 = middle), D forward (0 = ear), Y down, in sheet pixels."""
import os, json, numpy as np, cv2
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
im = cv2.imread('../character-sheets/raja-muka.png'); H, W = im.shape[:2]; L = np.load('raja/bagian.npz')['L'].astype(int); pi = np.pi
B = {n: i+1 for i, n in enumerate(['latar', 'mahkota', 'kulit', 'alis', 'hidung', 'telinga', 'rambut', 'janggut', 'kerah', 'jubah', 'mantel', 'leher'])}
C = dict(hidung=(228, 128, 88), kulit=(244, 165, 118), rambut=(99, 68, 60), emas=(225, 169, 86), jingga=(223, 113, 54), mantel=(101, 63, 57)); YY, XX = np.mgrid[:H, :W]
dekat = lambda c, r=26: (np.abs(im[..., ::-1].astype(int)-np.array(c)).max(2) < r)
L[dekat(C['emas'], 22) & (YY > 505)] = B['kerah']; L[dekat(C['emas'], 22) & (YY < 400) & (L != B['kulit'])] = B['mahkota']; L[dekat((205, 204, 209), 9)] = B['latar']; L[dekat((205, 204, 209), 40) & (YY < 505) & ~np.isin(L, [B['kulit'], B['alis'], B['telinga'], B['hidung']])] = B['latar']
lt = dekat((205, 204, 209), 25) & (L == B['latar']); L[(L == B['latar']) & ~lt] = 0; k_ = L.copy()   # ink on the outside belongs to the part, so the outline is clean
for _ in range(6): n_ = cv2.dilate(np.where(L == B['latar'], 0, k_).astype(np.float32), np.ones((3, 3))).astype(int); k_ = np.where(k_ == 0, n_, k_)
L = np.where(k_ == 0, B['latar'], k_)
a = dekat(C['rambut'], 16); L[a & (L == B['kerah']) & (YY < 700)] = B['janggut']; L[a & (L == B['latar'])] = B['rambut']; L[dekat(C['kulit'], 20) & (L == B['mahkota'])] = B['kulit']
dk = lambda n, r=11: cv2.dilate((L == B[n]).astype(np.uint8), np.ones((r, r))) > 0
L[(L == B['rambut']) & dk('mahkota') & dk('latar') & (YY < 345)] = B['mahkota']; TINTA = im.sum(2) < 300; DEKAT_BIBIR = TINTA & dk('mahkota', 9) & (cv2.dilate(np.isin(L, [B['kulit'], B['rambut']]).astype(np.uint8), np.ones((9, 9))) > 0) & (YY > 296) & ~dk('latar', 17)
CX, YAW = (257, 750, 1235), 35.; c35, s35 = np.cos(np.radians(YAW)), np.sin(np.radians(YAW)); JEND = ((0, 512), (516, 1026), (1030, 1536))
def rapi(a, r=2):                                         # drop single jumps, then soften a little
    a = np.asarray(a, float); a = np.median(np.stack([np.roll(np.pad(a, 4, mode='edge'), j) for j in range(-3, 4)]), 0)[4:-4]; k = np.hanning(2*r+3); k /= k.sum(); return np.convolve(np.pad(a, r+1, mode='edge'), k, 'valid')
def tepi(lab, v, y0=0, y1=H, xa=None, xb=None, mentah=False):           # leftmost and rightmost pixel per row, seen from the middle of the view
    a, b = JEND[v]; a, b = (xa or a), (xb or b); m = np.isin(L[:, a:b], [B[q] for q in lab]); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5))) > 0; m = (cv2.medianBlur((np.abs(im[:, a:b].astype(int)-np.array([209, 204, 205])).max(2) > 28).astype(np.uint8), 5) > 0) if mentah else m; m[:y0] = m[y1:] = 0; r = m.any(1); K = np.arange(b-a); l = np.where(r, m.argmax(1), 0)+a-CX[v]; k = b-1-m[:, ::-1].argmax(1)-CX[v]; ys = np.flatnonzero(r); rp = (lambda a: a.astype(float)) if mentah else rapi; return ys, rp(l[ys])+2, rp(k[ys])-2
def garis(P): P = np.array(P, float); return lambda y: np.interp(y, P[:, 0], P[:, 1])
def jaring(nb, nk): i = np.arange((nb-1)*nk).reshape(nb-1, nk); q = np.roll(i, -1, 1); return np.concatenate([np.stack([i, q, q+nk], -1).reshape(-1, 3), np.stack([i, q+nk, i+nk], -1).reshape(-1, 3)])
def cincin(ys, xl, xr, db, df, n=240, p=1., tutup=True):
    a = np.arange(n)*2*pi/n; s, c = np.sin(a), np.cos(a); f = lambda t: np.sign(t)*np.abs(t)**p; V = np.stack([((xl+xr)/2)[:, None]+((xr-xl)/2)[:, None]*f(s), ((db+df)/2)[:, None]+((df-db)/2)[:, None]*f(c), np.repeat(ys[:, None].astype(float), n, 1)], -1)
    if tutup: k0, k1 = V[0].mean(0), V[-1].mean(0); V = np.concatenate([[k0+(V[0]-k0)*q-[0, 0, 3*(1-q*q)] for q in (.001, .5, .85)], V, [k1+(V[-1]-k1)*q+[0, 0, 3*(1-q*q)] for q in (.85, .5, .001)]])
    return V.reshape(-1, 3), jaring(len(V), n)
def putar(V, F):                                          # corners in outward order, so that the page knows front from back
    n = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); return F if (n*(V[F].mean(1)-V.mean(0))).sum() > 0 else F[:, ::-1]
def normal(V, F):
    _, i, k = np.unique(np.round(V, 2), axis=0, return_index=True, return_inverse=True); k = k.ravel(); n = np.cross(V[F[:, 1]]-V[F[:, 0]], V[F[:, 2]]-V[F[:, 0]]); N = np.zeros((len(i), 3)); [np.add.at(N, k[F[:, j]], n) for j in range(3)]; N = N[k]; N /= np.linalg.norm(N, axis=1)[:, None]+1e-9
    return N if (N*(V-V.mean(0))).sum(1).mean() > 0 else -N
def kor_tepi(V, Q, kiri=True, kanan=True, n=0):                # sideways shift at the three-quarter angle: own outline per row -> drawn outline per row
    ys, l, r = Q; o = []
    for sg in (1, -1):
        u = c35*V[:, 0]*sg+s35*V[:, 1]; b = np.round(V[:, 2]/2).astype(int); lo, hi = np.full(b.max()+2, 1e9), np.full(b.max()+2, -1e9); np.minimum.at(lo, b, u); np.maximum.at(hi, b, u); lo, hi = lo[b], hi[b]
        if n: q = u.reshape(-1, n); lo, hi = np.repeat(q.min(1), n), np.repeat(q.max(1), n)
        dl, dr = np.interp(V[:, 2], ys, l)-lo, np.interp(V[:, 2], ys, r)-hi
        if not kiri: dl = dr if kiri is False else 0*dl
        if not kanan: dr = dl if kanan is False else 0*dr
        t = np.clip((u-lo)/np.maximum(hi-lo, 1e-6), 0, 1); o.append(sg*(dl+(dr-dl)*t))
    return np.stack(o, 1)
BAG = []
def tekstur(nama, boleh, isi, tebal=3, simpan=None):      # the drawing where the part (or an allowed neighbour) is visible, flat colour elsewhere
    m = np.isin(L, [B[q] for q in boleh]); a = cv2.erode(m.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2*tebal+1,)*2)) > 0
    if simpan is not None: a |= (simpan & m) if nama != 'mahkota' else simpan
    t = im.copy(); d, i = cv2.distanceTransformWithLabels((~a).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL); peta = np.zeros(i.max()+1, int); peta[i[a]] = L[a]; near = peta[i]
    for k, w in isi.items(): t[(~a) & (near == B[k])] = w[::-1]
    cv2.imwrite(f'www/kepala/{nama}.png', t)
def masuk(V, batas): k = V[:, 2] < batas; V[:, 2] = np.maximum(V[:, 2], batas); V[k, 0] *= .86; V[k, 1] = 13+(V[k, 1]-13)*.86   # what goes under the crown also goes inside it
def simpan(nama, V, F, kor, warna, geser=0, garis_=2.5, mundur=1, dalam=0, tb=None, koy=None): F = putar(V, F); BAG.append(dict(T=tb if tb is not None else np.ones(len(V)), Y=koy if koy is not None else np.zeros((len(V), 3)), nama=nama, V=V, F=F, N=normal(V, F), K=kor if kor is not None else np.zeros((len(V), 2)), warna=warna, geser=[dalam, geser], garis=garis_, mundur=mundur))
g = lambda x, c, s: np.exp(-((x-c)/s)**2)
def halus(a, r): k = np.hanning(2*r+3); k /= k.sum(); return np.convolve(np.pad(a, r+1, mode='edge'), k, 'valid')
sm = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
# ---- crown
fy, fl, fr = tepi(['mahkota'], 0, 100, 352, mentah=True); sy, sl, sr = tepi(['mahkota'], 2, 100, 396, mentah=True); qy, ql, qr = tepi(['mahkota'], 1, 100, 384, mentah=True)
def terus(y, v, yy, akhir, lurus):                       # round top as drawn, below that one clean slightly curved edge, carried on under the rim
    k = (y >= lurus) & (y <= akhir); p = np.polyfit(y[k], v[k], 2 if k.sum() > 60 else 1); s = np.polyder(np.poly1d(p))(akhir); f = np.where(yy <= akhir, np.polyval(p, yy), np.polyval(p, akhir)+s*(yy-akhir)); w = sm(yy, lurus-5, lurus+25); return halus(np.interp(yy, y, v), 3)*(1-w)+f*w
y = np.arange(max(fy[0], sy[0]), 402, 1.5); V, F = cincin(y, terus(fy, fl, y, 316, 195), terus(fy, fr, y, 316, 195), terus(sy, sl, y, 385, 250), terus(sy, sr, y, 300, 185))
m = L[:, 1030:1536] == B['mahkota']; k = np.flatnonzero(m[250:].any(0)); bw = H-1-m[::-1].argmax(0); d = k+1030-CX[2]; bw = bw[k]; ok = (d > -86) & (d < 150); BIB = np.polyfit(d[ok], bw[ok], 3); bibir = lambda D: np.polyval(BIB, np.clip(D, -88, 155))
V0 = V.copy(); Z = V.reshape(-1, 240, 3); lw = Z[:, :, 2]-bibir(Z[:, :, 1]); IC = np.full(240, len(Z))
for j in range(240):                                      # end every strip exactly on the rim, then turn inwards
    i = np.flatnonzero(lw[:, j] > 0)
    if len(i): i = IC[j] = i[0]; t = lw[i-1, j]/(lw[i-1, j]-lw[i, j]); P = Z[i-1, j]+(Z[i, j]-Z[i-1, j])*t; m_ = len(Z)-i; q = np.linspace(0, .5, m_)[:, None]; Z[i:, j] = P+(np.array([0, 13, P[2]])-P)*q-np.array([0, 0, 6])*q
V = Z.reshape(-1, 3); yq = np.arange(130, 402); KM = kor_tepi(V0, (yq, terus(qy, ql, yq, 368, 245), terus(qy, qr, yq, 300, 188)), n=240)
def bibir_gambar(v):                                      # the rim as drawn in one view: column -> height
    a, b = JEND[v]; m = L[:420, a:b] == B['mahkota']; k = np.flatnonzero(m[200:].sum(0) > 30); z = 419-m[::-1].argmax(0)[k]; x = k+a-CX[v]; p = np.polyfit(x[4:-4], z[4:-4], 6); return lambda u: np.polyval(p, np.clip(u, x[4], x[-5]))
K3 = KM.reshape(-1, 240, 2)
for j in range(240): K3[IC[j]:, j] = K3[IC[j]-1, j]
kr = lambda Z: sum(np.roll(Z, j, 1)*w for j, w in zip(range(-9, 10), np.hanning(21)[1:-1]))/np.hanning(21).sum(); KM = kr(K3).reshape(-1, 2); KY = np.zeros((len(V), 3)); bv = bibir(V[:, 1]); naik = sm(V[:, 2]-bv, -95, 0)
for j, (v, sg, c_, s_) in enumerate(((0, 1, 1, 0), (1, 1, c35, s35), (1, -1, c35, s35))): u = c_*V[:, 0]*sg+s_*V[:, 1]+(KM[:, j-1]*sg if v else 0); z = c_*(V[:, 1]-13)-s_*V[:, 0]*sg; KY[:, j] = (bibir_gambar(v)(u)-3-bv)*naik*sm(z, -30, 25)
KY = kr(np.clip(KY, -28, 28).reshape(-1, 240, 3)).reshape(-1, 3); simpan('mahkota', V, F, KM, C['emas'], 0, dalam=14, koy=KY); tekstur('mahkota', ['mahkota'], dict(mahkota=C['emas'], kulit=C['emas'], rambut=C['emas']), 4, DEKAT_BIBIR)
# ---- skin
py, _, pr = tepi(['kulit', 'hidung'], 2, 312, 466); pk = (py < 362) | (py > 430); pr = np.where(py > 430, halus(pr, 5), pr); prof = lambda y: np.interp(y, np.r_[280, 300, py[py < 362], 374, 414, py[py > 430], 500, 560], np.r_[120, 146, pr[py < 362], 167, 172, pr[py > 430], 168, 120])
KEP = garis([(280, 108), (300, 115), (335, 119), (372, 114), (400, 117), (432, 121), (480, 118), (520, 100), (560, 80)]); DAS = garis([(280, 120), (300, 146), (320, 160), (345, 168), (372, 157), (400, 164), (435, 171), (480, 166), (520, 150), (560, 120)])
def muka(X, Y): return DAS(Y)*np.sqrt(np.maximum(1-(np.abs(X)/KEP(Y))**2, 0))**.9+(prof(Y)-DAS(Y))*g(X, 0, 38)-6*g(np.abs(X), 45, 26)*g(Y, 376, 15)+11*g(np.abs(X), 74, 28)*g(Y, 438, 30)
y = np.arange(284, 560, 2.); V, F = cincin(y, -KEP(y), KEP(y), -90+0*y, 90+0*y); k = V[:, 1] > 0; V[k, 1] = np.maximum(muka(V[k, 0], V[k, 2]), 0); masuk(V, bibir(V[:, 1])-5)
qy, ql, qr = tepi(['kulit'], 1, 318, 470, 700); qr = halus(np.where((qy > 330) & (qy < 366), np.interp(qy, [330, 366], [148, 152]), qr), 4)
def kor_muka(V):
  K = np.zeros((len(V), 2))
  for j, sg in enumerate((1, -1)):
    u = c35*V[:, 0]*sg+s35*V[:, 1]; jauh = np.array([(c35*np.linspace(0, 119, 120)+s35*muka(np.linspace(0, 119, 120), np.full(120, q))).max() for q in range(280, 561)]); jt = jauh[np.clip(np.round(V[:, 2]).astype(int)-280, 0, 280)]; tj = np.interp(V[:, 2], qy, qr)
    mj, mh, md = c35*39+s35*muka(39., 372.), c35*4+s35*165, -c35*39+s35*muka(39., 372.); rb = -c35*106+s35*58; T_ = np.array([-140., 715-750, 790-750, 862-750, 884-750]); P_ = np.array([-140., rb, md, mh, mj]); o = np.zeros(len(u))
    kn = u <= mj; o[kn] = np.interp(u[kn], P_, T_-P_); t = np.clip((u-mj)/np.maximum(jt-mj, 1), 0, 1); o = np.where(kn, o, (T_[-1]-mj)*(1-t)+(tj-jt)*t); K[:, j] = sg*o
  return K
simpan('kepala', V, F, kor_muka(V), C['kulit'], 0); lainnya = cv2.dilate(np.isin(L, [B['alis'], B['hidung'], B['telinga'], B['mahkota']]).astype(np.uint8), np.ones((9, 9))) > 0; tekstur('kepala', ['kulit', 'rambut', 'janggut', 'leher'], dict(leher=C['kulit'], kulit=C['kulit'], rambut=C['rambut'], janggut=C['rambut']), 0, None)
t = cv2.imread('www/kepala/kepala.png'); ar = cv2.dilate(np.isin(L, [B['alis'], B['hidung']]).astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9))) > 0; t[ar] = C['kulit'][::-1]; ar = cv2.dilate(np.isin(L, [B['telinga'], B['kerah']]).astype(np.uint8), np.ones((9, 9))) > 0; t[ar & (L == B['leher'])] = C['kulit'][::-1]; t[ar & (L != B['kulit']) & (L != B['leher'])] = C['rambut'][::-1]; mk = cv2.dilate((L == B['mahkota']).astype(np.uint8), np.ones((9, 9))) > 0; t[mk & (L == B['kulit'])] = C['kulit'][::-1]; t[mk & (L == B['rambut'])] = C['rambut'][::-1]; cv2.imwrite('www/kepala/kepala.png', t)
# ---- hair behind the ears
fy, fl, fr = tepi(['rambut', 'telinga', 'kulit', 'janggut'], 0, 358, 512); sy, sl, _ = tepi(['rambut'], 2, 390, 524); qy, ql, _ = tepi(['rambut'], 1, 388, 512); y = np.arange(352, 524, 1.5); f = lambda q, v: np.interp(y, q, v); dp = garis([(352, 26), (400, 0), (440, -14), (470, -30), (500, -52), (524, -72)])(y)
V, F = cincin(y, f(fy, fl), f(fy, fr), np.interp(y, np.r_[352, sy], np.r_[-70, sl]), dp); masuk(V, bibir(V[:, 1])-2); simpan('rambut', V, F, kor_tepi(V, (qy, ql, ql*0-60), True, False), C['rambut']); tekstur('rambut', ['rambut'], dict(rambut=C['rambut']), 4)
# ---- ears
sy, sl, sr = tepi(['telinga'], 2); qy, ql, qr = tepi(['telinga'], 1); y = np.arange(sy[0], sy[-1], 1.5); t = np.linspace(-1, 1, len(y)); lb = np.sqrt(np.maximum(1-t**2, 0)); V0, F = cincin(y, -13*lb, 13*lb, np.interp(y, sy, sl), np.interp(y, sy, sr), 100)
for m_, n_ in ((-1, 'telinga_a'), (1, 'telinga_b')): V = V0.copy(); V[:, 0] = m_*(V[:, 0]+124+.42*np.clip(14-V[:, 1], 0, 60)-.10*(V[:, 2]-430)*(V[:, 2] > 430)); K = kor_tepi(V, (qy, ql, qr)); K[:, 1 if m_ < 0 else 0] = 0; simpan(n_, V, F, K, C['kulit'], 70); tekstur(n_, ['telinga'], dict(telinga=C['kulit']), 3)
# ---- nose
fy, fl, fr = tepi(['hidung'], 0, 392, 430); sy, sl, sr = tepi(['hidung'], 2, 372, 430); qy, ql, qr = tepi(['hidung'], 1, 368, 430); y = np.arange(362, min(fy[-1], sy[-1]), 1.); xl, xr = np.interp(y, np.r_[362, 372, 384, fy], np.r_[-6, -14, -25, fl]), np.interp(y, np.r_[362, 372, 384, fy], np.r_[12, 19, 30, fr]); df = np.interp(y, np.r_[362, sy], np.r_[166, sr])
V, F = cincin(y, halus(xl, 7), halus(xr, 7), 128+0*y, halus(df, 5), 140); k = V[:, 1] < 150; K = kor_tepi(np.where(V[:, 1:2] < 158, np.array([[1., 0, 0]])*V*[1, 0, 0]+[0, 158, 0]+V*[0, 0, 1], V), (qy, ql, qr)); simpan('hidung', V, F, K, C['kulit'], 26, 2.5, 1, dalam=8, tb=sm(V[:, 2], 388, 402)); t = im.copy(); ar = cv2.dilate((L == B['alis']).astype(np.uint8), np.ones((7, 7))) > 0; t[ar] = C['kulit'][::-1]; gl = cv2.dilate(((im.sum(2) < 300) & (L != B['alis'])).astype(np.uint8), np.ones((5, 5))) > 0; gl &= ((XX > 750+118) & (XX < 1026) | (XX > 1420)) & (YY > 370) & (YY < 416); t[gl] = C['hidung'][::-1]; cv2.imwrite('www/kepala/hidung.png', t)
# ---- brows
for m_, n_, xa, xb, qa, qb in ((-1, 'alis_a', 0, 257, 0, 860), (1, 'alis_b', 257, 512, 860, 0)):
    a = (L[:, :512] == B['alis']); a[:, :xa] = 0; a[:, xb:] = 0; P = max(cv2.findContours(a.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float); P = P[np.linspace(0, len(P), 260, endpoint=False).astype(int)]; P[:, 0] -= 257; tl = np.linspace(P[:, 0].min(), P[:, 0].max(), 60); tg = np.interp(P[:, 0], tl, [P[np.abs(P[:, 0]-x) < 4, 1].mean() for x in tl]); R = []
    pus = np.stack([P[:, 0], tg], 1); R.append(np.stack([P[:, 0], muka(P[:, 0], np.clip(P[:, 1], 325, 362))-8, P[:, 1]], 1))
    for q in (1, .97, .9, .78, .6, .4, .2, -.04): Z = pus+(P-pus)*q; R.append(np.stack([Z[:, 0], muka(Z[:, 0], np.clip(Z[:, 1], 325, 362))+2+11*np.sqrt(1-q*q), Z[:, 1]], 1))
    V = np.concatenate(R); F = jaring(len(R), 260); u1, u2 = [c35*V[:, 0]*s+s35*V[:, 1] for s in (1, -1)]; tj = ((740-750, 851-750), (868-750, 917-750)); pt = lambda u, r: r[0]+(u-u.min())/(u.max()-u.min())*(r[1]-r[0])-u; K = np.stack([pt(u1, tj[m_ > 0]), -pt(u2, tj[m_ < 0])], 1); simpan(n_, V, F, K, C['rambut'], 14, 0, dalam=5); tekstur(n_, ['alis'], dict(alis=C['rambut']), 3)
# ---- beard
fy, fl, fr = tepi(['janggut'], 0, 446, 694, 60, 450); sy, sl, sr = tepi(['janggut'], 2, 452, 694); qy, ql, qr = tepi(['janggut'], 1, 455, 694); qy, ql, qr = np.r_[438, qy], np.r_[-30, ql], np.r_[140, qr]; y = np.arange(440, min(fy[-1], sy[-1]), 1.5); a_ = np.r_[440, 446]; at = lambda q, v, w: np.interp(y, np.r_[438, q], np.r_[w, v]); xl, xr = at(fy, fl, -108), at(fy, fr, 108); df = np.interp(y, np.r_[440, 470, sy[sy > 480]], np.r_[150, 206, sr[sy > 480]]); db = np.interp(y, sy, sl); V, F = cincin(y, halus(xl, 4), halus(xr, 4), halus(db, 4), halus(df, 4), 320); k = (V[:, 1] > 0) & (np.abs(V[:, 0]) < 119); w = np.maximum(sm(V[:, 2], 462, 500), sm(np.abs(V[:, 0]), 92, 118)); V[k, 1] = (muka(V[k, 0], V[k, 2])-3)*(1-w[k])+V[k, 1]*w[k]
KJ = kor_tepi(V, (qy, ql, qr), n=320); wj = np.where(V[:, 1] > 0, np.maximum(sm(V[:, 2], 465, 505), sm(np.abs(V[:, 0]), 85, 118)), 1)[:, None]; KJ = kor_muka(V)*(1-wj)+KJ*wj; hid = np.where(k, w, 1) < .06; F = F[~hid[F].any(1)]
simpan('janggut', V, F, KJ, C['rambut'], 12, tb=np.where(V[:, 1] > 0, np.maximum(sm(V[:, 2], 478, 505), sm(np.abs(V[:, 0]), 117, 126)), 1)*sm(V[:, 2], 441, 452)); tekstur('janggut', ['janggut', 'kulit'], dict(janggut=C['rambut'], kulit=C['kulit']), 3, cv2.dilate((L == B['kulit']).astype(np.uint8), np.ones((9, 9))) > 0)
# ---- collar, robe, cloak
SK = [(0, -136, 545), (70, -122, 543), (124, -86, 543), (164, -38, 560), (176, 12, 604), (156, 62, 654), (124, 113, 688), (74, 180, 710), (0, 216, 717)]; P = np.array(SK+[(-x, d, q) for x, d, q in SK[-2:0:-1]]+SK[:1], float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = 320; R = np.stack([np.interp(np.arange(n)/n*s[-1], s, P[:, k]) for k in range(3)], 1); h = np.hanning(33); h /= h.sum(); R = np.stack([np.convolve(np.r_[R[-16:, k], R[:, k], R[:16, k]], h, 'valid') for k in range(3)], 1)
T = np.roll(R, -1, 0)-np.roll(R, 1, 0); T /= np.linalg.norm(T, axis=1)[:, None]; e1 = R-np.array([0, 20, 640.]); e1 -= (e1*T).sum(1)[:, None]*T; e1 /= np.linalg.norm(e1, axis=1)[:, None]; e2 = np.cross(T, e1); k = np.arange(33)*2*pi/32; V = np.concatenate([R+26*(np.cos(z)*e1+np.sin(z)*e2) for z in k]); F = jaring(33, n)
def kor_rata(V, l, r): return np.stack([sg*(lambda u: (l-u.min())+((r-u.max())-(l-u.min()))*(u-u.min())/(u.max()-u.min()))(c35*V[:, 0]*sg+s35*V[:, 1]) for sg in (1, -1)], 1)
KR = kor_rata(V, 571-750, 971-750); simpan('kerah', V, F, KR, C['emas'], 0); tekstur('kerah', ['kerah'], dict(kerah=C['emas']), 4)
az = np.arctan2(R[:, 0]/176, (R[:, 1]-30)/185); Bw = np.stack([330*np.sin(az), np.where(np.cos(az) > 0, 292, 262)*np.cos(az)-10, np.full(n, 900.)], 1); V = np.concatenate([np.stack([R[:, 0]+(Bw[:, 0]-R[:, 0])*np.sin(t*pi/2), R[:, 1]+(Bw[:, 1]-R[:, 1])*np.sin(t*pi/2), R[:, 2]+12+(888-R[:, 2])*(1-np.cos(t*pi/2))], 1) for t in np.linspace(0, 1, 130)]); F = jaring(130, n)
simpan('jubah', V, F, np.concatenate([KR[:n]]*130)*.9, C['mantel'], 0, dalam=-30); im0 = im.copy(); kn = (XX > 985) & (XX < 1027) & (YY > 700) & (XX > 965+(YY-690)*.40); im[kn] = C['mantel'][::-1]; L[kn] = B['mantel']; im[816:] = im[815]; L[816:] = L[815]; pg = np.zeros((H, W), bool); pg[600:, 26:490] = pg[600:, 545:1026] = pg[600:, 1062:1512] = 1; tekstur('jubah', ['jubah', 'mantel'], dict(jubah=C['jingga'], mantel=C['mantel']), 9, pg)
y = np.arange(470, 620, 3.); V, F = cincin(y, -92+0*y, 92+0*y, -100+0*y, 60+0*y, 120); simpan('leher', V, F, None, C['kulit'], 0); cv2.imwrite('www/kepala/leher.png', np.full((8, 8, 3), C['kulit'][::-1], np.uint8))
# ---- write
buf, o, J = b'', 0, []
for b in BAG:
    e = dict(nama=b['nama'], n=len(b['V']), m=b['F'].size, warna=b['warna'], geser=b['geser'], garis=b['garis'], mundur=b['mundur'])
    for k, a, t in (('pos', b['V'], np.float32), ('nor', b['N'], np.float32), ('kor', b['K'], np.float32), ('koy', b['Y'], np.float32), ('tb', b['T'], np.float32), ('idx', b['F'], np.uint32)): e[k] = len(buf); buf += np.ascontiguousarray(a, t).tobytes()
    J.append(e)
open('www/kepala/raja.bin', 'wb').write(buf); json.dump(dict(serong=YAW, pusat=CX, tengah=0, geser=[265-257, 775-750, 1291-1235], bagian=J), open('www/kepala/raja.json', 'w'))
