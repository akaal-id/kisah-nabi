"""Animals and things to hold, in the drawn style.
   blender -b --factory-startup --python-exit-code 1 --python hewan.py -- domba|anjing|benda   ->  www/<name>.glb
Metres, axes of the web page: x = its left, y up, z = where it looks. Shapes use the tools of padang.py. Every point carries _data like the people:
distance to a drawn line (99 = none), forced shade, thickness of the outline. Bones have the same names in every animal, so www/hewan.js moves them all."""
import os, sys
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'padang.py'), encoding='utf8').read(); BARIS = SRC.split('\n'); i = SRC.index('# ------------------------------------------------------------------ ground'); exec(compile(SRC[:i], 'padang.py', 'exec'))
def fungsi(*nama):
    for n in nama:
        i = next(k for k, l in enumerate(BARIS) if l.startswith('def %s(' % n)); j = i+1
        while j < len(BARIS) and BARIS[j].startswith((' ', '\t')): j += 1
        exec(compile('\n'.join(BARIS[i:j]), 'padang.py: '+n, 'exec'), globals())
fungsi('ball'); NAMA = sys.argv[sys.argv.index('--')+1]; rng = np.random.default_rng(5); BAG = []; TULANG = {}
def bagian(nama, bahan, v, f, bobot=None, gelap=0., tebal=1., garis_=None, arah=True):
    v = np.asarray(v, float); f = [tuple(int(i) for i in q) for q in f]
    if arah: f = outward(v-v.mean(0), f)
    BAG.append((nama, bahan, v, f, bobot, np.stack([np.full(len(v), 99.) if garis_ is None else garis_, np.full(len(v), float(gelap)), np.full(len(v), float(tebal))], 1)))
def gabung(L): o = np.cumsum([0]+[len(v) for v, _ in L]); return np.vstack([v for v, _ in L]), [tuple(int(i)+int(o[k]) for i in q) for k, (_, f) in enumerate(L) for q in f]
def bola(c, r, sub=3, putar=None): v, f = ball(A(0, 0, 0), A(1, 1, 1)*r, sub, 0); v = v if putar is None else v@putar.T; return v+c, f
def rot(ax, d): c, s = math.cos(math.radians(d)), math.sin(math.radians(d)); return {'x': np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), 'y': np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]]), 'z': np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[ax]
def pipa(p, r, n=20, m=16): p = spline(np.c_[np.array(p, float), np.array(r, float)], n); v, f = tube(p[:, :3], p[:, 3], m); return v, f
def goresan(L, tulang, lebar=.0022, nama='garis'):
    """pen strokes lying on the skin"""
    V = []
    for p in L: p = spline(np.asarray(p, float), 14); n = len(p); V.append(tube(p, lebar*np.sin(np.linspace(.2, pi-.2, n))**.7, 5))
    v, f = gabung(V); bagian(nama, 'garis', v, f, tulang, tebal=0, arah=False)
def dekat(tulang, sigma=5., batas=None):
    """weights by the distance to the bones"""
    def w(v):
        D = []
        for n in tulang:
            a, b = (np.array(q, float) for q in TULANG[n][:2]); ab = b-a; t = np.clip(((v-a)@ab)/(ab@ab), 0, 1); d = np.linalg.norm(v-a-t[:, None]*ab, axis=1)
            if n[-1] in 'RL' and '_' in n: s = -1 if n[-1] == 'R' else 1; d = d+np.maximum(0, -s*v[:, 0]+.004)*8+np.maximum(0, v[:, 1]-(batas or 9))*3.5
            D.append(1/(d+.012)**sigma)
        D = np.array(D); D = D/D.sum(0); return {n: D[i] for i, n in enumerate(tulang)}
    return w
