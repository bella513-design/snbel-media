#!/bin/bash
# fin2.sh "ID NN" "ID NN" : two films side by side (assemble, true-peak guard, check sheet, review copy)
cd /home/claude/worlds; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
pk(){ ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):' | tr -s ' ' | tr '\n' ' '; }
one(){ cd f/$1; N=$(grep -oP "^NAME='\K[^']+" film.py); [ -n "$3" ] || python3 film.py asm > asm.log 2>&1
for l in .74 .64 .55; do p=$(pk "$N.mp4"); v=$(echo "$p" | grep -oP 'Peak: \K[-0-9.]+'); awk "BEGIN{exit !($v>-1.0)}" || break
ffmpeg -v error -y -i "$N.mp4" -i n.mp4 -map 0:v -map 1:a -c:v copy -af aresample=192000,alimiter=limit=$l:attack=2:release=60:level=false,aresample=48000 -c:a aac -b:a 192k -ar 48000 -movflags +faststart p.mp4 && mv p.mp4 "$N.mp4"; done
python3 ../../chk.py "$N.mp4" ../../chk-$1.png; cp "$N.mp4" "/home/claude/review3d/$2 - $N.mp4"; cp "$N.mp4" /home/claude/snbel-media/reels/2027-01/3d/$1.mp4; rm -f v.mp4; echo "$1 $N $(stat -c %s "$N.mp4") $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$N.mp4") $(pk "$N.mp4")"; }
export -f one pk; printf '%s\n' "$@" | xargs -P2 -L1 bash -c 'one $0 $1 $2'
