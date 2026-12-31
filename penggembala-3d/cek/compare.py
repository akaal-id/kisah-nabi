"""Sheet above, ours below, for the spots that matter.   python cek/compare.py <our sheet picture> <out.png> x0,y0,x1,y1,zoom ...   (sheet pixels)"""
import sys, os
from PIL import Image
a = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'character-sheets', 'penggembala.png')).convert('RGB'); b = Image.open(sys.argv[1]).convert('RGB'); k = b.width/a.width; R = []
for q in sys.argv[3:]:
    x0, y0, x1, y1, z = [float(v) for v in q.split(',')]; s = (int((x1-x0)*z), int((y1-y0)*z)); u = a.crop((x0, y0, x1, y1)).resize(s, 3); w = b.crop((x0*k, y0*k, x1*k, y1*k)).resize(s, 3)
    p = Image.new('RGB', (s[0]+6, s[1]*2+6), 'white'); p.paste(u, (0, 0)); p.paste(w, (0, s[1]+6)); R.append(p)
o = Image.new('RGB', (sum(p.width for p in R), max(p.height for p in R)), 'white'); x = 0
for p in R: o.paste(p, (x, 0)); x += p.width
o.save(sys.argv[2])
