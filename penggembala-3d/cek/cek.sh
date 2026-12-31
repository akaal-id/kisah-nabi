#!/bin/bash
# compare close-ups with the sheet.   bash cek/cek.sh <our sheet picture> <folder>
cd "$(dirname "$0")/.."
python cek/compare.py $1 $2/c1.png 0,80,520,560,1.7 610,20,800,220,4 & python cek/compare.py $1 $2/c2.png 930,20,1130,340,3 1230,20,1440,330,3 565,840,680,990,4 910,840,1075,990,3 & python cek/compare.py $1 $2/c3.png 530,170,880,620,2.4 900,170,1120,620,2.4 & python cek/compare.py $1 $2/c4.png 525,420,625,610,4.5 960,420,1050,610,4.5 1170,420,1240,610,4.5 670,375,760,585,4 & wait
