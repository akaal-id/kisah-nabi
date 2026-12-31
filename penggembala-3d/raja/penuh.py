"""The king's head as ONE real 3D model: one surface, one face, the same from every side. Sizes come from the sheet through bentuk.py; lids, eyeballs, brows, nose and mouth are shapes of their own that can move.
   python raja/penuh.py  ->  www/raja3d/raja.json, raja.bin, <texture>.png"""
import os, sys, json, numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from bentuk import *
from bentuk import BAG as LAMA, B as NO
os.makedirs('www/raja3d', exist_ok=True); OUT = []; L0 = {b['nama']: b for b in LAMA}; TINTA_ = (66, 36, 30)
def bagian(nama, V, F, warna, uv=None, tex=None, garis=2.5, V2=None, grup='', dalam=0, tb=None, N=None, isi=True):
    F = putar(V, F) if N is None else F; OUT.append(dict(isi=isi, nama=nama, V=V, F=F, N=normal(V, F) if N is None else N, uv=uv if uv is not None else np.zeros((len(V), 2)), tex=tex, warna=warna, garis=garis, V2=V if V2 is None else V2, grup=grup, dalam=dalam, T=np.ones(len(V)) if tb is None else tb))
def kotak(nb, nk): i = np.arange((nb-1)*nk).reshape(nb-1, nk)[:, :-1]; return np.concatenate([np.stack([i, i+1, i+nk+1], -1).reshape(-1, 3), np.stack([i, i+nk+1, i+nk], -1).reshape(-1, 3)])
def datar(t, daftar, r=16):                               # wipe out paper grain: a colour close to a flat colour becomes that colour
    for w in daftar: t[np.abs(t.astype(int)-np.array(w[::-1])).max(2) < r] = w[::-1]
    return t
