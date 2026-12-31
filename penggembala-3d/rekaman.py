"""Put a recorded human movement (CMU motion capture, ASF + AMC) on the shepherd's 29 bones.
   python rekaman.py <clip, e.g. 14_01> <name> [start second] [length]     ->  www/gerak/<name>.json      without start: finds the liveliest stretch
The recordings are read from rekaman-cmu/. Credit in a video: "Motion data from mocap.cs.cmu.edu".

How: every recorded bone has a turn in the room. Our bone gets the same turn, after first swinging it from our rest pose (arms down) to the
rest pose of the recording (arms out), so palms and elbows point the same way. Then the body is lowered until the lowest foot stands on the ground."""
import sys, os, json, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, 'rekaman-cmu'); S = .0019
def rx(a, d): c, s = np.cos(np.radians(d)), np.sin(np.radians(d)); o, z = np.ones_like(c), np.zeros_like(c); return np.stack([np.stack(r, -1) for r in {'x': ((o, z, z), (z, c, -s), (z, s, c)), 'y': ((c, z, s), (z, o, z), (-s, z, c)), 'z': ((c, -s, z), (s, c, z), (z, z, o))}[a]], -2)
def read_asf(f):
    B, H, sec, c = {}, {}, None, None
    for l in open(f, errors='ignore'):
        t = l.split()
        if not t or t[0][0] == '#': continue
        if t[0][0] == ':': sec = t[0]; continue
        if sec == ':bonedata':
            if t[0] == 'begin': c = {'dof': [], 'dir': np.zeros(3), 'length': 0.}
            elif t[0] == 'name': c['name'] = t[1]
            elif t[0] == 'direction': c['dir'] = np.array(t[1:4], float)
            elif t[0] == 'length': c['length'] = float(t[1])
            elif t[0] == 'axis': a = np.array(t[1:4], float); c['C'] = rx('z', a[2])@rx('y', a[1])@rx('x', a[0])
            elif t[0] == 'dof': c['dof'] = t[1:]
            elif t[0] == 'end': B[c['name']] = c
        elif sec == ':hierarchy' and t[0] not in ('begin', 'end'):
            for k in t[1:]: H[k] = t[0]
    return B, H
def read_amc(f):
    F, c = [], None
    for l in open(f, errors='ignore'):
        t = l.split()
        if not t or t[0][0] in '#:': continue
        if len(t) == 1 and t[0].isdigit(): c = {}; F.append(c)
        else: c[t[0]] = np.array(t[1:], float)
    return F
