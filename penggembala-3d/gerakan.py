"""Movements made by hand for our people.   python gerakan.py [name ...]   ->  www/gerak/<name>.json (same file as rekaman.py makes)
Metres; x = his left, y up, z front; he starts at 0, 0, 0. Every movement is a function below that fills a Tubuh:
  badan   curves over time for hips (place, lean, turn, side), belly, chest, neck and head (degrees; lean + = forward, turn + = to his left)
  kaki    where the ball of each foot stands, and how far the heel is up. A standing foot does not slide.
  tangan  a list of holds: from second a to b the wrist is at a place fixed to the ground, to a knee, to the mouth or hanging from the chest. Between two holds it travels in a bow.
Knees and elbows follow from that (two-bone reach). Chest, head and hands come a little later than the hips, that is what makes it look like a body with weight."""
import sys, os, json, math, numpy as np
from rekaman import quat, P, JO, PAR, rx
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 30
def unit(v): v = np.asarray(v, float); return v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def halus(x): x = np.clip(x, 0, 1); return x**3*(x*(6*x-15)+10)
def kurva(t, *keys):
    """smooth curve through (second, value ...): comes to rest at every high and low point, does not overshoot"""
    k = np.array(keys, float); X, Y = k[:, 0], k[:, 1:]; h = np.diff(X); out = []
    for y in Y.T:
        d = np.diff(y)/h; m = np.zeros(len(X))
        for i in range(1, len(X)-1):
            if d[i-1]*d[i] > 0: w1, w2 = 2*h[i]+h[i-1], h[i]+2*h[i-1]; m[i] = (w1+w2)/(w1/d[i-1]+w2/d[i])
        u = np.clip(t, X[0], X[-1]); i = np.clip(np.searchsorted(X, u, side='right')-1, 0, len(h)-1); s = (u-X[i])/h[i]; out.append((1+2*s)*(1-s)**2*y[i]+s*(1-s)**2*h[i]*m[i]+s*s*(3-2*s)*y[i+1]+s*s*(s-1)*h[i]*m[i+1])
    return np.stack(out, -1) if len(out) > 1 else out[0]
def bingkai(d, n): d = unit(d); n = unit(n-d*np.sum(n*d, -1, keepdims=True)); return np.stack([d, n, np.cross(d, n)], -1)      # directions as the columns of a turn
def slerp(A, B, w):
    qa, qb = quat(A), quat(B); d = np.sum(qa*qb, 1); qb = np.where(d[:, None] < 0, -qb, qb); d = np.clip(np.abs(d), 0, 1); th = np.arccos(d); s = np.sin(th); m = s < 1e-4; s = np.where(m, 1, s); q = np.where(m, 1-w, np.sin((1-w)*th)/s)[:, None]*qa+np.where(m, w, np.sin(w*th)/s)[:, None]*qb; q = q/np.linalg.norm(q, axis=1)[:, None]; x, y, z, v = q.T
    return np.stack([np.stack(r, -1) for r in ((1-2*(y*y+z*z), 2*(x*y-z*v), 2*(x*z+y*v)), (2*(x*y+z*v), 1-2*(x*x+z*z), 2*(y*z-x*v)), (2*(x*z-y*v), 2*(y*z+x*v), 1-2*(x*x+y*y)))], -2)
putar = lambda M, v: np.einsum('fij,j->fi', M, v) if np.ndim(v) == 1 else np.einsum('fij,fj->fi', M, v)
def lentur(a, b, l1, l2, pole):
    """middle joint between a and b for two bones; pole = where the joint points to. Never fully stretched."""
    v = b-a; L = np.linalg.norm(v, axis=1); far = np.clip(L, abs(l1-l2)+.01, (l1+l2)*.996); d = v/L[:, None]; p = unit(pole-d*np.sum(pole*d, 1, keepdims=True)); c = (l1*l1+far*far-l2*l2)/(2*l1*far); return a+d*(l1*c)[:, None]+p*(l1*np.sqrt(np.clip(1-c*c, 0, 1)))[:, None], a+d*far[:, None], L-far
BOLA = {'R': P(-87, -50, 973), 'L': P(87, -50, 973)}; SOL = {n: [P(s*x, d, 975.8) for x, d in ((56, 32), (103, -84), (78, -88), (62, 28))] for s, n in ((-1, 'R'), (1, 'L'))}; MULUT = P(3, -60, 137)
TELAPAK = {'R': np.array([1., 0, 0]), 'L': np.array([-1., 0, 0])}                       # where the palms look in the rest pose

