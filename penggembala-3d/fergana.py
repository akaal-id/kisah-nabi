"""The house in Fergana where an amir honoured the teacher: a courtyard with a wooden porch, a carpet for the circle of students, and a gate in the left wall.
   blender -b --factory-startup --python-exit-code 1 --python fergana.py   ->  www/fergana.glb        The house is our invention; the sources only say "in his house"."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'alat_set.py'), encoding='utf8').read()); rng = np.random.default_rng(7)
tanah_(lambda x, z: np.where((x < -5.6), 1.1-np.abs(z-1.0), -1.), turun=.16)
s = np.linspace(-6.3, 6.3, 40); X, Z = np.meshgrid(s, np.linspace(-6.4, 7.5, 40), indexing='ij'); lembar(np.stack([X, 0*X, Z], -1), 'ubin', tebal=0)
for i in range(-15, 16):
    for j in range(-13, 19):
        x, z = i*.40, j*.40
        if (abs(x) < 2.35 and -2.0 < z < 1.95) or z < -3.4 or rng.random() < .35: continue
        garis([A(x-.17, .004, z), A(x, .004, z+.004), A(x+.17, .004, z)] if (i+j) % 2 else [A(x, .004, z-.17), A(x+.003, .004, z), A(x, .004, z+.17)], .55, 'garis_pasir')
# ------------------------------------------------------------------ walls, gate on the left
for p0, p1 in (((-6.3, 0, -6.4), (6.3, 0, -6.4)), ((6.3, 0, -6.4), (6.3, 0, 6.6)), ((-6.3, 0, -6.4), (-6.3, 0, -1.0)), ((-6.3, 0, 3.0), (-6.3, 0, 6.6))): tembok(p0, p1, 3.75 if p0[2] == p1[2] else 3.3, .45, 'plester', bata=.10)
U = lengkung(2.0, 1.75, 2.85); papan([(-2.1, -.2), (-2.1, 3.9), (2.1, 3.9), (2.1, -.2), (1.0, -.2)]+U[::-1]+[(-1.0, -.2)], .75, A(-6.3, 0, 1.0), pi/2, 'plester')
for w, k in ((2.36, .7), (2.66, .55)): U_ = np.array(lengkung(w, 1.75, 2.85+(w-2)*.55)); garis([A(-5.92, y+.02, 1.0-x) for x, y in U_], k)
garis([A(-5.92, 3.55, 1.0+q) for q in np.linspace(-2.05, 2.05, 14)], .7); garis([A(-5.92, 3.42, 1.0+q) for q in np.linspace(-2.05, 2.05, 14)], .5)
D = np.array(lengkung(2.0, 1.75, 2.85)); kiri = [(x, y) for x, y in D if x <= .001]+[(0, 0)]                                    # two open doors
for sg, a_ in ((1, .42), (-1, pi-.42)):
    q = [(x+1.0, y) for x, y in kiri]; at = A(-5.88, .02, 1.0+sg*1.0); papan(q, .07, at, a_ if sg > 0 else a_, 'kayu'); M = putar(a_)
    for x in (.22, .5, .78): [garis([at+M@A(x, y, z_) for y in np.linspace(.12, 1.75+.7*x, 8)], .5) for z_ in (.04, -.04)]
    for y in (.45, 1.25): [garis([at+M@A(x, y, z_) for x in np.linspace(.06, .94, 6)], .6) for z_ in (.04, -.04)]
# ------------------------------------------------------------------ porch: raised floor, carved posts, flat roof of beams
kotak_((0, .17, -5.0), (12.1, .34, 2.6), 'plester'); kotak_((0, .355, -4.98), (12.0, .04, 2.6), 'kayu', tebal=.7); kotak_((0, .09, -3.55), (2.4, .18, .42), 'plester')
for x in (-4.6, -1.7, 1.7, 4.6):
    at = A(x, .37, -3.95); v, f = lathe([(.20, 0), (.20, .16), (.13, .20), (.10, .26), (.165, .42), (.175, .56), (.12, .74), (.105, .9), (.095, 1.7), (.085, 2.3), (.12, 2.36), (.10, 2.42), (.16, 2.60), (.20, 2.66), (.001, 2.66)], at, 20); add('kayu', v, f, tutup=False)
    for r, y in ((.168, .43), (.176, .57), (.106, .9), (.121, 2.36)): b = np.linspace(.1, pi-.1, 14); garis(at+np.stack([np.cos(b)*(r+.004), 0*b+y, np.sin(b)*(r+.004)], 1), .6)
    papan([(-.62, 2.86), (.62, 2.86), (.62, 2.80), (.40, 2.76), (.24, 2.66), (-.24, 2.66), (-.40, 2.76), (-.62, 2.80)], .16, at, 0, 'kayu')
kotak_((0, 3.33, -3.95), (12.2, .20, .22), 'kayu')
for x in np.arange(-5.8, 5.9, .48): kotak_((x, 3.49, -4.7), (.12, .13, 3.0), 'kayu', tebal=.8)
kotak_((0, 3.66, -4.85), (12.5, .20, 3.3), 'plester')
for x, w in ((-4.7, 1.25), (-2.9, 1.05), (2.9, 1.05), (4.7, 1.25)):                                          # niches in the back wall
    U = lengkung(w, 1.0, 1.75); papan([(a, b) for a, b in U], .04, A(x, .72, -6.13), 0, 'ceruk'); garis([A(x+a*1.12, .72+b*1.07, -6.10) for a, b in U], .7)
    for i in range(rng.integers(2, 5)): h = rng.uniform(.18, .30); kotak_((x-.30+i*.13, .72+h/2, -6.02), (.09, h, .16), ('buku1', 'buku2', 'buku3')[i % 3], warna=rng.choice([-1, 0, 1]))
kendi(A(4.95, .73, -6.0), .62, 1); U = lengkung(1.5, 1.45, 2.3); papan(U, .06, A(0, .37, -6.12), 0, 'kayu'); garis([A(a*1.12, .37+b*1.05, -6.07) for a, b in U], .8); garis([A(0, y, -6.07) for y in np.linspace(.4, 2.6, 8)], .8)
for x in (-.38, .38): [garis([A(x+a, y+b, -6.07) for a, b in ((-.22, -.25), (.22, -.25), (.22, .25), (-.22, .25), (-.22, -.25))], .5) for y in (.85, 1.5)]
# ------------------------------------------------------------------ carpet and cushions for the circle
def permadani(at, w, d, a=0., n=110, m=90):
    X, Z = np.meshgrid(np.linspace(-w/2, w/2, n), np.linspace(-d/2, d/2, m), indexing='ij'); e = np.minimum(w/2-np.abs(X), d/2-np.abs(Z)); z = np.maximum.reduce([.035-np.abs(e-.13), .02-np.abs(e-.42), .07-np.hypot((X+.5*.32) % .32-.16, (e-.275)*1.0), .045-np.abs(np.abs(X)*.62+np.abs(Z)-.62), .16-(np.abs(X)*.62+np.abs(Z))]); lembar(np.stack([X, .02+.004*np.sin(X*5+Z*3), Z], -1)@putar(a).T+at, 'permadani', zona=np.where(e < .45, z, np.where(e > .5, z, -1)).ravel()*8, tebal=.9)
    for x in np.linspace(-d/2+.02, d/2-.02, 60): [garis([at+putar(a)@A(s*w/2, .02, x), at+putar(a)@A(s*(w/2+.05), .01, x+rng.normal()*.01), at+putar(a)@A(s*(w/2+.09), .006, x+rng.normal()*.015)], .5) for s in (-1, 1)]
permadani(A(0, 0, -.05), 4.4, 3.6)
for x, z, w in ((-3.1, -4.9, 0), (-3.9, -5.1, 1), (3.2, -5.0, 0), (1.55, .1, 1)): v, f = ball(A(x, .12 if z > -3 else .49, z), A(.34, .11, .26), 3, .04); add('bantal', v, f, warna=w)
# ------------------------------------------------------------------ pomegranate tree, pots, trees beyond the wall
g = A(4.55, 0, .35); kayu([g+A(0, -.1, 0), g+A(.06, .6, 0), g+A(-.05, 1.2, .05), g+A(.05, 1.8, 0)], (.10, .075, .06), 3, 'batang'); kayu([g+A(-.02, 1.0, .02), g+A(-.35, 1.5, .1), g+A(-.65, 1.9, .15)], (.055, .03), 1, 'batang'); kayu([g+A(0, 1.15, .02), g+A(.35, 1.6, -.1), g+A(.6, 2.0, -.1)], (.05, .03), 1, 'batang')
for x, y, z, r in ((-.55, 2.0, .15, .52), (.05, 2.35, 0, .62), (.6, 2.1, -.1, .52), (.1, 2.05, .4, .46), (.1, 2.0, -.45, .46)): daun('daun', g+A(x, y, z), r, int(420*r*r/.3), .13, .05, .85, .2)
for x, y, z in ((-.7, 1.72, .5), (-.2, 1.78, .72), (.35, 1.72, .62), (.75, 1.86, .3), (-.95, 1.95, .3), (.05, 2.35, .66), (.5, 2.4, .42)): v, f = ball(g+A(x, y, z), .062, 2, .03); add('delima', v, f, tebal=.7)
v, f = lathe([(1.0, 0), (1.0, .16), (.86, .16), (.86, .08), (.001, .08)], g, 30); add('plester', v, f, tutup=False)
for x, z, k in ((-5.4, -2.7, 1.0), (5.5, -2.7, 1.0), (-5.5, 3.6, .9)): kendi(A(x, 0, z), k*1.05); semak_(x, z, .34*k, .56*k)
for x, z, h in ((-7.6, -8.6, 8), (-4.8, -9.2, 9), (-1.8, -9.0, 8), (2.4, -9.4, 9), (5.2, -8.8, 8), (8.2, -8.2, 9), (-9.4, -3, 8), (-9.8, 4.6, 8.4), (-12, .0, 8), (9.2, 0, 8)): poplar(x, z, h)
ring('bukit1', 30, 54, (2.6, 7.4), (2, 3, 5, 9), 8, .7); ring('bukit2', 72, 100, (9, 18), (2, 5, 7, 11), 4, .7); ring('bukit3', 130, 172, (26, 54), (3, 4, 9, 14, 23), 17, .6)
rumput_([(-6.9-rng.uniform(0, 4), rng.choice([-1, 1])*rng.uniform(1.4, 4)+1, rng.uniform(.12, .22), 7) for _ in range(60)])
simpan_set('fergana', [(-1.7, 2.1, -3.7, .35), (1.7, 2.1, -3.7, .35)])