BVH = dict(root='Hips', upperback='Spine', thorax='Spine1', lowerneck='Neck', head='Head', lclavicle='LeftShoulder', lhumerus='LeftArm', lradius='LeftForeArm', lhand='LeftHand', lfemur='LeftUpLeg', ltibia='LeftLeg', lfoot='LeftFoot', rclavicle='RightShoulder', rhumerus='RightArm', rradius='RightForeArm', rhand='RightHand', rfemur='RightUpLeg', rtibia='RightLeg', rfoot='RightFoot')
def read_bvh(f, skip=4):
    """BVH from github.com/una-dinosauria/cmu-mocap: 120 pictures a second, the first one is a T-pose. Turns are counted from that T-pose."""
    L, J, st = open(f, errors='ignore').read().split('\n'), [], []; i = 0
    while 'MOTION' not in L[i]:
        t = L[i].split(); i += 1
        if not t: continue
        if t[0] in ('ROOT', 'JOINT', 'End'): J.append({'n': t[1] if t[0] != 'End' else 'ujung%d' % len(J), 'p': st[-1] if st else -1, 'c': []}); cur = len(J)-1
        elif t[0] == '{': st.append(cur)
        elif t[0] == '}': st.pop()
        elif t[0] == 'OFFSET': J[cur]['o'] = np.array(t[1:4], float)
        elif t[0] == 'CHANNELS': J[cur]['c'] = t[2:]
    D = np.array([l.split() for l in L[i+3:] if l.strip()], float); D = np.vstack([D[:1], D[1::skip]]); n = len(D); k = 0; R, Q = {}, {}; name = [q['n'] for q in J]
    for j in J:
        M = np.tile(np.eye(3), (n, 1, 1)); T = np.tile(j['o'], (n, 1))
        for c in j['c']:
            if c.endswith('position'): T[:, 'XYZ'.index(c[0])] = D[:, k]+(0 if j['p'] < 0 else 0)
            else: M = M@rx(c[0].lower(), D[:, k])
            k += 1
        P_ = name[j['p']] if j['p'] >= 0 else None; R[j['n']] = M if P_ is None else R[P_]@M; Q[j['n']] = T if P_ is None else Q[P_]+np.einsum('fij,j->fi', R[P_], j['o'])
    kid = {}; [kid.setdefault(name[j['p']], j['n']) for j in J if j['p'] >= 0]; kid.update(LeftHand='LeftHandIndex1' if 'LeftHandIndex1' in name else kid.get('LeftHand'), RightHand='RightHandIndex1' if 'RightHandIndex1' in name else kid.get('RightHand'))
    W = {a: np.einsum('fij,kj->fik', R[b], R[b][0])[1:] for a, b in BVH.items()}; dirs = {a: Q[kid[b]][0]-Q[b][0] for a, b in BVH.items() if b in kid}
    leg = np.linalg.norm(Q['LeftLeg'][0]-Q['LeftUpLeg'][0])+np.linalg.norm(Q['LeftFoot'][0]-Q['LeftLeg'][0]); return W, dirs, Q['Hips'][1:], leg
def swing(a, b):
    """shortest turn from direction a to b"""
    a, b = a/np.linalg.norm(a), b/np.linalg.norm(b); v = np.cross(a, b); c = a@b; K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3)+K+K@K/(1+c)
def quat(M):
    q = np.stack([M[:, 2, 1]-M[:, 1, 2], M[:, 0, 2]-M[:, 2, 0], M[:, 1, 0]-M[:, 0, 1], 1+np.trace(M, axis1=1, axis2=2)], 1); bad = q[:, 3] < 1e-3
    for i in np.nonzero(bad)[0]: m = M[i]; j = int(np.argmax(np.diag(m))); k, l = (j+1) % 3, (j+2) % 3; r = math.sqrt(max(1e-9, 1+m[j, j]-m[k, k]-m[l, l])); q[i, j] = r*r; q[i, k] = m[k, j]+m[j, k]; q[i, l] = m[l, j]+m[j, l]; q[i, 3] = m[l, k]-m[k, l]
    q /= np.linalg.norm(q, axis=1)[:, None]
    for i in range(1, len(q)):
        if q[i]@q[i-1] < 0: q[i] *= -1
    return q
# our joints in the room (metres; x = his left, y up, z front), from the bone table in build.py
def P(x, d, y): return np.array([x*S, (975-y)*S, -d*S])
def side(s): return {'bahu': P(s*20, 8, 215), 'lengan_atas': P(s*84, 14, 232), 'lengan_bawah': P(s*120, 9, 390), 'telapak': P(s*149, -11.5, 497), 'jari': P(s*157, -18.5, 545), 'paha': P(s*42, 2, 480), 'betis': P(s*56, 2, 700), 'telapak_kaki': P(s*66, 8, 925)}
JO = {'pinggul': P(0, 2, 470), 'perut': P(0, 2, 405), 'dada': P(0, 4, 320), 'leher': P(2, 2, 192), 'kepala_tulang': P(2, -4, 150)}
PAR = {'pinggul': None, 'perut': 'pinggul', 'dada': 'perut', 'leher': 'dada', 'kepala_tulang': 'leher'}; SRC = {'pinggul': 'root', 'perut': 'upperback', 'dada': 'thorax', 'leher': 'lowerneck', 'kepala_tulang': 'head'}; NEXT = {}
for s, n, r in ((-1, 'R', 'r'), (1, 'L', 'l')):
    for k, v in side(s).items(): JO[k+'_'+n] = v
    for k, p, m, nx in (('bahu', 'dada', 'clavicle', None), ('lengan_atas', 'bahu_'+n, 'humerus', 'lengan_bawah'), ('lengan_bawah', 'lengan_atas_'+n, 'radius', 'telapak'), ('telapak', 'lengan_bawah_'+n, 'hand', 'jari'), ('paha', 'pinggul', 'femur', 'betis'), ('betis', 'paha_'+n, 'tibia', 'telapak_kaki'), ('telapak_kaki', 'betis_'+n, 'foot', None)):
        PAR[k+'_'+n] = p; SRC[k+'_'+n] = r+m; NEXT[k+'_'+n] = nx and nx+'_'+n
