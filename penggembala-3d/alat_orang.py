"""Shared tools for people measured from a character sheet in the soft style (murid_1.py, murid_2.py, murid_3.py). Run with exec() from those files, inside Blender.
A person sets, before exec: NAMA, and KEP = (kx, ky, d, e): head size sideways and in height, how far back the head sits, height of the eyes in the body. The same numbers stand in KEPALA in www/view.js."""
import os, pickle, tempfile
SINI = os.path.dirname(os.path.abspath(__file__)); SRC = open(os.path.join(SINI, 'build.py'), encoding='utf8').read()
def bagian(a, b, *ganti):
    """a piece of build.py between two section titles, with some words changed"""
    i = SRC.index('- '+a) if a else 0; i = SRC.rindex('\n', 0, i)+1 if a else 0; j = SRC.index('- '+b) if b else len(SRC); j = SRC.rindex('\n', 0, j)+1 if b else j; s = SRC[i:j]
    for x, y in ganti: assert x in s, x; s = s.replace(x, y)
    return compile(s, 'build.py: '+(a or 'tools'), 'exec')
def tabel(judul, awal, akhir, baru):
    """replace everything from `awal` up to `akhir` inside a section: gives the pair for bagian()"""
    i = SRC.index(awal, SRC.index('- '+judul)); return SRC[i:SRC.index(akhir, i)], baru
exec(bagian('', 'tunic body')); i_ = SRC.index('def join(L):'); exec(SRC[i_:SRC.index("add('rambut'", i_)]); i_ = SRC.index('def strap('); exec(SRC[i_:SRC.index('for pts in ([(14.5', i_)])
# the same results as in build.py, worked out for all faces at once
def kipas(f):
    G = {}
    for q in f: G.setdefault(len(q), []).append(q)
    for n, L in G.items():
        L = np.array(L)
        for i in range(1, n-1): yield L, L[:, 0], L[:, i], L[:, i+1]
def orient(v, f, flip=False):
    vol = sum(np.einsum('ij,ij->', v[a], np.cross(v[b], v[c])) for _, a, b, c in kipas(f)); return [q[::-1] for q in f] if (vol > 0) != flip else f
def normals(v, f):
    n = np.zeros_like(v)
    for L, a, b, c in kipas(f):
        k = np.cross(v[b]-v[a], v[c]-v[a])
        for j in range(L.shape[1]):
            for x in range(3): n[:, x] += np.bincount(L[:, j], k[:, x], len(v))
    s = np.linalg.norm(n, axis=1); s[s == 0] = 1; return -n/s[:, None]
def simpan(nama, buat):
    """keep a slow result between runs; made again when build.py changes"""
    import hashlib; p = os.path.join(tempfile.gettempdir(), 'kisah_%s_%s.pkl' % (nama, hashlib.md5(SRC.encode()).hexdigest()[:10]))
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    r = buat(); pickle.dump(r, open(p, 'wb')); return r
polos = lambda v: np.tile([99., 0, 1], (len(v), 1)); GH = 3.2
def lock(pts, r, flat=.62, out=None, pudar=0.):
    """one lock of hair. pudar = the part of its length, from above, without pen line: there it melts into the rest"""
    p = spline([(*q, w) for q, w in zip(pts, r)], 26); p[:, 0] += GH; c = p[:, :3]-np.array([GH, 0, 95]); c[:, 2] *= .6
    v, f = tube(p[:, :3], np.stack([p[:, 3]*flat, p[:, 3]], 1), 12, flat=c/np.linalg.norm(c, axis=1)[:, None]); dt = polos(v)
    if pudar: dt[:, 2] = step(pudar-.12, pudar+.12, np.r_[np.repeat(np.r_[0, 0, 0, 0, np.linspace(0, 1, 26), 1, 1, 1, 1], 12), 0, 1])
    out.append((v, f, dt))
