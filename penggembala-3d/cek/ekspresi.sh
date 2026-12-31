#!/bin/bash
# all faces and movements in one picture.   bash cek/ekspresi.sh <out.png> <temp folder/>
cd "$(dirname "$0")/.."; a=(); for m in biasa senyum ketawa sedih kaget marah mikir kedip; do a+=("potret('$m')"); done; a+=("muka('calm_merem');draw([{yaw:24,pitch:2,k:4.6,on:[0,-10,118],ink:4.4}])")
for v in "nengok,1.3" "nengok,3.2" "dadah,1.35" "dadah,1.65" "angguk,.6" "salam,2"; do a+=("potret('biasa',{aksi:'${v%,*}',detik:${v#*,},k:1.35,on:[-40,-10,240],yaw:12,ink:2.4})"); done
PAGE=rekam.html URLX="&tokoh=${TOKOH:-penggembala}" python shoot.py 520 600 $2 "${a[@]}"; python - $1 $2 <<'P'
import sys
from PIL import Image
r=Image.new('RGB',(520*5,600*3))
for i in range(15): r.paste(Image.open(f'{sys.argv[2]}{i}.png'),((i%5)*520,(i//5)*600))
r.save(sys.argv[1])
P
