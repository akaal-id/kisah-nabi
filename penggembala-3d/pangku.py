"""The lap of somebody who sits cross-legged: robes over folded legs do not follow the bones well, so the cloth of a sitting person is a shape of its own.
Used with exec() by alat_orang.py and sarakhsi.py, before the bones. belah() cuts the skirt of a robe loose; pangku() makes the lap. www/view.js shows one or the other (orang.duduk).
The seat: hips .77 m lower than standing (gerakan.py), so the floor lies at y = 570 in body units."""
LANTAI = 570.
def belah(*nama, y=430.):
    for n in nama:
        k = next(i for i, q in enumerate(PARTS) if q[0] == n); _, mat, v, f, d, b = PARTS[k]; m = np.array([v[list(q), 2].mean() for q in f]) > y; PARTS.pop(k)
        for akhir, pilih in (('', ~m), ('_bawah', m)):
            g = [q for q, p in zip(f, pilih) if p]; u = sorted({i for q in g for i in q}); r = {o: i for i, o in enumerate(u)}; PARTS.append([n+akhir, mat, v[u], [tuple(r[i] for i in q) for q in g], d[u], b])
def pangku(nama, mat, tambah=0., tepi=None, sampai=None, garis=(), lebar=1., n=200, m=46):
    """tepi = (angle at the waist, half way, at the floor): open in front up to there (a coat). sampai = only this share of the way out (a short robe over trousers). garis = pen lines [(angle, share), ...]"""
    ph = np.arange(n)*2*pi/n; a = np.degrees((ph+pi) % (2*pi)-pi); aa = np.abs(a); wx, wd = tunic(ph, np.full(n, 428.), 2.+tambah); r = smooth([0, 25, 45, 62, 80, 100, 125, 150, 180], [152, 166, 196, 214, 200, 160, 124, 112, 110], aa)*lebar+tambah*1.5+3.0*np.cos(9*ph+.8)*step(30, 90, aa); gx, gd = np.sin(ph)*r, -30-np.cos(ph)*r
    u = np.linspace(0, 1, m); kn = np.linspace(0, 1, 8); Yt = 532-32*np.exp(-((aa-56)/27)**2)-tambah*.8; w = step(92, 138, aa); X = np.zeros((m, n, 3))
    for j in range(n):
        s = smooth(kn, (1-w[j])*np.array([0, .06, .2, .55, .85, .97, 1, .985])+w[j]*np.array([0, .15, .35, .6, .8, .93, 1, .99]), u); y = smooth(kn, (1-w[j])*np.array([428, Yt[j]-46, Yt[j]-9, Yt[j], Yt[j]+7, Yt[j]+24, 557, 571])+w[j]*np.array([428, 455, 482, 508, 532, 552, 564, 571]), u); X[:, j] = np.stack([wx[j]+(gx[j]-wx[j])*s, wd[j]+(gd[j]-wd[j])*s, y], 1)
    v = X.reshape(-1, 3); f = grid_faces(m, n); nn = normals(v, f); f = f if np.sum(nn*(v-[0, -20, 540])) > 0 else [q[::-1] for q in f]; dt = np.tile([99., 0, 1], (len(v), 1)); P_ = np.stack([np.repeat(a[None], m, 0).ravel()*2.4, np.repeat(u[:, None], n, 1).ravel()*190], 1)
    for g in garis:
        c = spline([(p*2.4, q*190, 0) for p, q in g], 60)[:, :2]; T_ = np.gradient(c, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; d = P_[:, None]-c[None]; k = np.argmin((d**2).sum(2), 1); d = d[np.arange(len(v)), k]; s_ = d[:, 0]*T_[k, 1]-d[:, 1]*T_[k, 0]; e = np.minimum(k, 59-k); q = np.where((np.linalg.norm(d, axis=1) < 7) & (e > 0), s_*(1+1.8*np.exp(-e/4.)), np.where(s_ < 0, -999., 999.)); dt[:, 0] = np.where(np.abs(q) < np.abs(dt[:, 0]), q, dt[:, 0])
    ab, ub = np.repeat(aa[None], m, 0).ravel(), np.repeat(u[:, None], n, 1).ravel()
    if tepi or sampai:
        F_ = (ab-smooth([0, .35, 1], tepi, ub))*2.2 if tepi else (sampai+.03*np.cos(np.radians(ab)*3)-ub)*190; i0 = dt.copy(); v2, f = clip(v, f, F_); from_ = KDTree(len(v)); [from_.insert(p, i) for i, p in enumerate(v)]; from_.balance(); dt = np.array([i0[from_.find(p)[1]] for p in v2]); v = v2; E = {}
        for q in f:
            for i in range(len(q)): E[(q[i], q[(i+1) % len(q)])] = 1
        rim = sorted({i for (p, q) in E if (q, p) not in E for i in (p, q)}); rim = [i for i in rim if v[i, 2] < 566 and v[i, 2] > 429.5]; kd = KDTree(len(rim)); [kd.insert(v[i], i) for i in rim]; kd.balance(); jr = np.array([kd.find(p)[2] for p in v]); dt[:, 0] = np.where(jr < np.abs(dt[:, 0]), jr, dt[:, 0])
    add(nama, mat, v, f, dt)
