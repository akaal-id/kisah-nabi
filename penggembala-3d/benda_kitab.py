"""Things for the well story: paper, reed pen, ink, books and piles, rope, oil lamp.
   blender -b --factory-startup --python-exit-code 1 --python benda_kitab.py   ->  www/kitab.glb
Same rules as benda() in hewan.py: 0, 0, 0 = where the hand closes, a thing that lies has its underside at y = -lantai (table BENDA in www/hewan.js). The writing is only pen strokes, not real words."""
import os, sys
SRC_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hewan.py'), encoding='utf8').read(); i_, j_ = SRC_.index("def benda():"), SRC_.index("{'domba': domba"); sys.argv = [sys.argv[0], '--', 'kitab']
def isi():
    def b(nama, bahan, v, f, **k): bagian(nama+'__'+bahan, bahan, v, f, **k)
    acak = np.random.default_rng(5)
    def kotak(w, h, d, at=(0, 0, 0), a=0., r=.0025):
        """a box with softened edges: w = x, h = y, d = z"""
        t = np.linspace(0, 2*pi, 45)[:-1]; c, s = np.cos(t), np.sin(t); q = lambda k: np.stack([np.sign(c)*np.abs(c)**.16*(w/2-k), 0*t, np.sign(s)*np.abs(s)**.16*(d/2-k)], 1); R = [q(r)+A(0, -h/2, 0), q(0)+A(0, -h/2+r, 0), q(0)+A(0, h/2-r, 0), q(r)+A(0, h/2, 0)]; v = np.vstack(R+[[(0, -h/2, 0), (0, h/2, 0)]]); m = 44; f = grid(4, m, True)+[(4*m, (j+1) % m, j) for j in range(m)]+[(4*m+1, 3*m+j, 3*m+(j+1) % m) for j in range(m)]; M = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); return v@M.T+A(*at), outward(v, f)
    def tulisan(w, d, y, baris, tepi=.022, akhir=1., rapat=1.):
        """lines of handwriting, read from right to left: strokes with teeth, bowls, tall letters and dots"""
        L = []
        for r in range(baris):
            z = -d/2+tepi+(d-2*tepi)*(r+.5)/baris; g = (d-2*tepi)/baris*.36; x = w/2-tepi; stop = -w/2+tepi if r < baris-1 else w/2-tepi-(w-2*tepi)*akhir
            while x > stop+.004:
                n = acak.integers(2, 6); P = [(x, z)]
                for _ in range(n):
                    s = g*acak.uniform(.8, 1.3); k = acak.integers(4)
                    if k == 0: P += [(x-s*.25, z-g*1.5), (x-s*.35, z)]; x -= s*.5
                    elif k == 1: P += [(x-s*.3, z-g*.5), (x-s*.6, z)]; x -= s*.7
                    elif k == 2: P += [(x-s*.5, z+g*.75), (x-s*1.1, z+g*.1)]; x -= s*1.2
                    else: P += [(x-s*.6, z+g*.06)]; x -= s*.7
                    if acak.random() < .3: q = x+s*.4; L.append([A(q, y(q, z), z+g*acak.choice([-1.3, 1.3])), A(q-.0012, y(q, z), z+g*1.3*0+z*0+g*acak.choice([-1.25, 1.25]))] if False else [A(q, y(q, z+g*1.25), z+g*1.25), A(q-.0014, y(q, z+g*1.25), z+g*1.25+.0006)])
                L.append([A(p, y(p, q), q) for p, q in P]); x -= g*.75*rapat
        return L
    def lembar(w, d, lengkung, at=(0, 0, 0), a=0., n=14, tebal=.0008):
        X, Z = np.meshgrid(np.linspace(-w/2, w/2, n), np.linspace(-d/2, d/2, n), indexing='ij'); Y = lengkung(X, Z); M = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); at_ = np.stack([X, Y+tebal, Z], -1).reshape(-1, 3); bw = np.stack([X, Y, Z], -1).reshape(-1, 3); v = np.vstack([at_, bw])@M.T+A(*at); g = grid(n, n); k = n*n; e = [i*n for i in range(n)]+[(n-1)*n+i for i in range(1, n)]+[i*n+n-1 for i in range(n-2, -1, -1)]+[i for i in range(n-2, 0, -1)]; f = [q[::-1] for q in g]+[tuple(i+k for i in q) for q in g]+[(e[i], e[(i+1) % len(e)], e[(i+1) % len(e)]+k, e[i]+k) for i in range(len(e))]; nn = normals(v, f); f = f if nn[k//2+n//2, 1] > 0 else [q[::-1] for q in f]; return v, f
    # ---- paper: one sheet, empty or written; and a thin board to write on
    ly = lambda x, z: .004*np.sin(np.asarray(x)*14+.6)*np.cos(np.asarray(z)*9)+.10*np.asarray(x)**2
    for nama, tulis in (('kertas', 0), ('kertas_tulis', 1)):
        b(nama, 'kertas_s', *lembar(.20, .28, ly), arah=False)
        if tulis: goresan(tulisan(.20, .28, lambda x, z: float(ly(x, z))+.0011, 13, akhir=.6), None, .0009, nama+'__garis')
    datar = lambda x, z: 0*np.asarray(x); b('papan_tulis', 'kayu_s', *kotak(.25, .010, .33, r=.002)); v, f = lembar(.20, .28, lambda x, z: .0062+.0012*np.sin(x*20)*np.cos(z*12)); b('papan_tulis', 'kertas_s', v, f, arah=False); goresan(tulisan(.20, .28, lambda x, z: .0062+.0012*math.sin(x*20)*math.cos(z*12)+.0011, 13, akhir=.0001+.45)[:-1], None, .0009, 'papan_tulis__garis')
    b('papan_kosong', 'kayu_s', *kotak(.25, .010, .33, r=.002)); v, f = lembar(.20, .28, lambda x, z: .0062+.0012*np.sin(x*20)*np.cos(z*12)); b('papan_kosong', 'kertas_s', v, f, arah=False)
    # ---- reed pen: hollow reed, knots, cut nib. y runs from the nib to the end
    p = spline(np.array([(0, -.050, 0, .0032), (0, -.030, 0, .0040), (0, .02, 0, .0042), (.001, .08, 0, .0043), (.002, .125, .001, .0042)]), 30); v, f = tube(p[:, :3], p[:, 3], 10); b('pena', 'buluh_s', v, f); v = np.array([(-.0034, -.050, .0012), (.0034, -.050, .0012), (.0009, -.072, .0002), (-.0009, -.072, .0002), (-.0030, -.048, -.0026), (.0030, -.048, -.0026), (.0008, -.070, -.0006), (-.0008, -.070, -.0006)]); b('pena', 'tinta_s', v, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)]); goresan([[A(math.cos(q)*.0044, y, math.sin(q)*.0044) for q in np.linspace(a, a+2.4, 6)] for y in (.030, .032, .092) for a in (0, 2.1, 4.2)], None, .0005, 'pena__garis')
    # ---- ink: small glazed pot, dark ink, a wad of silk fibres
    v, f = lathe([(.001, 0), (.030, 0), (.036, .005), (.041, .020), (.039, .036), (.030, .045), (.031, .050), (.025, .050), (.023, .043), (.001, .040)], A(0, 0, 0), 30); b('tinta', 'keramik_s', v, f, arah=False); v, f = lathe([(.0238, .0445), (.001, .0445)], A(0, 0, 0), 26); b('tinta', 'tinta_s', v, f, tebal=0, arah=False); a = np.linspace(0, 2*pi, 30); goresan([np.stack([np.cos(q)*r, 0*q+y, np.sin(q)*r], 1) for r, y in ((.0412, .017), (.0410, .026)) for q in (a[:16], a[15:])], None, .0008, 'tinta__garis')
    # ---- books: leather over boards, the flap of the old bindings, pressed frame and almond in the middle
    def kitab(nama, kulit, w, h, d, at=(0, 0, 0), a=0., lipat=True, hias=True):
        M = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); at = A(*at); t = lambda q: np.asarray(q)@M.T+at; k = .0045
        for y in (-h/2+k/2, h/2-k/2): v, f = kotak(w, k, d, r=.0015); b(nama, kulit, t(v+A(0, y, 0)), f)
        v, f = kotak(w-.009, h-2*k+.001, d-.010, r=.001); b(nama, 'kertas_t', t(v+A(-.002, 0, 0)), f)
        s = np.linspace(-1, 1, 9); u = np.stack([w/2-.004+.0065*np.sqrt(np.maximum(0, 1-s**2*.86)), s*(h/2-.001)], 1); P = np.array([[(x, y, z) for x, y in u] for z in np.linspace(-d/2, d/2, 6)]); v = P.reshape(-1, 3); f = grid(6, 9); f = f if normals(v, f)[:, 0].mean() > 0 else [q[::-1] for q in f]; b(nama, kulit, t(v), f, arah=False)                                                # spine on the right: Arabic books open the other way
        if lipat: p_ = np.array([(-w/2-.001, -d/2+.004), (-w/2-.001, d/2-.004), (-w/2+.040, d*.16), (-w/2+.058, 0), (-w/2+.040, -d*.16)]); y0 = h/2+.0008; v = np.vstack([np.c_[p_[:, 0], np.full(5, y0+.0032), p_[:, 1]], np.c_[p_[:, 0], np.full(5, y0), p_[:, 1]]]); f = [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)]+[(i, i+5, (i+1) % 5+5, (i+1) % 5) for i in range(5)]; b(nama, kulit, t(v), f); v, f = kotak(.004, h, d-.010, r=.001); b(nama, kulit, t(v+A(-w/2-.001, 0, 0)), f)
        G = [[A(-w/2+.004, y, z), A(0, y, z+.0004), A(w/2-.012, y, z)] for y in np.linspace(-h/2+.011, h/2-.011, max(2, int(h/.012))) for z in (d/2-.0045,)]+[[A(-w/2+.0045-.0028*(not lipat), y, z) for z in np.linspace(-d/2+.01, d/2-.01, 4)] for y in np.linspace(-h/2+.012, h/2-.012, 3) if not lipat]
        if hias: y = h/2+.0006; x0, x1, z1 = -w/2+.012, w/2-.014, d/2-.014; G += [[A(*p), (A(*p)+A(*q))/2, A(*q)] for p, q in zip([(x0, y, -z1), (x1, y, -z1), (x1, y, z1), (x0, y, z1)], [(x1, y, -z1), (x1, y, z1), (x0, y, z1), (x0, y, -z1)])]; q = np.linspace(0, 2*pi, 25); al = lambda s: [A((x0+x1)/2+.012+s*.024*np.sin(a_)*(1+.0*a_), y, s*.046*np.cos(a_)*abs(np.cos(a_))**.25) for a_ in q]; G += [al(1)[:13], al(1)[12:], al(.55)[:13], al(.55)[12:]]
        goresan([[t(p) for p in g] for g in G], None, .0007, nama+'__garis')
    kitab('kitab', 'kulit_merah_s', .19, .062, .27)
    # fourteen volumes in two piles, none exactly straight
    W_ = ['kulit_merah_s', 'kulit_hijau_s', 'kulit_cokelat_s', 'kulit_merah_s', 'kulit_biru_s', 'kulit_cokelat_s', 'kulit_hijau_s']
    for c, x in enumerate((-.13, .13)):
        y = 0.
        for i in range(7): h = acak.uniform(.050, .066); kitab('kitab_belasan', W_[(i+c*3) % 7], .19*acak.uniform(.97, 1.02), h, .27*acak.uniform(.97, 1.02), (x+acak.normal()*.006, y+h/2, acak.normal()*.008), acak.normal()*.05+(pi if acak.random() < .4 else 0), lipat=i == 6, hias=i == 6); y += h+.0035
    # ---- open book
    w, d = .185, .26; u = np.linspace(0, 1, 20); yy = .032*np.sin(np.minimum(u*2.2, 1)*pi/2)*(1-.55*u)+.008*(1-u)
    for s in (-1, 1):
        v, f = kotak(w+.014, .006, d+.018, (s*(w/2+.004), .003, 0), r=.0015); b('kitab_terbuka', 'kulit_merah_s', v, f)
        for k, bh in ((0, 'kertas_t'), (1, 'kertas_t'), (2, 'kertas_s')):
            zz = np.linspace(-d/2, d/2, 8); P = np.array([np.stack([s*(.001+u*(w-.003*k)), yy*(1-.06*(2-k))+.0060+.0034*k, 0*u+z], 1) for z in zz]); at_ = P.reshape(-1, 3); bw = at_*A(1, 0, 1)+A(0, .006, 0); m = 20; g = grid(8, m); e = [i*m for i in range(8)]+[7*m+i for i in range(1, m)]+[i*m+m-1 for i in range(6, -1, -1)]+[i for i in range(m-2, 0, -1)]; f = g+[(e[i], e[(i+1) % len(e)], e[(i+1) % len(e)]+8*m, e[i]+8*m) for i in range(len(e))]; v = np.vstack([at_, bw]); nn = normals(v, f); f = f if nn[4*m+10, 1] > 0 else [q[::-1] for q in f]; b('kitab_terbuka', bh, v, f, arah=False)
        top = lambda x, z, s=s: float(np.interp(abs(x), u*(w-.006), yy))+.0135
        L = [[p+A(s*w/2, 0, 0) for p in g] for g in tulisan(w, d, lambda x, z: 0, 14, .020, .7 if s < 0 else 1.)]; goresan([[A(p[0], top(p[0], p[2]), p[2]) for p in g] for g in L], None, .0008, 'kitab_terbuka__garis')
    # ---- loose written sheets that grow: thin, middle, high
    for nama, n in (('tumpukan_tipis', 5), ('tumpukan_sedang', 14), ('tumpukan_tinggi', 34)):
        y = 0.
        for i in range(n):
            g = .0030 if n > 6 else .0022; a, x, z = acak.normal()*.07, acak.normal()*.007, acak.normal()*.008; c = acak.uniform(-.002, .003); v, f = lembar(.20, .28, lambda X, Z: c*np.sin(X*12+i)+.0012*np.cos(Z*15+i), (x, y, z), a, 9, .0016); b(nama, 'kertas_s' if i % 3 else 'kertas_t', v, f, arah=False, tebal=.8)
            if i == n-1: M = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); goresan([[p@M.T+A(x, y, z) for p in q] for q in tulisan(.20, .28, lambda X, Z: float(c*math.sin(X*12+i)+.0012*math.cos(Z*15+i))+.0021, 13, akhir=.8)], None, .0009, nama+'__garis')
            y += g
    # ---- rope: a coil that lies, and five metres that hang with a loop at the end (0 = the top)
    def puntir(p, r, nama):
        """three strands: grooves run round the rope as pen lines"""
        p = np.asarray(p, float); v, f = tube(p, r, 10); b(nama, 'tali_s', v, f, arah=False); T_ = unit(np.gradient(p, axis=0)); k = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; L = []
        for s in np.arange(.02, k[-1]-.02, r*3.4): i = int(np.searchsorted(k, s)); i = min(i, len(p)-1); q = unit(np.cross(T_[i], A(.3, .9, .2))); w_ = np.cross(T_[i], q); L += [[p[i]+T_[i]*r*(t-.5)*1.6+(q*math.cos(o+t*2.0)+w_*math.sin(o+t*2.0))*r*1.02 for t in np.linspace(0, 1, 4)] for o in (0, 2.09, 4.19)]
        goresan(L, None, .0009, nama+'__garis')
    a = np.linspace(0, 2*pi*4.6, 190); puntir(np.stack([np.cos(a)*(.17-.004*a/2+.010*np.sin(a*.7)), .013+.0052*a/2.2+.006*np.sin(a*2.3), np.sin(a)*(.165-.004*a/2)], 1), .012, 'gulungan_tali')
    s = np.linspace(0, 1, 90); g = np.stack([.012*np.sin(s*9), -4.6*s, .010*np.cos(s*7)], 1); q = np.linspace(0, 2*pi, 30); puntir(np.vstack([g, np.stack([.11*np.sin(q)+.012*math.sin(9), -4.6-.17*(1-np.cos(q)), 0*q+.010*math.cos(7)], 1)[1:]]), .012, 'tali_turun')
    v, f = bola((.004, -4.6, .008), (.024, .03, .024), 2); b('tali_turun', 'tali_s', v, f)
    # ---- small clay lamp
    a = np.linspace(0, 2*pi, 49)[:-1]; R = []
    for r, y in ((.001, 0), (.026, 0), (.042, .010), (.052, .026), (.049, .027), (.038, .013), (.020, .007), (.001, .006)): j = r/.052; q = np.exp(-(np.minimum(a, 2*pi-a)/.42)**2)*j**2; R.append(np.stack([np.cos(a)*r*(1+.55*q), 0*a+y+.006*q, np.sin(a)*r*(1-.35*np.exp(-(np.minimum(a, 2*pi-a)/.8)**2)*j**2)], 1))                       # an open saucer, pinched on one side for the wick
    v = np.vstack(R); f = grid(8, 48, True); f = f if normals(v, f)[2*48:3*48, 1].mean() < 0 else [q[::-1] for q in f]; b('lampu_minyak', 'keramik_t', v, f, arah=False); v, f = lathe([(.040, .017), (.001, .017)], A(-.002, 0, 0), 30); b('lampu_minyak', 'minyak_s', v, f, tebal=0, arah=False); v, f = pipa([(.020, .018, 0), (.055, .026, 0), (.078, .037, 0)], [.0035, .0035, .0026], 12, 8); b('lampu_minyak', 'kertas_t', v, f)
depan = SRC_[:i_]; belakang = SRC_[j_:]; belakang = belakang[belakang.index('\n')+1:]
exec(compile(depan, 'hewan.py', 'exec')); exec(compile('NAMA = "kitab"', 'x', 'exec')); isi(); K_ = {}
for n_, m_, v_, f_, _, d_ in BAG: K_.setdefault((n_, m_), []).append((v_, f_, d_))                       # one mesh for each colour of a thing: quicker to draw
BAG[:] = [(n_, m_, *gabung([(v_, f_) for v_, f_, _ in L_]), None, np.vstack([d_ for _, _, d_ in L_])) for (n_, m_), L_ in K_.items()]; exec(compile(belakang, 'hewan.py', 'exec'))