def ambil(T, x, y): return cv2.remap(T, x.astype(np.float32), y.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def besar(G, s): return np.stack([cv2.resize(G[..., k].astype(np.float32), (G.shape[1]*s, G.shape[0]*s), interpolation=cv2.INTER_LINEAR) for k in range(3)], -1)
def uv_kisi(a, b): v, u = np.meshgrid((np.arange(a)+.5)/a, (np.arange(b)+.5)/b, indexing='ij'); return np.stack([u, v], -1).reshape(-1, 2)
def jarang(V, n, a=2, b=2): a, b = (3, 4) if KASAR and n in (240, 320) else (a, b); G_ = V.reshape(-1, n, 3); k = np.unique(np.r_[np.arange(0, len(G_), a), len(G_)-1]); G_ = G_[k][:, ::b]; return G_.reshape(-1, 3), G_.shape[0], G_.shape[1]   # fewer corners where the shape is calm
# ---- head and beard are one skin: skull above, beard below, no seam
fy, fl, fr = tepi(['janggut'], 0, 446, 694, 60, 450); sy, sl, sr = tepi(['janggut'], 2, 452, 694); KASAR = 'KASAR' in os.environ; ys = np.r_[np.arange(284, 312, 4. if KASAR else 2.), np.arange(312, 500, 1.9 if KASAR else 1.3), np.arange(500, 676, 5. if KASAR else 2.2), np.arange(676, min(fy[-1], sy[-1])+.1, 1.)]; NK = 321 if KASAR else 481; ph = np.linspace(-pi, pi, NK); sn, cs = np.sin(ph), np.cos(ph)
jl, jr = [halus(np.interp(ys, q, v), 2) for q, v in ((fy, -fl), (fy, fr))]; jd = halus(np.interp(ys, sy[sy > 480], sr[sy > 480]), 4); jb = halus(np.interp(ys, sy, sl), 4); G = []
for i, y in enumerate(ys):
    a = sm(y, 456, 500); hk = KEP(y) if y < 470 else 0; hl, hr = max(hk, jl[i]*a+KEP(y)*(1-a)), max(hk, jr[i]*a+KEP(y)*(1-a)); X = np.where(sn < 0, hl, hr)*sn; t = sm(y, 463, 505); c0 = (jd[i]+jb[i])/2*sm(y, 440, 500); bk = -90+(jb[i]+90)*sm(y, 440, 480)
    Dj = c0+(jd[i]-c0)*(.6*np.abs(cs)+.4*(1-np.abs(sn)**1.7)); Dk = np.maximum(muka(np.clip(X, -KEP(y), KEP(y)), np.full(NK, y)), 0); Dk = np.maximum(Dk, c0*np.abs(cs)**.5*0+c0) if y > 440 else Dk; G.append(np.stack([X, np.where(cs > 0, Dk*(1-t)+Dj*t, c0-(c0-bk)*np.abs(cs)), np.full(NK, y)], 1))
G = np.array(G); H_ = G.reshape(-1, 3); masuk(H_, bibir(H_[:, 1])-5); G = H_.reshape(-1, NK, 3); GD = G.copy()
def kepD(X, Y):                                           # height of the face at a spot of the front view
    X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); o = np.zeros(X.shape); k = slice(NK//4, 3*NK//4+1); it = np.nditer(X, flags=['multi_index'])
    for x in it: j = it.multi_index; f = np.interp(Y[j], ys, np.arange(len(ys))); i = min(int(f), len(ys)-2); a = [np.interp(x, GD[q, k, 0], GD[q, k, 1]) for q in (i, i+1)]; o[j] = a[0]+(a[1]-a[0])*(f-i)
    return o
# ---- colours are cut out of the surface: sharp edges at any distance, no pictures anywhere
def potong(V, N, F, s):                                   # split the triangles exactly where s = 0 -> (V, N, F) for s > 0 and for s <= 0
    p = s > 0; k = p[F].sum(1); hasil = []
    for tanda, penuh_ in ((True, 3), (False, 0)):
        VV, NN, FF = [V], [N], [F[k == penuh_]]; nv = len(V)
        for satu in (True, False):                        # one corner on this side, or two
            G_ = F[k == (1 if satu == tanda else 2)]
            if not len(G_): continue
            lone = (p[G_] == (satu == tanda)).argmax(1); I = np.arange(len(G_)); a, b, c = G_[I, lone], G_[I, (lone+1) % 3], G_[I, (lone+2) % 3]; q1 = (s[a]/(s[a]-s[b]))[:, None]; q2 = (s[a]/(s[a]-s[c]))[:, None]
            for M_, S_ in ((V, VV), (N, NN)): S_ += [M_[a]+(M_[b]-M_[a])*q1, M_[a]+(M_[c]-M_[a])*q2]
            ab, ac = nv+I, nv+len(G_)+I; nv += 2*len(G_); FF += [np.stack([a, ab, ac], 1)] if satu else [np.stack([ab, b, c], 1), np.stack([ab, c, ac], 1)]
        FF = np.concatenate(FF); u, inv = np.unique(FF, return_inverse=True); hasil.append((np.concatenate(VV)[u], np.concatenate(NN)[u], inv.reshape(-1, 3)))
    return hasil
def kontur(m, halus_=.55, sudut=.7):                      # outline of a drawn patch as a clean polygon with real corners
    s = 6; m = cv2.GaussianBlur(cv2.resize(m.astype(np.float32), None, fx=s, fy=s, interpolation=cv2.INTER_LINEAR), (0, 0), halus_*s); c = max(cv2.findContours((m > .5).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea); return cv2.approxPolyDP(c, sudut*s, True)[:, 0].astype(np.float32)/s
def jarak(P, x, y): P = P.reshape(-1, 1, 2).astype(np.float32); return np.array([cv2.pointPolygonTest(P, (float(a), float(b)), True) for a, b in zip(x, y)])
MUK = [NO[q] for q in ('kulit', 'alis', 'hidung')]; m = np.isin(L, MUK); m[:, 512:] = 0; m[284:328, 156:358] = 1; m[328:346, 160:354] = 1; m[346:440, 172:342] = 1; m[:, :146] = 0; m[:, 368:] = 0; PD = kontur(m)
m = np.isin(L, MUK); m[:, :1268] = 0; m[284:466, 1338:1500] = 1; m[284:326, 1292:1500] = 1; m[492:] = 0; PS = kontur(m)
m = (np.abs(im[..., ::-1].astype(int)-np.array([186, 147, 131])).max(2) < 26); m[:, :188] = 0; m[:, 264:] = 0; m[:452] = 0; m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5))); PU = kontur(m, .55, .7); PU[:, 0] = np.where(PU[:, 0] < 236, 236-(236-PU[:, 0])*1.12, PU[:, 0]); PU[PU[:, 1] > 686, 1] = 700
V = np.concatenate([H_, np.repeat(G[-1].mean(0)[None]+[0, 0, 1.5], NK, 0)]); F = putar(V, kotak(len(G)+1, NK)); N = normal(V, F); X, D, Y = V.T; UBAN = (186, 147, 131)
s = np.full(len(V), 20.); k = (Y < 496) & (D > 10); w = np.clip((D[k]-80)/18, 0, 1); s[k] = -(jarak(PD, 257+X[k], Y[k])*w+jarak(PS, 1235+D[k], Y[k])*(1-w)); s[(Y < 350) & (D > 70)] = -9
(rv, rn, rf), (kv, kn, kf) = potong(V, N, F, s); bagian('kulit', kv, kf, C['kulit'], garis=0, N=kn); s = np.full(len(rv), -20.); k = (rv[:, 1] > 110) & (np.abs(rv[:, 0]) < 110) & (rv[:, 2] > 440); s[k] = jarak(PU, 257+rv[k, 0], rv[k, 2]); (uv_, un, uf), (rv, rn, rf) = potong(rv, rn, rf, s); bagian('uban', uv_, uf, UBAN, garis=0, N=un); bagian('janggut', rv, rf, C['rambut'], garis=0, N=rn); vj, a_, b_ = jarang(V, NK); bagian('garis_kepala', vj, kotak(a_, b_), C['rambut'], isi=False); KV, KN = V, N
# ---- neck and the inside of the collar
y = np.arange(440, 640, 4.); V, F = cincin(y, -84+0*y, 84+0*y, np.interp(y, [440, 520, 640], [-70, -88, -110]), 62+0*y, 120); bagian('leher', V, F, C['kulit'], garis=0)
k = L0['kerah']['V'].reshape(33, 320, 3)[:32].mean(0); R0 = np.stack([84*np.sin(np.arctan2(k[:, 0], k[:, 1]+10)), -10+86*np.cos(np.arctan2(k[:, 0], k[:, 1]+10)), k[:, 2]+6], 1); V = np.concatenate([k+(R0-k)*q for q in np.linspace(0, 1, 8)]); bagian('dalam_kerah', V, jaring(8, 320), (198, 143, 72), garis=0)
# ---- parts that were already whole
q = L0['mahkota']; vm = q['V']; bv0 = bibir(vm[:, 1]); vm0 = vm.copy(); vm[:, 2] += 11*(vm[:, 0]/122)**2*sm(vm[:, 1], 0, 70)*sm(vm[:, 2]-bv0, -80, 0); vj, a_, b_ = jarang(q['V'], 240); bagian('mahkota', vj, jaring(a_, b_), C['emas'], dalam=4, tb=1-sm(vj[:, 2]-bibir(vj[:, 1])-11*(vj[:, 0]/122)**2*sm(vj[:, 1], 0, 70), -7, -2)); Z = q['V'].reshape(-1, 240, 3); lw = np.abs(vm0.reshape(-1, 240, 3)[:, :, 2]-bibir(Z[:, :, 1])).argmin(0); BR = Z[lw, np.arange(240)]; BR = np.stack([np.convolve(np.r_[BR[-6:, j], BR[:, j], BR[:6, j]], np.ones(13)/13, 'valid') for j in range(3)], 1)
q = L0['rambut']; VR = q['V']; z = np.clip((VR[:, 2]-498)/26, 0, 1); s_ = np.sqrt(1-.72*z**2); VR[:, 0] *= s_; VR[:, 1] = -62+(VR[:, 1]+62)*s_; VR[:, 2] += 12*z; RV, RN = q['V'], normal(q['V'], putar(q['V'], q['F'])); vj, a_, b_ = jarang(RV, 240); bagian('rambut', vj, jaring(a_, b_), C['rambut'])
TLG = {}
for n in ('telinga_a', 'telinga_b'): q = L0[n]; bagian(n, q['V'], q['F'], C['kulit']); TLG[n] = (q['V'], OUT[-1]['N'])
q = L0['kerah']; vj, a_, b_ = jarang(q['V'], 320); bagian('kerah', vj, jaring(a_, b_), C['emas']); q = L0['jubah']; G2 = q['V'].reshape(130, 320, 3); G2 = np.concatenate([G2, G2[:, :1]], 1); ms = 1-.075*(1-sm(np.arange(130)/130, .02, .42))[:, None]; G2[:, :, 0] *= ms; G2[:, :, 1] = -10+(G2[:, :, 1]+10)*ms; BV = G2.reshape(-1, 3); V, a_, b_ = jarang(BV, 321); F = putar(V, kotak(a_, b_)); N = normal(V, F); lebar = lambda Y: 143+.27*np.clip(Y-690, 0, 999)-.0002*np.clip(Y-690, 0, 999)**2
(mv, mn, mf), (jv, jn, jf) = potong(V, N, F, np.where(V[:, 1] > 25, np.abs(V[:, 0])-lebar(V[:, 2]), 40)); bagian('mantel', mv, mf, C['mantel'], garis=0, N=mn); bagian('garis_jubah', V, F, C['mantel'], isi=False)
kr_ = L0['kerah']['V']; kr_ = kr_[kr_[:, 1] > 40]; bawah_ = lambda X: np.interp(np.abs(X), np.arange(0, 180, 6), [kr_[np.abs(np.abs(kr_[:, 0])-x) < 7, 2].max() for x in range(0, 180, 6)]); (bv_, bn, bf), (jv, jn, jf) = potong(jv, jn, jf, bawah_(jv[:, 0])+7-jv[:, 2]); bagian('jubah_gelap', bv_, bf, (176, 88, 60), garis=0, N=bn); bagian('jubah', jv, jf, C['jingga'], garis=0, N=jn)
# ---- pen strokes in space
def baris_(P, n): P = np.array(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; return np.stack([np.interp(np.linspace(0, s[-1], n), s, P[:, k]) for k in range(P.shape[1])], 1)
def garis3(nama, P, w, warna=TINTA_, P2=None, grup='', tutup=False, n=16 if 'KASAR' in os.environ else 34):
    def jalan(P):
        P = np.array(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; Q = np.stack([np.interp(np.linspace(0, s[-1], n), s, P[:, k]) for k in range(3)], 1)
        for _ in range(0 if tutup else 4): Q[1:-1] = (Q[:-2]+2*Q[1:-1]+Q[2:])/4
        return Q
    def pipa(Q): T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]+1e-9; a = np.cross(T, [0, 1., .02]); a /= np.linalg.norm(a, axis=1)[:, None]+1e-9; c = np.cross(T, a); r = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(w)), w)/2; k = np.arange(9)*pi/4; return (Q[:, None]+r[:, None, None]*(np.cos(k)[None, :, None]*a[:, None]+np.sin(k)[None, :, None]*c[:, None])).reshape(-1, 3)
    V = pipa(jalan(P)); bagian(nama, V, kotak(n, 9), warna, garis=0, V2=None if P2 is None else pipa(jalan(P2)), grup=grup)
