#!/bin/bash
# all talking mouths of one person.   bash cek/mulut.sh <out.png> <temp folder/> [person]
cd "$(dirname "$0")/.."; a=(); for v in "biasa a 24" "biasa e 24" "biasa i 24" "biasa o 24" "biasa u 24" "biasa k 24" "biasa diam 24" "biasa a 0" "biasa a 85" "biasa o 85" "senyum a 24" "senyum e 24" "senyum i 0" "sedih a 24" "sedih diam 24" "kaget o 24" "marah a 24" "ketawa e 24"; do set -- "$1" "$2" "${3:-penggembala}" $v; a+=("potret('$4',{bicara:'$5',yaw:$6,k:5,on:[0,-14,122],ink:4.4})"); done
PAGE=rekam.html URLX="&tokoh=$3" python shoot.py 400 460 $2 "${a[@]}" | cut -c1-500; python - $1 $2 <<'P'
import sys
from PIL import Image
r=Image.new('RGB',(2400,1380))
for i in range(18): r.paste(Image.open(f'{sys.argv[2]}{i}.png'),((i%6)*400,(i//6)*460))
r.save(sys.argv[1])
P