def cincin(miring, O, B, R, A, tinggi, lipat, warna, nama, alur=3.0, n1=360, n2=90, LL=112.):
    """a ring round the head (turban, brim). miring = degrees it leans back; O = its middle (d, y); B, R, A = lower opening, widest place, upper opening: (half width, front, back) along the ring;
    tinggi = [(0 = B .. 1 = R .. 2 = A, height), ...] from below to above; lipat = pen lines [(degrees, 0..1), ...]"""
    c0, s0 = math.cos(rad(miring)), math.sin(rad(miring)); ph = np.arange(n1)*2*pi/n1; vv = np.linspace(0, 1, n2); PH, VV = np.meshgrid(ph, vv); s, c = np.sin(PH), np.cos(PH)
    L3 = [np.stack([q[0]*s, (q[1]+q[2])/2-(q[2]-q[1])/2*c], -1) for q in (B, R, A)]; T_ = np.linspace(0, 1, len(tinggi)); w = spline([(k*50, h, 0) for k, h in tinggi], 200); L_ = np.r_[0, np.cumsum(np.hypot(*np.diff(w[:, :2], axis=0).T))]; w = np.stack([np.interp(vv, L_/L_[-1], w[:, k]) for k in (0, 1)], 1); k = (w[:, 0]/50)[:, None, None]
    P = np.where(k < 1, L3[0]*(1-k)+L3[1]*k, L3[1]*(2-k)+L3[2]*(k-1)); H_ = w[:, 1][:, None]+0*PH; v = np.stack([P[..., 0]+GH, O[0]+c0*P[..., 1]+s0*H_, O[1]+s0*P[..., 1]-c0*H_], -1).reshape(-1, 3); RR = R[0]
    best = np.full(PH.size, 999.); al = np.zeros(PH.size)
    for q in lipat:
        q = spline([(np.radians(p)*RR, h*LL) for p, h in q], 90); T_ = np.gradient(q, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]
        for off in (-2*pi, 0, 2*pi):
            g = np.stack([(PH.ravel()+off)*RR, VV.ravel()*LL], 1); m = np.nonzero(((g > q.min(0)-9) & (g < q.max(0)+9)).all(1))[0]
            if not len(m): continue
            d = g[m][:, None]-q[None]; j = np.argmin((d**2).sum(2), 1); d = d[np.arange(len(m)), j]; s_ = d[:, 0]*T_[j, 1]-d[:, 1]*T_[j, 0]; e = np.minimum(j, 89-j); ds = np.linalg.norm(d, axis=1); s2 = np.where((ds < 6) & (e > 0), s_*(1+1.6*np.exp(-e/4.)), np.where(s_ < 0, -999., 999.)); best[m] = np.where(np.abs(s2) < np.abs(best[m]), s2, best[m]); al[m] = np.maximum(al[m], np.exp(-(ds/5.6)**2)*np.clip(e/14., 0, 1))
    f = grid_faces(n2, n1); nn = normals(v, f); sg = np.sign(np.sum(nn*(v-[GH, O[0], O[1]]))); f = f if sg > 0 else [q[::-1] for q in f]; v = v-nn*sg*(alur*al)[:, None]; add(nama, warna, v, f, np.stack([best*.8, 0*best, 0*best+1], 1))
def kubah(miring, O, e0, lebar, dalam, rows, warna, nama):
    """a cap or cone on the same leaning axis: rows = (height, share of the radius)"""
    c0, s0 = math.cos(rad(miring)), math.sin(rad(miring)); ph = np.arange(90)*2*pi/90; r_ = spline([(h, r*lebar, r) for h, r in rows], 40); v, f = loft([np.stack([GH+lebar*r*np.sin(ph), O[0]+c0*(e0-dalam*r*np.cos(ph))+s0*h, O[1]+s0*(e0-dalam*r*np.cos(ph))-c0*h], 1) for h, _, r in r_]); add(nama, warna, v, f, polos(v))
