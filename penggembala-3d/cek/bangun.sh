#!/bin/bash
# build one person: model and drawings at the same time.   bash cek/bangun.sh musafir
cd "$(dirname "$0")/.."; if [ -f art_$1.py ]; then python art_$1.py & else python art_murid.py $1 & fi; A=$!
"C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --factory-startup --python-exit-code 1 --python $1.py 2>&1 | grep -E "^triangles|SAVED|Error|error|REPAIRED|line [0-9]"; R=${PIPESTATUS[0]}; wait $A && exit $R
