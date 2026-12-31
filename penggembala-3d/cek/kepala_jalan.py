"""How straight the head is in the room, per movement: average and swing of tilt (roll), turn (yaw), nod (pitch), degrees.   python cek/kepala_jalan.py [name ...]"""
import json, os, sys, glob, numpy as np
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'www', 'gerak')
def mat(q): x, y, z, w = np.array(q, float).reshape(-1, 4).T; return np.stack([np.stack(r, -1) for r in ((1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)), (2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)), (2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)))], -2)
def sudut(M): f, r = M[:, :, 2], M[:, :, 0]; return np.degrees(np.stack([np.arcsin(np.clip(r[:, 1], -1, 1)), np.arctan2(f[:, 0], f[:, 2]), np.arcsin(np.clip(-f[:, 1], -1, 1))], 1))
def satu(n, j):
    M = np.eye(3); o = []
    for k in ('pinggul', 'perut', 'dada', 'leher', 'kepala_tulang'):
        M = M@mat(j['tulang'][k]); a = sudut(M); o.append('%s miring %+.1f(±%.1f) toleh %+.1f(±%.1f) tunduk %+.1f(±%.1f)' % ((k[:7],)+tuple(np.stack([a.mean(0), np.ptp(a, 0)/2], 1).ravel())))
    print(n, j['n']); print('   '+'\n   '.join(o))
for f in sorted(glob.glob(H+'/*.json')):
    b = os.path.basename(f)[:-5]; j = json.load(open(f))
    if sys.argv[1:] and b not in sys.argv[1:]: continue
    if 'tulang' in j: satu(b, j)
    else: [satu(b+'/'+k, q) for k, q in j.items() if isinstance(q, dict) and 'tulang' in q]