def besarkan(daftar=('rambut', 'serban', 'topi', 'kopiah', 'telinga')):
    """head units -> body units"""
    kx, ky, od, e = KEP; f = lambda y: e+(y-101)*ky
    for q in PARTS:
        v = q[2]
        if q[0].split('_')[0] in daftar: q[2] = np.stack([(v[:, 0]-GH)*kx, v[:, 1]*kx+od, f(v[:, 2])], 1)
        if q[0] == 'kepala': ASAL['kepala'] = v; v = v*np.stack([1-.62*step(181, 197, v[:, 2]), 1-.40*step(181, 197, v[:, 2]), 1+0*v[:, 0]], 1); w = 1-step(146, 190, v[:, 2]); k = 1+(kx-1)*w; q[2] = np.stack([(v[:, 0]-GH*w)*k, v[:, 1]*k+od*(.35+.65*w), np.where(v[:, 2] < 150, f(v[:, 2]), smooth([150, 168, 190, 262], [f(150), f(150)+(192-f(150))*.5, 192, 262], v[:, 2]))], 1)
def telinga(d, y, sd, sy, sx=1.):
    for q in PARTS:
        if q[0].startswith('telinga'): v = q[2]; q[2] = np.stack([(v[:, 0]-GH)*sx+GH, d+(v[:, 1]-5)*sd, y+(v[:, 2]-118.5)*sy], 1)
def rambut_dasar(garis, tebal, H, batas=None):
    """hair that lies on the skull, cut along a line (d, y)"""
    a = np.arange(120)*2*pi/120; rr = []
    for q in R[:110]: x, d, y = head_ring(q, a, tebal); rr.append(np.stack([x+GH, d, y], 1))
    v, f = loft(rr); x, d, y = v.T; F_ = sdf(garis, d, y); F_ = F_ if batas is None else np.minimum(F_, batas(x, d, y)); v, f = clip(v, f, F_); v, f, dt = thick(v, f, 3, lambda v: np.stack([v[:, 0]*0, v[:, 0]*0+5, v[:, 2]*0+100], 1)); dt[:, 1:2] = 0; dt[:, 0] = 99; H.append((v, f, dt))
def ikat(rows, warna, garis=(), nama='sabuk'):
    """cloth belt round the robe. garis = lines (y in the middle, slope)"""
    n = 160; ph = np.arange(n)*2*pi/n; L = []
    for y, g in rows: x, d = tunic(ph, np.full(n, float(y)), g); L.append(np.stack([x, d, 0*ph+y], 1))
    v = np.vstack(L); f = grid_faces(len(L), n); f = f if np.sum(normals(v, f)*(v*[1, 1, 0])) > 0 else [q[::-1] for q in f]; dt = polos(v)
    for y0, k in garis: a = v[:, 2]-(y0+k*v[:, 0]); dt[:, 0] = np.where(np.abs(a) < np.abs(dt[:, 0]), a, dt[:, 0])
    add(nama, warna, v, f, dt)
def ekor(pts, warna, miring=.4):
    """loose end of the turban, in body units: (x, d, y, half width)"""
    E_ = spline(pts, 50); nt = 40; b = np.arange(nt)*2*pi/nt; rr = []; dl = []
    for i, (x, d, y, w) in enumerate(E_): g = i/49; sx = np.sign(np.cos(b))*np.abs(np.cos(b))**.6*w; u_ = sx/w; rr.append(np.stack([x+sx, d+np.sin(b)*2.0-3*u_**2+2.0*g*np.sin(u_*4.4+.6), y-sx*miring*step(.55, 1, g)+0*b], 1)); dl.append(np.where((np.sin(b) > 0) & (g < .55), (sx-w*.18)*(1+4*step(.35, .55, g)), 99.))
    v, f = loft(rr); dt = polos(v); dt[:50*nt, 0] = np.concatenate(dl); add('ekor', warna, v, f, dt)
