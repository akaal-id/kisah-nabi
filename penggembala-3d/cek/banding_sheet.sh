#!/bin/bash
# the sheet above, the model below, at the same places.   bash cek/banding_sheet.sh <out.png> <temp folder/> [person] [pixels of the sheet per unit] [soles in the sheet] [middle of front, side, back]
cd "$(dirname "$0")/.."; N=${3:-sarakhsi}; U=${4:-.9}; Y=${5:-962}; X=(${6:-697.5 1022 1345}); mkdir -p $2
K="k:$U/T.u*2,on:[0,0,975],ink:3.4"; J="const T={u:1};const V=(y,x,a,b)=>({yaw:y,k:$U/${7:-.92}*2,on:[0,0,975],at:[x*2,$Y*2],rect:[a*2,0,(b-a)*2,2048],ink:3.4});"
URLX="&tokoh=$N&gaya=halus&ss=2" python shoot.py 3072 2048 $2 "{$J draw([{yaw:32,pitch:3,roll:-4,k:4.55,on:[-14,-20,150],at:[560,900],rect:[0,0,1030,2048],ink:4.4,persp:6},V(0,${X[0]},515,885),V(-90,${X[1]},885,1165),V(180,${X[2]},1165,1536)])}" | cut -c1-600
python - $1 $2 $N <<'P'
import sys
from PIL import Image
a=Image.open(f'../character-sheets/{sys.argv[3]}.png').convert('RGB'); b=Image.open(sys.argv[2]+'0.png').convert('RGB').resize(a.size,Image.LANCZOS); r=Image.new('RGB',(a.width,a.height*2)); r.paste(a,(0,0)); r.paste(b,(0,a.height)); r.save(sys.argv[1])
P