garis3('bibir_mahkota', np.r_[BR, BR[:1]], (2.6, 2.6), tutup=True, n=242)
# ---- nose: flat nose colour that runs into the skin of the bridge, wings marked with a stroke
q = L0['hidung']; V = q['V']; F = putar(V, q['F']); N = normal(V, F); (hv, hn, hf), (kv, kn, kf) = potong(V, N, F, V[:, 2]-379-9*(np.clip(np.abs(V[:, 0]-3)/34, 0, 1.2))**2); bagian('hidung', hv, hf, C['hidung'], garis=0, N=hn, dalam=1); bagian('batang_hidung', kv, kf, C['kulit'], garis=0, N=kn, dalam=1); bagian('garis_hidung_luar', V, F, C['hidung'], isi=False, dalam=1, tb=sm(V[:, 2], 398, 410))
def dihidung(P, naik=.6): P = np.array(P, float); M_ = V[V[:, 1] > 150]; d = (M_[None, :, 0]-P[:, None, 0])**2+(M_[None, :, 2]-P[:, None, 1])**2; i = np.argsort(d, 1)[:, :4]; return np.stack([P[:, 0], M_[i, 1].mean(1)+naik, P[:, 1]], 1)
for P in ([(-24, 418), (-17, 413), (-8, 414), (-3, 419)], [(9, 419), (15, 414), (24, 413), (30, 418)]): garis3('lubang_hidung', dihidung(P), (.6, 2.4, 2.2, .6))
Pn = np.array([(-28, 387, 160), (-34, 395, 160), (-35.5, 405, 160), (-33, 414, 164), (-27, 419.5, 171), (-18, 420.5, 180), (-9, 425, 188), (4, 427.5, 193), (16, 425, 188), (26, 420.5, 180), (35, 419, 171), (41, 413, 164), (42.5, 404, 160), (40, 394, 160), (34, 386, 160)], float); Pn[:, 2] = np.maximum(Pn[:, 2], kepD(Pn[:, 0], Pn[:, 1])+2)
garis3('garis_hidung', Pn[:, [0, 2, 1]], (.4, 2.4, 2.8, 2.6, 2.6, 2.6, 2.8, 2.4, .4), n=70)
Q = np.concatenate([Pn[:, :2], [(26, 382.5), (14, 380), (3, 379), (-8, 380), (-20, 383)], Pn[:1, :2]]); Q = baris_(Q, 90); tg = Q.mean(0); bagian('dasar_hidung', np.concatenate([(lambda Z: np.stack([Z[:, 0], kepD(Z[:, 0], Z[:, 1])+.9, Z[:, 1]], 1))(tg+(Q-tg)*q) for q in np.linspace(1, .01, 7)]), kotak(7, 90), C['hidung'], garis=0)
xk = lambda P, m: np.array([((x-257)*m+(4 if m < 0 else 0), y) for x, y in P], float)
# ---- wrinkles and tufts: strokes that lie on the surface
muk = lambda P, up=.7: np.stack([P[:, 0], kepD(P[:, 0], P[:, 1])+up, P[:, 1]], 1)
def sisi(V_, N_, P, m, up=.7): P = np.array(P, float); a = V_[N_[:, 0]*m > .12]; d = (a[None, :, 1]-P[:, None, 0])**2+(a[None, :, 2]-P[:, None, 1])**2; i = np.argpartition(d, 5, 1)[:, :5]; w = 1/(np.take_along_axis(d, i, 1)+.5); return np.stack([(a[i, 0]*w).sum(1)/w.sum(1)+m*up, P[:, 0], P[:, 1]], 1)
for m in (1, -1):
    for P, w in (([(181, 393), (190, 398.5), (203, 401), (216, 400), (229, 392)], (.3, 1.8, 2.5, 2.1, .4)), ([(172, 391.5), (180, 390), (187, 393)], (.3, 1.7, .3)), ([(181, 400), (187, 403), (193, 404)], (.3, 1.4, .3)), ([(222, 413), (212, 422), (202, 431), (195, 441)], (.8, 2.6, 2.3, .3)), ([(250, 325), (255, 334), (251, 347)], (.3, 2.3, .3)), ([(244, 319), (250, 322)], (.3, 1.2, .3))): garis3('kerut', muk(baris_(xk(P, m), 14)), w)
    for P in ([(120, 612), (124, 634), (132, 650)], [(160, 648), (167, 664), (178, 675)], [(204, 672), (211, 681), (222, 687)], [(112, 484), (100, 500), (92, 520)]): garis3('helai', muk(baris_(xk(P, m), 12)), (.3, 2.3, 1.7, .4))
    for P in ([(1270, 520), (1261, 534), (1255, 552)], [(1277, 562), (1273, 580), (1275, 598)], [(1301, 610), (1304, 630), (1312, 643)], [(1330, 634), (1334, 650), (1343, 660)], [(1361, 654), (1369, 667), (1380, 674)]): garis3('helai', sisi(KV, KN, baris_(np.array(P, float)-[1235, 0], 12), m), (.3, 2.3, 1.7, .4))
    for P in ([(1112, 436), (1121, 434), (1130, 428)], [(1095, 494), (1098, 484), (1107, 475)], [(1160, 520), (1180, 505), (1192, 488)], [(1128, 470), (1140, 463), (1150, 452)]): garis3('helai', sisi(RV, RN, baris_(np.array(P, float)-[1235, 0], 12), m), (.3, 2.3, 1.7, .4))
    TV, TN = TLG['telinga_a' if m < 0 else 'telinga_b']
    for P, w in (([(-17, 412), (-8, 404), (4, 405), (14, 416), (18, 424)], (.5, 2.4, 2.4, 2, .5)), ([(16, 420), (4, 419), (-3, 432), (0, 446), (9, 452)], (.5, 2.2, 2.2, 1.8, .4)), ([(18, 424), (13, 432), (15, 440), (20, 449)], (1.5, 2.2, 2, .5))): garis3('telinga_dalam', sisi(TV, TN, baris_(P, 16), m), w)