def tangan_kaki(kulit, celana, sandal=None):
    exec(bagian('arms and hands', 'legs, feet', ("'kulit'", "'%s'" % kulit), ("one_skin(hand_shapes(), .62, .22)", "simpan('tangan', lambda: one_skin(hand_shapes(), .62, .22))")), globals()); exec(bagian('legs, feet', 'bones', ("'kulit'", "'%s'" % kulit), ("'terakota'", "'%s'" % celana), ("'sandal', *join", "'%s', *join" % (sandal or 'sandal'))), globals())
    PARTS[:] = [q for q in PARTS if q[0].split('_')[0] != 'celana' and (sandal or q[0].split('_')[0] not in ('kaki', 'sandal'))]
def celana(rows, warna):
    """baggy trousers: (x, d, y, half width, half depth) of his right leg"""
    b = np.arange(48)*2*pi/48
    for side, n in ((1, 'R'), (-1, 'L')): v, f = loft([np.stack([side*(p[0]+p[3]*np.cos(b)*(1+.012*np.cos(5*b))), p[1]+p[4]*np.sin(b), p[2]+0*b], 1) for p in spline(rows, 60)]); add('celana_'+n, warna, v, f, polos(v))
def bot(warna, sol, lebar=1., atas=822, kerut=True):
    """closed leather boots"""
    c_ = lambda y, gx, gd, w=1., dd=0.: (lambda b: np.stack([AX+(15.2*w+gx)*np.cos(b)*lebar, AD+dd+(19*w+gd)*np.sin(b)*lebar, 0*b+y], 1))(np.arange(40)*2*pi/40); F = [loft([c_(*q) for q in ((atas, 6.0, 5.0, 1.06, -1), (850, 5.2, 4.6, 1.04, -1), (872, 4.2, 4.0, 1.0, 0), (896, 3.4, 3.6, .99, 0), (912, 5.0, 5.4, 1.0, 1), (922, 3.8, 4.6, 1.0, 1), (934, 4.6, 5.6, 1.06, 0), (948, 4.4, 5.0, 1.1, -1))])]; rr = []
    for s in np.r_[-24.6, np.linspace(-22, 92, 60), 95, 97.5]:
        u = np.linspace(0, 1, 60); sf, tf, yf = foot(np.full(60, min(s, 97.)), u, 3.4+4*(lebar-1)*8); yf = yf-1.6*step(60, 96, s)-2*step(5, 40, s)*np.sin(pi*u); a1 = fw(np.full(60, s), tf, yf, 1); u2 = np.linspace(1, 0, 14)[1:-1]; rr.append(np.vstack([a1, a1[-1]+(a1[0]-a1[-1])*(1-u2)[:, None]]))
    F.append(loft(rr)); bv, bf = simpan('bot_%d_%d' % (round(lebar*100), atas), lambda: one_skin(F, 1.15, .30)); bf = orient(bv, bf); oc = spline([(-29, 0), (-26, -14), (-8, -20.5), (14, -21), (38, -23), (64, -25), (86, -24), (99, -15), (103.5, -2), (99, 13), (86, 26), (66, 30.5), (42, 26.5), (12, 21.5), (-10, 21), (-26, 14), (-29, 0)], 81)[:-1]; ce = oc.mean(0)
    for side, n_ in ((1, 'R'), (-1, 'L')):
        v, f = (bv, bf) if side > 0 else mirror(bv, bf); y = v[:, 2]; dt = polos(v); dt[:, 0] = np.where((np.cos(np.arctan2(v[:, 0]*side-AX, -(v[:, 1]-AD))) > -.2) & kerut, y-(909+.10*(v[:, 0]*side-AX)), 99.); add('sepatu_'+n_, warna, v, f, dt); rr = []
        for yy, k in ((963.4, -.6), (964.4, .8), (970.5, 1.2), (975.6, .8), (976.4, -.6)): o = oc-ce; o = o*(1+(k+4*(lebar-1)*8)/np.linalg.norm(o, axis=1))[:, None]+ce; rr.append(fw(o[:, 0], o[:, 1], yy, side))
        sv, sf = loft(rr); add('sol_'+n_, sol, sv, sf, polos(sv))