def satu(n): return lambda v: {n: np.ones(len(v))}
def kaki_bobot(n, y1, y2, e=.03): return lambda v: (lambda a, b: {n % 'atas': 1-a, n % 'bawah': a*(1-b), n % 'kaki': a*b})(step(y1+e, y1-e, v[:, 1]), step(y2+e, y2-e, v[:, 1]))
def rangka(tinggi, panggul, pinggang, dada, leher0, kepala0, moncong, ekor, depan, belakang):
    T = TULANG; T['akar'] = ((0, 0, 0), (0, .08, 0), None); T['panggul'] = (pinggang, panggul, 'akar'); T['punggung'] = (pinggang, dada, 'akar'); T['dada'] = (dada, leher0, 'punggung'); T['leher'] = (leher0, kepala0, 'dada'); T['kepala'] = (kepala0, moncong, 'leher')
    T['ekor1'] = (ekor[0], ekor[1], 'panggul'); T['ekor2'] = (ekor[1], ekor[2], 'ekor1')
    for s, n in ((-1, 'R'), (1, 'L')):
        for k, q, ind in (('depan', depan, 'dada'), ('belakang', belakang, 'panggul')): q = [(s*x, y, z) for x, y, z in q]; T['%s_atas_%s' % (k, n)] = (q[0], q[1], ind); T['%s_bawah_%s' % (k, n)] = (q[1], q[2], '%s_atas_%s' % (k, n)); T['%s_kaki_%s' % (k, n)] = (q[2], (q[2][0], q[2][1]-.02, q[2][2]+.05), '%s_bawah_%s' % (k, n))
def telinga(p, q):
    for s, n in ((-1, 'R'), (1, 'L')): TULANG['telinga_'+n] = ((s*p[0], p[1], p[2]), (s*q[0], q[1], q[2]), 'kepala')
def mata(x, y, z, r, putih=True):
    for s, n in ((-1, 'R'), (1, 'L')):
        v, f = bola(A(s*x, y, z), A(.42, 1.12, 1)*r, 3); bagian('mata_'+n, 'mata', v, f, satu('kepala'), tebal=.4)
        if putih: v, f = bola(A(s*(x+r*.34), y+r*.42, z+r*.36), A(.25, .32, .32)*r, 2); bagian('kilau_'+n, 'kilau', v, f, satu('kepala'), tebal=0)
def permukaan(v, f): return BVHTree.FromPolygons(np.asarray(v).tolist(), f)