garis3('helai', muk(baris_([(1, 466), (2, 476), (1, 486)], 10)), (.3, 2, .3))
BD_ = BV[BV[:, 1] > 25]
def badan(P, up=2.2): P = np.array(P, float); d = (BD_[None, :, 0]-P[:, None, 0])**2+(BD_[None, :, 2]-P[:, None, 1])**2; i = np.argpartition(d, 5, 1)[:, :5]; w = 1/(np.take_along_axis(d, i, 1)+1); return np.stack([P[:, 0], (BD_[i, 1]*w).sum(1)/w.sum(1)+up, P[:, 1]], 1)
for m in (1, -1):
    y = np.linspace(684, 890, 40); garis3('tepi_mantel', badan(np.stack([m*lebar(y), y], 1)), (2.4, 2.8, 2.8))
    for P in ([(101, 722), (117, 765), (138, 850), (142, 890)], [(74, 734), (92, 785), (103, 850), (105, 890)]): garis3('lipat_jubah', badan(baris_(np.array(P, float)*[m, 1], 30)), (.4, 2.6, 2.4, 2.4))
BN = normal(BV, putar(BV, kotak(130, 321)))
for m in (1, -1):
    for P, w in (([(1078, 640), (1140, 645), (1196, 674), (1236, 730), (1256, 800), (1262, 880)], (.5, 3, 6.5, 7, 5, 2)), ([(1066, 600), (1112, 596), (1160, 612), (1208, 644)], (.4, 2.6, 2.4, .4))): garis3('lipat_mantel', sisi(BV, BN, baris_(np.array(P, float)-[1235, 0], 30), m, .4), w, (78, 47, 44))
