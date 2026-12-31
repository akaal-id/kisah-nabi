#!/bin/bash
# still pictures of a scene.   bash cek/foto.sh <name> <cerita> <tokoh> <tempat or -> t1 t2 ...   ->  cek/foto/<name>.png        Two or three at a time in parallel is fine.
cd "$(dirname "$0")/.."; o=$1; c=$2; k=$3; p=$4; shift 4; D=cek/foto; mkdir -p $D/$o; a=(); for t in "$@"; do a+=("gambarDi($t)"); done; x=""; [ "$p" != "-" ] && x="&tempat=$p"
PAGE=adegan.html URLX="&cerita=$c&tokoh=$k&gaya=halus&ss=1.5$x" timeout 100 python shoot.py 540 960 "$D/$o/" "${a[@]}" | cut -c1-400; ffmpeg -loglevel error -y -i "$D/$o/%d.png" -frames:v 1 -vf "tile=$#x1" "$D/$o.png"
