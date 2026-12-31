#!/bin/bash
# close-ups of the hands in every movement.   bash cek/tangan.sh <out.png> <temp folder/>
cd "$(dirname "$0")/.."; a=(); for v in "null,0,'R',{yaw:0}" "null,0,'L',{yaw:-90}" "null,0,'R',{yaw:180}" "null,0,'R',{yaw:-60}" "'dadah',1.35,'R',{yaw:0}" "'dadah',1.35,'R',{yaw:45}" "'dadah',1.35,'R',{yaw:-45}" "'dadah',1.35,'R',{yaw:180}" "'salam',2,'R',{yaw:12}" "'salam',2,'R',{yaw:-45}" "'tinju',1,'R',{yaw:15}" "'tinju',1,'L',{yaw:15}" "'tinju',4.1,'L',{yaw:15}" "'tinju',4.1,'L',{yaw:-50}" "'tinju',2.3,'R',{yaw:40}" "'tinju',2.3,'R',{yaw:100}"; do a+=("tangan($v)"); done
PAGE=rekam.html URLX="&tokoh=${TOKOH:-penggembala}" python shoot.py 480 480 $2 "${a[@]}" | cut -c1-700; python - $1 $2 <<'P'
import sys
from PIL import Image
r=Image.new('RGB',(480*4,480*4))
for i in range(16): r.paste(Image.open(f'{sys.argv[2]}{i}.png'),((i%4)*480,(i//4)*480))
r.save(sys.argv[1])
P
