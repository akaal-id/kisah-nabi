#!/bin/bash
# close-up, front, side and back of one person.   bash cek/tokoh.sh <name> <out.png> <temp folder/>
cd "$(dirname "$0")/.."; mkdir -p $3; URLX="&tokoh=$1" python shoot.py 900 1100 $3 "draw([{yaw:24,pitch:2,k:4.4,on:[0,-10,135],at:[450,560],ink:4.4}])" "draw([{yaw:0,k:1.05,on:[0,0,500],ink:2}])" "draw([{yaw:-90,k:1.05,on:[0,0,500],ink:2}])" "draw([{yaw:180,k:1.05,on:[0,0,500],ink:2}])" | cut -c1-600
python - $2 $3 <<'P'
import sys
from PIL import Image
r=Image.new('RGB',(2400,1100)); r.paste(Image.open(sys.argv[2]+'0.png'),(0,0))
for i in (1,2,3): r.paste(Image.open(f'{sys.argv[2]}{i}.png').crop((200,0,700,1100)),(400+i*500,0))
r.save(sys.argv[1])
P
