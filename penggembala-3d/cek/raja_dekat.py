import sys; from PIL import Image
S=sys.argv[1]; r=Image.new('RGB',(1470,1290)); im=Image.open('../character-sheets/raja-muka.png').convert('RGB')
c=[im.crop((132,280,377,490)),im.crop((705,280,950,490)),im.crop((1220,280,1465,490))]+[Image.open(f'{S}/p_{n}.png').convert('RGB').crop(tuple(2*q for q in b)) for n,b in (('0',(122,170,367,380)),('38',(172,170,417,380)),('90',(232,170,477,380)),('gerak',(152,170,397,380)),('lirik kiri',(122,170,367,380)),('kedip',(132,170,377,380)))]
for i,k in enumerate(c): r.paste(k.resize((490,420),Image.LANCZOS),((i%3)*490,(i//3)*430))
r.save(S+'/dekat.png')