def domba():
    D, K = [(.105, .43, .25), (.108, .235, .262), (.108, .060, .250)], [(.105, .46, -.27), (.112, .235, -.335), (.112, .060, -.300)]
    rangka(.7, (0, .54, -.36), (0, .55, -.08), (0, .56, .20), (0, .60, .33), (0, .775, .475), (0, .715, .665), [(0, .56, -.40), (0, .44, -.47), (0, .33, -.475)], D, K); telinga((.052, .805, .475), (.155, .770, .462))
    # wool: a heap of round locks grown together
    L = [bola(A(0, .535, -.03), A(.185, .185, .37)), bola(A(0, .60, .32), A(.115, .15, .13)), bola(A(0, .68, .385), A(.085, .10, .09))]
    for i in range(150):
        a = i*2.39996; h = 1-2*(i+.5)/150; r = math.sqrt(1-h*h); d = A(math.cos(a)*r, math.sin(a)*r, h); c = A(0, .535, -.03)+d*A(.178, .176, .365); L.append(bola(c, rng.uniform(.050, .066), 2))
    for i in range(34): a = i*2.4; t = i/33; L.append(bola(A(math.cos(a)*(.108-.035*t), .575+.13*t+math.sin(a)*(.105-.03*t)*.8, .32+.08*t+math.sin(a)*.03), rng.uniform(.040, .050), 2))
    for s in (-1, 1):                                                                    # wool over the tops of the legs
        for c, r in ((A(s*.108, .455, .245), .066), (A(s*.120, .425, .275), .046), (A(s*.120, .425, .215), .046), (A(s*.112, .480, -.265), .080), (A(s*.124, .430, -.235), .050), (A(s*.124, .435, -.305), .050), (A(s*.128, .405, .245), .034), (A(s*.130, .408, -.272), .038)): L.append(bola(c, r, 2))
    v, f = remesh(L, .011, 2); W = dekat(['panggul', 'punggung', 'dada', 'leher'], 4.); bagian('bulu', 'bulu', v, f, W); B = permukaan(v, f); S = []
    for i in range(130):                                                                 # small curls drawn on the wool
        a = rng.uniform(0, 2*pi); z = rng.uniform(-.36, .34); d = A(math.cos(a), math.sin(a)*.9+.15, rng.normal()*.15); h = B.ray_cast(Vector(A(0, .54, z)+unit(d)*.6), Vector(-unit(d)))
        if h[0] is None or h[0][1] < .40: continue
        p, n = np.array(h[0]), np.array(h[1]); u = unit(np.cross(n, rng.normal(size=3))); w = np.cross(n, u); r = rng.uniform(.014, .024); a0 = rng.uniform(0, 6); path = []
        for t in np.linspace(0, rng.uniform(2.6, 4.4), 10): q = p+u*math.cos(a0+t)*r*(1-t*.09)+w*math.sin(a0+t)*r*(1-t*.09); k = B.find_nearest(Vector(q+n*.01)); path.append(np.array(k[0])+np.array(k[1])*.0022)
        S.append(path)
    goresan(S, W, .0021, 'garis_bulu')
    T = [bola(A(0, .50, -.425), A(.085, .10, .055))]+[bola(A(math.cos(i*2.4)*.062*(1-.4*(i/19)), .53-.20*i/19, -.445+math.sin(i*2.4)*.022), .036-.010*i/19, 2) for i in range(20)]; v, f = remesh(T, .009, 2); bagian('ekor', 'bulu', v, f, dekat(['ekor1', 'ekor2'], 4))
    # head
    v, f = remesh([bola(A(0, .792, .505), A(.060, .066, .072)), pipa([(0, .790, .52), (0, .762, .595), (0, .722, .660)], [.057, .047, .034]), bola(A(0, .716, .664), A(.036, .030, .030)), bola(A(0, .735, .585), A(.036, .040, .055)), pipa([(0, .70, .40), (0, .765, .46), (0, .785, .50)], [.075, .066, .055])], .0075, 5); bagian('kepala', 'muka_domba', v, f, dekat(['leher', 'kepala'], 6)); B = permukaan(v, f)
    pd = lambda x, y, z: (lambda q: np.array(q[0])+np.array(q[1])*.0022)(B.find_nearest(Vector((x, y, z))))
    goresan([[pd(s*x, y, z) for x, y, z in ((.002, .706, .705), (.018, .701, .692), (.032, .708, .665), (.037, .716, .640))] for s in (-1, 1)]+[[pd(s*x, y, z) for x, y, z in ((.009, .734, .70), (.017, .741, .694), (.021, .735, .688))] for s in (-1, 1)]+[[pd(0, y, z) for y, z in ((.722, .70), (.712, .703), (.705, .70))]], satu('kepala'), .0020, 'garis_muka')
    v, f = remesh([bola(A(math.cos(i*2.4)*.036*math.sqrt(i/16), .838+.008*math.cos(i), .474+math.sin(i*2.4)*.040*math.sqrt(i/16)), .0225, 2) for i in range(17)], .007, 2); bagian('jambul', 'bulu', v, f, satu('kepala')); mata(.0515, .800, .553, .0125)
    for s, n in ((-1, 'R'), (1, 'L')):
        v, f = bola(A(0, 0, 0), A(.058, .012, .027), 3); v[:, 0] += .050; v[:, 1] += -.22*np.maximum(v[:, 0], 0)-.8*np.maximum(v[:, 0]-.03, 0)**1.6; v = (v*A(s, 1, 1)); bagian('telinga_'+n, 'muka_domba', v+A(s*.048, .812, .472), f, satu('telinga_'+n))
        for k, q in (('depan', D), ('belakang', K)):
            q = [A(s*x, y, z) for x, y, z in q]; r = (.043, .027, .0225) if k == 'depan' else (.050, .029, .0235); v, f = remesh([pipa([q[0], (q[0]+q[1])/2+A(0, 0, .004), q[1], (q[1]+q[2])/2, q[2], q[2]-A(0, .022, -.006)], [r[0], r[0]*.80, r[1], r[1]*.80, r[2], r[2]*1.06]), bola(q[1], r[1]*1.12)], .0062, 3); w = kaki_bobot(k+'_%s_'+n, q[1][1], q[2][1], .026); bagian('kaki_%s_%s' % (k, n), 'muka_domba', v, f, w)
            c = q[2]-A(0, q[2][1], -.010); P = [c+A(x*.030, y, z) for x in (-1, 1) for y, z in ((0, -.026), (0, .040), (.045, -.020), (.047, .020))]; v, f = hull(np.array(P), .006); bagian('kuku_%s_%s' % (k, n), 'kuku', v, f, satu('%s_kaki_%s' % (k, n)))

