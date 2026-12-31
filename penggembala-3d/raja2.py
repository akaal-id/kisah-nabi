"""The king of the kingdom story, from his sheets: head and body come from raja/badan.pkl (python raja/badan.py), hands and boots from the shared tools. Same bones as everybody, so every movement works; arms and feet stand further out, arms and hands are larger.
   python raja/badan.py && blender -b --factory-startup --python-exit-code 1 --python raja2.py   ->  raja2.blend, www/raja2.glb"""
NAMA = 'raja2'; KEP = (1., 1., 0, 101)
import os, pickle; SINI_ = os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(SINI_, 'alat_orang.py'), encoding='utf8').read()); exec(open(os.path.join(SINI_, 'alat_raja.py'), encoding='utf8').read())
tangan_kaki('kulit_raja_s', 'tinta_raja_s'); bot('sepatu_raja_s', 'sol_s', 1.2, kerut=False); PARTS[:] = [q for q in PARTS if q[0].split('_')[0] in ('tangan', 'sepatu', 'sol')]
exec(bagian('bones', 'into Blender')); lama_ = weights
SH, KA = 1.19, 1.35; S0 = np.array([84., 14, 232]); S1 = np.array([165., 14, 238]); W0 = np.array([149., -11.5, 497]); W1 = S1+(W0-S0)*SH; KK = 52.
def lengan_(p, s): z = np.array([s, 1, 1.]); return (S1+(np.asarray(p, float)*z-S0)*SH)*z
def telapak_(p, s): z = np.array([s, 1, 1.]); return (W1+(np.asarray(p, float)*z-W0)*KA)*z
def kaki_(p, s): p = np.array(p, float); c = np.array([s*66, 8, 975]); return c+(p-c)*[1.25, 1.2, 1.12]+[s*KK, 0, 0]
J['leher'] = ((2, 2, 222), (2, 2, 196), 'dada'); J['kepala_tulang'] = ((2, 2, 196), (2, 2, 60), 'leher')
for s, n in ((-1, 'R'), (1, 'L')):
    J['bahu_'+n] = ((s*30, 8, 220), tuple(lengan_((s*80, 14, 226), s)), 'dada')
    for b in ('lengan_atas_', 'lengan_bawah_', 'kain_lengan_'): h, t, p = J[b+n]; J[b+n] = (tuple(lengan_(h, s)), tuple(lengan_(t, s)), p)
    for b in list(J):
        if b.endswith('_'+n) and b.split('_')[0].rstrip('123') in ('telapak', 'telunjuk', 'tengah', 'manis', 'kelingking', 'jempol') and not b.startswith('telapak_kaki'): h, t, p = J[b]; J[b] = (tuple(telapak_(h, s)), tuple(telapak_(t, s)), p)
    for b, a0, a1 in (('paha_', .5, 1), ('betis_', 1, 1), ('telapak_kaki_', 1, 1)): h, t, p = J[b+n]; J[b+n] = ((h[0]+s*KK*a0, h[1], h[2]), (t[0]+s*KK*a1, t[1], t[2]), p)
BB = {}                                                              # weights of hands and boots are worked out before they are moved
for q in PARTS:
    nm, v = q[0], q[2]; s = 1 if nm.endswith('L') else -1; k = nm.split('_')[0]
    if k == 'tangan': BB[nm] = lama_(nm, v, q[5]); q[2] = telapak_(v, s)
    else: a = step(905, 928, v[:, 2]) if k == 'sepatu' else np.ones(len(v)); BB[nm] = {'betis_'+nm[-1]: 1-a, 'telapak_kaki_'+nm[-1]: a}; q[2] = kaki_(v, s)
for q in PARTS:
    if q[0].startswith('sol'): BB[q[0]+'_raja'] = BB[q[0]]; q[0] += '_raja'
POS2 = {}; TUL = {}
for b in pickle.load(__import__('gzip').open(os.path.join(SINI_, 'raja', 'badan.pkl'), 'rb')):
    v = b['V']; dt = np.stack([np.full(len(v), 99.), np.zeros(len(v)), b['Z']], 1); PARTS.append([b['nama'], b['warna']+'_raja_s', v, [tuple(int(i) for i in q) for q in b['F']], dt, None]); TUL[b['nama']] = b['tulang']
    if b['V2'] is not None: POS2[b['nama']] = b['V2']
def kain_(v):                                                        # robe and cloak: the legs push the cloth only a little, the king is wide
    x, d, y = v.T; up = step(345, 285, y); lo = step(395, 440, y); leg = step(470, 780, y)*.70; L_ = step(-95, 95, x); sh = step(640, 860, y); w = {'dada': up, 'perut': (1-up)*(1-lo), 'pinggul': lo*(1-leg)}
    for k, q in (('R', 1-L_), ('L', L_)): w['paha_'+k] = lo*leg*q*(1-sh); w['betis_'+k] = lo*leg*q*sh
    return w
def weights(name, v, cnt):
    if name in BB: return BB[name]
    x, d, y = v.T; t = TUL[name]; one = np.ones(len(v))
    if t == 'kepala': a = .55*step(205, 300, y)*step(20, -20, d); return {'kepala_tulang': 1-a, 'dada': a}
    if t == 'leher': a = step(255, 205, y); return {'leher': a, 'dada': 1-a}
    if t == 'kerah': return {'dada': one}
    if t == 'kain': return kain_(v)
    s = t[-1]; a = step(375, 470, y); b_ = step(222, 262, y+.10*np.abs(x)-16); return {'dada': 1-b_, 'lengan_atas_'+s: b_*(1-a), 'kain_lengan_'+s: b_*a}
WARNA_ = dict(kulit=(244, 165, 118), hidung=(228, 128, 88), rambut=(99, 68, 60), uban=(186, 147, 131), emas=(225, 169, 86), emas_gelap=(198, 143, 72), tinta=(66, 36, 30), putih=(246, 222, 186), mulut=(92, 38, 34), jingga=(223, 113, 54), mantel=(101, 63, 57), mantel_gelap=(78, 47, 48), gading=(242, 214, 170), sepatu=(80, 52, 46))
warna = {k+'_raja_s': c for k, c in WARNA_.items()}; warna['sol_s'] = (60, 40, 38)
exec(bagian('into Blender', '', ("'penggembala.blend'", "'%s.blend'" % NAMA), ("'penggembala.glb'", "'%s.glb'" % NAMA), ("COL = {", "COL = {%s, " % repr(warna)[1:-1]),
    ("    me.update(); bad", "    if name in POS2: q_ = POS2[name]; at = me.attributes.new('_pos2', 'FLOAT_VECTOR', 'POINT'); at.data.foreach_set('vector', np.stack([q_[:, 0]*S, (975-q_[:, 2])*S, -q_[:, 1]*S], 1).astype('f').ravel())\n    me.update(); bad")))
