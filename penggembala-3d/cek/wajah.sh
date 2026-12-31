#!/bin/bash
# chosen faces of one person from close by, head held as in the page.   bash cek/wajah.sh <out.png> <temp folder/> <person> <face> <face> ...      URLX2="&gaya=halus" for the soft style; three pictures in a row
cd "$(dirname "$0")/.."; o=$1; t=$2; p=$3; shift 3; a=(); for m in "$@"; do a+=("potret('$m',{k:${K:-3.3},on:[0,-10,${Y:-128}],yaw:${YAW:-20},ink:4})"); done
PAGE=rekam.html URLX="&tokoh=$p$URLX2" python shoot.py 640 640 $t "${a[@]}" | cut -c1-400; python - $o $t $# <<'P'
import sys
from PIL import Image
n=int(sys.argv[3]); r=Image.new('RGB',(1920,640*((n+2)//3)))
for i in range(n): r.paste(Image.open(f'{sys.argv[2]}{i}.png'),((i%3)*640,(i//3)*640))
r.save(sys.argv[1])
P