# ---- eyes
def lengkung(P, n=41): P = np.array(P, float); p = np.polyfit(P[:, 0], P[:, 1], 3 if len(P) > 4 else 2); x = np.linspace(P[0, 0], P[-1, 0], n); return x, np.polyval(p, x)
for m, s in ((1, 'a'), (-1, 'b')):
    xs, ua = lengkung([(185, 376.5), (198, 372), (214, 370.2), (230, 370.8), (240, 377.5)]); _, ub = lengkung([(185, 376.5), (197, 383), (212, 386.5), (229, 384.5), (240, 377.5)]); ub = np.maximum(ub, ua+.2); xm = (xs-257)*m+(4 if m < 0 else 0); n = len(xs); kub = np.sin(np.linspace(0, pi, n)); dasar = kepD(xm, (ua+ub)/2)
    bola_ = lambda t: dasar+1.5+4*kub**.5*(1-.5*(2*np.clip(t, 0, 1)-1)**2)
    tt = np.linspace(-.35, 1.2, 14); bagian('putih_'+s, np.concatenate([np.stack([xm, bola_(t), ua+(ub-ua)*t], 1)[2:-2] for t in tt]), kotak(14, n-4), (246, 222, 186), garis=0)
    a = np.arange(33)*2*pi/32; geser_ = np.array([4., 0]); PQ = [np.stack([(218-257)*m+(4 if m < 0 else 0)+10.4*r*np.cos(a), 374.8+10.4*r*np.sin(a)], 1) for r in (.02, .5, 1.)]; ir = lambda Q: np.stack([Q[:, 0], np.interp(Q[:, 0]*m, xm*m, bola_(.5))+1.6-2.0*((Q[:, 1]-377)/10)**2, Q[:, 1]], 1); bagian('iris_'+s, np.concatenate([ir(Q) for Q in PQ]), kotak(3, 33), (66, 36, 32), garis=0, grup='lirik', V2=np.concatenate([ir(Q+geser_) for Q in PQ]))
    PQ = [np.stack([(214.5-257)*m+(4 if m < 0 else 0)+1.9*r*np.cos(a), 374.6+1.8*r*np.sin(a)], 1) for r in (.02, 1.)]; bagian('kilau_'+s, np.concatenate([ir(Q)+[0, .7, 0] for Q in PQ]), kotak(2, 33), (246, 222, 186), garis=0, grup='lirik', V2=np.concatenate([ir(Q+geser_)+[0, .7, 0] for Q in PQ]))
    def kelopak(tepi_, D_): yc = 358-6*kub**.7+(ua-358)*(1-kub**.35); return np.concatenate([(lambda yq: np.stack([xm, np.maximum(kepD(xm, yq)*(1-q**.6)+(D_+4.6)*q**.6+.4, np.where(yq > ua-1, bola_((yq-ua)/(ub-ua))+4.4, 0)), yq], 1))(yc+(tepi_-yc)*q) for q in np.linspace(0, 1, 16)])
    ka, kb = kelopak(ua, bola_(0.)), kelopak(ub-1.2, bola_(1.)); bagian('kelopak_'+s, ka, kotak(16, n), C['kulit'], garis=0, V2=kb, grup='kedip'); garis3('bulu_'+s, ka[-n:]+[0, .8, 0], (2, 4.6, 5.6, 4.8, 1.8), P2=kb[-n:]+[0, .8, 0], grup='kedip')
    lp = ka[3*n:4*n]; garis3('lipat_'+s, np.stack([xm, kepD(xm, 361-3*kub)+1.6, 364-6*kub], 1)[4:-3], (.4, 1.3, 1.3, .4), C['hidung'])
    bw = np.concatenate([np.stack([xm, (bola_(1.)+3.4)*(1-q)+(kepD(xm, ub+7*q))*q+.3, ub+7*kub**.5*q], 1) for q in np.linspace(0, 1, 5)]); bagian('bawah_'+s, np.concatenate([z[:int(n*.78)] for z in bw.reshape(5, n, 3)]), kotak(5, int(n*.78)), C['kulit'], garis=0); garis3('garis_bawah_'+s, bw[:n]+[0, .6, 0], (.6, 1.8, 1.8, .6))
    q = L0['alis_'+s]; VA = q['V'].reshape(-1, 260, 3); hn_ = np.hanning(7)[1:-1]; hn_ /= hn_.sum(); VA = sum(np.roll(VA, k_, 1)*w_ for k_, w_ in zip(range(-2, 3), hn_)).reshape(-1, 3); VA[:, 1] += np.where(VA[:, 1] > 0, 1.5, 0); dl = np.clip(1-np.abs(VA[:, 0])/95, 0, 1); bagian('alis_'+s, VA, q['F'], C['rambut'], garis=0, V2=VA+np.stack([0*dl, 0*dl, -4-9*dl], 1), grup='alis'); kt = np.r_[np.arange(260, 520), 260]; v2 = VA+np.stack([0*dl, 0*dl, -4-9*dl], 1); garis3('tepi_alis_'+s, VA[kt]+[0, .4, 0], (1.7, 1.7), P2=v2[kt]+[0, .4, 0], grup='alis', tutup=True, n=261)
