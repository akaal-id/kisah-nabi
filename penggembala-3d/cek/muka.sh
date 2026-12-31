#!/bin/bash
# the face from nine directions in one picture.   bash cek/muka.sh <out.png> <temp folder/> [person]
cd "$(dirname "$0")/.."; a=(); for v in "0,0" "29,3" "50,0" "72,0" "90,0" "-30,0" "-60,0" "30,-18" "20,22"; do a+=("draw([{yaw:${v%,*},pitch:${v#*,},k:5.2,on:[0,-15,108],ink:4.5}])"); done
URLX="&tokoh=${3:-penggembala}" python shoot.py 700 700 $2 "${a[@]}"; python - $1 $2 <<'P'
import sys
from PIL import Image
r=Image.new('RGB',(2100,2100))
for i in range(9): r.paste(Image.open(f'{sys.argv[2]}{i}.png'),((i%3)*700,(i//3)*700))
r.save(sys.argv[1])
P