SOLE = {n: [P(s*x, d, 976) for x, d in ((60, 30), (103, -84), (76, -88))] for s, n in ((-1, 'R'), (1, 'L'))}
def read_cmu(clip):
    f = os.path.join(HERE, 'rekaman-cmu', clip+'.bvh')
    if os.path.exists(f): return read_bvh(f)
    B, H = read_asf(os.path.join(LIB, clip.split('_')[0]+'.asf')); F = read_amc(os.path.join(LIB, clip+'.amc'))[::4]; n = len(F); R = {}; A = {q: np.array([f[q] for f in F]) for q in F[0]}; root = A['root']; R['root'] = rx('z', root[:, 5])@rx('y', root[:, 4])@rx('x', root[:, 3])
    def world(b):
        if b in R: return R[b]
        M = np.tile(np.eye(3), (n, 1, 1)); d = B[b]['dof']
        for a in ('rx', 'ry', 'rz'):
            if a in d: M = rx(a[1], A[b][:, d.index(a)])@M
        C = B[b]['C']; R[b] = world(H[b])@(C@M@C.T); return R[b]
    return {k: world(k) for k in BVH}, {k: B[k]['dir'] for k in BVH if k != 'root'}, root[:, :3], B['lfemur']['length']+B['ltibia']['length']
def rata(M): U_, _, Vt = np.linalg.svd(M.mean(0)); return U_@np.diag([1, 1, np.linalg.det(U_@Vt)])@Vt
def tegak(G, tunduk=dict(perut=2., dada=3., leher=2., kepala_tulang=1.)):
    """Walks only: the markers on this walker's head sat crooked, so the head came out leaning 11 degrees and looking 12 degrees aside, with the neck leaning the other way.
    Takes the average lean of trunk, neck and head out (in the room) and keeps the living part of the movement."""
    for k, a in tunduk.items(): G[k] = np.einsum('fij,jk->fik', G[k], rata(G[k]).T@rx('x', np.array([a]))[0])
