#!/bin/bash
cd /home/claude/worlds; e=$((SECONDS+$1)); export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
one(){ cd f/$1 && [ ! -f bg.mp4 ] && mkdir pre.lock 2>/dev/null && { timeout 560 python3 film.py pre 2>&1 | tail -1 | sed "s/^/$1 /"; rmdir pre.lock; }; }
export -f one
printf '%s\n' ${@:2} | xargs -P2 -I{} bash -c 'one {}'
