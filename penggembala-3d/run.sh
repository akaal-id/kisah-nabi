#!/bin/bash
# everything new: art and model at the same time, then the sheet picture.   bash run.sh [out.png] [zoom]
set -o pipefail; cd "$(dirname "$0")"; python art.py & A=$!
"C:/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --factory-startup --python-exit-code 1 --python build.py 2>&1 | grep -E "^triangles|SAVED|Error|error|REPAIRED|line [0-9]" && wait $A || exit 1
Z=${2:-2}; python shoot.py $((1536*Z)) $((1024*Z)) ${1:-hasil/lembar.png} "sheet($Z)"