def main(clip, name, t0=None, dur=9., loops=0):
    """loops > 0: finds one walking cycle inside the stretch and repeats it that many times"""
    W, dirs, pos, leg = read_cmu(clip); fps = 30; n = len(pos); own = np.linalg.norm(JO['paha_L']-JO['betis_L'])+np.linalg.norm(JO['betis_L']-JO['telapak_kaki_L']); pos = pos*own/leg; world = W.get
    if t0 is None:                                                                    # liveliest stretch that stays more or less in one place
        v = sum(np.linalg.norm(np.gradient(world(s+'radius')@dirs[s+'radius'], axis=0), axis=1) for s in 'lr'); L = int(dur*fps); best = max(range(0, n-L, 10), key=lambda i: v[i:i+L].mean()*10-1.6*np.ptp(pos[i:i+L, 0])-1.6*np.ptp(pos[i:i+L, 2])); t0 = best/fps
    a, b = int(t0*fps), min(n, int((t0+dur)*fps)); G = {}
    for k in PAR:
        src = SRC[k]; M = world(src)
        if NEXT.get(k): M = M@swing(JO[NEXT[k]]-JO[k], dirs[src])
        G[k] = M[a:b]
    f = G['pinggul'][:, :, 2].mean(0); yaw = math.degrees(math.atan2(f[0], f[2])); Y = rx('y', np.array([-yaw]))[0]; G = {k: Y@M for k, M in G.items()}; pos = (pos[a:b]-pos[a:b].mean(0))@Y.T      # on average he faces us
    if loops:
        ks = ['paha_R', 'paha_L', 'betis_R', 'betis_L', 'lengan_atas_R', 'lengan_atas_L', 'dada']; V_ = np.stack([G[k] for k in ks], 1).reshape(b-a, -1); V_ = np.hstack([V_, 4*np.gradient(V_, axis=0)]); m = b-a; e = 5
        c0, c1 = min(((i, j) for i in range(0, m-24) for j in range(i+22, min(m-e, i+60))), key=lambda q: np.linalg.norm(V_[q[0]]-V_[q[1]])); step_ = (pos[c1]-pos[c0])*[1, 0, 1]; L_ = c1-c0; idx = [(c0+i, l) for l in range(loops) for i in range(L_)]; pp = np.array([pos[i]+step_*l for i, l in idx]); GG = {k: np.array([M[i] for i, l in idx]) for k, M in G.items()}
        for l in range(1, loops):                                                     # soft change from one round to the next
            for x in range(e):
                q = l*L_+x; w_ = 1-(x+1)/(e+1.)
                for k in G: Mx = GG[k][q]*(1-w_)+G[k][min(c1+x, m-1)]*w_; U_, _, Vt = np.linalg.svd(Mx); GG[k][q] = U_@Vt
                pp[q] = pp[q]*(1-w_)+(pos[min(c1+x, m-1)]+step_*(l-1))*w_
        G = GG; pos = pp-pp.mean(0); a, b = 0, len(pp); print('  one round = %.2f s, %.2f m' % (L_/fps, np.linalg.norm(step_)))
    if loops: tegak(G)
    J = {}; order = list(PAR)
    for k in order: J[k] = np.tile(JO[k], (b-a, 1)) if PAR[k] is None else J[PAR[k]]+np.einsum('fij,j->fi', G[PAR[k]], JO[k]-JO[PAR[k]])
    low = np.min([J['telapak_kaki_'+s][:, 1]+np.einsum('fij,j->fi', G['telapak_kaki_'+s], q-JO['telapak_kaki_'+s])[:, 1] for s in 'RL' for q in SOLE[s]]+[J['pinggul'][:, 1]+np.einsum('fij,j->fi', G['pinggul'], P(x, 44, 505)-JO['pinggul'])[:, 1]-.03 for x in (-30, 30)], axis=0); w = np.hanning(7); w /= w.sum(); low = np.convolve(np.pad(low, 3, mode='edge'), w, 'valid')
    off = np.stack([pos[:, 0], -low, pos[:, 2]], 1); out = {}
    for k in order: M = G[k] if PAR[k] is None else np.swapaxes(G[PAR[k]], 1, 2)@G[k]; out[k] = np.round(quat(M), 4).ravel().tolist()
    json.dump({'fps': fps, 'n': b-a, 'sumber': 'CMU '+clip, 'geser': np.round(off, 4).ravel().tolist(), 'tulang': out}, open(os.path.join(HERE, 'www', 'gerak', name+'.json'), 'w'), separators=(',', ':'))
    print('%s: %s, second %.1f to %.1f, turned %.0f degrees, moves %.2f x %.2f m, height %.2f to %.2f' % (name, clip, t0, b/fps, yaw, np.ptp(off[:, 0]), np.ptp(off[:, 2]), off[:, 1].min(), off[:, 1].max()))
if __name__ == '__main__': a_ = [float(x) for x in sys.argv[3:]]; main(sys.argv[1], sys.argv[2], *(a_[:2]+[int(x) for x in a_[2:]]))