class Tubuh:
    # berlutut = curve 0..1: how much the knees rest on the floor in front of the hips;  lebar_lutut = how far the knees point outward
    def __init__(s, lama): s.lama = lama; s.lebar_lutut = .30; s.berlutut = None; s.t = np.arange(int(lama*FPS)+1)/FPS; s.n = len(s.t); s.c = {}; s.k = {}; s.h = {}; s.jari = {}; s.merem = []
    def badan(s, nama, *keys): s.c[nama] = kurva(s.t, *keys)
    def kaki(s, sisi, bola, tumit, angkat=((0, 0),), yaw=((0, 0),)): s.k[sisi] = kurva(s.t, *bola), kurva(s.t, *tumit) if len(tumit) > 1 else np.zeros(s.n), kurva(s.t, *angkat) if len(angkat) > 1 else np.zeros(s.n), kurva(s.t, *yaw) if len(yaw) > 1 else np.zeros(s.n)
    def tangan(s, sisi, *tahan): s.h[sisi] = tahan
    def jadi(s, nama, **lain):
        t, n = s.t, s.n; g = lambda k, d=0.: s.c.get(k, np.full(n, d)); R = lambda a, b=0., c=0.: rx('y', np.broadcast_to(b, n)+0.)@rx('x', np.broadcast_to(a, n)+0.)@rx('z', np.broadcast_to(c, n)+0.)
        napas = np.sin(2*pi*t/3.6); G, J = {}, {}; geser = np.stack([g('x'), g('y'), g('z')], 1); geser[:, 0] += .004*np.sin(2*pi*t/5.1)
        G['pinggul'] = R(g('pinggul'), g('hadap'), g('miring')); J['pinggul'] = JO['pinggul']+geser
        G['perut'] = G['pinggul']@R(g('perut'), g('putar')*.4, -g('miring')*.5); G['dada'] = G['perut']@R(g('dada')-.8*napas, g('putar')*.6, -g('miring')*.4); G['leher'] = G['dada']@R(g('leher')+g('kepala')*.35, g('toleh')*.4); G['kepala_tulang'] = G['leher']@R(g('kepala')*.65, g('toleh')*.6, g('teleng'))
        for k in ('perut', 'dada', 'leher', 'kepala_tulang'): J[k] = J[PAR[k]]+putar(G[PAR[k]], JO[k]-JO[PAR[k]])
        sisa = {}
        for sd in 'RL':                                                                 # legs
            q, tumit, naik, yaw = s.k[sd]; a = 'paha_'+sd; b = 'betis_'+sd; c = 'telapak_kaki_'+sd; Gf = R(tumit, yaw); ank = q+putar(Gf, JO[c]-BOLA[sd]); low = np.min([ (ank+putar(Gf, p-JO[c]))[:, 1] for p in SOL[sd]], 0); ank[:, 1] += np.maximum(-low, 0)+naik
            J[a] = J['pinggul']+putar(G['pinggul'], JO[a]-JO['pinggul']); out = s.lebar_lutut if sd == 'L' else -s.lebar_lutut; pole = putar(slerp(G['pinggul'], Gf, np.full(n, .4)), np.array([out, 0, 1.])); pole[:, 1] = np.maximum(pole[:, 1], -.2)
            if s.berlutut is not None: pole = pole*(1-s.berlutut[:, None])+np.array([out*.4, -.5, 1.])*s.berlutut[:, None]
            kn, ank, kurang = lentur(J[a], ank, np.linalg.norm(JO[b]-JO[a]), np.linalg.norm(JO[c]-JO[b]), pole); sisa['kaki '+sd] = kurang.max(); sisa['kaki %s detik' % sd] = t[kurang.argmax()]; n0 = np.cross(JO[c]-JO[a], [out, 0, 1.]); nn = np.cross(ank-J[a], pole); J[b], J[c] = kn, ank
            G[a] = bingkai(kn-J[a], nn)@bingkai(JO[b]-JO[a], n0).T; G[b] = bingkai(ank-kn, nn)@bingkai(JO[c]-JO[b], n0).T; G[c] = Gf
        mulut = J['kepala_tulang']+putar(G['kepala_tulang'], MULUT-JO['kepala_tulang'])
        for sd in 'RL':                                                                 # arms
            m = -1 if sd == 'R' else 1; b, ua, la, h = ('%s_%s' % (k, sd) for k in ('bahu', 'lengan_atas', 'lengan_bawah', 'telapak')); a0, c0 = JO['jari_'+sd]-JO[h], TELAPAK[sd]; H0 = bingkai(a0, c0); l1, l2 = np.linalg.norm(JO[la]-JO[ua]), np.linalg.norm(JO[h]-JO[la])
            def tempat(q):
                """one hold -> place of the wrist, turn of the hand, elbow direction, all in the room"""
                _, _, di, o = q[:4]; o = np.array(o, float)
                if di != 'tanah': o[0] *= m
                if di == 'gantung':
                    ay = o[2]; p = J['dada']+putar(G['dada'], JO[h]-JO['dada']); ua_ = J['dada']+putar(G['dada'], JO[ua]-JO['dada']); grav = ua_+np.array([m*(.085+o[0]*m), -.500, .02+ay]); p = p*.3+grav*.7; p[:, 1] += o[1]; e = np.tile([m*.35, 0, -1.], (n, 1)); el, w, _ = lentur(ua_, p, l1, l2, e); d = w-el; return p, bingkai(d, np.tile([-m*1., 0, -.25], (n, 1)))@bingkai(JO[h]-JO[la], c0).T, e
                aa, cc, e = (np.array(v, float)*[m, 1, 1] for v in q[4:7])
                if di == 'tanah': return (np.tile(o, (n, 1)) if o.ndim == 1 else o), np.tile(bingkai(aa, cc)@H0.T, (n, 1, 1)), np.tile(e, (n, 1))
                if di == 'mulut': M = G['kepala_tulang']; return mulut+putar(M, o), M@(bingkai(aa, cc)@H0.T), np.tile(e, (n, 1))
                if di == 'dada': M = G['dada']; return J['dada']+putar(M, o), M@(bingkai(aa, cc)@H0.T), np.tile(e, (n, 1))
                k = di[-1]; fr = G['pinggul'][:, :, 2]; up = np.array([0, 1., 0]); sd_ = unit(np.cross(up, fr)); fw = np.cross(sd_, up); M = np.stack([sd_, np.tile(up, (n, 1)), fw], -1); return J['betis_'+k]+putar(M, o), M@(bingkai(aa, cc)@H0.T), putar(M, e)                     # on a knee
            T_ = [(q[0], q[1], *tempat(q), q[7] if len(q) > 7 else (0, .03, .02)) for q in s.h[sd]]; p, M, e = (x.copy() for x in T_[0][2:5])
            for A, B in zip(T_, T_[1:]):
                w = halus((t-A[1])/(B[0]-A[1])); on = t > A[1]; bow = np.sin(pi*w)[:, None]*np.array(B[5])*[m, 1, 1]; p = np.where(on[:, None], A[2]*(1-w[:, None])+B[2]*w[:, None]+bow, p); wr = halus((t-A[1]-.04)/(B[0]-A[1])); M = np.where(on[:, None, None], slerp(A[3], B[3], wr), M); e = np.where(on[:, None], A[4]*(1-w[:, None])+B[4]*w[:, None], e)
            Gb = G['dada']                                                              # the shoulder goes along a little with a far reach
            sh = J['dada']+putar(G['dada'], JO[ua]-JO['dada']); rel = np.einsum('fji,fj->fi', G['dada'], p-sh); jauh = halus((np.linalg.norm(rel, axis=1)/(l1+l2)-.75)/.3); Gb = G['dada']@R(0, -m*13*jauh*np.clip(rel[:, 2]/.3, -1, 1), m*(12*halus((rel[:, 1]+.25)/.5)-5*jauh*np.clip(-rel[:, 1]/.4, 0, 1)))
            G[b] = Gb; J[b] = J['dada']+putar(G['dada'], JO[b]-JO['dada']); J[ua] = J[b]+putar(Gb, JO[ua]-JO[b]); el, w_, kurang = lentur(J[ua], p, l1, l2, e); sisa['tangan '+sd] = kurang.max(); sisa['tangan %s detik' % sd] = t[kurang.argmax()]
            p0 = np.array([m*.35, 0, -1.]); n0 = np.cross(JO[h]-JO[ua], p0); nn = np.cross(w_-J[ua], e); G[ua] = bingkai(el-J[ua], nn)@bingkai(JO[la]-JO[ua], n0).T; F = bingkai(w_-el, nn)@bingkai(JO[h]-JO[la], n0).T; G[h] = M; J[la], J[h] = el, w_
            ax = unit(JO[h]-JO[la]); q = quat(np.swapaxes(F, 1, 2)@M); tw = 2*np.arctan2(q[:, :3]@ax, q[:, 3]); tw = np.unwrap((tw+pi) % (2*pi)-pi); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); th = tw*.6; G[la] = F@(np.eye(3)+np.sin(th)[:, None, None]*K+(1-np.cos(th))[:, None, None]*(K@K)); sisa['puntir '+sd] = np.degrees(np.abs(tw).max())
        laju = {k: np.degrees(2*np.arccos(np.clip(np.abs(np.sum(quat(G[k])[1:]*quat(G[k])[:-1], 1)), 0, 1)))*FPS for k in PAR}; print('  fastest turns (degrees a second):', ', '.join('%s %.0f at %.1f s' % (k, v.max(), t[v.argmax()]) for k, v in sorted(laju.items(), key=lambda q: -q[1].max())[:7]))
        tulang = {k: np.round(quat(G[k] if PAR[k] is None else np.swapaxes(G[PAR[k]], 1, 2)@G[k]), 4).ravel().tolist() for k in PAR}
        json.dump({'fps': FPS, 'n': n, 'sumber': 'gerakan.py '+nama, 'geser': np.round(geser, 4).ravel().tolist(), 'tulang': tulang, 'jari': s.jari, 'merem': s.merem, **lain}, open(os.path.join(HERE, 'www', 'gerak', nama+'.json'), 'w'), separators=(',', ':')); s.J, s.G = J, G
        print('%s: %.1f s' % (nama, s.lama), {k: round(float(v), 3) for k, v in sisa.items()}, '| knee R lowest %.3f' % J['betis_R'][:, 1].min())