# ---- mouth: a line that can open
x = np.linspace(-46, 57, 45); yy = np.interp(x, [-46, -33, -15, 5, 26, 43, 57], [464, 453, 445.5, 443, 446, 454, 464]); yy = np.convolve(np.pad(yy, 3, mode='reflect', reflect_type='odd'), np.ones(7)/7, 'valid'); bk = np.sin(np.linspace(0, pi, 45))**.8; ats = np.stack([x, kepD(x, yy)+1.8, yy], 1); bwh = np.stack([x, kepD(x, yy+17*bk)+2.4, yy+17*bk], 1)
bagian('mulut', np.concatenate([ats+(0*ats) for q in range(6)]), kotak(6, 45), (92, 38, 34), garis=0, V2=np.concatenate([np.stack([x, kepD(x, yy+17*bk*q)+2.2, yy+17*bk*q], 1) for q in np.linspace(0, 1, 6)]), grup='mulut', N=np.tile([0, 1., 0], (270, 1))); garis3('bibir_atas', ats, (1.2, 3.2, 3.8, 3.8, 3.6, 3., 1.)); garis3('bibir_bawah', ats-[0, 1.2, 0], (.4, 2, 2.4, 2, .4), P2=bwh+[0, .4, 0], grup='mulut')
# ---- write
def tulis():
    buf, J = b'', []
    for b in OUT:
        e = dict(nama=b['nama'], n=len(b['V']), m=int(b['F'].size), warna=[int(c) for c in b['warna']], tex=b['tex'], garis=b['garis'], grup=b['grup'], dalam=b['dalam'], isi=b['isi'])
        for k, a, t in (('pos', b['V'], np.float32), ('pos2', b['V2'], np.float32), ('nor', b['N'], np.float32), ('uv', b['uv'], np.float32), ('tb', b['T'], np.float32), ('idx', b['F'], np.uint32)): e[k] = len(buf); buf += np.ascontiguousarray(a, t).tobytes()
        J.append(e)
    open('www/raja3d/raja.bin', 'wb').write(buf); json.dump(dict(bagian=J), open('www/raja3d/raja.json', 'w')); print(len(OUT), 'bagian', sum(len(b['F']) for b in OUT), 'segitiga')
if not KASAR: tulis()
