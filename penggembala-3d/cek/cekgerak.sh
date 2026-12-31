#!/bin/bash
# stills of recorded movements.   bash cek/cekgerak.sh <out.png> <temp folder/> "name,second,yaw" ...
cd "$(dirname "$0")/.."; o=$1; t=$2; shift 2; rm -f $t*.png; a=(); for v in "$@"; do IFS=, read n d y <<< "$v"; a+=("potret('biasa',{aksi:'$n',detik:$d,t0:1,k:.66,ikut:520,yaw:$y,ink:1.8})"); done
PAGE=rekam.html URLX="&tokoh=${TOKOH:-penggembala}" python shoot.py 480 640 $t "${a[@]}" | cut -c1-600; python - $o $t $# <<'P'
import sys
from PIL import Image
n=int(sys.argv[3]); r=Image.new('RGB',(2400,640*((n+4)//5)))
for i in range(n): r.paste(Image.open(f'{sys.argv[2]}{i}.png'),((i%5)*480,(i//5)*640))
r.save(sys.argv[1])
P
