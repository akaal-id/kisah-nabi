#!/bin/bash
# pictures from www/uji.html in one sheet.   bash cek/hewan.sh <out.png> <temp folder/> "<js>" ...      e.g. "hewan('domba',{t:1},{yaw:35})"  "benda('tongkat','R',null,0,{yaw:20})"
cd "$(dirname "$0")/.."; o=$1; t=$2; shift 2; PAGE=uji.html URLX="&ss=2&tokoh=${TOKOH:-penggembala}" python shoot.py 600 560 $t "$@" | cut -c1-700; python - $o $t $# <<'P'
import sys
from PIL import Image
n=int(sys.argv[3]); r=Image.new('RGB',(2400,560*((n+3)//4)))
for i in range(n): r.paste(Image.open(f'{sys.argv[2]}{i}.png'),((i%4)*600,(i//4)*560))
r.save(sys.argv[1])
P