def anjing():
    D, K = [(.068, .42, .215), (.074, .205, .205), (.074, .040, .218)], [(.066, .45, -.245), (.076, .165, -.325), (.076, .040, -.290)]
    rangka(.55, (0, .505, -.30), (0, .50, -.08), (0, .50, .16), (0, .545, .285), (0, .715, .415), (0, .700, .610), [(0, .535, -.315), (0, .600, -.425), (0, .770, -.440)], D, K); telinga((.046, .772, .435), (.082, .690, .425)); TULANG['rahang'] = ((0, .706, .475), (0, .690, .59), 'kepala'); TULANG['lidah'] = ((0, .694, .56), (0, .668, .628), 'rahang')
    L = [pipa([(0, .47, .27), (0, .475, .14), (0, .478, .0), (0, .500, -.13), (0, .497, -.25), (0, .490, -.30)], [.075, .112, .100, .072, .083, .060], 30, 20), bola(A(0, .425, .185), A(.082, .115, .115)), pipa([(0, .49, .24), (0, .585, .325), (0, .705, .405)], [.095, .070, .052]), bola(A(0, .738, .438), A(.054, .054, .064)), pipa([(0, .733, .47), (0, .722, .54), (0, .712, .605)], [.043, .031, .023]), bola(A(0, .713, .606), A(.022, .018, .016)),
         pipa([(0, .52, -.29), (0, .560, -.375), (0, .640, -.440), (0, .725, -.452), (0, .785, -.415)], [.030, .024, .021, .017, .010])]
    for s in (-1, 1):
        a, b, c = (A(s*x, y, z) for x, y, z in D); L += [bola(A(s*.062, .425, .205), A(.036, .085, .058)), pipa([a, A(s*.072, .315, .180), b, (b+c)/2, c], [.040, .033, .0215, .0180, .0175]), bola(b, .0225), bola(c+A(0, -.018, .022), A(.0235, .021, .036))]
        a, b, c = (A(s*x, y, z) for x, y, z in K); L += [bola(A(s*.058, .425, -.232), A(.042, .098, .076)), pipa([a, A(s*.076, .315, -.190), A(s*.077, .245, -.250), b, (b+c)/2, c], [.055, .042, .029, .0205, .0175, .0175]), bola(b+A(0, .004, -.004), .0215), bola(c+A(0, -.018, .020), A(.0235, .021, .036))]
    v, f = remesh(L, .0068, 4); kk = ['%s_%s_%s' % (a, b, c) for a in ('depan', 'belakang') for b in ('atas', 'bawah', 'kaki') for c in 'RL']; w0 = dekat(['panggul', 'punggung', 'dada', 'leher', 'kepala', 'ekor1', 'ekor2']+kk, 5., .40); bagian('badan', 'bulu_anjing', v, f, w0); B = permukaan(v, f); pd = lambda x, y, z: (lambda q: np.array(q[0])+np.array(q[1])*.0018)(B.find_nearest(Vector((x, y, z))))
    v, f = remesh([pipa([(0, .708, .48), (0, .700, .54), (0, .693, .588)], [.026, .021, .013])], .005, 3); bagian('rahang', 'bulu_anjing', v, f, satu('rahang')); v, f = bola(A(0, .727, .618), A(.0145, .0115, .012), 3); bagian('hidung', 'mata', v, f, satu('kepala'), tebal=.6)
    v, f = bola(A(0, 0, 0), A(.0125, .0035, .044), 3); v = v@rot('x', 24).T; bagian('lidah', 'lidah', v+A(0, .688, .600), f, satu('lidah'), tebal=.7)
    goresan([[pd(s*x, y, z) for x, y, z in ((.004, .706, .622), (.016, .703, .606), (.026, .704, .565), (.034, .710, .525), (.040, .722, .500))] for s in (-1, 1)]+[[pd(s*.050, y, z) for y, z in ((.773, .472), (.781, .484), (.777, .497))] for s in (-1, 1)], satu('kepala'), .0019, 'garis_muka'); goresan([[pd(s*x, y, z) for x, y, z in p] for s in (-1, 1) for p in (((.10, .47, -.20), (.10, .40, -.17), (.09, .335, -.18)), ((.09, .49, .15), (.095, .41, .15), (.085, .345, .165)))], w0, .0021, 'garis_badan'); mata(.0465, .752, .483, .0115)
    for s, n in ((-1, 'R'), (1, 'L')):
        v, f = bola(A(0, 0, 0), A(.0085, .052, .030), 3); v[:, 2] *= 1-.45*step(.0, -.052, v[:, 1]); v = v@rot('z', 17).T; bagian('telinga_'+n, 'telinga_anjing', (v+A(.062, -.036, 0))*A(s, 1, 1)+A(0, .772, .430), f, satu('telinga_'+n))