pi = math.pi

def minum():
    """steps forward, goes down on his right knee, scoops water with both hands, drinks, wipes his mouth, breathes out, gets up again"""
    s = Tubuh(11.2); b = s.badan
    # hips first
    b('z', (0, 0), (.35, -.02), (1.15, .27), (1.95, .44), (2.6, .45), (3.3, .53), (4.0, .52), (4.9, .43), (6.6, .43), (8.0, .42), (8.6, .47), (9.3, .24), (10.0, .01), (10.5, 0), (11.2, 0))
    b('y', (0, 0), (.35, -.012), (.75, -.03), (1.15, -.15), (1.90, -.468), (2.10, -.455), (2.6, -.458), (3.3, -.475), (4.0, -.47), (4.9, -.452), (6.6, -.455), (7.6, -.463), (8.2, -.46), (8.6, -.40), (9.3, -.13), (9.9, -.02), (10.4, 0), (11.2, 0))
    b('x', (0, 0), (.4, -.045), (1.0, -.01), (1.9, -.015), (8.4, -.01), (9.1, -.05), (9.9, -.03), (10.5, 0), (11.2, 0))
    b('pinggul', (0, 0), (.4, 2), (1.2, 9), (1.9, 7), (2.4, 9), (3.3, 41), (3.9, 39), (4.8, 5), (6.5, 3), (7.6, 8), (8.0, 12), (8.6, 26), (9.4, 13), (10.2, 1), (11.2, 0))
    b('miring', (0, 0), (.45, -2.5), (1.1, 1.5), (1.9, 2), (3.3, 0), (8.6, 1), (9.2, -2.5), (10.2, 0), (11.2, 0))
    # belly and chest a moment later
    b('perut', (0, 0), (.5, 2), (1.3, 8), (2.05, 9), (2.5, 9), (3.4, 25), (3.95, 24), (4.95, 5), (6.5, 3), (7.7, 9), (8.7, 14), (9.6, 7), (10.4, 0), (11.2, 0))
    b('dada', (0, 0), (.5, 2), (1.35, 8), (2.1, 11), (2.6, 10), (3.45, 24), (4.0, 22), (5.0, 7), (5.5, 2), (6.6, 4), (7.1, 1), (7.8, 13), (8.8, 9), (9.7, 5), (10.5, -1), (11.2, 0))
    b('putar', (0, 0), (1.0, -5), (1.9, 5), (2.6, 3), (3.4, 0), (6.4, 0), (7.0, 5), (7.8, 2), (8.8, 4), (9.8, 0), (11.2, 0))
    # he looks where he is going before he goes there
    b('kepala', (0, 0), (.4, 24), (1.2, 22), (2.0, 14), (2.6, 18), (3.4, -20), (4.0, -12), (4.9, 12), (5.35, -10), (6.15, -13), (6.75, 6), (7.3, 0), (7.9, 16), (8.6, 4), (9.4, 2), (10.3, -2), (11.2, 0))
    b('toleh', (0, 0), (.4, -3), (1.9, 0), (6.7, 0), (7.15, 9), (7.8, 4), (8.6, 0), (11.2, 0)); b('teleng', (0, 0), (1.9, 0), (2.4, 3), (3.4, 0), (6.8, 0), (7.2, -4), (7.9, 0), (11.2, 0))
    L0, R0 = BOLA['L'], BOLA['R']; L1 = np.array([.155, L0[1], .90])
    s.kaki('L', ((0, *L0), (.45, *L0), (1.12, *L1), (8.75, *L1), (9.6, *L0), (11.2, *L0)), ((0, 0), (.38, 0), (.60, 26), (.95, -16), (1.16, 0), (8.55, 0), (8.85, 20), (9.3, 6), (9.62, 0), (11.2, 0)), ((0, 0), (.47, 0), (.78, .085), (1.12, 0), (8.72, 0), (9.15, .075), (9.6, 0), (11.2, 0)))
    s.kaki('R', ((0, *R0), (11.2, *R0)), ((0, 0), (.75, 0), (1.25, 30), (1.9, 56), (8.3, 56), (8.9, 34), (9.5, 7), (9.95, 0), (11.2, 0)))
    turun = ((.10, -.52, .84), (-.30, .74, .58), (.55, .15, -.75)); naik = ((-.30, -.10, .95), (-.25, .95, .12), (.65, -.35, -.55)); teguk = ((-.34, .34, .87), (-.16, .92, -.34), (.50, -.84, -.25)); teguk2 = ((-.32, .66, .68), (-.16, .70, -.70), (.58, -.76, -.25)); lutut = ((-.18, -.22, .95), (0, -.95, -.30), (.75, .1, -.65))
    s.tangan('L', (0, .55, 'gantung', (0, 0, 0)), (1.65, 2.45, 'lutut L', (.0, .135, -.085), *lutut, (.05, .06, .03)), (3.25, 3.42, 'tanah', (.050, .105, 1.10), *turun, (.05, .05, .02)), (3.84, 3.90, 'tanah', (.046, .115, 1.09), *naik, (0, -.025, .035)), (5.05, 5.40, 'mulut', (.050, -.088, .040), *teguk, (.015, .01, -.10)), (5.75, 6.20, 'mulut', (.048, -.108, .046), *teguk2, (0, 0, 0)),
             (7.05, 8.95, 'lutut L', (.0, .135, -.085), *lutut, (.05, .03, .06)), (10.1, 11.2, 'gantung', (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (.04, .02, .03)))
    s.tangan('R', (0, .60, 'gantung', (0, 0, 0)), (1.75, 2.35, 'gantung', (.04, .06, .06)), (3.30, 3.44, 'tanah', (-.050, .105, 1.10), *turun, (.05, .05, .02)), (3.86, 3.92, 'tanah', (-.046, .115, 1.09), *naik, (0, -.025, .035)), (5.08, 5.42, 'mulut', (.050, -.088, .040), *teguk, (.015, .01, -.10)), (5.77, 6.18, 'mulut', (.048, -.108, .046), *teguk2, (0, 0, 0)),
             (6.72, 6.76, 'mulut', (.060, -.030, .055), (-.95, .22, .10), (.10, -.72, .60), (.80, -.45, -.10), (.03, -.05, .05)), (7.12, 7.16, 'mulut', (.150, -.020, .030), (-.92, .22, .28), (.16, -.74, .58), (.85, -.35, -.10), (0, 0, .012)), (8.15, 8.55, 'lutut R', (.01, .125, -.17), (-.25, -.12, .95), (0, -.98, -.12), (.75, -.1, -.6), (.06, .02, .10)), (9.75, 11.2, 'gantung', (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (.05, .02, .04)))
    s.jari = {'R': [[0, 'santai'], [2.4, 'santai'], [3.1, 'cawan'], [6.25, 'cawan'], [6.65, 'santai'], [7.4, 'santai'], [7.95, 'dada'], [8.6, 'dada'], [9.4, 'santai']], 'L': [[0, 'santai'], [1.2, 'santai'], [1.65, 'dada'], [2.45, 'dada'], [3.05, 'cawan'], [6.25, 'cawan'], [7.0, 'dada'], [9.0, 'dada'], [9.6, 'santai']]}; s.merem = [[2.15, 2.28], [5.35, 6.35], [7.55, 7.72], [9.7, 9.83]]; s.jadi('minum')
def lengan(nama, sisi, tahan):
    """one arm that keeps something: only this arm is used (www/adegan.js), over standing or walking"""
    s = Tubuh(4.); s.badan('x', (0, 0), (4, 0)); [s.kaki(k, ((0, *BOLA[k]), (4, *BOLA[k])), ((0, 0),)) for k in 'RL']; lain = 'L' if sisi == 'R' else 'R'; s.tangan(lain, (0, 4, 'gantung', (0, 0, 0))); s.tangan(sisi, (0, 4, *tahan)); s.jadi(nama)
def tongkat(sisi): m = -1 if sisi == 'R' else 1; lengan('tongkat_'+sisi, sisi, ('tanah', (m*.315, 1.088, .175), (-.10, -.10, .99), (-.99, 0, -.10), (.45, -.35, -.85)))
def bawa(sisi): m = -1 if sisi == 'R' else 1; lengan('bawa_'+sisi, sisi, ('tanah', (m*.175, 1.06, .235), (-.55, .10, .83), (-.10, .98, -.05), (.60, -.60, -.55)))
def beri():
    """holds something out with his right hand, waits, takes the empty hand back"""
    s = Tubuh(5.4); b = s.badan; b('z', (0, 0), (.7, -.01), (1.7, .045), (3.0, .045), (4.2, 0), (5.4, 0)); b('y', (0, 0), (1.7, -.012), (3.0, -.012), (4.2, 0), (5.4, 0)); b('pinggul', (0, 0), (1.6, 4), (3.0, 4), (4.2, 0), (5.4, 0)); b('perut', (0, 0), (1.75, 5), (3.05, 5), (4.3, 0), (5.4, 0)); b('dada', (0, 0), (.8, -1), (1.8, 5), (3.1, 5), (4.3, -1), (5.4, 0)); b('putar', (0, 0), (.8, -5), (1.8, 11), (3.0, 10), (4.2, 0), (5.4, 0)); b('kepala', (0, 0), (.7, 9), (1.5, 2), (2.7, 7), (3.4, 3), (4.4, 0), (5.4, 0))
    [s.kaki(k, ((0, *BOLA[k]), (5.4, *BOLA[k])), ((0, 0),)) for k in 'RL']; s.tangan('L', (0, 5.4, 'gantung', (0, 0, 0))); dada_ = ((-.60, .10, .80), (-.10, .98, -.05), (.60, -.60, -.55))
    s.tangan('R', (0, .10, 'tanah', (-.175, 1.06, .235), *dada_), (1.65, 2.50, 'tanah', (-.020, 1.135, .455), (.0, .04, .99), (-.10, .99, -.04), (.55, -.80, -.25), (.03, .03, 0)), (2.98, 3.0, 'tanah', (-.050, 1.085, .235), (.0, -.10, .99), (-.10, .99, .10), (.55, -.80, -.25), (0, -.012, 0)), (3.80, 3.95, 'dada', (-.105, -.14, .165), (-.86, .42, .20), (-.20, .05, -.97), (.80, -.55, -.20), (.03, .02, .05)), (4.75, 5.4, 'gantung', (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (.05, .0, .05)))
    s.jari = {'R': [[0, 'piring'], [2.2, 'piring'], [2.45, 'buka'], [3.3, 'buka'], [3.7, 'dada'], [4.3, 'santai']], 'L': [[0, 'santai']]}; s.merem = [[3.4, 3.53]]; s.jadi('beri')
def terima():
    """takes something with both hands, brings it to his chest and bows a little"""
    s = Tubuh(5.4); b = s.badan; b('z', (0, 0), (1.9, .03), (2.7, .03), (3.6, 0), (5.4, 0)); b('y', (0, 0), (1.9, -.01), (3.6, 0), (5.4, 0)); b('pinggul', (0, 0), (1.9, 4), (2.7, 4), (3.5, 5), (4.4, 0), (5.4, 0)); b('perut', (0, 0), (2.0, 4), (2.8, 3), (3.55, 7), (4.5, 0), (5.4, 0)); b('dada', (0, 0), (2.0, 4), (2.8, 3), (3.6, 9), (4.6, 0), (5.4, 0)); b('kepala', (0, 0), (1.4, 8), (2.4, 12), (3.1, 2), (3.7, 15), (4.6, 2), (5.4, 0))
    [s.kaki(k, ((0, *BOLA[k]), (5.4, *BOLA[k])), ((0, 0),)) for k in 'RL']; ulur = ((-.10, .02, .99), (-.10, .99, -.02), (.55, -.80, -.25)); dekap = ((-.62, .14, .77), (-.12, .97, -.12), (.62, -.70, -.35))
    s.tangan('R', (0, .85, 'gantung', (0, 0, 0)), (1.95, 2.50, 'tanah', (-.028, 1.104, .345), *ulur, (.04, .03, .05)), (2.86, 2.95, 'tanah', (-.028, 1.137, .335), *ulur, (0, 0, 0)), (3.65, 4.05, 'dada', (-.135, -.15, .150), *dekap, (.0, .0, .02)), (4.75, 5.4, 'tanah', (-.175, 1.06, .235), (-.55, .10, .83), (-.10, .98, -.05), (.60, -.60, -.55), (0, 0, .02)))
    s.tangan('L', (0, .95, 'gantung', (0, 0, 0)), (2.05, 2.50, 'tanah', (.078, 1.090, .335), *ulur, (.04, .03, .05)), (2.88, 2.98, 'tanah', (.078, 1.120, .325), *ulur, (0, 0, 0)), (3.70, 4.00, 'dada', (.120, -.178, .140), (-.42, .12, .90), (-.12, .98, -.12), (.62, -.70, -.35), (.0, .0, .02)), (4.85, 5.4, 'gantung', (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0), (.05, .0, .05)))
    s.jari = {'R': [[0, 'santai'], [1.1, 'santai'], [1.8, 'buka'], [2.55, 'buka'], [2.85, 'piring']], 'L': [[0, 'santai'], [1.2, 'santai'], [1.9, 'buka'], [4.1, 'buka'], [4.8, 'santai']]}; s.merem = [[3.45, 3.95]]; s.jadi('terima')
# ---- sitting cross-legged; the legs are hidden under the lap (pangku.py). These go round and round: the end is the beginning
LUTUT = ((.22, -.26, .94), (0, -.96, -.26), (.85, .0, -.45))
def bersila(lama): s = Tubuh(lama); [s.badan(k, (0, v), (lama, v)) for k, v in (('y', -.77), ('z', -.02))]; [s.kaki(k, ((0, *BOLA[k]), (lama, *BOLA[k])), ((0, 0),)) for k in 'RL']; return s
def mengajar():
    """the teacher speaks to those above: left hand on the knee, the right one opens, counts, rests again"""
    s = bersila(14.); b = s.badan; b('pinggul', (0, -2), (3, 0), (7, -3), (11, -1), (14, -2)); b('perut', (0, 2), (3.2, 4), (7.2, 1), (11, 3), (14, 2)); b('dada', (0, 3), (1.6, 6), (4.2, 2), (7.4, 5), (10, 2), (14, 3)); b('putar', (0, 0), (2.2, -5), (5.4, 5), (8.6, -4), (12, 1), (14, 0)); b('miring', (0, 0), (4, 1.2), (9, -1.2), (14, 0))
    b('kepala', (0, -20), (1.2, -13), (2.6, -22), (5.0, -18), (6.3, -24), (8.4, -15), (9.6, -22), (12.2, -18), (14, -20)); b('toleh', (0, 0), (2.4, -12), (5.2, 13), (8.4, -9), (11.5, 5), (14, 0)); b('teleng', (0, 0), (3, 3), (7, -3), (11, 2), (14, 0))
    s.tangan('L', (0, 5.0, 'tanah', (.315, .205, .16), *LUTUT), (6.3, 7.4, 'tanah', (.255, .42, .33), (-.25, .30, .92), (-.30, .88, -.36), (.6, -.75, -.3), (.02, .03, .02)), (8.7, 14, 'tanah', (.315, .205, .16), *LUTUT, (.03, .05, .02)))
    buka_ = ((-.10, .38, .92), (-.32, .86, -.38), (.55, -.78, -.3)); s.tangan('R', (0, .7, 'tanah', (-.315, .205, .16), *LUTUT), (1.7, 2.3, 'tanah', (-.215, .46, .36), *buka_, (.02, .04, .03)), (2.9, 3.5, 'tanah', (-.300, .49, .35), *buka_, (0, .02, .01)), (4.2, 4.9, 'tanah', (-.235, .43, .38), (-.18, .30, .94), (-.55, .70, -.45), (.6, -.75, -.3), (0, -.02, .01)), (6.2, 7.5, 'tanah', (-.275, .48, .34), *buka_, (0, .03, .02)), (8.4, 9.2, 'dada', (.055, -.17, .165), (-.80, .34, .30), (-.25, -.10, -.96), (.85, -.45, -.25), (.02, .03, .03)), (10.6, 14, 'tanah', (-.315, .205, .16), *LUTUT, (.05, .03, .05)))
    s.jari = {'R': [[0, 'dada'], [.8, 'dada'], [1.6, 'buka'], [3.6, 'buka'], [4.2, 'santai'], [5.2, 'santai'], [6.1, 'buka'], [7.6, 'buka'], [8.4, 'dada'], [14, 'dada']], 'L': [[0, 'dada'], [5.2, 'dada'], [6.2, 'buka'], [7.5, 'buka'], [8.6, 'dada'], [14, 'dada']]}; s.jadi('mengajar', duduk=1, mata=.88)
def menulis():
    """the board lies on the lap, held by the left hand; the pen goes from right to left, line after line; now and then he dips it and looks up to listen"""
    s = bersila(16.); b = s.badan; t = s.t; n = s.n; dengar = (6.6, 9.4); L = 16.
    b('pinggul', (0, 3), (6.6, 3), (7.6, 0), (9.2, 0), (10.4, 3), (L, 3)); b('perut', (0, 9), (6.7, 9), (7.7, 4), (9.3, 4), (10.5, 9), (L, 9)); b('dada', (0, 13), (6.7, 13), (7.8, 5), (9.3, 5), (10.6, 13), (L, 13)); b('kepala', (0, 21), (6.5, 22), (7.4, 4), (9.2, 3), (10.3, 21), (13, 23), (L, 21)); b('toleh', (0, -3), (3, 2), (6.4, -3), (7.6, 6), (9.2, 5), (10.4, -3), (13, 2), (L, -3)); b('teleng', (0, 4), (6.5, 4), (7.6, -2), (9.3, -2), (10.5, 4), (L, 4)); b('putar', (0, -2), (7.8, 3), (10.5, -2), (L, -2))
    al, cl = unit((-1, .04, .06)), unit((0, .93, -.36)); wl = np.array([.165, .205, .335]); s.tangan('L', (0, L, 'tanah', wl, (-1, .04, .06), (0, .93, -.36), (.75, -.35, -.55)))
    cl = unit(cl-al*(cl@al)); zl = np.cross(al, cl); pusat = wl+al*84*.0019+cl*15*.0019                    # the board in the hand, as genggaman() in www/hewan.js places it
    kertas = lambda x, z: pusat+al*x+zl*z+cl*.0085                                                                              # x: + = to his right, z: + = towards him
    ar, cr = unit((-.40, -.35, .85)), unit((-.50, -.75, -.43)); A_ = ar*[-1, 1, 1]; C_ = unit(cr*[-1, 1, 1]-A_*((cr*[-1, 1, 1])@A_)); B_ = np.cross(A_, C_); S_ = .0019; ujung = A_*(57*S_+.072*.72)+B_*(19*S_-.072*.16)+C_*(36*S_+.072*.67)                            # from the wrist to the nib
    baris = [(0, 1.9, -.085), (2.3, 4.2, -.063), (4.6, 6.4, -.041), (10.6, 12.4, -.019), (12.8, 14.4, .003), (14.7, 15.6, .025)]; K = []
    N = np.zeros((n, 3)); kunci = [];
    for i, (a, b_, z) in enumerate(baris): kunci += [(a, .072, z, 0), (b_, -.066 if i != 5 else -.0, z, 0)]
    tx = np.array([k[0] for k in kunci]); wx = np.interp(t, tx, [k[1] for k in kunci]); wz = np.interp(t, tx, [k[2] for k in kunci]); tulis = np.zeros(n)
    for a, b_, _ in baris: tulis = np.maximum(tulis, ((t >= a) & (t <= b_))*1.)
    angkat = .012*np.clip(np.convolve(1-tulis, np.ones(5)/5, 'same'), 0, 1); gz = .0030*np.sin(t*21)*tulis+.0016*np.sin(t*34+1)*tulis; gx = .0022*np.sin(t*17)*tulis; N = np.array([kertas(x+p, z+q) for x, p, z, q in zip(wx, gx, wz, gz)])+cl*angkat[:, None]; N[-6:] = N[-6:]+(kertas(.072, -.085)-N[-1])*np.linspace(0, 1, 6)[:, None]
    e_ = (.62, -.42, -.62); J_ = (ar, cr, e_); jalur = N-ujung; celup = np.array([-.27, .075, .27])-ujung
    s.tangan('R', (0, 6.45, 'tanah', jalur, *J_), (7.3, 7.5, 'tanah', celup, *J_, (.01, .05, .0)), (8.4, 9.5, 'tanah', jalur[int(10.6*FPS)]+[-.05, .05, -.02], *J_, (.0, .05, .0)), (10.45, L, 'tanah', jalur, *J_, (0, .01, 0)))
    s.jari = {'R': [[0, 'pena'], [L, 'pena']], 'L': [[0, 'piring'], [L, 'piring']]}; s.merem = [[6.6, 6.73], [9.5, 9.64]]; s.jadi('menulis', duduk=1, mata=.84, pandang=[[0, 1], [7.2, 0], [9.6, 1]])
def mendengar():
    """sits and listens, hands in the lap, nods"""
    s = bersila(9.); b = s.badan; b('perut', (0, 5), (4, 7), (9, 5)); b('dada', (0, 6), (4.2, 9), (9, 6)); b('kepala', (0, 6), (2, 10), (3.1, 6), (3.6, 12), (4.1, 6), (4.6, 11), (5.4, 5), (9, 6)); b('toleh', (0, 0), (3, 5), (6.5, -5), (9, 0)); b('teleng', (0, 0), (3, 4), (7, -2), (9, 0)); q = ((-.72, -.12, .68), (.05, .93, -.30), (.75, -.4, -.5))
    s.tangan('L', (0, 9, 'tanah', (.150, .175, .285), *q)); s.tangan('R', (0, 9, 'tanah', (-.140, .205, .300), *q)); s.jari = {'R': [[0, 'santai'], [9, 'santai']], 'L': [[0, 'piring'], [9, 'piring']]}; s.jadi('mendengar', duduk=1, mata=.86)
def menunduk():
    """on both knees at the rim, hands on the stones, bends over and looks down into the well"""
    s = Tubuh(7.); b = s.badan; [b(k, (0, v), (7, v)) for k, v in (('y', -.480), ('z', .13))]; b('pinggul', (0, 47), (2.5, 51), (5, 46), (7, 47)); b('perut', (0, 14), (2.6, 17), (5, 13), (7, 14)); b('dada', (0, 10), (2.7, 12), (5, 9), (7, 10)); b('kepala', (0, 2), (2.4, 7), (4.6, -2), (7, 2)); b('toleh', (0, 0), (2, 8), (4.5, -9), (7, 0)); b('teleng', (0, 0), (2.5, 4), (5, -3), (7, 0))
    for k in 'RL': q = BOLA[k]*[1, 1, 0]+[0, 0, -.34]; s.kaki(k, ((0, *q), (7, *q)), ((0, 62), (7, 62)))
    rim = ((.10, -.10, .99), (.08, -.98, -.10), (.72, .1, -.65)); s.tangan('L', (0, 7, 'tanah', (.30, .262, .40), *rim)); s.tangan('R', (0, 7, 'tanah', (-.30, .262, .40), *rim)); s.jari = {'R': [[0, 'dada'], [7, 'dada']], 'L': [[0, 'dada'], [7, 'dada']]}; s.jadi('menunduk', mata=.80)
def shalat():
    """one rakaat, alone, as a Hanafi scholar prays: hands raised to the ears, folded below the navel, bowing, standing, prostration, sitting, prostration, standing up.
    To be checked by somebody who knows, before it is shown."""
    s = Tubuh(32.); b = s.badan; L = 32.
    #        stand ........ bow ................ up ......... knees ......... down ........... sit ............ down ............. up
    b('y', (0, 0), (8.0, 0), (9.6, -.015), (12.0, -.015), (13.4, 0), (14.6, 0), (15.5, -.24), (16.4, -.455), (17.5, -.467), (20.5, -.467), (21.7, -.61), (23.5, -.61), (24.7, -.467), (27.3, -.467), (28.2, -.43), (29.3, -.16), (30.3, 0), (L, 0))
    b('z', (0, 0), (8.0, 0), (9.6, -.135), (12.0, -.135), (13.4, 0), (14.6, 0), (15.4, .10), (16.4, .50), (17.5, .42), (20.5, .42), (21.7, .225), (23.5, .225), (24.7, .42), (27.3, .42), (28.2, .36), (29.3, .06), (30.3, 0), (L, 0)); s.berlutut = kurva(s.t, (0, 0), (14.9, 0), (16.2, 1), (28.0, 1), (29.2, 0), (L, 0)); s.lebar_lutut = .14
    b('pinggul', (0, 0), (8.0, 0), (9.6, 71), (12.0, 71), (13.4, 0), (14.6, 0), (15.5, 20), (16.4, 10), (17.6, 100), (20.5, 100), (21.7, 2), (23.5, 2), (24.8, 100), (27.3, 100), (28.2, 40), (29.2, 26), (30.3, 0), (L, 0))
    b('perut', (0, 1), (8.0, 1), (9.7, 13), (12.0, 13), (13.5, 0), (14.7, 0), (15.6, 8), (16.4, 8), (17.4, 14), (20.5, 14), (21.8, 3), (23.5, 3), (24.7, 14), (27.3, 14), (28.3, 12), (29.4, 8), (30.4, 1), (L, 1))
    b('dada', (0, 3), (8.0, 3), (9.7, 9), (12.0, 9), (13.5, 2), (14.7, 2), (15.6, 8), (16.4, 8), (17.4, 10), (20.5, 10), (21.8, 6), (23.5, 6), (24.7, 10), (27.3, 10), (28.3, 10), (29.4, 6), (30.4, 3), (L, 3))
    b('kepala', (0, 15), (1.4, 12), (2.6, 4), (3.2, 4), (4.4, 17), (8.0, 17), (9.7, -10), (12.0, -10), (13.5, 10), (14.7, 14), (15.6, 12), (16.4, 14), (17.6, 2), (20.5, 2), (21.8, 18), (23.5, 18), (24.8, 2), (27.3, 2), (28.4, 4), (29.6, 8), (30.6, 17), (L, 17))
    tumit = ((0, 0), (14.7, 0), (15.5, 34), (16.2, 74), (28.0, 74), (28.9, 36), (29.7, 5), (30.1, 0), (L, 0)); [s.kaki(k, ((0, *BOLA[k]), (L, *BOLA[k])), tumit) for k in 'RL']
    sisi = ('gantung', (0, 0, 0)); kos = ((0, 0, 0),)*3; telinga = ((-.10, .98, .10), (-.12, -.06, .99), (.80, -.55, -.25)); lutut = ((-.02, -.90, .42), (.0, -.42, -.90), (.85, .15, -.45)); lantai = ((-.06, -.06, .99), (0, -.99, -.06), (.90, .30, -.55)); paha = ((-.12, -.20, .97), (0, -.98, -.20), (.80, .05, -.55))
    for sd, m in (('R', -1), ('L', 1)):
        lipat = ((-.055, .985, .250), (-.98, -.12, -.06), (.02, -.04, -.99), (.75, -.45, -.55)) if sd == 'R' else ((.085, .967, .218), (-.99, -.04, .06), (.02, -.04, -.99), (.75, -.45, -.55))
        sujud = lambda a, c, bw: (a, c, 'tanah', (m*.190, .036, .870), *lantai, bw)
        s.tangan(sd, (0, 1.2, *sisi), (2.5, 3.0, 'tanah', (m*.215, 1.485, .085), *telinga, (.06, .0, .08)), (4.3, 7.9, 'tanah', *lipat, (.02, .02, .07)), (9.45, 12.0, 'lutut '+sd, (.0, .055, .085), *lutut, (.04, .0, .05)), (13.3, 14.7, *sisi, *kos, (.03, 0, .05)), (15.9, 16.35, 'gantung', (.02, .05, .10), *kos, (0, 0, 0)),
                 sujud(17.35, 20.55, (.0, .02, .03)), (21.75, 23.55, 'tanah', (m*.118, .300, .375), *paha, (.0, .03, -.02)), sujud(24.6, 27.35, (.0, .02, .0)), (28.4, 28.7, 'gantung', (.02, .04, .12), *kos, (.0, .02, .0)), (30.0, 30.2, *sisi, *kos, (0, 0, 0)), (31.3, L, 'tanah', *lipat, (.03, .02, .07)))
    j = [[0, 'santai'], [1.2, 'santai'], [2.3, 'buka'], [3.1, 'buka'], [4.2, 'dada'], [8.0, 'dada'], [9.3, 'buka'], [12.0, 'buka'], [13.2, 'santai'], [16.3, 'santai'], [17.1, 'dada'], [28.0, 'dada'], [28.7, 'santai'], [30.2, 'santai'], [31.2, 'dada']]; s.jari = {'R': j, 'L': j}; s.jadi('shalat', copot=1, pandang=[[0, 1]], mata=1.6)
    dahi = s.J['kepala_tulang']+putar(s.G['kepala_tulang'], P(0, -72, 72)-JO['kepala_tulang']); i = lambda t: int(t*FPS)
    for t in (10.8, 16.3, 19, 22.6, 26): print('  %.1f s: forehead %s  knee %s  wrist %s' % (t, np.round(dahi[i(t)], 3), np.round(s.J['betis_R'][i(t)], 3), np.round(s.J['telapak_R'][i(t)], 3)))
def menatap():
    """sits still, hands on the knees, face lifted to the light"""
    s = bersila(12.); b = s.badan; b('pinggul', (0, -3), (12, -3)); b('perut', (0, 0), (5, 1), (12, 0)); b('dada', (0, 0), (5, 2), (12, 0)); b('kepala', (0, -30), (4, -34), (8, -28), (12, -30)); b('toleh', (0, -4), (5, 5), (12, -4)); b('teleng', (0, 2), (6, -2), (12, 2)); [s.tangan(k, (0, 12, 'tanah', ((-1 if k == 'R' else 1)*.315, .205, .16), *LUTUT)) for k in 'RL']; s.jari = {k: [[0, 'dada'], [12, 'dada']] for k in 'RL'}; s.jadi('menatap', duduk=1, mata=.88)
def menadah():
    """both hands lie open and empty in front of him; he looks at them, then up"""
    s = bersila(12.); b = s.badan; b('pinggul', (0, 0), (4, 0), (6, -4), (12, -4)); b('perut', (0, 6), (4, 6), (6.2, 1), (12, 1)); b('dada', (0, 9), (4, 9), (6.3, 1), (12, 1)); b('kepala', (0, 20), (3.8, 22), (6.2, -26), (12, -27)); b('toleh', (0, -4), (2, 4), (4, 0), (12, 0)); b('teleng', (0, 3), (4, 3), (6, -2), (12, -2))
    p = ((-.34, .22, .92), (-.14, .92, -.36), (.6, -.75, -.3)); [s.tangan(k, (0, 4.2, 'tanah', (m*.150, .415, .335), *p), (6.4, 12, 'tanah', (m*.175, .470, .345), *p, (0, .02, 0))) for k, m in (('R', -1), ('L', 1))]; s.jari = {k: [[0, 'buka'], [12, 'buka']] for k in 'RL'}; s.jadi('menadah', duduk=1, mata=.86, pandang=[[0, 1], [4.6, 0]])
def naik():
    """stands in the shaft with his chest at the rim: one hand holds the stones, the other reaches up and is pulled; he rises"""
    s = Tubuh(8.); b = s.badan; b('y', (0, 0), (1.6, .0), (4.5, .10), (8, .12)); b('z', (0, 0), (2.2, .02), (6.5, .05), (8, .05)); b('perut', (0, 2), (6, 9), (8, 9)); b('dada', (0, 2), (6, 8), (8, 8)); b('kepala', (0, -30), (2.4, -26), (6.5, -20), (8, -18)); b('putar', (0, 4), (3, 8), (8, 4)); b('miring', (0, 0), (3, -3), (8, 0)); [s.kaki(k, ((0, *BOLA[k]), (1.6, *BOLA[k]), (4.5, *(BOLA[k]+[0, .10, .0])), (8, *(BOLA[k]+[0, .12, .0]))), ((0, 0),)) for k in 'RL']
    s.tangan('L', (0, 8, 'tanah', (.26, 1.462, .335), (.05, -.06, .99), (.05, -.99, -.06), (.75, -.4, -.5))); s.tangan('R', (0, .3, 'tanah', (-.24, 1.462, .335), (.05, -.06, .99), (.05, -.99, -.06), (.75, -.4, -.5)), (1.3, 8, 'tanah', (.0, 1.565, .235), (.0, .35, .94), (-.96, .0, .0), (.7, -.6, -.35), (0, .03, .03))); s.jari = {'L': [[0, 'dada'], [8, 'dada']], 'R': [[0, 'dada'], [.4, 'dada'], [1.2, 'buka'], [1.8, 'pegang'], [8, 'pegang']]}; s.jadi('naik', mata=1.62)
def ulur():
    """kneels at the rim, one hand on the stones, holds the other one out and down to pull somebody up"""
    s = Tubuh(8.); b = s.badan; b('y', (0, -.48), (8, -.47)); b('z', (0, .13), (2, .14), (6.5, .08), (8, .08)); b('pinggul', (0, 40), (1.6, 36), (5, 28), (8, 26)); b('perut', (0, 12), (1.7, 11), (6.5, 8), (8, 8)); b('dada', (0, 10), (1.7, 9), (6.5, 6), (8, 6)); b('kepala', (0, -6), (1.6, -4), (6.5, 6), (8, 6)); b('putar', (0, 4), (1.6, 14), (6.5, 6), (8, 4))
    for k in 'RL': q = BOLA[k]*[1, 1, 0]+[0, 0, -.34]; s.kaki(k, ((0, *q), (8, *q)), ((0, 62), (8, 62)))
    s.tangan('L', (0, 8, 'tanah', (.32, .262, .38), (.10, -.10, .99), (.08, -.98, -.10), (.72, .1, -.65))); s.tangan('R', (0, .4, 'tanah', (-.24, .36, .46), (-.1, -.2, .97), (-.9, -.2, -.1), (.7, .1, -.6)), (1.2, 8, 'tanah', (.0, .405, .395), (.0, -.35, .94), (-.96, .0, .0), (.7, .1, -.6), (0, .04, .02))); s.jari = {'L': [[0, 'dada'], [8, 'dada']], 'R': [[0, 'buka'], [1.4, 'buka'], [1.8, 'pegang'], [8, 'pegang']]}; s.jadi('ulur', mata=.95)
def di_takhta():
    """sits upright on a throne: seat .62 m, feet on a stool of .24 m, hands on the arm rests, looks down on everybody; breathes, turns his head slowly"""
    s = Tubuh(12.); b = s.badan; [b(k, (0, v), (12, v)) for k, v in (('y', -.235), ('z', 0))]; b('pinggul', (0, -5), (6, -4), (12, -5)); b('perut', (0, -2), (12, -2)); b('dada', (0, 1), (5, 3), (12, 1)); b('kepala', (0, 7), (4, 3), (8, 8), (12, 7)); b('toleh', (0, -4), (3.5, 6), (8, -7), (12, -4)); b('teleng', (0, 2), (6, -2), (12, 2)); s.lebar_lutut = .42
    for k, m in (('R', -1), ('L', 1)): s.kaki(k, ((0, m*.175, BOLA[k][1]+.235, .60), (12, m*.175, BOLA[k][1]+.235, .60)), ((0, 0),))
    q = ((.10, -.12, .98), (-.12, -.98, -.10), (.80, -.25, -.55)); [s.tangan(k, (0, 12, 'tanah', (m*.385, .905, .235), *q)) for k, m in (('R', -1), ('L', 1))]; s.jari = {k: [[0, 'dada'], [12, 'dada']] for k in 'RL'}; s.jadi('di_takhta', duduk=2, mata=1.37)
def berdoa():
    """stands and asks: both hands lifted before the chest, palms up, face to the sky"""
    s = Tubuh(12.); b = s.badan; b('perut', (0, 0), (2, -2), (12, -2)); b('dada', (0, 0), (2, -4), (7, -5), (12, -4)); b('kepala', (0, 0), (2.2, -20), (7, -24), (12, -20)); b('toleh', (0, 0), (6, 2), (12, 0)); b('teleng', (0, 0), (5, -2), (12, 0)); [s.kaki(k, ((0, *BOLA[k]), (12, *BOLA[k])), ((0, 0),)) for k in 'RL']
    p = ((-.16, .80, .58), (-.12, .57, -.81), (.72, -.66, -.22)); [s.tangan(k, (0, .2, 'gantung', (0, 0, 0)), (1.9, 12, 'tanah', (m*.125, 1.225, .290), *p, (.05, .02, .05))) for k, m in (('R', -1), ('L', 1))]; s.jari = {k: [[0, 'santai'], [.6, 'santai'], [1.6, 'buka'], [12, 'buka']] for k in 'RL'}; s.merem = [[3.2, 5.6]]; s.jadi('berdoa', mata=1.62)
def memanah():
    """draws a bow towards +z: left arm out with the bow, right hand pulls the string to the chin and holds it. Loops only as a still hold: use seconds 0 .. 6"""
    s = Tubuh(8.); b = s.badan; L = 8.; b('hadap', (0, 0), (1.2, -62), (L, -62)); b('y', (0, 0), (1.2, -.035), (L, -.035)); b('miring', (0, 0), (1.6, 0), (L, 0)); b('dada', (0, 2), (1.8, 0), (2.8, -3), (L, -3)); b('putar', (0, 0), (1.6, -6), (2.8, -12), (L, -12)); b('toleh', (0, 0), (1.1, 60), (2.6, 66), (L, 66)); b('kepala', (0, 6), (1.4, 0), (L, 2))
    y = -62; s.kaki('L', ((0, *BOLA['L']), (.3, *BOLA['L']), (1.0, .03, BOLA['L'][1], .30), (L, .03, BOLA['L'][1], .30)), ((0, 0),), ((0, 0), (.3, 0), (.65, .06), (1.0, 0), (L, 0)), ((0, 0), (1.0, -38), (L, -38))); s.kaki('R', ((0, *BOLA['R']), (.6, *BOLA['R']), (1.4, -.06, BOLA['R'][1], -.22), (L, -.06, BOLA['R'][1], -.22)), ((0, 0),), ((0, 0), (.6, 0), (1.0, .05), (1.4, 0), (L, 0)), ((0, 0), (1.4, -72), (L, -72)))
    s.tangan('L', (0, .3, 'gantung', (0, 0, 0)), (1.6, L, 'tanah', (.075, 1.415, .625), (-.05, .02, .99), (-.99, 0, -.05), (.75, -.62, 0), (.06, .02, .05))); s.tangan('R', (0, .3, 'gantung', (0, 0, 0)), (1.5, 1.7, 'tanah', (-.045, 1.415, .40), (.10, .05, .98), (-.95, -.10, .10), (.9, .10, -.3), (.05, .03, .05)), (2.8, L, 'tanah', (-.055, 1.440, .125), (.12, .02, .98), (-.95, -.15, .10), (.72, .22, -.65), (0, .01, 0)))
    s.jari = {'R': [[0, 'santai'], [1.0, 'santai'], [1.6, 'tarik'], [L, 'tarik']], 'L': [[0, 'santai'], [.6, 'genggam'], [L, 'genggam']]}; s.jadi('memanah', mata=1.60)
def tunjuk(sisi):
    """one arm points at somebody in front of him"""
    m = -1 if sisi == 'R' else 1; lengan('tunjuk_'+sisi, sisi, ('tanah', (m*.17, 1.375, .47), (.05, -.10, .99), (-.35, -.92, -.10), (.62, -.70, -.30))); p = os.path.join(HERE, 'www', 'gerak', 'tunjuk_%s.json' % sisi); J = json.load(open(p)); J['tetap'] = 'tunjuk'; json.dump(J, open(p, 'w'), separators=(',', ':'))
def terikat():
    """stands with his back against the trunk, hands behind him"""
    s = Tubuh(10.); b = s.badan; b('pinggul', (0, -2), (10, -2)); b('dada', (0, -3), (5, -1), (10, -3)); b('kepala', (0, 2), (4, -2), (10, 2)); b('toleh', (0, 0), (3, 3), (7, -3), (10, 0)); [s.kaki(k, ((0, *BOLA[k]), (10, *BOLA[k])), ((0, 0),)) for k in 'RL']
    [s.tangan(k, (0, 10, 'dada', (m*.150, -.375, -.215), (-.55, -.78, -.12), (.10, .10, -.98), (.85, .1, -.55))) for k, m in (('R', -1), ('L', 1))]; s.jari = {k: [[0, 'santai'], [10, 'santai']] for k in 'RL'}; s.jadi('terikat', mata=1.62)
SEMUA = {'di_takhta': di_takhta, 'berdoa': berdoa, 'memanah': memanah, 'terikat': terikat, 'tunjuk_R': lambda: tunjuk('R'), 'tunjuk_L': lambda: tunjuk('L'), 'menatap': menatap, 'menadah': menadah, 'naik': naik, 'ulur': ulur, 'shalat': shalat, 'mengajar': mengajar, 'menulis': menulis, 'mendengar': mendengar, 'menunduk': menunduk, 'minum': minum, 'tongkat_R': lambda: tongkat('R'), 'tongkat_L': lambda: tongkat('L'), 'bawa_R': lambda: bawa('R'), 'bawa_L': lambda: bawa('L'), 'beri': beri, 'terima': terima}
if __name__ == '__main__':
    for n in sys.argv[1:] or SEMUA: SEMUA[n]()
