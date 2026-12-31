"""Final pictures from the Three.js drawings.   python final.py lembar   (hasil/lembar_mentah.png -> penggembala_lembar.png + penggembala_banding.png)
                                                python final.py video    (hasil/frames/*.jpg -> penggembala_putar.mp4)"""
import sys, os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hasil'); J = lambda n: os.path.join(H, n)
if sys.argv[1] == 'lembar':
    a = Image.open(J('lembar_mentah.png')).convert('RGB'); k = a.width//1536; bg = a.getpixel((5, 5))
    # the close-up ends in the same round cut as on the sheet
    x = np.arange(0, 536*k); c = np.interp(x/k, np.linspace(0, 536, 300), np.polyval(np.polyfit([0, 60, 130, 230, 337, 445, 500, 536], [735, 790, 838, 888, 912, 872, 800, 690], 5), np.linspace(0, 536, 300)))
    m = Image.new('L', a.size, 0); d = ImageDraw.Draw(m); d.polygon([(0, a.height), *[(int(i), int(j*k)) for i, j in zip(x, c)], (536*k, a.height)], fill=255); a.paste(bg, (0, 0, *a.size), m)
    ImageDraw.Draw(a).line([(543*k, 976*k), (1496*k, 976*k)], fill=(38, 22, 20), width=2*k); f = Image.open(J('lembar_mentah.png')).convert('RGB').crop((540*k, 0, a.width, 975*k+k)); g = np.asarray(f).astype(int)
    p = np.asarray(a).copy(); r = p[:975*k+k, 540*k:]; q = np.abs(g-np.array(bg)).sum(2) > 30; r[q] = g[q]; a = Image.fromarray(p); a.save(J('penggembala_lembar.png'))
    s = Image.open(os.path.join(H, '..', '..', 'character-sheets', 'penggembala.png')).convert('RGB').resize(a.size, Image.LANCZOS); T = 46*k; o = Image.new('RGB', (a.width, 2*(a.height+T)), (30, 26, 28)); w = ImageDraw.Draw(o)
    t = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 25*k)
    for i, (im, n) in enumerate(((s, 'Gambar kamu (character sheet)'), (a, 'Model 3D (dimodel di Blender, digambar di Three.js)'))): w.text((16*k, i*(a.height+T)+5*k), n, fill=(240, 226, 206), font=t); o.paste(im, (0, i*(a.height+T)+T))
    o.resize((o.width*3//4, o.height*3//4), Image.LANCZOS).save(J('penggembala_banding.png'))
else:
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', J('frames/%04d.jpg'), '-vf', 'scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', J('penggembala_putar.mp4')], check=True)