def benda():
    """things to hold: 0, 0, 0 = where the hand closes. pegang: y = along the thumb, x = along the fingers.  jepit / alas: y = out of the palm"""
    def b(nama, bahan, v, f, **k): bagian(nama+'__'+bahan, bahan, v, f, **k)
    p = spline(np.array([(.012, -1.08, 0, .0135), (-.006, -.70, .006, .0150), (.004, -.30, -.004, .0140), (0, 0, 0, .0135), (.004, .30, .003, .0135), (.000, .46, 0, .0130), (.030, .545, 0, .0125), (.085, .560, 0, .0115), (.118, .510, 0, .0105), (.108, .462, 0, .0090)]), 70); v, f = tube(p[:, :3], p[:, 3], 12); b('tongkat', 'kayu_b', v, f)
    goresan([[p[i, :3]+A(math.cos(a), 0, math.sin(a))*(p[i, 3]*1.02) for i in range(q, q+7)] for q, a in ((6, .4), (15, 2.0), (22, 3.6), (30, 5.2), (40, .9), (47, 2.6))], None, .0014, 'tongkat__garis')
    # the jar hangs from its handle: x points down
    kd = np.array([(.001, -.135), (.045, -.135), (.052, -.128), (.078, -.075), (.086, -.030), (.076, .015), (.046, .052), (.034, .070), (.034, .092), (.046, .108), (.046, .114), (.036, .114), (.027, .092), (.001, .080)]); v, f = lathe(kd, A(0, 0, 0), 30); bawah = lambda v: np.stack([.127-v[..., 1], v[..., 0], v[..., 2]], -1); v = bawah(v); f = outward(v-v.mean(0), f); h = pipa([(.088, -.060, 0), (.036, -.056, 0), (.004, -.036, 0), (0, 0, 0), (.004, .036, 0), (.036, .056, 0), (.088, .060, 0)], [.0085, .0085, .0080, .0078, .0080, .0085, .0085], 26, 10); b('kendi', 'gerabah_b', *gabung([(v, f), (h[0], outward(h[0]-h[0].mean(0), h[1]))]), arah=False); a = np.linspace(0, 2*pi, 40); goresan([bawah(np.stack([np.cos(a)*r, a*0+y, np.sin(a)*r], 1)) for r, y in ((.0855, -.045), (.0868, -.030))], None, .0016, 'kendi__garis')
    v, f = lathe([(.001, 0), (.030, 0), (.034, .006), (.062, .026), (.074, .050), (.075, .056), (.069, .056), (.056, .028), (.001, .012)], A(0, 0, 0), 32); b('mangkuk', 'gerabah_b', v, f, arah=False); v, f = lathe([(.001, .042), (.0655, .042)], A(0, 0, 0), 32); b('mangkuk', 'air_b', v, f, tebal=0, arah=False)
    v, f = ball(A(0, 0, 0), A(.088, .0145, .082), 4, .022); v[:, 1] += .004*np.sin(v[:, 0]*60)*np.cos(v[:, 2]*52); b('roti', 'roti', v, f); goresan([[A(x+.012*t, .0145+.003*math.sin(x*60)*math.cos(z*52)-.9*(x*x+z*z), z+.010*math.sin(t*3)) for t in np.linspace(-1, 1, 6)] for x, z in ((-.035, .02), (.02, -.03), (.03, .03), (-.01, -.005), (-.04, -.03))], None, .0017, 'roti__garis')

