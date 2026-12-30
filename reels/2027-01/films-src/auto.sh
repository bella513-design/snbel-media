#!/bin/bash
# auto.sh <seconds> : render for a while; if a finished film with a voice is waiting, assemble it alongside
cd /home/claude/worlds; M="A1:01 S1:02 A2:03 S2:04 S3:05 B1:06 A3:07 S4:08 B2:09 S5:10 A4:11 S6:12 A5:13 B3:14 S7:15 S8:16 S9:17 S10:18 B4:19 B5:20 A7:21 A8:22 A9:23 A10:24 A6:25"
P=""; for x in $M; do i=${x%:*}; n=${x#*:}; [ -f f/$i/fin.done ] && [ ! -f f/$i/asm.ok ] && ! grep -q '^VO=\[\]' f/$i/film.py && P="$i $n" && break; done
./chunk.sh $1 $P | tail -4 | cut -c1-260; if [ -n "$P" ]; then touch f/${P% *}/asm.ok; echo "ASSEMBLED $P"; fi
