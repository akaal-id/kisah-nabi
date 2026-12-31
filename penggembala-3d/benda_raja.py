"""Things for the kingdom story: bow at rest, bow drawn with the arrow on it, one arrow, quiver, the rope round the trunk, the cap left on the floor.
   blender -b --factory-startup --python-exit-code 1 --python benda_raja.py   ->  www/panahan.glb
Same rules as benda() in hewan.py: 0, 0, 0 = where the hand closes. For a stick (pegang) y runs along the thumb and x along the fingers: the bow stands along y, the arrow flies to +x."""
import os, sys
SRC_ = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hewan.py'), encoding='utf8').read(); i_, j_ = SRC_.index("def benda():"), SRC_.index("{'domba': domba"); sys.argv = [sys.argv[0], '--', 'panahan']
def isi():
    def b(nama, bahan, v, f, **k): bagian(nama+'__'+bahan, bahan, v, f, **k)
    def busur(nama, tarik):
        """tarik = how far the string is pulled back, in metres"""
        k = tarik/.60; ujung = (-.17-.16*k, .60-.10*k); P = [(ujung[0]+.035, -ujung[1]-.055), (ujung[0], -ujung[1]), (-.075-.075*k, -.44+.05*k), (.010-.01*k, -.22), (0, 0), (.010-.01*k, .22), (-.075-.075*k, .44-.05*k), (ujung[0], ujung[1]), (ujung[0]+.035, ujung[1]+.055)]
        v, f = pipa([(x, y, 0) for x, y in P], [.007, .0095, .0125, .0145, .0150, .0145, .0125, .0095, .007], 70, 12); b(nama, 'kayu_busur', v, f); s = np.linspace(-.062, .062, 12); v, f = tube(np.stack([0*s, s, 0*s], 1), .0185, 14); b(nama, 'kulit_cokelat_s', v, f)
        goresan([[A(math.cos(a)*.0189, y+.003*math.sin(a), math.sin(a)*.0189) for a in np.linspace(q, q+2.6, 7)] for y in np.arange(-.05, .055, .017) for q in (0, 3.1)], None, .0011, nama+'__garis')
        g = (ujung[0]-tarik*.0-.0, 0.) if not tarik else (-tarik, 0.); T = [A(ujung[0], ujung[1], 0), A(*g, 0), A(ujung[0], -ujung[1], 0)]; v, f = gabung([tube(np.linspace(T[0], T[1], 6), .0028, 6), tube(np.linspace(T[1], T[2], 6), .0028, 6)]); b(nama, 'kertas_s', v, f, tebal=.6)
    def panah(nama, x0, z=0., y=0.):
        """an arrow whose nock lies at x0"""
        L = .74; v, f = tube(np.array([(x0, y, z), (x0+L*.5, y, z), (x0+L, y, z)]), .0052, 8); b(nama, 'buluh_s', v, f, tebal=.7); x1 = x0+L; v = np.array([(x1-.012, y+.004, z), (x1+.008, y+.020, z), (x1+.075, y, z), (x1+.008, y-.020, z), (x1-.012, y-.004, z), (x1+.02, y, z+.0055), (x1+.02, y, z-.0055)]); b(nama, 'besi_s', v, [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 0, 5), (1, 0, 6), (2, 1, 6), (3, 2, 6), (4, 3, 6), (0, 4, 6)], tebal=.7)
        for a in (0, 2.09, 4.19):
            d = A(0, math.cos(a), math.sin(a)); w = A(0, -math.sin(a), math.cos(a))*.0009; q = [A(x0+.018, y, z)+d*.004, A(x0+.012, y, z)+d*.026, A(x0+.075, y, z)+d*.026, A(x0+.115, y, z)+d*.004]; v = np.array([p+w for p in q]+[p-w for p in q]); b(nama, 'bulu_panah', v, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], tebal=.6)
    busur('busur', 0.); busur('busur_tarik', .55); panah('busur_tarik', -.545, .016, .012); panah('panah', -.37)
    # quiver: leather tube, opening above, five arrows; it stands or hangs, 0 = the middle
    v, f = lathe([(.001, -.27), (.040, -.27), (.050, -.255), (.056, 0), (.062, .22), (.066, .225), (.066, .245), (.056, .245), (.050, .10), (.001, .09)], A(0, 0, 0), 26); b('tempat_panah', 'kulit_cokelat_s', v, f, arah=False); a = np.linspace(0, 2*pi, 30); goresan([np.stack([np.cos(a)*r, 0*a+y, np.sin(a)*r], 1) for r, y in ((.0595, .14), (.0580, .10), (.0528, -.19))], None, .0016, 'tempat_panah__garis')
    v, f = pipa([(.060, .18, 0), (.115, .10, 0), (.125, -.05, 0), (.100, -.18, 0), (.053, -.21, 0)], [.007]*5, 24, 8); b('tempat_panah', 'kulit_merah_s', v, f)
    for i, (x, z, m) in enumerate(((0, 0, .02), (.024, .012, -.06), (-.022, .016, .07), (.010, -.026, .03), (-.014, -.018, -.05))):
        t = A(math.sin(m), math.cos(m), .04*(i-2)); t = t/np.linalg.norm(t); p0, p1 = A(x, .05, z), A(x, .05, z)+t*(.40+.02*i); v, f = tube(np.array([p0, (p0+p1)/2, p1]), .005, 7); b('tempat_panah', 'buluh_s', v, f, tebal=.6)
        for q in (0, 2.09, 4.19): d = unit(np.cross(t, A(math.cos(q), .2, math.sin(q)))); w = unit(np.cross(t, d))*.0009; s = [p1-t*.02+d*.003, p1-t*.012+d*.024, p1-t*.075+d*.024, p1-t*.115+d*.003]; v = np.array([u+w for u in s]+[u-w for u in s]); b('tempat_panah', 'bulu_panah', v, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)], tebal=.6)
    # rope round trunk and chest: 0 = ground of the trunk, his middle at z = .30
    for i, (y, m) in enumerate(((1.02, .02), (1.055, -.015), (1.09, .03), (1.29, -.02), (1.325, .02))): a = np.linspace(0, 2*pi, 70); rx, rz0, rz1 = (.215, .485, -.21) if i < 3 else (.225, .47, -.20); p = np.stack([np.sin(a)*rx*np.where(np.cos(a) > 0, 1, .95), y+m*np.sin(a*1)+.004*np.sin(a*9), np.where(np.cos(a) > 0, .14+np.cos(a)*(rz0-.14), .14+np.cos(a)*(.14-rz1))], 1); v, f = tube(p, .0125, 9); b('tali_ikat', 'tali_s', v, f); goresan([[p[j]+unit(p[j]*A(1, 0, 1)-A(0, 0, .14))*.0125+A(0, q, 0) for q in np.linspace(-.007, .007, 3)] for j in range(1, 69, 2)], None, .0012, 'tali_ikat__garis')
    # the cap and shoulder cloth of the companion, left on the floor
    a = np.linspace(0, 2*pi, 44)[:-1]; v, f = lathe([(.001, .098), (.06, .097), (.098, .086), (.112, .060), (.114, .012), (.108, .002), (.100, .010), (.098, .05), (.001, .072)][::-1], A(0, 0, 0), 40); R_ = rot('z', 24)@rot('x', -14); v = v@R_.T+A(0, .035, 0); v[:, 1] = np.maximum(v[:, 1], .002); b('topi_jatuh', 'zaitun_s', v, f, arah=False)
    U, V = np.meshgrid(np.linspace(0, 1, 60), np.linspace(0, 1, 20), indexing='ij'); X = -.52+.95*U+.05*np.sin(V*5); Z = .10+.22*np.sin(U*5.2)+(V-.5)*.17*(1+.4*np.sin(U*9)); Y = .010+.030*np.abs(np.sin(U*16+V*4))*np.sin(V*pi)+.014*np.sin(V*9+U*12)**2; v = np.vstack([np.stack([X, Y+.004, Z], -1).reshape(-1, 3), np.stack([X, 0*Y+.001, Z], -1).reshape(-1, 3)]); g = grid(60, 20); n = normals(v, g); g = g if n[610, 1] < 0 else [q[::-1] for q in g]; b('topi_jatuh', 'krem_s', v, g, arah=False)
depan = SRC_[:i_]; belakang = SRC_[j_:]; belakang = belakang[belakang.index('\n')+1:]
exec(compile(depan, 'hewan.py', 'exec')); exec(compile('NAMA = "panahan"', 'x', 'exec')); isi(); K_ = {}
for n_, m_, v_, f_, _, d_ in BAG: K_.setdefault((n_, m_), []).append((v_, f_, d_))
BAG[:] = [(n_, m_, *gabung([(v_, f_) for v_, f_, _ in L_]), None, np.vstack([d_ for _, _, d_ in L_])) for (n_, m_), L_ in K_.items()]; exec(compile(belakang, 'hewan.py', 'exec'))