{'domba': domba, 'anjing': anjing, 'benda': benda}[NAMA]()
if NAMA == 'anjing':                                                                    # shorter neck: the whole head comes down and back
    turun = lambda v: v+A(0, -.055, -.022)*(step(.55, .69, v[..., 1:2])*step(.26, .34, v[..., 2:3])); BAG[:] = [(a, b, turun(v), f, w, d) for a, b, v, f, w, d in BAG]; TULANG.update({k: (tuple(turun(A(*h))), tuple(turun(A(*t))), p) for k, (h, t, p) in TULANG.items()})
bpy.ops.wm.read_factory_settings(use_empty=True); B3 = lambda v: np.stack([np.asarray(v, float)[..., 0], -np.asarray(v, float)[..., 2], np.asarray(v, float)[..., 1]], -1); rig = None; M = {}; tot = 0
if TULANG:
    arm = bpy.data.armatures.new('rangka'); rig = bpy.data.objects.new('rangka', arm); bpy.context.scene.collection.objects.link(rig); bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode='EDIT')
    for k, (h, t, p) in TULANG.items():
        e = arm.edit_bones.new(k); e.head = B3(h); e.tail = B3(t)
        if p: e.parent = arm.edit_bones[p]
    bpy.ops.object.mode_set(mode='OBJECT')
for nama, bahan, v, f, bobot, data in BAG:
    me = bpy.data.meshes.new(nama); me.from_pydata(B3(v).tolist(), [], f); M.setdefault(bahan, bpy.data.materials.new(bahan)); me.materials.append(M[bahan]); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); at = me.attributes.new('_data', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', data.astype('f').ravel()); me.update(); ob = bpy.data.objects.new(nama, me); bpy.context.scene.collection.objects.link(ob); tot += sum(len(q)-2 for q in f)
    if rig:
        ob.parent = rig; ob.modifiers.new('rangka', 'ARMATURE').object = rig
        for n, w in bobot(v).items():
            g = ob.vertex_groups.new(name=n)
            for i in np.nonzero(w > 1e-3)[0]: g.add([int(i)], float(w[i]), 'REPLACE')
bpy.ops.export_scene.gltf(filepath=os.path.join(HERE, 'www', NAMA+'.glb'), export_format='GLB', export_attributes=True, export_apply=False, export_animations=False, export_texcoords=False, export_yup=True); print('SAVED %s: %d parts, %d triangles, %.1f s' % (NAMA, len(BAG), tot, time.time()-T0))
