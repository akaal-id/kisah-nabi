#!/bin/bash
# stills of the set (SET=gurun TOKOH=musafir for another place or person).   bash cek/cekpadang.sh <out.png> <temp folder/> "<options for potret>" ...      pictures of 960 x 640, two in a row
cd "$(dirname "$0")/.."; o=$1; t=$2; shift 2; rm -f $t*.png; a=(); for v in "$@"; do a+=("potret('biasa',{latar:1,persp:9,ink:1.3,on:[0,0,420],k:.21,yaw:12,pitch:4,$v})"); done
PAGE=rekam.html URLX="&set=${SET:-padang}&tokoh=${TOKOH:-penggembala}&ss=2" python shoot.py 960 640 $t "${a[@]}" | cut -c1-500; python - $o $t $# <<'P'
import sys
from PIL import Image
n=int(sys.argv[3]); r=Image.new('RGB',(1920,640*((n+1)//2)))
for i in range(n): r.paste(Image.open(f'{sys.argv[2]}{i}.png'),((i%2)*960,(i//2)*640))
r.save(sys.argv[1])
P