ASAL = {}; BOBOT = {}                    # BOBOT: own weights of a part, name -> function of its points (raja.py and others)
exec(open(os.path.join(SINI, 'pangku.py'), encoding='utf8').read())
def selesai(warna):
    """bones, weights and saving"""
    exec(bagian('bones', 'into Blender'), globals()); lama = weights; globals()['lama_'] = lama
    def bobot(name, v, cnt):
        b, s = name.split('_')[0], name[-1]; one = np.ones(len(v))
        if name in BOBOT: return BOBOT[name](v)
        if b == 'janggut': a = .5*step(178, 246, v[:, 2]); return {'kepala_tulang': 1-a, 'dada': a}
        if b in ('kopiah', 'topi', 'serban', 'rambut'): return {'kepala_tulang': one}
        if b == 'pangku': return {'pinggul': one}
        if name.endswith('_bawah'): return lama(b, v, cnt)
        if name == 'kepala': return lama('kepala', ASAL['kepala'], cnt)
        if name == 'ekor': a = step(v[:, 2].min()+8, v[:, 2].min()+70, v[:, 2]); return {'kepala_tulang': 1-a, 'serban_bawah': a}
        if name in ('sabuk', 'dalaman'): return lama('tunik', v, cnt)
        if name == 'tali_tas': return lama('rompi', v, cnt)
        if name == 'tas': return {'pinggul': one}
        if b == 'manset': return lama('lengan_'+s, v, cnt)
        if b in ('sepatu', 'sol'): a = step(905, 928, v[:, 2]) if b == 'sepatu' else one; return {'betis_'+s: 1-a, 'telapak_kaki_'+s: a}
        return lama(name, v, cnt)
    globals()['weights'] = bobot; exec(bagian('into Blender', '', ("'penggembala.blend'", "'%s.blend'" % NAMA), ("'penggembala.glb'", "'%s.glb'" % NAMA), ("COL = {", "COL = {%s, " % repr(warna)[1:-1])), globals())
def lengan(rows, warna, jauh=60):
    exec(bagian('sleeves', 'head, neck', tabel('sleeves', '    (-90, 215.5', 't = np.linspace', repr([tuple(q) for q in rows])[1:-1]+'])\n'), ('[215, 440], [0, 44]', '[215, 500], [0, %d]' % jauh), ("'terakota'", "'%s'" % warna)), globals())
def jubah(T_, warna, tepi, bawah, potong):
    """closed robe. T_ = rows (y, half width, front, back, place of the width); tepi = height of the hem; potong = expression of x, d, y: kept where > 0"""
    exec(bagian('tunic body', 'vest', tabel('tunic body', 'T = Table(', 'def pleat', 'T = Table(%s)\n' % repr(T_)[1:-1]), ('return 869+', 'return %d+' % tepi), ('step(430, 860, y)*5.5', 'step(430, 860, y)*2.6'), ('np.arange(178, 216, 1.2)', 'np.arange(%d, 216, 1.2)' % T_[0][0]), ('np.arange(424, 850, 9)', 'np.arange(424, %d, 9)' % (bawah-8)), ('y = 850+(hem(ph)-850)*t', 'y = %d+(hem(ph)-%d)*t' % (bawah, bawah)), ("np.where(d < 9, np.minimum(y-col, np.where(y < 262, slit, 99)), y-181)", potong), ("'terakota'", "'%s'" % warna)), globals())
def kepala(ubah, hidung, lebar_hidung, kulit, *lain):
    globals()['UBAH_'] = ubah; exec(bagian('head, neck', 'hair', ('t = np.linspace(0, len(rows)-1, 140)', 'rows = UBAH_(rows); t = np.linspace(0, len(rows)-1, 140)'), ('[0, 1.2, 3.4, 5.4, 7.4, 11.0, 14.0, 15.4, 13.6, 8.6, 2.6, 0]', repr(hidung)), ('[6.5, 4.6, 4.5, 5.3, 6.6, 6.8, 6.4]', repr(lebar_hidung)), ('o -= 3.0*g(ax, 17.5, 9)', 'o -= 2.0*g(ax, 17.5, 9)'), ("'kulit'", "'%s'" % kulit), *lain), globals())
