"""Movements for walking him with the keyboard: python langkah.py  ->  www/gerak/langkah.json
jalan = one round of the recorded walk (CMU 07_04, from www/gerak/jalan.json); lari and the jump poses are made by hand from the joint angles of a runner, not recorded.
Every loop starts when the right foot meets the ground and ends on the same pose. maju = metres he moves in one round."""
import json, os, math, numpy as np
from rekaman import rx, quat, P, JO, PAR, SOLE, HERE
order = list(PAR)
def one(a, d): return rx(a, np.atleast_1d(np.asarray(d, float)))
def kaki(rel):
    """turns of every bone against its parent -> place of both feet, lowest point"""
    G, J = {}, {}; n = len(rel['pinggul'])
    for k in order: p = PAR[k]; G[k] = rel[k] if p is None else G[p]@rel[k]; J[k] = np.tile(JO[k], (n, 1)) if p is None else J[p]+np.einsum('fij,j->fi', G[p], JO[k]-JO[p])
    pt = {s: np.stack([J['telapak_kaki_'+s]+np.einsum('fij,j->fi', G['telapak_kaki_'+s], q-JO['telapak_kaki_'+s]) for q in SOLE[s]], 1) for s in 'RL'}; return pt, {s: pt[s][:, :, 1].min(1) for s in 'RL'}
def keluar(rel, geser, maju=0): n = len(geser); return {'fps': 30, 'n': n, 'maju': round(float(maju), 4), 'geser': np.round(geser, 4).ravel().tolist(), 'tulang': {k: np.round(quat(rel[k]), 4).ravel().tolist() for k in order}}
def dari_quat(q): x, y, z, w = np.array(q).reshape(-1, 4).T; return np.stack([np.stack(r, -1) for r in ((1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)), (2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)), (2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)))], -2)
# ---- walk: the third round of the recording, turned so that it starts with the right foot in front
j = json.load(open(os.path.join(HERE, 'www', 'gerak', 'jalan.json'))); L = j['n']//4; ix = np.arange(L, 2*L); rel = {k: dari_quat(j['tulang'][k])[ix] for k in order}; g = np.array(j['geser']).reshape(-1, 3); maju = g[2*L]-g[L]; pt, _ = kaki(rel); s = int(np.argmax(pt['R'][:, :, 2].mean(1)))
ix = L+(np.arange(L+1)+s) ; rel = {k: dari_quat(j['tulang'][k])[ix] for k in order}; gg = g[ix]-np.linspace(0, 1, L+1)[:, None]*(maju*[1, 0, 1]); gg[:, [0, 2]] -= gg[:, [0, 2]].mean(0); out = {'jalan': keluar(rel, gg, math.hypot(maju[0], maju[2]))}
# ---- run: angles over one round (0 = right foot lands, .5 = left foot lands)
def kurva(t, x, y):
    """smooth closed curve through points"""
    x = np.array(x, float); y = np.array(y, float); X = np.r_[x[-2:]-1, x, x[:2]+1]; Y = np.r_[y[-2:], y, y[:2]]; m = np.gradient(Y, X); i = np.clip(np.searchsorted(X, t, side='right')-1, 0, len(X)-2); h = X[i+1]-X[i]; u = (t-X[i])/h; return (1+2*u)*(1-u)**2*Y[i]+u*(1-u)**2*h*m[i]+u*u*(3-2*u)*Y[i+1]+u*u*(u-1)*h*m[i+1]
RAPAT = 5.7; N = 20; t = np.arange(N+1)/N; f = {'pinggul': one('x', np.full(N+1, 5.))@one('y', -7*np.cos(2*np.pi*(t-.02)))@one('z', 3*np.sin(2*np.pi*(t+.03)))}
for s, o, side in (('R', 0., -1), ('L', .5, 1)):
    p = (t-o) % 1; paha = kurva(p, [0, .14, .28, .38, .5, .62, .74, .86], [34, 20, -4, -21, -17, 12, 40, 47]); lutut = kurva(p, [0, .12, .26, .38, .5, .62, .74, .88], [16, 39, 27, 14, 52, 92, 82, 34]); kaki_ = kurva(p, [0, .14, .28, .39, .52, .7, .88], [4, 20, 9, -22, -12, 4, 8])
    f['paha_'+s] = one('z', -side*(RAPAT+1.0*np.cos(2*np.pi*(p-.2)))-3*np.sin(2*np.pi*(t+.03)))@one('x', -paha-5); f['betis_'+s] = one('x', lutut); f['telapak_kaki_'+s] = one('y', -side*13*np.ones(N+1))@one('x', -kaki_)      # runners land close to one line: legs lean inward, toes point ahead
    w = np.cos(2*np.pi*(p-.47)); f['bahu_'+s] = one('y', side*-4*w); f['lengan_atas_'+s] = one('z', side*(10-3*w))@one('x', -(-10+37*w))@one('y', -side*(20+14*w)); f['lengan_bawah_'+s] = one('x', -(88+15*w)); f['telapak_'+s] = one('x', np.full(N+1, -6.))
