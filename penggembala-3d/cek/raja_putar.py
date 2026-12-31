import sys, os; S=sys.argv[1]; os.environ['PAGE']='raja3d.html'; sys.path.insert(0,'.')
import shoot, numpy as np; from PIL import Image, ImageDraw, ImageFont
P=shoot.Page(980,1460); A=[('0',0),('20',20),('38',38),('55',55),('72',72),('90',90),('130',130),('180',180),('-38',-38),('atas','30,18'),('bawah','30,-18'),('gerak','25,0,{kedip:.0,alis:1,mulut:1,lirik:1}'),('lirik kiri','0,0,{alis:0,mulut:.4,lirik:-1}'),('kedip','10,0,{kedip:1,alis:0,mulut:0,lirik:0}')]
try:
    for n,a in A: P.shot(f'draw({a})',f'{S}/p_{n}.png')
    P.ev('draw(0,0,{bayang:0,kedip:0,alis:0,mulut:0,lirik:0})'); prev=None; beda=[]
    for y in range(0,92,3): P.shot(f'draw({y})',f'{S}/z.png'); a=np.asarray(Image.open(f'{S}/z.png').convert('L'),float)[::4,::4]; beda+= [] if prev is None else [np.abs(a-prev).mean()]; prev=a
    print('perubahan per 3 derajat: rata2 %.2f, terbesar %.2f (di %d)'%(np.mean(beda),max(beda),3*int(np.argmax(beda)))); print([x[:500] for x in P.log if 'favicon' not in x][:4])
finally: P.close()
F=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',26); im=Image.open('../character-sheets/raja-muka.png').convert('RGB'); kot=[('gambar depan',im.crop((12,110,502,840))),('gambar serong',im.crop((530,110,1020,840))),('gambar samping',im.crop((1010,110,1500,840)))]+[(n,Image.open(f'{S}/p_{n}.png').convert('RGB').resize((490,730),Image.LANCZOS)) for n,_ in A]
r=Image.new('RGB',(490*6,730*3),(250,247,240)); d=ImageDraw.Draw(r)
for i,(n,k) in enumerate(kot): x,y=(i%6)*490,(i//6)*730; r.paste(k,(x,y)); d.text((x+10,y+8),n,font=F,fill=(40,60,160))
r.resize((1960,1460),Image.LANCZOS).save(S+'/penuh.png')
