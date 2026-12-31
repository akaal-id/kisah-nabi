#!/bin/bash
# stills of a scene at some seconds.   bash cek/adegan.sh <out.png> <temp folder/> <story> <second> ...
cd "$(dirname "$0")/.."; o=$1; t=$2; c=$3; shift 3; a=(); for v in "$@"; do a+=("gambarDi($v)"); done; u=$(grep -o "tokoh: '[a-z]*'" www/cerita/$c.js | head -1 | cut -d"'" -f2)
PAGE=adegan.html URLX="&cerita=$c&tokoh=$u&ss=2" python shoot.py 540 960 $t "${a[@]}" | cut -c1-900; python - $o $t $# <<'P'
import sys
from PIL import Image
n=int(sys.argv[3]); r=Image.new('RGB',(5*480,853*((n+4)//5)))
for i in range(n): r.paste(Image.open(f'{sys.argv[2]}{i}.png').convert('RGB').resize((480,853),3),((i%5)*480,(i//5)*853))
r.save(sys.argv[1])
P