b = np.cos(2*np.pi*(t-.02)); f['perut'] = one('x', np.full(N+1, 3.))@one('y', 7*b); f['dada'] = one('x', np.full(N+1, 3.))@one('y', 9*b); f['leher'] = one('x', np.full(N+1, -4.))@one('y', -5*b); f['kepala_tulang'] = one('x', np.full(N+1, -5.))@one('y', -4*b)
pt, low = kaki(f); h = np.full(N+1, np.nan); st = {'R': t % 1 < .39, 'L': (t-.5) % 1 < .39}
for i in range(N+1): d = [-low[s][i] for s in 'RL' if st[s][i]]; h[i] = max(d) if d else np.nan
ok = ~np.isnan(h[:N]); T3 = np.r_[t[:N][ok]-1, t[:N][ok], t[:N][ok]+1]; H3 = np.tile(h[:N][ok], 3); h = np.interp(t, T3, H3)+np.where(np.isnan(h), .035*np.sin(np.pi*np.clip(((t % .5)-.36)/.14, 0, 1)), 0); ker = np.array([.25, .5, .25]); h = np.r_[(np.convolve(np.r_[h[N-1], h[:N], h[0]], ker, 'valid')), 0]; h[N] = h[0]
v = []                                                                                   # speed over the ground = how fast the standing foot goes back
for s in 'RL': z = pt[s][:, :, 2].mean(1); v += [(z[i]-z[i+1])*N for i in range(N) if st[s][i] and st[s][i+1]]
print('feet beside the middle line (cm):', {s: np.round(pt[s][::4, :, 0].mean(1)*100).tolist() for s in 'RL'}); maju = float(np.median(v)); gz = np.stack([0*h, h, 0*h], 1); out['lari'] = keluar(f, gz, maju); print('run: one round %.2f m, hips %.3f to %.3f m' % (maju, h.min(), h.max()))
# ---- jump poses
def pose(paha, lutut, kaki_, arm, siku, buka, badan, turun=True):
    r = {k: np.eye(3)[None] for k in order}; r['pinggul'] = one('x', badan*.4); r['perut'] = one('x', badan*.3); r['dada'] = one('x', badan*.3); r['leher'] = one('x', -badan*.35); r['kepala_tulang'] = one('x', -badan*.35)
    for i, (s, side) in enumerate((('R', -1), ('L', 1))): r['paha_'+s] = one('x', -paha[i]-badan*.4)@one('z', side*3); r['betis_'+s] = one('x', lutut[i]); r['telapak_kaki_'+s] = one('x', -kaki_[i]); r['lengan_atas_'+s] = one('z', side*buka[i])@one('x', -arm[i])@one('y', -side*18); r['lengan_bawah_'+s] = one('x', -siku[i])
    _, low = kaki(r); y = -min(low['R'][0], low['L'][0]) if turun else 0.; return keluar({k: np.repeat(m, 2, 0) for k, m in r.items()}, np.array([[0, y, 0]]*2))
out['jongkok'] = pose((58, 54), (88, 84), (28, 28), (-38, -34), (28, 32), (16, 16), 30)
out['naik'] = pose((62, 6), (84, 40), (-18, -28), (58, 78), (62, 52), (34, 30), 8, False)
out['turun'] = pose((30, 14), (34, 24), (-4, -8), (34, 38), (44, 40), (54, 50), 12, False)
json.dump(out, open(os.path.join(HERE, 'www', 'gerak', 'langkah.json'), 'w'), separators=(',', ':')); print({k: (q['n'], q['maju'], round(q['geser'][1], 3)) for k, q in out.items()})
