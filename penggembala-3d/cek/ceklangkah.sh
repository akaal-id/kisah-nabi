#!/bin/bash
# stills of the keyboard movements.   bash cek/ceklangkah.sh <out.png> <temp folder/>
cd "$(dirname "$0")/.."; o=$1; t=$2; rm -f $t*.png; a=(); for p in 0 .1 .2 .3 .4 .5 .6 .7 .8 .9; do a+=("langkah('lari',$p,{yaw:75})"); done; for p in 0 .25 .5 .75; do a+=("langkah('jalan',$p,{yaw:75})"); done; for v in "'lari',.3,{yaw:20}" "'lari',.7,{yaw:160}" "'lari',.05,{yaw:-60}" "'jongkok',0,{yaw:60}" "'naik',0,{yaw:60}" "'turun',0,{yaw:60}"; do a+=("langkah($v)"); done
PAGE=rekam.html python shoot.py 480 640 $t "${a[@]}" | cut -c1-600; python - $t $o <<'P'
import sys
from PIL import Image
r=Image.new('RGB',(2400,2560))
for i in range(20): r.paste(Image.open(f'{sys.argv[1]}/{i}.png'),((i%5)*480,(i//5)*640))
r.save(sys.argv[2])
P
