#!/bin/bash
# finish.sh <ID> <NN> : assemble, check sheet, copy for review and into the media repo
cd /home/claude/worlds/f/$1 && python3 film.py asm 2>&1 | tail -4 | tr '\n' ' '
N=$(grep -oP "^NAME='\K[^']+" film.py); python3 ../../chk.py "$N.mp4"
cp "$N.mp4" "/home/claude/review3d/$2 - $N.mp4"; cp "$N.mp4" /home/claude/snbel-media/reels/2027-01/3d/$1.mp4; rm -f v.mp4
ls -la "/home/claude/review3d/$2 - $N.mp4" | cut -c20-; date +%H:%M
